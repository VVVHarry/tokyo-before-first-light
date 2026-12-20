"""Independent low-rise buildings, rooftops and fittings. Local entrance is -X.
Rooms, returns, setbacks, openings and wet surfaces exist behind and across the street.
House sizes are chosen per lot. Shared appliances are made as stock, installed individually.
"""
from form import *
from finishes import *
from ironwork import *
from stationworks import luminaire
from westgate import curtain
from planting import pot
tilepath=root/'assets/set'
palette.update({
 'セメント瓦':('52514f',.388,.164,.124,'stone'),
 '瓦鼠':('52575b',.315,.244,.137,'ceramic'),
 '釉黒':('3c3c3a',.237,.192,.259,'ceramic'),
 '屋根青':('485d62',.399,.238,.093,'paint'),
 '青錆':('547572',.461,.356,.061,'paint'),
 '古鉛':('66666a',.431,.533,.046,'zinc'),
 '鳶':('724938',.413,.144,.132,'paint'),
 '焼杉':('332a24',.571,.019,.092,'lining'),
 '格子':('624436',.383,.124,.041,'paint'),
 '古木':('5e4938',.575,.071,.065,'lining'),
 '戸板':('837059',.428,.116,.04,'lining'),
 '雨戸':('70645a',.361,.541,.0,'steel'),
 '室外機':('bfbcb2',.423,.103,.069,'paint'),
 'エアコン':('adb0a1',.381,.152,.077,'paint'),
 'ドレン':('b7aa92',.508,.067,.028,'rubber'),
 '編藁':('948068',.614,.06,.015,'cloth'),
 '簾':('74604a',.637,.01,.0,'cloth'),
 'モルタル':('938979',.539,.011,.018,'stone'),
 '外装黒':('353638',.33,.312,.11,'paint'),
 '外装青':('36515c',.391,.133,.072,'paint'),
 '錆幕':('93442f',.398,.222,.081,'paint'),
 '幕板':('d5d3c4',.294,.153,.039,'enamel'),
 '襖':('c1b893',.614,.021,.014,'cloth'),
 '障子':('cec7ae',.638,.016,.019,'lining'),
 '桜木':('936d54',.514,.05,.041,'lining'),
 'アルミ黒':('35322d',.339,.773,.052,'steel'),
 'アルミ茶':('675142',.328,.671,.052,'steel'),
 'アルミ白':('c6c4bf',.348,.471,.081,'paint'),
 '受皿':('888779',.419,.317,.067,'zinc'),
 '古真鍮':('977c4f',.318,.734,.022,'steel'),
 '外扉':('52463d',.346,.259,.061,'paint'),
 '集合箱':('a6a8a6',.285,.691,.016,'steel'),
 '温水器':('b3b4a8',.374,.211,.026,'paint'),
 '銅管':('754635',.452,.693,.0,'zinc'),
 '白亜':('cbc6b6',.479,.024,.042,'paint')
})
@lru_cache(None)
def mosaic(key,tint='ffffff',size=1.6,run=.346):
 g=Graph('外壁・施釉 '+key+' '+tint,tint)
 pos=g.uv()
 axis=g.scale(pos,(1/size,)*3)
 tex=lambda file,y,data:g.image(tilepath/(key+'_'+file),axis,data,True,y=y).outputs['Color']
 col=tex('fired.jpg',661,False)
 h=tex('height.png',216,True)
 r=tex('rough.png',-164,True)
 grade=g.scale(pos,(2.579,3.778,.3771),-1466,-279)
 a=g.noise(grade,1.63,3.78,.595,x=-1198,y=-663,label='雨筋')
 b=g.noise(pos,.427,2.86,.719,x=-1553,y=-867,label='建物の汚れ')
 c=g.noise(pos,79.114,2.19,.511,x=-1606,y=-1135,label='飛沫')
 fall=ramp(g,addval(g,prod(g,a,.671,-929,-722),prod(g,b,.329,-944,-937),-617,-858),.547,.743,.0,run,x=-302,y=-673)
 col=g.colors(col,rgb(tint),1.,'MULTIPLY',x=-627,y=617)
 col=g.colors(col,(.34,.281,.168,1.),fall,'MULTIPLY',x=-368,y=537)
 r=addval(g,r,prod(g,fall,.097,-334,-341),-141,-281)
 n=g.bump(c,.38,.000126,-519,-1201)
 return g.surface(col,r,.017,.064,g.bump(h,.727,.00487,-93,-687,n))
@lru_cache(None)
def stucco(name,tint='cfbda7',age=.491):
 # Primer, aggregate and a water-soluble mineral deposit. Vertical vectors use metre units.
 g=Graph('吹付仕上げ '+name,tint)
 v=g.uv()
 brush=g.scale(v,(4.642,4.108,.566))
 vert=g.noise(brush,1.,3.61,.71,x=-1138,y=383)
 mottled=g.noise(v,.618,4.71,.689,x=-1102,y=751)
 tex=g.image(PBR/'painted_concrete_Diffuse.jpg',g.scale(v,(.294,)*3),False,True,x=-1001,y=-178)
 grain=g.noise(v,107.4,2.37,.591,x=-1174,y=-545)
 t=addval(g,prod(g,vert,.54,-719,532),prod(g,mottled,.46,-688,877),-438,565)
 streak=ramp(g,t,.539,.758,.0,age,-173,742)
 col=g.colors(colorprod(tint,1.14),tex.outputs[0],.317,'MULTIPLY',x=-473,y=182)
 col=g.colors(col,(.146,.102,.081,1.),streak,'MULTIPLY',x=-73,y=599)
 rough=ramp(g,mottled,.259,.874,.465,.736,-731,-473)
 n=g.bump(grain,.618,.00168)
 return g.surface(col,rough,.019,.0,n)
def house_window(b,x,y,z,w,h,f=-1,m='アルミ茶',dress='cotton',heat=0,split=2,detail=True):
 u=lambda r:x+r*f
 b.frame((x,y,z),(w+.012,h+.016),.149,.0,.052,m)
 # Sliding panes have two separate tracks. Glass and rails do not share a plane.
 w0=(w-.089+.042*(split-1))/split
 for v in [-1,1]:
  b.box((x,y,z+v*(h*.5-.022)),(.203,w+.014,.061),m,.003 if detail else 0.)
  if detail:b.box((u(.105),y,z+v*(h*.5-.047)),(.014,w+.011,.016),'alu',.002)
 for j in range(split):
  df=(1 if j%2 else -1)*.0251
  cx=u(df+.016)
  cy=y+(j-(split-1)*.5)*(w0-.042)
  b.frame((cx,cy,z),(w0,h-.084),.038,.0,.034,m)
  b.box((cx,cy,z),(.0062,w0-.055,h-.137),'storeglass')
  if detail:
   b.frame((cx+f*.007,cy,z),(w0-.064,h-.149),.015,.0,.0087,'gasket')
   b.box((cx+f*.019,cy+(.5*w0-.019)*(-1 if j%2 else 1),z-.033),(.019,.029,.143),m,.003)
  if h>1.875 or (dress in ['sudare','blinds'] and h>1.17):
   b.box((cx,cy,z-.013),(.033,w0-.025,.046),m)
 b.box((u(.099),y,z-h*.5-.02),(.171,w+.065,.044),m,.004)
 if dress in ['curtain','cotton','pink']:
  linen=chip({'curtain':'a6a196','cotton':'c3bda8','pink':'a07465'}[dress],.739,kind='cloth',emit=.028+heat*.63)
  # Window width, folds and opening vary with the occupant. Hem above the sill.
  gather=.143 if dress=='curtain' else .019
  for v in [-1,1]:
   curtain(b,(u(-.151),y+v*w*(.249+.5*gather),z),w*(.499-gather),h-.076,3 if detail else 2,7 if detail else 4,linen)
  b.cyl((u(-.143),y,z+h*.5+.018),.014,w+.158,'alu','y',8)
 elif dress=='blinds':
  for j in range(round(h/.05)):
   b.box((u(-.125),y,z-h*.5+j*.05),(.039,w-.047,.0041),'障子' if not heat else lit('dcc5a0',.426),r=(0,.619*f,0))
  for s in [-1,1]:b.cyl((u(-.131),y+w*.36*s,z),.004,h,'戸板','z',6)
 elif dress=='sudare':
  for i in range(2):
   cy=y+w*(.248 if i else -.248);rise=.064 if i else .0
   b.cyl((u(.191),cy,z+h*.532),.022,w*.492,'格子','y',9)
   b.cyl((u(.236),cy,z-h*.538+rise),.021,w*.492,'古木','y',8)
   for j in range(int((h*1.063-rise)/.026)):
    hh=h*.533-j*.026
    b.box((u(.194+.039*j*.026/h),cy,z+hh),(.016,w*.489,.024),'編藁' if j%3 else '簾')
   for g in [-1,1]:
    b.rod((u(.216),cy+g*.216*w,z+h*.563),(u(.241),cy+g*.216*w,z-h*.552+rise),.004,'蔓',6)
    b.rod((u(.217),cy+g*.216*w,z+h*.525),(x,cy+g*.216*w,z+h*.55),.009,'鉄灰',6)
 elif dress=='shoji':
  b.box((u(-.113),y,z),(.017,w-.011,h-.017),'障子' if not heat else lit('ffe3bc',.873))
  for j in range(10):b.box((u(-.103),y+(j-4.5)*w*.1,z),(.018,.012,h),'戸板')
  for j in range(6):b.box((u(-.103),y,z+(j-2.5)*h/6),(.019,w,.018),'戸板')
 elif dress=='bars':
  for j in range(round(w/.12)):
   q=y+(j+.5)*.12-.5*w
   b.pipe([(x,q,z+h*.52),(u(.24),q,z+h*.454),(u(.24),q,z-h*.494),(x,q,z-h*.547)],.009,'アルミ茶',5,.039)
  for j in [-1,1]:b.rod((u(.23),y-w*.5,z+j*h*.446),(u(.23),y+w*.5,z+j*h*.446),.021,'アルミ茶',7)
def fanbox(b,p,style=0,detailed=True):
 x,y,z=p
 m='室外機' if style%2 else 'エアコン'
 a=Shape('空冷式室外機')
 a.box((0,0,.351),(.33,.839,.589),m,.013)
 for s in [-1,1]:
  a.box((0,s*.31,.032),(.391,.078,.064),'kerb',.006)
  a.box((0,s*.31,.069),(.341,.067,.036),'gi',.006)
  a.box((0,s*.422,.361),(.283,.021,.516),m,.009)
 a.box((.0,0,.653),(.366,.876,.036),m,.006)
 a.cyl((-.17,-.102,.353),.233,.021,'tread','x',21)
 a.cyl((-.19,-.102,.353),.071,.036,'溝','x',13)
 n=23 if detailed else 10
 for j in range(7):
  th=j*T/7.
  a.box((-.187,-.102+.124*cos(th),.353+.124*sin(th)),(.016,.169,.077),'mild',r=(th,.38,.0))
 if detailed:
  for j in range(4):
   a.torus((-.207,-.102,.353),.059+.0526*j,.0047,m,'x',25,5)
  for j in range(12):
   th=j*T/12
   a.rod((-.208,-.102,.353),(-.208,-.102+.236*cos(th),.353+.236*sin(th)),.0033,m,5)
  a.cyl((-.219,-.102,.353),.056,.019,m,'x',18)
 for j in range(n):
  t=(j-(n-1)*.5)*(.453/n)
  w=2*sqrt(.235**2-t**2)
  a.box((-.212,-.102,.353+t),(.009,w,.004 if detailed else .007),m)
 a.box((-.168,.275,.345),(.025,.173,.504),m,.006)
 a.box((-.179,.268,.488),(.014,.124,.064),'外装青')
 a.box((.179,-.051,.35),(.024,.671,.513),'weld')
 if detailed:
  for j in range(18):
   a.box((.191,-.053,.119+.026*j),(.012,.648,.005),'鋼灰' if '鋼灰' in palette else 'alu')
  for j in range(8):
   a.box((-.186,.272,.209+j*.021),(.014,.117,.009),'古灰')
  a.plate((-.188,.262,.492),(.109,.052),ink('equip'),'-x')
 a.box((.067,.447,.314),(.149,.083,.226),'mild',.01)
 for side in [-1,1]:a.cyl((.047,.48,.305+.066*side),.034,.09,'brass','y',8)
 b.add(a,p)
def balcony(b,y,z,w,h=1.084,depth=.926,mat='アルミ黒',glass=False):
 d=depth
 b.box((-.5*d+.019,y,z-.091),(d+.134,w+.146,.183),'brushed',.012)
 b.box((-.5*d+.019,y,z-.019),(d+.121,w+.124,.054),'wetcon',.006)
 b.box((-d-.045,y,z-.061),(.031,w+.187,.211),mat,.006)
 for side in [-1,1]:
  for u in [-.015,-d]:
   b.box((u,y+side*.5*w,z+h*.5),(.071,.061,h+.089),mat,.004)
  b.beam((-.067,y+side*.444*w,z-.648),(-.836*d,y+side*.444*w,z-.189),(.057,.057),mat)
  for H in [.107,h]:b.box((-d*.5,y+side*.5*w,z+H),(d,.041,.045),mat,.003)
  for j in range(1,7):b.box((-d*j/7.,y+side*.5*w,z+h*.5),(.026,.018,h),mat)
 for H in [.094,.943*h,h]:
  b.box((-d,y,z+H),(.057,w+.081,.038),mat,.0035)
 for j in range(1,1+floor(w/1.116)):
  v=y+w*(j/(1+floor(w/1.116))-.5)
  b.box((-d+.012,v,z+h/2),(.081,.066,h),mat,.002)
 if glass:
  for j in range(3):b.box((-d,y+(j-1)*w/3,z+h*.516),(.012,w/3-.043,h*.807),'smoke')
 else:
  for j in range(round(w/.114)):b.box((-d,y+(j+.5)*.114-.5*w,z+h*.5),(.026,.019,h-.03),mat)
 for u in [-1,1]:
  y1=y+.373*w*u
  b.pipe([(-.057,y1,z+1.649),(-.193,y1,z+1.649),(-.54,y1,z+1.837),(-.658,y1,z+1.839)],.014,'gi',8,.051)
  b.box((-.091,y1,z+1.637),(.054,.033,.217),'alu',.003)
 b.cyl((-.58,y,z+1.864),.016,w*.838,'alu','y',11)

def gap_wall(b,x,width,bottom,top,openings,m,d=.146,reveal=None):
 # openings are (centre, width, sill, head, fitting). Jamb/sill/reveal are load-bearing.
 cursor=-width*.5
 def wall(y0,y1,z0,z1,s):
  if y1-y0<.0006 or z1-z0<.0006:return
  b.box((x,.5*(y1+y0),.5*(z1+z0)),(d,y1-y0,z1-z0),s)
 for v,w,lo,hi,dress in sorted(openings):
  assert v-w/2>=cursor-.0001 and v+w/2<=width*.5+.0001 and lo>=bottom-.005 and hi<=top+.006,(v,w,lo,hi,width,cursor,bottom,top)
  wall(cursor,v-.5*w,bottom,top,m)
  wall(v-.5*w,v+.5*w,bottom,lo,m)
  wall(v-.5*w,v+.5*w,hi,top,m)
  if reveal and lo>bottom+.027:wall(v-.5*w,v+.5*w,lo-.061,lo-.007,reveal)
  cursor=v+w/2
 wall(cursor,width*.5,bottom,top,m)
def shiplap(b,x,w,z,z1,gaps,m):
 # Shafts of old nails and water joints only at the door side. Each lap follows
 # the distance between openings and returns around the corner.
 for j in range(round((z1-z)/.273)):
  h=(z1-z)/round((z1-z)/.273)
  t=z+(j+.5)*h
  free=[(-w*.5,w*.5)]
  for v,ww,lo,hi,dress in sorted(gaps):
   if lo>t+.5*h+.002 or hi<t-.5*h-.002:continue
   a,c=free.pop()
   free.extend([(a,v-.5*ww-.023),(v+.5*ww+.023,c)])
  for a,c in free:
   if c-a<.004:continue
   b.box((x-.012,(a+c)*.5,t),(.034,c-a,h-.007),m,.0022)
   b.box((x-.032,(a+c)*.5,t-.5*h+.019),(.012,c-a,.021),m)
   if j%2==0 and c-a>.07:
    for u in (a+.033,c-.033):b.cyl((x-.03,u,t+.16*h),.005,.004,'bolt','x',7)
def overdoor(b,p,w,m,depth=.48):
 x,y,z=p
 b.box((x-depth*.5,y,z),(depth,w,.07),m,.006,r=(0,-.098,0))
 b.box((x-depth,y,z-.056),(.031,w+.032,.119),m,.005)
 for q in [-1,1]:
  j=y+q*w*.39
  b.beam((x,j,z-.241),(x-depth*.893,j,z-.063),(.023,.018),'gi')
  b.box((x-.041,j,z-.167),(.03,.041,.247),m)
def letterbox(b,p,variant=0):
 x,y,z=p;m='集合箱' if variant%2 else '外扉'
 b.box(p,(.187,.383,.319),m,.016)
 b.box((x-.096,y,z-.019),(.016,.364,.241),'mild',.003)
 b.box((x-.102,y,z-.019),(.016,.358,.232),m,.004)
 b.box((x-.116,y,z+.101),(.043,.331,.043),'weld',.008,r=(0,.511,0))
 b.cyl((x-.116,y+.092,z-.044),.02,.014,'satin','x',11)
 b.box((x-.112,y-.076,z-.021),(.007,.122,.051),'buff',.001)
def entry(b,p,wh,m='外扉'):
 x,y,z=p;w,h=wh
 b.frame(p,wh,.174,.005,.048,m,'x',2)
 b.slab((x+.013,y,z),(w-.072,h-.072),.084,.004,'rubber','x',2)
 b.box((x-.018,y,z),(.067,w-.097,h-.094),m,.006)
 for j in range(11):
  v=y+(j-5)*(w-.173)/10
  b.box((x-.056,v,z),(.019,.026,h-.17),'古木')
 b.box((x-.071,y-.229*w,z-.097),(.046,.073,.403),'アルミ黒',.004)
 b.pipe([(x-.089,y-.232*w,z-.244),(x-.173,y-.232*w,z-.213),(x-.173,y-.232*w,z+.103),(x-.095,y-.232*w,z+.115)],.011,'古真鍮',9,.021)
 b.cyl((x-.098,y-.231*w,z+.22),.025,.051,'古真鍮','x',16)
 b.cyl((x-.101,y,z+.347),.016,.079,'アルミ黒','x',10)
 b.box((x-.077,y,z-.644),(.029,.331,.052),'mild',.002,r=(0,.213,0))
 b.box((x-.193,y,z-h*.5-.041),(.498,w+.132,.098),'kerb',.008)
def air_service(b,x,y,z,top,m='温水器',ward=1,detail=True):
 # Electric and gas meters, hot water flue, clips and pipe elbow.
 b.box((x-.132,y,z+1.464),(.201,.377,.494),m,.009)
 b.box((x-.229,y,z+1.461),(.079,.331,.428),m,.017)
 b.box((x-.267,y,z+1.521),(.051,.221,.147),'外装黒',.017)
 b.plate((x-.295,y,z+1.516),(.186,.124),ink('gas'),'-x')
 b.cyl((x-.28,y,z+1.352),.022,.056,'bolt','x',7)
 b.pipe([(x-.156,y-.04,z+1.237),(x-.148,y-.137,z+1.143),(x-.083,y-.141,z+.942),(x-.073,y-.152,z+.061),(x,y-.152,z+.041)],.022,'灰' if '灰' in palette else '鋼灰' if '鋼灰' in palette else 'alu',7,.063)
 b.pipe([(x-.158,y,z+1.681),(x-.143,y+.06,z+1.839),(x-.116,y+.061,z+2.171),(x-.082,y-.04,z+2.268),(x-.082,y-.04,top-.109),(x+.05,y-.041,top-.094)],.028,'ドレン',8,.057)
 b.box((x-.133,y,z+.839),(.19,.292,.368),'鋼灰' if '鋼灰' in palette else 'gi',.021)
 for v in [-1,1]:
  q=y+.068*v
  b.cyl((x-.145,q,z+.648),.047,.107,'mild','z',6)
  b.cyl((x-.145,q,z+.565),.023,.071,'brass','z',6)
  b.pipe([(x-.145,q,z+.557),(x-.116,q,z+.46),(x-.083,q,z+.037),(x+.037,q,z+.025)],.017,'銅管',6,.044)
  b.box((x-.176,q,z+.562),(.063,.024,.018),'red' if v>0 else '検査')
 if detail:
  b.slab((x-.091,y+.266,z+1.53),(.124,.491),.031,.006,'white','x',2)
  b.plate((x-.109,y+.266,z+1.537),(.117,.482),ink('district%d'%ward),'-x')
def aerial(b,x,y,z,rot,sz=1.):
 a=Shape('地デジ')
 for f in range(3):
  u=cos(T*f/3);v=sin(T*f/3)
  a.rod((.37*u,.37*v,.021),(0,0,.646),.014,'gi',6)
 a.cyl((0,0,1.062),.019,2.121,'alu','z',7,.016)
 a.cyl((0,0,1.977),.016,1.286,'alu','x',7)
 for j in range(12):
  a.cyl((-.569+j*.094,0,1.991),.006,.351+.035*sin(pi*j/7),'alu','y',7)
 a.rod((.528,0,1.976),(.727,0,2.127),.013,'alu',7)
 a.rod((.528,0,1.976),(.727,0,1.826),.013,'alu',7)
 for h in [1,-1]:
  for j in range(4):a.cyl((.563+.047*j,0,1.98+.044*j*h),.008,.411,'gi','y',6)
 a.pipe([(.389,0,1.996),(.176,-.039,1.894),(.031,.0,1.745),(.026,.0,.282),(.247,.19,.016)],.006,'wire',5,.111)
 b.add(a,(x,y,z),rot,(sz,)*3)
def gable(b,d,w,h,pitch,wall,m,depth=.221):
 # Ridge along X. Wall triangles, ridge caps, rake boards, standing seams and rafter tails.
 rise=w*.5*pitch;ang=atan2(pitch,1);u=(w*.5+depth);run=u/cos(ang)
 for x in [.063,d-.063]:b.profile((x,0,h-.001),[(-w*.5,-.007),(0,rise),(w*.5,-.007)],.139,wall,'x')
 for g in [-1,1]:
  mid=(d*.5,u*.5*g,h+rise-pitch*u*.5)
  b.box(mid,(d+.528,run+.016,.193),'古木',.009,(-ang*g,0,0))
  b.box((mid[0],mid[1],mid[2]+.082),(d+.572,run+.031,.066),m,.008,(-ang*g,0,0))
  n=round((d+.514)/.349)
  for j in range(n+1):
   x=-.261+j*(d+.514)/n
   b.box((x,mid[1],mid[2]+.142),(.033,run+.034,.071),m,.007,(-ang*g,0,0))
   b.box((x,mid[1],mid[2]-.107),(.066,run-.012,.075),'古木',.002,(-ang*g,0,0))
  for x in [-.282,d+.282]:
   b.box((x,mid[1],mid[2]),(.064,run+.114,.272),m,.006,(-ang*g,0,0))
   b.box((x,mid[1],mid[2]+.093),(.079,run+.142,.064),'古鉛',.003,(-ang*g,0,0))
  offset=h-pitch*depth
  eaves(b,(-.303,u*g,offset-.038),(d+.301,u*g,offset-.047),.069,'樋')
  xx=.251 if g>0 else d-.213
  down(b,[(xx,u*g,offset-.093),(xx,u*g,offset-.426),(xx,(w*.5+.079)*g,offset-.796),(xx,(w*.5+.079)*g,.227),(xx+.317,(w*.5+.103)*g,.051)],.044,'硬質管')
 b.cyl((d/2,0,h+rise+.135),.091,d+.713,m,'x',11)
 return h+rise+.168
def flatroof(b,d,w,h,m,seed):
 b.box((.5*d,0,h+.016),(d+.233,w+.198,.172),'brushed',.005)
 b.box((d*.5,0,h+.087),(d-.13,w-.13,.048),'tarmac')
 for s in [-1,1]:
  for cx,cy,dx,dy in [(d*.5*(1+s),0,.176,w+.158),(d*.5,w*.5*s,d+.15,.167)]:
   b.box((cx,cy,h+.243),(dx,dy,.367),m,.006)
   b.box((cx,cy,h+.441),(dx+.029,dy+.028,.052),'gi',.005)
 b.box((d*.69,w*.212,h+1.218),(d*.373,w*.371,2.378),m,.006)
 b.box((d*.69,w*.212,h+2.427),(d*.373+.196,w*.371+.178,.163),'gi',.006)
 b.box((d*.503,.23*w,h+1.123),(.073,.863,1.97),'外装黒',.005)
 b.box((d*.472,.27*w,h+1.079),(.078,.038,.169),'silver')
 for j in range(2):
  b.cyl((1.78+.53*j,.13*w,h+.311),.123,.415,'gi','z',12)
  b.cyl((1.78+.53*j,.13*w,h+.553),.227,.122,'白鋼板','z',16,.032)
 fanbox(b,(d*.71,w*-.258,h+.113),1,False)
 b.pipe([(d*.69,w*-.208,h+.292),(d*.612,w*-.163,h+.164),(d*.338,w*-.161,h+.154),(d*.328,w*-.16,h-.004)],.066,'gi',8,.163)
 if seed%2==0:aerial(b,d*.63,w*.19,h+2.511,.427+seed,.912)
 else:aerial(b,d*.171,w*.076,h+.114,1.01+seed*.139)
def floorplate(b,d,w,z,m,storey):
 b.box((d*.5,.0,z-.097),(d-.094,w-.117,.184),'brushed' if storey==0 else '古木')
 b.box((d*.5,.0,z-.012),(d-.121,w-.114,.028),m)
def domestic(b,d,w,lo,hi,floor,seed,colour):
 # Partition, closet, service chase behind a door and slatted interior make transmitted
 # views plausible without repeating a single bright rectangle inside every opening.
 b.box((d*.758,.103*w,lo+.5*(hi-lo)),(d*.397,.115,hi-lo),'wall')
 b.box((d*.501,-.167*w,lo+.5*(hi-lo)),(.117,w*.622,hi-lo),'wall')
 b.box((d*.263,.126*w,lo+.5*(hi-lo)),(d*.462,.086,hi-lo),'白亜')
 b.box((d*.306,-w*.432,lo+.651),(1.604,.497,1.297),'戸板',.005)
 for j in range(3):b.box((d*.306+(j-1)*.529,-w*.432+.252,lo+.658),(.517,.028,1.217),'襖')
 # A table standing several metres behind the glass casts a secondary shadow on the floor.
 x=d*.315;y=w*.286
 b.box((x,y,lo+.736),(1.209,.661,.063),'birch',.007)
 for f in [-1,1]:
  for g in [-1,1]:b.box((x+f*.506,y+g*.261,lo+.362),(.055,.053,.724),'古木')
 b.cyl((x,y,hi-.151),.289,.086,lit('ffe6bd',3.36) if colour else 'poly','z',17)
 if colour:luminaire('上がり框 '+str(seed),(x,y,hi-.251),3.91,(.419,.429),(1.,.623,.324))

def fit_side(a,x,y,z,w,h,edge,windows,m,frame,litup,rotation,detail):
 # Each return has its own local dimension. A room window remains open through the
 # inner lining to the outside. Both faces are wet only below their eaves.
 c=Shape('側面')
 gap_wall(c,0,w,z,z+h,windows,m,d=edge)
 for v,ww,lo,hi,dress in windows:
  house_window(c,-.027,v,(lo+hi)*.5,ww,hi-lo,-1,frame,dress,litup,2,detail)
 a.add(c,(x,y,.0),rotation)
def dwelling(code,width=7.11,depth=8.39,count=2,frontage=None,ward=1):
 with group('低層住居 '+str(code),False) as c:
  R=random.Random(5773+code)
  b=Shape('住宅 '+str(code)+' 外皮')
  w=width;d=depth
  # Sash layout is independent on each floor. A lemon-beige stucco wing,
  # white fibre-cement bungalow and tiled house have different maintenance histories.
  kind=code%5
  wood=kind in [3]
  base_colour=['d6d4c7','ccb581','b7aaa3','846049','c6bbaa'][kind]
  m=stucco('住戸 '+str(kind),base_colour,.676 if wood else .427) if kind!=2 else mosaic('azuki','f9edd7')
  fmat=['アルミ白','アルミ茶','アルミ黒','格子','雨戸'][kind]
  roof=['青錆','セメント瓦','釉黒','古鉛','鳶'][kind]
  stripe=rubbed('付け胴縁 '+str(kind),['c5c5bd','b3a377','89695e','624738','a39683'][kind],'70533a','run',.322,.529)
  b.box((d*.5,.0,.066),(d+.22,w+.219,.277),'kerb',.009)
  b.box((d*.5,.0,.212),(d+.163,w+.188,.152),'brushed',.004)
  H=2.925 if kind in (0,4) else 2.857 if wood else 3.041
  if frontage is not None:H=max(H,3.144)
  floor=.226
  for i in range(count):
   lo=floor+i*H;hi=lo+H
   floorplate(b,d,w,lo,'brushed' if frontage is not None and not i else '木' if '木' in palette else '古木',i)
   if not i and frontage is not None:
    sidegap=[(.329*d,1.152,lo+1.154,lo+2.071,'bars')]
    shopfront(b,w,d,lo,H,frontage,m,ward)
   else:
    heat=1 if i==1 and code%4==1 else 0
    bays=w*.26
    window0=lo+.811
    windows=[]
    if i==0:
     if kind==0:
      windows=[(-.342*w,.159*w,lo,lo+2.142,'entry'),(-.041*w,.269*w,lo+.802,lo+1.898,'curtain'),(.311*w,.193*w,lo+1.368,lo+2.191,'bars')]
     elif kind in (1,3):
      windows=[(-.225*w,.367*w,lo+.561,lo+2.146,'sudare' if kind==3 else 'blinds'),(.271*w,.211*w,lo,lo+2.093,'entry')]
     else:windows=[(-.314*w,.171*w,lo,lo+2.17,'entry'),(.126*w,.377*w,lo+.708,lo+2.031,'shoji')]
    elif kind==0:
     windows=[(-.308*w,.258*w,lo+.161,lo+2.087,'curtain'),(.074*w,.294*w,lo+.844,lo+2.089,'cotton'),(.348*w,.114*w,lo+.719,lo+2.097,'bars')]
    else:
     windows=[(-.249*w,.369*w,lo+.085,lo+2.139,'shoji' if wood else 'cotton'),(.212*w,.307*w,lo+(.756 if i%2 else .141),lo+2.147,'curtain' if i%2 else 'pink')]
    gap_wall(b,.0,w,lo,hi,windows,m,.154)
    if kind in (0,1,3):
     shiplap(b,-.072,w,lo+.047,hi,windows,m)
    for v,ww,bot,cap,dress in windows:
     if dress=='entry':
      entry(b,(-.057,v,.5*(bot+cap)),(ww,cap-bot),'格子' if wood else '外扉')
      overdoor(b,(-.103,v,cap+.142),ww+.622,fmat,.716)
      letterbox(b,(-.196,v+(.5*ww+.26)*(1 if v<0 else -1),lo+1.074),code)
      b.box((-.118,v,cap+.061),(.109,.396,.088),'ivory',.006)
      b.slab((-.173,v,cap+.057),(.321,.061),.021,.008,'tube' if code%3==1 else 'poly','x',2)
      if code%3==1:luminaire('玄関灯',(-.277,v,cap+.034),.531,(.369,.076),(1.,.793,.543),(-1,0,-.75),123)
     else:
      house_window(b,-.067,v,.5*(bot+cap),ww,cap-bot,-1,fmat,dress,heat if v<0 else 0,3 if ww>1.9 else 2)
      if i or kind!=0:
       overdoor(b,(-.108,v,cap+.113),ww+.285,roof,.348 if bot-lo>.5 else .609)
    if i:
     dep=.604 if code%3==1 else .943
     if kind==0:
      balcony(b,-.306*w,lo+.086,.306*w,.996,dep,'アルミ白',False)
      # Translucent weather panels mask the lower laundry rail, with a removable return.
      b.box((-dep-.026,-.306*w,lo+.516),(.023,.302*w,.744),'白鋼板',.004)
     elif kind==2:
      balcony(b,.0,lo+.029,.929*w,1.021,.873,'アルミ黒',True)
      fanbox(b,(-.322,w*.356,lo+.043),code)
     else:
      balcony(b,-.232*w,lo+.022,w*.462,1.023,.893,fmat)
     if kind in (1,3):
      for g in [-1,1]:
       b.box((-.547,-.216*w+g*w*.224,lo+1.195),(.038,.041,2.384),fmat)
       b.beam((-.541,-.216*w+g*w*.224,lo+2.328),(-.131,-.216*w+g*w*.224,lo+2.527),(.043,.044),fmat)
      corrugated(b,(-.59,-.216*w,lo+2.438),w*.487,1.15,'guardglass',.087,.021,'x',(0,-.096,0))
    domestic(b,d,w,lo,hi,i,code,heat)
    sidegap=[(-d*.243,1.473,lo+.892,lo+2.167,'cotton' if not wood else 'sudare'),(d*.322,1.061,lo+1.188,lo+2.061,'bars')]
   # Openings on narrow side passage and rear. Vertical alignment follows structural stud bays.
   fit_side(b,d,0,lo,w,H,.152,[(w*.212,w*.331,lo+.763,lo+2.023,'curtain'),(-.281*w,.173*w,lo+1.176,lo+2.008,'shoji')],m,fmat,0.,pi,False)
   for g in [-1,1]:
    fit_side(b,d*.5,w*.5*g,lo,d-.137,H,.161,sidegap if g<0 else [(-.284*d,1.564,lo+.941,lo+2.117,'blinds' if i else 'curtain'),(.213*d,1.085,lo+.818,lo+2.086,'shoji')],m,fmat,0.,-g*pi/2,code<6)
    b.box((d*.5,g*(w*.5+.073),hi-.041),(d+.103,.042,.081),stripe,.004)
    b.box((-.072,g*(w*.5-.01),.5*(lo+hi)),(.11,.146,H),stripe,.003)
   b.box((-.096,0,hi-.037),(.109,w+.119,.076),stripe,.004)
  z=floor+H*count
  if kind not in (2,4):
   floorplate(b,d,w,z,'古木',1)
   top=gable(b,d,w,z,[.493,.414,.337,.573,.36][kind],m,roof)
   if code%3==0:aerial(b,.711*d,0,top-.23,.596*code)
  else:flatroof(b,d,w,z,m,code)
  if frontage is None:
   air_service(b,-.134,w*.398,.058,min(z,5.69),ward=ward)
   fanbox(b,(-.404,.217*w,.004),code)
   b.pipe([(-.354,w*.217+.489,.338),(-.232,w*.217+.568,.406),(-.194,w*.217+.58,1.201),(-.161,w*.217+.57,2.337),(-.171,w*.217+.04,2.394),(.124,w*.217+.04,2.44)],.031,'ドレン',8,.073)
   down(b,[(-.128,-.451*w,z-.028),(-.206,-.451*w,z-.318),(-.201,-.451*w,1.281),(-.214,-.46*w,.726),(-.21,-.46*w,.024)],.039,'樋')
   if code%3==0:
    b.cyl((-.211,w*.312,z-.381),.044,.347,'樋','x',12)
    b.ball((-.382,w*.312,z-.381),(.077,.166,.139),'gi',12,6)
    for i in range(4):b.box((-.454,w*.312,z-.436+i*.029),(.024,.187,.014),'溝')
   for k in range(3):
    q=-.224-k*.163
    y=.143*(k-1)-.147*w
    pot((q,y,.003),.741 if k>0 else 1.11,('grass','spike','bush')[k],code*131+k+17)
  for j in range(3):
   x=d*.811+j*.124
   b.pipe([(x,.5*w,z-.426),(x,.5*w+.15,z-.428),(x,w*.5+.15,.613),(x+.006,.5*w+.211,.061)],.014+.011*j,'ドレン' if j!=1 else 'wire',6,.053)
  # Rainwater runout and corner apron continue past the property line.
  b.box((d*.5,0,-.077),(d+1.27,w+.701,.149),'brushed')
  b.finish()
 return c
def shopfront(b,w,d,z,H,j,wall,ward):
 # A shuttered ground lease with a shallow service entrance on the left,
 # rail for the blind, sill, splash tile and a separate projecting sign.
 sign=['外装青','格子','雨戸','鳶','古木'][j%5]
 q=w*.574;v=-w*.127
 hole=[(v,q,z,z+2.281,'shutter'),(w*.307,w*.164,z,z+2.137,'entry')]
 gap_wall(b,0,w,z,z+H,hole,wall)
 entry(b,(-.067,w*.307,z+1.066),(.164*w,2.137),'外装黒')
 if j%4 not in [0,3]:
  shutters(b,(-.058,v,z-.041),q,2.321,'幕板' if j%2==0 else '雨戸')
 else:
  house_window(b,-.019,v,z+1.139,q,2.279,-1,'格子','',0.,4)
  for k in range(19):
   y=v+q*((k+.5)/19-.5)
   b.box((-.103,y,z+1.127),(.061,.029,2.293),'格子')
  b.plate((-.143,v-.251,z+1.663),(.411,.131),ink('closed'),'-x')
  b.box((.907,v,z+.611),(.741,q-.058,1.191),'walnut')
  b.box((.813,v,z+1.233),(.936,q+.031,.089),'birch')
  for u in [-1,1]:b.box((.694,v+q*.47*u,z+1.616),(.496,.081,1.042),'格子')
  b.cyl((.584,v,z+2.025),.037,q,'古木','y',12)
  for k in range(7):
   b.box((.578,v+(k-3)*q/7,z+1.741),(.014,q/7-.028,.549),'襖')
 b.box((.894,w*.149,z+H*.369),(1.868,.134,H*.749),'壁' if '壁' in palette else 'wall')
 b.box((1.91,w*.307,z+1.201),(.163,.212*w,2.402),'外装黒')
 b.box((-.171,v,z+2.689),(.277,q+.726,.689),sign,.012)
 b.plate((-.313,v,z+2.688),(q+.65,.631),ink('lease%02d'%j,rad=.243 if j in [1,5,8] else 0.),'-x')
 for u in [-1,1]:
  b.box((-.117,v+(.5*q+.22)*u,z+2.66),(.401,.107,.836),'溝',.006)
  b.box((-.599,v+(.5*q+.038)*u,z+2.422),(.183,.107,.137),sign,.019)
 if j%3:
  overdoor(b,(-.078,v,z+2.326),q+.163,sign,.941)
  b.box((-.998,v,z+2.143),(.068,q+.166,.279),sign,.007)
  b.box((-.991,v,z+2.019),(.083,q+.196,.032),'幕板')
  for k in range(7):b.box((-.551,v+q*(k/6.-.5),z+2.278),(.919,.021,.042),'gi',.004,(0,-.081,0))
 signx=-.671
 for h in [3.154,4.697]:
  b.box((-.262,.437*w,h),(.52,.067,.061),'鋼灰' if '鋼灰' in palette else 'gi',.004)
 b.slab((signx,.437*w,3.933),(.511,2.341),.161,.021,'alu','y')
 for u in [-1,1]:
  b.plate((signx,.437*w+.082*u,3.933),(.463,2.281),ink('flag%02d'%j,rad=.611 if j in [1,5,8] else .071),'-y' if u<0 else 'y')
 x=-.219;y=-w*.454
 b.slab((x,y,1.591),(.473,.722),.023,.006,'gi')
 b.plate((x-.014,y,1.597),(.449,.695),ink('poster%02d.jpg'%((j+2)%12)),'-x')
 b.plate((-.088,y,2.312),(.126,.472),ink('district%d'%ward),'-x')
 b.box((-.166,v,z-.103),(.673,q+.312,.206),'wetcon',.011)
def house(p,ang,code,w,d,n,j=None,ward=1):
 return inst('街区・間口 '+str(code),dwelling(code,w,d,n,j,ward),p,ang)
def blocks():
 with group('第一京浜東側・戸建'):
  house((11.768,19.652,.083),0,0,7.076,8.318,2)
  house((11.314,26.739,.083),.009,1,5.071,7.53,2)
  house((11.814,33.977,.083),-.013,2,7.042,10.115,3,6)
  house((11.461,4.638,.083),-.007,3,5.812,8.137,2,1)
  house((11.497,-2.966,.083),.003,4,7.281,8.024,3)
  house((11.277,-10.786,.083),0,5,6.55,8.077,2,9)

