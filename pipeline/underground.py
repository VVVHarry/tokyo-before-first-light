"""Subsurface locations reconstructed in two lengths.
A17 is an older cut-and-cover station, with a dark central beam and tiled walls.
M20 has cladding, low lavender jointed piers and the exposed girder with bolted webs.
"""
from form import *
from finishes import *
from stationworks import *
from permanent import roadbed,rigid_contact,insulator
from barrier import gates,ZBASE,EDGE
from deck import deck,service_grill
from dataclasses import dataclass
import pier
@dataclass
class Station:
 k:str
 lo:float
 hi:float
 wall:float
 line:float
 shift:float
 centre:float
 column:float
 girder:float
 zone:tuple
 exits:tuple
 @property
 def mid(self):return (self.lo+self.hi)*.5
 @property
 def length(self):return self.hi-self.lo
 @property
 def z(self):return ZBASE[self.k]
 @property
 def edge(self):return EDGE[self.k]
 @property
 def is_a(self):return self.k=='A'
 @property
 def centres(self):
  return [18*j+v for j in (range(-4,4) if self.is_a else range(-5,1)) for v in [-5.3,0,5.3]]
 def inzone(self,y):return self.zone[0]<y<self.zone[1]
 def mouths(self,f):
  return self.exits if f==-1 else tuple(a+(-5 if a>0 else 4.25) for a in self.exits)
 def near_exit(self,y,w,f):
  return any(abs(y-p)<(w+3.52)*.5 for p in self.mouths(f))
STATIONS={'A':Station('A',-84.,84.,8.58,6.53,.66,.346,.294,4.843,(-18,65),(-52.6,28.1)),
 'M':Station('M',-111.5,21.5,7.71,5.26,-.91,.331,.342,4.554,(-49,21.5),(-80.4,11.64))}
TOP=4.243
def floor_and_racks(s):
 k=s.k
 with group(k+' 線路床・中央躯体'):
  ha=s.is_a
  start=s.lo-171.;stop=s.hi+198.
  b=Shape('連続地中壁・箱桁')
  b.box((0,(start+stop)*.5,-.922),(8.342,stop-start,.42),'darkcon')
  b.box((0,s.mid,-.589),(s.wall*2,s.length,.497),'form')
  b.box((0,s.mid,s.girder+.435),(7.02,s.length,.87),oldcon(k+' 梁底','665e55',.5))
  b.box((0,s.mid,s.girder-.289),(.963,s.length,.589),'darkcon')
  # Wide unpainted concrete centre columns on low foundation blocks.
  axial=oldcon(k+' 中柱','8b8178' if ha else '635e5d',.487,3.39)
  v=Shape(k+' 中央柱 ピッチ 5000')
  for j,y in enumerate(np.arange(-120.,95.,5.)):
   if y<s.lo+.497 or y>s.hi-.557:continue
   w=s.centre
   v.box((0,y,2.081),(w*2,.716,4.879),axial,.016)
   v.box((0,y,-.161),(w*2+.162,.865,.433),'darkcon',.014)
   v.box((0,y,3.992),(w*2+.046,.767,.18),'darkcon',.011)
   for f in (-1,1):
    if ha:
     v.box((w*f,y,2.536),(.013,.697,.181),'mild',.003)
     v.plate((f*(w+.0074),y,2.536),(.692,.152),ink('A_pier2' if f>0 else 'A_pier1'),'-x' if f<0 else 'x')
    else:
     v.box((f*s.centre,y,2.532),(.017,.722,.235),'greybox',.004)
     v.plate((f*(s.centre+.0095),y,2.532),(.703,.165),ink('M_pier2' if f>0 else 'M_pier1'),'-x' if f<0 else 'x')
    if s.inzone(y):
     for z in [.428,1.379,3.367]:
      for u in [-1,1]:
       v.cyl((f*(w+.0008),y+u*.226,z),.0184,.0025,'darkcon','x',12)
       v.cyl((f*(w+.002),y+u*.226,z),.0094,.0021,'cement','x',10)
    v.box((f*(w+.038),y+.04,3.317),(.074,.039,.136),'weld')
    if j%4==2 and ha:
     v.box((f*(w+.079),y-.151,1.162),(.158,.206,.316),'blackmail',.007)
     for q in [-1,1]:v.cyl((f*(w+.162),y-.151,1.162+q*.072),.032,.029,'lens','x')
  v.finish()
  for f in [-1,1]:
   b.cyl((f*(s.centre+.057),s.mid,3.334),.0188,s.length,'wire','y',8)
   b.cyl((f*(s.centre+.062),s.mid,3.294),.013,s.length,'wire','y',8)
   b.box((f*3.381,s.mid,4.592),(.373,s.length,.723),'darkcon',.012)
   b.box((f*3.492,s.mid,4.318),(.142,s.length,.161),'黒鉄' if '黒鉄' in palette else 'weld',.008)
   b.box((f*3.473,s.mid,4.232),(.193,s.length,.025),'gi',.008)
   # Exposed steel reinforcement plates at Ochanomizu, oxide runoff on the upper concrete at Kuramae.
   if not ha:
    for z in (3.834,3.915,4.196,4.418):
     b.box((f*.474,s.mid,z),(.145,s.length,.043),'weld',.004)
    for j in range(ceil(s.length/.955)):
     y=s.lo+(j+.5)*.955
     b.box((f*.486,y,4.158),(.052,.949,.595),'bogie',.006)
     b.box((f*.537,y-.394,4.14),(.101,.041,.532),'mild',.004)
     b.box((f*.537,y+.399,4.14),(.099,.046,.532),'weld',.004)
     for g in [-1,1]:
      for z in [3.999,4.322]:
       b.cyl((f*.527,y+.294*g,z),.038,.041,'硬鋼','x',6,s=False)
       b.cyl((f*.548,y+.294*g,z),.021,.023,'ネジ','x',6,s=False)
   else:
    b.box((f*.19,s.mid,4.337),(.81,s.length,.389),'darkcon',.011)
    b.box((f*.648,s.mid,4.668),(.185,s.length,.45),'form',.016)
   roadbed(k,2.05*f,start,stop,third=0 if ha else -f,focus=s.zone,slab=True)
   if ha:rigid_contact(k,2.05*f,start,stop,s.girder)
  b.finish()
def cladding(s,f):
 # Rectilinear tile grid, skirting and expansion joints turn into the stair wells.
 k=s.k;ha=s.is_a;w=s.wall
 b=Shape(k+' 躯体・巾木')
 c=Shape(k+' 壁面タイル' if ha else k+' ホーロー壁')
 W=lambda t:f*(w-t)
 ends=[s.lo]+[v+dx for v in s.mouths(f) for dx in [-1.586,1.586]]+[s.hi]
 for p0,p1 in zip(ends[::2],ends[1::2]):
  cy=(p0+p1)*.5;L=p1-p0
  b.box((W(-.112),cy,2.167),(.354,L,5.34),'form')
  b.box((W(.083),cy,2.738),(.042,L,3.291),'白目地' if ha else 'grout')
  b.box((W(.117),cy,s.z+.077),(.092,L,.154),'darkcon' if ha else 'aggregate',.006)
  b.box((W(.155),cy,s.z+.156),(.023,L,.012),'alu',.001)
  b.box((W(.109),cy,4.195),(.117,L,.115),'天井',.009)
  if ha:
   ny=round(L/.202);dz=(TOP-s.z-.155)/15;dy=L/ny
   for j in range(ny):
    y=p0+dy*(j+.5)
    for iz in range(15):
     z=s.z+.155+(iz+.5)*dz
     mat='窯変' if (int(y//5) in [-7,-3,9] and iz<8) else '磁器'
     c.box((W(.113),y,z),(.021,dy-.0029,dz-.0026),mat,.001 if s.inzone(y) and f<0 else 0)
  else:
   ny=round(L/.928);dy=L/ny
   for i in range(ny):
    y=p0+dy*(i+.5)
    for z1,z2 in zip((1.262,1.679,2.423,3.194),(1.679,2.423,3.194,4.237)):
     c.box((W(.121),y,(z1+z2)*.5),(.04,dy-.0039,z2-z1-.0038),'桜パネル' if z1<1.679 else '真珠',.0015)
   b.box((W(.152),cy,3.062),(.018,L,.218),'扉紅',.0035)
   b.box((W(.148),cy,2.933),(.023,L,.03),'satin',.003)
 b.box((W(-.183),s.mid,4.667),(.796,s.length,.813),'form')
 c.finish();b.finish()
def entry(s,f,y):
 # Slot leads to a stair, a landing and a return stair under the sidewalk.
 k=s.k;b=Shape(k+' 連絡階段')
 w=s.wall-.132;X=lambda a:f*(w+a)
 z=s.z;dz=.153;going=.291;h=3.08
 b.box((X(3.507),y,z-.128),(7.229,3.195,.224),'form')
 for g in [-1,1]:
  v=y+1.622*g
  b.box((X(3.735),v,z+3.134),(7.61,.18,6.411),'wall')
  b.box((X(.114),v,z+1.542),(.35,.34,3.141),'白鋼板',.011)
  b.box((X(.098),v,z+.076),(.392,.377,.148),'darkcon')
  b.box((X(-.077),v,z+1.625),(.008,.311,2.896),'黄砂')
  for j in range(22):
   for i in range(11 if j<6 else 15):
    b.box((X(.361+j*.29),y+1.527*g,z+.139+.288*i),(.286,.016,.284),'磁器',.002)
  for offset in (.696,.889):
   v=y+1.403*g
   b.pipe([(X(.192),v,z+offset-.155),(X(.192),v,z+offset),(X(.98),v,z+offset),(X(4.21),v,z+offset+11*dz),(X(5.947),v,z+offset+11*dz)],.0189,'inox',12,.168)
   for u in (.281,1.05,2.67,4.23,5.57):
    vv=z+offset+max(0,min(11*dz,(u-.98)*dz/going))
    b.rod((X(u),v,vv-.012),(X(u),y+1.529*g,vv-.062),.012,'satin',8)
 b.box((X(.493),y,z-.021),(1.13,3.052,.045),'floor',.002)
 for i in range(11):
  u=1.011+(i+.5)*going
  b.box((X(u),y,z+dz*i+.072),(going,3.056,dz+.013),'brushed',.004)
  b.box((X(u-.104),y,z+dz*(i+1)),(.089,3.031,.012),'扉炭',.003)
  b.box((X(u-.135),y,z+dz*(i+1)+.005),(.019,3.036,.006),'古黄')
 b.box((X(5.18),y,z+dz*11-.088),(2.027,3.12,.176),'floor')
 b.box((X(6.551),y,z+3.019),(.296,3.319,6.287),'wall')
 b.box((X(4.24),y,z+5.271),(5.067,3.41,.18),'天井')
 b.box((X(.796),y,4.377),(1.984,3.387,.32),'天井')
 panel(b,(X(6.387),y,z+3.233),(2.116,.316),k+'_transfer',-f,.093,'mild',.731,True)
 for i in [0,1]:
  u=X(.801+i*3.238);v=4.113+i*2.128
  fluorescent(b,(u,y,v),2.17,False,i==0,3.5)
 b.finish()
 board(X(.037),y,3.806,2.899,.422,k+'_transfer',top=TOP,rot=pi/2 if f<0 else -pi/2,power=.759,tag='出口')
def columns(s,f):
 ha=s.is_a;k=s.k
 for j in range(-24,22):
  y=j*5.+s.shift
  if y<s.lo+.61 or y>s.hi-.79:continue
  w=s.column;h=TOP-s.z
  x=f*s.line
  b=Shape(k+' ホーム支柱 '+str(j))
  b.cyl((.0,.0,h*.5),w-.031,h+.212,'form','z',24)
  if ha:
   # Enamel on steel sheathing, unevenly affected by trolley contact and cleaning at low level.
   coat=rubbed('蔵前 鋼柱 '+str(j%3),['c5b599','c3b397','cabb9e'][j%3],'665b4b','base',.337,.89 if j%3 else .65)
   b.cyl((0,0,.081),w+.012,.162,'古灰','z',38)
   b.cyl((0,0,.091),w+.017,.139,'gi','z',48)
   b.cyl((0,0,.165),w+.008,.014,'weld','z',48)
   b.cyl((0,0,.5*(h+.166)),w,h-.166,coat,'z',48)
   b.cyl((0,0,h-.031),w+.007,.069,'cream','z',42)
   b.torus((0,0,.976),w,.0019,'buff','z',46,5)
   for g in [-1,1]:
    b.cyl((g*w,0,h*.5),.0027,h-.231,'buff','z',5)
    for q in (-1,1):b.cyl((g*(w+.019),0,.091+.039*q),.007,.009,'bolt','x',6)
  else:
   pier.plinth(b,w,f<0 and -10<=j<=4)
   pier.clad(b,w,h,j,f<0 and j in (-2,-1,0,1))
  # A different service side at each pier, never a uniform stack on every column.
  if j%5==3:
   alarm((x-f*w,y,s.z),-f,True,h)
  if j%5 in (1,3):
   panel(b,(f*(w-.008),0,1.642),(.278,.422),'notice',f,.026,'satin',0.,False,True)
   b.plate((f*(w+.006),0,1.226),(.197,.095),ink('nosmoke'),'x' if f>0 else '-x')
  if (ha and j%4 in [0,1]) or (not ha and j%6==0):
   # Notice curves follow the shell rather than floating off the tangent.
   for sign in (-1,1):
    grid=[]
    for z0 in [1.341,1.541]:
     grid.append([(w*1.006*sin((i/32.-.5)*.968)*-sign,w*1.006*cos((i/32.-.5)*.968)*sign,z0) for i in range(33)])
    b.patch(grid,ink('watch' if ha else 'nosmoke'),textured=True)
  if ha and j%3==1:
   b.box((.0,-w-.014,1.683),(.214,.052,.399),'ivory',.006)
   b.plate((.0,-w-.041,1.683),(.179,.325),ink('away'),'-y')
   for z in [1.477,1.898]:b.torus((0,0,z),w+.001,.0064,'satin','z',40,6)
  b.finish((x,y,s.z))
def tiles_and_columns(s,f):
 with group(str(2 if f<0 else 1)+'番線 躯体・内装'):
  deck(s.k,f*s.edge,f,s.lo,s.hi,s.wall-s.edge-.106,s.centres,s.zone if f<0 else (2,1))
  cladding(s,f)
  for y in s.mouths(f):entry(s,f,y)
  columns(s,f)
  gates(s.k,f,s.centres,s.lo,s.hi,s.zone)

def aircon(b,p,ha):
 # Twin cassette with independently recessed inlet grilles and five louvres on each side.
 x,y,z=p
 b.box((x,y,z+.022),(1.655,1.823,.124),'mild',.018)
 b.box((x,y,z-.009),(1.641,1.811,.061),'polar',.013)
 b.frame((x,y,z-.038),(1.574,1.723),.021,.017,.026,'station','z')
 b.box((x,y,z-.038),(.637,1.597,.014),'天井',.004)
 for s in [-1,1]:
  u=x+s*.541
  b.frame((u,y,z-.051),(.392,1.484),.022,.024,.027,'station','z')
  b.slab((u,y,z-.052),(.346,1.432),.013,.023,'gasket','z')
  b.box((u,y,z-.061),(.343,.043,.024),'greybox',.005)
  for f in [-1,1]:
   b.box((u,y+f*.414,z-.062),(.331,.013,.013),'mild')
   for i in range(6):
    b.box((u+.055*i-.144,y+f*.36,z-.067),(.021,.67,.024),'ivory' if i<4 else 'greybox',.004,r=(0,s*.347,0))
   for v in [-1,1]:latch(b,(x+.73*s,y+v*.743,z-.052),'z',-1,.007)
 for i in range(24):b.box((x-.27+i*.0236,y,z-.049),(.0055,1.43,.009),'greybox')
 b.box((x,y-.745,z-.051),(.226,.064,.024),'poly',.004)
 b.box((x+.076,y-.743,z-.065),(.013,.019,.008),'greenled')
def after_ceiling(s,f):
 k=s.k;ha=s.is_a;z=TOP;w=s.wall;L=s.length
 xbar=4.142 if ha else 4.012
 with group(k+' 天井・照明 '+str(f)):
  b=Shape(k+' 防音・天井パネル')
  # Top structural slab overlaps the stair-header beams. Access panels cover the service void.
  x0=3.431;xn=w-.071
  centre=f*(x0+xn)*.5
  b.box((centre,s.mid,z+.813),(xn-x0,L,.83),'form')
  b.box((centre,s.mid,z+.069),(xn-x0,L,.068),'grout')
  b.box((f*x0,s.mid,z+.024),(.161,L,.177),'天井',.011)
  for x in [x0+.221,w-.175,6.876 if ha else 5.234]:
   b.box((f*x,s.mid,z-.002),(.026,L,.025),'ivory',.003)
   b.box((f*(x-.025),s.mid,z+.004),(.016,L,.012),'gi')
  n=round(L/(.121 if ha else .184))
  dy=L/n
  for i in range(n):
   y=s.lo+(i+.5)*dy
   if ha:
    b.box((centre,y,z+.022),(xn-x0,dy-.0024,.044),'象牙鋼板',.0023 if s.inzone(y) and f<0 else 0)
    if s.inzone(y) and f<0 and (i%23==0 or i%23==1):
     b.box((centre,y+dy*.408,z-.0012),(xn-x0,.006,.0028),'white')
   else:
    for a,d,m in [(x0,5.226,'白鋼板'),(5.241,xn,'天井')]:
     b.box(((a+d)*.5*f,y,z+.021),(d-a-.001,dy-.003,.042),m,.002 if s.inzone(y) and f<0 else 0)
  for y in np.arange(s.lo+1.22,s.hi-.421,1.77):
   for x in [x0+.189,6.042 if ha else 5.221,w-.238]:
    b.box((f*x,y,z+.208),(.04,.031,.372),'alu')
    b.box((f*x,y,z+.152),(.068,1.785,.046),'gi')
  b.finish()
  b=Shape(k+' ダクト・空調・点検')
  for j,y in enumerate(np.arange(s.lo+.862,s.hi-.943,4.952)):
   x=f*(5.623 if ha else 6.235)
   if j%4==3 and not (38.59<y<52.414 and ha):aircon(b,(x,y,z-.018),ha)
   else:
    u=f*(5.141 if ha else 6.822)
    b.frame((u,y,z-.009),(.757,.729),.029,.01,.021,'silver','z')
    b.box((u,y,z-.005),(.709,.688,.019),'天井')
    for g in (-1,1):
     b.box((u-.319,y+g*.259,z-.021),(.019,.08,.017),'gi',.0016)
     latch(b,(u+.307,y+g*.269,z-.02),'z',-1,.0087)
    b.cyl((u-.457*f,y-.617,z-.021),.089,.048,'ivory','z',16)
    b.cyl((u-.457*f,y-.617,z-.044),.061,.033,'polar','z',16,.038)
    b.cyl((u-.457*f,y-.617,z-.063),.029,.017,'station','z',14)
   if j%3==2:
    u=f*(7.41 if ha else 4.913)
    b.cyl((u,y+.681,z-.024),.119,.051,'ivory','z',19)
    b.cyl((u,y+.681,z-.062),.103,.039,'poly','z',19,.082)
    for i in range(8):
     b.torus((u,y+.681,z-.083),.013+i*.009,.0014,'greybox','z',21,4)
   if j%4==1:
    u=f*(5.214 if ha else 6.713)
    b.box((u,y-.946,z-.046),(.857,.549,.067),'grout',.006)
    b.frame((u,y-.944,z-.068),(.862,.552),.045,.016,.023,'ivory','z')
    for i in range(33):
     b.box((u-.382+i*.0238,y-.944,z-.079),(.013,.494,.019),'station',r=(0,-.287,0))
  b.finish()
  # Flux differs with plenum, ageing and fixture design. The track side remains darker.
  b=Shape(k+' 蛍光灯・器具')
  for row,xx in enumerate([xbar,w-1.128 if ha else 5.894]):
   dx=xx*f
   yspan=2.408 if ha else 2.373
   n=round((L-.174)/yspan)
   span=(L-.174)/n
   for j in range(n):
    y=s.lo+.087+(j+.5)*span
    if not ha and row and any(abs(y-v)<2.023 for v in np.arange(s.lo+.862+4.952*3,s.hi-.95,4*4.952)):continue
    if ha and row==1 and min(abs(y-m) for m in s.mouths(f))<1.987:continue
    cold=(j%7!=3 and not ha) or (j%11 not in [0,1,2,7] and ha)
    broken=(j in (16,51) if ha else j in (4,22)) and row==1
    # Near the train each bay receives a real linear source. Distant bays retain the same light
    # density with longer, contiguous luminaires, keeping the total flux per metre stable.
    rate=(3.224 if ha else 2.552) if row==0 else (3.411 if ha else 4.808)
    # A short section of the mezzanine-side bank is out of circuit here, the
    # same gaps as in the service row at ventilation bays. Sources and housings
    # switch together. The continuous platform run carries the concourse edge.
    if k=='M' and f==-1 and -13.82<y<-.7:
     if row==1:
      if -7.<y<-2.38:broken=True
      elif y<-7.:rate=2.187
     else:rate=3.534 if -9.<y<-2.3 else 3.071
    length=span-(.029 if row==0 else .362 if ha else .688)
    drop=.061 if ha else .014
    if row==0 and ha:
     b.box((dx,y,z-.028),(.312,span-.011,.096),'cream',.005)
    else:b.box((dx,y,z-.005),(.292,length+.086,.021),'天井',.003)
    fluorescent(b,(dx,y,z-drop),length,False,cold,rate if (f<0 and s.inzone(y)) else 0,broken)
    if (f>0 or not s.inzone(y)) and not broken:
     # Far wall has cool reflected fill, projected by its own local fixtures only.
     luminaire('遠端 蛍光灯',(dx,y,z-drop-.041),rate*length,(.218,length-.098),(.898,.952,.994) if cold else (.986,.943,.853))
  b.finish()
  for j,y in enumerate(np.arange(s.lo+5.37,s.hi-3.51,16.431)):
   if abs(y-49.)<1.263 and ha:continue
   if s.inzone(y) or f<0:
    if j%3!=1:
     tv((f*3.949,y,3.786),(pi if j%2 else 0)+.424*f,.411)
    else:speaker((f*(5.433 if ha else 6.788),y,3.821),.117*f+pi*(j%2),.318,.419,ha)
def information(s,f):
 k=s.k;ha=s.is_a;W=s.wall;z=s.z
 # Local normal of wall faces the track. y increases to the reader's right on the western wall.
 wall=W-(.128 if ha else .161);x=f*wall
 normal=-f;nx='x' if f<0 else '-x'
 side=2 if f<0 else 1
 a=Shape(k+' 運賃表・路線図・駅名標')
 if ha:
  points=[-73.35,-39.56,-19.46,2.181,20.228,41.83,63.721,79.32]
 else:points=[-106.79,-90.438,-69.29,-47.951,-27.04,-11.489,3.546,17.079]
 for j,yy in enumerate(points):
  y=yy if f<0 else yy+.031
  if s.near_exit(y,3.,f):continue
  if ha:
   panel(a,(x,y,2.791),(3.129,.704),k+'_name'+str(side),normal,.117,'silver',.533,True,True)
   if f<0 and j%2==0:
    panel(a,(x,y,1.959),(1.922,.758),k+'_map',normal,.057,'alu',.014,True)
    panel(a,(x,y+1.531,1.953),(1.03,.776),'A_times',normal,.051,'alu',.0,True)
    panel(a,(x,y-1.693,2.117),(1.046,1.356),'A_guide',normal,.051,'alu')
   elif j%2==1:
    a.box((x+.01*normal,y,2.224),(.022,3.047,.187),'白鋼板')
   if j%3==1:
    b=bench(4,k);b.finish((x+normal*.152,y,z+.002),pi if f>0 else 0.)
   for g in (-1,1):
    if s.lo+1<y+g*3.411<s.hi-1 and not s.near_exit(y+g*3.411,1.322,f):
     panel(a,(x,y+g*3.411,2.336),(1.03,1.445),'poster%02d.jpg'%((j*4+g+f)%12),normal,.057,'satin',.0,True)
  else:
   # Reference at y=3.42. The code, Japanese, kana and destination occupy a single luminous fascia.
   depth=.229
   panel(a,(x,y,2.873),(2.636,.442),k+'_name'+str(side),normal,depth,'mild',.816,True,True)
   a.box((x+normal*.077,y,2.011),(.142,2.629,1.273),'白鋼板',.008)
   if f<0:
    panel(a,(x,y,2.151),(2.624,1.003),'M_map',normal,.175,'satin',.058,True,True)
    for g in [-1,1]:
     if g<0:panel(a,(x,y+.631*g,1.482),(1.325,.332),'M_route',normal,.173,'satin',.0,True)
     if g>0:panel(a,(x,y+.681*g,1.482),(1.282,.332),'M_times',normal,.173,'satin',.0,True)
   else:
    panel(a,(x,y,2.077),(2.609,1.342),'M_guide',normal,.174,'alu',.024,True)
   # City map section set tight to the illuminated transfer box.
   u=y+2.464*normal
   if not s.near_exit(u,2.292,f) and u+1.127<s.hi and u-1.127>s.lo:
    panel(a,(x,u,2.876),(2.292,.422),'M_transfer',normal,.227,'mild',.578,True)
    panel(a,(x,u+.569*normal,2.061),(1.135,1.217),'M_guide',normal,.111,'satin',.035,True)
    panel(a,(x,u-.571*normal,2.04),(1.159,1.219),'poster%02d.jpg'%((5*j+6)%12),normal,.074,'alu',.046,True)
   # Poster case. The bench clear of the map is the one seen from inside the train.
   u=y-2.828*normal
   if s.near_exit(u,2.981,f) or u+1.48>s.hi or u-1.48<s.lo:continue
   for q in range(3):
    ui=u+(q-1)*.954*normal
    panel(a,(x,ui,2.304),(.947,1.245),'poster%02d.jpg'%((j*5+q+f)%12),normal,.088,'blackmail' if q!=2 else 'alu',.107 if q==2 else .027,True,True)
   if j%2==0 or j in (5,6):
    b=bench(4,k);b.finish((x+normal*.163,u-.186*normal,z+.0012),pi if f>0 else 0.)
   else:
    panel(a,(x,u-2.317*normal,2.345),(1.113,.864),k+'_times' if f<0 else 'notice',normal,.047,'silver')
 # Main clock and LED at Kuramae only. Ochanomizu suspended signs use the broad blue tab.
 if ha:
  if f<0:matrix()
  else:
   for y in [-21.1,43.34]:
    board(f*5.49,y,3.743,2.471,.256,'A_dir1',top=TOP,cover='black',power=.713)
  for y in (-59.8,-17.,17.258,70.48):
   board(f*5.322,y,3.758,2.671,.434,'A_transfer',top=TOP,cover='mild',power=.527)
 else:
  for y in (-93.15,-58.62,-33.5,-8.,8.4):
   board(f*5.977,y,3.614,2.321,.446,'M_dir'+str(side),top=TOP,cover='mild',power=.686)
  for y in (-75.5,14.317):
   board(f*5.853,y,3.624,2.489,.421,'M_transfer',top=TOP,cover='mild',power=.742)
   if f<0:clock((f*4.208,y,3.616),.491,TOP,0,'M')
 for u in s.mouths(f):
  fire((x+normal*.023,u+2.177,z),normal)
  panel(a,(x,u+2.177,2.517),(.268,.573),'fire_v',normal,.031,'silver')
  panel(a,(x,u-2.109,2.363),(.411,.619),'notice',normal,.028,'silver')
 a.finish()
def tube(s):
 k=s.k;ha=s.is_a
 with group(k+' トンネル・退避所'):
  for sy in (-1,1):
   start=s.lo if sy<0 else s.hi;L=170. if sy<0 else 197.
   Y=lambda t:start+sy*t
   top=s.girder
   wall=3.944
   b=Shape(k+' 坑口・側壁・天井 '+str(sy))
   b.box((0,Y(L/2),2.147),(.578,L,5.757),'darkcon')
   b.box((0,Y(L/2),top+.226),(8.96,L,.452),'darkcon')
   b.box((0,Y(L),2.17),(9.29,.26,6.14),'darkcon')
   b.box((0,Y(.13),top+.078),(2*s.wall,.37,1.201),'form')
   for f in (-1,1):
    X=lambda u:f*u
    # Platform turns into the stair alcove. Service egress doors and warning plates.
    b.box((X((wall+s.wall)*.5),Y(.233),2.335),(s.wall-wall,.47,5.31),'wall')
    b.box((X(s.wall-1.091),Y(-.021),s.z+1.017),(1.368,.091,2.043),'mild',.011)
    b.box((X(s.wall-1.091),Y(-.048),s.z+1.022),(1.295,.064,1.996),'buff',.009)
    b.box((X(s.wall-1.091),Y(-.081),s.z+1.015),(.029,.014,1.979),'gi',.002)
    b.plate((X(s.wall-1.359),Y(-.0822),s.z+1.521),(.274,.412),ink('notice'),'-y' if sy>0 else 'y')
    b.box((X(s.wall-1.257),Y(-.084),s.z+.963),(.177,.104,.034),'polish',.007)
    for q in range(9):b.box((X(s.wall-1.377),Y(-.084),s.z+.133+.024*q),(.383,.014,.013),'mild')
    b.box((X(wall+.166),Y(L/2),2.091),(.392,L,5.27),oldcon(k+' 坑道','594f43',.701,5.92))
    for j in range(7):
     x=X(wall-.116)
     z=.324+j*.148 if j<5 else 2.856+j*.137
     b.cyl((x,Y(L/2),z),.048-.009*(j%3),L,'wire','y',8)
    b.cyl((X(.341),Y(L/2),1.926),.036,L,'wire','y',8)
    for q in np.arange(.238,L-.2,3.372):
     x=X(wall-.098);y=Y(q)
     b.box((x,y,.692),(.162,.049,1.072),'mild')
     b.box((x,y,3.629),(.196,.06,.63),'cast')
     b.box((X(wall-.104),y,2.087),(.156,.181,4.907),'darkcon')
     b.box((X(.347),y,2.107),(.125,.207,4.928),'darkcon')
     b.box((X(2.041),y,top-.061),(3.189,.215,.117),'darkcon')
     for h in (.293,.594,.887,3.582,3.783):
      b.box((X(wall-.172),y,h),(.063,.079,.128),'weld',.006)
    for i,q in enumerate(np.arange(3.51,L-.91,11.62)):
     y=Y(q)+(1.134 if f>0 else 0.)
     x=X(wall-.259)
     b.box((x,y,3.123),(.14,1.746,.189),'gi',.011)
     b.cyl((X(wall-.336),y,3.086),.032,1.623,'tube' if i%4==2 else 'cold','y',10)
     for e in [-1,1]:
      b.box((X(wall-.336),y+e*.831,3.086),(.079,.055,.086),'ivory',.003)
     if f<0 and not ha:luminaire('坑道灯',(X(wall-.386),y,3.051),3.728,(1.58,.092),(.866,.939,1.),(-f,0,-.412),136)
     b.box((X(.362),y-2.641,1.654),(.094,.427,.345),'古黄',.017)
     b.box((X(.413),y-2.641,1.654),(.017,.423,.061),'blackmail',r=(.703,0,0))
     b.box((X(.376),y-1.181,2.616),(.23,1.229,.531),'weld',.016)
     b.cyl((X(.462),y-1.002,2.639),.041,.098,'greenled' if i%3 else 'lens','x',12)
     b.pipe([(X(.493),y-1.014,2.431),(X(.539),y-1.,2.34),(X(.541),y-1.218,2.085),(X(.399),y-1.209,1.927)],.022,'wire',8,.06)
   b.finish()
def build(k):
 s=STATIONS[k]
 floor_and_racks(s)
 for f in [-1,1]:
  tiles_and_columns(s,f);after_ceiling(s,f);information(s,f)
 tube(s)

