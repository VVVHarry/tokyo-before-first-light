"""Kuramae, A4. The street-side standpipe and individually hung station lightbox
lead to the stairs. The drop below the footpath is open all the way to the first turn.
X runs along Edo-dori. Interior +Y, threshold 0. Neighbouring stationery shop to the right.
"""
from form import *
from finishes import *
from ironwork import *
from deck import knurl,service_grill
from stationworks import luminaire,latch
from terrace import mosaic,stucco,house_window,entry,fanbox
from roadhardware import loops,sakura,grate,roadpaint,curb
import parked,canopy,skyline,utility
palette.update({
 '蔵前磁器':('d0cec3',.254,.034,.092,'ceramic'),
 '蔵前磁器甲':('c6c6be',.271,.03,.112,'ceramic'),
 '蔵前磁器乙':('dad6cc',.233,.026,.093,'ceramic'),
 '黄磁':('c9c6b8',.302,.016,.076,'ceramic'),
 '蔵前練り目地':('716b5e',.641,.027,.0,'stone'),
 '蔵前雨戸':('7e7b72',.347,.29,.059,'paint'),
 '蔵前枠':('454543',.341,.734,.048,'steel'),
 '配管':('9a9a92',.394,.719,.046,'zinc'),
 '消火箱':('ad4536',.336,.135,.097,'paint'),
 '消火金具':('a68759',.419,.698,.063,'steel'),
 '花崗岩':('838078',.44,.017,.094,'stone'),
 '蔵前笠木':('bab4a6',.432,.261,.086,'paint'),
 '高輝度黄':('e5b128',.339,.127,.15,'rubber'),
 '亜麻色':('aea093',.369,.147,.071,'zinc'),
 '片磨き':('afafb1',.171,.879,.12,'polish'),
 '空幕':('147797',.458,.037,.086,'cloth'),
 'ブルーシート':('1574a0',.331,.017,.127,'vinyl'),
 '洗い':('766d5f',.492,.103,.031,'cast'),
 '黒支柱':('36332e',.317,.571,.134,'steel'),
 'ランプ座':('e2ded4',.367,.173,.026,'enamel'),
 '赤茶':('9c3828',.451,.071,.068,'paint')
})
edge=1.432
@lru_cache(None)
def granite(base='bdb6a5',dark=False):
 g=Graph('水磨き・御影 '+base,base)
 p=g.uv()
 a=g.noise(p,355.62,1.737,.674,y=-127,x=-1390)
 b=g.noise(p,97.4,3.819,.694,y=147,x=-1177)
 pepper=ramp(g,addval(g,prod(g,a,.433,-713,46),prod(g,b,.567,-751,268),-497,177),.592,.696,.03,.941,-331,69)
 mist=g.noise(g.scale(p,(2.361,2.636,.283)) if not dark else p,3.456,3.956,.716,x=-1277,y=588)
 col=g.colors(rgb(base),colorprod(base,.469 if dark else .653),mist,x=-817,y=582)
 col=g.colors(col,rgb('25221e'),pepper,x=-416,y=662)
 col=g.colors(col,rgb('dcd9cd'),ramp(g,a,.334,.182,0.,.497,-452,-218),x=-135,y=491)
 rough=ramp(g,mist,.286,.834,.218 if dark else .359,.441 if dark else .523,-217,-271)
 return g.surface(col,rough,.012,.07,g.bump(b,.339,.000418))
def face(b,p,wh,mat,body='蔵前枠',depth=.039,side='-y',rim=.014,film=False):
 # Position is the wall plane. Return, seal, artwork and optional protective glass.
 x,y,z=p;axisname=side[-1];s=-1 if side[0]=='-' else 1
 w,h=wh
 u,v,t=axis(p,axisname)
 P=lambda d:unaxis(u,v,t+s*d,axisname)
 b.box(P(depth*.47),(depth,w,h) if axisname=='x' else (w,depth,h),body,.004)
 b.frame(P(depth+.004),(w,h),.016,.006,rim,body,axisname,3)
 b.plate(P(depth+.001),(w-rim*1.735,h-rim*1.735),ink(mat) if isinstance(mat,str) else mat,side)
 if film:b.slab(P(depth+.006),(w-2*rim,h-2*rim),.0054,.001,'pane',axisname,3)
def pier_front(b,lo,hi,y,z0,z1,run=.103,step=.052,stagger=True,near=0):
 R=random.Random(int((lo+17.39)*31123))
 stock=['蔵前磁器']*13+['蔵前磁器甲']*3+['蔵前磁器乙','黄磁']
 b.box(((lo+hi)*.5,y+.044,(z0+z1)*.5),(hi-lo,.099,z1-z0),'蔵前練り目地')
 count=round((z1-z0)/step)
 dh=(z1-z0)/count
 for j in range(count):
  zz=z0+(j+.5)*dh
  a=lo-((j%2)*.5*run if stagger else 0)
  k=0
  while a<hi:
   s=max(lo,a);e=min(hi,a+run)
   if e-s>.007:
    mat=R.choice(stock)
    b.box(((e+s)*.5,y-.009+R.uniform(-.00043,.00061),zz),(e-s-.0038,.013,dh-.0037),mat,.001 if not near else .00127)
   a+=run;k+=1
def spigot():
 b=Shape('送水口・連結送水管・消火栓')
 x=-1.914;y=-.461
 mat=rubbed('送水口 防錆','ae3b30','874429','run',.303,.706)
 b.slab((x,y,.941),(.731,1.779),.071,.021,'蔵前枠','y')
 b.box((x,y-.037,.93),(.709,.027,1.757),'satin',.009)
 for dx in [-.317,.317]:
  for z in [.128,.558,1.191,1.759]:latch(b,(x+dx,y-.055,z),'y',-1,.008)
 for j,z in enumerate([.412,.97]):
  b.box((x,y-.058,z+.239),(.527,.019,.175),mat,.004)
  b.plate((x,y-.071,z+.241),(.507,.161),ink('inlet%d'%j),'-y')
  for f in [-1,1]:
   X=x+.143*f
   b.cyl((X,y-.09,z),.128,.099,'weld','y',21)
   b.lathe((X,y-.054,z),[(.054,-.209),(.077,-.204),(.095,-.193),(.102,-.171),(.095,-.122),(.086,-.081),(.106,-.061),(.114,-.039),(.096,-.016)],'消火金具','y',22)
   b.cyl((X,y-.232,z),.079,.086,'古真鍮','y',16,.088)
   b.cyl((X,y-.274,z),.063,.016,'worn','y',17)
   b.box((X,y-.291,z),(.061,.027,.031),'brass',.005)
   for k in [-1,1]:
    b.box((X+k*.085,y-.191,z+.014),(.043,.053,.084),'古真鍮',.005)
   for k in range(6):
    t=k*T/6
    b.cyl((X+.101*cos(t),y-.14,z+.101*sin(t)),.011,.039,'bolt','y',6)
   # Link chains hang from eye bolts on the coupling cap.
   w=.024
   for k in range(20):
    t=k/19;pos=(X+f*(.019-.066*t),y-.272+.124*t,z-.042-.153*sin(t*pi)**.857)
    b.torus(pos,.0083,.0021,'worn','x' if k%2 else 'y',9,4)
   if j==1:b.cyl((X,y-.122,z+.264),.026,.128,'polish','y',12)
 b.box((x,y-.113,1.586),(.574,.147,.533),mat,.019)
 b.frame((x,y-.189,1.586),(.556,.528),.018,.013,.019,'消火箱','y',3)
 b.plate((x,y-.196,1.591),(.519,.479),ink('supply',factor=.824),'-y')
 b.box((x+.179,y-.208,1.653),(.112,.066,.103),'worn',.009)
 b.cyl((x+.178,y-.252,1.648),.038,.047,'red','y',16)
 for j in (-1,1):b.cyl((x-.276,y-.181,1.596+j*.117),.013,.104,'satin','z',9)
 b.box((x,y-.047,.183),(.272,.007,.037),'worn')
 b.finish()
def token():
 b=Shape('蔵前 駅名灯・引込口')
 steel=rubbed('案内枠・アルマイト','62615a','54483e','run',.279,.418)
 w=2.966;h=.482;z=2.617
 for f in (-1,1):
  x=f*.864
  b.box((x,-.194,3.049),(.083,.073,.514),'溝',.005)
  b.box((x,-.193,3.218),(.154,.162,.027),'worn',.003)
  studs(b,(x,-.193,3.198),2,2,(.116,.118),.008,'bolt','z')
 b.box((-.016,-.163,z),(w+.017,.203,h+.027),'蔵前枠',.009)
 b.frame((-.016,-.263,z),(w,h),.064,.009,.016,steel,'y',3)
 b.frame((-.016,-.285,z),(w-.032,h-.031),.012,.003,.006,'gasket','y',2)
 b.plate((-.016,-.2745,z),(w-.042,h-.035),ink('A_entry',1.846,.281),'-y')
 b.slab((-.016,-.283,z),(w-.041,h-.038),.0048,.006,'pane','y',3)
 for u in [-1,1]:
  for i in range(8):latch(b,(-1.383+.393*i,-.297,z+.232*u),'y',-1,.0047)
 b.box((-.016,-.137,2.938),(w+.003,.143,.198),'暗鋼')
 b.box((.0,-.131,z-.265),(w-.117,.108,.043),'蔵前枠',.006)
 b.box((.0,-.135,z-.286),(w-.194,.058,.013),'tube',.003)
 for u in [-1,1]:b.cyl((1.421*u,-.134,z-.118),.018,.105,'satin','z',9)
 luminaire('A4　駅名灯',(-.013,-.154,z-.309),1.761,(w-.198,.068),(.942,.971,1.))
 luminaire('A4　拡散面',(-.016,-.311,z),1.741,(2.86,.37),(.94,.966,1.),(0,-1,0),120)
 # Cantilever blade lightbox and the rain-safe external junction.
 for h0 in [3.576,4.413]:
  girder(b,(2.793,-.014,h0),(2.793,-.866,h0),(.069,.063),'鋼灰',.008)
  b.box((2.793,-.038,h0),(.147,.103,.271),'worn',.007)
  for u in [-1,1]:b.cyl((2.793,-.095,h0+u*.094),.014,.028,'bolt','y',6)
 b.slab((2.793,-.941,4.004),(.961,1.255),.192,.027,'gi','x')
 for f in [-1,1]:
  face(b,(2.795+.089*f,-.939,4.003),(.937,1.236),ink('A_flag',1.016,.327),'satin',.047,'x' if f>0 else '-x',.027,True)
 b.pipe([(2.777,-.151,4.249),(2.809,-.276,3.571),(2.593,-.393,3.349),(2.327,-.403,3.292),(2.081,-.233,3.308),(1.732,-.144,3.398)],.023,'wire',8,.211)
 b.finish()
def lobby():
 b=Shape('入口・御影石・内壁')
 granite01=granite()
 tile=mosaic('entry_drop','f9fafb',1.77,.386)
 # West reveal. The mains are accessed from the street without closing the stairs.
 b.box((-1.915,.127,1.556),(.947,.992,3.31),granite01,.009)
 pier_front(b,-2.347,-1.462,-.423,.014,2.937,.139,.069,True,1)
 b.box((-1.452,.027,1.531),(.032,.916,2.951),tile)
 b.box((-1.912,-.391,3.052),(.877,.139,.232),'暗鋼')
 b.box((-1.924,-.442,2.956),(.891,.084,.051),'溝',.002)
 # The perpendicular, lit lining is continuous with the stairs.
 b.box((1.674,.248,1.57),(.479,.753,3.284),granite01,.006)
 b.box((1.829,-.148,1.551),(.303,.199,3.177),granite01,.007)
 b.box((1.544,-.164,1.551),(.271,.167,3.172),granite01,.003)
 face(b,(1.682,-.249,2.056),(.384,.285),'A_entrypost','蔵前枠',.017,'-y',.005,True)
 face(b,(1.679,-.249,1.723),(.372,.358),'edonote0','satin',.016,'-y',.006,True)
 face(b,(1.64,-.249,1.394),(.328,.209),'edo_info','satin',.018,'-y',.007)
 face(b,(1.693,-.249,1.099),(.348,.356),'edonote1','古鉛',.01,'-y',.007)
 b.box((1.934,-.293,1.546),(.211,.166,.412),'蔵前枠',.008)
 b.frame((1.932,-.378,1.546),(.206,.403),.013,.005,.009,'幅木','y')
 b.box((1.932,-.376,1.546),(.187,.012,.378),'機械灰',.003)
 b.cyl((1.831,-.391,1.484),.011,.016,'bolt','y',6)
 b.pipe([(1.955,-.301,1.657),(1.962,-.307,2.246),(1.956,-.303,2.514),(1.933,-.208,3.054),(1.934,-.172,3.247)],.014,'配管',9,.054)
 for z in [1.928,2.337,2.749]:
  b.box((1.953,-.281,z),(.069,.051,.026),'satin')
  b.cyl((1.95,-.299,z),.021,.024,'worn','z',9)
 # Protective steel stop at the bottom of the reveal.
 b.box((1.47,-.272,.372),(.106,.053,.739),'inox',.006)
 b.box((1.43,-.278,.372),(.018,.029,.741),'silver',.004)
 b.cyl((1.446,-.194,.291),.033,.586,'ポール' if 'ポール' in palette else 'gi','z',14)
 b.box((2.037,-.163,1.594),(.26,.351,3.223),granite01,.006)
 face(b,(2.069,-.339,1.871),(.193,.086),'edo','gi',.013,'-y',.004)
 # Upper steel lintel and the back of the blade sign.
 b.box((.34,.021,3.334),(7.76,.796,.323),granite('a9a08f'),.009)
 b.box((.33,-.039,3.116),(7.731,.577,.173),'蔵前枠')
 for i in range(8):b.box((-3.011+i*.936,-.317,3.076),(.92,.031,.126),'暗鋼')
 b.box((.017,.348,3.226),(3.667,1.097,.291),'brushed')
 for g in [-1,1]:
  x=g*(edge+.138)
  b.box((x,3.364,.147),(.271,5.711,6.213),tile)
 b.finish()
def stairs():
 b=Shape('蔵前 降り口・ノンスリップ・腰壁')
 lo=.197;stride=.299;drop=.158;n=15;end=lo+n*stride
 mat=granite('716b61',True);surface=granite('938d81',True);polish='片磨き'
 # First flight aligned to a 0.90 x 0.30 m warning strip.
 for j in range(n):
  v=lo+j*stride;z=-drop*(j+1)
  b.box((0.,v+.5*stride,z-.124),(2*edge+.007,stride+.005,.238),mat,.002)
  b.box((0,v+.5*stride,z-.019),(edge*2-.007,stride-.009,.037),surface,.003)
  b.box((0,v+.016,z-.011),(2*edge-.041,.053,.033),'蔵前枠',.002)
  b.box((0,v+.076,z+.001),(2*edge-.069,.072,.004),'slip')
  for k in range(3):b.box((0,v+.056+k*.019,z+.003),(2*edge-.073,.007,.003),'alu')
  for g in (-1,1):
   x=g*(edge-.033)
   b.box((x,v+stride*.5,z+.083),(.052,stride+.026,.202),mat)
   b.box((x,v-.049,z+.096),(.041,.089,.184),'蔵前枠')
  if j in [1,6,11]:
   for g in (-1,1):b.plate((g*.773,v+.197,z+.003),(.193,.143),ink('edopath'+str(int(g>0))),'z')
 # Landing and return. Division wall starts beyond the top jamb, allowing a left turn.
 z=-n*drop
 b.box((-1.713,end+1.171,z-.119),(6.321,2.386,.236),mat)
 b.box((-1.648,end+2.401,-1.981),(6.575,.313,8.381),mosaic('entry_drop','ffffff',1.77,.31))
 b.box((-4.892,end-1.477,-2.186),(.179,7.762,8.171),mosaic('entry_drop','f1eee3',1.77,.347))
 for j in range(16):
  v=end-(j+.5)*stride;h=z-drop*(j+1)
  b.box((-3.311,v,h-.118),(2.991,stride+.011,.228),mat,.003)
  b.box((-3.318,v+.111,h-.012),(2.971,.069,.037),'slip')
  b.box((-3.311,v+.069,h+.001),(2.976,.01,.007),'satin')
 b.box((-3.312,-.733,z-2.602),(3.139,1.654,.155),'floor')
 b.box((-3.312,-1.544,z-1.913),(3.139,.198,3.187),'var' if 'var' in palette else 'wall')
 b.add(knurl('A','bar',6),(-2.462,end+1.223,z),-pi/2)
 b.add(knurl('A','stud',5),(-3.876,end+.992,z),-pi/2)
 # Join returns of the tubular handrail and a pair of clamp brackets into each side wall.
 for g in (-1,1):
  for k,h in enumerate([.663,.904]):
   x=g*(edge-.101)
   a=[(g*(edge-.014),-.072,h), (x,-.083,h),(x,lo-.096,h),(x,lo+.15,h-.061),(x,end-.151,z+h+.071),(x,end+.031,z+h),(x,end+.406,z+h),(g*(edge-.018),end+.407,z+h)]
   b.pipe(a,.0195 if k else .018,polish,13,.112)
   for j in [0,3,6,9,12,15]:
    v=lo+j*stride;zz=h-j*drop-.04
    b.cyl((g*(edge-.006),v,zz-.079),.046,.051,'蔵前枠','x',16)
    b.cyl((g*(edge-.03),v,zz-.079),.034,.017,'inox','x',13)
    b.pipe([(g*(edge-.018),v,zz-.079),(x,v,zz-.077),(x,v,zz+.034)],.012,'蔵前枠',7,.041)
  # Handrails on the second flight are continuous down to the landing.
  for h in [.709,.933]:
   x=(-3.314+1.414*g)
   b.pipe([(x,end+.118,z+h),(x,end-.009,z+h),(x,end-16*stride,z-16*drop+h),(x,-.417,z-16*drop+h)],.02,polish,9,.096)
 # Parallel seam across the ceiling, an underside clear of the handrail.
 bottom=2.608
 slope=-atan2(drop,stride);c=cos(slope)
 for j in range(13):
  v=lo+(j+.5)*n*stride/13
  z1=bottom-(v-lo)*drop/stride
  b.box((0,v,z1+.078),(edge*2+.064,n*stride/13./c-.004,.166),'天井',.002,r=(slope,0,0))
 b.box((0.,-.013,bottom+.084),(edge*2,.463,.167),'天井',.004)
 for g in [-1,1]:
  for j in range(2):
   v=lo+(.267+j*.497)*n*stride
   x=(edge-.096)*g;z1=bottom-(v-lo)*drop/stride-.093
   b.box((x,v,z1),(.173,2.453,.159),'蔵前枠',.009,r=(slope,0,0))
   axisdir=V((0,c,sin(slope)))
   pos=V((x-.018*g,v,z1-.073))
   b.rod(pos-axisdir*1.17,pos+axisdir*1.17,.043,'cold',11)
   for sign in [-1,1]:
    b.rod(pos+axisdir*(sign*1.138),pos+axisdir*(sign*1.211),.052,'ランプ座',11)
   q=luminaire('階段照明・A4',pos+V((-.068*g,-.039,-.068)),6.637,(.097,2.31),(.922,.956,1.),(-.273*g,-.367,-1.),144)
 for i,(v,z1,ww,hh,notice) in enumerate([(.881,1.641,.41,.487,'edonote1'),(1.412,1.642,.59,.416,'edo_info'),(2.565,1.012,.356,.416,'edonote2')]):
  face(b,(edge+.002,v,z1),(ww,hh),notice,'alu',.013,'-x',.007,False)
 b.plate((edge-.013,1.417,.769),(1.076,.218),ink('edo_side1',r=.581,alpha=True),'-x')
 b.box((-1.611,end+1.248,.398),(6.314,2.516,.261),'天井')
 b.box((-1.711,end+1.713,.253),(2.417,.163,.067),'tube')
 luminaire('階下照明・A4',(-1.711,end+1.716,.192),6.277,(2.317,.151))
 b.finish()

def threshold():
 b=Shape('歩道に接する検知帯')
 b.box((0,-.687,-.118),(6.554,1.773,.232),granite('8f897d',True))
 for i in range(6):
  for j in range(5):
   x=(i-2.5)*.476;y=-.013-j*.315
   b.box((x,y,-.024),(.472,.311,.048),granite('8a877e',True),.0017)
 b.add(knurl('A','stud',9),(-1.35,-.004,.001),-pi/2)
 b.add(knurl('A','stud',5),(-.442,-1.921,.002),0)
 b.add(knurl('A','bar',5),(-.742,-1.921,.002),0)
 for u in [-1,1]:
  b.slab((u*.813,-.425,.001),(.362,.385),.004,.009,'蔵前枠','z')
  b.plate((u*.813,-.425,.004),(.31,.361),ink('edopath'+str(int(u>0))),'z')
 b.plate((.203,-.447,.006),(.496,.449),ink('edofoot'),'z')
 b.box((0,-1.438,.0),(6.31,.041,.014),'satin',.001)
 for u in [-1,1]:
  b.box((1.442*u,-.612,-.023),(.173,1.503,.044),granite())
 b.box((0,-3.174,-.118),(90.,3.537,.183),'wetcon')
 b.box((0,-1.286,-.149),(94.,2.517,.264),'darkcon')
 # Tile fields stop at the reveal. Across the public sidewalk only the curb line is wet.
 g=[granite(k,True) for k in ('9d9388','a09484','939085','898682','969292','9b8c78')]
 rng=random.Random(763)
 for j in range(16):
  y=-.154-j*.3
  for i in range(-37,61):
   x=.192+i*.3
   if j<5 and abs(x)<3.287:continue
   b.box((x,y,-.041),(.297,.298,.078),rng.choice(g)) 
 for j in range(-3,4):b.add(knurl('A','bar',10),(-1.391+3.001*j,-2.087,-.001),-pi/2)
 for x in [-5.036,5.629,11.973]:grate(b,(x,-3.815,-.001),(.596,.734))
 b.finish()
def mercantile():
 # The white goods entrance between transport authority and stationery.
 b=Shape('出入口わき・サービス口')
 wall=granite('a39d91')
 b.box((2.628,.55,1.653),(1.253,.273,3.398),wall)
 b.box((2.66,.317,1.244),(.846,.464,2.465),'蔵前枠',.008)
 b.frame((2.669,.068,1.226),(.873,2.531),.126,.013,.063,'satin','y')
 b.box((2.668,.039,1.209),(.787,.071,2.357),'蔵前雨戸',.009)
 b.slab((2.662,.006,1.371),(.688,1.851),.019,.008,'tread','y')
 b.slab((2.664,-.008,1.372),(.664,1.816),.016,.004,'towergrey','y')
 for i in range(14):
  x=2.356+i*.047
  b.box((x,-.017,1.371),(.003,.004,1.748),'古鉛')
 b.box((2.421,-.041,1.037),(.046,.092,.193),'蔵前枠',.007)
 b.pipe([(2.414,-.03,.968),(2.428,-.134,.994),(2.426,-.144,1.198),(2.416,-.037,1.229)],.011,'inox',8,.042)
 b.box((2.671,.101,2.751),(.988,.209,.444),'蔵前枠')
 for j in range(11):
  b.box((2.671,-.033,2.508+j*.041),(.964,.117,.032),'mild',r=(-.314,0,0))
 b.box((3.426,-.008,1.671),(.539,.679,3.496),wall,.004)
 for j in range(2):
  z=1.754-j*.474
  face(b,(3.442,-.351,z),(.268,.411),ink('poster%02d.jpg'%(9+j)),'alu',.009,'-y',.004,False)
 b.box((3.455,-.396,2.734),(.301,.208,.524),'mild',.017)
 face(b,(3.443,-.504,2.709),(.274,.38),'edonote2','worn',.033,'-y',.009)
 for j in range(3):
  x=3.426-(j+.2)*.064;z=2.471+.027*j
  b.pipe([(x,-.431,z+.213),(x-.042,-.498,z-.047),(x-.132,-.562,z-.119),(x-.271,-.497,z-.046),(x-.288,-.436,z+.204),(x-.277,-.432,z+.627),(x-.143,-.418,z+.774),(x+.157,-.353,z+.858),(x+.223,-.118,z+.959),(x+.621,-.059,z+.977)],.013 if j==0 else .018,'wire',7,.146)
 for z in (2.488,3.076):
  b.box((3.273,-.434,z),(.367,.079,.061),'weld',.004)
  b.cyl((3.115,-.473,z),.013,.028,'bolt','y',6)
 b.pipe([(3.268,-.355,3.34),(3.261,-.475,3.251),(3.433,-.53,3.073),(3.412,-.446,2.894)],.017,'配管',7,.126)
 b.box((2.664,-.047,.013),(1.106,.651,.034),'brushed',.002)
 b.box((2.631,-.394,.026),(1.083,.043,.051),'silver',.004)
 b.finish()
def storefront():
 b=Shape('文具・事務機・印刷　店舗')
 wall=stucco('蔵前 文具店','c2b8aa',.553)
 teal=rubbed('帆布・青の退色','277ba0','455459','run',.415,.461)
 # Recess for two rolled screens fitted below a partly lowered cloth awning.
 x=6.173;w=4.827;depth=8.811
 b.box((x,depth*.5,-.009),(w+.116,depth,.174),'wetcon')
 b.box((x,depth-.09,1.876),(w,.17,3.738),wall)
 b.box((x,depth*.5,3.788),(w,depth,.201),'wall')
 for g in [-1,1]:
  u=x+w*.5*g
  b.box((u,depth*.5,1.919),(.188,depth,3.842),wall)
  b.box((u,.133,1.935),(.141,.69,3.914),granite('bdb19e'),.006)
  b.box((u,-.094,.145),(.166,.257,.289),'蔵前枠',.003)
  a=Shape('シャッター')
  shutters(a,(0,0,.058),w*.5-.123,2.653,'蔵前雨戸' if g<0 else '灰庇',-1,.041,.071,True)
  b.add(a,(x+g*w*.25,.059,0),pi/2)
  # Shelf trays and cabinets inside the closed shop.
  for j in range(7):b.box((u-.452*g,depth*.482,.343+.307*j),(.739,6.523,.041),'戸板')
  b.box((u-.406*g,depth*.81,1.273),(.686,.107,2.54),'古木')
 b.box((x,.126,2.991),(w-.012,.361,.917),'蔵前雨戸',.004)
 b.box((x,-.154,3.189),(w+.137,.208,1.188),'蔵前枠',.014)
 face(b,(x,-.254,3.208),(w+.136,1.132),ink('sho',r=.462),'satin',.054,'-y',.047)
 b.box((x,-.165,.041),(w-.107,.633,.091),'brushed',.007)
 # Blue valance rolls over a drum. Actual semicircular scallops, back face and hem.
 W=w+.017;Y=-1.144;Z0=2.257;pitch=.363
 Y0=-.279
 for q in range(7):
  u=x+W*(q/6.-.5)
  b.pipe([(u,Y0,2.837),(u,Y-.074,Z0+.138),(u,Y-.103,Z0-.133)],.014,'灰庇',7,.069)
  if q in [0,3,6]:b.beam((u,-.177,2.008),(u,Y+.126,Z0+.141),(.028,.029),'gi')
 rows=[]
 for j in range(13):
  f=j/12;row=[]
  for i in range(53):
   u=i/52;t=u*6
   sag=.029*sin(t*pi)**2*sin(f*pi)
   row.append((x+(u-.5)*W,Y0+(Y-.091-Y0)*f,2.893-.489*f-.017*f**4-sag))
  rows.append(row)
 b.patch(rows,teal,inv=True)
 b.patch([[tuple(V(a)-V((0,0,.006))) for a in row] for row in rows],teal)
 b.rod((x-W*.5,Y-.087,Z0+.113),(x+W*.5,Y-.087,Z0+.113),.018,'空幕',9)
 n=14;span=W/n
 for i in range(n):
  u=x+(i+.5-n*.5)*span
  edgepath=[(.5*span*cos(a),-.064+.137*sin(a)) for a in np.linspace(pi,2*pi,14)]
  outline=[(-.5*span,.133)]+edgepath+[(.5*span,.133)]
  b.profile((u,Y-.099,Z0),outline,.012,teal,'y')
  b.pipe([(u+v,Y-.108,Z0+z) for v,z in edgepath],.0046,'ブルーシート',5)
 for g in [-1,1]:
  u=x+W*.5*g
  b.profile((u,0,0),[(Y-.106,2.156),(Y-.098,2.399),(Y0,2.916),(Y0,2.163)],.015,teal,'x')
  b.cyl((u,Y+.424,2.164),.013,.964,'空幕','y',7)
 # The two lines of ink on the side return have their own crease and do not float across the street.
 b.plate((x-W*.5-.01,Y+.422,2.296),(.731,.207),ink('sho_sun',alpha=True),'-x')

 b.finish()
def above():
 b=Shape('江戸通り　外壁・スラブ')
 mineral=oldcon('蔵前・経年付着','b5aa93',.578,2.714)
 fx=granite('b9af9f')
 tile=mosaic('entry_wall','fff9f1',1.761,.51)
 b.box((.012,.213,4.373),(6.921,.844,1.871),mineral)
 # Rain streaks begin at the projecting course. Soffit above is steel, with access hatches.
 b.box((.114,.069,3.521),(6.887,.856,.069),'worn',.004)
 for j in range(5):
  u=-2.579+j*1.291
  b.box((u,-.248,4.369),(1.289,.066,1.591),mineral,.006)
  b.box((u,-.281,3.596),(1.293,.097,.063),'古鉛')
  for v in [-1,1]:b.cyl((u+.586*v,-.288,3.782),.018,.057,'bolt','y',6)
 b.box((3.447,-.202,4.438),(.399,.457,2.048),fx,.003)
 b.box((2.673,-.242,4.65),(.146,.316,2.461),'brushed')
 # The left neighbour turns behind the west firewater pier. Narrow ground window with grille.
 b.box((-2.879,.108,1.733),(1.056,.533,3.531),tile)
 b.box((-4.226,.093,.357),(1.664,.472,.821),tile)
 b.box((-4.226,.093,3.036),(1.664,.471,1.078),tile)
 b.box((-5.261,.101,1.744),(.641,.463,3.56),tile)
 b.box((-2.901,-.114,.239),(1.027,.208,.492),fx,.004)
 b.box((-4.184,.077,1.656),(1.655,.067,1.808),'蔵前枠',.012)
 b.frame((-4.184,.018,1.656),(1.631,1.783),.121,.013,.067,'satin','y')
 b.box((-4.184,-.053,1.649),(1.551,.013,1.677),'smoke')
 for i in range(18):b.box((-4.951+i*.09,-.069,1.689),(.017,.053,1.791),'暗鋼')
 b.box((-3.397,-.101,1.603),(.138,.412,3.314),'幅木')
 b.box((-3.413,-.24,1.586),(.116,.161,3.244),'satin')
 down(b,[(-2.736,-.258,3.197),(-2.672,-.264,3.097),(-2.672,-.291,.371),(-2.743,-.268,.194),(-2.743,-.154,.061)],.037,'配管')
 # Connecting architraves, roof and rear of the block.
 for i in range(4):
  z=4.044+i*3.127
  b.box((.934,5.542,z+.169),(15.731,10.793,.219),'brushed')
  for sx in [-1,1]:b.box((.981+sx*7.797,5.62,z+1.677),(.161,10.806,3.184),tile)
  b.box((.944,10.959,z+1.531),(15.711,.187,3.196),mineral)
  c=Shape('建物・外窓')
  for k in range(6):
   a=k*2.451-6.021
   c.box((.0,a,z+.629),(.264,2.45,1.338),mineral)
   c.box((.0,a,z+2.864),(.275,2.45,.539),mineral)
   c.box((.0,a+1.136,z+1.913),(.287,.179,1.461),tile)
   house_window(c,.0,a-.091,z+1.971,2.273,1.375,-1,'アルミ黒','blinds' if i%2 else 'curtain',.379 if k==2 and i==1 else 0,2,False)
  b.add(c,(1.,.139,.0),pi/2)
 b.box((.934,5.541,16.698),(15.922,11.181,.286),'brushed')
 for k in range(3):fanbox(b,(-2.,3.43+k*1.515,16.853),k,False)
 b.box((1.108,4.213,18.409),(3.661,3.192,3.251),mineral)
 b.box((1.109,4.213,20.092),(3.932,3.365,.246),'gi')
 b.finish()
def shops():
 mercantile();storefront();above()

def return_street():
 b=Shape('道向かい・都道のバス通り')
 # Keep the entire entry and turn clear of ground. The bus lanes are lower than the pedestrian level.
 b.box((0,-16.211,-.397),(215,25.246,.436),'asphalt')
 b.box((0,-31.2,-.261),(214,6.517,.512),'wetcon')
 b.box((0,-46.711,-.296),(214,24.583,.521),'macadam')
 b.box((0,-3.049,-.319),(185.,3.718,.494),'asphalt')
 b.box((0.,-1.068,-.226),(183.,2.521,.399),'wetcon')
 b.box((0.,-4.846,-.136),(163.358,.216,.253),'brushed')
 for x0,x1 in [(-76.,-5.02),(1.687,75.378)]:
  b.box(((x0+x1)*.5,4.817,-.261),(x1-x0,9.362,.482),'form')
 b.box((0.,33.,-.231),(175.,43.019,.389),'form')
 b.box((0,0,-6.818),(259.,227.,.782),'darkcon')
 # Sidewalk rail has a gap around the doorway axis. Streetlamp circuits are off except at the crossing.
 c=Shape('歩道フェンス')
 for a,b0 in [(-26.,-.997),(.931,32.041)]:loops(c,0.,a,-.056,b0,.83,'鉄柵',1.89)
 b.add(c,(0,-4.681,0),pi/2)
 for y in [-5.48,-9.416,-13.134,-20.652,-24.183,-28.467]:
  for x in range(-59,60,11):
   b.box((x,y,-.174),((10.999 if y in [-5.48,-28.467] else 4.24),.126,.007),roadpaint())
 b.box((0,-6.103,-.177),(124.,1.028,.005),chip('3d739a',.373,.01,.06,'asphalt'))
 b.box((.0,-16.762,-.138),(167.,.674,.139),'brushed',.017)
 for j in range(-11,13):
  b.cyl((2.614*j,-16.782,.261),.036,.886,'古黄','z',10)
 for z in [.268,.621]:b.cyl((1.263,-16.782,z),.024,60.136,'古黄','x',10)
 for x in [-23.,-9.557,4.63,16.842,32.984]:
  b.box((x,-4.02,-.038),(1.121,1.127,.211),'古土')
  b.frame((x,-4.02,.019),(1.133,1.123),.082,.042,.093,'brushed','z',2)
  canopy.tree((x,-4.031,.029),8 if x<0 else 18,'street',1.22+.167*sin(x),x/2,abs(x)<10,'E' if abs(x)<10 else '')
  if x!=4.63:canopy.shrubs((x-.419,-4.051,.049),1.121,-pi/2,.486,.311,8)
 for j,x in enumerate([-31.652,-14.436,9.541,27.178]):
  utility.streetlamp(b,(x,-4.369,-.037),6.522,0,j==2,.5*pi,1.831)
 # Closing the two upper side gaps under the slab.
 b.box((-6.253,.871,1.977),(1.413,1.793,4.337),'wall')
 b.box((-4.717,2.677,1.718),(4.502,1.172,3.212),'wall')
 b.box((-5.498,6.726,2.241),(2.817,7.846,4.582),'wall')
 b.finish()
 for j,x in enumerate([-8.09,-7.311,10.266]):parked.park((x,-1.384,-.005),pi/2-.11*j,j)
 # The reflection in glass sees the real opposite block, the trees in front of it and the road.
 for j,(x,w,h) in enumerate([(-49.,16.13,6),(-33.,13.674,10),(-19.162,10.631,7),(-4.652,14.741,6),(11.633,15.009,10),(27.362,12.761,4),(41.821,12.318,8)]):
  skyline.block((x,-33.941,-.016),-pi/2,21+j*3,w,12.877,h,'m' if j%2 else 'o',0,[5,7,1,12,4,11,9][j])
 for j,(x,w,n) in enumerate([(16.284,11.917,7),(-14.456,12.727,9),(-28.671,13.084,6),(29.841,12.628,9),(44.681,12.821,10)]):
  skyline.block((x,1.133,-.061),pi/2,17+j*11,w,11.763,n,'m' if j==1 else 'o',0,[3,11,2,7,0][j])
def build():
 with group('01  蔵前駅　A4'):
  threshold();stairs();lobby();spigot();token()
 with group('02  江戸通り　隣店'):
  shops()
 with group('03  江戸通り　路側帯'):
  return_street()

