"""Kuramae A17, platform 2. Robert Schumann, op. 68 No.1. 
Notes assigned after crosschecking the Bureau's direction, a published score
and partials of a 5500 recording in the same direction. Waveforms generated here.
"""
from acoustics import *
from departures import N,midi,hz
name='A17_Signal-A'
def music():
 beat=60./102.37
 for t,n,v,d in [(0,87,76,.91),(1,85,84,.93),(2,83,72,.88),(3,82,64,.91),
    (4,80,68,.46),(4.5,83,76,.41),(5,82,72,.45),(5.5,85,85,.456),
    (6,83,59,.153),(6+1/6,87,71,.156),(6+2/6,90,95,.178),(6.5,95,91,.91)]:
  yield N(.011+t*beat,n,d*beat,v,0)
 for i,n in enumerate([75,78,76,80,75,78,78,75,75,73,78,76,71]):
  yield N(.012+i*beat*.5,n,(.402 if i!=12 else 1.681)*beat,[64,85,71,71,64,91,66,65,62,72,76,81,98][i],1)
def timbre(n,d,v,ch,mode=0):
 x=times(d+1.22)
 f=hz(n)
 impact=1.-np.exp(-x/.00374)
 release=np.maximum(x-d,0.)
 bell=np.zeros(len(x))
 for partial,am,life in [(1.,1.,.514),(2.001,.334 if ch else .194,.273),(3.004,.136,.149),(4.001,.157 if ch else .031,.136),(5.02,.037,.079)]:
  if partial*f>9500:continue
  for p,g in [(1.0006,.704),(.9986,.412)]:
   phi=T*f*partial*p*(x+.000041*np.sin(31.326*x+n*.228))
   theta=phi+.417*np.exp(-x/.029)*np.sin(phi*2.+1.43)
   a=np.exp(-x/(life*(1.566 if n==95 else 1))-release/(.43 if n==95 else .249))
   bell+=g*am*a*np.sin(theta)
 bell*=impact*(v/80.)**1.24
 return bell
def notify():
 y=np.zeros(nsec(5.83))
 for nt in music():
  x=timbre(nt.n,nt.d,nt.v,nt.ch)
  k=nsec(nt.t)
  y[k:k+len(x)]+=x
 # Small public address tweeter, output stage and early reflections in the housing.
 t=times(.643)
 ir=np.random.default_rng(816).standard_normal(len(t))*roll(t/.019)*np.exp(-t*8.76)
 ir=filt(ir,200,5210);ir=norm(ir)/np.sqrt(len(ir))
 ir*=.534
 for time,value in [(.0,1.),(.0087,.224),(.01363,-.216),(.02475,.178),(.02684,.164),(.0644,.141)]:ir[nsec(time)]+=value
 y=signal.fftconvolve(y,ir)[:len(y)]
 y=filt(np.tanh(.377*y),300,5464)
 # Driver response. No sample from the archive is mixed into this voice.
 a=[0,330,492,597,650,735,832,936,990,1110,1240,1321,1481,1660,1880,1976,2218,2464,3060,3920,6601,24000]
 b=[-9,-6,-.5,-2.,-.2,1.1,.5,.87,.37,.13,1.67,1.314,1.2,-1,-2,1.37,-1.9,-1.57,-3.25,-3.75,-6,-4.]
 y=signal.fftconvolve(y,signal.firwin2(2141,a,db(np.array(b)),fs=R),mode='same')
 return fade(norm(y,'peak')*.781,.002,.428)
def door(which):
 # Local platform gates. Transducer much smaller and brighter than the public-address horn.
 y=np.zeros(nsec(2.327))
 if which=='open':
  series=[(t,p,71 if p==76 else 66) for t in (.0,.199,.402) for p in (76,79)]
 else:
  series=[(i*.1389,p,67 if i<5 else 81) for i,p in enumerate([77,80,85,80,77,80,85])]
 for at,n,v in series:
  x=timbre(n,(.623 if which=='close' else .414) if at==series[-1][0] else .087,v,0)
  k=nsec(at);j=min(len(y),k+len(x))
  y[k:j]+=x[:j-k]
 return fade(norm(filt(y,503,4301),'peak'),.002,.266)
def approaching():
 # Chime of approach is slightly lower than 12-TET.
 y=np.zeros(nsec(3.38))
 notes=[(0,79),(1,72),(2,76),(3,79),(4,81),(5,74),(6,78),(7,81),(8,78),(8+1/3,81),(8+2/3,86)]
 for i,n in notes+[(0,62)]:
  d=1.73 if n==62 else .618 if n==86 else .064 if i>=8 else .163
  x=timbre(n-.152,d,63 if n!=62 else 38,0)
  k=nsec(i*60/270.);j=min(len(y),k+len(x))
  y[k:j]+=x[:j-k]
 return fade(norm(filt(y,410,4402),'peak'),.004,.38)
if __name__=='__main__':
 midi(name,list(music()),(10,10,32))
 wavfile.write(audio/'departures'/(name+'.wav'),R,(notify()*32767).round().astype('int16'))

