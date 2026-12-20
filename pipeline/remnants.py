"""Offline authored surface maps. Controls abrasion, paint loss at edges, runoff and the
asphalt under the small depression. Images are data or albedo, never photographic backplates."""
from PIL import Image,ImageDraw,ImageFilter
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter,zoom,distance_transform_edt
import random
root=Path(__file__).resolve().parents[1]
dest=root/'assets/set';dest.mkdir(exist_ok=True,parents=True)
rng=np.random.default_rng(2209695)
R=random.Random(122341)
def noise(h,w,sy,sx=None):
 sx=sx or sy
 small=rng.standard_normal((int(h/sy)+2,int(w/sx)+2),dtype='f4')
 tex=zoom(small,(sy,sx),order=3)[:h,:w] if max(sx,sy)>1 else small[:h,:w]
 return tex
def sat(x):return np.clip(x,.0,1.)
def save(name,arr,jpeg=False):
 img=Image.fromarray(np.uint8(np.clip(arr,0,255)))
 if jpeg:img.save(dest/(name+'.jpg'),quality=97,subsampling=0)
 else:img.save(dest/(name+'.png'),compress_level=4)
def mix(a,b,m):return a+(np.float32(b)-a)*sat(m)[:,:,None]
def metal(update=None):
 h,w=848,4096
 # u=0 at the rolled end, v=0 at the lower return. Dirt follows the sheet into the fold.
 u=np.arange(w,dtype='f4')[None,:]/w
 v=1-np.arange(h,dtype='f4')[:,None]/h
 coarse=noise(h,w,128,239)
 spray=noise(h,w,7,9)
 wear=noise(h,w,23,66)
 pores=noise(h,w,1)
 fine=noise(h,w,3.8)
 surface=noise(h,w,36,27)
 rain=noise(h,w,190,9)
 age=noise(h,w,114,3)
 edge=np.power(sat(1-v*6.1),3)+np.power(sat(v*14.-13.),3)+np.power(sat(1.-u*78),2)
 lip=np.exp(-((v-.071)/.036)**2)*(.86+.28*noise(h,w,22,43))
 steel=sat(.51+.15*coarse+.21*rain+.13*wear)
 dust=sat(.25*rain+.112*age+.16*wear+.234*surface+.102*pores+.326*lip+.23)
 seep=sat(.22*age+.65*rain+.53*surface-.46)*np.power(1-v,.48)
 # Water flowing around the bolt washer darkens two narrow tracks. A clean patch shelters below.
 marks=np.zeros((h,w),'f4')
 for xx in [.062,.287,.636,.81]:
  ox=xx+.00042*np.sin(v*21)
  y0=.506+.006*R.random()
  rr=((u-xx)*5.35)**2+(v-y0)**2
  tracks=np.exp(-((np.abs(u-ox)-.0071)/.00244)**2)*sat((y0-v)*5)
  halo=np.exp(-rr/.0064)*.88
  marks+=tracks*.55+halo
 # Scrapes from a sliding object catch the raised portions of the pressing, with bare ends.
 im=Image.new('L',(w,h))
 d=ImageDraw.Draw(im)
 for u0,v0,reach,slope,count in [(.037,.188,.166,.024,61),(.0,.084,.059,.012,94),(.112,.231,.118,-.039,37),(.538,.767,.254,.081,32),(.817,.221,.193,-.131,36)]:
  for _ in range(count):
   p=u0+reach*R.random()
   length=R.uniform(.001,reach*.225)
   zz=v0+R.gauss(0,.023)+(p-u0)*slope
   pts=[]
   for j in range(9):
    x=p+length*j/8
    y=zz+slope*length*j/8+R.gauss(0,.00082)
    pts.append((round(x*w),round(h*(1-y))))
   d.line(pts,R.randint(52,255),width=R.randint(1,5))
 for _ in range(1274):
  x=R.randrange(w);y=R.randrange(h);size=max(1,int(R.expovariate(1.42)))
  d.ellipse((x-size,y-size,x+size,y+size),fill=R.randint(69,240))
 scrape=np.array(im,'f4')/255
 rustscore=1.037*lip+.782*edge+marks*.833+.288*spray+.193*wear+.167*fine+.077*pores+.101*surface+.124*seep+.046*coarse
 bare=sat((rustscore-1.233)*8.8)
 iron=sat(9*(rustscore-1.081))
 rim=sat((rustscore-.882)*3.12)
 paint=np.array([195,198,186],dtype='f4')[None,None,:]+(5.65*coarse+3.54*wear+1.66*age+1.91*pores-21*dust-14*seep)[:,:,None]
 paint=mix(paint,[128,110,77],rim*.715)
 paint=mix(paint,[69,54,45],iron)
 paint=mix(paint,[156,73,26],bare*(.78+.212*fine))
 if update:
  # Delay small-scale contact damage until the UV has been remapped to actual millimetres.
  rough=.319+.075*dust+.034*surface+.021*age-.208*steel+.024*fine+.041*pores+.332*iron
  return update(paint,rough,141+3.17*spray+3.3*pores-62*iron+18*rim,43+92*iron-65*bare,scrape,pores)
 paint=mix(paint,[42,42,38],scrape*(1.03+.057*pores))
 # A few layers leave the bright primer visible just beside the old scrape.
 tip=sat(gaussian_filter(scrape,1.5)-scrape)
 paint=mix(paint,[212,201,170],tip)
 save('guard_paint',paint,True)
 rough=sat(.319+.075*dust+.034*surface+.021*age-.208*steel+.024*fine+.041*pores+.123*scrape+.332*iron)
 save('guard_gloss_loss',rough*255)
 save('guard_profile',141+3.17*spray+3.3*pores-62*iron-32*scrape+25*tip+18*rim)
 save('guard_oxide',43+92*iron-65*bare)
def road():
 # Patch is 1.60 by .96 m. Positive v in the texture is north (+Y).
 h,w=1440,2400
 x=(np.arange(w,dtype='f4')[None,:]/w-.5)*1.60
 y=(.5-np.arange(h,dtype='f4')[:,None]/h)*.96
 t=root/'assets/pbr'
 def read(slot):
  im=Image.open(t/('asphalt_02_'+slot+'.jpg')).crop((24,244,1830,1328)).resize((w,h),Image.Resampling.LANCZOS)
  return np.array(im,dtype='f4')
 diff=read('Diffuse')
 disp=read('Displacement')/255.
 rgh=read('Rough')/255.
 a=noise(h,w,163,231);b=noise(h,w,24,37);c=noise(h,w,4.8);d=noise(h,w,1)
 e=noise(h,w,8.9,18)
 r=(x-.034+.013*np.sin(y*28))**2/.325**2+(y+.018+.024*np.sin(x*24))**2/.226**2
 basin=sat(1.38-r+.085*a+.043*b+.026*c+.036*e)
 glass=sat((basin-.372)*5.)
 edge=sat((np.abs(y+.135)-.052)*135.)
 margin=sat(2.93-.83*a+.46*c-3*edge-.78*e-.26*b)
 # Road-edge paint stops before the joint. It is broken on the larger pieces of aggregate.
 painted=sat((margin+.64*(disp-.57)+.21*d-.71)*6.)*(1-sat(173*(abs(y+.135)-.059)))
 painted*=sat((x+.783)*114)*sat((.784-x)*135)
 # A former tar repair left a small ridge outside the lowest area.
 fracture=sat((.52-disp)*12.51)
 tar=sat((.0047-abs(x+.17+np.sin(y*18)*.048+np.cos(y*32)*.011+b*.0023))*532.)
 wet=sat(.707+.114*a+.13*b+.08*e+.062*d+.51*basin)
 ground=diff*(.883-.166*wet[:,:,None])+np.array([1.1,1.8,3.59],dtype='f4')
 ground=mix(ground,[37,34,29],tar*.76)
 ground=mix(ground,[193,180,145],painted*sat(.91-.12*wet-.20*fracture+.066*b))
 ground=mix(ground,[91,66,44],sat(.15*a+.28*b+fracture*.39)*.411)
 save('inlet_albedo',ground,True)
 rough=.481*rgh+.121+.264*(1.-wet)+.047*c-.111*tar+.136*fracture
 save('inlet_rough',255*rough)
 save('inlet_coat',255*sat(.78*wet+.17*tar-.564*fracture))
 save('inlet_micro',disp*226+11*d+3.9*c+16*painted-17*tar)
 # Modelled fall into the depression, fringe displacement and high spots which break the reflection.
 edgeblend=sat(1.-sat((np.abs(x)-.651)*7.27)-sat((np.abs(y)-.341)*7.47))
 height=(-.01621+edgeblend*(.0094-.01048*basin+.0073*(disp-.628)+.000265*c+.000599*b+.000712*painted+.000281*tar)-.00021)
 im=Image.fromarray(height)
 im=im.resize((505,305),Image.Resampling.LANCZOS)
 np.save(dest/'inlet_height.npy',np.array(im))
 print('asphalt z range',height.min(),height.max(),'centre',height[720,1200])
if __name__=='__main__':metal();road()
