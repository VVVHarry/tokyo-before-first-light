"""Shared electric, CATV and telephone distribution on small Kanto streets.
The line of wooden or centrifuged concrete shafts is passed as a ground path.
The secondary cables are strung lower than the 6.6 kV overhead circuit.
"""
from form import *
from finishes import *
from permanent import insulator
from ironwork import *
from stationworks import luminaire
palette.update({
 '碍子緑':('b0b9ad',.269,.018,.145,'ceramic'),
 '鋼灰':('777972',.371,.622,.064,'zinc'),
 '変圧器':('84867d',.31,.268,.069,'enamel'),
 'ケーブル被覆':('2b2c2e',.563,.096,.0,'rubber'),
 '保護緑':('42694b',.423,.091,.081,'rubber'),
 '電柱茶':('5c4935',.619,.064,0.,'cast'),
 '灯緑':('495d55',.349,.26,.182,'enamel'),
 '接地':('806f4c',.418,.453,.112,'steel')})
def streetlamp(b,p,h=5.13,old=1,lit_now=True,rot=0.,reach=1.12):
 # Primary beam intersects the actual carriageway. Globe is shaded above by the metal hood.
 c=Shape('道路照明灯')
 x,y,z=p
 shade='灯緑' if old else '白鋼板'
 c.cyl((0,0,.221),.107,.55,shade,'z',22,.093)
 c.cyl((0,0,h*.508),.078,h*.986,shade,'z',22,.045)
 c.cyl((0,0,.072),.158,.117,'gi','z',20,.127)
 c.torus((0,0,.14),.104,.012,shade,'z',18,5)
 c.slab((-.109,0,.431),(.076,.292),.016,.009,'mild','x')
 c.slab((-.121,0,.431),(.068,.275),.012,.008,shade,'x')
 for v in (-1,1):c.cyl((-.128,0,.435+v*.107),.0071,.011,'satin','x',7)
 for u in [1.292,2.857,h-.167]:
  c.cyl((0,0,u),.084-.00566*u,.093,'鋼灰','z',13)
 c.pipe([(0,0,h-.421),(0,0,h+.017),(-.273,0,h+.281),(-reach,0,h+.491)],.038,shade,12,.255)
 far=(-reach-.159,0,h+.48)
 c.slab(far,(.557,.204),.115,.078,shade,'z',6,(0,.149,0))
 c.slab((-reach-.166,0,h+.435),(.551,.214),.039,.081,'鋼灰','z',6,(0,.149,0))
 c.ball((-reach-.171,0,h+.412),(.243,.088,.082),'tube' if lit_now else 'poly',17,7)
 for s in (-1,1):c.rod((-reach-.211,s*.097,h+.439),(-reach+.021,s*.057,h+.383),.004,'mild',6)
 if lit_now:
  q=luminaire('道路灯 街路',V(p)+matrot(rot)@V((-reach-.17,0,h+.296)),9.282 if old else 13.125,(.424,.137),(1.,.716,.457) if old else (.715,.812,1.),tuple(matrot(rot)@V((-.25,0,-1.))),136)
 b.add(c,p,rot)
def transformer(b,h,sgn,variant):
 x=.357*sgn
 mt='変圧器' if variant else '鋼灰'
 b.box((x*.53,.0,h-.423),(.811,.497,.085),'鋼灰',.006)
 for f in [-1,1]:
  b.beam((0.,f*.181,h-.943),(x*1.28,f*.181,h-.413),(.056,.046),'鋼灰')
 b.cyl((x,0,h),.26,.826,mt,'z',20)
 for z in (-.373,-.23,.234,.373):
  b.torus((x,0,h+z),.266,.011,'鋼灰','z',21,5)
 for k in range(16):
  phi=(k+.5)*T/16.
  b.box((x+.26*cos(phi),.26*sin(phi),h),(.063,.017,.615),mt,r=phi)
 b.cyl((x,0,h+.437),.29,.054,'鋼灰','z',24)
 b.cyl((x,0,h+.47),.241,.047,mt,'z',20,.044)
 for v in [-1,0,1]:
  y=v*.14
  insulator(b,(x,y,h+.473),(x,y,h+.641),'碍子緑',3,.048)
  b.pipe([(x,y,h+.641),(x,y,h+.839+abs(v)*.149),(x*.438,y,h+.832+abs(v)*.149),(x*.368,y,h+1.328)],.012,'wire',6,.13)
 b.box((x+.291*sgn,0,h),(.019,.264,.197),mt,.008)
 b.plate((x+.303*sgn,0,h),(.219,.102),ink('danger'),'x' if sgn>0 else '-x')
@lru_cache(None)
def fullpole(detail,variant,sh,ward):
 R=random.Random(97005+variant*21+detail)
 H=10.617+sh
 steel=variant%5==3
 with group('電信柱 支持具 '+str(variant),False) as c:
  b=Shape('支持柱・配電用腕金')
  base='電柱茶' if steel else oldcon('コンクリート電柱','aea79b',.437,2.17)
  b.cyl((0,0,H*.485),.177,1.037*H,base,'z',23 if detail else 10,.094)
  b.cyl((0,0,.119),.215,.374,'kerb','z',19,.193)
  b.cyl((0,0,H+.032),.117,.082,'亜鉛','z',11,.096)
  if detail:
   for i in range(6,27):
    s=-1 if i%2 else 1
    r=.172-(.084/H)*(i*.34)
    b.cyl((.0,(r+.067)*s,i*.34),.0094,.163,'gi','y',7)
    b.cyl((.0,(r+.147)*s,i*.34),.016,.021,'weld','y',8)
    b.cyl((.0,(r+.012)*s,i*.34),.022,.029,'bolt','y',6,s=False)
   for i,h in enumerate([.481,.778,1.447,2.186,2.287,3.968,4.432,4.994,5.574,5.728,6.13,6.843,7.639,H-1.213,H-.677]):
    r=.183-.081*h/H
    b.cyl((0,0,h),r,.038,'鋼灰' if i%3 else 'mild','z',17)
    b.box((0,r,h),(.086,.034,.047),'溝',.003)
   b.box((-.165,0,1.829),(.022,.16,.515),'gi',.006)
   b.plate((-.178,0,1.831),(.147,.482),ink('district'+str(ward)),'-x')
   b.box((-.156,.0,2.951),(.021,.157,.418),'白鋼板',.007)
   b.plate((-.169,0,2.95),(.137,.406),ink('polepower' if ward==1 else 'private'),'-x')
   if variant%2:
    x=-.307
    electrical(b,(x,0,4.374),(.427,.634,.257),'変圧器',-1,'equip')
    for j in range(3):
     u=(j-1)*.067
     b.pipe([(x,u,4.097),(x,u,3.755),(x-.045,u,3.516),(x-.09,u,3.275),(-.451,u,3.506),(-.471,u,3.711),(-.276,u,3.912),(-.226,u,4.771),(-.198,u,5.489)],.017,'ケーブル被覆',7,.163)
   z=5.546+(variant%3)*.426
   b.box((-.161,0,z),(.209,.431,.263),'黒鉄' if '黒鉄' in palette else 'weld',.011)
   for k in [-1,1]:
    b.rod((-.171,.119*k,z),(-.171,.344*k,z),.07,'wire',9,.043)
   if variant%2==0:
    for i in range(3):b.torus((-.231-.021*i,.0,z-.371),.293+.021*i,.012,'ケーブル被覆','x',28,6)
    b.box((-.25,-.307,z-.371),(.126,.062,.041),'保護緑',.005)
   for u in [1,-1]:
    b.pipe([(.061,.177*u,.0),(.057,.181*u,3.824),(.017,.189*u,5.179),(.044,.172*u,6.374),(.037,.139*u,H-1.031)],.018 if u<0 else .023,'ケーブル被覆',7,.25)
   if variant%3==1:
    transformer(b,H-2.574,1,variant%2)
  for ix,(h,W,N,s) in enumerate([(H-.261,2.336,3,1),(H-1.472,1.641,4,-1),(H-3.879,1.811,2,1)]):
   y0=s*.144
   b.box((0,y0,h),(W,.091,.112),'鋼灰',.004 if detail else 0)
   if detail:
    b.box((0,s*.096,h),(.441,.106,.236),'gi',.006)
    for f in [-1,1]:
     b.beam((f*.088,y0,h-.649),(f*.381*W,y0,h-.047),(.039,.032),'鋼灰')
     b.cyl((f*W*.422,y0,h),.023,.151,'bolt','y',6)
   for j in range(N):
    x=W*.893*(j/(N-1)-.5)
    if detail:
     insulator(b,(x,y0,h+.017),(x,y0,h+.241),'碍子緑',3,.071)
     b.cyl((x,y0,h+.253),.037,.094,'weld','z',10)
    else:b.cyl((x,y0,h+.155),.055,.232,'碍子緑','z',7)
  b.finish()
 return c
def run_cables(path,z=0,rot=0,ward=1,phase=0,detail=True,shift=0):
 R=random.Random(18809+phase)
 b=Shape('架空線・電話線 '+str(phase));axes=[]
 H=10.617+shift
 for j,(x,y) in enumerate(path):
  p=(x,y,z)
  inst('電柱・路上変圧器',fullpole(detail,(phase+j)%5,shift,ward),p,rot)
  axes.append((V(p),matrot(rot)))
 for j,((p,r),(q,r2)) in enumerate(zip(axes,axes[1:])):
  for a,(h,w,n,s) in enumerate([(H-.261,2.336,3,1),(H-1.472,1.641,4,-1),(H-3.879,1.811,2,1)]):
   if not detail and a==1:continue
   for i in range(n):
    x=w*.893*(i/(n-1)-.5)
    v=V((x,.144*s,h+.254))
    hanger_wire(b,p+r@v,q+r2@v,.0193*(p-q).length+R.uniform(.075,.294),.0137 if a!=2 else .021,'wire',14,R.uniform(-.136,.155))
  if not detail:continue
  for i in range(4):
   a=V((-.185,0,5.408+(.063 if i!=3 else .413)*i+((phase+j)%3)*.216))
   c=V((-.185,0,5.408+(.063 if i!=3 else .413)*i+((phase+j+1)%3)*.216))
   start=p+r@a;end=q+r2@c
   low=R.uniform(.378,.461) if i!=3 else .253
   hanger_wire(b,start,end,low,.018 if i else .033,'ケーブル被覆',21,.026)
   if i==0:
    for u in [.089,.187,.336,.516,.682,.824,.941]:
     pos=start+(end-start)*u-V((0,0,low*4*u*(1.-u)))
     b.rod(pos-V((0,0,.043)),pos+V((0,0,.189)),.027,'mild',6)
 b.finish()

def shinagawa():
 with group('品川区・電柱・露出幹線'):
  run_cables([(10.227,y) for y in [-69.214,-43.129,-21.575,1.914,24.88,45.35,67.76]],.076,0,1,8)
  run_cables([(-16.49,y) for y in [-88.316,-65.907,-33.923,-8.329,19.264,41.468]],.067,pi,1,5)
  run_cables([(x,15.477) for x in [12.551,31.321,52.791,78.577]],.079,-pi/2,1,3,True,.613)
  run_cables([(x,8.274) for x in [13.227,36.267,57.99,81.03]],.076,pi/2,1,12,False,-.317)
  run_cables([(29.731,y) for y in [-39.,-16.,6.,20.853,47.,69.]],.081,0.,1,9,False,-.69)
  a=Shape('品川 晨灯')
  for j,(x,y,z,r,h,on) in enumerate([(-16.541,-58.643,.074,pi,5.458,True),(-16.494,-35.182,.071,pi,5.35,True),(-15.144,-11.177,-.019,pi,5.37,False),(-8.622,15.84,-.017,1.28,5.312,True),(10.014,8.385,.087,.454,5.452,True),(9.914,28.119,.081,.167,5.664,False),(23.616,15.347,.081,1.646,4.841,True),(39.341,8.517,.081,-pi/2,5.327,True)]):
   streetlamp(a,(x,y,z),h,j%3!=0,on,r,1.23)
  for f in [-1,1]:
   p=V((12.551 if f>0 else 13.227,15.477 if f>0 else 8.274,6.163))
   q=V((10.227,24.88 if f>0 else 1.914,6.418))
   for i in range(3):
    start=p+V((.0,.184,i*.233))
    end=q+V((-.118,.0,i*.141))
    hanger_wire(a,start,end,.381+.043*i,.014,'wire',13,-.065)
  a.finish()

