"""Roadside metal and restraint, including the eye-shaped Tokyo pedestrian rail."""
from form import *
from finishes import *
from ironwork import *
from deck import service_grill
palette.update({
 '鋳蓋':('494441',.382,.485,.073,'brake'),
 '耐食':('a2a89c',.431,.368,.127,'zinc'),
 '硝子粒':('cebd8b',.393,.217,.082,'ceramic'),
 '路面白':('cbc5b7',.44,.075,.011,'asphalt'),
 '透黄':('eab12e',.273,.04,.069,'rubber'),
 '透白':('e6e0c6',.313,.1,.056,'vinyl'),
 '水道':('a74939',.351,.132,.137,'paint'),
 '防眩':('264b65',.383,.172,.094,'paint'),
 '鉄柵':('babbb5',.423,.479,.064,'paint'),
 '道路鉄':('404139',.531,.447,.0,'iron'),
 '鉄斑':('5e533e',.49,.414,.0,'cast'),
 '濡れ葉':('647536',.392,.062,.171,'vinyl')})
def loops(b,x,start,z,end,height=.733,mat=None,spacing=1.933):
 # The repeated ginkgo motif is bent from tube stock and welded to the rails.
 h=height;m=mat or rubbed('都道・歩道柵','cccfc6','6c482a','base',.329,.759)
 n=max(1,round((end-start)/spacing));w=(end-start)/n
 for j in range(n+1):
  y=start+j*w
  b.cyl((x,y,z+h*.488),.0307,h*1.054,m,'z',17)
  b.cyl((x,y,z+.044),.0371,.082,'worn','z',17)
  b.lathe((x,y,z+h),[(.033,.0),(.034,.014),(.028,.021),(.009,.024)],m,n=17)
  b.cyl((x,y,z+.009),.061,.017,'gi','z',16)
  if j==n:continue
  h0=z+.165*h;h1=z+h-.021;hh=h1-h0
  for v in (h0,h1):
   b.cyl((x,y+.5*w,v),.0173,w,m,'y',12)
   for k in [1,-1]:
    u=y+.5*w+.469*w*k
    b.cyl((x,u,v),.0227,.077,'gi','y',12)
    b.cyl((x-.023,u,v),.008,.011,'bolt','x',6,s=False)
  for g in (-1,1):
   # Two bent arcs meet across an oval. The sides of the eye almost touch the lower rail.
   a=[]
   for t in np.linspace(0,1,17):
    a.append((x,y+w*(.5+g*(.46-.46*t)),h0+hh*(.046+.936*sin(t*1.572)**.942)))
   b.pipe(a,.0128,m,10)
   q=[]
   for t in np.linspace(0,1,17):
    q.append((x,y+w*(.5+g*(.218-.218*sin(t*pi*.52))),h0+hh*(.765-.745*sin(t*pi*.514)**.645)))
   b.pipe(q,.0128,m,10)
  for k in [-1,1]:
   b.cyl((x,y+w*(.5+k*.214),h0+.779*hh),.023,.019,'gi','x',9)
def cone(b,p,z=.734,mat='透黄'):
 x,y,g=p
 b.slab((x,y,g+.022),(.384,.384),.041,.028,'tread','z',4)
 b.cyl((x,y,g+.051),.194,.02,mat,'z',29,.173)
 b.lathe((x,y,g),[(.163,.053),(.157,.068),(.145,.076),(.141,.093),(.037,z-.026),(.034,z-.011),(.031,z-.005),(.023,z-.004),(.018,z-.014),(.021,z-.073),(.118,.086)],mat,'z',29,True)
 for i in [0,1]:
  h=z*.506+i*.157
  rd=lambda q:.1435-.104*(q-.093)/(z-.119)
  b.cyl((x,y,g+h),rd(h-.045),.09,'透白','z',30,rd(h+.045))
def standing(b,p,sign='barrier0',mat='耐食',rot=0.):
 a=Shape('駐輪防止')
 for d in (-1,1):
  for f in (-1,1):
   a.beam((.234*d,f*.552,.016),(.0,f*.552,.755),(.024,.025),mat,.0019)
   a.box((.231*d,f*.552,.021),(.056,.038,.037),'tread',.005)
   a.cyl((.008,f*.552,.716),.026,.053,'worn','y',13)
   a.cyl((.008,f*.579,.716),.012,.022,'satin','y',6,s=False)
  a.cyl((.158*d,0,.25),.012,1.131,mat,'y',8)
  a.box((.056*d,0,.595),(.026,1.071,.266),'gi',.008,r=(.0,d*(-.305),.0))
  a.plate((.071*d,0,.601),(.998,.247),ink(sign),'x' if d>0 else '-x',(0.,d*(-.305),0.))
 a.cyl((0,0,.755),.017,1.141,mat,'y',13)
 for g in [-1,1]:
  a.box((0,.551*g,.237),(.343,.017,.023),'gi',.002)
 b.add(a,p,rot)

def sakura(b,p,rad=.329):
 # Five-petalled cast emblem, anti-slip tumblers, no screen-space print.
 x,y,z=p
 b.cyl((x,y,z-.028),rad+.025,.051,'道路鉄','z',44)
 b.torus((x,y,z-.002),rad+.014,.0078,'鋳蓋','z',44,5)
 b.torus((x,y,z-.003),rad+.001,.0054,'鉄斑','z',42,5)
 b.cyl((x,y,z-.005),rad-.008,.011,'鋳蓋','z',48)
 for k in range(5):
  theta=pi/2+k*T/5
  pts=[(x+rad*u*cos(theta+v),y+rad*u*sin(theta+v),z+.0012) for u,v in [(.239,0),(.419,.45),(.69,.511),(.844,.331),(.897,.113),(.829,.0),(.897,-.113),(.844,-.331),(.69,-.511),(.419,-.45)]]
  b.pipe(pts,.0049,'道路鉄',6,.023,True)
  b.pipe([(x+rad*u*cos(theta),y+rad*u*sin(theta),z+.0017) for u in [.253,.619]],.0041,'鉄斑',6)
 for i in range(2):
  b.torus((x,y,z+.0009),rad*(.095+.105*i),.0061,'鉄斑','z',23,6)
 for k in range(5):
  a=k*T/5+pi/2
  r=.138*rad
  b.cyl((x+r*cos(a),y+r*sin(a),z+.001),.007,.004,'道路鉄','z',7)
 for u in [-1,1]:
  b.slab((x+u*rad*.831,y,z+.003),(.047,.084),.004,.007,'weld','z',3)
  b.slab((x+u*rad*.831,y,z+.005),(.031,.056),.004,.006,'void','z',3)
 for i in range(5):
  rr=.292+.128*i
  for j in range(14+6*i):
   an=T*(j+(.35 if i%2 else 0))/(14+6*i)
   b.cyl((x+rad*rr*cos(an),y+rad*rr*sin(an),z+.0011),.0053,.0049,'道路鉄','z',6)
def grate(b,p,wh,rot=0):
 x,y,z=p;w,h=wh
 a=Shape('雨水桝')
 a.box((.0,.0,-.047),(w+.053,h+.061,.054),'darkcon',.006)
 a.frame((0,0,-.019),(w,h),.041,.014,.019,'worn','z')
 a.box((0,0,-.033),(w-.019,h-.019,.027),'void')
 count=round((w-.057)/.027)
 for j in range(count):
  a.box(((w-.059)*((j+.5)/count-.5),0,-.014),(.0087,h-.035,.032),'鋳蓋',.001)
 for j in range(round(h/.119)):
  a.box((0,(h-.029)*((j+.5)/round(h/.119)-.5),-.007),(w-.023,.0069,.0154),'道路鉄',.0019)
 for i in [-1,1]:
  for j in [-1,1]:a.cyl((i*(w-.056)*.5,j*(h-.084)*.5,-.006),.011,.019,'mild','z',6)
 b.add(a,p,rot)
@lru_cache(None)
def roadpaint(sign=1):
 g=Graph('区画線・摩耗 '+str(sign),'b0af96')
 uv=g.uv();a=g.noise(uv,72.42,3.1,.693,x=-1189,y=461,label='再施工')
 b=g.noise(uv,3.63,2.871,.711,x=-1194,y=728,label='轍跡')
 c=g.noise(uv,321.3,1.734,.664,x=-899,y=-280,label='反射ビーズ')
 d=addval(g,prod(g,a,.712,-831,610),prod(g,b,.288,-917,754),-589,684)
 surf=ramp(g,d,.476,.527,.013,.769,-349,578)
 col=g.colors(rgb('ccbf9e' if sign==1 else '997748'),rgb('33312b'),surf,x=32,y=449)
 gain=ramp(g,c,.19,.81,.123,.575,-398,79)
 alpha=ramp(g,d,.62,.54,.0,1.,-356,894)
 return g.surface(col,gain,.084,.064,g.bump(a,.317,.00081),Alpha=alpha)
def sidewalk(b,x0,x1,y0,y1,h=.072,rain=False):
 w=x1-x0;l=y1-y0
 if w<=0 or l<=0:return
 b.box(((x0+x1)*.5,(y0+y1)*.5,h-.081),(w,l,.162),'wetcon' if rain else 'tarmac',.004)
def roadside(b,x0,x1,y0,y1,h=-.023,m='asphalt'):
 w=x1-x0;l=y1-y0
 b.box(((x1+x0)*.5,(y0+y1)*.5,h-.176),(w,l,.352),m,.007)
def curb(b,x,y0,y1,w=.221,z=.088,vertical=True,drains=False):
 n=max(1,round((y1-y0)/.657));pitch=(y1-y0)/n
 for i in range(n):
  y=y0+(i+.5)*pitch
  p=(x,y,z-.107) if vertical else (y,x,z-.107)
  wh=(w,pitch-.006) if vertical else (pitch-.006,w)
  b.box(p,(*wh,.214),'kerb' if i%5 else 'brushed',.007)
  if drains and i%12==4:
   if vertical:grate(b,(x-w*.5-.211,y,-.021),(.316,.499))
   else:grate(b,(y,x-.271,-.021),(.319,.502),pi/2)
def barrier_chain(b,p,q,low=.141,mat='透黄'):
 v=V(q)-V(p);count=int(v.length/.037);up=V((0,0,1))
 for j in range(count):
  u=(j+.5)/count;m=V(p)+v*u-up*(low*4*u*(1-u))
  tang=(v-up*(4*low*(1-2*u))).normalized();e=(tang.cross(up)).normalized();f=e.cross(tang)
  if j%2:f=e
  b.pipe([m+tang*(.025*x)+f*(.0106*y) for x,y in ring(10)],.0037,mat,5,closed=True)
def stationroad():
 with group('旧北品川駅前・歩道'):
  b=Shape('旧駅舎・商店前歩道')
  # Stagger the butt joints of the pavement and the station threshold.
  sidewalk(b,-16.946,-13.286,-73.,-12.,.0718,False)
  sidewalk(b,-13.292,-10.99,-70.,-50.593,.0716)
  sidewalk(b,-13.292,-7.396,-37.449,-12.006,.0716)
  curb(b,-17.033,-74.75,-11.8,.211,.086,True,True)
  roadside(b,-24.271,-17.127,-147.,50.413)
  roadside(b,-17.128,-9.508,-155.,-72.997,-.033,'macadam')
  for y0,y1 in [(-144.,-72.991),(-72.989,8.659),(15.791,48.24)]:
   b.box((-17.574,(y0+y1)*.5,-.02),(.123,y1-y0,.0046),roadpaint(),.001)
  for j in range(-15,6):
   y=j*9.732
   b.box((-20.719,y,-.021),(.142,4.589,.005),'路面白')
  # Avoid a mirror-flat path. Restrict the wet strip to the gutter and the trench.
  b.box((-16.525,-46.177,.0713),(.319,15.27,.004),'wetcon',.0013)
  b.box((-13.359,-44.529,.0711),(.124,12.711,.004),'brushed',.0013)
  for y in [-48.716,-45.251,-44.472,-39.031]:grate(b,(-13.367,y,.0739),(.379,.69))
  for y in [-56.19,-52.14,-47.517,-45.768,-42.317,-39.12,-37.475,-36.297]:
   b.box((-16.521,y,.0741),(.321,.009,.006),'grout')
  for pos in [(-16.051,-51.364,.074),(-14.639,-43.835,.073),(-18.134,-52.743,-.019)]:
   sakura(b,pos)
  for pos in [(-15.063,-49.529),(-12.781,-42.762),(-16.042,-40.317)]:
   service_grill(b,(*pos,.0714),(.369,.617))
  for x,y in [(-15.825,-45.3),(-14.911,-51.371),(-13.817,-41.239),(-12.046,-49.335)]:
   b.slab((x,y,.073),(.263,.199),.0037,.009,'鉄斑','z')
   b.frame((x,y,.074),(.259,.19),.0033,.007,.011,'worn','z',3)
   b.plate((x,y,.0756),(.234,.117),ink('asset',factor=.539),'z')
  b.finish()
  r=Shape('歩道柵・駐輪禁止')
  loops(r,-16.794,-67.61,.073,-33.344,.77)
  loops(r,-16.794,-30.84,.073,-13.98,.77)
  for i,y in enumerate([-50.827,-46.735,-45.248,-43.718,-41.216,-38.618,-36.835]):
   standing(r,(-16.115+(.063 if i%2 else 0),y,.074),'barrier1' if i==2 else 'barrier0',rot=(-.043,.019,.013,-.026,.018,-.067,.097)[i])
  for i,y in enumerate([-52.11,-48.81,-42.421,-37.722,-34.217]):
   cone(r,(-16.314,y,.073))
  # Enamel joint at the top of each cone, chains only between adjacent stands.
  barrier_chain(r,(-16.31,-48.81,.736),(-16.165,-47.32,.689),.296)
  barrier_chain(r,(-16.31,-42.421,.722),(-16.091,-41.785,.681),.182)
  for y in [-37.671,-39.936,-42.831]:
   r.box((-15.789,y,.109),(.699,1.169,.191),'brushed',.016)
   electrical(r,(-15.82,y,.894),(1.082,1.371,.617),'耐食' if y!=-37.671 else '鉄柵',1,'equip')
   for off in [-.347,.32]:
    r.cyl((-15.899,y+off,.193),.074,.183,'tread','z',10)
   if y==-42.831:
    r.box((-16.134,y,1.011),(.018,.419,.677),'防眩',.004)
    r.plate((-16.147,y,1.016),(.371,.624),ink('street'),'-x')
  r.box((-16.442,-49.12,.809),(.248,.246,1.472),'水道',.016)
  for f in [-1,1]:
   r.box((-16.442+.118*f,-49.12,.909),(.032,.228,.986),'水道',.011)
   r.plate((-16.442+.136*f,-49.12,.941),(.211,.753),ink('hydrant'),'x' if f>0 else '-x')
   r.box((-16.442,-49.12+.114*f,1.443),(.231,.016,.083),'weld')
  r.cyl((-16.442,-49.12,1.551),.135,.033,'水道','z',15)
  r.cyl((-16.442,-49.12,1.582),.061,.037,'worn','z',6,s=False)
  r.finish()
  # Left of the old structure a hoarding follows the station retaining wall.
  a=Shape('駅改良部・仮囲い')
  w=1.043;start=-37.178
  for j in range(21):
   y=start+(j+.5)*w;x=-10.94+.019*sin(j*.43)
   a.box((x,y,1.278),(.061,w-.005,2.433),'白鋼板',.005)
   a.box((x-.024,y,2.487),(.061,w-.003,.032),'gi',.005)
   a.box((x-.024,y,.154),(.064,w-.003,.163),'鉄柵',.006)
   a.box((x+.097,y-w*.5,1.318),(.142,.062,2.496),'gi')
   if j%2==0:a.beam((x+1.079,y,.073),(x+.11,y,2.051),(.062,.047),'gi')
   for h in (.372,2.196):a.cyl((x-.033,y+.404,h),.009,.006,'bolt','x',8)
   if j in [1,2,3,10,13]:
    a.plate((x-.034,y,1.661),(.924,.277),ink('barrier'+('2' if j%2 else '3')),'-x')
    a.plate((x-.034,y,1.134),(.828,.569),ink('stationnotice'),'-x')
  a.finish()

def no_parking(p,rot=0,stop=False):
 a=Shape('道路標識・駐車禁止')
 a.cyl((0.,0.,1.766),.033,3.582,'白鋼板','z',17)
 a.cyl((0,0,.052),.068,.186,'鋳蓋','z',13,.054)
 a.cyl((0,0,3.528),.045,.069,'鉄柵','z',16,.037)
 z=3.134
 a.cyl((-.067,0,z),.304,.033,'gi','x',36)
 a.cyl((-.085,0,z),.299,.006,'red','x',42)
 a.cyl((-.09,0,z),.257,.005,chip('234285',.293,.048,.174),'x',42)
 a.torus((-.085,0,z),.299,.0041,'porcelain','x',39,5)
 a.box((-.094,0,z),(.006,.535,.047),'red',r=(pi*.25,0,0))
 if stop:a.box((-.0945,0,z),(.006,.535,.047),'red',r=(-pi*.25,0,0))
 for u in (-1,1):
  a.box((-.041,0,z+u*.124),(.029,.47,.043),'gi',.004)
  a.torus((.0,0,z+u*.124),.0364,.0054,'inox','z',14,6)
  for side in [-1,1]:a.cyl((-.015,.185*side,z+u*.124),.012,.02,'alu','x',6)
 a.finish(p,rot)
def surrounds():
 with group('踏切・路面補修'):
  a=Shape('舗装・踏切接続')
  # Edges on both sides of the station line terminate against a concrete service apron.
  a.box((0.,0.,-.559),(426.,422.,.263),'macadam')
  roadside(a,-25.351,-24.267,-147.,55.,-.0226)
  # Continuous subgrade under the houses, under the narrow plantings and at the
  # mouth of the school route. Drop the asphalt under the ballast formation.
  roadside(a,-210.,-7.287,-204.,211.,-.0419,'macadam')
  roadside(a,7.082,210.,-204.,211.,-.0419,'macadam')
  roadside(a,-25.582,-24.267,55.001,157.6,-.027)
  for f in (-1,1):
   a.box((f*5.434,.0,-.342),(3.593,350.,.184),'tarmac')
   a.box((f*5.434,179.,-.271),(3.664,21.,.416),'ballast')
  for x0,x1,zz in [(39.582,92.073,.061),(92.017,119.587,.052)]:
   sidewalk(a,x0,x1,14.647,58.279,zz,True)
   sidewalk(a,x0,x1,-57.692,9.36,zz,True)
  roadside(a,-17.133,-7.281,-12.005,9.668,-.0237)
  roadside(a,-17.133,-7.281,14.322,94.816,-.0237)
  roadside(a,-17.133,-13.293,9.66,14.336,-.0191)
  roadside(a,9.448,114.,9.654,14.338,-.0199)
  roadside(a,7.074,9.451,-137.471,9.684,-.025)
  roadside(a,7.074,9.451,14.318,156.226,-.025)
  for f in [-1,1]:
   # Worn narrow maintenance strip running back from the detector.
   for lo,hi in [(.0,9.683),(14.324,39.049)]:
    p=f*(3.814+7.307)/2
    m='wetcon' if f>0 else 'tarmac'
    a.box((p,(lo+hi)*.5,-.142),(3.516,hi-lo,.236),m,.009)
    a.box((3.878*f,(lo+hi)*.5,-.128),(.372,hi-lo,.348),'kerb',.009)
    for k in range(floor((hi-lo)/1.943)):
     a.box((p,lo+(k+.5)*1.943,-.0215),(3.413,.017,.007),'grout')
    a.box((f*6.871,(lo+hi)*.5,-.012),(.22,hi-lo,.032),'brushed',.006)
   # The ramp above the ballast closes before the flange channel.
   for y in [9.408,14.594]:
    a.box((5.168*f,y,-.096),(3.262,.523,.109),'kerb')
   for y0,y1 in [(-105.,-50.59),(-37.39,-.01)]:
    if f<0:continue
    a.box((f*7.531,(y0+y1)*.5,-.12),(.66,y1-y0,.276),'brushed')
   a.box((f*5.389,99.917,-.178),(3.76,121.93,.296),'aggregate')
   a.box((f*5.389,-132.,-.178),(3.76,52.,.296),'aggregate')
  for x in (-13.131,10.393):
   a.box((x,12,-.015),(.054,4.372,.009),roadpaint(),.002)
  for x,y in [(-9.141,11.836),(8.622,13.338),(-14.036,15.737),(10.772,12.204)]:sakura(a,(x,y,-.017))
  sidewalk(a,-25.55,-16.892,55.073,148.177,.073)
  for lo,hi in [(-110.,9.346),(14.653,126.)]:
   sidewalk(a,9.13,39.641,lo,hi,.082,True)
  curb(a,9.468,-125.,9.352,.188,.081,True,True)
  curb(a,9.468,14.656,155.,.188,.081,True,True)
  curb(a,9.507,9.352,74.75,.286,.085,False)
  curb(a,14.512,9.352,74.75,.295,.086,False,True)
  for y in [9.942,14.057]:
   a.box((52.119,y,-.017),(84.951,.121,.005),roadpaint(),.002)
   for i in range(6):
    a.box((10.321+1.175*i,y-.1*(1 if y>12 else -1),-.0159),(.652,.027,.007),'路面白')
  # Entering the cross street, the grey repair ends under the white warning line.
  a.box((10.627,12.,-.0159),(.181,4.288,.006),'路面白')
  a.finish()
  b=Shape('保守通路・白柵')
  for f in [-1,1]:
   for lo,hi in [(-3.814,8.621),(16.017,38.122)]:
    if lo<0:lo=.071
    loops(b,f*6.86,lo,.0,hi,.857)
   for y in [8.977,15.706]:
    b.cyl((6.82*f,y,.368),.058,.832,'反射白' if '反射白' in palette else '白鋼板','z',15,.047)
    b.cyl((6.82*f,y,.718),.053,.089,'透黄','z',17)
    b.cyl((6.82*f,y,.728),.049,.116,'反射黄' if '反射黄' in palette else 'lemon','z',17)
    b.cyl((6.82*f,y,.792),.049,.022,'ivory','z',17,.041)
   for y in [16.077,5.529,28.403]:
    b.box((6.86*f,y,.691),(.048,.627,.256),'gi',.004)
    for u in [-1,1]:
     b.plate((6.886*f if u>0 else 6.833*f,y,.691),(.612,.249),ink('tracksign'),'x' if f*u>0 else '-x')
  for x,y in [(-8.491,14.989),(-8.497,17.031),(-14.01,7.379),(-14.632,-3.347),(9.777,8.341)]:
   cone(b,(x,y,.081 if x>0 else -.024))
  for y in [5.829,8.524,15.664,19.237,22.93]:
   grate(b,(8.789,y,-.023),(.323,.636))
  for y in [-2.4,4.7,7.34,15.019,24.378,29.473,35.408]:
   grate(b,(-7.673,y,-.022),(.401,.689))
  # Additional marker for an active private work entrance.
  for x,y in [(-12.966,-3.494),(-12.914,-1.717),(-12.978,3.294)]:
   standing(b,(x,y,-.024),'barrier2',rot=pi+.041)
  b.finish()
  for p,z in [((10.146,15.179,.084),-.835),((18.039,8.803,.085),-pi*.5),((-16.143,-57.41,.073),pi/2),((-17.166,-33.16,.074),-pi/2)]:no_parking(p,z)

def school_zone():
 # The public street spans the rail. There is a steel tray over the roadway for
 # cables which could not be buried near the two interlocking boxes.
 with group('スクールゾーン・ケーブルラック'):
  b=Shape('共架用鋼柱・架台')
  x=-8.413;mid=12.041;H=5.469;g=3.184
  grey=rubbed('踏切・防錆塗装','a9aba4','6d422e','base',.386,.742)
  for f in [-1,1]:
   y=mid+f*g
   b.box((x,y,.113),(.521,.536,.296),'brushed',.007)
   b.box((x,y,.282),(.427,.443,.068),'weld',.005)
   studs(b,(x,y,.336),2,2,(.337,.336),.021,'worn','z')
   girder(b,(x,y,.317),(x,y,H),(.241,.259),grey,.021,up=(0,1,0))
   b.box((x,y,H-.131),(.323,.359,.026),'gi')
   for k in [-1,1]:
    b.box((x+k*.127,y,H-.086),(.024,.487,.391),grey,.003)
    studs(b,(x+k*.139,y,H-.086),4,3,(.108,.124),.017,'gi','x')
   b.pipe([(x+.147,y,.286),(x+.147,y,H+.026),(x+.088,y,H+.216),(x+.016,y-f*.282,H+.286)],.023,'wire',7,.172)
   for j in range(5):b.box((x+.132,y,.644+j*1.035),(.077,.123,.053),'gi',.004)
  girder(b,(x,mid-g-.204,H),(x,mid+g+.204,H),(.34,.308),grey,.019)
  for j in range(9):
   y=mid+(j-4)*.766
   b.box((x,y,H+.676),(.431,.051,1.034),grey,.005)
   b.box((x,y,H+.176),(.471,.191,.041),'gi',.004)
   b.cyl((x-.22,y,H+.217),.018,.037,'bolt','x',6)
  for i in range(6):
   z=H+.286+i*.159
   for k in [-1,1]:
    b.box((x+.191*k,mid,z),(.031,6.463,.039),grey,.004)
   if i not in [0,3,4,5]:continue
   for j in [-1,1]:
    x1=x+j*.104
    b.pipe([(x1,mid-g-.378,.219),(x1,mid-g-.456,z-.606),(x1,mid-g-.362,z-.037),(x1,mid-g+.147,z),(x1,mid+g+.214,z-.021),(x1,mid+g+.727,z-.291),(x1,mid+g+.939,3.973),(x1,mid+g+3.641,2.843)],.037 if i<4 else .052,'wire',9,.526,steps=6)
  b.box((x,mid+g+3.723,2.422),(.612,.317,.918),'gi',.006)
  b.cyl((x,mid+g+3.77,1.114),.106,2.417,'form','z',17)
  b.box((x,mid-g-.367,.674),(.457,.263,1.261),'gi',.006)
  # Two unlit red lenses and a raised support bracket for the road warning pair.
  for s in [-1,1]:
   y=mid-.895+.137*s
   b.cyl((x-.191,y,H-.113),.102,.218,'blackmail','x',20)
   b.cyl((x-.306,y,H-.113),.087,.014,'lens','x',19)
   b.torus((x-.323,y,H-.113),.094,.008,'weld','x',19)
   b.pipe([(x-.129,y,H-.069),(x-.237,y,H+.106),(x-.187,y-s*.376,H+.206)],.014,'wire',7,.114)
  b.finish()
  paint=stone('スクールゾーン・耐滑層','asphalt_02',2.566,(.334,.913,.636),.818,.003,.047,.012,.034,.482)
  a=Shape('区画線・グリーン舗装')
  # The weathered lines remain separate from the aggregate. They stop ahead of the joint.
  for f in [-1,1]:
   centre=11.449;length=7.194
   for v in [-1,1]:
    y=12.+v*1.527
    a.box((f*centre,y,-.0176),(length,.75,.0044),paint,.0016)
    a.box((f*centre,12.+v*1.476,-.0146),(length,.092,.0032),roadpaint(),.0008)
  a.box((-12.883,12.,-.0178),(4.33,2.722,.005),paint,.0016)
  a.plate((-13.063,12.,-.0147),(2.31,2.343),ink('school',r=.532,alpha=True,factor=.738),'z',-pi/2)
  a.box((-10.691,12.,-.0147),(.236,4.022,.0067),'路面白')
  # White enamel crossing-protection panels between the mast and the station.
  for j in range(12):
   y=8.64-(j+.5)*.73
   a.box((-8.396,y,1.237),(.072,.723,2.523),'白鋼板',.004)
   a.box((-8.396,y,2.531),(.132,.731,.087),'gi',.007)
   a.box((-8.471,y+.36,1.243),(.076,.043,2.586),'gi')
   a.beam((-8.978,y,-.026),(-8.431,y,1.916),(.048,.053),'gi')
  a.finish()

