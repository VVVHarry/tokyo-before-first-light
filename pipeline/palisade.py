"""神田川。Compound retaining walls, revetments, access walk, abutments and natural colonisation.
Both the high and low shore are split along the *skew* of the tunnel.
"""
from marunouchi_bridge import *
from canopy import lightblade,chlorophyll,shrub,vec,rig
from ironwork import spec_fence
from finishes import *
palette.update({
 '緑青柵':('3b6253',.446,.353,.03,'paint'),
 '土のう':('7f745b',.673,.0,.0,'stone'),
 '点検道':('807d75',.658,.0,.012,'stone'),
 '護岸鋼':('636962',.481,.364,.032,'zinc'),
 '岸壁錆':('61402f',.66,.184,.016,'iron'),
 '水際':('484739',.767,.022,.052,'stone'),
})
def wetface(name,c,moss):
 g=Graph(name,c);v=g.uv()
 # Permeability and tacky black growth from two different water levels, irregularly feathered.
 uv=g.scale(v,(.313,.313,.25))
 tex=g.image(PBR/'chipped_concrete_Diffuse.jpg',uv,box=True,y=477)
 col=g.colors(colorprod(c,2.41),tex.outputs[0],.96,'MULTIPLY',x=-387,y=691)
 leak=g.noise(g.scale(v,(3.337,3.09,.338),y=-631),1.,4.031,.614,x=-1078,y=-448,label='目地からの水')
 stain=g.noise(v,1.242,3.61,.712,x=-1106,y=67,label='苔・自然種')
 signal=addval(g,prod(g,leak,.432),prod(g,stain,.568))
 relief=g.image(PBR/'chipped_concrete_Displacement.jpg',uv,True,True,y=-351)
 top=addval(g,coord(g,'Z'),prod(g,stain,.307))
 dark=ramp(g,top,-8.389,-8.789,.198,.887)
 col=g.colors(col,rgb('20211a'),dark,x=-84,y=556)
 mossy=prod(g,ramp(g,signal,.489,.721),moss)
 col=g.colors(col,rgb('393323'),mossy,x=131,y=721)
 rough=ramp(g,top,-9.351,-8.357,.227,.73)
 return g.surface(col,rough,.04,.088,g.bump(relief.outputs[0],.39,.016))
def wedge(b,pts,material,base=-275.,limit=683.,lo=True,hi=True):
 # Back-fill and granite stop on either side of the tunnel. Straight sides share their endpoints.
 if signed(pts)<0:pts=pts[::-1]
 if lo:b.loft([[(x,base,z) for x,z in pts],[(x,x+35.246,z) for x,z in pts]],material,flip=True,s=False)
 if hi:b.loft([[(x,x+46.754,z) for x,z in pts],[(x,limit,z) for x,z in pts]],material,flip=True,s=False)
def masses():
 with group('川岸 土工と擁壁'):
  b=Shape('橋台切取り')
  soil=oldcon('護岸 風化した骨材','776348',.761,3.45)
  slope=oldcon('護岸 コンクリート','8a8273',.82,4.117)
  wet=wetface('護岸 水際','625744',.834)
  # South: the river bed, battered steps, grassy incline, upper anchors and the rail bed.
  wedge(b,[(-10.178,-12.),(-10.15,-8.681),(-9.714,-8.373),(-6.293,-6.734),(-3.217,-1.29),(-2.717,-1.155),(24.,-1.243),(24.,-12.)],soil)
  wedge(b,[(-10.464,-11.17),(-10.372,-8.583),(-9.678,-8.553),(-9.537,-10.18)],wet)
  wedge(b,[(-6.382,-7.115),(-5.946,-5.582),(-3.273,-1.265),(-2.717,-1.328),(-5.639,-6.727)],slope)
  wedge(b,[(-3.384,-1.682),(-3.391,-.445),(-2.884,-.425),(-2.711,-1.75)],slope)
  # Near the JR trough the deck itself forms the lid over the tunnel down to the bore.
  b.box((-3.087,177.,-.894),(.626,882.,.842),slope)
  b.box((-3.136,177.,-.424),(.774,882.,.136),'笠木',.009)
  b.box((10.264,385.,-5.381),(27.135,570.,9.131),'darkcon')
  # North: the terraced hospital/temple side is higher. There is a maintenance footpath at the toe.
  from kawabata import terrain
  terrain(b,slope)
  wedge(b,[(-32.493,-10.424),(-32.486,-7.136),(-33.154,-7.103),(-33.418,-10.33)],wet)
  # Fill around the invisible sections of the two bores; leave the running clearance open.
  b.box((-101.836,169.,.011),(108.56,865.,.815),'form')
  b.box((-22.904,191.,-13.291),(87.065,960.,1.474),'澱み')
  # The northern river mouth carries the railway below the top road, between the banks.
  b.profile((0,0,0),[(-37.511,-1.278),(-37.526,.677),(-36.739,.177),(-34.85,-1.287)],13.77,slope)
  # Cap and fence over the JR wing walls have their own profile. No soil face across the tracks.
  b.finish()
def upperwall():
 b=Shape('法面吹き付け工とアンカー')
 R=random.Random(7711)
 wall=oldcon('擁壁 補強','998f7f',.734,3.17)
 rim=oldcon('擁壁 控え壁','787163',.796,3.71)
 # Batter at the toe, sheet drainage at the joints, deep beam caps around anchors.
 for i in range(-26,54):
  ztop=-1.581+R.uniform(-.027,.021)
  y=(i+.5)*3.613
  if 27.<y<46.:continue
  d0=R.uniform(.947,1.039)
  x=-3.317;df=3.987*d0
  def P(t,v,a=0):return (x-2.498*t+a,y+v,ztop-t*df)
  if (i+3)%7 not in [1,2,5]:
   lo=R.choice([.671,.651,.942])
   for s in (-1,1):
    b.beam(P(.073,.794*s,-.022),P(lo,.794*s,-.025),(.363,df*.048),wall,.017)
    b.beam(P(.13,.794*s,-.056),P(.654,.794*s,-.033),(.237,.192),wall,.009)
   for t in (.13,.51,.654):b.beam(P(t,-1.56,-.128),P(t,1.55,-.128),(.245,.273),rim,.011)
   for s in (-1,1):
    for j in [.13,.652]:
     u,v,h=P(j,.795*s,-.231)
     b.rod((u,v,h),(u-.162,v,h+.131),.131,'護岸鋼',8)
     b.rod((u-.17,v,h+.139),(u-.195,v,h+.159),.188,'古灰',11)
  else:
   for j in range(2):
    k=R.uniform(.7,.986);v=.834*(2*j-1)
    b.profile((0,y+v,0),[(P(u,0,q)[0],P(u,0,q)[2]) for u,q in [(0,-.119),(k,-.226),(k,.19),(0,.225)]],1.689,wall)
    for a in range(1,4):
     p=P(a*.181,v,-.21)
     b.rod(p,(p[0]-.117,p[1],p[2]+.068),.087,'brushed',9)
  u=y-1.726
  b.profile((0,u,0),[(-3.468,-1.178),(-5.547,-4.114),(-5.217,-5.823),(-3.187,-3.428),(-3.207,-1.193)],.264,rim)
  if i%5==2:
   b.pipe([(-3.411,u,-.96),(-3.64,u,-1.282),(-5.87,u,-5.143),(-5.882,u,-5.719),(-6.291,u,-6.064)],.124,'排水',10,.252)
   for s in range(3):
    p=P(.121+.283*s,-1.739,-.371)
    b.rod(p,(p[0]-.072,p[1],p[2]-.133),.149,'護岸鋼',8)
 for t in range(-54,95):
  y=2.127*t
  b.box((-3.175,y,-.334),(.528,2.116,.188),'笠木',.009)
  b.box((-3.279,y+.117,-.184),(.142,.099,.168),'溝')
  for s in [-1,1]:b.cyl((-3.231,y+.117+s*.046,-.195),.023,.063,'bolt','z',6)
 for i in range(3):
  b.cyl((-3.451,44.,-.639-i*.116),.051,314.,'通信線' if i!=1 else '鉄灰','y',9)
 for j in range(-31,52):
  b.box((-3.41,j*3.87,-.797),(.245,.051,.631),'護岸鋼',.009)
  b.box((-3.451,j*3.87,-1.113),(.214,.053,.031),'護岸鋼')
 spec_fence(b,None,-3.238,-220.,-.255,466.,1.017,m='緑青柵',fill='wire',gap=1.94)
 b.finish()
def north():
 b=Shape('北岸の点検路')
 m=oldcon('北岸 護岸壁','807768',.667,3.771)
 from kawabata import cheek
 cheek(b,m)
 for a,z in [(-227.,-4.701),(15.216,226.)]:
  mid=(a+z)/2;L=z-a
  b.box((-33.225,mid,-6.241),(1.688,L,1.876),m,.012)
  b.box((-33.203,mid,-5.291),(1.814,L,.158),'点検道',.013)
  b.box((-33.952,mid,-5.146),(.186,L,.214),'笠木',.004)
  b.box((-34.143,mid,-3.787),(.459,L,3.796),m)
  b.box((-35.442,mid,-2.341),(2.919,L,.796),'土のう')
  b.box((-35.137,mid,-1.984),(2.224,L,.177),'点検道')
  b.box((-34.174,mid,-1.846),(.76,L,.256),'笠木',.013)
  spec_fence(b,None,-34.107,a,-1.72,L,1.177,m='緑青柵',gap=2.348,fill='wire')
  for y in np.arange(a+.58,z-.33,4.54):
   b.box((-33.896,y,-3.563),(.282,.303,3.287),'古灰',.006)
   b.box((-32.425,y,-6.214),(.118,.374,1.966),'水際',.017)
   for j in range(3):b.cyl((-32.373,y,-5.61-.414*j),.075,.096,'護岸鋼','x',9)
   if -53<y<155 and int(y)%3:
    b.cyl((-33.856,y+.211,-3.684),.074,3.191,'溝','z',10)
    b.box((-33.752,y+.312,-5.236),(.342,.547,.219),'古灰')
  b.cyl((-33.759,mid,-3.85),.077,L,'硬質管','y',8)
  b.cyl((-33.759,mid,-4.074),.091,L,'排水','y',8)
 b.finish()
@lru_cache(None)
def vine(seed,slope=.0):
 """Creepers start at a wet seam and cling to the battered face. Negative x points out."""
 R=random.Random(seed+7714)
 with group('ツタの房 '+str(seed),False) as collection:
  b=Shape('這い下るツタ')
  greens=[chlorophyll(R.choice([0,1,2,5,7,14,15,16,17,18]),True) for i in range(4)]
  dry=chlorophyll(R.choice([9,10,13]),False)
  for j in range(11):
   lean=R.uniform(-.31,.31)
   y=R.uniform(-.39,.39)
   top=V((.061,y,.061))
   L=R.uniform(.641,2.274)
   m=R.uniform(.08,.172);old=top
   n=int(L/.083)
   for i in range(n):
    q=(i+1)/n
    adj=q*L
    ang=R.uniform(-.22,.22)
    p=V((-.053-slope*adj-m*(1-exp(-q*33.))-.034*sin(q*19.+j),y+lean*q+.047*sin(q*7.+j),-.028-adj))
    b.rod(old,p,.0066-.0041*q,'蔓',4)
    for s in [-1,1]:
     g=old+(p-old)*R.uniform(.263,.939)
     stem=g+V((-.035,s*R.uniform(.011,.073),-.039))
     b.rod(g,stem,.002,'蔓',3)
     wid=R.uniform(.104,.196)
     d=vec(pi+s*.731+ang,R.uniform(-1.07,-.15))*wid
     lightblade(b,stem,d,wid*.743,ang+.99*s,R.choice(greens) if R.random()<.964 else dry,False)
     if R.random()<.517:
      f=vec(pi+s*.866+ang,R.uniform(.136,.633))*wid*.724
      lightblade(b,g,f,wid*.614,R.uniform(-1.06,1.06),R.choice(greens),False)
    old=p
  b.finish()
 return collection
@lru_cache(None)
def sedge(seed):
 from planting import blade
 R=random.Random(seed*1477+7)
 with group('流路際スゲ',False) as c:
  b=Shape('スゲ')
  for i in range(84):
   x=R.uniform(-.207,.171);y=R.uniform(-.344,.344)
   a=R.uniform(0,T);l=R.uniform(.143,.395)
   t=R.uniform(1.243,2.38)
   blade(b,x,y,x*.423-.071,a,t,l,R.uniform(.012,.029),R.uniform(.638,1.47),chlorophyll(R.choice([1,2,3,4,7,9,10,15,18,19]),True),4)
  b.finish()
 return c
def living():
 R=random.Random(55348)
 from slope import cling
 with group('斜面 森林と野草'):
  cling()
  for y0,y1 in [(-48.,24.137),(43.62,119.91),(140.3,182.4)]:
   for j in range(int((y1-y0)*1.91)):
    y=R.uniform(y0,y1)
    if y>26 and y<45:continue
    x=R.uniform(-9.937,-6.434)
    h=-8.53+(x+9.947)*.478
    q=R.uniform(.463,1.241)
    if j%5 in [0,1]:
     inst('イタドリ',shrub(j%7),(x,y,h),R.random()*T,scale=(q,q,q*1.07))
    elif y<114.:
     inst('スゲ',sedge(j%7),(x,y,h+.048),R.uniform(-.07,.07),scale=(q,q,q))
   for y in np.arange(y0,y1,.573):
    if sin(y*.233)+sin(y*.773)>.812 and y<65:continue
    s=R.uniform(.642,1.218)
    inst('水辺',sedge(R.randrange(7)),(-10.039,y,-8.524),R.uniform(-.11,.17),scale=(s,s,s))
   # Retain the other bank's random stream. Only the leaking seams carry
   # local clumps along the coping and at the toe. Large leaders are unique.
   Q=random.Random(4117+round(y0*109))
   for t in np.arange(y0+.524,y1-.191,1.206):
    if 26.<t<45.:continue
    r=R.uniform(.641,1.618)
    if R.random()<.343 and t>13:continue
    R.randrange(6)
    if R.random()<.807:
     seed=R.randrange(7);yy=t+Q.uniform(-.648,.79)
     if sin(yy*.224)+.46*cos(yy*1.54)>-.24:
      inst('擁壁の天端',vine(seed),(-3.426,yy,-.304),Q.uniform(-.091,.12),scale=(r*.411,r*Q.uniform(.636,1.61),r*Q.uniform(.13,.433)))
    if R.random()<.583:
     seed=R.randrange(6);yy=t+Q.uniform(-.514,.573)
     if cos(yy*.42-.763)+.28*sin(yy*.32)>-.284:
      inst('草の中のツタ',vine(seed,.611),(-6.172,yy,-6.327),Q.uniform(-.176,.189),scale=(r*1.18,r*.976,.734*r))
  for a,z in [(-37.,-4.743),(15.338,119.614),(140.3,204.911)]:
   for y in np.arange(a+.52,z,.843):
    if sin(y*.33)+.7*sin(y*1.414)<-.521:continue
    r=R.uniform(.417,1.211)
    inst('北岸 水路',vine(R.randrange(6)),(-32.436,y,-5.216),pi,scale=(r,r,r))
   if a==15.338:
    shrubs((-34.544,a,-1.833),1.507,0.,.739,.562,181)
    shrubs((-34.49,19.282,-1.833),6.7,0.,.719,.63,183)
    shrubs((-34.627,26.,-1.833),z-26.,0.,1.313,.792,186)
   else:shrubs((-34.627,a,-1.833),z-a,0.,1.313,.792,186)
   for j,y in enumerate(np.arange(a+.888,z,7.28)):
    if 28<y<100 and j%2==0:continue
    if y<-21:continue
    size=R.uniform(.639,1.3);ang=R.uniform(0,T)
    if a==15.338:
     if j==0:tree((-34.932,y,-1.892),502,'bay',.767,1.137,False,'R')
     if j==1:
      from yushima import camphor
      camphor((-34.742,y-1.328,-1.892),1387,10.824,(.497,-.937,0))
     if j==3:tree((-34.949,y+2.78,-1.892),503,'street',.812,-.317,False,'R')
     if j==5:tree((-34.916,y+.926,-1.892),534,'bay',1.092,-.067,quay=True)
     if j==7:tree((-35.141,y+1.55,-1.892),556,'z',.933,.113,quay=True)
     if j>=9 and j!=12:tree((-34.893,y-.818+1.26*sin(j*7),-1.892),530+j%4,'street' if j in (9,11) else 'bay' if j==14 else 'z',size*.934,.114*cos(ang),quay=True)
    else:
     tree((-35.45,y,-1.892),501+j%5,'bay' if j%4==0 else 'z',size,ang,False,'R' if y<44 else '')
   margin(-34.334,a,z,-1.714,1.729,seed=483)
  for f in [-1,1]:
   for d in [-1,1]:
    u=d*4.177;s=f*(PORTAL-.944)
    for j in range(3):
     x=-21.+(s+u)*.70710678;y=20.+(s-u)*.70710678
     r=R.uniform(.256,.538)
     inst('坑口',vine(5+j%2),(x,y,METRO+4.309),pi*.25+(pi if f<0 else .0),scale=(r,r,.39+j*.18))
     u+=.231*d
def build():
 masses();upperwall();north();living();shoulders()

def shoulders():
 """Ivy follows damaged coping and spreads to the buttress. Keep a clear fan in front of each bore."""
 R=random.Random(71561)
 b=Shape('坑門笠石と側壁')
 stone=oldcon('坑門面と改修跡','6b695f',.91,3.93)
 P=lambda u,s,z:(-21.+(u+s)*.707106781,20.+(s-u)*.707106781,METRO+z)
 for f in [-1,1]:
  u0=f*4.37
  # Inner returns start immediately outside the gable. Their base disappears below river level.
  sect=[(17.81,-3.886),(17.81,-.516),(18.711,.113),(20.38,1.287),(21.148,4.226),(22.132,4.34),(28.731,4.331),(28.731,-3.876)]
  a=Shape('翼壁')
  a.profile((u0,0,0),sect,.367,stone,'x')
  a.pipe([(u0,17.819,-.523),(u0,18.711,.114),(u0,20.448,1.331),(u0,21.193,4.287),(u0,22.133,4.37),(u0,28.437,4.361)],.096,'笠木',7,.143)
  a.box((4.497*f,24.661,4.261),(.647,6.89,.24),'笠木',.032)
  a.box((u0,20.682,-.438),(.816,.65,4.831),stone,.043)
  a.box((u0,20.697,2.053),(.841,.871,.201),'古灰',.017)
  a.finish(ORIGIN,RZ)
  for s in np.arange(21.12,26.771,.492):
   v=R.uniform(.439,1.03)
   inst('坑門のツタ',vine(R.randrange(6)),P(u0+f*.114,s,4.391),pi*.75 if f==1 else -pi*.25,scale=(v*.673,v,v))
  for i in range(22 if f==1 else 13):
   d=R.uniform(4.61,7.55);s=R.uniform(18.382,21.544)
   x,y,h=P(f*d,s,0)
   # Root elevation derived from the exposed graded section.
   if -.1>x>-3.13:continue
   if -10.18<x<-6.37:h=-8.464+(x+10.)*.46
   elif -6.37<=x<-3.1:h=-6.846+(x+6.37)*1.766
   else:continue
   v=R.uniform(.686,1.286)
   inst('橋頭の茂み',shrub(R.randrange(7)),(x,y,h-.149),R.random()*T,scale=(v,v,1.118*v))
  # Reinforcing joint visible above the far concrete staining.
 for i in range(16):
  s=20.129+R.uniform(-.145,.144);u=R.uniform(-3.821,3.733)
  v=R.uniform(.416,.713)
  inst('坑門のツタ',vine(R.randrange(6)),P(u,s+1.191,4.374),pi*.25,scale=(v*.469,v,v*.167))
 for i in range(128):
  y=R.uniform(9.28,67.18)
  if 26.276<y<42.215:continue
  x=R.uniform(-6.193,-3.562)
  h=-6.247+(x+6.339)*1.607
  s=R.uniform(.641,1.338)
  if cos(.481*y-.855*x)<-.831:continue
  inst('葉群',shrub(R.randrange(7)),(x,y,h-.163),R.random()*T,scale=(s,.793*s,s))
  if i%2==0:inst('葉群',vine(R.randrange(6),.611),(x,y,h+.069),0,scale=(s,s,s))

