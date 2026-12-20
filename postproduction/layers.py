"""Split the 24-bit release mix into five aligned, unity-summing stereo files.

With NumPy, check all PCM samples after copying or unzipping:
    python3 postproduction/layers.py --check
To make a *fresh* set from the original floating-point stems, post faders
and signed release print, use NumPy and SciPy, and an unused output path:
    python3 postproduction/layers.py my-separate-tracks
No Blender run or audio synthesis. No edits to any existing files.
"""
from contextlib import ExitStack
from pathlib import Path
import hashlib, json, math, sys, wave
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
AUDIO=ROOT/'audio/cinema'
PRINT=AUDIO/'print/始発以前.wav'
TRACKS=['01_city','02_rail','03_hardware','04_signals','05_music']
RATE=48000
N=213*RATE
UNITY=2**23
BLOCK=RATE*4
GUARD=RATE//2

def sha(file):
    with file.open('rb') as s:
        return hashlib.file_digest(s,'sha256').hexdigest()

def signed(b):
    u=np.frombuffer(b,'u1').reshape(-1,2,3).astype('i4')
    return ((u[:,:,2]<<24)+(u[:,:,1]<<16)+(u[:,:,0]<<8))>>8

def read(s,count):
    q=signed(s.readframes(count))
    assert q.shape==(count,2)
    return q

def source(handle,path):
    w=handle.enter_context(wave.open(str(path),'rb'))
    assert w.getparams()[:4]==(2,3,RATE,N)
    return w

def check(out,meta=None):
    if meta is None:
        meta=json.loads((out/'layers.json').read_text())
    assert meta['rate']==RATE and meta['count']==N and meta['mix']==sha(PRINT)
    assert meta['tool']==sha(Path(__file__).resolve())
    peak=np.zeros((len(TRACKS),2),'i4')
    with ExitStack() as stack:
        ref=source(stack,PRINT)
        files=[]
        for name in TRACKS:
            path=out/(name+'.wav')
            assert meta['tracks'][name]==sha(path)
            files.append(source(stack,path))
        for start in range(0,N,BLOCK):
            size=min(BLOCK,N-start)
            total=np.zeros((size,2),'i4')
            for i,f in enumerate(files):
                a=read(f,size)
                total+=a
                peak[i]=np.maximum(peak[i],np.max(np.abs(a),axis=0))
            assert np.array_equal(total,read(ref,size)),start
        assert all(f.readframes(1)==b'' for f in [ref,*files])
    assert np.all(peak<UNITY) and np.all(peak>10000)
    result={'sample_pairs_equal':N,'peaks_in_signed_24_bit':dict(zip(TRACKS,peak.tolist()))}
    if 'readback' in meta:assert result==meta['readback']
    print('Five tracks match',N,'sample pairs at unity. Peak code',int(peak.max()),flush=True)
    return result

def make(out,monitor=lambda x:None):
    import door_mix as desk
    from acoustics import edge
    from scipy.io import wavfile
    assert not out.exists() and PRINT.exists()
    notes=json.loads((AUDIO/'print/print.json').read_text())
    original=json.loads((AUDIO/'mix/print.json').read_text())
    assert original['limit']['max_reduction_dB']==0.
    assert notes['outputs'][PRINT.name]['sha256']==sha(PRINT)
    assert notes['length_samples']==N and list(desk.faders)==TRACKS
    src={k:AUDIO/('print' if k=='04_signals' else 'stems')/(k+'.wav') for k in TRACKS}
    data={}
    for k,p in src.items():
        rate,data[k]=wavfile.read(p,mmap=True)
        assert rate==RATE and data[k].shape==(N,2) and data[k].dtype=='<f4'
    out.mkdir()
    total_sq=0.
    worst=0
    with ExitStack() as stack:
        ref=source(stack,PRINT)
        outputs={}
        for k in TRACKS:
            f=stack.enter_context(wave.open(str(out/(k+'.wav')),'wb'))
            f.setparams((2,3,RATE,N,'NONE','not compressed'))
            outputs[k]=f
        for start in range(0,N,BLOCK):
            if not start%(BLOCK*6):monitor('layer.s'+str(start//RATE))
            end=min(N,start+BLOCK)
            a=max(0,start-GUARD)
            b=min(N,end+GUARD)
            t=np.arange(start,end,dtype='f')/RATE
            env=edge(t,.417,1.347,(N-1)/RATE).astype('f')[:,None]
            channels=[]
            for k in TRACKS:
                # 500 ms of overlap each side covers both low-frequency filters.
                x=desk.bus(k,original['gain'],data[k][a:b],a,b)[start-a:end-a].astype('f8')
                x*=env
                if k in notes['curves_s_dB']:
                    x*=desk.db(desk.ramp(np.arange(start,end)/RATE,notes['curves_s_dB'][k],True))[:,None]
                channels.append(np.rint(x*UNITY).astype('i4'))
            # Very small quantisation and dither residual belongs to the continuous
            # room tone. The four discontinuous tracks keep their true digital zeros.
            e=read(ref,end-start)-sum(channels)
            worst=max(worst,int(np.max(np.abs(e))))
            total_sq+=float(np.sum(e.astype('f8')**2))
            assert worst<=12,('unexpected nonlinear change',start,worst)
            channels[0]+=e
            for k,c in zip(TRACKS,channels):
                assert abs(c).max()<UNITY
                outputs[k].writeframesraw(np.ascontiguousarray(c,dtype='<i4').view('u1').reshape(-1,4)[:,:3].tobytes())
    rms=math.sqrt(total_sq/(2*N))/UNITY
    assert rms<2.5e-7
    meta={'rate':RATE,'count':N,'mix':sha(PRINT),'tool':sha(Path(__file__).resolve()),
          'float_sources':{k:sha(p) for k,p in src.items()},
          'tracks':{k:sha(out/(k+'.wav')) for k in TRACKS},'residual_carrier':'01_city',
          'peak_residual_in_24bit_steps':worst,'residual_dBFS':20*math.log10(max(rms,1e-15))}
    meta['readback']=check(out,meta)
    print('24-bit rounding and original dither',worst,'steps peak,',round(meta['residual_dBFS'],3),'dBFS rms')
    (out/'layers.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':
    assert not sys.flags.optimize
    if len(sys.argv)!=2:raise SystemExit('Use --check, or give a new destination.')
    if sys.argv[1]=='--check':check(AUDIO/'layers')
    else:make(Path(sys.argv[1]))

