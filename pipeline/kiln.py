"""Tile stock at measured millimetre pitches. Albedo, microsurface and bump
fields are periodic. Rain streaks, movement joints and corners belong to the wall."""
from remnants import save,noise,sat,rng
import numpy as np
from scipy.ndimage import gaussian_filter
def kiln(name,rgb,mortar,spec,nx=16,ny=32,hgap=2.55,vgap=2.41,stagger=0,res=2048):
 length=res
 a=np.arange(res,dtype=np.float32)
 x,y=np.meshgrid(a,a)
 py=length//ny;px=length//nx
 row=np.floor(y/py).astype(np.int32)
 x=x+(row%2)*px*stagger
 col=np.floor(x/px).astype(np.int32)%nx
 def variation():return rng.standard_normal((ny,nx),dtype='f4')[row,col]
 def wn(scale):
  s=rng.standard_normal((res,res),dtype='f4')
  if scale>0:s=gaussian_filter(s,scale,mode='wrap')
  return s/s.std()
 grain=wn(.41)
 a=wn(4.1)
 b=wn(10.32)
 c=wn(1.54)
 tone=variation();twist=variation();pitch=variation()
 u=(np.mod(x,px)-.5*px)*1600./res
 v=(np.mod(y,py)-.5*py)*1600./res
 # Kiln sag and scatter of size within a single production run.
 U=u+variation()*.34+.087*a+.026*grain+.012*pitch*v
 V=v+variation()*.38+.069*a+.019*grain+.0076*twist*u
 A=np.abs(U)-800./nx+hgap+variation()*.17
 B=np.abs(V)-800./ny+vgap+variation()*.16
 R=1.93
 d=-(np.sqrt(np.maximum(A+R,0)**2+np.maximum(B+R,0)**2)+np.minimum(np.maximum(A+R,B+R),0)-R)
 edge=sat(.5+d/.618)
 crest=np.sqrt(sat(1-np.maximum(1.-d/1.792,0)**2))
 glaze=sat(d/1.21)
 pore=sat((-1.49-.65*grain-.52*c-.16*a)*3.44)
 luster=variation()
 face=np.array(rgb,dtype=np.float32)[None,None,:]+(5.91*tone+.736*grain+1.31*a+1.8*b+.67*c-6.11*pore+5.3*(1.-glaze)-4.648*sat(.489-d/4))[:,:,None]
 face[:,:,0]+=twist*1.88;face[:,:,2]-=twist*2.6
 bond=np.array(mortar,dtype=np.float32)[None,None,:]+(3.3*a+3.5*c+5.1*grain+6.98*b-9.6*pore)[:,:,None]
 color=bond*(1-edge[:,:,None])+face*edge[:,:,None]
 h=48+5.68*c+4.59*grain+2.369*a+6.477*b-16*pore
 ceramic=172+12.19*pitch+2.46*a+2.17*c+.79*grain+.29*u*twist+.43*v*luster+.051*b-4.26*pore+30*crest
 rough=(164+7.31*a+12*c+10*grain)*(1-edge)+(spec+7.455*luster+5.403*a+3.16*grain+2.809*c+5.63*b+9.1*pore)*edge
 save(name+'_fired',color,True)
 save(name+'_height',(1-edge)*h+ceramic*edge)
 save(name+'_rough',rough)
if __name__=='__main__':
 kiln('azuki',(113,77,59),(104,94,82),82,16,32,2.84,2.47,.5)
 kiln('ivory',(198,191,172),(129,121,110),94)
 kiln('ash',(161,163,159),(85,83,74),73,32,32,2.22,2.31)
 kiln('kuramae',(77,71,68),(138,131,123),65,32,32,2.08,2.18)
 kiln('bay',(102,119,122),(82,86,83),93,16,32,2.41,2.33,.0,1024)

 kiln('entry_wall',(199,198,184),(103,101,97),78,16,32,2.68,2.61,.5)
 kiln('entry_drop',(194,190,174),(102,96,85),65,32,16,2.391,2.442)
