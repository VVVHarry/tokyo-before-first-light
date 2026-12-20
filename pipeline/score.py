"""水脈 • an original through-composed chamber score for the 213 s cut.
The interval between the first two drops is a slow bar of 6/8. Bowed celli,
clarinet and flute pick up fragments of the upright's first phrase. The chimes
carry two interludes by themselves. This file does not contain station tunes.
"""
from acoustics import *
import re,csv
from dataclasses import dataclass
sys.path.insert(0,str(root/'work/pylibs'))
import mido
@dataclass
class Event:
 part:str
 time:float
 midi:int
 hold:float
 velocity:int
 cue:int
seq=[]
parts=['piano','bow','reed','air','plucked']
def midi(n):
 return (int(n[-1])+1)*12+'C D EF G A B'.index(n[0])+n.count('#')-n.count('b')
def note(part,t,n,hold,v=50):
 if n=='-':return
 seq.append(Event(part,t,midi(n),hold,v,cue))
def phrase(part,base,unit,s,vel=54):
 # offset in local pulses / pitch / duration in pulses / optional dynamic delta.
 for a in s.split():
  g=a.split('/')
  note(part,base+float(g[0])*unit,g[1],float(g[2])*unit,vel+(int(g[3]) if len(g)>3 else 0))
def chords(base,step,rows,vel=45,rates=(0.,.084,.212),sustain=.93):
 for j,notes in enumerate(rows):
  offset=0
  if isinstance(notes,tuple):notes,offset=notes
  for k,letter in enumerate(notes.split()):
   dt=rates[k%len(rates)]+(.016 if j%3==1 else -.011 if j%3==2 else 0)
   note('piano',base+step*j+dt,letter,max(.18,step*sustain-dt),vel+offset+(2 if k==0 else -2*k))
def compose():
 global cue
 seq.clear()
 # I. The bell interrupts the fourth of the rocking figures.
 cue=1
 z=4.73;b=2.71
 phrase('piano',z,b/6,'0.06/E5/5.2/-13 4.2/B4/3.4/-10 6.18/G4/2.88 8.9/B4/2.06/-4 10/F#4/3.6/-7 12.14/E4/4.6/1 15.1/D4/2.2/-6 16.98/B3/4/-5 19.7/F#4/2.95/-6 22.78/A4/2.97/-7 24.13/G4/4.61/4 27.44/E5/2.44/-5 29/B4/3.75/-7 31.18/A4/3.8/-3 34.47/G4/2.08/-7 36.1/F#4/3.9/3 39.04/E4/6.2/-3 43.09/F#4/2.09/-11',54)
 chords(z+b,b,['E2 B2 D3','G2 D3 A3','D2 A2 E3','C#2 E3 B3',('C2 G2 D3',3),'G2 D3 B3','A2 E3 C#4'],42,(0,.345,.917))
 phrase('bow',6.9,1,'0/B2/5.76/-11 5.29/A2/2.52/-7 7.48/E3/3.79/-4 10.57/G3/2.93/-7 13.03/F#3/1.53/-4 14.25/D3/4.15/-8',49)
 phrase('reed',13.166,1,'0/E4/1.51/-9 1.306/D4/1.87/-6 3.064/B3/3.26/-6 6.545/B3/.91/-8 7.26/C#4/1.08/-8 8.03/E4/2.98/-6',45)
 # The boom has descended. Two bare string pulses answer the bell from inside the train.
 phrase('plucked',29.226,.49,'0/B2/.71/-8 3/F#3/.75/-5 4/B3/.8/-4 7/E3/.89/-1 9/F#3/.77/-6',49)
 # II. A warmer answer at the river, passed between woodwinds.
 cue=2
 z=58.72;b=2.756
 phrase('bow',z,1,'-.78/E2/4.13/-5 2.86/A2/2.87 5.09/D3/4.832/4 9.72/F#3/3.03/-1 12.37/E3/1.259/-4 13.48/B2/3.3/-3 16.21/A2/3.17/-4 18.97/B2/2.02/-9',46)
 chords(z,b,[('E3 B3',-5),'A2 E3 G3','D2 A2 F#3','F#2 D3 A3',('G2 D3 F#3',6),'B2 F#3 A3','A2 E3 D4',('G2 D3 A3',-4)],46,(.0,.132,.531),.998)
 phrase('piano',z,b/6,'2.19/F#4/4.15/-9 4.99/E4/1.93/-8 6.1/D4/4.4/-5 9.05/B3/2.87/-5 12.05/A4/3.5/9 15.35/E5/2.56/4 17.16/C#5/3.03 20.01/B4/3.9/3 22.6/A4/1.49/-7 24.04/F#4/4.85 26.41/D5/2.52/-2 28/A4/2/-3 30.25/D4/4/-4 33.19/E4/3.81/-5 36.04/C#4/3.6/-4 39.15/B3/4.2/-8 42.55/A3/4.1/-11',54)
 phrase('air',64.056,1,'0/F#5/1.77 1.614/E5/1.42/-2 2.86/C#5/1.44/-4 4.036/B4/2.24/-2 6.114/A4/1.34/-4 7.07/F#4/1.73/-8',49)
 phrase('reed',66.58,1,'0/F#4/2.75/-5 2.53/E4/3.07/2 5.37/D4/1.69 6.78/C#4/1.49/-2 8.006/A3/3.86/-6',48)
 phrase('plucked',63.966,b/6,'0/D3/1.3 3/A3/.9/-5 6/F#3/1.2 10/C#4/.86/-8 12/G2/1.22/-4 15/D3/1/-6 18/B2/2/-9',50)
 # III. White grab handles. Fragments separated by motor rests, with no harmony under the jingle.
 cue=3
 z=97.314
 phrase('piano',z,1,'6.585/F#4/3.76/-4 8.071/B4/2.44/-6 8.83/D5/1.72/-2 10.633/C#5/1.803/-7 12.41/F#4/3.001 14.26/D4/1.915/-6 16.01/E4/4.087/-7 19.11/B3/3.452/-10',50)
 phrase('piano',103.89,1,'0/B2/2.942/-1 .137/A3/2.74/-5 2.92/D3/2.7/-3 3.113/A3/2.43/-9 5.753/G2/3.27 5.9/D3/3/-6 6.134/B3/2.4/-5 9.41/E3/4.9/-7 9.81/B3/3.16/-11',45)
 phrase('bow',104.24,1,'0/B2/5.81/-6 5.318/G2/2.341/-4 7.397/A2/1.93/-6 8.924/B2/5.1/-8',45)
 phrase('air',109.32,1,'0/B4/2.89/-6 2.626/A4/1.272/-11 3.585/E4/3.313/-9',44)
 # IV. A light against each tunnel bay, followed by the first river crossing.
 cue=4
 z=134.78;b=2.409
 chords(z,b,['E3 B3','F#3 A3','G2 D3 B3','A2 E3 B3','B2 F#3 D4',('C3 G3 E4',5),('D3 A3 F#4',4),'B2 F#3 D4','A2 E3 B3'],43,(.0,.226,.806))
 phrase('piano',z,b/6,'1.24/B4/2.771/-5 3.86/A4/2.32/-7 5.92/F#4/5.65/-2 11.82/G4/3.554/-2 15.01/B4/2.38/-6 16.96/F#4/2.47/-3 18.06/E4/4.66 21.94/D4/2.5/-3 24.06/F#4/3.1/1 27.01/A4/1.48/-3 28.61/B4/2.54/1 30.34/G4/3.55/5 32.92/E5/2.97/7 34.89/D5/1.816/-3 36.25/A4/2.95/2 38.93/F#4/2.67/-6 41.89/E4/4.4/-3 45.13/D4/2.81/-7 48.09/B3/5.3/-7',55)
 phrase('plucked',z+4.814,b/6,'0/G2/1.5 2/D3/.9/-6 3/G3/1.1/-2 6/A2/1.2 9/E3/.94/-4 10/B3/1/-6 12/B2/1.9/5 14/F#3/.91/-4 15/B3/1.39/2 17/D4/1.4 18/C3/1.3/7 21/G3/1.4/4 24/D3/2.08/4 27/F#3/1.7/-4 30/B2/1.51',52)
 phrase('bow',z,1,'-.315/E2/2.967 2.38/F#2/2.83/-5 4.65/G2/2.77/-2 7.03/A2/2.94 9.355/B2/2.811/3 11.817/C3/2.799/4 14.164/D3/3.591/3 17.57/B2/2.157/-1 19.278/A2/4.74/-7',51)
 phrase('reed',z+8.952,1,'0/F#4/1.131/-7 .98/A4/.961/-3 1.761/B4/.989/2 2.557/C5/2.351/3 4.643/B4/1.469/2 5.928/A4/1.174 6.886/F#4/1.14/-3 8.026/E4/2.62/-5 10.33/D4/2.597/-6',48)
 phrase('air',147.22,1,'0/E5/2.947/1 2.683/D5/1.983 4.341/A4/3.481/-4',51)
 # V. Two trains on different levels make a three-against-two ostinato.
 cue=5
 z=177.71;b=2.626
 chords(z,b,['E2 B2 D3','G2 D3 A3','D2 A2 E3','A2 E3 C#4','B2 F#3 D4',('C3 G3 E4',4),'G2 D3 B3','A2 E3 B3','D2 A2 F#3',('E2 B2 D3',-4)],47,(.0,.157,.742))
 phrase('piano',z,b/6,'0/G4/3.51/-6 3.14/B4/2.33/-4 5.08/F#4/2.27 6.136/E4/4.08/1 8.964/D4/2.33/-3 11.07/B3/3.01/-1 12.03/A4/3.41/6 14.81/E5/2.085/2 17.07/C#5/3.09 18.302/B4/3.47/4 21.04/A4/2.505/-5 22.95/F#4/1.57/-4 24.1/D5/3.36/5 27.04/A4/2.21/-1 29.19/B4/2.12 30.03/E5/3.71/7 32.99/D5/2.27/4 34.936/G4/2.85/-4 36.11/B4/4.27/2 39.23/F#4/2.98/-1 42.01/E4/4.9 45.21/D4/2.145/-3 47.119/B3/1.493/-6 48.142/A4/5.86/1 51.566/E5/2.751/-6 54.031/B4/3.97/-6 57.211/G4/3.411/-8 60.161/F#4/3.772/-9 63.085/E4/8.63/-10',56)
 phrase('plucked',z,b/6,'0/E3/1.52 2/B3/1.43/-8 4/E3/1.13/-3 6/G2/1.54/3 8/D3/.98/-4 10/A3/.89/-6 12/D3/1.205/5 14/A3/1.17 16/D4/.877/-4 18/A2/1.03/3 21/E3/1.138/-3 23/C#4/.96/-4 24/B2/1.46/6 26/F#3/1.25 28/B3/1.09/2 30/C3/1.56/7 32/G3/.991/-1 33/E4/1.24 36/G2/1.8 39/D3/1.94/-3 42/A2/1.76/-4 48/D3/2.11/-9',54)
 phrase('bow',z,1,'-.651/B2/3.63/-4 2.455/D3/3.05/1 5.047/F#3/2.97/6 7.626/E3/3.071/2 10.197/B2/3.156 12.905/C3/2.987/4 15.426/D3/2.919/2 18.078/E3/2.92/3 20.852/F#3/3.31 23.603/E3/5.489/-6',51)
 phrase('bow',z+5.29,1,'0/D2/2.853/-6 2.453/A2/2.799/-9 4.93/F#2/2.96/-5 7.634/E2/2.944/-2 10.319/G2/2.883/-4 12.964/A2/2.779/-4 15.43/D2/3.315/-7',48)
 phrase('reed',z+1.213,1,'0/G3/1.651/-5 1.216/B3/2.139/-1 3.094/D4/1.06 3.991/E4/2.371/3 6.121/C#4/1.3 7.32/E4/1.841/1 9.104/F#4/1.944/4 10.833/D4/1.272 11.817/E4/2.98/4 14.568/D4/2.346/4 16.604/B3/1.145/-3 17.567/C#4/1.633 18.936/E4/2.461/-2 21.031/D4/3.36/-6',50)
 phrase('air',z+5.987,1,'0/A4/1.979/-8 1.676/B4/1.369/-1 2.683/E5/1.26/1 3.789/D5/2.112/2 5.693/B4/1.7 7.001/G4/1.58/-1 8.326/B4/1.872/2 10.047/D5/2.148/3 12.033/C#5/1.274 13.091/B4/1.226/1 14.045/A4/2.371 16.122/F#4/1.917/-2 17.577/E4/3.947/-5',52)
 phrase('piano',z+26.362,1,'0/E3/4.762/-9 .132/B3/4.169/-12',45)
 seq.sort(key=lambda e:e.time)

path=root/'assets/instruments'
chamber=path/'chamber'
dest=audio/'score'
def banks():
 piano=next(path.glob('Upright*'))
 sfz=next(piano.glob('*.sfz')).read_text()
 samples={'piano':{}}
 for region in sfz.split('<region>')[1:]:
  n=int(re.search(r'\b(?:pitch_keycenter|key)=(\d+)',region)[1])
  name=re.search('sample=(.+)',region)[1].strip()
  if name.endswith('vL.flac'):samples['piano'][n]=piano/name
 for key,values in json.loads((chamber/'ranges.json').read_text()).items():
  samples[key]={int(n):chamber/fn for n,fn in values.items()}
 return samples
@lru_cache(maxsize=54)
def take(part,fn):
 x=read(fn)
 # Keep the acoustic onset, trim only excessive room before the bow.
 if part in ['reed','air','bow']:
  contour=rms(x[:len(x)//480*480].reshape(-1,480,2),axis=(1,2))
  lead=max(0,int(np.flatnonzero(contour>max(contour)*.107)[0])-6)
  x=x[lead*480:]
 return x
panmap={'piano':.00,'air':-.268,'plucked':.363,'reed':-.119,'bow':.257}
newton={'piano':-33.,'bow':-38.6,'air':-39.06,'reed':-39.45,'plucked':-33.43}
def play(ev,bank,rng):
 p=ev.part;pitch=ev.midi;v=ev.velocity
 n=min(bank,key=lambda k:abs(pitch-k))
 data=take(p,bank[n])
 at,rl={'piano':(.0023,.648),'bow':(.315,.839),'plucked':(.001,.42),'air':(.175,.371),'reed':(.163,.414)}[p]
 c=rng.normal()*1.65
 if p=='bow' and n==50:c-=11.
 elif p=='reed':c-=2.86
 rate=2.**((pitch-n+c/100)/12)
 if p=='bow':at*=rng.uniform(.817,1.247)
 if p not in ['bow','reed','air']:rl*=rng.uniform(.87,1.138)
 sec=min((len(data)-7)/(rate*R),ev.hold+rl)
 u=times(sec);pos=np.arange(len(u))*rate
 if p in ('reed','air','bow'):
  pos+=np.cumsum(np.sin(T*rng.uniform(4.41,5.33)*u+rng.uniform(0,T))*roll(u/.813)*(.000871 if p!='bow' else .00078))
 x=np.column_stack([np.interp(pos,np.arange(len(data)),row) for row in data.T]).astype('f')
 if p=='piano':
  # Soft felt rail. A trace of the hammer and damper remains at the start of each note.
  x=filt(x,36,1112+max(0,v-29)*37+(pitch-53)*14)
  y=filt(x,62,1647,1)
  x=.839*x+.161*y
  x*=db(-2.11*max(0,52-pitch)/20)
 elif p=='plucked':x=filt(x,53,2823)
 elif p=='bow':x=filt(x,51,2791)
 else:x=filt(x,92,3948 if p=='air' else 2721)
 envelope=edge(u,min(sec*.28,at),min(sec*.59,rl))
 if p in ['air','reed','bow']:
  envelope*=.776+.22*np.sin(np.pi*roll(u/max(sec,.01))**rng.uniform(.68,1.6))
  envelope*=1.+rng.uniform(.028,.085)*np.sin(T*u*rng.uniform(.48,.88)+rng.uniform(0,T))
  value=rms(x[:nsec(4.)])
 else:
  value=rms(x[:nsec(.172 if p=='plucked' else .788)])
  envelope*=np.exp(-u*(.364 if p=='plucked' else .139))
 g=db(newton[p]+(v-53)*.371+rng.uniform(-.631,.432))/max(.00025,value)
 pan=panmap[p]+(.018*rng.standard_normal())+(.00616*(pitch-61) if p=='piano' else 0)
 # Restore constant power with the mono component common to the L/R samples.
 return stereo(x*(g*envelope[:,None]),.79 if p=='piano' else .497,pan)
def sheet():
 dest.mkdir(exist_ok=True,parents=True)
 with (dest/'水脈.csv').open('w',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(['段落','声部','起音秒','音高 MIDI','奏长秒','力度'])
  for e in seq:w.writerow([e.cue,e.part,round(e.time,4),e.midi,round(e.hold,4),e.velocity])
 mid=mido.MidiFile(type=1,ticks_per_beat=960)
 meta=mido.MidiTrack();mid.tracks.append(meta)
 meta.append(mido.MetaMessage('set_tempo',tempo=903333))
 meta.append(mido.MetaMessage('time_signature',numerator=6,denominator=8))
 def tick(t):return round(mido.second2tick(t,960,903333))
 for j,part in enumerate(parts):
  tr=mido.MidiTrack();mid.tracks.append(tr)
  tr.name=part
  tr.append(mido.Message('program_change',channel=j,program=[0,42,71,73,45][j]))
  events=[];previous=0
  selected=[a for a in seq if a.part==part]
  for i,e in enumerate(selected):
   later=next((other for other in selected[i+1:] if e.midi==other.midi),None)
   off=tick(e.time+e.hold)
   if later:off=min(off,tick(later.time)-1)
   events.extend([(tick(e.time),e.midi,e.velocity),(off,e.midi,0)])
  for time,n,v in sorted(events):
   tr.append(mido.Message('note_on' if v>0 else 'note_off',note=n,channel=j,velocity=v,time=time-previous))
   previous=time
 mid.save(dest/'水脈.mid')
def run():
 compose();sheet()
 library=banks()
 print('Parts',[(n,len([e for e in seq if e.part==n])) for n in parts],flush=True)
 rng=np.random.default_rng(541981)
 out=track();bus=track()
 for part in parts:
  layer=track()
  for e in seq:
   if e.part!=part:continue
   x=play(e,library[part],rng)
   lead={'piano':.0,'air':.052,'reed':.065,'bow':.134,'plucked':.01}[part]
   mix(layer,e.time-lead+rng.normal()*.009,x)
  print(part,dbv(peak(layer)),dbv(rms(layer)),flush=True)
  out+=layer
  bus+=layer*{'piano':.404,'air':.438,'reed':.391,'bow':.366,'plucked':.273}[part]
 mix(out,.0,diffuse(bus,'score'))
 out=ride(out,0,[(0,0),(26.2,-.6),(31.1,-4.),(37,-6),(57,-4),(59,-.9),(63.59,1.),(71.83,.6),(78.3,-1),(97,-2.4),(104,-1),(109.3,-.04),(115,-1.8),(121,-8),(130,-8),(134.74,-2.4),(142,0),(148.4,.53),(155.4,-1.6),(160,-7),(176,-3),(178,-1.),(184,.5),(193,.36),(196,-.5),(203,-1.6),(207,-3.8),(211,-16.)],True)
 out=fade(filt(out,33,17240),.04,2.991)
 stem('05_music',out)
 print('Events',len(seq),'final notes',max(e.time+e.hold for e in seq))
if __name__=='__main__':run()

