"""Shared fabricated fixtures. All sign faces have a second side or a secured back."""
from form import *
from finishes import *
def latch(a,p,axisname='x',sign=1,rad=.012,kind='bolt'):
 u,v,t=axis(p,axisname)
 a.cyl(p,rad,.004,kind,axisname,10)
 a.slab(unaxis(u,v,t+sign*.0026,axisname),(rad*1.57,rad*.235),.0018,rad*.081,'mild',axisname,n=2)
def luminaire(name,p,watts,wh,col=(1.,.94,.861),aim=(0,0,-1),spread=153):
 q=light(name,p,watts,wh,col,aim,spread=spread)
 q.visible_glossy=False;q.visible_transmission=False
 return q
def fluorescent(b,p,L=2.24,openframe=False,cold=True,power=0,broken=False,cousin=False):
 # Internal end caps sit on the reflector, overlapping the tubes. Mount the box from its backplate.
 x,y,z=p
 m='cold' if cold else 'tube'
 w=.211 if openframe else .265
 b.box((x,y,z+.045),(w,L,.086),'white' if not openframe else 'greybox',.009)
 b.box((x,y,z-.003),(w+.014,L+.012,.017),'ivory' if not openframe else 'tin',.003)
 b.box((x,y,z-.013),(w-.019,L-.034,.012),'mild',.0021)
 b.box((x,y,z-.02),(w-.034,L-.049,.011),'white' if openframe else 'porcelain',.0037)
 if not openframe:
  b.box((x,y,z-.025),(w-.044,L-.064,.018),'porcelain' if broken else m,.007)
  for f in (-1,1):
   b.box((x+f*(w/2-.015),y,z-.026),(.013,L-.039,.023),'satin',.0013)
   b.box((x+f*(w/2-.006),y,z-.024),(.009,L-.047,.014),'polar',.002)
   for g in [-1,1]:latch(b,(x+f*.105,y+(L*.5-.033)*g,z-.033),'z',-1,.0048)
  if cousin:
   for j in range(round(L/.045)-2):b.box((x,y-L*.5+.079+j*.045,z-.036),(w-.044,.0023,.009),'poly')
 else:
  for f in [-1,1]:
   b.cyl((x+f*.049,y,z-.055),.0189,L-.15,'grout' if broken else m,'y',14)
   for s in [-1,1]:
    Y=lambda a:y+s*(L*.5-a)
    b.cyl((x+f*.049,Y(.079),z-.055),.02,.033,'tin','y',12)
    b.box((x+f*.049,Y(.046),z-.041),(.053,.038,.079),'ivory',.006)
    b.cyl((x+f*.049,Y(.046),z-.055),.026,.041,'polar','y',14)
    b.cyl((x+f*.049,Y(.023),z-.055),.022,.006,'ivory','y',9)
    b.cyl((x+f*.049,Y(.018),z-.055),.007,.008,'bolt','y',7)
    b.box((x+f*.08,Y(.085),z+.049),(.064,.073,.106),'satin',.004)
  for j in [-1,1]:
   b.box((x+j*w*.477,y,z+.013),(.018,L+.003,.098),'greybox',.003)
   b.box((x+j*(w*.5+.006),y,z-.039),(.014,L+.011,.018),'ivory',.002)
 if power and not broken:
  luminaire('蛍光灯・電力',(x,y,z-(.083 if openframe else .042)),power*L,(w-.037,L-.109),(.892,.957,1.) if cold else (1.,.955,.808))
def suspension(b,x,y,z,to,w,rail=.026):
 for f in [-1,1]:
  u=x+w*f*.341
  h=to-z
  if h<.009:continue
  for zz in [z+.014,to-.018]:
   b.box((u,y,zz),(.126,.137,.029),'satin',.0032)
   for i in [-1,1]:b.cyl((u+.047*i,y,zz-.021),.01,.016,'bolt','z',6)
  b.cyl((u,y,.5*(z+to)),rail,to-z,'silver','z',14)
  for zz in [z+.048,to-.048]:b.cyl((u,y,zz),rail*1.306,.055,'inox','z',14)
 u=x+w*.357
 b.pipe([(u,y,z+.039),(u+.064,y,z+.089),(u+.071,y,to-.038),(u+.084,y,to+.013)],.011,'cable',8,.033)
def board(x,y,z,w,h,front,back=None,top=None,cover='blackmail',depth=.172,power=.672,glass=True,rot=0,tag='案内表示'):
 # Construct as a shop item. Local front normal is -Y. Back is correctly oriented +Y.
 b=Shape(tag+' '+front)
 d=depth*.5
 b.box((0,0,0),(w-.014,depth-.029,h-.013),'mild',.013)
 b.frame(Z,(w,h),depth,.019,.024,cover,'y',4)
 b.box((0,0,h*.5),(.98*w,depth,.022),cover,.003)
 for f in [-1,1]:
  tex=front if f<0 or not back else back
  b.frame((0,f*(d-.004),0),(w-.047,h-.046),.017,.003,.007,'alu','y',3)
  b.plate((0,f*(d-.0091),0),(w-.056,h-.055),ink(tex,rad=power,r=.331),'-y' if f<0 else 'y')
  if glass:b.slab((0,f*(d-.0036),0),(w-.057,h-.058),.0048,.003,'pane','y',n=3)
  for u in [-1,1]:
   for k in [-1,1]:
    latch(b,((w*.5-.013)*u,f*(d+.001),(h*.5-.016)*k),'y',f,.006)
   for j in [-1,1]:latch(b,(f*(w*.5+.001),j*(d-.03),u*(h*.5-.061)),'x',f,.0071)
  # Drip slit and service hatch underneath
  b.box((w*.208*f,0,-h*.5-.004),(.339,.103,.015),cover,.004)
  for i in range(19):
   b.slab((w*.208*f+(i-9)*.015,0,-h*.5-.012),(.006,.057),.003,.0029,'void','z',2)
 if top:suspension(b,0,0,h/2,top-z,w)
 return b.finish((x,y,z),rot)
def panel(b,p,wh,file,f=1,depth=.05,frame='satin',power=0,glass=False,clips=False,plain=False):
 # Back of framed work sits on the supporting wall at p. Normal f*X.
 x,y,z=p;w,h=wh
 lip=.017 if min(w,h)>.65 else .011 if min(w,h)>.38 else .006
 X=lambda a:x+f*a
 b.box((X(depth/2-.003),y,z),(depth-.007,w-.009,h-.009),'扉炭',.0025)
 b.frame((X(depth*.5),y,z),(w,h),depth,.006,lip,frame,'x',3)
 b.plate((X(depth-.0046 if glass else depth-.0022),y,z),(w-2*lip+.0007,h-2*lip+.0007),ink(file,power,.407 if plain else .334),'x' if f>0 else '-x')
 if glass:b.slab((X(depth-.002),y,z),(w-2*lip+.001,h-2*lip+.001),.0033,.003,'pane',n=3)
 if clips:
  for g in [-1,1]:
   for s in [-1,1]:
    b.box((X(depth+.0006),y+g*(w*.5-.038),z+s*(h*.5-.006)),(.004,.041,.014),'silver',.0009)
    latch(b,(X(depth+.002),y+g*(w*.5-.037),z+s*(h*.5-.006)),'x',f,.0046)
def clock(p,width=.522,rail=4.241,rot=0,theme='A',tshift=0.):
 """Japanese platform clock, separate dial, raised index marks and stepped seconds."""
 x,y,z=p;w=width;h=w*1.016;d=.173
 b=Shape('両面子時計 '+theme);m='blackmail' if theme=='A' else 'mild'
 b.box(Z,(w-.01,d-.025,h-.011),'blackmail',.018)
 b.frame(Z,(w,h),d,.038,.028,m,'y',7)
 for sy in [-1,1]:
  d0=sy*d*.5;ny='y' if sy==1 else '-y'
  b.frame((0,d0,0),(w-.043,h-.043),.011,.023,.012,'alu','y',6)
  b.slab((0,d0-sy*.01,0),(w-.052,h-.052),.003,.02,lit('cce6b2' if theme=='A' else 'e4e4d8',1.016 if theme=='A' else .385),'y')
  b.slab((0,d0+sy*.0022,0),(w-.056,h-.056),.0034,.026,'pane','y')
  for i in range(60):
   t=i*T/60.;big=i%5==0
   r=.365*w if big else .383*w
   u,v=w*(.019 if big else .006),w*(.079 if big else .038)
   b.box((r*sin(t),d0-sy*.0073,r*cos(t)),(u,.0008,v),'blackmail',.00026,r=(0,t,0))
  b.cyl((0,d0-sy*.004,0),w*.025,.011,m,'y',16)
  for sign in [-1,1]:
   for j in [-1,1]:
    latch(b,(sign*(w/2-.019),d0+sy*.002,j*(h/2-.028)),'y',sy,.005)
 if rail and rail-z>h*.5:
  b.cyl((0,0,.5*(rail-z+h*.5)),.032,rail-z-h*.5,'satin','z',18)
  for v in [h*.5+.013,rail-z-.015]:
   b.cyl((0,0,v),.072,.031,'mild','z',17)
   b.cyl((0,0,v),.055,.045,'satin','z',17)
 body=b.finish(p,rot)
 for sy in [-1,1]:
  d0=sy*d*.5
  for i,(label,r,W,ratio) in enumerate([('時針',.253,.022,43200),('分針',.361,.016,3600),('秒針',.396,.0051,60)]):
   a=Shape(label)
   a.profile(Z,[(u*w,v*w) for u,v in [(-W,-.067),(-.63*W,r*.934),(0,r),(.63*W,r*.934),(W,-.067)]],.00086,'blackpaint' if i<2 else 'red','y')
   a.cyl((0,sy*.0006,0),w*(.025-i*.005),.0011,'brass' if i==2 else 'black','y',14)
   hand=a.finish((0,d0+sy*(-.006+i*.0018),0),parent=body)
   # At the station's first close-up, the train is arriving for 05.18.
   start=5*3600+16*60+14+tshift
   secs=range(-3,216)
   if i!=2:
    localkey(hand,'rotation_euler',[-3.,216.],lambda q:-sy*(q+start)*T/ratio,1)
   else:
    seq=[((j+dt)*24+1,-sy*(j+start+offset)*T/60) for j in secs for dt,offset in [(0,-1.),(.04,-.181),(.079,.032),(.127,0.)]]
    animate(hand,'rotation_euler',seq,1)
 return body
def diode():
 # One fixed display lens. The message changes electronically, without sliding geometry.
 g=Graph('列車接近・日英','222328')
 tex=[]
 for i in range(4):
  tex.append(g.image(PRINT/('A_matrix%d.png'%i),g.uv('UV'),x=-1435,y=(i-2)*435,wrap='EXTEND').outputs[0])
 def switch(msg,events):
  n=g.node('Value',-1045,len(events)*33-50,msg)
  for t,v in events:
   n.outputs[0].default_value=v;n.outputs[0].keyframe_insert(data_path='default_value',frame=t*24+1)
  return n.outputs[0]
 english=switch('英語',[(0,0),(80.936,1),(83.55,0),(87.642,1),(90.864,0),(97.66,1),(103.21,0)])
 alert=switch('接近',[(0,0),(82.67,1),(94.45,0)])
 linear(g.tree,True)
 c1=g.colors(tex[0],tex[1],english,x=-771,y=157)
 c2=g.colors(tex[2],tex[3],english,x=-771,y=-143)
 col=g.colors(c1,c2,alert,x=-443,y=127)
 return g.surface(col,.32,.062,rad=2.048)
def matrix():
 # Suspended over platform 2. Rear casing and bottom ventilation are in the reverse view.
 x,y,z=-5.56,49.,3.64
 w=2.493;h=.673;d=.36
 b=Shape('蔵前 電光行先・接近')
 b.box((0,.015,0),(w-.026,d-.029,h-.015),'blackmail',.013)
 b.frame(Z,(w,h),d,.018,.021,'mild','y')
 b.box((0,0,h*.5), (w+.007,d+.001,.009),'inox',.0032)
 b.box((0,-.158,-.055),(2.43,.062,.489),'black',.0056)
 b.frame((0,-.191,-.07),(2.402,.433),.019,.015,.026,'blackpaint','y',6)
 b.plate((0,-.1908,-.07),(2.363,.381),diode(),'-y')
 b.slab((0,-.197,-.07),(2.36,.384),.007,.006,'window','y')
 b.box((0,-.167,.224),(2.433,.078,.164),'alu',.0062)
 b.frame((0,-.204,.222),(2.433,.168),.014,.009,.009,'blackmail','y')
 b.plate((0,-.207,.223),(2.416,.153),ink('A_dir2',.577),'-y')
 b.slab((0,-.212,.223),(2.418,.156),.004,.007,'pane','y')
 for s in [-1,1]:
  u=s*(w*.5-.018)
  for v in [-.261,-.154,.012,.17,.281]:latch(b,(u,-.186,v),'y',-1,.007)
  b.box((s*1.051,-.006,-h*.5-.003),(.267,.249,.016),'blackmail',.002)
  for yy in (-.121,.121):
   for zz in [-.228,.0,.238]:latch(b,(s*w/2,yy,zz),'x',s,.007)
 for n in range(105):
  u=(n-52)*.021
  for v in [-.067,.062]:
   b.slab((u,v,-h*.5-.0092),(.0076,.093),.006,.0036,'void','z',3)
 for j in range(4):
  b.cyl((1.06+j*.037,-.192,-.302),.0058,.009,'greenled' if j==0 else 'lens','y',9)
 b.frame((0,.177,0),(2.37,.491),.019,.026,.021,'mild','y')
 b.plate((0,.19,.007),(2.314,.441),ink('A_name2',.281),'y')
 suspension(b,0,0,.34,4.243-z,w,.032)
 # Clock support bracket and the conduit between the cases.
 b.box((1.332,.0,.093),(.306,.135,.157),'mild',.007)
 b.pipe([(1.169,-.021,.264),(1.34,-.024,.267),(1.402,-.058,.22),(1.409,-.089,.134)],.012,'cable',7,.037)
 b.finish((x,y,z))
 clock((-4.044,48.883,3.635),.495,None)
def speaker(p,ang=0,tilt=.279,hook=.414,grey=False):
 # Speaker baffle with a wire grille and saddle bracket. Default axis toward -Y.
 x,y,z=p;ax=Matrix.Rotation(ang,3,'Z')@Matrix.Rotation(tilt,3,'X')
 mat='greybox' if grey else 'ivory'
 b=Shape('構内放送 スピーカー')
 b.box((0,.028,0),(.31,.234,.214),mat,.023)
 b.box((0,-.087,0),(.322,.031,.224),'mild',.009)
 b.frame((0,-.109,0),(.331,.233),.048,.022,.018,mat,'y',5)
 b.slab((0,-.114,0),(.292,.197),.003,.006,'void','y')
 for i in range(32):b.cyl((-.139+i*.00896,-.119,0),.00124,.188,'mild','z',5)
 for j in range(23):b.cyl((0,-.122,-.091+j*.00826),.00118,.284,'mild','x',5)
 b.plate((0,.1454,0),(.116,.09),ink('equip'),'y')
 for s in [-1,1]:
  b.cyl((s*.164,.026,0),.032,.046,'mild','x',13)
  b.cyl((s*.189,.026,0),.016,.01,'bolt','x',6)
 b.finish((x,y,z),ax.to_quaternion())
 b=Shape('放送 吊り金具')
 for f in [-1,1]:
  b.box((f*.178,.022,hook*.394),(.009,.051,hook*.788+.054),'gi',.003)
  for s in [-1,1]:b.cyl((.135*f,.023+s*.012,hook*.788),.01,.018,'bolt','z',6)
 b.box((0,.021,hook*.79),(.363,.067,.012),'gi')
 b.cyl((0,.019,hook*.89),.016,hook*.25,'satin')
 b.box((0,.021,hook-.011),(.129,.13,.023),'inox',.004)
 b.pipe([(-.087,.126,.061),(-.061,.187,.038),(.082,.166,hook*.71),(.061,.081,hook-.008)],.008,'wire',8,.068)
 b.finish((x,y,z),ang)
def tv(p,ang=0,drop=.27):
 # Security camera, sun hood, IR window and flexible rear cable.
 b=Shape('防犯カメラ')
 x,y,z=p
 b.box((0,.002,0),(.139,.361,.131),'ivory',.021)
 b.slab((0,-.183,0),(.129,.118),.019,.021,'blackmail','y')
 b.cyl((0,-.191,.0),.043,.022,'gasket','y',18)
 b.cyl((0,-.204,.0),.037,.018,'piano','y',18)
 b.ball((0,-.213,0),(.026,.009,.026),'lensglass',16,8)
 b.cyl((.045,-.198,-.031),.004,.007,'lens','y',9)
 b.box((0,-.032,.077),(.171,.478,.013),'white',.005)
 for f in [-1,1]:
  b.box((f*.081,-.051,.05),(.01,.444,.053),'white',.003)
  b.cyl((f*.073,.029,0),.026,.019,'satin','x',12)
  b.cyl((f*.083,.029,0),.016,.011,'bolt','x',6)
 b.finish(p,(.279,.0,ang))
 b=Shape('監視 支持金物')
 b.cyl((0,.029,drop*.5+.044),.0182,drop-.079,'satin','z',14)
 b.box((0,.029,.099),(.107,.158,.039),'ivory',.007)
 b.ball((0,.029,.123),.036,'mild')
 b.cyl((0,.029,drop-.016),.069,.033,'poly','z',18)
 b.pipe([(0,.164,.01),(.021,.216,.022),(.111,.216,.078),(.097,.084,drop-.013),(.069,.004,drop)],.0084,'blackmail',8,.079)
 b.finish(p,ang)

def bench(count=4,k='M'):
 # Wall-side view of the dark four-place bench at M20, tilted seat pan, cantilever rail and profile feet.
 from saloon import spline
 b=Shape(k+' 待合いベンチ')
 step=.537 if k=='M' else .517
 L=count*step
 metal='blackmail' if k=='M' else 'gi'
 c='青椅子' if k in 'MJ' else '検査' if k=='A' else 'ミトン'
 b.box((.336,0,.322),(.139,L-.132,.094),metal,.0081)
 b.box((.194,0,.327),(.064,L-.161,.051),'mild',.004)
 for j in range(2 if count<=4 else 3):
  y=(-.5+j/(1 if count<=4 else 2))*(L-.512)
  outline=[(.079,.035),(.56,.035),(.558,.063),(.439,.198),(.415,.261),(.415,.319),(.168,.319),(.174,.243),(.151,.157),(.084,.071)]
  b.profile((0,y,0),outline,.094,metal,'y')
  b.slab((.314,y,.019),(.525,.168),.038,.028,'mild','z')
  for s in [-1,1]:
   b.cyl((.319+.209*s,y,.046),.024,.012,'weld','z',14)
   b.cyl((.319+.209*s,y,.056),.017,.015,'bolt','z',6,s=False)
   b.box((.319,y+s*.053,.213),(.147,.011,.049),'mild',.003)
   latch(b,(.286,y+s*.059,.214),'y',s,.009)
 for j in range(count):
  y=(j-(count-1)/2)*step
  rail=[(.541,.391),(.484,.372),(.225,.347),(.159,.349),(.114,.389),(.094,.487),(.028,.775),(.053,.781),(.134,.493),(.157,.419),(.174,.389),(.369,.397),(.54,.42)]
  for f in (-1,1):
   b.profile((0,y+f*.16,0),rail,.039,'扉炭','y')
   b.cyl((.36,y+f*.158,.344),.02,.083,'cast','z',11)
  for back in [False,True]:
   if back:
    path=[(.072,.439),(.113,.425),(.149,.465),(.161,.525),(.132,.645),(.118,.774),(.098,.823),(.052,.831),(.023,.784),(.032,.648)]
    org=(.106,.651)
   else:
    path=[(.112,.404),(.158,.382),(.433,.377),(.523,.381),(.565,.402),(.543,.445),(.472,.455),(.262,.445),(.16,.437)]
    org=(.309,.414)
   u=spline(path,4)
   if signed(u)<0:u=u[::-1]
   grid=[]
   for q,s in [(-1.,.187),(-.98,.093),(-.94,.034),(-.84,.0),(-.5,.0),(0.,.0),(.5,0.),(.84,.0),(.94,.034),(.98,.093),(1,.187)]:
    grid.append([(t+(org[0]-t)*s+(.027*q*q if back else .0),y+q*(step-.039)*.5,z+(org[1]-z)*s+(0 if back else .018*q*q)) for t,z in u])
   b.loft(grid,c,flip=True)
   if back:
    for i in [-1,1]:
     b.pipe([(.063+t,y+i*.222,.468+t*2.188) for t in (0.,.041,.064)],.0066,'black',7)
    for i in (-1,1):
     b.cyl((.035,y+i*.156,.739),.008,.013,'bolt','x',8)
  if k=='M':
   # Lower backplate and a separate slightly mottled blue-grey head rail
   b.box((.072,y,.714),(.076,step-.031,.089),'扉炭',.014,r=(0,-.098,0))
   b.box((.06,y,.774),(.105,step-.046,.113),'blackmail',.031,r=(0,-.134,0))
  if j or k=='M':
   ys=y-step/2
   b.pipe([(.149,ys,.429),(.118,ys,.561),(.128,ys,.679),(.223,ys,.674),(.435,ys,.641),(.449,ys,.617),(.427,ys,.347)],.0155,metal,12,.055)
   b.beam((.148,ys,.69),(.419,ys,.648),(.036,.039),'handle',.008)
 if k=='M':
  ys=L*.5
  b.pipe([(.136,ys,.436),(.121,ys,.679),(.234,ys,.673),(.435,ys,.641),(.449,ys,.617),(.427,ys,.347)],.0161,metal,12,.054)
  b.beam((.148,ys,.69),(.419,ys,.648),(.036,.039),'handle',.008)
 return b
def alarm(p,mount=1,hood=True,top=3.128):
 b=Shape('列車非常停止装置')
 b.box((.057,0,1.361),(.142,.256,.449),'blackmail',.016)
 b.box((.074,0,1.363),(.165,.233,.426),'lemon',.009)
 b.plate((.157,0,1.49),(.218,.111),ink('button'),'x')
 b.box((.149,0,1.235),(.051,.197,.179),'古黄',.014)
 b.cyl((.174,0,1.293),.076,.042,'gasket','x',20)
 b.cyl((.201,0,1.293),.067,.03,'satin','x',20)
 b.cyl((.218,0,1.293),.054,.019,'lens','x',26)
 b.ball((.224,0,1.293),(.022,.049,.049),'red',16,9)
 b.torus((.231,0,1.293),.043,.003,'lens','x',20,6)
 if hood:
  b.pipe([(.143,-.093,1.25),(.251,-.093,1.25),(.264,-.087,1.311),(.264,-.072,1.371),(.264,.086,1.371),(.263,.089,1.278),(.249,.094,1.25),(.142,.094,1.25)],.0069,'satin',9,.044)
 b.plate((.177,0,1.184),(.189,.042),ink('press'),'x')
 b.box((.049,0,1.602),(.146,.261,.038),'古黄',.009)
 for s in [-1,1]:
  for f in [-1,1]:latch(b,(.1572,.103*s,1.356+f*.181),'x',1,.005)
 b.cyl((.056,0,.998),.016,.288,'alu','z',12)
 b.pipe([(.056,0,.891),(.056,0,.797),(-.04,0,.758)],.016,'alu',9,.042)
 b.cyl((.044,0,(top+1.575)*.5),.018,top-1.575,'ivory','z',12)
 for v in (1.751,2.475,top-.062):
  b.box((.028,0,v),(.056,.067,.024),'silver',.003)
  b.cyl((.044,0,v),.022,.031,'alu','z',12)
 panel(b,(.059,0,1.968),(.193,.546),'stop',1,.025,'white')
 return b.finish(p,pi if mount<0 else 0)
def fire(p,mount):
 b=Shape('消火器 格納箱')
 b.box((.108,0,.431),(.232,.379,.853),'red',.015)
 b.box((.22,0,.439),(.02,.352,.796),'扉炭',.005)
 b.box((.23,0,.441),(.018,.339,.784),'red',.0055)
 b.plate((.2396,0,.677),(.264,.091),ink('fire'),'x')
 b.plate((.2396,0,.368),(.134,.289),ink('fire_v'),'x')
 b.box((.239,-.128,.459),(.014,.062,.169),'mild',.006)
 b.pipe([(.248,-.128,.399),(.276,-.128,.419),(.276,-.128,.524),(.248,-.128,.538)],.0082,'silver',9,.011)
 for s in [-1,1]:
  b.cyl((.22,.176,.441+s*.263),.012,.083,'satin','z',12)
 return b.finish(p,pi if mount<0 else 0)

