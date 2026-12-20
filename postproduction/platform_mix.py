"""Recreate one diegetic M20 cue with the original acoustic paths. Source tracks are read-only."""
import sys,math,struct,shutil
from pathlib import Path
sys.dont_write_bytecode=True
import numpy as np
from metro import NAME,ROOT,R,nsec
from acoustics import track
from signals import pa
T0=126.116
LO=nsec(124.7);HI=nsec(135.1)
FIRST=nsec(125.51);LAST=nsec(134.4)
BASE=ROOT/'audio/cinema/stems'
def header(f):
 h=f.read(1024)
 assert struct.unpack_from('<HHI',h,h.index(b'fmt ')+8)==(3,2,R)
 b=h.index(b'data')+8
 assert struct.unpack_from('<I',h,b-4)[0]==10224000*8
 return b
def stem(k):
 with (BASE/(k+'.wav')).open('rb') as file:
  off=header(file)
  file.seek(off+8*LO)
  return np.frombuffer(file.read(8*(HI-LO)),'<f4').reshape(-1,2)
def speaker(source,gain=0.):
 # Same 3 horn delays, filters, moving aperture and cabin responses as on the preflight print.
 stage=track(136)
 pa(stage,T0,str((source/NAME).resolve()),'metro',.218,-25.88+gain,send=.311,door_transfer=True)
 assert not np.any(stage[:LO]) and not np.any(stage[HI:])
 return stage[LO:HI].copy()
def change(source,trim=0.):
 original=stem('04_signals')
 previous=speaker(ROOT/'audio'/'departures')
 chimes=original-previous
 # Between the opening and closing chimes only this one announcement should remain.
 clear=chimes[nsec(128.81)-LO:nsec(131.10)-LO]
 error=float(np.max(np.abs(clear)))
 assert error<1.e-6,(error,'old public address path differed')
 updated=speaker(source,trim)
 replacement=updated+chimes
 assert np.array_equal(replacement[:FIRST-LO],original[:FIRST-LO])
 assert np.array_equal(replacement[LAST-LO:],original[LAST-LO:])
 ix=np.flatnonzero(np.any(updated!=previous,axis=1))
 assert len(ix)>nsec(4)
 report=dict(source='P32 TR40',start=T0,sample_interval=[int(ix[0]+LO),int(ix[-1]+LO+1)],
   prior_bus_cancellation_max_abs=error,
   prior_bus_cancellation_test_s=[128.81,131.10],trim_dB=trim,
   preservation_error_max_abs=float(abs((replacement-updated)-chimes).max()))
 return replacement,report
def install_stem(folder,piece):
 src=BASE/'04_signals.wav';out=folder/src.name
 with src.open('rb') as f,out.open('xb') as dst:
  off=header(f)
  f.seek(0)
  left=off+LO*8
  while left:
   raw=f.read(min(2**19,left));assert raw
   dst.write(raw);left-=len(raw)
  dst.write(piece.astype('<f4').tobytes())
  f.seek(off+HI*8)
  shutil.copyfileobj(f,dst)
 assert out.stat().st_size==src.stat().st_size
 with src.open('rb') as a,out.open('rb') as b:
  def compare(count):
   while count:
    n=min(2**19,count)
    assert a.read(n)==b.read(n)
    count-=n
  compare(off+LO*8)
  a.seek(off+8*HI)
  assert b.read((HI-LO)*8)==piece.astype('<f4').tobytes()
  compare(src.stat().st_size-(off+HI*8))
  assert not a.read(1) and not b.read(1)
