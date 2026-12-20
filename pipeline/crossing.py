"""The level crossing at the Shinagawa end. One event clock drives the two lamps,
pedestrian arrow, both motor shafts, blink relay and the corresponding sound objects.
Local +Y points along the rail away from the crossing. The road is 4.50 m wide.
"""
from form import *
from finishes import *
from stationworks import latch,panel,tv
from ironwork import *
from permanent import TYPES,insulator
from scoreboard import gate_fraction,blink,travel,drift
palette.update({
 '警黒':('212329',.379,.207,.093,'paint'),
 '遮光':('252526',.463,.26,.03,'paint'),
 '警黄':('d9a322',.384,.081,.083,'paint'),
 '警箱':('cad0b8',.38,.17,.079,'paint'),
 '反射白':('dfdac7',.266,.312,.067,'zinc'),
 '反射黄':('e9af20',.267,.246,.1,'enamel'),
 '灯体':('343239',.412,.431,.059,'paint'),
 '碍子灰':('737266',.318,.067,.073,'ceramic'),
 '赤硝子':('7b0f0a',.148,.267,.323,'lacquer'),
 '鋼管':('727371',.438,.654,.0,'zinc'),
 'Oリング':('343336',.561,.032,0.,'rubber'),
 '敷板':('504e4b',.674,.061,.0,'rubber')
})
def signal_keys(channel):
 # Mechanical relay has finite rise and fall, very short compared with the half period.
 times=[26.25+i*.49 for i in range(67) if 26.25+i*.49<58.7]+[58.7]
 on=lambda tim:1. if ((blink(tim)==channel) if channel else blink(tim)) else 0.
 for t in times:
  if on(t+.01)==on(t-.01):continue
  yield t-.014,on(t-.01)
  yield t+.012,on(t+.01)
def relay(target,prop,channel,strength):
 for time,v in signal_keys(channel):
  setattr(target,prop,v*strength)
  target.keyframe_insert(data_path=prop,frame=1+24*time)
 linear(target.id_data)
@lru_cache(None)
def emitter(channel,variant=0):
 if not channel:
  m=resolve(ink('crossarrow' if not variant else 'crossarrow2',1.897,.261))
  q=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
  m.node_tree.links.remove(q.inputs['Base Color'].links[0])
  q.inputs['Base Color'].default_value=rgb('211a1b')
  relay(q.inputs['Emission Strength'],'default_value',0,2.751)
  return m
 name='警報燈 '+str(channel)+' '+str(variant)
 g=Graph(name,'78140b')
 g.surface(rgb('47100b' if variant else '5c1410'),.155 if variant else .237,.137,.234,rad=2.0)
 q=next(n for n in g.nodes if n.type=='BSDF_PRINCIPLED')
 g.put(q,Emission_Color=rgb('ff3410' if variant else 'ff1b05'))
 relay(q.inputs['Emission Strength'],'default_value',channel,6.91 if variant else 3.341)
 return g.m
def lens(channel,at,rz):
 # West-facing roundel with a cast back, forward visor, 19-point crown and Fresnel cells.
 a=Shape('警報灯 光学ユニット '+str(channel))
 a.lathe(Z,[(.061,-.107),(.119,-.101),(.151,-.087),(.169,-.066),(.173,-.037),(.169,.019),(.144,.055),(.113,.078),(.046,.101)],'灯体','x',36)
 a.cyl((.087,0,0),.067,.058,'警黒','x',26,.059)
 a.cyl((.129,0,.007),.029,.049,'鋼管','x',13)
 a.cyl((-.071,0,0),.237,.018,'遮光','x',64)
 a.torus((-.071,0,0),.235,.005,'灯体','x',64,7)
 for r,m,x in [(.139,'警黒',-.09),(.121,'mild',-.096),(.111,'gasket',-.102)]:
  a.torus((x,0,0),r,.007,m,'x',43,8)
 for j in range(8):
  u=(j+.5)*T/8.
  a.cyl((-.102,.148*cos(u),.148*sin(u)),.0082,.011,'blackmail','x',7)
  a.cyl((-.11,.148*cos(u),.148*sin(u)),.0057,.008,'bolt','x',6,s=False)
 a.lathe(Z,[(.002,-.145),(.026,-.144),(.065,-.138),(.087,-.13),(.105,-.114),(.111,-.102),(.115,-.081)],emitter(channel),'x',44)
 # Individual Fresnel mouldings are on the dry inner surface.
 g=Shape('散光レンズ '+str(channel))
 rng=random.Random(1307+channel)
 for L in range(8):
  n=max(1,L*6)
  r=L*.0138
  x=-.146+.031*(r/.109)**2.31
  for j in range(n):
   theta=(j+L*.631)*T/n
   y=r*cos(theta);z=r*sin(theta)
   g.ball((x,y,z),(.0034,.0059,.0059),emitter(channel,1),7,4)
 for n in range(1,7):
  radius=n*.015
  a.torus((-.147+.031*(radius/.109)**2.31,0,0),radius,.00091,'赤硝子','x',34,4)
 # Outer convex cover with independent air side, normal interface then solid reveal.
 outer=[(.00032,-.157),(.021,-.1563),(.045,-.153),(.061,-.15),(.085,-.143),(.095,-.137),(.107,-.121),(.112,-.108)]
 a.lathe(Z,outer+[(r,x+.00316) for r,x in outer[::-1]],'lensglass','x',49,True)
 # Continuous bent thin shell. The ends are rolled rather than rectangular cut-outs.
 angles=np.linspace(-.237,pi+.237,37)
 def hood(x0,r):
  return [(x0+.027*(1-sin(t)) if x0<-.132 else x0,r*cos(t),r*sin(t)) for t in angles]
 grid=[hood(x,r) for x,r in [(-.077,.151),(-.134,.153),(-.249,.154),(-.279,.155)]]
 a.patch(grid,'警黒')
 grid1=[hood(x,r) for x,r in [(-.077,.147),(-.134,.149),(-.249,.15),(-.279,.151)]]
 a.patch(grid1,'遮光',inv=True)
 a.patch([grid[-1],grid1[-1]],'灯体')
 for s in (0,-1):a.patch([[q[s] for q in grid],[q[s] for q in grid1]],'警黒')
 a.pipe(grid[-1],.0024,'灯体',7)
 a.box((-.012,0,.209),(.121,.094,.084),'灯体',.014)
 a.cyl((-.021,0,.263),.03,.079,'灯体','z',14)
 a.cyl((-.019,0,.311),.021,.031,'mild','z',10)
 a.cyl((-.018,0,.333),.014,.013,'bolt','z',6,s=False)
 for u in (-1,1):
  a.box((.087,u*.036,.143),(.039,.034,.126),'灯体',.003,r=(0,-.171,0))
 at0=V(at)
 a.finish(at,rz);g.finish(at,rz)
 normal=matrot(rz)@V((-1,0,-.138))
 q=light('警報灯 漏れ光',at0+.259*normal,1.243,(.156,.156),(1.,.025,.008),normal,spread=110)
 q.visible_glossy=False;q.visible_transmission=False
 relay(q.data,'energy',channel,1.918)
def megaphone(b,x,y,z,rot=0):
 # Full bell with inner horn and diaphragm. Reflection remains visible from the road.
 t=Shape('警報スピーカー')
 t.lathe(Z,[(.026,-.142),(.044,-.161),(.095,-.177),(.129,-.208),(.151,-.239),(.158,-.242),(.16,-.234),(.132,-.199),(.103,-.158),(.079,-.117),(.066,-.037)],'警箱','x',22,True)
 t.lathe(Z,[(.017,-.242),(.036,-.216),(.02,-.129),(.063,-.128),(.082,-.069),(.084,.031),(.072,.108),(.056,.126)],'察灰' if '察灰' in palette else 'greybox','x',22)
 t.cyl((-.235,0,0),.013,.019,'void','x',11)
 t.box((.032,0,-.137),(.151,.121,.047),'鋼管',.008)
 for s in [-1,1]:
  t.box((.017,.087*s,-.054),(.05,.012,.179),'鋼管',.004)
  t.cyl((.011,.095*s,.02),.024,.018,'bolt','y',6)
 b.add(t,(x,y,z),(.0,-.178,rot))
def pole(reverse):
 b=Shape('踏切警報機・支柱 '+str(reverse))
 x=0.;y=0.
 # Mechanical joints at the working heights distort the paint locally.
 yellow=rubbed('警報機 黄','dfaa29','694835','base',.352,.817)
 coal=rubbed('警報機 墨','27262a','633923','base',.343,.738)
 b.box((0,0,.085),(.416,.469,.198),'brushed',.012)
 b.box((0,0,.187),(.293,.307,.041),'weld',.007)
 studs(b,(0,0,.213),2,2,(.206,.209),.018,'留金','z')
 b.cyl((0,0,.202),.129,.103,'鋼管','z',24,.108)
 b.cyl((0,0,2.39),.0684,4.432,'鋼管','z',32)
 for i in range(21):
  z=.233+(i+.5)*.207
  b.cyl((0,0,z),.0713,.207,yellow if i%2==0 else coal,'z',40)
 for i,h in enumerate([.269,.742,1.067,1.496,1.93,2.204,2.852,3.278,3.689,4.114,4.465]):
  b.cyl((0,0,h),.078,.044,'灯体' if i%4 else '鋼管','z',30)
  b.box((.058,.057,h),(.097,.053,.041),'鋼管',.003)
  b.cyl((.084,.075,h),.009,.067,'bolt','y',6)
 b.cyl((0,0,4.609),.092,.083,'灯体','z',22,.072)
 b.cyl((0,0,4.715),.072,.157,'警黒','z',22,.008)
 for u in (-1,1):
  z=2.755+u*.195;L=.314*u
  b.cyl((-.008,L*.5,z+.304),.024,abs(L)+.119,'灯体','y',13)
  b.cyl((-.02,L,z+.309),.035,.072,'警黒','z',13)
  b.cyl((-.023,L,z+.346),.023,.029,'mild','z',9)
  b.box((-.012,0,z+.313),(.207,.112,.088),'警黒',.013)
  b.pipe([(.119,L,z+.007),(.185,L,z+.029),(.226,L,z+.149),(.213,L*.382,z+.222),(.079,.031,z+.25)],.0096,'cable',8,.076)
  for t in range(4):
   b.box((-.008,(t+1)*L/5.,z+.301),(.053,.016,.056),'blackmail',.004)
 # Crossbuck plates, 7 alternating sections and through bolts.
 for e in [-1,1]:
  ang=e*.613;XX=-.119+.019*e
  b.box((XX,.0,3.863),(.028,1.423,.186),'警黒',.005,r=(ang,0,0))
  for j in range(-3,4):
   y0=.2027*j*cos(ang);zz=3.863+.2027*j*sin(ang)
   b.box((XX-.014,y0,zz),(.004,.2024,.184),yellow if j%2 else coal,.0017,r=(ang,0,0))
   b.box((XX+.014,y0,zz),(.004,.2025,.184),yellow if j%2 else coal,.0017,r=(ang,0,0))
   if j%3==0:
    b.cyl((XX-.019,y0,zz),.013,.014,'警黒','x',6)
 b.box((-.078,0,3.861),(.111,.147,.149),'mild',.006)
 b.cyl((.053,.021,3.485),.067,.181,'灯体','z',19)
 # Direction panel lights only while the interlock is active.
 b.slab((-.077,0,1.919),(.509,.382),.294,.019,'警黒')
 b.frame((-.226,0,1.919),(.507,.384),.033,.017,.021,'blackpaint')
 b.box((-.254,0,2.105),(.128,.526,.023),'警黒',.004,r=(0,-.116,0))
 b.box((-.216,0,1.9),(.037,.472,.318),'void')
 # The dormant arrow has a separate circuit. The train travels north on the nearer track.
 b.plate((-.236,-.0,1.963),(.36,.205),ink('crossarrow' if not reverse else 'crossarrow2',factor=.073),'-x')
 b.plate((-.237,.0,1.841),(.347,.183),emitter(0,int(reverse)),'-x')
 b.slab((-.242,0,1.907),(.472,.329),.005,.009,'window','x',5)
 for e in [-1,1]:
  b.box((-.079,e*.249,1.909),(.327,.019,.353),'blackmail',.004)
  for z in (1.807,2.031):latch(b,(-.066,e*.264,z),'y',e,.0083)
 b.pipe([(.081,-.18,1.869),(.24,-.17,1.728),(.226,-.057,1.557),(.096,.004,1.47)],.0147,'wire',8,.103)
 for z,w,h,txt in [(1.433,.702,.238,'crossing'),(1.194,.681,.163,'crossingcam')]:
  panel(b,(-.084,.0,z),(w,h),txt,-1,.041,'blackmail',0.,False,True)
  panel(b,(.084,.0,z),(w,h),'crossname' if z>1.3 else 'asset',1,.041,'blackmail')
  b.box((0.,0,z),(.177,.067,h-.056),'weld',.004)
 # Operator box at the low side of the mast and the independently clamped stop switch.
 b.box((-.093,.137,.798),(.226,.218,.317),'警箱',.014)
 b.box((-.198,.141,.798),(.034,.226,.324),'greybox',.008)
 b.box((-.215,.145,.798),(.016,.204,.303),'警箱',.004)
 b.plate((-.224,.149,.882),(.121,.074),ink('equip'),'-x')
 b.cyl((-.241,.149,.734),.067,.04,'mild','x',15)
 b.ball((-.265,.149,.734),(.046,.059,.059),'赤硝子',22,10)
 b.cyl((-.229,.219,.792),.011,.03,'bolt','x',6)
 b.box((-.026,.283,.832),(.033,.114,.351),'警黄',.004)
 b.plate((-.044,.281,.832),(.112,.343),ink('cross_alarm'),'-x')
 b.pipe([(-.132,.207,.636),(-.128,.196,.557),(.007,.119,.448),(.078,.113,.207)],.018,'wire',8,.061)
 b.box((-.093,.053,4.361),(.351,.288,.041),'鋼管',.003)
 megaphone(b,-.21,.13,4.534,0.)
 megaphone(b,.199,-.209,4.542,pi)
 b.finish()
 for u in (-1,1):lens((u+3)//2,(-.003,.314*u,2.755+u*.195),.111)
def shaft(t):
 # Gearbox take-up at the limit switches, less than 0.9 degrees.
 v=gate_fraction(t)
 recoil=sum((.0096 if s==35.8 else -.0122)*exp(-6.2*(t-s))*sin(22.12*(t-s)) for s in (35.8,63.15) if t>s)
 return -.477*pi*(1.-v)+recoil
def mechanism():
 body=Shape('電動遮断機 箱・反射板')
 shell=rubbed('機器箱 黄','dba429','785841','base',.361,.918)
 body.box((.0,.0,.086),(.541,.504,.202),'kerb',.011)
 body.box((0.,0,.178),(.458,.39,.067),'weld',.006)
 for i,x in enumerate([-.201,-.151,.151,.201]):
  body.cyl((x,-.245,.092),.013,.028,'scabs','y',15)
  body.cyl((x,-.264,.09),.009,.017,'bolt','y',6,s=False)
  if i in (0,3):
   body.box((x,-.253,.062),(.036,.004,.081),'worn',.001)
 for side in [-1,1]:
  body.box((.269*side,.0,.168),(.007,.495,.023),'scabs',.0021)
  for k in range(3):
   v=-.154+k*.142
   body.cyl((.270*side,v,.144),.016,.009,'weld','x',16)
   body.cyl((.276*side,v,.144),.012,.011,'worn','x',6,s=False)
   body.cyl((.281*side,v,.144),.007,.012,'mild','x',14)
 studs(body,(0.,0,.213),2,2,(.358,.305),.018,'ネジ','z')
 body.box((0.,0,.566),(.362,.353,.728),'警黒',.017)
 body.box((.0,.0,.62),(.381,.388,.742),shell,.015)
 body.box((.0,0,.936),(.393,.398,.13),'警黒',.013)
 body.box((0.,0,1.012),(.407,.413,.042),'警黄',.006)
 for q in range(2):
  for f in [-1,1]:
   # Hazard strips cut within the access door.
   x=f*(.192+.002*q)
   poly=[(-.189,.251+.316*q),(-.189,.431+.316*q),(.189,.622+.316*q),(.189,.442+.316*q)]
   body.profile((x,0,0),poly,.004,'警黒','x')
   body.profile((0,f*.196,0),poly,.005,'警黒','y')
 body.slab((-.199,0,.61),(.348,.496),.021,.011,'mild','x')
 body.slab((-.21,0,.61),(.33,.479),.017,.008,shell,'x')
 body.plate((-.219,0,.662),(.248,.193),ink('equip'),'-x')
 body.box((-.221,-.107,.463),(.06,.027,.108),'weld',.007)
 for s in [-1,1]:
  body.cyl((-.226,.167,.609+s*.162),.014,.095,'satin','z',12)
  body.cyl((-.221,s*.136,.806),.007,.012,'bolt','x',6)
  body.cyl((s*.202,0,.925),.129,.063,'weld','x',22)
  body.cyl((s*.237,0,.925),.095,.075,'alu','x',20)
  for u,v in ring(8):body.cyl((s*.244,u*.109,.925+v*.109),.013,.029,'bolt','x',6,s=False)
 body.pipe([(.083,.193,.431),(.084,.254,.317),(-.092,.251,.198),(-.081,.241,.016)],.031,'wire',8,.069)
 # Actual hinge position is on the road-facing side, clear of the mast.
 body.finish((.218,0,-.005))
 b=Shape('遮断かん 主軸・ウエート')
 b.cyl((0,0,0),.089,.104,'mild','x',15)
 b.cyl((-.068,0,0),.041,.044,'alu','x',13)
 b.cyl((-.088,0,0),.031,.029,'bolt','x',6)
 b.box((-.026,.184,-.006),(.081,.698,.134),'weld',.018)
 b.box((-.026,.453,-.012),(.149,.289,.186),'警黒',.023)
 dark=rubbed('遮断機・鋳物','3d4042','76492a','edge',.423,.893)
 for j in range(5):
  p=(-.026,.362+j*.048,-.009)
  b.slab(p,(.164,.197),.043,.014 if j%2 else .016,dark if j!=3 else '灯体','y',5)
  for side in [-1,1]:
   b.box((p[0]+side*.0821,p[1],-.009),(.0021,.014,.118),'weld',.00065)
 for f in [-1,1]:
  for x in (-.073,.021):
   b.cyl((x,.452,f*.049),.007,.322,'gi','y',15)
   b.cyl((x,.598,f*.049),.0164,.0058,'mild','y',23)
   b.cyl((x,.607,f*.049),.0121,.0137,'worn','y',6,s=False)
   for i in range(3):b.torus((x,.615+i*.0015,f*.049),.0067,.00066,'bolt','y',18,6)
 b.box((-.1082,.533,-.009),(.0036,.043,.097),'mild',.0012)
 b.plate((-.1104,.533,-.009),(.036,.084),ink('pole_plate',factor=.644),'-x')

 b.box((-.023,-.173,.0),(.107,.417,.091),'警黄',.013)
 for y in [-.074,-.207,-.316]:
  b.box((-.026,y,.0),(.133,.056,.109),'mild',.007)
  b.cyl((-.097,y,0),.014,.024,'bolt','x',6)
 b.cyl((-.016,-.334,0),.055,.187,'mild','y',14)
 # Slightly tapered hollow cane with individual collars and three reflective cuffs.
 span=4.447;N=30
 R=lambda u:.0327-u*.0125
 P=lambda u:(-.021,-.285-span*u,-.077*u*u-.008*sin(pi*u))
 for j in range(N):
  a=j/N;c=(j+1)/N
  b.rod(P(a),P(c),R(a),'警黒' if j%2 else '反射黄',14,R(c))
  if j%5==2:
   t=(a+c)/2;b.rod(P(t-.008),P(t+.008),R(t)+.0017,'反射白',14)
  if j in [6,19]:
   b.cyl(P(c),R(c)+.005,.079,'mild','y',12)
 for v in [.238,.673,.946]:
  x,y,z=P(v)
  b.cyl((x-.012,y,z),.043,.057,'警黒','x',14)
  b.cyl((x-.046,y,z),.035,.011,'反射黄','x',15)
  b.cyl((x-.054,y,z),.03,.009,'反射白','x',19)
 b.cyl(P(1),R(1)+.004,.043,'rubber','y',12)
 o=b.finish((0,0,.92))
 localkey(o,'rotation_euler',list(np.arange(29.3,36.919,1/24))+list(np.arange(58.4,64.017,1/24)),shaft,0)
 return o
def mastpair():
 with group('遮断機 一対',False) as c:mechanism()
 for e in [0,1]:
  f=1 if e else -1
  y=12-f*2.25
  with group('踏切警報器 '+str(1+e),False) as g:pole(bool(e))
  r=pi if e else 0.
  inst('警標・警報器 '+str(e),g,(f*5.831,y,.0),r)
  inst('遮断かん '+str(e),c,(f*6.25,y,.0),r)

def crossroad():
 # Flange channels are 50 mm wide measured from the gauge side. No polygon spans the rail head.
 with group('ゴム踏切・踏切舗装'):
  b=Shape('導板・舗装・輪縁溝')
  steel=grit('繊維ゴム 敷板','494344',.472)
  rails=[]
  for cx in [-1.83,1.83]:
   for s in [-1,1]:
    x=cx+s*.7505
    rails.append((x,s))
    b.box((x,12,-.21),(.343,4.701,.104),'wood')
    b.box((x,12,-.156),(.214,4.613,.009),'mild')
    b.box((x-.102*s,12,-.072),(.036,4.58,.126),'railweb',.004)
    b.box((x-.101*s,12,-.015),(.042,4.595,.019),'硬鋼',.003)
    b.box((x+.053*s,12,-.068),(.021,4.589,.117),'rubber')
    b.box((x-.058*s,12,-.092),(.056,4.591,.031),'tread',.003)
    for g in [-1,1]:
     b.beam((x-.102*s,12+2.288*g,-.075),(x-.234*s,12+2.683*g,-.095),(.037,.093),'railweb',.004)
     b.beam((x-.102*s,12+2.288*g,-.017),(x-.234*s,12+2.683*g,-.037),(.04,.017),'硬鋼',.003)
    for y in np.arange(9.918,14.254,.551):
     b.box((x-.128*s,y,-.117),(.098,.114,.099),'weld',.008)
     b.cyl((x-s*.144,y,-.063),.022,.039,'ネジ','z',6)
  spans=[];lhs=-3.487
  for x,s in rails:
   rhs=x-(.123 if s>0 else .066)
   spans.append((lhs,rhs))
   lhs=x+(.123 if s<0 else .066)
  spans.append((lhs,3.487))
  for i,(a,z) in enumerate(spans):
   W=z-a;mx=(z+a)*.5
   b.box((mx,12,-.192),(W,4.581,.146),'darkcon')
   n=2 if W<1.5 else 3
   for j in range(n):
    x=a+W*(j+.5)/n
    for k in range(5):
     y=12.+(k-2)*.913
     w=W/n-.006
     b.box((x,y,-.074),(w,.906,.133),steel if (j+i)%2 else '敷板',.007)
     b.box((x,y+.427,-.009),(w-.057,.029,.008),'weld',.002)
     b.box((x-w*.5+.013,y,-.008),(.018,.879,.004),'扉炭',.001)
     # Cast diagonal tread. Height does not protrude above the rail crown.
     for q in range(int(w/.043)-1):
      u=x-w*.5+.04+.043*q
      for p in range(14):
       b.box((u,y-.387+.059*p,-.0061),(.0104,.036,.0028),'tread',r=(.556 if (q+p)%2 else -.556))
     for dx in [-1,1]:
      for dy in [-1,1]:
       u=x+(w/2-.068)*dx;v=y+.354*dy
       b.cyl((u,v,-.0066),.023,.004,'rubber','z',10)
       b.cyl((u,v,-.0043),.019,.003,'mild','z',11)
       b.cyl((u,v,-.0029),.013,.003,'bolt','z',6,s=False)
     if k in (0,4):
      b.box((x,y+(-.167 if not k else .167),-.0028),(w-.004,.143,.0036),chip('d3c8a3',.487,.047,kind='paint'),.0011)
   for g in [-1,1]:
    b.box((mx,12.+2.298*g,-.112),(W-.054,.064,.189),'wood',.007)
    b.box((mx,12.+2.337*g,-.083),(W-.029,.017,.139),'weld',.006)
    for j in range(4):b.cyl((mx+(j-1.5)*W*.217,12.+2.349*g,-.084),.017,.019,'ネジ','y',6)
  mat=stone('踏切 細粒舗装','asphalt_02',1.727,(.43,.42,.41),.931,.0035,.067,.0,.077,.428)
  for f in [-1,1]:
   # Crossing threshold to the junction. Two differently-age repairs and a sunken drain.
   X=lambda u:f*u
   start=3.496;end=9.461 if f>0 else 13.307;dy=4.649
   b.box((X((start+end)*.5),12.,-.147),(end-start,dy,.257),mat,.014)
   b.box((X(start+.017),12,-.077),(.038,dy,.125),'weld',.003)
   b.box((X(start+.234),12,-.025),(.39,dy-.086,.019),'wetcon',.004)
   for x in [3.975,4.292]:b.box((X(x),12,-.018),(.017,dy-.036,.006),'grout')
   for g in [-1,1]:
    y=12+g*2.015
    paint_runs=[(start,5.839),(7.376,end)] if f<0 and g>0 else [(start,end)]
    for left,right in paint_runs:
     b.box((X((left+right)*.5),y,-.017),(right-left,.124,.005),'縁白',.002)
    b.box((X(4.733),12.+2.291*g,-.018),(1.938,.038,.011),'gi',.003)
    for i in range(12):
     b.box((X(4.724+.068*i),y-g*.278,-.017),(.056,.201,.005),'縁白' if i%2 else '警黄',r=(.316*f*g))
   b.box((X(7.83),12,-.016),(.266,4.383,.008),'縁白',.003)
   for idx in [-1,0,1]:
    service_grill(b,(X(7.441),12+idx*1.474,-.021),(.337,1.464),'z')
   for n in range(3):
    x=4.862+n*1.737+(.327 if f<0 and n==1 else 0)
    for f1 in [-1,1]:
     b.cyl((X(x),12+1.95*f1,-.011),.034,.012,'silver','z',9)
     b.cyl((X(x),12+1.95*f1,-.003),.028,.009,'反射黄','z',9)
   for y in (9.465,14.535):
    b.box((X(5.272),y,-.126),(3.532,.438,.333),'brushed',.008)
  b.finish()
def capsule(x,y,h=3.047,twist=0):
 # White obstruction detector on a galvanized pole, not a person or simulated pedestrian.
 a=Shape('障害物検知装置')
 a.box((0,0,.117),(.477,.477,.314),'brushed',.012)
 a.box((0,0,.27),(.351,.339,.018),'weld',.003)
 studs(a,(0,0,.283),2,2,(.262,.248),.016,'ネジ','z')
 a.cyl((0,0,.5*h+.131),.077,h-.262,'gi','z',17,.068)
 a.cyl((0,0,h-.05),.077,.088,'satin','z',16,.101)
 a.box((0,0,h+.067),(.209,.186,.172),'greybox',.011)
 a.cyl((0,0,h+.193),.067,.118,'alu','z',19)
 a.box((0,0,h+.294),(.286,.489,.194),'ivory',.018)
 a.box((.084,0,h+.303),(.172,.426,.156),'blackmail',.014)
 for f in (-1,0,1):
  a.cyl((.167,f*.132,h+.312),.064,.051,'mild','x',14)
  a.cyl((.194,f*.132,h+.312),.053,.016,'piano','x',17)
  a.ball((.2,f*.132,h+.312),(.02,.041,.041),'lensglass',16,7)
  for j in range(3):a.torus((.201,f*.132,h+.312),.018+j*.0091,.0022,'mild','x',17,5)
 a.box((.08,0,h+.397),(.396,.529,.019),'ivory',.005)
 a.box((-.129,0,.864),(.161,.331,.466),'greybox',.013)
 a.plate((-.212,0,.957),(.205,.137),ink('equip'),'-x')
 for j in [0,1]:
  a.pipe([(-.157,.063*j,.681),(-.187,.061*j,.472),(-.113,.041*j,.339),(-.089,.036*j,.181)],.017,'wire',8,.086)
  a.pipe([(-.157,.062*j,1.057),(-.16,.069*j,1.323),(-.084,.048*j,h-.269),(-.184,.069*j,h+.062),(-.133,.067*j,h+.286)],.013,'cable',8,.086)
 for z in [a for a in [.634,1.019,1.395,2.271,h-.128] if a<h]:a.cyl((0,0,z),.087,.042,'satin','z',13)
 a.finish((x,y,0),twist)
def controls():
 with group('踏切 支障報知・制御'):
  capsule(-4.906,9.327,2.641,.38)
  capsule(4.916,14.683,2.646,pi+.38)
  capsule(-4.342,14.793,1.749,-.391)
  capsule(4.339,9.219,1.755,pi-.389)
  b=Shape('踏切継電器箱')
  for f in [-1,1]:
   X=lambda a:f*a
   for y in (6.127,18.343):
    b.box((X(5.037),y,.104),(1.072,1.927,.622),'brushed',.009)
    for g in [-1,1]:
     v=y+g*.448
     electrical(b,(X(5.051),v,1.202),(.869,1.581,.665),'警箱' if f>0 else 'greybox',f,'asset')
     for u in range(5):b.pipe([(X(5.24),v-.289+.151*u,.582),(X(5.387),v-.262+.149*u,.326),(X(5.556),v-.266+.151*u,.196),(X(5.661),v-.276+.152*u,-.141)],.024,'Oリング',8,.062)
     b.box((X(5.05),v,2.041),(.769,.892,.05),'鋼管',.007,r=(0,-.034,0))
    b.box((X(5.051),y,.439),(.861,1.851,.09),'mild',.006)
   for y in [8.886,15.117]:
    b.box((X(4.253),y,.205),(.477,.822,.432),'kerb',.012)
    b.box((X(4.253),y,.783),(.277,.429,.823),'亜鉛',.009)
    b.box((X(4.252),y,1.239),(.369,.502,.116),'mild',.017)
    b.plate((X(4.394),y,.89),(.313,.141),ink('danger'),'x' if f>0 else '-x')
    for u in [-.133,.133]:b.cyl((X(4.409),y+u,.466),.019,.028,'警黒','x',6)
   for lo,L in [(0.031,8.943),(15.316,23.634)]:
    spec_fence(b,None,X(3.647),lo,.057,L,1.333,gap=1.715,m='柱青' if '柱青' in palette else 'リブ',fill='chain')
    b.box((X(3.717),lo+L/2,-.154),(.294,L,.474),'kerb',.016)
    b.box((X(3.791),lo+.753,.931),(.031,.746,.333),'ivory',.007)
    b.plate((X(3.811),lo+.753,.931),(.724,.309),ink('tracksign'),'x' if f>0 else '-x')
   for v in [-1,1]:
    # A sloping conduit to a rail counter beside the track.
    y=12.+3.366*v
    b.pipe([(X(4.361),y,.107),(X(3.956),y,-.116),(X(3.611),y,-.104),(X(3.194),y,-.139),(X(2.76),y,-.174)],.025,'cable',7,.074)
    b.box((X(2.723),y,-.136),(.217,.243,.136),'weld',.009)
  b.finish()
from deck import service_grill

