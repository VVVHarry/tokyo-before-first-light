"""御茶ノ水 二番線・ジェントルトレイン. Post-production performance from the P32 TR40 passage.
No part of a field recording or of the source CD is included in the synthesis.
"""
import sys,math,json
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy import signal
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'pipeline'))
from departures import N,hz,mido,impulse
from acoustics import R,T,fade,nsec,norm,db
NAME='M20_TR40_Gentle-Train'
LENGTH=7.08
def notes():
 # Lower broken triads and upper reeds have different onsets and different note-off times.
 # Written in eighth-note units at 114 quarter notes per minute.
 dt=30./114.
 for j,p,g,gate in [(0,76,92,1.77),(2,81,96,.95),(3,80,95,.946),(4,76,95,.96),(5,73,91,.96),
      (6,78,88,1.83),(8,83,95,.93),(9,81,87,.90),(10,80,90,.91),(11,78,95,.96),
      (12,80,88,1.77),(14,88,94,.91),(15,86,97,.95),(16,85,98,.94),(17,83,99,.91)]:
  yield N(j*dt+.007,p,gate*dt,g,0)
 for j,p,v in [(0,57,88),(1,61,93),(2,64,87),(6,62,84),(7,66,89),(8,69,82),(12,64,84),(13,68,86),(14,71,87)]:
  yield N(dt*j+.010,p,(5.78-j%6)*dt,v,1)
 # Last spread chord, low notes precede the upper octave.
 for t,p,g,d in [(4.704,69,72,.78),(4.718,73,81,.74),(4.787,76,91,.88),(4.863,81,94,.84)]:
  yield N(t,p,d,g,2)
def play_note(note,rng):
 f=hz(note.n);gate=note.d
 lead=note.ch==0
 arp=note.ch==1
 t=np.arange(nsec(gate+1.72))/R
 release=np.maximum(t-gate,0)
 depth=.0031 if not arp else .00078
 # Twin oscillators. The upper voice carries a slow chorus and an octave with a soft pitch scoop.
 lam=.82*rng.uniform(-1,1)
 vib=(np.sin(2*np.pi*5.96*t+lam)-np.sin(lam))/(2*np.pi*5.96)
 env=(1-np.exp(-t/(.0109 if not arp else .0092)))**1.38
 env*=np.exp(-np.minimum(t,gate)/(.639 if note.ch==2 else (.474 if lead else .494))-release/(.438 if note.ch==2 else (.231 if lead else .227)))
 if lead:env*=.947+.048*np.cos(2*np.pi*5.53*t+lam)
 y=np.zeros_like(t)
 if arp:
  parts=[(1.,1.,.0),(2.,.128,1.45),(3.,.045,1.92),(4.,.157,1.18),(5.,.048,2.99),(6.,.035,2.91),(8.,.025,3.5)]
  weight=1.201
 else:
  parts=[(1.,1.,.0),(2.,.723,1.64),(3.,.039,1.64),(4.,.26,2.6),(5.,.065,2.18),(7.,.053,2.71),(8.,.021,2.33)]
  weight=1.031 if lead else .93
 for m,level,loss in parts:
  if f*m>=9800:continue
  if m==2:level*=np.interp(f,[430,661,828,987,1350],[.71,1.33,1.,.9,.76])
  if note.ch==2 and m>=2:level*=.77
  if note.n==76 and lead and m==2:level*=1.092
  if arp and m>1:detune=.0013
  else:detune=.0045 if m>=2 else -.0008
  g=1+detune+lam*.00077
  a0=t*g+depth*vib-.00024*(1-np.exp(-t/.024))
  a1=t*(g+.00315)+depth*.82*np.sin(29.45*t+lam+.72)/29.45
  att=2*np.pi*m*f
  angle=rng.uniform(0.,2*np.pi)
  osc=np.sin(att*a0+angle)+.43*np.sin(att*a1+1.18*angle)
  if lead and m in (1.,2.,4.):
   # The high B needs some body after its first 30 ms. The opening E uses a clearer octave.
   settle=1.-np.exp(-(t/.043)**2)
   if m==1.:
    hold={73:1.5,76:.8,78:2.4,80:.65,81:1.,83:4.85,85:2.85,86:1.46}.get(note.n,0.)
    tip={73:-2.6,76:-1.35,80:-.59,83:2.36,85:1.36}.get(note.n,.0)
    if note.n==81:tip,hold=(-1.63,2.37) if note.t<1. else (.89,0.)
   elif m==2.:
    tip,hold={73:(.46,1.74),76:(-.7,-.8),78:(.4,.0),80:(-.5,-.74),81:(.5,-2.31),83:(-1.45,-1.97),86:(.0,.93)}.get(note.n,(0.,0.))
    if note.t<.05:tip,hold=2.91,3.79
   else:
    tip,hold={73:(2.,0.),76:(1.1,-1.34),83:(.7,-.6)}.get(note.n,(-.25,-1.45))
   level=level*10.**((tip+(hold-tip)*settle)*np.exp(-np.maximum(0.,t-.14)/.124)*(0.58/20.))
  y+=osc*level*np.exp(-t*loss)
 breath=signal.sosfilt(signal.butter(2,[850,5800],fs=R,output='sos',btype='bandpass'),rng.normal(size=len(t)))
 y+=breath*(.173*np.exp(-t/.011)+.0011)
 # The hollow attack sits outside the chorus envelope and dies away independently.
 bite=np.sin(2*np.pi*f*(t+.00016*(1.-np.exp(-t/.013)))+.25)
 bite+=.27*np.sin(2*np.pi*f*4.008*t+.41)
 bite+=.063*signal.sosfilt(signal.butter(2,320.,fs=R,output='sos'),rng.normal(size=len(t)))
 # The brittle high octave is apparent for the first few dozen milliseconds.
 edge=.55*np.sin(2*np.pi*f*2.011*t+.17)+.24*np.sin(2*np.pi*f*4.027*t+.3)
 edge+=.07*np.sin(2*np.pi*f*1.975*t+.91)
 knock=(bite*.40+(.74 if lead else .30)*edge+.118*breath)*np.exp(-t/.032)*(1-np.exp(-t/.0031))
 if lead:
  ping=np.sin(T*f*2.003*t+.41)+.59*np.sin(T*f*3.998*t+.28)
  knock+=0.25*ping*np.exp(-t/.020)*(1.-np.exp(-t/.0017))
 if arp:
  # A short mechanical resonance with a different pitch from the sustaining note.
  knock+=.083*np.sin(2*np.pi*(102+f*.080)*t)*np.exp(-t/.045)*(1-np.exp(-t/.005))
 if note.ch==2:knock*=.86
 return (y*env+knock)*(note.v/90.)**1.55*weight

def render(events):
 rng=np.random.default_rng(19980720)
 a=np.zeros(nsec(LENGTH))
 for nt in events:
  i=nsec(nt.t);z=play_note(nt,rng)
  n=min(len(a)-i,len(z));a[i:i+n]+=z[:n]
 ir=impulse(290154,1.893,6380)*.662
 for shift,amp in [(0.,1.),(.024,.168),(.047,.086),(.093,.082),(.144,-.091),(.203,.064)]:
  ir[nsec(shift)]+=amp
 y=signal.fftconvolve(a,ir)[:len(a)]
 y=signal.sosfilt(signal.butter(2,[120.,7500.],btype='bandpass',fs=R,output='sos'),y)
 y=np.tanh(.108*y)
 anchors=[0,80,145,192,220,298,410,521,600,693,864,1000,1210,1440,1790,2110,2680,3360,3900,5100,6500,9600,24000]
 curve=[-4.0, 0.293, 0.585, -1.603, -1.86, 1.472, 0.788, -2.603, 2.69, -0.325, 1.026, -5.258, 1.23, -0.992, -0.382, -1.199, -0.759, 0.451, 1.359, 4.239, 4.802, -1.0, -3.0]
 y=signal.fftconvolve(y,signal.firwin2(1641,anchors,db(np.array(curve)),fs=R),mode='same')
 y=fade(y,.004,.207)
 return y*(.769/np.max(np.abs(y)))

def export(folder):
 folder.mkdir(parents=True,exist_ok=True)
 events=list(notes())
 wav=folder/(NAME+'.wav');mid=wav.with_suffix('.mid')
 assert not wav.exists() and not mid.exists()
 y=render(events)
 wavfile.write(wav,R,(y*32767).round().astype('<i2'))
 m=mido.MidiFile(type=1,ticks_per_beat=960)
 tempo=mido.bpm2tempo(114)
 tr=m.add_track('TR40 Ochanomizu M20')
 tr.append(mido.MetaMessage('set_tempo',tempo=tempo,time=0))
 for key,program in enumerate((73,4,11)):
  tr=m.add_track(['Chorus lead','Broken chords','Final roll'][key])
  tr.append(mido.Message('program_change',channel=key,program=program,time=0))
  control=[]
  for z in events:
   if z.ch!=key:continue
   for stamp,vel in ((z.t,z.v),(z.t+z.d,0)):
    control.append((int(round(mido.second2tick(stamp,m.ticks_per_beat,tempo))),vel,z.n))
  prev=0
  for tick,v,pitch in sorted(control):
   tr.append(mido.Message('note_on' if v else 'note_off',channel=key,note=pitch,velocity=v,time=tick-prev));prev=tick
 m.save(mid)
 real=[];t=0.
 for msg in mido.MidiFile(mid):
  t+=msg.time
  if msg.type=='note_on' and msg.velocity:real.append((t,msg.note,msg.velocity,msg.channel))
 score=sorted((z.t,z.n,z.v,z.ch) for z in events)
 assert len(real)==len(score)
 for u,v in zip(real,score):assert u[1:]==v[1:] and abs(u[0]-v[0])<.00029
 return dict(length=LENGTH,events=len(events),notes_per_channel=[sum(z.ch==k for z in events) for k in (0,1,2)],
  tempo_bpm=114,peak=float(np.max(abs(y))),midi_last_time=t,max_note_on_error_s=max(abs(u[0]-v[0]) for u,v in zip(real,score)))
if __name__=='__main__':
 assert len(sys.argv)==2 and not sys.flags.optimize
 print(export(Path(sys.argv[1])))
