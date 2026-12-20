"""Ballast shoulders turn down to a trench in the wide gap between each platform pair."""
from form import *
from optics import palette,stone
palette.update({
 '道床 赤茶':('5f4735',.759,.036,0,'brake'),
 '道床 濃灰':('35322e',.843,.012,0,'stone'),
 '道床 玄武':('555455',.792,.015,0,'stone'),
 '道床 新石':('999787',.753,.007,0,'stone'),
 '道床 錆染':('72472f',.835,.048,0,'brake'),
 '道床 薄赤':('806350',.829,.029,0,'stone'),
 '道床 斑岩':('73665b',.762,.01,0,'stone'),
})
@lru_cache(None)
def aggregate(zone):
 name='道床 基層 '+str(zone)
 shade=[(.291,.231,.192),(.249,.237,.226),(.608,.552,.468),(.366,.269,.198)][zone]
 return stone(name,'gravel_floor_03',1.83+zone*.182,shade,.954,.033,.165,wet=.056)
def height(dx):
 x=abs(dx)
 if x<.28:return -.251-.012*x
 if x<.82:return -.237
 if x<1.169:return -.237+(x-.82)*.077
 if x<1.452:return -.21+.033*(x-1.169)
 return max(-.341,-.201-.358*(x-1.452))
def parallel(b,x,a,z):
 for s in (-1,1):
  for lo,hi,k in [(.0,.34,0),(.34,.855,3),(.855,1.352,1),(1.352,1.853,0)]:
   b.profile((x,(a+z)/2,0),[(s*lo,-.45),(s*hi,-.45)]+[(s*i,height(i)-.008) for i in np.linspace(hi,lo,5)],z-a,aggregate(k))
def chip(b,x,y,z,R,mat,large=False):
 # Angular fractured grains. Points penetrate the supporting aggregate.
 a=R.random()*T;c=cos(a);s=sin(a)
 r=R.uniform(.014,.032) if not large else R.uniform(.022,.033)
 w=r*R.uniform(.679,1.131);h=r*R.uniform(.734,1.195)
 p=len(b.v);slot=b.slot(mat)
 da=R.uniform(-.31,.31)*r;db=R.uniform(-.38,.38)*w
 for t,u,v in [(1,0,0),(.12,1,.087),(-1,.145,-.13),(-.33,-1,0),(-.11,.132,1),(.0,0,-1.)]:
  j=t*r*R.uniform(.89,1.118);k=u*w*R.uniform(.811,1.226)
  b.v.append((x+j*c-k*s+da*v,y+k*c+j*s+db*v,z+h*(v+R.uniform(-.183,.16))))
 for i in range(4):
  b.poly((p+i,p+(i+1)%4,p+4),slot)
  b.poly((p+(i+1)%4,p+i,p+5),slot)
def ballast_tile(id,g):
 R=random.Random(8785+33*id)
 b=Shape('まくらぎ下・道床肩 '+str(id))
 clean=['道床 玄武','道床 新石','砕石3','道床 濃灰','砕石6','砕石2','道床 斑岩']
 stain=['道床 赤茶','砕石5','道床 錆染','道床 濃灰','道床 薄赤','砕石4']
 for i in range(1412):
  y=R.uniform(-.313,.313)
  x=R.uniform(-1.824,1.824) if i<1146 else R.choice([-1,1])*R.uniform(1.096,1.527)
  v=abs(x)
  if v<1.138 and abs(y)<.129:continue
  if abs(v-g)<.084 and abs(y)<.185:continue
  near=abs(v-g)<.265
  z=height(x)+R.uniform(-.009,.01)-.005
  chip(b,x,y,z,R,R.choice(stain if near or R.random()<.088 else clean),v>1.109)
 return b

def aisle(i,x):
 # A graded, permeable centre. Separate narrow runs for the buried cables,
 # stone shoulder, grated catch pit and stepped channel lids.
 b=Shape('線間の通路・側溝 '+str(i))
 a,z=2.317,161.43
 L=z-a;mid=(a+z)/2
 for f in (-1,1):
  b.profile((x,mid,0),[(.143*f,-.391),(2.136*f,-.391),(2.136*f,-.322),(1.628*f,-.288),(.56*f,-.303),(.143*f,-.321)],L,aggregate((i+(f==1))%2))
 b.box((x,mid,-.301),(.574,L,.162),'darkcon')
 b.box((x+.371,mid,-.277),(.163,L,.108),'溝')
 b.cyl((x+.487,mid,-.208),.033,L,'wire','y',8)
 b.cyl((x+.417,mid,-.208),.029,L,'硬質管','y',8)
 R=random.Random(634+i)
 n=round(L/1.219)
 for j in range(n):
  y=a+(j+.5)*L/n
  if j%9==1:
   b.box((x,y,-.213),(.535,L/n-.007,.028),'暗鋼')
   for u in np.arange(-.572,.591,.051):b.box((x,y+u,-.186),(.516,.014,.027),'溝')
   for u in [-.206,.206]:b.box((x+u,y,-.178),(.027,L/n-.008,.015),'gi')
  else:
   b.box((x+R.uniform(-.004,.004),y,-.199),(.533,L/n-.013,.057),R.choice(['点検道','点検道','古灰','灰庇','kerb']),.006)
   for f in (-1,1):b.box((x,y+f*.431,-.17),(.115,.043,.006),'護岸鋼')
  if j%3!=1:
   b.box((x+.438,y,-.183),(.233,.038,.013),'亜鉛')
   b.box((x+.535,y,-.219),(.021,.042,.094),'溝')
  if j%22==4:
   b.box((x-.553,y,-.287),(.593,.734,.166),'brushed',.007)
   b.box((x-.553,y,-.157),(.447,.62,.153),'溝',.009)
   b.box((x-.553,y,-.081),(.485,.653,.038),'護岸鋼',.004)
   for f in (-1,1):b.cyl((x-.751,y+f*.223,-.051),.013,.022,'bolt','z',6)
 b.finish()
 stock=[]
 for j in range(73):
  y=a+(j+.5)*2.178
  for f in (-1,1):
   q=(x+f*1.199,y,-.304)
   if len(stock)<11:
    b=Shape('線間砕石 '+str(len(stock)))
    for h in range(902):
     dx=R.uniform(-.63,.63)
     chip(b,dx,R.uniform(-1.087,1.087),R.uniform(-.008,.011),R,R.choice(['道床 赤茶','砕石6','道床 斑岩','道床 濃灰','道床 玄武','砕石3','道床 新石']))
    stock.append(b.finish(q,(j%2)*pi))
   else:clone(stock[R.randrange(len(stock))],q,pi*R.randrange(2))

