"""Thin rhythm guide, for the blocking pass alone. Figures are placeholders."""
from scoreboard import *
import numpy as np
from scipy.io.wavfile import write
from scipy.signal import butter,sosfilt
R=24000
rng=np.random.default_rng(262)
out=np.zeros(DURATION*R)
def tone(s,d,f,level=.1,g=0,dec=1):
 n=int(d*R);i=int(s*R);u=np.arange(n)/R
 if f:wave=np.sin(2*pi*(u*f+.5*g*u**2))
 else:wave=sosfilt(butter(2,g,fs=R,output='sos'),rng.standard_normal(n))
 env=np.minimum.reduce([np.ones(n),u*85,(d-u)*17])*np.exp(-dec*u/d)
 out[i:i+n]+=wave*env*level
for a,b in [(0,63),(63,80),(80,109),(109,147),(147,156),(156,184),(184,203),(203,213)]:
 tone(a,b-a,0,.062,240 if a>60 and b<148 else 650,.05)
for s in [2.02,4.73,18.56,72.4,205.9,208.63]:
 tone(s,.32,971,.056,2174,7)
for s in np.arange(26.25,58.7,.49):
 tone(s,.44,935,.048 if s<40 else .106,0,3.2)
for i in (37.25,95,102,125.1,131.3,172.8):
 tone(i,1.74,0,.095,2700,.42);tone(i+1.78,.24,0,.35,727,7)
for i,ds in ((42.35,9),(106.05,3),(135.8,11),(177.5,9)):
 tone(i,ds,396,.051,65);tone(i,ds,0,.188,276,.2)
for a,b in ((48.2,57),(84,94),(116,124),(148,156),(180,195)):
 for s in np.arange(a,b,.78):
  tone(s,.27,0,.31,480,6);tone(s+.17,.22,0,.32,555,5)
for begin,length in [(34.6,2.6),(99.3,2.3),(126.13,5.04),(163.91,8.07)]:
 for j,n in enumerate([74,81,78,74,79,78,74,71,69,74]):
  tone(begin+j*length/10,length*.184,440*2**((n-69)/12),.094,0,3.6)
for s in [8,17,54,64,73,103,111,139,148,156,181,190,197,204]:
 for n in [45,52,59,62]:
  tone(s+.06*(n-45),6,440*2**((n-69)/12),.019,0,3)
write(Path(__file__).resolve().parents[1]/'work/animatic/temp.wav',R,(out*26000).astype('int16'))
