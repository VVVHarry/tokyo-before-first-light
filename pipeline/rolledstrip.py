"""Dimensions of the double-wave crash barrier and lengthwise mill scale."""
import math
def transverse_section():
 # Outside of the roll-formed stock from the lower returned lip over both
 # ribs, convention is (westing, height) relative to a 3mm-radius heel.
 profile=[(.0108,.0187),(.0046,.0042),(.0027,.0012),(.0011,.00023),(.00017,.0),(-.0011,.00024),(-.0021,.00118),(-.00293,.0025),(-.00297,.0042),
          (-.00256,.0056),(.0048,.019),(.012,.035),(.0304,.057),(.033,.063),(.0341,.071),(.0337,.0801),(.0324,.0876),(.030,.093),(-.011,.132),(-.0144,.137),(-.0158,.142),(-.016,.1525),(-.0157,.161),(-.0141,.167),(-.011,.172),(.03,.211),(.0324,.216),(.0337,.223),(.0341,.231),(.033,.24),(.0304,.247),(.0048,.279),(-.00256,.293),(-.00297,.2944),(-.00293,.2961),(-.0021,.29742),(-.0011,.29836),(.00017,.2986),(.0011,.29837),(.0027,.2974),(.0046,.2944),(.0108,.2799)]
 return [(-x,z) for x,z in profile]

def stations():
 return [-.072+.462*i/150 for i in range(151)]+[.4+1.163*i/54 for i in range(55)]
def heights():
 # Arc distance matters where the fold opens out into a broad face. Each
 # crossing between strips interpolates at exactly the same folded coordinates.
 sec=transverse_section()
 radii=[math.dist(a,b) for a,b in zip(sec,sec[1:])]
 span=[max(.00318,r) if 7<=i<=17 else .00318 for i,r in enumerate(radii)]
 return [sum(span[:j])/sum(span) for j in range(len(sec))]
def vpos(v):
 step=v*(len(heights())-1);i=int(step)
 z=heights()
 return z[i]+(step-i)*(z[min(i+1,len(z)-1)]-z[i])

def update(paint,rough,profile,oxide,scrape,pores):
 import numpy as np
 from scipy.ndimage import gaussian_filter,zoom
 from remnants import sat,mix,save,dest
 import random
 from pathlib import Path
 h,w=1664,4096
 new=heights()
 sec=np.asarray(transverse_section())
 assert len(new)==len(sec) and len(stations())==206
 vv=1-(np.arange(h,dtype='f4')+.5)/h
 uu=(np.arange(w,dtype='f4')+.5)/w
 old=np.interp(vv,new,np.linspace(0,1,len(new))).astype('f4')[:,None]
 def resample(image):
  # Sample at texel centres, preserving the ash pebbles on the tighter folded return.
  f=np.clip((1-old)*image.shape[0]-.5,0.,image.shape[0]-1.0001)
  a=f[:,0].astype(int)
  t=(f-a[:,None]).astype('f4')
  if image.ndim==3:t=t[:,:,None]
  return image[a]*(1-t)+image[a+1]*t
 # Preserve the old paint beneath the chips and replace the scored region only.
 j=len(sec)-1
 mask=sat((.25-uu[None,:])/.028)*sat((old*j-7.69)/.69)*sat((13.31-old*j)/.87)
 keep=(1-mask)
 scrape0=keep*resample(scrape)
 tip0=keep*resample(sat(gaussian_filter(scrape,1.5)-scrape))
 paint=mix(resample(paint),[42,42,38],scrape0*(1.03+.057*resample(pores)))
 paint=mix(paint,[212,201,170],tip0)
 rough=resample(rough)+.123*scrape0
 profile=resample(profile)-32*scrape0+25*tip0
 oxide=resample(oxide)
 # Narrow impact on the raised rib. A single skidding object leaves a family of fading arcs.
 sel=np.nonzero((old[:,0]*j>7.65)&(old[:,0]*j<13.32))[0]
 sl=np.s_[sel.min():sel.max()+1,:1040]
 X=np.interp(uu[:1040],np.linspace(0.,1.,206),stations()).astype('f4')[None,:]*1000
 Z=np.interp(vv[sel],new,sec[:,1]).astype('f4')[:,None]*1000
 a,b=len(sel),X.shape[1]
 rng=np.random.default_rng(31547)
 def uneven(r,c=None):
  c=c or r
  d=rng.standard_normal((math.ceil(a/r)+1,math.ceil(b/c)+1),dtype='f4')
  if r!=1 or c!=1:d=zoom(d,(r,c),order=3)
  return d[:a,:b]
 dust=uneven(1);pocks=uneven(2.51);scale=uneven(6.71)
 salt=uneven(13.8,3.51)
 tooth=uneven(1.61,4.29)
 drift=uneven(19.2,47.3)
 u=X+.08*pocks+.227*scale+.061*dust
 z=Z+.098*tooth+.133*scale+.052*dust
 through=np.zeros_like(z)
 abrasion=np.zeros_like(z)
 press=np.zeros_like(z)
 # Dimensions and tilt taken in the forming jig. The tear ends in short separate pits.
 for dx,dz,w0,h0,angle in [
  (8.17,24.55,3.71,.99,.104),(11.88,24.87,1.64,.52,.051),
  (16.34,22.09,1.35,.34,.114),(4.36,24.03,.78,.43,-.03),
  (32.36,36.42,2.05,1.19,.519),(34.11,37.37,1.74,.72,.136),
  (36.89,37.5,.66,.38,-.137),(31.42,33.39,.87,.299,-.55),
  (71.41,28.53,1.62,.67,-.21),(73.22,28.01,.81,.47,-.314),
  (74.72,26.74,.63,.23,-.381),(-1.56,45.12,.368,1.59,-.19)]:
  l=u-dx
  q=((z-dz-angle*l)/h0)**2+(l/w0)**2
  core=1-q+.36*scale+.48*pocks+.22*dust
  through=np.maximum(through,sat(core*2.83+.08))
  press=np.maximum(press,sat((core+.93)*.592))
  abrasion=np.maximum(abrasion,sat((core+2.34)*.294))
 # Glancing abrasion along the same curves. Vary the radius of the driving arc and
 # the contact pressure with distance, never form a constant-width stroke.
 for start,end,h0,dh,curve,depth in [
  (-5.74,24.72,22.88,3.74,1.22,.847),(4.12,28.31,23.01,2.88,1.43,.717),
  (18.5,43.78,31.19,8.08,2.66,.538),(19.7,58.45,31.63,10.27,3.041,.399),
  (62.5,86.4,29.87,-5.919,1.66,.637),(69.43,84.12,29.33,-4.74,.76,.326),
  (-9.2,14.33,41.2,8.49,1.18,.431),(-31.46,-13.28,32.46,2.46,1.47,.294)]:
  t=sat((X-start)/(end-start));gate=sat(np.sin(np.pi*t))
  gap=(Z-h0-dh*t-curve*gate+.081*tooth+.088*drift)
  width=np.maximum(.017,(.136+.077*drift+.038*tooth+.046*pocks)*gate)
  abrasion=np.maximum(abrasion,gate**.65*np.exp(-.56*(gap/width)**2)*depth)
 # Submillimetre chipped primer and freckling die away outside the contact area.
 R=random.Random(221013)
 for i in range(93):
  dx,dz=R.choice([(7.2,24),(33.1,36.7),(69.9,29),(-.81,44)])
  dx+=R.gauss(0,4.39);dz+=R.gauss(0,2.548)
  rad=R.uniform(.086,.384)
  x1=np.searchsorted(X[0],dx);y1=a-np.searchsorted(Z[::-1,0],dz)
  k=np.s_[max(0,y1-10):y1+11,max(0,x1-10):x1+11]
  q=((u[k]-dx)/rad)**2+((z[k]-dz)/(rad*R.uniform(.511,1.23)))**2
  through[k]=np.maximum(through[k],sat(1.3-q)*R.uniform(.474,.901))
 def soft(d,r=.46):return gaussian_filter(d,r)*mask[sl]
 chips=soft(through)
 cut=soft(press)
 scuff=soft(abrasion)
 primer=sat(2.281*(gaussian_filter(chips,1.72)-chips)+.25*scuff)
 bronze=gaussian_filter(chips,4.07)
 bleed=gaussian_filter(chips,(12.6,.87))
 ochre=sat(.591+.33*drift+.141*pocks+.131*salt)
 # Warm exposed zinc-rich ground, desaturated oxide, raised lacquer on the lip,
 # and tiny clean metal faces with a narrower lobe. Bumps carry their own gloss.
 c=paint[sl]
 c=mix(c,[155,109,71],sat(.763*bronze+.407*bleed+.078*scuff))
 c=mix(c,[136,124,111],.56*cut)
 c=mix(c,[95,88,77],scuff*sat(.644+.174*salt+.153*tooth))
 c=mix(c,[211,201,175],primer*.913)
 c=mix(c,[77,63,49],chips)
 c=mix(c,[150,88,51],chips*ochre*.913)
 c=mix(c,[169,164,146],chips*sat(.333*pocks+.257*dust-.371))
 paint[sl]=c
 rough[sl]+=.142*scuff+.127*cut+.161*chips-.098*primer+.067*chips*tooth
 profile[sl]+=13*primer-14*cut-41*chips-13*scuff+4.31*chips*pocks
 oxide[sl]+=chips*(72.-53.*ochre)+18*primer
 for fn,x in [('paint',paint),('gloss_loss',sat(rough)*255),('profile',profile),('oxide',oxide)]:
  assert np.isfinite(x).all() and not (dest/('zinc22_'+fn+'.png')).exists()
  save('zinc22_'+fn,x)
 print('Roll marks over active millimetres',np.round([X.min(),X.max(),Z.min(),Z.max()],3),
   'steel pits in texels',round(chips.sum()),'min, mean core and shoulder',round(c.min()),round(c[chips>.72].mean(),1),round(c[(chips<.18)&(primer>.36)].mean(),1))
if __name__=='__main__':
 from remnants import metal
 metal(update)
