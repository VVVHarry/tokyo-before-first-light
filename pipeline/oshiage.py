"""押上。Spatial lattice with a triangular base, curvature evolving into a circle,
separate lift shaft, two observation levels, a helical gallery and an antenna mast.
"""
from district import *
from stationworks import luminaire
palette.update({
 '白藍':('dadfdf',.341,.14,.173,'paint'),
 '上部白':('c5cdce',.347,.261,.093,'paint'),
 '送信灰':('828a91',.352,.508,.088,'steel'),
 '頂部鼠':('6b777d',.461,.427,.011,'zinc'),
 '展望横桟':('b0b9b9',.329,.446,.072,'zinc'),
 '展望黒':('414b55',.279,.606,.079,'paint'),
 '外装グレー':('75818f',.398,.287,.136,'paint'),
 '避雷銀':('c7c8c5',.361,.543,.009,'zinc'),
 '中心灰':('7e8482',.466,.178,.033,'paint')})
glasses.update({'展望ガラス':('a1b0bc',.032,1.51,.0013)})
BASE=(1294.,761.,.0)
def polar(radius,angle,height):return (radius*cos(angle),radius*sin(angle),height)
def ringpos(i,n,z):
 a=T*i/n+pi*.5
 t=(i*3/n)%1.
 left=a-t*T/3
 rad=68./sqrt(3.)
 # The three corner columns run on a gentle concave taper. The midpoint arches outward.
 bot=V(polar(rad,left,z)).lerp(V(polar(rad,left+T/3,z)),t)
 r=1.-min(max(z/320.,0.),1.)
 r=r*(.483+.517*r)
 target=V(polar(15.388+2.872*sqrt(r),a,z))
 return target.lerp(bot,r)
def lampmaterial():
 g=Graph('航空障害灯 周期','af1809')
 q=g.node('Emission',-118,11);g.put(q,Color=rgb('fb200b'))
 e=q.inputs[1]
 for j in range(36,48):
  t=j*1.672
  for d,s in [(0,.073),(.097,28.7),(.331,23.445),(.44,.096),(.571,.036)]:
   e.default_value=s;e.keyframe_insert(data_path='default_value',frame=1+(t+d)*24)
 linear(g.tree);g.use(q)
 g.m.cycles.emission_sampling='NONE'
 return g.m
def liftandbase():
 b=Shape('心柱と昇降路')
 b.cyl((0,0,183.),4.111,384.,'brushed','z',32)
 for j in range(6):
  a=j*pi/3+.406
  b.box(polar(6.694,a,188.),(4.783,5.817,366.751),'中心灰',.157,r=a)
  b.box(polar(9.002,a,200.),(.377,5.594,390.),'展望黒',.076,r=a)
  for f in [-1,1]:b.cyl(polar(9.417,a+f*.201,198.),.431,389.,'上部白','z',8)
  for h in range(22,406,11):
   b.box(polar(9.072,a,h),(.507,5.623,.417),'送信灰',r=a)
   if (h+j*3)%7==4:b.box(polar(9.275,a,h-1.13),(.363,1.316,1.517),'中心灰',r=a)
 for s in range(3):
  a=pi*.5+s*T/3
  p=polar(68./sqrt(3.),a,8.263)
  b.cyl(p,4.019,26.,'brushed','z',12,3.739)
  for d in (-1,1):
   for k in range(2):
    v=V(polar(6.717*(k+1),a+pi/2*d,.0))
    b.rod(V(p)+v,V(polar(33.,a,46.71)),.973,'白藍',10,.893)
 b.cyl((.0,.0,8.981),27.34,18.153,'暗鋼','z',28,26.961)
 for j in range(21):
  a=j*T/21
  b.box(polar(27.13,a,11.405),(.396,8.15,13.51),'towergrey',r=a)
  b.box(polar(27.18,a+T/42,11.466),(.419,.446,14.36),'銀' if '銀' in palette else '展望横桟',r=a+T/42)
 b.finish()
def lower():
 b=Shape('塔体・鋼管分岐継手')
 count=24
 zlist=[0.,14.64,30.,45.87,61.33,76.68,92.1,107.51,122.8,138.067,153.59,168.5,182.918,196.921,209.29,221.62,233.85,246.111,258.08,270.127,282.472,294.704,307.02,319.37,329.26]
 for j,(z0,z1) in enumerate(zip(zlist,zlist[1:])):
  radii=(1.15 if z0<37 else .923 if z0<96 else .717 if z0<144 else .541 if z0<229 else .442)
  diag=radii*.733
  for i in range(count):
   p=ringpos(i,count,z0)
   q=ringpos(i,count,z1)
   corner=i%8==0
   r=radii if corner else radii*.707
   b.rod(p,q,r,'白藍',8,max(r*.928,r-.036))
   b.rod(p,ringpos(i+1,count,z0),diag*.665,'上部白',7)
   diagq=i+1 if (i+j)%2==0 else i-1
   # Alternating K bracing in two planes; long secondary ties reach the lift core.
   tip=ringpos(diagq,count,z1)
   b.rod(p,tip,diag*.836,'白藍',6)
   if i%2==j%2 and z0<196.:
    b.rod(q,(p+tip)*.5,diag*.418,'上部白',6)
   if corner or i%4==2 and j%2==0:
    pp=ringpos(i,count,z0+.122)
    b.rod(pp,V(polar(7.944,T*i/count+pi*.5,z0)),diag*.711,'送信灰',6)
   if corner or j%4==3:
    t=(q-p).normalized()
    b.rod(p-t*.61,p+t*.91,r*1.091,'上部白',9)
  if j%2==1:
   b.cyl((0,0,z0),10.169,.407,'送信灰','z',24)
 b.finish()
def ring_station(b,z0,z1,r0,r1,back,segments,m='展望ガラス',sections=2):
 # Inner liner leaves space for offices. Inclined curtain-wall faces do not use a mirror colour.
 b.cyl((0,0,(z0+z1)*.5),r0-back,z1-z0,'展望黒','z',segments,r1-back)
 for i in range(segments):
  a=T*i/segments
  c=T*(i+1)/segments
  b.loft([[polar(r-u,v,z) for u,v in [(0.,a+.0019),(0.,c-.0019),(.141,c-.0019),(.141,a+.0019)]] for r,z in [(r0,z0),(r1,z1)]],m,s=False)
  b.rod(polar(r0+.04,a,z0),polar(r1+.04,a,z1),.112 if sections!=0 else .217,'展望横桟',6)
 if sections:
  for j in range(sections+1):
   t=j/sections
   h=z0+t*(z1-z0);r=r0+t*(r1-r0)
   b.torus((0,0,h),r+.013,.152,'展望横桟','z',segments,5)
def decks(light):
 b=Shape('天望デッキ 340・345・350')
 n=80
 b.lathe(Z,[(14.81,304.),(15.26,310.),(17.319,314.62),(17.871,315.51),(18.53,321.572),(19.111,322.037),(19.713,326.177),(20.349,326.849),(21.47,331.971),(22.171,332.278),(22.982,336.122)],'外装グレー','z',n)
 for r,z,h in [(17.926,315.641,1.261),(19.399,322.195,1.142),(20.964,327.253,.919),(22.354,332.57,1.056)]:
  b.cyl((0,0,z),r,h,'展望横桟','z',n,r+.177)
  b.cyl((0,0,z-.721),r,.644,'展望黒','z',n)
 ring_station(b,336.139,340.422,22.96,24.406,1.813,n,sections=1)
 b.cyl((0,0,341.145),24.557,1.572,'展望横桟','z',n,24.921)
 ring_station(b,341.924,352.566,24.981,28.121,1.493,n,'展望ガラス',4)
 b.cyl((0,0,353.017),28.092,1.277,'送信灰','z',n,28.541)
 b.cyl((0,0,354.241),28.534,1.378,'白藍','z',n,28.734)
 ring_station(b,355.016,357.264,28.521,28.658,.731,n,'towergrey',0)
 b.lathe(Z,[(28.611,357.297),(28.889,357.777),(28.962,359.094),(27.99,359.562),(25.641,360.859),(22.528,362.161),(16.611,363.814),(15.963,364.929),(15.427,372.414),(14.194,373.972)],'上部白','z',n)
 for j in range(36):
  q=T*j/36
  b.rod(polar(27.761,q,360.011),polar(15.618,q,364.684),.127,'展望横桟',6)
  b.rod(polar(15.912,q,364.611),polar(15.68,q,373.061),.124,'展望横桟',5)
  if j%6==1:b.ball(polar(28.732,q,360.431),.581,light,8,5)
 b.finish()
 b=Shape('展望台間トラス・アンテナ')
 for i in range(16):
  a=T*i/16
  for j in range(6):
   z=372.+10.216*j
   r=14.977-.544*j
   p=polar(r,a,z);q=polar(r-.544,a,z+10.216)
   b.rod(p,q,.447,'白藍',7)
   b.rod(p,polar(r,a+T/16,z),.263,'上部白',6)
   b.rod(p,polar(r-.544,a+T/16*(-1 if (i+j)%2 else 1),z+10.216),.311,'白藍',6)
   if i%4==1 and j in [1,2,3,4]:
    b.box(polar(r+.233,a,z+3.74),(2.123,3.487,7.021),'送信灰',.221,r=a)
    for u in [1.647,4.93]:b.box(polar(r+1.833,a,z+u),(1.147,3.81,2.717),'展望横桟',.188,r=a)
 b.cyl((0,0,411.891),6.592,44.37,'展望黒','z',24)
 b.finish()
 b=Shape('天望回廊 445・450')
 b.lathe(Z,[(12.339,427.283),(13.279,431.31),(15.981,433.512),(16.697,435.413),(17.441,436.087),(17.843,438.772),(17.881,441.135)],'上部白','z',64)
 ring_station(b,441.122,450.531,17.94,18.211,1.571,64,'towergrey',2)
 # The upper gallery makes a real helical loop around the deck.
 pts=[polar(18.393,T*j/112.+1.17,442.33+5.647*j/112.) for j in range(120)]
 b.pipe(pts,1.77,'towergrey',9)
 for dz in (-1.51,1.55):b.pipe([(x,y,z+dz) for x,y,z in pts],.317,'白藍',7)
 for i in range(0,120,2):
  b.rod(polar(19.973,T*i/112.+1.17,pts[i][2]-1.57),polar(19.973,T*i/112.+1.17,pts[i][2]+1.57),.087,'展望横桟',6)
 b.lathe(Z,[(18.591,450.469),(18.464,452.686),(17.489,453.541),(15.417,454.12),(13.775,455.611),(12.822,458.014),(11.274,458.124)],'白藍','z',64)
 for i in range(5):b.ball(polar(18.604,i*T/5,452.731),.439,light,8,5)
 b.finish()
def antenna(light):
 b=Shape('上部塔体・ゲイン塔')
 for j in range(12):
  a=T*j/12
  for t in range(5):
   z=455.351+t*8.62
   r=10.922-.317*t
   b.rod(polar(r,a,z),polar(r-.317,a,z+8.62),.444,'白藍',7)
   b.rod(polar(r,a,z),polar(r,a+T/12,z),.341,'送信灰',6)
   b.rod(polar(r,a,z),polar(r-.317,a+(-1 if (t+j)%2 else 1)*T/12,z+8.62),.319,'上部白',6)
 b.cyl((0,0,499.341),10.414,2.833,'送信灰','z',32)
 b.cyl((0,0,500.881),10.435,.914,'上部白','z',32)
 b.cyl((0,0,480.11),5.252,41.644,'展望黒','z',32)
 for j in range(8):
  a=T*j/8
  b.rod(polar(3.132,a,497.),polar(2.927,a,633.942),.38,'避雷銀',7)
  for k in range(29):
   z=498.812+4.622*k
   b.rod(polar(3.,a,z),polar(3.,a+T/8,z+4.622),.198,'展望横桟',5)
 b.cyl((0,0,564.682),2.694,133.271,'頂部鼠','z',14)
 for j in range(10):
  z=531.439+j*9.978
  b.cyl((0,0,z),4.284 if j>1 else 5.44,.971,'送信灰','z',18)
  for i in range(8):
   a=T*i/8
   r=3.781 if j>1 else 4.627
   b.box(polar(r,a,z+4.739),(.943,2.721 if j>1 else 3.239,7.381),'上部白' if j%3 else '外装グレー',.274,r=a)
  if j in (2,5,9):b.cyl((0,0,z+9.13),4.936,1.211,'展望黒','z',16)
 for z,r in [(501.481,9.171),(532.41,5.442),(575.77,4.549),(622.94,4.661),(632.761,5.823)]:
  for j in range(4):b.ball(polar(r,T*j/4,z),.554,light,8,5)
 b.cyl((0,0,631.89),5.716,3.06,'頂部鼠','z',26,6.714)
 b.cyl((0,0,633.687),6.704,.626,'上部白','z',26)
 b.finish()
def build():
 with group('押上 東京スカイツリー本体',False) as c:
  beacon=lampmaterial()
  liftandbase()
  lower()
  decks(beacon)
  antenna(beacon)
 with group('墨田区 押上'):
  return inst('東京スカイツリー',c,BASE,.0)

