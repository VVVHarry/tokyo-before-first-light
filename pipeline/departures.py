"""P29 JC03 and P32 M20. Individual note timing and synthesis, no sampled audio."""
import sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'work/pylibs'))
import mido
import numpy as np
from scipy import signal
from scipy.io import wavfile
from dataclasses import dataclass
dest=root/'audio'/'departures'
R=48000
@dataclass
class N:
 t:float
 n:int
 d:float
 v:int
 ch:int
def jc03():
 # Piano roll, 4 pulses per beat. Ritardando starts at 54.4 seconds.
 groups=[[63,59],[66],[71],[70],[71],[59],[66,61],[63],[64],[68],[73,61],[71],[70,66],[68],[70,64],[66],[66,62],[69],[74],[73],[74],[62],[69,64],[66],[67],[71],[76,64],[74],[73,69],[71],[73,57],[69],[74,62],[69],[67],[69],[66]]
 times=[.1875*i for i in range(30)]+[5.675,5.892,6.125,6.355,6.588,6.813,7.053,7.31]
 for i,g in enumerate(groups):
  for j,p in enumerate(g):
   yield N(times[i],p,(times[i+1]-times[i])*.925,92+(4 if len(g)>1 else 0)-(4 if j else 0),j)
def m20():
 # TR40. Bouncy 2:1 subdivison over syncopated chords.
 lead=[71,72,73,74,72,71,69,67,66,67,69,72,73,70,69,67,66,69,72,76,74,66,79,79]
 times=[.33*(i//2)+.22*(i%2) for i in range(22)]+[3.85,4.59,4.86]
 for i,p in enumerate(lead):
  yield N(times[i],p,min(.116 if i>=22 else .155,(times[i+1]-times[i])*.88),89+(3 if i%2==0 else -3),0)
 for t,d,bass,g in [(0,.237,43,[59,62,64,67]),(.66,.203,47,[55,64,67]),(1.32,.16,48,[55,60,64,69]),(1.98,.185,49,[58,64,67,70]),(2.64,.386,50,[57,60,64,69]),(3.30,.416,50,[57,60,64,66]),(3.85,.164,43,[62,64,67,71,74]),(4.17,.112,43,[55,62,64,67,71]),(4.59,.108,43,[62,64,67,71,74])]:
  yield N(t,bass,d*1.1,(41 if t==4.17 else (64 if bass in [43,47] else 46)),2)
  for p in g:yield N(t+.008,p,d,(29 if t==4.17 else (40 if p not in [60,64,67] else 50)),1)
def midi(name,notes,programs=(10,10,32)):
 m=mido.MidiFile(type=1,ticks_per_beat=960)
 h=m.add_track(name)
 h.append(mido.MetaMessage('set_tempo',tempo=500000,time=0))
 for ch in sorted(set(n.ch for n in notes)):
  tr=m.add_track(['Lead','Voicing','Bass'][ch])
  tr.append(mido.Message('program_change',channel=ch,program=programs[ch],time=0))
  events=[]
  for n in notes:
   if n.ch==ch:events.extend([(round(1920*n.t),n.v,n.n),(round(1920*(n.t+n.d)),0,n.n)])
  prev=0
  for t,v,n in sorted(events):
   tr.append(mido.Message('note_on' if v else 'note_off',channel=ch,note=n,velocity=v,time=t-prev))
   prev=t
 m.save(dest/(name+'.mid'))
 z=mido.MidiFile(dest/(name+'.mid'))
 assert sum(msg.type=='note_on' for msg in z)==len(notes)
 print(name,len(notes),z.length)
jr='JC03_JR-SH2-1';metro='M20_TR40_Gentle-Train'
if __name__=='__main__':
 midi(jr,list(jc03()));midi(metro,list(m20()),(9,0,32))
def hz(n):return 440*2**((n-69)/12)
def voice(note,city,rng):
 p=note.n;d=note.d;ch=note.ch
 f=hz(p)
 t=np.arange(round((d+(.94 if city=='M' else 1.43))*R))/R
 rel=np.maximum(t-d,0)
 # The amp envelope, bell strike, and remaining partial detuning are independent.
 # Two operators which subtly phase against one another supply the twin partial.
 snd=np.zeros_like(t)
 if city=='J':
  # Yamaha-like metallic bell. Energy concentrates on 1, 2, 4 and the short 14th.
  parts=[(1.,1.,.35,.205,-3),(2.,.848,.331,.318,12),(4.,.60,.164,.123,8),
         (6.,.247,.087,.068,10),(8.,.295,.102,.085,0),(10.,.328,.061,.068,6),
         (12.,.124,.041,.033,11),(14.,.434,.097,.06,1),(16.,.208,.097,.046,0),(18.,.072,.05,.03,4)]
  for mult,v,decay,release,tune in parts:
   if f*mult>10200:continue
   pitch=f*mult*2**((tune+rng.uniform(-2,2))/1200)
   # Detune is wider in upper partials. Low sideband retains energy in release.
   theta=2*np.pi*(pitch*t+.00064*pitch*(1-np.exp(-t/.061)))
   phi=rng.uniform(-.18,.18)+.41*np.sin(2*np.pi*4.6*t+.4)
   mod=.075*np.sin(2*np.pi*f*2*t)*np.exp(-t/.05)
   e=(1-np.exp(-t/.0019))*np.exp(-np.minimum(t,d)/decay-rel/release)
   snd+=v*e*(np.sin(theta+phi+mod)+.42*np.sin(theta*.9887+.14-phi))
  snd*=.87 if p>=71 else 1
 else:
  if ch==0:
   # Struck tine plus a reed attack, warm foundation and a distinct upper octave.
   # Pitch is a little sharp early; vibrato does not start at full depth.
   parts=[(1,.96,.129,.106),(2,1.19,.117,.094),(3,.42,.08,.078),(4,.82,.117,.07),
      (5,.27,.105,.07),(6,.392,.09,.056),(7,.21,.071,.046),(8,.261,.05,.045),
      (9,.147,.041,.029),(10,.7,.037,.045),(12,.17,.026,.02),(14,.092,.02,.02)]
   factor=1.
  elif ch==1:
   parts=[(1,1.,.32,.053),(2,.42,.156,.06),(3,.259,.109,.048),(4,.18,.096,.045),(5,.1,.05,.04),(6,.09,.05,.04),(9,.07,.03,.04)]
   factor=.774
  else:
   parts=[(1,1.,.227,.038),(2,.487,.157,.045),(3,.215,.1,.036),(4,.102,.087,.044),(5,.102,.08,.04)]
   factor=.755
  for mult,v,decay,release in parts:
   if f*mult>9650:continue
   pitch=f*mult*(1+.000022*mult*mult)
   theta=2*np.pi*pitch*(t+.00088*(1-np.exp(-t/.067))+.000114*np.sin(t*33))
   phi=.247*np.sin(2*np.pi*5.9*t-.84)
   e=(1-np.exp(-t/(.0021 if ch!=2 else .0067)))*np.exp(-np.minimum(t,d)/decay-rel/release)
   snd+=v*e*(np.sin(theta+phi)+.5*np.sin(.9815*theta-.18-phi))
  snd*=factor
 # Faint felt/tine broadband transient with its own key damper.
 snd+=rng.standard_normal(len(t))*.10*np.exp(-t/.0071)*(1-np.exp(-t/.00065))
 return snd*(note.v/90)**1.22
def impulse(seed,length,damping):
 rng=np.random.default_rng(seed)
 t=np.arange(round(length*R))/R
 h=rng.standard_normal(len(t))*np.exp(-t*6.9/length)*(1-np.exp(-t/.028))
 h=signal.sosfilt(signal.butter(2,damping,fs=R,output='sos'),h)
 h/=np.linalg.norm(h)
 return h
def play(notes,city):
 rng=np.random.default_rng(73110)
 n=int(R*(9.21 if city=='J' else 6.03))
 x=np.zeros(n)
 for note in notes:
  a=round(note.t*R)
  v=voice(note,city,rng)[:n-a]
  x[a:a+len(v)]+=v
 # Electronic diffusion in vintage station jingle memory, independent of platform acoustics.
 h=impulse(33,3.125 if city=='J' else 1.48,7150)
 ir=h*(1.08 if city=='J' else .747)
 for ms,w in [(0,1),(19,.191),(37,.124),(62,.155),(107,-.073)]:
  ir[round(ms*.001*R)]+=w
 x=signal.fftconvolve(x,ir)[:len(x)]
 x=signal.sosfilt(signal.butter(2,[68,8300],btype='bandpass',fs=R,output='sos'),x)
 x=np.tanh(x*.109)
 # Broad curves model the keyboard output stage and bell resonances.
 anchors=[0,90,182,230,305,372,478,580,786,970,1215,1620,2090,2790,3740,5340,7850,14400,24000]
 curve=([0,0,-1.8,-2.35,-1.1,1.87,1.67,.16,-1.1,-1,.72,0,0,.91,.96,2.06,.91,-2,-4]
        if city=='J' else [0,-.4,-1.1,-1.64,-2.14,-.2,-.3,-.14,1.42,.82,.92,-.48,-.59,-1.02,1.36,1.71,.67,-2,-4])
 flt=signal.firwin2(1401,anchors,10**(np.array(curve)/20),fs=R)
 x=signal.fftconvolve(x,flt,mode='same')
 x[-int(.29*R):]*=np.cos(np.linspace(0,np.pi/2,int(.29*R)))**2
 return x
def export():
 for name,city,notes in [(jr,'J',list(jc03())),(metro,'M',list(m20()))]:
  x=play(notes,city)
  x=x*.783/np.max(abs(x))
  wavfile.write(dest/(name+'.wav'),R,(x*32767).round().astype(np.int16))
  print(name, len(x)/R,20*np.log10(np.mean(x*x)**.5))
if __name__=='__main__':export()
