"""Shared 48 kHz sound stage. All event times in film seconds.
A track is an interleaved stereo numpy array. Gains are relative to full scale.
"""
from pathlib import Path
import sys,math,json,subprocess,os
from functools import lru_cache
import numpy as np
from scipy import signal
from scipy.io import wavfile
from scoreboard import shots,travel,open_fraction,DURATION,FPS
root=Path(__file__).resolve().parents[1]
audio=root/'audio'
stems=audio/'cinema'/'stems'
stems.mkdir(parents=True,exist_ok=True)
R=48000
N=int(R*DURATION)
T=2.*np.pi
def db(d):return 10.**(d*.05)
def dbv(a):return 20.*np.log10(np.maximum(1.e-10,a))
def nsec(t):return round(t*R)
def rms(x,axis=None):return np.sqrt(np.mean(x*x,axis=axis,dtype=np.float64))
def peak(x):return np.max(np.abs(x))
def times(d):return np.arange(nsec(d),dtype=np.float64)/R
def roll(u):
 a=np.clip(u,0.,1.)
 return a*a*(3.-2.*a)
def edge(u,attack,release,length=None):
 if length is None:length=(len(u)-1)/R
 return roll(u/max(attack,1.e-5))*roll((length-u)/max(release,1.e-5))
def ramp(u,points,ease=False):
 t,v=zip(*points)
 if not ease:return np.interp(u,t,v)
 x=np.interp(u,t,np.arange(len(t)))
 lo=np.floor(x).astype('int32')
 v=np.array(v);a=v[lo]
 return a+roll(x-lo)*(v[np.minimum(lo+1,len(v)-1)]-a)
def phase(fr,init=0.):
 return init+np.cumsum(fr,dtype='float64')*(T/R)
def random_curve(rng,u,hz,m=1.):
 p=rng.normal(size=round(len(u)*hz/R)+3)
 t=np.arange(len(p))/hz+u[0]
 a=np.interp(u,t,p)
 return a*m
@lru_cache(maxsize=256)
def sos(lo=0,hi=0,n=2):
 low=lo and lo>0
 high=hi and hi<R*.485
 if low and high:c=(lo,hi);kind='bandpass'
 elif low:c=lo;kind='highpass'
 elif high:c=hi;kind='lowpass'
 else:return None
 return signal.butter(n,c,kind,fs=R,output='sos')
def filt(x,lo=0,hi=0,n=2):
 b=sos(lo,hi,n)
 if b is None:return x
 return signal.sosfilt(b,x,axis=0).astype('f')
def norm(x,mode='rms'):
 y=peak(x) if mode=='peak' else rms(x,axis=0)
 return x/np.maximum(y,1.e-10)
def grain(rng,length,low,high,stereo=False,n=2):
 mono=rng.standard_normal(size=length if not stereo else (length,2),dtype='f')
 return norm(filt(mono,low,high,n)).astype('f')
def pink(rng,length,lo=41.,hi=12035.,stereo=False):
 x=rng.standard_normal(length if not stereo else (length,2),dtype='f')
 y=signal.lfilter([.049922035,-.095993537,.050612699,-.004408786],[1,-2.494956002,2.017265875,-.522189400],x,axis=0)
 return norm(filt(y,lo,hi)).astype('f')
def pan_gains(p):
 theta=np.clip((np.asarray(p)+1.)*(np.pi/4.),.001,np.pi/2.-.001)
 return np.cos(theta),np.sin(theta)
def stereo(x,width=.8,p=0.):
 if x.ndim==1:y=x;z=x
 else:
  a=.5*(x[:,0]+x[:,1]);b=.5*(x[:,0]-x[:,1])*width
  y=a+b;z=a-b
 g,h=pan_gains(p)
 return np.column_stack((g*y,h*z)).astype('f')
def track(d=DURATION):return np.zeros((nsec(d),2),dtype='f')
def mix(dst,at,x,g=1.,p=0.,width=1.):
 off=nsec(at);i=max(0,-off);j=min(len(x),len(dst)-off)
 if j<=i:return
 if x.ndim==1 or width!=1. or np.ndim(p)>0 or p!=0.:
  x=stereo(x,width,p)
  if np.ndim(x)==2 and np.ndim(g)==0:g=float(g)
 if np.ndim(g)>0:g=np.asarray(g[i:j],dtype='f')[:,None]
 dst[off+i:off+j]+=x[i:j]*g
def fade(x,a,b):
 y=edge(np.arange(len(x),dtype='f')/R,a,b).astype('f')
 return x*(y[:,None] if x.ndim>1 else y)
def ride(x,t0,points,smooth=False,decibels=True):
 v=np.arange(len(x),dtype='f')/R+t0
 a=ramp(v,points,smooth).astype('f')
 if decibels:a=db(a)
 return x*(a[:,None] if x.ndim>1 else a)
def write(path,x):
 path=Path(path)
 path.parent.mkdir(parents=True,exist_ok=True)
 assert np.all(np.isfinite(x))
 path2=path.with_suffix('.part')
 wavfile.write(path2,R,x.astype('f'))
 path2.replace(path)
 print('WAV',path.name,round(len(x)/R,4),'peak %.2f rms %.2f dBFS'%(dbv(peak(x)),dbv(rms(x))),flush=True)
def stem(key,x):
 assert x.shape==(N,2)
 write(stems/(key+'.wav'),x)
def read(path):
 if str(path).endswith('.wav'):
  rate,x=wavfile.read(path)
  if x.dtype.kind=='i':x=x.astype('f')/float(-np.iinfo(x.dtype).min)
  if rate!=R:
   divisor=math.gcd(rate,R)
   x=signal.resample_poly(x,R//divisor,rate//divisor,axis=0)
  return x.astype('f')
 out=subprocess.run(['ffmpeg','-threads','1','-v','error','-nostdin','-i',str(path),'-ar',str(R),'-ac','2','-f','f32le','-'],check=True,capture_output=True)
 return np.frombuffer(out.stdout,dtype='<f4').reshape(-1,2)
# Sharp early arrivals preserve direction. Later reflections are darker and diffuse.
# The decay parameters are design estimates, not measured impulse responses.
spaces={
 # T60, first reflection, early taps (milliseconds with signed side bias), high cut
 'track':(.89,.023,[(29,.44,-.36),(51,.18,.68),(58,-.23,.13),(73,.211,-.7),(96,.22,.7),(124,-.137,.3)],4730),
 'street':(.642,.014,[(16,.36,.35),(23,.32,-.48),(41,-.27,.6),(49,.15,-.26),(71,.081,-.6)],5880),
 'passage':(1.18,.013,[(15,.43,.36),(28,.347,-.57),(31,-.25,.72),(47,.344,-.271),(59,-.11,.15),(79,.15,-.68)],4760),
 'toei':(1.73,.015,[(16,.39,-.43),(21,.26,.71),(42,.28,.39),(47,-.203,-.6),(67,.217,-.22),(82,.161,.54),(112,-.141,.81)],4960),
 'metro':(1.36,.009,[(11,.414,-.41),(18,.199,.62),(24,-.279,.21),(39,.238,-.51),(56,.206,.36),(72,-.17,-.7),(102,.141,.61)],4480),
 'cabin':(.389,.0038,[(4.7,.412,.19),(7.8,.375,-.39),(10.1,-.243,.59),(13.4,.206,.31),(21.4,.13,-.56),(27.5,.087,.46)],6910),
 'river':(1.19,.057,[(61,.19,.24),(109,.31,-.57),(149,-.143,.27),(192,.225,-.33),(301,.077,.55)],3740),
 'bridge':(1.66,.044,[(57,.16,-.3),(88,.31,.66),(139,.093,-.45),(181,.16,.77),(257,-.082,.6)],4280),
 'score':(3.26,.023,[(27,.21,.31),(34,.281,-.51),(43,.186,.57),(51,-.152,.22),(68,.187,-.27),(83,.133,.53),(112,.091,-.64)],8624)}
@lru_cache(maxsize=32)
def room(name):
 rt,pre,taps,hf=spaces[name]
 u=times(rt*1.11+pre);r=np.random.default_rng(4735+sum((i+1)*ord(c) for i,c in enumerate(name)))
 h=track(len(u)/R)
 for t,a,p in taps:
  for j,g in enumerate(pan_gains(p)):
   ii=nsec(t*.001+(j-.5)*p*.000546)
   h[ii,j]+=a*g
 e=filt(h,83,hf)
 tail=track(len(u)/R)
 dr=u-pre
 for j,(lo,hi,k,scale) in enumerate(((96,450,1.09,.36),(324,1960,.93,.73),(1950,hf,.59,.48))):
  s=grain(r,len(u),lo,hi,True)
  y=roll(dr/(.018+rt*.011))*np.exp(-6.91*dr/(rt*k))
  tail+=s*(y[:,None]*scale)
 tail/=np.maximum(np.sqrt(np.sum(tail**2,axis=0)),.00001)
 e/=np.maximum(np.sqrt(np.sum(e**2,axis=0)),.00001)
 hv=e*(.36 if name=='score' else .743)+tail*(.906 if name=='score' else .628)
 return hv.astype('f')
def diffuse(x,name):
 if x.ndim==1:x=np.column_stack((x,x))
 h=room(name)
 folded=x*.74+x[:,::-1]*.26
 return np.column_stack([signal.oaconvolve(folded[:,j],h[:,j]) for j in range(2)]).astype('f')
def in_space(dst,t,x,name,send=.32,dry=1.,end=None):
 mix(dst,t,x,dry)
 if send and name:
  wet=diffuse(x,name)
  if end is not None:
   wet=fade(wet[:max(0,nsec(end-t))],.002,.089)
  mix(dst,t,wet,send)
def room_event(dst,t,x,name,g=1.,p=.0,send=.32,width=.85):
 y=stereo(x,width,p)
 in_space(dst,t,y,name,send*g,g)

