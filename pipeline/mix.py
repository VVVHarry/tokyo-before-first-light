"""Dialogue-free cinema stereo print, 24-bit 48 kHz, 24 fps. Mix from isolated elements.
Editable physical time cues; no crossfade imposed on the pictures. The limiter is
linked at 4x the source clock. Dither only when producing the distribution PCM.
"""
from acoustics import *
from scipy.ndimage import maximum_filter1d,uniform_filter1d
import re, csv, tempfile
dest=audio/'cinema'/'mix'
dest.mkdir(exist_ok=True,parents=True)
name='始発以前'
def loud(x):
 cmd=['ffmpeg','-nostdin','-v','info','-nostats','-threads','2','-hide_banner','-f','f32le','-ar',str(R),'-ac','2','-i','-','-af','ebur128=peak=true:framelog=verbose','-f','null','-']
 p=subprocess.run(cmd,input=np.ascontiguousarray(x,dtype='<f').tobytes(),capture_output=True,check=True)
 s=p.stderr.decode(errors='ignore').split('Summary:')[-1]
 return {k:float(re.search(label+r':\s*([-+.0-9]+)',s).group(1)) for k,label in [('integrated_LUFS','I'),('range_LU','LRA'),('max_dBTP','Peak')]}
def masterbus(x,gate=-1.85):
 # Bound on the oversampled stereo maximum per sample. Min. 3 ms
 # protection precedes each peak. Hold the hit, recover over the next 103 ms.
 ceiling=db(gate)
 n=len(x)
 z=np.empty(n,dtype=np.float32)
 nblock=R*6
 for i in range(0,n,nblock):
  l=max(0,i-64);h=min(n,i+nblock+64)
  overs=signal.resample_poly(x[l:h],4,1,axis=0)
  z[i:i+nblock]=np.max(abs(overs[(i-l)*4:(i+nblock-l)*4]).reshape(-1,8),axis=1)
 needed=np.maximum(dbv(z/ceiling),.0).astype('f')
 pad=nsec(.011);size=pad+1
 peakhold=maximum_filter1d(needed,size=size,mode='nearest')
 fast=uniform_filter1d(peakhold,nsec(.005),mode='nearest')
 slow=maximum_filter1d(fast,size=nsec(.101)+1,origin=nsec(.050),mode='nearest')
 release=uniform_filter1d(slow,nsec(.089),origin=nsec(.044),mode='nearest')
 shape=np.maximum(fast,release)
 return x*db(-shape[:,None]),{'max_reduction_dB':round(float(np.max(shape)),3),'active_percent':round(float(np.mean(shape>.1)*100),3)}
faders={
 '01_city':[(0,3.89),(6.98,3.24),(14,2.479),(24,2.956),(35.,2.913),(45.,1.9),(54.,1.428),(58,2.12),(62,1.717),(65.,.218),(73.83,1.9),(79.84,1.71),(94.,1.716),(101.,2.354),(107.,1.7),(111.,2.2),(115.5,2.135),(120.,1.21),(126.,1.51),(132.,1.62),(146.,.524),(150,1.873),(155.917,2.16),(157.773,3.326),(162.468,3.78),(164.48,1.846),(176,1.37),(183.,.971),(194.,1.13),(198.,1.51),(202.63,1.67),(204.1,3.94),(213.,3.9)],
 '02_rail':[(0,0),(42.,2.4),(46.941,1.43),(48.536,-.73),(50.244,-1.48),(56.368,-1.25),(58.312,-.26),(63.,.0),(80.,-.73),(82.621,-1.149),(84.,.541),(86.7,.92),(88.42,-.66),(93.6,1.12),(106.,1.281),(109.91,1.483),(115.,1.073),(117.,1.08),(121.2,.482),(125.,.678),(135.,.887),(141.,-.35),(145.6,-.914),(147.65,.185),(151.83,.927),(156.,1.73),(173.,1.461),(177.5,1.411),(182.,-.017),(183.97,-.836),(186.41,.7),(191.2,-.13),(194.,.315),(198.,1.344)],
 '03_hardware':[(0,1.41),(35.7,2.296),(38.04,1.297),(45.,1.986),(94.,1.99),(95.,2.212),(104.6,2.195),(124.,1.584),(128.,1.241),(133.,1.815),(141.,1.748),(158.,3.142),(170.4,.755),(172.81,1.81),(175.41,1.388),(179.,1.684)],
 '04_signals':[(0,.0),(25.9,3.58),(33.,2.787),(36.,.116),(40.76,-.382),(44.624,.117),(48.62,.991),(54.42,1.432),(57.26,.247),(60.,.0),(80.42,1.321),(86,.45),(95.,1.613),(97.,-.82),(101.6,-.82),(102.3,-.107),(125.,.821),(126.18,-.816),(131.14,-.698),(132.0,.1),(163.,.122),(163.823,-.855),(172.096,-.85),(172.75,.752)],
 '05_music':[(0,-1.42),(6.18,-1.1),(10.,-.4),(19.,.093),(26.14,.73),(30.,2.27),(35.,1.465),(57.041,-.173),(64.,-1.34),(69.,-.713),(77.,-.283),(103.,1.22),(106.,.312),(111.,-.754),(118.81,-1.082),(135.,.4),(139.,-.44),(145.6,-1.626),(149.,-1.23),(156.5,-.461),(176.8,-.4),(183.,-.91),(187.37,-1.137),(194.27,-.932),(198.,-.46),(202.11,-.11),(205.,.37),(211.,-1.786)]}
def ride_db(x,curve):
 # Raised-cosine interpolation avoids ticks at breakpoints.
 t=np.linspace(0,DURATION,round(DURATION*1000)+1)
 u=np.arange(len(x),dtype='f')/R
 return x*np.interp(u,t,db(ramp(t,curve,True))).astype('f')[:,None]
def report(x):
 rows=[]
 for s in shots:
  a=x[nsec(s.start):nsec(s.end)]
  m=np.mean(a,axis=1)
  corr=np.corrcoef(a.T)[0,1]
  rms_mid=dbv(rms(m));rms_both=dbv(rms(a))
  rows.append([s.id,s.name,s.start,s.end,round(float(rms_both),2),round(float(dbv(peak(a))),2),round(float(rms_mid-rms_both),2),round(float(corr),3)])
 with (root/'docs'/'声画复核'/'混音分镜.csv').open('w',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(['镜次','镜头','开始秒','结束秒','平均 dBFS','样本峰 dBFS','折叠单声道 dB','相关度'])
  w.writerows(rows)
def render():
 mixdown=track()
 for key,ride_ in faders.items():
  a=read(stems/(key+'.wav'));assert a.shape==(N,2)
  mixdown+=ride_db(a,ride_)
 x=filt(mixdown,26.,18600.,2)
 # Keep the sound image coherent in a small room. Centre only sub-bass below the train's first mode.
 side=signal.sosfiltfilt(sos(0,96.,2),.5*(x[:,0]-x[:,1]))*.738
 x[:,0]-=side;x[:,1]+=side
 x=fade(x,.417,1.347)
 stats={'first':loud(mixdown)}
 y=loud(x);stats['pre']=y
 gain=-18.7-y['integrated_LUFS']
 final,stats['limit']=masterbus(x*db(gain))
 stats['post']=loud(final);stats['gain']=gain
 print(stats,flush=True)
 assert stats['post']['max_dBTP']<=-1.69
 assert abs(stats['post']['integrated_LUFS']+18.7)<.317
 assert np.isfinite(final).all()
 tmp=dest/'pcm.part.wav'
 cmd=['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(R),'-i','-','-af','aresample=osf=s32:output_sample_bits=24:dither_method=triangular_hp','-c:a','pcm_s24le',str(tmp)]
 subprocess.run(cmd,input=final.astype('<f').tobytes(),check=True)
 dec=read(tmp);assert dec.shape==final.shape
 stats['readback_rms_error_dB']=round(float(dbv(rms(final-dec))),2)
 assert rms(final-dec)<.000002
 print('24bit',stats['readback_rms_error_dB'])
 tmp.replace(dest/(name+'.wav'))
 stats['length_samples']=len(dec);stats['rate']=R
 (dest/'print.json').write_text(json.dumps(stats,indent=2)+'\n')
 report(dec)
if __name__=='__main__':render()

