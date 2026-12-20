"""Keikyu: upper and lower platforms, side station house, footbridge and catenary.
The works stop short of the crossing, as seen from the shop and barrier."""
from form import *
from ironwork import *
from stationworks import *
from deck import deck,structure,strip,paving,knurl,service_grill,EDGE,ZBASE
from permanent import roadbed,contact,insulator
from automat import vendor,recycle
from westgate import sash,curtain
ZP=ZBASE['K']
A=EDGE['K'];W=7.374
palette.update({
 '京急壁':('b8b7ae',.427,.138,.039,'paint'),
 '庇水切':('96958e',.488,.483,.011,'zinc'),
 '柱青':('67847d',.382,.13,.13,'paint'),
 '白縁':('cac9bb',.415,.237,.037,'paint'),
 '空調':('a7aba1',.372,.288,.028,'zinc'),
 '塗膜':('87988c',.372,.22,.066,'paint'),
 '濁り黄':('b08124',.438,.164,.034,'paint'),
 '濃い黄':('bfa331',.437,.216,.061,'paint'),
 '電線':('45443c',.44,.245,.036,'steel'),
})
def platform_floor(f,L):
 full=W-A
 hero=(-39.8,0.) if f<0 else (-26.19,.0)
 mark=[-12-j*18+v for j in range(4) for v in [-5.3,.0,5.3]]
 mark.sort()
 with group('北品川 '+str(2 if f==-1 else 1)+'番線 床'):
  start=strip('K',f,f*A,-L,0.,mark,hero)
  # The access stair removes a section of the deck, including its structural flange.
  sections=[(-L,-48.015,full),(-48.015,-44.715,6.174-A),(-44.715,0.,full)] if f<0 else [(-L,-65.02,full),(-65.02,-61.94,6.239-A),(-61.94,0.,full)]
  for lo,hi,w in sections:
   structure('K',f*A,f,lo,hi,w,hero)
   paving('K',f,f*A,lo,hi,w,start,hero)
  b=Shape('出口 黄色い点字ブロック')
  for y in ([-46.179,-76.639] if f<0 else [-63.401,-26.628]):
   b.add(knurl('K','bar',7,1),(f*(A+.902),y,ZP),-f*pi/2)
   b.add(knurl('K','stud',2,1),(f*(A+1.06),y-.294,ZP))
  for y in (-25.55,-13.804):
   service_grill(b,(f*6.747,y,ZP),(.342,.491))
  b.finish()
def braces(b,x,y,z0,z1,xout,xback,f,mat):
 # Bearing plate on top of the steel post and a stepped pair of cantilever rafters.
 P=lambda q,h:(x+q*f,y,h)
 H=ZP
 b.box((x,y,H+.094),(.357,.316,.184),'brushed',.012)
 b.box((x,y,H+.187),(.336,.279,.029),'weld',.004)
 studs(b,(x,y,H+.203),2,2,(.267,.214),.016,'留金','z')
 girder(b,P(0,H+.193),P(0,z0),(.173,.174),mat,.0115)
 for u in [-1,1]:
  b.box((x,y+u*.079,(H+z0+.136)*.5),(.149,.021,z0-H-.178),mat,.002)
  b.box((x,y+u*.102,H+.785),(.171,.019,.059),'satin',.004)
 b.box((x,y,z0-.118),(.199,.216,.237),mat,.003)
 b.box((x,y,z0+.007),(.319,.274,.038),'コラム',.004)
 girder(b,(xout,y,z0-.158),(x,y,z1),(.183,.195),mat,.0117)
 girder(b,(x,y,z1),(xback,y,z0-.107),(.183,.171),mat,.0117)
 for s in [-1,1]:
  vals=[(x+.428*s*f,z1+.019),(x+2.074*s*f if s<0 else x+.871*s*f,z0-.114),(x+.193*s*f,z0-.209),(x+.094*s*f,z0-.387),(x-.004*s*f,z1+.086)]
  b.profile((0,y+s*.087,0),vals,.017,mat,'y')
  for u,h in [(.09,z0-.226),(.093,z0-.061),(.182,z0+.019),(.383,z0-.035),(.423,z0+.041)]:
   b.cyl((x+s*f*u,y+.104*s,h),.014,.016,'bolt','y',6,s=False)
 for q in [-1,1]:
  reach=1.497 if q<0 else .787
  girder(b,P(.035*q,z0-.506),P(reach*q,z0-.087),(.122,.092),mat,.007)
  b.box(P(q*.068,z0-.544),(.088,.193,.219),'コラム',.006)
  for u in [-1,1]:studs(b,P(q*.102,z0-.54),1,2,(.031,.107),.012,'bolt',('x' if f*q>0 else '-x'))
def canopy(f,L):
 k='K'
 def X(d):return d*f
 with group('北品川 上家 '+str(f)):
  a=Shape('上家 天井・鼻隠し')
  c=Shape('鋼柱 片持ち梁')
  inner,outer=3.047,7.381
  col=5.956
  paint=rubbed('北品川 クリーム鋼柱','c0b9a5','674f3c','run',.394,.842)
  dull=rubbed('北品川 屋根軒先','96918a','665144','run',.489,.841)
  # The roof flutes drain transversely. A gap under the crest is capped by the folded high point.
  Y0=-.111
  limit=L-.351
  e0=4.366;crest=4.686
  for u,v,z1,z2 in [(inner,col,e0,crest),(col,outer,crest,e0+.046)]:
   dz=z2-z1;ang=-atan2(dz,v-u)*f;span=sqrt((v-u)**2+dz*dz)
   corrugated(a,(X((u+v)*.5),Y0-limit/2,(z1+z2)*.5),limit,span+.009,dull,.163,.036,'x',R=(0,ang,0))
   for d in np.linspace(.08,.942,4 if u==inner else 3):
    h=z1+float(d)*dz-.085
    x=X(u+float(d)*(v-u))
    girder(a,(x,Y0,h),(x,Y0-limit,h),(.108,.133),'庇水切',.008,'C',twist=0.)
   a.beam((X(u),Y0,.0+z1-.084),(X(v),Y0,z2-.084),(.054,.209),'庇水切',.004)
   a.beam((X(u),Y0-limit,z1-.087),(X(v),Y0-limit,z2-.087),(.057,.196),'庇水切',.004)
  a.box((X(col),Y0-limit/2,crest+.029),(.266,limit,.039),'亜鉛',.005)
  for n in (inner,outer):
   h=e0-.059 if n==inner else e0+.001
   a.box((X(n),Y0-limit/2,h),(.054,limit,.238),'庇水切',.006)
   a.box((X(n-f*.031),Y0-limit/2,h-.112),(.074,limit,.029),'white',.005)
   eaves(a,(X(n+(.084 if n==outer else -.064)),Y0,h-.014),(X(n+(.084 if n==outer else -.064)),Y0-limit,h-.014),.078,'樋')
   for v in np.arange(-.24,-L+.6,-.448):
    a.box((X(n),v,h-.057),(.064,.039,.201),'亜鉛',.002)
    a.cyl((X(n-.034),v,h-.107),.0068,.015,'bolt','x',6)
  # Secondary trays with two feed circuits. Narrow light channels throw broken glints on the red body.
  for n in (3.874,6.894):
   much=n<5
   xx=X(n);z=4.134 if much else 4.081
   girder(a,(xx,Y0,z+.086),(xx,Y0-limit,z+.086),(.114,.067),'コラム',.005,'C')
   for g in [.124,.161,.194]:
    a.cyl((X(n+g),Y0-limit/2,z+.121),.017,limit,'cable','y',8)
   for y in np.arange(-.477,-L+.644,-1.44):
    a.box((xx+f*.074,y,z+.177),(.336,.046,.038),'alu',.002)
    a.cyl((xx,y,z+.161),.014,.194,'satin','z',8)
   for j,y in enumerate(np.arange(-1.521,-L+1.431,-2.93 if much else -4.88)):
    if f<0 and not much and -48.5<y<-42.2:continue
    if f>0 and j%8==4 and not much:continue
    fluorescent(a,(xx,y,z),2.303 if much else 1.966,True,j%5 not in [2,3],2.931 if much else 2.705,broken=(j==17 and not much))
  for j,y in enumerate(np.arange(-1.571,-L+.901,-4.971)):
   if f<0 and -48.37<y<-44.59:continue
   m=paint if j not in [5,13,14] else '白縁'
   x=X(col)
   braces(c,x,y,4.231,4.467,X(inner+.023),X(outer-.064),f,m)
   if j%3==0 or j==5:
    down(c,[(X(inner-.039),y+.099,4.263),(X(inner),y+.102,4.127),(X(col-.249),y+.092,3.926),(X(col-.139),y+.091,3.671),(X(col-.126),y+.112,ZP+.173),(X(col-.132),y+.211,ZP-.017)],.048,'硬質管')
    c.frame((X(col-.119),y+.195,ZP+.044),(.175,.174),.09,.016,.024,'排水','z')
   if j%4==3 or j==2:
    alarm((X(col-.102),y,ZP),-f,True,2.842)
   elif j%4==1:
    c.box((x,y-.119,2.686),(.178,.047,.488),'mild',.006)
    c.plate((x,y-.145,2.686),(.171,.474),ink('pole_plate'),'-y')
   else:
    c.box((X(col+.144),y,1.686),(.096,.267,.344),'greybox',.011)
    c.plate((X(col+.191),y,1.686),(.194,.154),ink('equip'),'x' if f>0 else '-x')
    c.pipe([(X(col+.168),y,1.523),(X(col+.19),y,1.364),(X(col+.115),y-.138,1.346),(X(col+.11),y-.148,ZP)],.016,'cable',9,.044)
   if j%2==0:
    for dr in [-1,1]:
     girder(c,(x,y,3.951),(x,y+dr*1.016,4.461),(.041,.051),'亜鉛',.005,'L')
   if j<6:
    tubes(c,[(X(4.318),y+.211,4.227),(X(5.543),y+.298,4.336),(X(col+.11),y+.221,4.026),(X(col+.121),y+.134,3.817),(X(col+.124),y+.141,2.056)],.012,3,(0,.026,0))
  # Track-facing nameboards hang independently of the back wall.
  for i,y in enumerate([-17.,-48.6,-71.4,-94.2]):
   if y<-L+1.:continue
   u=X(4.941 if f<0 else 4.66)
   front='K_dir2' if f<0 else 'K_dir1'
   board(u,y,3.522 if i==0 else 3.538,1.938,.562,front,top=4.307,cover='mild',depth=.15,power=.866)
   girder(c,(u-.912,y,4.338),(u+.912,y,4.338),(.06,.092),'gi',.006,'C')
   if i==0:
    hanger_wire(c,(u+.743,y,3.814),(u+.981,y-.104,4.411),.086,.012,'wire',9,.161)
  for v in [-8.01,-24.934,-39.99,-62.931,-81.29]:
   if v<-L+.31:continue
   if v<-21 and v>-29:tv((X(4.817),v-.084,3.875),pi+.167*f,.441)
   else:speaker((X(5.576),v,3.936),.301*f if v>-12 else pi+.12,.353,.337,True)
  if f<0:
   board(-5.526,-39.669,3.621,1.499,.421,'westout',top=4.388,cover='mild',power=.572)
  a.finish();c.finish()
def wall(f,L):
 b=Shape('北品川 控壁・風除け')
 a=Shape('掲示・駅名')
 x=f*7.282
 regions=[(-L,-78.97),(-75.48,-49.12),(-43.49,-.153)] if f<0 else [(-L,-65.47),(-61.929,-27.53),(-24.53,-.151)]
 for lo,hi in regions:
  cy=(lo+hi)*.5;l=hi-lo
  b.box((x,cy,ZP+.483),(.149,l,.966),'brushed',.007)
  b.box((x,cy,ZP+.986),(.174,l,.052),'京急壁',.004)
  b.box((x,cy,ZP+2.109),(.121,l,2.231),'京急壁',.008)
  for t in np.arange(lo+.111,hi-.1,.289):
   b.box((x-f*.065,t,ZP+2.102),(.012,.032,2.197),'庇',.002)
  for y in np.arange(lo+.11,hi-.116,1.76):
   b.box((x-f*.074,y,2.768),(.044,.07,3.322),'コラム',.003)
   for v in (1.304,1.898,2.507,3.673):b.cyl((x-f*.099,y,v),.011,.017,'bolt','x',6)
  b.box((x-f*.093,cy,3.918),(.038,l,.111),'庇',.006)
  for k in range(5):
   b.box((x-.081*f,cy,1.187+.179*k),(.007,l,.006),'grout')
 nb=2 if f<0 else 1
 for j,y in enumerate([-5.013,-17.139,-33.87,-57.181,-72.324,-91.8,-104.]):
  if y<-L+1.929:continue
  if f<0 and -9.7<y<-1.:continue
  panel(a,(x-.117*f,y,2.664),(2.576,.647),'K_name%d'%nb,-f,.166,'silver',.821,True,True)
  for u in [-1,1]:
   a.box((x-.119*f,y+.89*u,2.729),(.197,.063,.912),'gi',.007)
   a.box((x-.152*f,y+.89*u,3.153),(.112,.059,.077),'alu',.002)
  if j in (1,2,3):
   for i in range(3):
    p=y+2.278+i*1.196
    if (f<0 and -49.2<p<-43.2) or (f>0 and -27.81<p<-24.21):continue
    panel(a,(x-.114*f,p,2.518),(1.071,1.504),'poster%02d.jpg'%((i+5*j+f)%12),-f,.071,'satin',.019,True,True)
  if j%2==1:
   bench(4,'K').finish((x-.279*f,y+.384,ZP),pi if f>0 else 0)
  if j==2 and f<0:
   panel(a,(x-.112*f,y-2.818,2.681),(2.727,1.074),'K_map',-f,.07,'alu',.0,True)
   panel(a,(x-.112*f,y-5.132,2.68),(1.782,1.389),'K_times',-f,.066,'alu',.076,True)
 if f<0:
  inst('ホーム 自販機',vendor(0),(-7.121,-20.496,ZP))
  recycle((-7.139,-21.573,ZP))
  panel(a,(-7.132,-5.26,2.793),(1.046,.58),'tracksign',1,.042,'gi')
 if f>0:
  for i,v in enumerate([-16.578,-43.143]):
   u=inst('連絡口 自動販売機',vendor(i+1),(7.065,v-3.442,ZP),pi)
   recycle((7.11,v-4.447,ZP),pi)
  panel(a,(7.144,-32.7,2.462),(1.533,.836),'notice',-1,.053,'alu')
 for u in [-9.99,-29.61,-58.829]:
  fire((x-f*.136,u,ZP),-f)
  panel(a,(x-.128*f,u,2.556),(.287,.571),'fire_v',-f,.033,'satin')
 a.finish();b.finish()
def endwall(f,L):
 b=Shape('ホーム端・避難梯子')
 for end in [0,-L]:
  g=1 if end==0 else -1;y=end-g*.112
  x=f*5.386
  b.box((x,y,ZP+.073),(3.921,.197,.145),'kerb',.008)
  for i in range(4):
   p=f*(3.563+i*1.19)
   b.cyl((p,y,ZP+.675),.029,1.287,'欄干','z',12)
   b.cyl((p,y,ZP+.153),.075,.047,'gi','z',12)
   for h in (-1,1):b.cyl((p+.051*h,y,ZP+.187),.008,.023,'bolt','z',6)
   if i==3:break
   for u in [.173,.554,1.04,1.292]:
    b.cyl((p+.595*f,y,ZP+u),.025,1.212,'欄干','x',9)
   for j in range(1,11):
    b.cyl((p+j*.109*f,y,ZP+.726),.009,1.124,'欄干','z',7)
  b.box((x,y-g*.055,1.931),(.728,.057,.319),'white',.005)
  b.plate((x,y-g*.084,1.931),(.713,.301),ink('tracksign'),'-y' if g>0 else 'y')
  b.plate((x,y-g*.021,1.931),(.693,.263),ink('asset'),'y' if g>0 else '-y')
  for s in (-1,1):
   b.cyl((f*3.951+s*.279,y+g*.274,.479),.022,1.496,'樋','z',11)
   b.pipe([(f*3.951+s*.279,y+g*.274,1.197),(f*3.951+s*.279,y+g*.273,1.534),(f*3.951+s*.279,y,1.534)],.019,'gi',9,.096)
  for j in range(5):
   b.cyl((f*3.951,y+g*.271,-.061+j*.244),.019,.567,'樋','x',11)
  b.box((f*3.96,y+g*.333,1.78),(.312,.044,.288),'mild',.006)
  b.plate((f*3.96,y+g*.306,1.78),(.303,.276),ink('four'),'-y' if g>0 else 'y')
 b.finish()
def main_platforms():
 for f,L in [(-1,108.),(1,77.)]:
  with group('京急 北品川 '+str(2 if f<0 else 1)+'番線'):
   platform_floor(f,L);canopy(f,L);wall(f,L);endwall(f,L)

def wirebanks():
 # Main line gantries, portal over the crossing and older poles above the platforms.
 poles=[-159.,-132.,-107.,-85.41,-63.929,-41.193,-21.051,-.832,20.214,41.162,65.001,91.48,118.194,144.14,171.]
 with group('京急 架線・支持物'):
  for f in [-1,1]:contact('K',f*1.83,poles)
  a=Shape('架線柱・碍子')
  p=Shape('ケーブル束')
  geo=[]
  green=rubbed('京急 緑の門型柱','568278','785033','run',.428,.763)
  for j,y in enumerate(poles):
   station=-107<y<0
   w=6.436 if station else 5.126 if 0<y<46 else 4.094
   if y<-109.:w=5.691
   h=6.593 if not -103<y<-62 else 6.492
   steel=green if -88<y<67 else 'gi'
   geo.append((w,y,h))
   # Underside and top chord are separate fabrications with diagonal ties and access handrails.
   for v in [-1,1]:
    for z in [h-.256,h+.248]:
     girder(a,(-w-.321,y+v*.158,z),(w+.321,y+v*.158,z),(.069,.072),steel,.008,'L')
    span=2*w+.598
    n=round(span/.743)
    for i in range(n):
     x1=-span*.5+(i+.5)*span/n
     x2=-span*.5+i*span/n
     a.beam((x2,y+v*.157,h-.223),(x1,y+v*.157,h+.227),(.043,.037),steel)
     a.beam((x1,y+v*.157,h+.227),(x2+span/n,y+v*.157,h-.226),(.043,.037),steel)
     if not i%2:
      a.box((x2,y+v*.161,h),(.043,.061,.479),steel)
      a.box((x2,y+v*.165,h-.179),(.131,.042,.125),steel,.004)
      studs(a,(x2,y+v*.197,h-.173),2,2,(.054,.065),.008,'bolt','y' if v>0 else '-y')
    for xx in [-.614,-.238,.193,.618]:
     a.box((w*xx,y,h+.247),(.041,.37,.067),steel)
   for f in [-1,1]:
    x=w*f
    z=ZP if (station and (f<0 or y>-77)) else -.275
    if y>0:z=-.239
    if station or j%3!=1:
     a.cyl((x,y,z+.071),.23,.219,'brushed','z',16)
     a.box((x,y,z+.178),(.413,.407,.035),'weld',.006)
     studs(a,(x,y,z+.191),2,2,(.316,.312),.018,'ネジ','z')
     girder(a,(x,y,z+.19),(x,y,h+.377),(.271,.266),steel,.02,'H')
     a.box((x,y,h+.367),(.288,.281,.031),'溝',.005)
     for q in [z+.613,z+1.702,h-.708,h-.401,h-.191,h+.149]:
      a.box((x,y,q),(.301,.301,.061),steel,.004)
      studs(a,(x-f*.153,y,q),2,1,(.157,.0),.013,'bolt','x' if f<0 else '-x')
     for pnt in np.arange(z+.544,h-.49,.373):
      a.rod((x+f*.123,y,pnt),(x+f*.297,y,pnt),.011,'gi',7)
      a.cyl((x+f*.297,y,pnt),.019,.017,'硬鋼','x',9)
    else:
     a.cyl((x,y,(z+h)*.5),.192,h-z+.79,'brushed','z',19,.143)
     for h0 in [1.145,3.413,h-.327,h+.161]:
      a.cyl((x,y,h0),.204-.0064*h0,.097,'gi','z',19)
    girder(a,(x,y,h-1.107),(x-f*1.254,y,h-.251),(.087,.087),steel,.009,'L')
    a.box((x-.425*f,y,h+.662),(.061,.058,1.271),steel,.006)
    for k in range(3):
     a.box((x-.417*f,y,h+.481+.301*k),(.611,.041,.044),'鐡' if '鐡' in palette else 'mild')
     insulator(a,(x-.676*f,y,h+.471+.301*k),(x-.676*f,y,h+.648+.301*k),'porcelain',3,.059)
    # Messenger dropper, registration arm and the contact point above the pantograph.
    q=f*1.83+(.135 if j%2==0 else -.135)
    a.box((q,y,h-.23),(.286,.427,.061),'weld',.003)
    insulator(a,(q,y,h-.257),(q,y,6.077),'絶縁',4,.087)
    a.box((q,y,6.077),(.069,.132,.077),'mild',.004)
    a.pipe([(q,y,5.184),(q+f*.115,y,5.232),(q+f*.276,y,5.239),(q+f*.993,y,5.34)],.017,'硬鋼',9,.141)
    a.rod((q+f*.971,y,5.344),(q+f*.995,y,6.226),.022,'weld',9)
    a.rod((q+f*.808,y,5.315),(q+f*1.664,y,6.282),.012,'硬鋼',8)
    insulator(a,(q+f*.991,y,5.668),(q+f*.991,y,5.963),'porcelain',6,.064)
    q0=x-1.502*f
    a.box((q0,y,h+.293),(.121,.398,.058),steel)
    insulator(a,(q0,y,h+.314),(q0,y,h+.629),'絶縁',5,.085)
    if 0<y<46:
     a.box((x-f*.184,y,2.674),(.06,.272,.393),'ivory',.015)
     a.plate((x-f*.216,y,2.679),(.236,.32),ink('danger'),'x' if f<0 else '-x')
   if j%3==2:
    for v in [-1,1]:
     a.box((v*1.934,y+.344,h+.527),(.578,.442,.398),'weld',.016)
     a.box((v*1.934,y+.588,h+.513),(.519,.071,.341),'gi',.008)
     a.plate((v*1.934,y+.626,h+.536),(.265,.129),ink('danger'),'y')
     a.pipe([(v*1.789,y+.29,h+.49),(v*1.733,y+.27,h+.069),(v*1.883,y+.166,h-.13)],.027,'wire',8,.058)
  for j,((w,y,h),(w1,y1,h1)) in enumerate(zip(geo,geo[1:])):
   for f in [-1,1]:
    for i in range(3):
     hanger_wire(p,(f*(w-.676),y,h+.623+.301*i),(f*(w1-.676),y1,h1+.623+.301*i),.367+.036*i,.013,'電線')
    for n in [-1,1]:
     hanger_wire(p,(f*(w-1.501),y,h+.604+n*.02),(f*(w1-1.502),y1,h1+.604+n*.019),.281,.022,'電線')
    if j>=6:
     for q in range(3):
      hanger_wire(p,(f*w,y,h-.689-.063*q),(f*w1,y1,h1-.689-.063*q),.339+.046*q,.016 if q else .025,'wire',11,.153)
  p.finish();a.finish()
def railway():
 for f in [-1,1]:
  roadbed('K',f*1.83,-160.448,171.216,focus=(-18.715,35.041))
def stairhall():
 # Crossing between platforms by enclosed pedestrian overbridge, set back from the hero car.
 # The through route and the glazed returns remain visible through station roof openings.
 with group('連絡通路 階段・エレベーター'):
  a=Shape('連絡橋 箱桁')
  y=-75.165
  z=7.913
  a.box((0,y,z-.227),(16.071,3.001,.461),'gi',.018)
  for g in [-1,1]:
   girder(a,(-8.061,y+1.369*g,z-.247),(8.061,y+1.369*g,z-.247),(.314,.581),'リブ',.017)
   a.box((0,y+1.458*g,z+.568),(15.93,.104,1.184),'京急壁',.012)
   a.box((0,y+1.458*g,z+2.484),(15.93,.108,.53),'京急壁',.007)
   for i in range(14):
    xx=(i-6.5)*1.134
    a.frame((xx,y+1.461*g,z+1.676),(1.136,1.196),.107,.007,.052,'alu','y',3)
    a.box((xx,y+1.462*g,z+1.676),(1.041,.008,1.137),'window')
    a.cyl((xx-.401,y+1.347*g,z+1.631),.021,1.32,'satin','z',9)
  corrugated(a,(0,y,z+2.766),16.702,3.447,'亜鉛',.183,.039,'y')
  for x in np.arange(-7.,7.81,2.311):fluorescent(a,(x,y,z+2.516),1.966,False,True,1.435)
  for f in [-1,1]:
   x=f*7.366
   elev_y=y+2.622
   a.box((x,elev_y,4.991),(2.329,2.346,10.183),'gi',.009)
   a.box((x,elev_y,10.412),(2.526,2.639,.667),'灰' if '灰' in palette else '庇',.024)
   for j in range(14):
    a.box((x,elev_y,1.097+j*.691),(2.389,2.39,.012),'mild')
   for q in (1.105,z):
    a.box((x-f*1.2,elev_y,q+1.05),(.174,1.694,2.176),'mild')
    for g in [-1,1]:a.box((x-f*1.293,elev_y+g*.348,q+1.007),(.038,.683,1.988),'satin',.006)
    a.box((x-f*1.305,elev_y-.897,q+1.369),(.071,.125,.267),'screen',.011)
    a.cyl((x-f*1.351,elev_y-.894,q+1.329),.033,.021,'silver','x',14)
   if f<0:
    for s in [-1,1]:
     xx=f*8.846+s*1.296
     a.box((xx,y-6.511,5.111),(.168,10.639,8.226),'京急壁')
    for h in range(44):
     v=y-1.37-.263*(h+.5)
     a.box((f*8.857,v,z-.155*(h+.5)),(2.656,.264,.16),'brushed')
     a.box((f*8.857,v-.106,z-.155*h),(2.632,.053,.021),'扉敷')
    a.beam((f*8.857,y-1.222,z+2.595),(f*8.857,y-13.184,z-4.33),(2.931,.239),'bluegrey' if 'bluegrey' in palette else '白縁',.013)
   # Deep corner supports and return at the bridge landing.
   for g in [-1,1]:
    a.box((x,y+g*1.377,3.796),(.316,.353,7.709),'brushed',.021)
    a.box((x,y+g*1.377,7.355),(.518,.676,.41),'kerb',.016)
   spec_fence(a,None,f*7.89,y-1.44,z,2.879,1.114,m='欄干')
  a.finish()
 # East ticket access at grade. The steel stair is seen across the running lines.
 b=Shape('東口 連絡スロープ')
 y=-63.457
 for i in range(7):
  h=ZP/7*(7-i)
  b.box((6.392+i*.31,y,h*.5),(.31,3.093,h),'brushed',.005)
  b.box((6.518+i*.31,y,h),(.052,3.079,.008),'扉敷')
 for g in [-1,1]:
  for x,z in [(6.231,ZP),(7.201,.643),(8.396,.063)]:b.cyl((x,y+1.49*g,z+.436),.023,.911,'inox','z',10)
  b.pipe([(6.113,y+1.49*g,2.019),(6.313,y+1.49*g,1.982),(8.402,y+1.49*g,.967),(8.747,y+1.49*g,.953)],.024,'inox',12,.135)
 b.box((8.493,y,3.28),(3.914,3.997,.229),'白縁',.015)
 b.box((9.107,y,.024),(4.171,3.733,.082),'floor')
 for g in [-1,1]:b.box((10.035,y+1.795*g,1.551),(.192,.187,3.297),'西口支柱')
 from westgate import turnstile
 for j in range(3):turnstile(1+j%2).finish((9.517,y+(j-1)*.95,.068),pi)
 b.finish()

