"""Rebuild the cinema print from the preserved preflight PCM and two linked stereo buses.

Run with a new destination, for instance
    python3 postproduction/door_mix.py my-listening-copy
No existing sound or image is overwritten. Requires NumPy, SciPy and FFmpeg.
"""
import os,sys,json,hashlib,subprocess,struct,wave,re,shutil
from pathlib import Path
import numpy as np
from scipy import signal
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'pipeline'))
from mix import ramp,db,sos,filt,faders
CINEMA=ROOT/'audio/cinema'
NAME='始発以前'
MIX=CINEMA/'mix'
SAMPLE_RATE=48000
SAMPLES=10224000
import metro,kitadoor
from platform_mix import change,install_stem,stem,LO,HI,FIRST,LAST
TRIM=-1.85
def sha(file):
 h=hashlib.sha256()
 with Path(file).open('rb') as f:
  for block in iter(lambda:f.read(2**20),b''):h.update(block)
 return h.hexdigest()
def ride(near=6.4,far=-1.35):
 return {
 '03_hardware':[(125.51,0.),(126.061,.2*near),(126.698,.68*near),(126.86,near),(127.046,near),(127.23,.33*near),(127.37,0.)],
 '04_signals':[(126.079,0.),(126.393,.53*far),(126.875,far),(127.079,far),(127.77,0.)]}
def bus(track,gain,samples,lo=LO,hi=HI):
 # Reapply the locked stem fader, then the linear monitor bus response.
 t=np.arange(lo//48,hi//48+1)/1000.
 g=db(ramp(t,faders[track],True))
 u=np.arange(lo,hi,dtype='f')/SAMPLE_RATE
 y=samples.astype(float)*np.interp(u,t,g).astype('f')[:,None]
 x=filt(y,26.,18600.,2)
 side=signal.sosfiltfilt(sos(0,96.,2),.5*(x[:,0]-x[:,1]))*.738
 x[:,0]-=side;x[:,1]+=side
 return x*db(gain)
def delta(gain,curves,updated):
 t=np.arange(LO,HI)/SAMPLE_RATE
 gain_delta=lambda k:(db(ramp(t,curves[k],True))-1.)[:,None]
 h='03_hardware';s='04_signals'
 # Unchanged buses, including the original dither, cancel exactly. Do the
 # subtraction of the two PA contributions before gain riding or quantization.
 x=bus(s,gain,updated-stem(s))
 x+=bus(h,gain,stem(h))*gain_delta(h)
 x+=bus(s,gain,updated)*gain_delta(s)
 return x
def cut_pcm(updated,curves=None):
 stats=json.loads((MIX/'print.json').read_text())
 assert stats['limit']['active_percent']==0. and stats['length_samples']==SAMPLES
 shift=delta(stats['gain'],ride() if curves is None else curves,updated)
 a=FIRST-LO;b=LAST-LO
 # Both ends are deep in guard regions. Check quantized 24-bit differences
 # after the zero-phase filters to allow for their sub-LSB tails.
 delta24=np.rint(shift*8388608.).astype(np.int64)
 assert not np.any(delta24[:a+1]) and not np.any(delta24[b-20:])
 return delta24[a:b]
def int24(data):
 x=np.frombuffer(data,np.uint8).reshape(-1,2,3).astype(np.int32)
 return (((x[:,:,2]<<24)+(x[:,:,1]<<16)+(x[:,:,0]<<8))>>8).astype(np.int64)
def pcmfile(f,out,updated):
 with wave.open(str(f),'rb') as src:
  assert src.getparams()[:4]==(2,3,SAMPLE_RATE,SAMPLES)
  src.setpos(FIRST);u=int24(src.readframes(LAST-FIRST))
 diff=cut_pcm(updated); y=u+diff
 assert np.max(abs(y))<8388608 and y.shape==(LAST-FIRST,2)
 changed=np.flatnonzero(np.any(diff,axis=1))
 assert len(changed)>SAMPLE_RATE
 with f.open('rb') as src, out.open('xb') as dst:
  h=src.read(1024);start=h.index(b'data')+8
  assert struct.unpack_from('<I',h,start-4)[0]==SAMPLES*6
  src.seek(0)
  for _ in range((FIRST*6+start)//(2**20)):dst.write(src.read(2**20))
  dst.write(src.read((FIRST*6+start)%(2**20)))
  assert int24(src.read((LAST-FIRST)*6)).tobytes()==u.tobytes()
  dst.write(y.astype('<i4').view('u1').reshape(-1,3+1)[:,:3].tobytes())
  shutil.copyfileobj(src,dst)
 # Compare all bytes before and after, including the header and any non-audio data.
 with f.open('rb') as src,out.open('rb') as dest:
  for i in range(0,start+FIRST*6,2**20):
   n=min(start+FIRST*6-i,2**20)
   assert src.read(n)==dest.read(n)
  assert np.array_equal(int24(dest.read((LAST-FIRST)*6))-int24(src.read((LAST-FIRST)*6)),diff)
  while True:
   block=src.read(2**20)
   assert block==dest.read(2**20)
   if not block:break
 assert out.stat().st_size==f.stat().st_size
 return dict(sample_interval=[FIRST,LAST],first_changed=int(changed[0]+FIRST),last_changed=int(changed[-1]+FIRST),
    changed_sample_pairs=len(changed),unchanged_outside=True,peak_abs=[float(v) for v in (abs(y)/8388608.).max(axis=0)])
def levels(file):
 p=subprocess.run(['ffmpeg','-v','info','-xerror','-nostdin','-threads','1','-i',str(file),'-map','0:a:0','-af',
   'ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,check=True)
 s=p.stderr.decode(errors='ignore').split('Summary:')[-1]
 return {k:float(re.search(r'\b'+v+r':\s*([-+.0-9]+)',s)[1]) for k,v in [('integrated_LUFS','I'),('range_LU','LRA'),('max_dBTP','Peak')]}
def read(file):
 a=json.loads(subprocess.check_output(['ffprobe','-v','error','-of','json','-show_streams',str(file)]))['streams']
 assert len(a)==1 and int(a[0]['sample_rate'])==48000 and a[0]['channels']==2
 assert a[0]['time_base']=='1/48000' and int(a[0]['duration_ts'])==SAMPLES
 assert float(a[0].get('start_time','0'))==0 and a[0]['codec_name']==('aac' if file.suffix=='.m4a' else 'pcm_s24le')
 p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-xerror','-threads','1','-i',str(file),'-map','0:a:0','-c:a','pcm_f32le','-f','f32le','-'],stdout=subprocess.PIPE)
 h=hashlib.sha256();n=0
 while block:=p.stdout.read(2**19):
  h.update(block);n+=len(block)
 assert p.wait()==0 and n==8*SAMPLES
 m=levels(file)
 assert m['max_dBTP']<=-1.7 and abs(m['integrated_LUFS']+18.7)<.4
 return dict(sha256=sha(file),decoded_sha256_float32=h.hexdigest(),decoded_samples=n//8,ebu=m,
   codec=a[0]['codec_name'],bit_rate=int(a[0]['bit_rate']))
def print_sound(out):
 approved=json.loads((ROOT/'docs/声画复核/声音与预演检查.json').read_text())['audio']
 inputs=[MIX/(NAME+'.wav'),MIX/(NAME+'.m4a'),*(CINEMA/'stems'/(tr+'.wav') for tr in ride())]
 inputs.extend(ROOT/'audio'/'departures'/(metro.NAME+ext) for ext in ['.wav','.mid'])
 refs={f.relative_to(ROOT).as_posix():sha(f) for f in inputs}
 for k,v in refs.items():assert approved[k]['sha256']==v,k
 assert not out.exists()
 out.mkdir()
 w=out/(NAME+'.wav');aac=w.with_suffix('.m4a')
 notes=metro.export(out)
 updated,receipt=change(out,TRIM)
 install_stem(out,updated)
 measurements=pcmfile(inputs[0],w,updated)
 kita=kitadoor.finish(w,bus,int24)
 integrity=kitadoor.verify(w,FIRST,LAST)
 assets={p.name:sha(p) for p in [out/'04_signals.wav',out/(metro.NAME+'.wav'),out/(metro.NAME+'.mid')]}
 code={p.name:sha(p) for p in [Path(__file__),ROOT/'postproduction/metro.py',ROOT/'postproduction/platform_mix.py',ROOT/'postproduction/kitadoor.py']}
 flags=['-c:a','aac','-b:a','320k','-ar','48000','-ac','2','-threads','1','-movflags','+faststart','-map_metadata','-1']
 subprocess.run(['ffmpeg','-v','error','-xerror','-nostdin','-n','-i',str(w),'-map','0:a:0',*flags,str(aac)],check=True)
 report={'rate':SAMPLE_RATE,'length_samples':SAMPLES,'preflight':refs,'curves_s_dB':ride(),'metro_pcm_change':measurements,'northbound':kita,'verify':integrity,
    'TR40':notes,'station_cue':receipt,'new_assets':assets,'code':code,'codec_options':flags,'source_script_sha256':sha(__file__),'outputs':{f.name:read(f) for f in [w,aac]}}
 (out/'print.json').write_text(json.dumps(report,indent=1,ensure_ascii=False)+'\n')
 print(json.dumps(report['outputs'],ensure_ascii=False))
 return report
if __name__=='__main__':
 assert not sys.flags.optimize
 if len(sys.argv)!=2:raise SystemExit('Give a new output directory for the listening copy.')
 print_sound(Path(sys.argv[1]))
