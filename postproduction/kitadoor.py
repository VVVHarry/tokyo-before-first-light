"""Northbound KK02 door speaker. Read-only replacement of the pair and the older buzzer.
Do not copy the station recordings. The same PA and reflection impulses carry the new tones.
"""
import sys,struct,json
from pathlib import Path
import numpy as np
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'pipeline'))
from acoustics import R,T,nsec,track,room_event,db,rms,fade,filt,times
from signals import horn_level,car_chime
from platform_mix import header,BASE
START=37.382
LO=nsec(34.)
HI=nsec(41.5)
FIRST=nsec(34.75)
LAST=nsec(40.75)
GAP=.984
HOLD=.307
PITCH=((755.3,499.55),(753.6,500.92))
LENGTH=2.021
def chime():
 y=np.zeros(nsec(LENGTH))
 for group,notes in enumerate(PITCH):
  for low,freq in enumerate(notes):
   # Ringing at the low end often outlasts the first note. The second impulse
   # has a small pitch shift and a slight gain change, as heard in the recordings.
   duration=.332 if low else HOLD
   t=times(duration+(.384 if low else .308))
   u=T*freq*(t+.00049*(1.-np.exp(-t/.033))-.00025*(1.-np.exp(-t/.105))+.000021*np.sin(2*np.pi*9.3*t))
   partials=[.625,.103,1.,.071,.67,.033,.141] if low else [1.,.04,.211,.04,.068]
   x=sum(g*np.sin(u*h+.133*h)for h,g in enumerate(partials,1))
   edge=(1.-np.exp(-t/.0037))*(.66+.34*np.exp(-t/.053))
   decay=np.exp(-np.maximum(0,t-duration)/(.089 if low else .051))
   a=(.505 if low else .984)*(1.-.049*group)
   b=nsec(group*GAP+HOLD*low)
   assert b+len(t)<=len(y)
   y[b:b+len(t)]+=a*fade(x*edge*decay,.0005,.024)
 return fade(filt(np.tanh(y*.83),282.,5230.),.0006,.021)
def placed(x,level=-31.62):
 out=track((HI-LO)/R)
 t=START-LO/R
 v=db(level)/rms(x[:R])
 room_event(out,t,x,'track',v,-.057,.239)
 room_event(out,t+.034,filt(x,422,3182),'track',db(level-10.63)/rms(x[:R]),-.599,.29)
 return out
def original():
 with (BASE/'04_signals.wav').open('rb') as f:
  off=header(f)
  f.seek(off+8*LO)
  return np.frombuffer(f.read(8*(HI-LO)),dtype='<f4').reshape(-1,2)
def old_buzz():
 out=track((HI-LO)/R)
 horn_level(out,35.071-LO/R,1.877)
 return out
def alter(variant='up',trim=0.):
 orig=original()
 prior=placed(car_chime('K',False))
 buzz=old_buzz()
 clean=orig-buzz-prior
 if variant=='up':addition=placed(chime(),-31.62+trim)
 elif variant=='old':addition=prior
 else:raise ValueError(variant)
 changed=clean+addition
 ix=np.flatnonzero(np.any(changed!=orig,axis=1))
 assert ix[0]+LO>=nsec(35.071) and ix[-1]+LO<nsec(40.5)
 assert np.max(abs((changed-addition)+buzz+prior-orig))<1.e-6
 return changed, dict(start=START,header_pairs=2,frequencies_Hz=PITCH,gap_s=GAP,high_duration_s=HOLD,duration=LENGTH,
  removed_buzzer_s=[35.071,36.948],sample_interval=[int(ix[0]+LO),int(ix[-1]+LO+1)],level_trim_dB=trim,
  recovery_error=float(np.max(abs((changed-addition)+buzz+prior-orig))))

TRIM=-1.4
def replace_in_copy(file,lo,hi,bytes_per_pair,data):
 """Write one interval into a newly staged mix only. Within that interval report the two unchanged guards."""
 assert len(data)==(hi-lo)*bytes_per_pair
 assert not file.resolve().is_relative_to(BASE) and not file.resolve().is_relative_to(BASE.parent/'mix')
 with file.open('r+b')as f:
  h=f.read(1024)
  off=h.index(b'data')+8
  assert struct.unpack_from('<I',h,off-4)[0]==10224000*bytes_per_pair
  f.seek(off+lo*bytes_per_pair)
  b=f.read(len(data))
  assert data!=b and len(b)==len(data)
  f.seek(off+lo*bytes_per_pair)
  f.write(data)
  f.flush()
  f.seek(off+lo*bytes_per_pair)
  assert f.read(len(data))==data
def finish(dest,bus,int24):
 # Both files are new derivatives with the TR40 insert already in place.
 # The two windows are disjoint. Keep full 24-bit dither outside changes.
 import wave
 stats=json.loads((BASE.parent/'mix/print.json').read_text())
 assert stats['length_samples']==10224000 and stats['limit']['active_percent']==0.
 fresh,meta=alter('up',TRIM)
 diff=bus('04_signals',stats['gain'],fresh-original(),LO,HI)
 pcm=np.rint(diff*8388608).astype(np.int64)
 nz=np.flatnonzero(np.any(pcm!=0,axis=1))
 assert nz[0]+LO>FIRST and nz[-1]+LO<LAST
 assert np.array_equal(fresh[:FIRST-LO],original()[:FIRST-LO])
 assert np.array_equal(fresh[LAST-LO:],original()[LAST-LO:])
 with wave.open(str(dest),'rb')as f:
  assert f.getparams()[:4]==(2,3,R,10224000)
  f.setpos(LO)
  x=int24(f.readframes(HI-LO))
 with wave.open(str(BASE.parent/'mix/始発以前.wav'),'rb')as f:
  f.setpos(LO);assert np.array_equal(x,int24(f.readframes(HI-LO)))
 y=x+pcm
 assert np.max(abs(y))<8388608
 pair=slice(FIRST-LO,LAST-LO)
 replace_in_copy(dest,FIRST,LAST,6,y[pair].astype('<i4').view('u1').reshape(-1,4)[:,:3].tobytes())
 s=dest.parent/'04_signals.wav'
 with s.open('rb')as f:
  off=header(f);f.seek(off+LO*8)
  assert f.read((HI-LO)*8)==original().tobytes()
 replace_in_copy(s,FIRST,LAST,8,fresh[pair].astype('<f4').tobytes())
 meta['pcm']={'sample_interval':[FIRST,LAST],'first_changed':int(nz[0]+LO),'last_changed':int(nz[-1]+LO),
   'changed_sample_pairs':len(nz),'peak_abs':(abs(y/8388608.).max(axis=0)).tolist()}
 return meta
def verify(dest,metrofirst,metrolast):
 # Re-read completely. Identical PCM, stems and headers outside the two windows.
 assert FIRST<LAST<metrofirst<metrolast
 totals=[]
 for file,old,size in [(dest,BASE.parent/'mix/始発以前.wav',6),(dest.parent/'04_signals.wav',BASE/'04_signals.wav',8)]:
  n=0
  assert file.stat().st_size==old.stat().st_size
  with file.open('rb')as b, old.open('rb')as a:
   h=a.read(1024);off=h.index(b'data')+8
   assert h==b.read(1024)
   for i,j in [(0,FIRST),(LAST,metrofirst),(metrolast,10224000)]:
    a.seek(off+i*size);b.seek(off+i*size)
    for z in range(i,j,65536):
     length=min(65536,j-z)*size
     aa=a.read(length);bb=b.read(length)
     assert aa==bb and len(bb)==length
     n+=length//size
   assert a.read()==b.read()
  totals.append(n)
 assert totals[0]==totals[1]==10224000-(LAST-FIRST)-(metrolast-metrofirst)
 return {'intervals':[[FIRST,LAST],[metrofirst,metrolast]],'unchanged_sample_pairs_outside':totals[0],'checked':['master','04_signals']}
def timed(text):
 assert text.count('35.071000')==1 and text.count('39.289400')==1
 return ''.join(row for row in text.splitlines(keepends=True) if not row.startswith('35.071000\t')).replace('39.289400',f'{START+LENGTH:.6f}')

