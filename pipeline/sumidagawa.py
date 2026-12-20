"""隅田川の朝。The long masonry seam, terraced access, overhead highway, ferry steps and bridge approaches."""
from komagata import *
from district import *
from roadhardware import curb,sidewalk,sakura,grate
from utility import run_cables
from canopy import tree,shrubs,margin
import oshiage
import river
palette.update({
 '車道白':('d1d0c7',.444,.031,.04,'paint'),
 '歩道茶':('a1816c',.62,.02,.011,'ceramic'),
 '歩道鼠':('928b82',.64,.034,.021,'stone'),
 '河岸石':('989690',.559,.033,.019,'stone'),
 '目地黒':('484638',.667,.012,.034,'stone'),
 '鋼杭':('6c5a4a',.392,.51,.073,'iron'),
 '路線緑':('427a69',.434,.421,.052,'paint'),
 '橋裏青':('738d8f',.442,.393,.046,'paint'),
 '笠鉄':('798989',.383,.526,.028,'paint'),
 '柵下':('6d7675',.501,.48,.048,'paint'),
 '水封':('343731',.641,.027,.095,'stone')})
def waterline():
 # Gradient belongs only to the damp bed and the stonework immersed during the last tide.
 g=Graph('隅田川 水際の揺れ','494532')
 r=g.noise(g.scale(g.uv(),(2.27,1.661,3.89)),1.,3.47,.651)
 seams=g.noise(g.scale(g.uv(),(4.12,4.33,.776),y=-332),1.1,3.951,.61,x=-946,y=-105)
 z=coord(g,'Z')
 h=addval(g,z,prod(g,r,.412))
 foam=ramp(g,h,.394,.842)
 c=g.colors(rgb('302e1e'),rgb('72695e'),foam)
 c=g.colors(c,rgb('595342'),ramp(g,seams,.424,.79,.136,.767))
 return g.surface(c,ramp(g,h,.351,.781,.214,.544),.042,.131,g.bump(seams,.37,.009))
def sea_wall():
 wet=waterline();old=oldcon('テラス 床壁','98816b',.578,3.972)
 clumps=oldcon('コンクリート護岸','9a988c',.623,4.526)
 R=random.Random(4097)
 for f in [-1,1]:
  y0,y1=-611.,893.
  L=y1-y0;yc=(y0+y1)*.5
  b=Shape('堤体とテラス')
  b.box((f*422.,yc,-1.946),(661.0,L,9.212),'form')
  b.box((f*89.511,yc,-2.412),(10.986,L,8.871),'darkcon')
  b.box((f*88.346,yc,2.055),(8.713,L,.417),'点検道')
  b.box((f*88.216,yc,2.297),(8.494,L,.103),'歩道鼠')
  b.box((f*84.109,yc,-.648),(.492,L,3.429),wet)
  b.box((f*84.136,yc,1.691),(.379,L,1.328),'化粧目地')
  b.box((f*84.074,yc,2.344),(.568,L,.311),'河岸石')
  b.box((f*92.411,yc,2.588),(.781,L,1.683),clumps)
  b.box((f*92.417,yc,3.427),(.871,L,.161),'欄干石' if '欄干石' in palette else '河岸石')
  b.box((f*92.384,yc,3.571),(.479,L,.157),'笠鉄')
  for i in range(-124,221):
   y=i*1.977
   for j in range(3):
    b.box((f*84.005,y+.971*(j%2),1.227+j*.397),(.352,1.957,.383),clumps if i%17!=3 else old,.01)
   if i%4==0:
    b.cyl((f*83.756,y,1.518),.182,.283,'排水','x',9)
    b.cyl((f*83.617,y,1.518),.124,.018,'void','x',10)
   if i%12==4:
    b.box((f*83.751,y,.991),(.394,.373,2.689),'鋼杭',.019)
    b.cyl((f*83.71,y,2.296),.271,.125,'古灰','z',14)
    b.box((f*83.549,y,2.042),(.052,.319,.279),'黄砂',.008)
  for a,z in [(-233.,-17.311),(17.311,314.)]:
   spec_fence(b,None,84.096*f,a,2.492,z-a,1.012,m='笠鉄',gap=2.408,fill='wire')
   for y in np.arange(a+.94,z-.751,17.124):
    if abs(y)>171 and R.random()<.361:continue
    streetlamp(b,(91.079*f,y,2.344),4.232,1,R.random()>.25,pi if f<0 else 0,1.033)
  # Staggered joints and two courses alternate in the near pedestrian level.
  for i in range(211):
   y=-176.122+i*1.723
   b.box((85.183*f,y,2.368),(1.984,1.714,.062),'歩道茶' if i%27 else '赤錆',.005)
   b.box((88.545*f,y,2.367),(4.706,1.717,.063),'歩道鼠' if i%6 else '河岸石',.004)
   b.box((91.372*f,y,2.356),(.875,1.717,.044),'歩道茶')
   if i%17==0:
    b.box((85.948*f,y,2.416),(.24,.442,.041),'鉄灰')
    for j in range(6):b.box((85.948*f,y+(j-2.5)*.063,2.437),(.221,.019,.017),'目地黒')
  b.finish()
 b=Shape('押上低地')
 b.box((1092.,487.,-.577),(722.,954.,6.811),'form')
 b.box((1294.,761.,5.546),(197.,154.,5.731),'brushed')
 b.finish()

def bridgeheads():
 for f in [-1,1]:
  b=Shape('駒形橋 橋詰・親柱')
  m=oldcon('駒形橋 陸側石積み '+str(f),'8d8476',.714,4.671)
  front=73.502
  b.box((79.215*f,.0,.233),(10.911,26.822,11.188),'円柱下',.096)
  b.box((80.271*f,.0,5.891),(11.758,26.512,.815),'河岸石',.066)
  b.box((80.507*f,.0,6.288),(11.49,22.063,.353),'古灰')
  b.box((80.482*f,.0,6.458),(11.501,14.,.114),'asphalt')
  for g in [-1,1]:
   x=f*75.324;y=g*10.87
   b.box((x,y,3.771),(2.794,3.476,8.622),m,.064)
   b.box((x,y,8.131),(3.135,3.731,.312),'河岸石',.039)
   b.box((x,y,8.331),(3.238,3.87,.145),'笠鉄',.008)
   for j in range(-3,15):
    b.box((f*76.164,g*13.345,j*.421),(3.277,.522,.404),m,.008)
    b.box((f*81.019,g*13.345,j*.421),(6.482,.557,.403),'河岸石' if j<4 else m,.008)
   for j in range(6):
    b.box((73.719*f,(j-2.5)*4.225,3.486),(.827,1.574,4.617),m,.019)
    b.box((73.706*f,(j-2.5)*4.225,5.544),(1.192,1.96,.817),'河岸石',.013)
    b.box((73.704*f,(j-2.5)*4.225,1.979),(1.136,1.756,1.017),'橋脚青')
   b.box((80.444*f,8.97*g,6.561),(11.434,3.999,.203),'歩道鼠')
   b.box((80.636*f,10.919*g,7.048),(10.409,.453,1.196),m,.029)
   b.box((80.676*f,10.967*g,7.667),(10.422,.551,.152),'河岸石',.024)
   # A flight down to each riverside path, with a short landing and an anchored rail.
   for j in range(25):
    z=6.567-.167*j;v=(12.949+.306*j+(1.417 if j>12 else 0))*g
    x=f*86.175
    b.box((x,v,z-.092),(2.611,.318,.197),'河岸石',.005)
    b.box((x,v+g*.125,z+.004),(2.497,.042,.018),'tread')
    if j==12:b.box((x,v+g*.857,z-.123),(2.614,1.431,.248),'河岸石',.014)
    for d in (-1,1):
     u=x+d*1.214
     if j%4==0:b.cyl((u,v,z+.376),.036,1.,'笠鉄','z',9)
     if j<24:
      b.rod((u,v,z+.865),(u,v+g*(.306+(1.417 if j==12 else .0)),z+.698),.052,'笠鉄',11)
     if j%3==0:b.box((u,v,.5*(z+2.18)),(.197,.913,max(.092,z-2.1)),'古灰')
  # Portal over the narrow covered connection beneath the bridge.
  b.box((88.991*f,0,5.964),(8.667,23.621,1.111),'brushed',.01)
  for y in [-11.648,-8.647,-4.631,0.,4.796,9.455,11.537]:
   girder(b,(84.081*f,y,5.373),(93.733*f,y,5.373),(.379,.396),'溝',.033)
  for y in [-8.1,-2.95,2.507,7.512]:fluorescent(b,(88.224*f,y,5.191),2.324,True,True,1.973)
  b.box((89.004*f,0,6.549),(8.637,22.,.159),'tarmac')
  for j in range(46):
   x=93.3+2.834*j;h=6.602-j*.084
   b.box((x*f,0,h-.163),(2.844,22.19,.391),'asphalt',r=(0,.029634*f,0))
   if j<45:
    b.box((x*f,0,(h+2.171)*.5),(2.848,21.761,max(.181,h-2.517)),'form')
   for d in [-1,1]:
    b.box((x*f,d*9.712,h+.121),(2.841,2.614,.217),'歩道鼠',.008,r=(0,.029634*f,0))
    b.box((x*f,d*4.172,h+.041),(2.607,.191,.016),'車道白',r=(0,.029634*f,0))
    if j%6==1:streetlamp(b,(x*f,d*8.885,h+.221),6.143,1,True,d*pi/2,1.586)
  b.finish()

def viaduct():
 # Metropolitan Expressway on the left bank. Pier spacing opens up across Asakusa-dori.
 steel=colour('lower')
 m=oldcon('首都高 下部工','91908a',.732,5.163)
 olive=rubbed('首都高 箱桁','759395','684f3d','run',.442,.742)
 a=Shape('首都高向島線・高架下')
 x=104.221
 # The road angles inland just upstream. Separate spans carry joints, bearing stools and wind screens.
 ts=[-487.,-448.,-409.,-370.,-331.,-292.,-253.,-214.,-175.,-136.,-97.,-58.,-19.,19.,52.,85.,118.,151.,184.,217.,250.,283.,316.,349.,382.,415.,448.,481.,514.,547.,580.,613.,646.,679.,712.]
 prof=lambda y:14.618+1.83*sin(y*.012+.751)
 for i,y in enumerate(ts):
  z=prof(y)
  # Four corners on a single plan dimension leave an open path at grade.
  a.box((x,y,3.001),(4.739,4.732,1.367),'brushed',.122)
  a.cyl((x,y,(z-3.021+3.46)*.5),1.688,z-5.966,m,'z',21,1.743)
  a.beam((x-1.112,y,z-6.251),(x-6.021,y,z-3.292),(2.786,1.027),olive,.109)
  a.beam((x+1.112,y,z-6.251),(x+6.021,y,z-3.292),(2.786,1.027),olive,.109)
  a.box((x,y,z-3.537),(15.361,2.631,1.488),olive,.057)
  for f in [-1,1]:
   for j in [1.217,3.672,6.494]:
    a.box((x+f*j,y,z-2.674),(.794,1.111,.448),'溝',.021)
    a.box((x+f*j,y,z-2.491),(1.011,1.621,.128),'古灰')
  for side in [-1,1]:
   u=x+1.819*side
   a.pipe([(u,y,3.11),(u,y,z-4.833),(u+.317*side,y-1.639,z-3.947),(u+6.422*side,y-1.639,z-3.689),(u+6.584*side,y-1.639,z-.356)],.117,'硬質管',9,.318)
  if i==len(ts)-1:continue
  p=ts[i+1];L=p-y;c=(p+y)/2;zz=prof(p);top=(z+zz)/2
  ang=atan2(zz-z,L)
  a.box((x,c,top-.553),(18.024,L-.041,.792),m,.032,r=(ang,0,0))
  a.box((x,c,top-.127),(17.975,L-.041,.241),'asphalt',r=(ang,0,0))
  for f in [-1,1]:
   u=x+4.515*f
   a.box((u,c,top-.004),(.147,L,.011),'車道白',r=(ang,0,0))
   a.box((x+f*.266,c,top+.493),(.367,L,1.068),'kerb',.011,r=(ang,0,0))
   a.box((x+f*8.742,c,top+.436),(.279,L-.039,1.139),'河岸石',.008,r=(ang,0,0))
   a.box((x+f*8.861,c,top+1.249),(.189,L-.016,.102),'日除薄',.006,r=(ang,0,0))
   for k in range(13):
    v=(k+.5)/13;yy=y+v*L;level=z*(1-v)+v*zz
    a.box((x+f*8.794,yy,level+1.658),(.112,.122,1.552),'縦格子')
    if f==1:a.box((x+f*8.751,yy-L/26,level+1.654),(.029,L/13-.016,1.264),'guardglass',r=(ang,0,0))
    if k%3==0:
     a.box((x+f*8.901,yy,level+.48),(.13,.312,.481),'送電鼠' if '送電鼠' in palette else 'gi')
    if k%6==0:
     a.box((x+f*8.644,yy,level+1.791),(.36,.446,.209),'溝')
     a.box((x+f*8.596,yy,level+1.691),(.333,.401,.101),lit('f6d799',1.371))
   for d in [1.216,3.68,6.461,8.364]:
    u=x+f*d
    girder(a,(u,y+.217,z-1.632),(u,p-.211,zz-1.632),(.771,1.681),olive,.058)
    for t in range(14):
     v=(t+.5)/14
     a.box((u,v*L+y,z*(1-v)+zz*v-1.648),(.629,.097,1.536),olive)
   u=x+f*8.359
   for q in (-1,1):
    a.rod((u+f*.51,y,z-1.247+.207*q),(u+f*.51,p,zz-1.247+.207*q),.116,'灰庇',8)
   if i%2==0 and -160<y<305:streetlamp(a,(x+f*8.221,c,top-.006),6.809,0,True,0 if f>0 else pi,1.85)
  for k in range(4):
   v=(k+.5)/4
   a.box((x,y+v*L,z*(1-v)+v*zz-1.871),(17.632,.241,.851),olive)
  if i%3==1:
   a.box((x+3.975,y+2.815,z+4.89),(7.971,.184,1.819),'路線緑')
   a.box((x+8.627,y+2.815,z+2.838),(.327,.33,5.939),'亜鉛')
   a.box((x+4.646,y+2.644,z+5.191),(8.117,.211,.319),'亜鉛')
   a.plate((x+3.974,y+2.916,z+4.89),(7.781,1.741),ink('route6',.023),'y')
 a.finish()
def azuma():
 """Distant red road bridge above the water and the lower railway structure further upriver."""
 b=Shape('吾妻橋')
 m=rubbed('吾妻橋 紅','a24033','654631','run',.439,.93)
 for i in range(3):
  c=(i-1)*51.841
  for y in np.arange(318.2,338.31,3.874):
   for d in [-.3,.3]:
    b.rod((c-25.771,y,2.21),(c-25.771,y,5.068),.218,m,6)
    b.pipe([(c+25.917*cos(t),y+d,1.739+4.24*sin(t)) for t in np.linspace(0,pi,39)],.391,m,8)
   for k in range(15):
    x=c+49.171*(k/14-.5)
    z=1.74+4.24*sqrt(1-((x-c)/25.917)**2)
    b.box((x,y,(6.206+z)*.5),(.374,.834,6.401-z),m)
  b.box((c,328.179,6.414),(51.837,19.977,.774),'brushed')
 for f in (-1,1):
  for u in [25.922,77.755]:
   x=f*u
   b.box((x,328.,1.571),(4.415,21.791,9.438),'古灰',.281)
   for d in (-1,1):
    b.cyl((x,328.+11.266*d,2.507),2.167,10.23,'円柱下','z',14)
    b.cyl((x,328.+11.266*d,7.781),2.442,1.062,'笠鉄','z',16)
  y=328.+9.95*f
  for x in np.arange(-77.664,78.,3.982):b.box((x,y,7.131),(.146,.131,1.081),m)
  for h in (7.69,6.924,6.377):b.box((0,y,h),(155.71,.168,.187),m)
  for x in np.arange(-77.641,78.,13.027):streetlamp(b,(x,y-.46*f,6.749),4.633,1,False,pi/2*f,1.157)
 b.box((0,523.,10.447),(183.,15.411,3.96),'古灰')
 for j in range(-2,3):
  b.box((j*40.491,523.2,2.919),(3.811,15.916,13.052),'kerb')
  for y in [516.,529.641]:
   b.box((j*40.491,y,15.166),(.379,.337,8.483),'gi')
  b.box((j*40.491,523.,19.18),(.424,16.916,.441),'溝')
 b.finish()
def asahi():
 # Gold curtain wall and ribbed silver crown, plus the separate black event hall.
 a=Shape('吾妻橋の金色の塔')
 mustard=chip('987542',.293,.646,.099,'steel')
 glass=chip('8d733c',.193,.673,.148,'polish')
 silver=chip('b4b4ad',.314,.663,.049,'steel')
 a.box((.0,.0,43.99),(30.82,31.73,88.31),'展望黒')
 for j in range(20):
  z=2.13+j*4.312
  for x,y,r,n in [(-15.515,0,0,16),(15.515,0,pi,16),(0,-15.931,pi/2,15),(0,15.931,-pi/2,15)]:
   c=Shape('ガラス')
   c.box((0,0,0),(.138,31.725,4.336),mustard)
   for k in range(n):
    u=(k+.5-n*.5)*31.706/n
    c.box((-.137,u,.158),(.167,31.706/n-.12,3.357),glass if not (k==7 and j in (12,13)) else lit('e5ba75',.63))
    c.box((-.091,u-15.84/n,.0),(.241,.085,4.339),mustard)
   c.box((-.242,0,-1.915),(.141,31.748,.166),'サッシ茶')
   a.add(c,(x,y,z),r)
 a.box((0,0,89.986),(32.025,32.233,6.553),'古灰')
 for s in (-1,1):
  for j in range(34):
   v=(j-16.5)*.975
   a.cyl((v,s*16.222,92.931),.534,9.697,silver,'z',9,.701)
   a.cyl((s*16.133,v,92.937),.533,9.711,silver,'z',9,.676)
   a.ball((v,s*16.211,97.717),(.647,.646,.721),silver,9,5)
   a.ball((s*16.119,v,97.72),(.671,.681,.694),silver,9,5)
 a.box((0,0,95.912),(32.07,32.173,3.763),silver)
 a.box((1.23,.21,99.837),(19.228,21.457,5.696),'天板')
 for q in range(5):a.cyl((-9.12,9.628-q*4.13,99.342),1.731,3.253,'機械灰','z',13)
 a.finish((154.,266.1,2.647),.15)
 b=Shape('吾妻橋 低層ホール')
 black=chip('242729',.23,.416,.217,'polish')
 b.box((0,0,12.925),(29.56,38.712,25.996),black,.321)
 for j in range(5):
  b.box((0,0,j*5.083+3.),(29.909,39.123,.343),'サッシ黒')
  for f in (-1,1):
   for i in range(4):
    b.box((f*14.811,(i-1.5)*8.369,3.143+j*5.03),(.174,5.633,1.251),'towergrey')
 b.box((0,0,26.177),(30.639,40.724,.887),'頂部鼠')
 # The warm reflection breaks at each of the welded ribs on the curved acroterion.
 metal=chip('cd982c',.274,.741,.117,'steel')
 sections=[]
 for i in range(61):
  t=i/60.
  z=34.863+1.591*sin(t*pi*2+.213)+19.1*t**3.571
  r=.073+7.96*max(.0001,sin(t*pi**1.0))**.546*(1.44-t)
  y=-19.6+42.67*t
  x=2.499*sin(T*t+.931)
  sections.append([(x+r*u,y,z+r*v*.87) for u,v in ring(22)])
 b.loft(sections,metal,s=True,flip=True)
 b.box((2.21,-3.737,26.817),(5.747,13.168,2.718),metal)
 b.finish((139.553,218.61,2.661),.156)

def boathouse():
 # Closed service float tethered under the piles. It moves a few cm with a different phase to the chop.
 x=80.916;y=90.063
 b=Shape('係船柱')
 for j in [-1,1]:
  for k in [-1,1]:
   xx=x+2.493*j;yy=y+9.232*k
   b.cyl((xx,yy,.115),.271,9.928,'鋼杭','z',19)
   b.cyl((xx,yy,4.787),.304,.698,'白鋼板','z',18)
   b.cyl((xx,yy,5.276),.321,.497,'古灰','z',16,.101)
   for h in (3.563,3.927,4.291):b.cyl((xx,yy,h),.283,.182,'縁朱','z',14)
  v=y+j*8.032
  u=84.19
  b.box((u,v,2.861),(.731,.431,1.027),'笠鉄',.018)
  b.cyl((u,v,3.537),.213,.634,'gi','z',13)
 start=V((80.211,87.441,.889));end=V((84.833,80.247,2.509));ax=(end-start).normalized()
 transverse=V((0.,0.,1.)).cross(ax).normalized()
 R=Matrix((transverse,ax.cross(transverse),ax)).transposed()
 b.box(.5*(start+end),(1.531,.367,(end-start).length),'溝',.016,r=R)
 for i in [-1,1]:
  v=V((80.211+i*.58,87.441+i*.374,.889));u=V((84.833+i*.58,80.247+i*.374,2.509))
  b.rod(v+V((0,0,1.144)),u+V((0,0,1.144)),.047,'欄干',9)
  for t in np.linspace(0.,1.,6):
   point=v.lerp(u,float(t));b.rod(point,point+V((0,0,1.161)),.042,'欄干',8)
 b.finish()
 a=Shape('浮桟橋')
 a.box((0,0,.131),(4.139,20.574,1.236),'溝',.137)
 a.box((0,0,.751),(4.381,20.677,.137),'欄干',.021)
 for i in range(74):a.box((0,(i-36.5)*.276,.851),(4.058,.263,.085),'天板' if i%4 else '古灰',.017)
 for k in [-1,1]:
  for i in range(12):
   y0=(i-5.5)*1.751
   a.torus((k*2.073,y0,.436),.337,.123,'rubber','x',21,6)
   a.rod((k*2.131,y0-.31,.797),(k*2.248,y0,.479),.027,'wire',7)
  a.box((-.097,k*10.218,.847),(4.171,.246,.112),'誘導')
  for j in [-1,1]:a.cyl((1.327*j,k*9.851,1.132),.113,.671,'溝','z',11)
 spec_fence(a,None,1.872,-8.774,.864,17.714,1.044,m='欄干',gap=1.711)
 a.box((1.142,1.422,1.569),(1.261,1.321,1.361),'古灰',.061)
 a.box((1.142,1.422,2.277),(1.315,1.39,.162),'亜鉛')
 panel(a,(.502,1.422,1.754),(.899,.419),'private',-1,.031,'白鋼板')
 q=a.finish((x,y,.0))
 for a,c in [(63.,74.),(195.,204.)]:
  for tt in np.arange(a,c,.141):
   q.location.z=.017*sin(tt*3.122)+.009*cos(tt*2.143)
   q.rotation_euler.x=.0028*sin(tt*3.127-.771)
   for key in ['location','rotation_euler']:q.keyframe_insert(data_path=key,frame=1+float(tt)*24)
def honjo():
 # The clear east-west avenue at the bridge head lets the landmark emerge between the lower blocks.
 streetworks=Shape('東駒形 河岸道路')
 for sign in (-1,1):
  for x in [117.7,159.4]:
   for a,b in [(-278.,-11.927),(11.927,382.)]:
    streetworks.box((x*sign,(a+b)/2,2.773),(7.222,b-a,.191),'asphalt')
    streetworks.box((x*sign,(a+b)/2,2.869),(.13,b-a,.021),'路面白' if '路面白' in palette else '車道白')
    for t in (-1,1):
     streetworks.box((x*sign+t*4.001,(a+b)/2,2.79),(.859,b-a,.326),'brushed')
    for y in np.arange(a+8.531,b-.74,22.45):
     streetlamp(streetworks,(x*sign+3.973*sign,y,2.906),5.87,0,True,pi if sign<0 else 0,1.631)
  for y in np.arange(-216.,417.,10.831):
   if abs(y)<21.2 or (sign>0 and 85<y<108):continue
   tree((sign*89.529,y,2.336),int(abs(y*.87))%9+170,'street',.775+.176*sin(y*.893),-y*2.413,False,'S' if sign>0 and -84<y<61 and y<1 else '')
  for a,b in [(-176.,-132.),(-119.,-36.),(29.,75.),(112.,233.)]:
   shrubs((90.865*sign,a,2.344),b-a,0,1.034,.768,103)
 streetworks.finish()
 for y,w,d,h,num,style,shop in [
   (-186.11,20.31,15.38,9,169,'o',14),(-164.32,17.22,19.13,6,174,'m',5),
   (-144.64,18.91,23.671,11,112,'m',None),(-122.05,19.33,18.67,6,113,'o',13),
   (-106.55,8.33,12.76,4,102,'o',10),(-91.688,16.76,14.29,9,105,'m',None),
   (-70.16,19.715,22.33,11,108,'m',8),(-51.214,13.92,16.359,7,109,'o',15),
   (-34.659,13.41,18.326,9,106,'m',6),(-20.718,9.825,13.19,5,117,'o',1),
   (21.665,11.933,18.222,6,128,'o',9),(36.229,14.327,16.08,8,116,'m',7),
   (57.6,22.175,21.702,10,131,'o',8),(80.223,18.886,18.99,7,128,'m',0),
   (100.003,16.267,23.937,10,183,'o',3),(116.761,13.413,15.522,5,172,'m',None),
   (132.37,12.135,17.542,6,136,'o',4),(146.561,12.17,14.488,5,141,'m',None),
   (166.54,23.433,21.221,6,161,'o',13),(190.073,16.841,18.581,5,157,'o',5)]:
  x=123.863+.717*cos(y)
  block((x,y,2.723),0,num,w,d,h,style,int(-107<y<76),shop)
  if num in [105,108,109,117,128,131,183,161]:
   # Mixed-height advertisements attached to lift overrun or anchored through a braced steel frame.
   H=(4.17 if style=='o' else 3.622)+.06*(num%5)+(h-1)*((3.437 if style=='o' else 2.958)+.053*(num%4))
   b=Shape('屋外広告物')
   if num!=128 or y<0 or y<=22:rooftop_sign(b,(x+d*.152,y,2.723+H),min(8.961,w*.741),[8,9,10,11,13,14,15,12][[105,108,109,117,128,131,183,161].index(num)],0,.33 if num%2 else .064)
   if num in (108,109,131,183):
    blade_sign(b,(x-1.026,y-w*.378,H*.793),1.254,9 if num==108 else 15 if num==109 else 13 if num==131 else 11,0)
   b.finish()
 run_cables([(122.639,y) for y in [-159.217,-135.371,-112.661,-81.51,-56.98,-35.412,-16.781]],2.963,0,5,7,False,.0)
 run_cables([(122.39,y) for y in [20.028,51.327,76.341,99.419,121.151,148.661,178.259]],2.961,0,5,5,False,-.621)
 # Taller middle-distance blocks; break at the major roads. The deeper rows use different
 # proportions and land uses to keep a continuous skyline on the plan.
 rz=random.Random(21162)
 for i,(x,base,stop,step,startcode) in enumerate([(177.,-213.,382.,23.251,83),(208.,-144.,380.,27.5,129),(256.,-215.,490.,37.76,62),(327.,-234.,612.,41.,191),(456.,-193.,709.,66.,230)]):
  for j,y in enumerate(np.arange(base,stop,step)):
   if abs(y)<step*.52+13 or j%9==2:continue
   w=step*rz.uniform(.736,.917);d=min(21.341+i*3,step*.86)
   stories=rz.choice([6,7,7,7,8,9,9,10,10,11,12,12,13,14])
   if 140<x<237 and -20<y<60:stories=6
   shade=['post','slab','slab','glass','post'][(i*3+j)%5]
   if i==4:stories+=3
   a=.0 if j%3 else pi
   civic((x+rz.uniform(-1.273,1.273),y,2.669),a,j+startcode,w,d,stories,shade,True,(j+i*3)%8+8 if j%5==3 and i<2 else None)
 for j,(x,y,w,d,h,k) in enumerate([(-114.,-204.,22.,19.,9,242),(-114.,-163.,29.,17.,11,243),
  (-112.,-121.,37.,17.,13,247),(-113.,-89.,18.,25.,8,246),(-112.,-66.,20.,15.,5,245),(-118.,-38.,23.,25.,10,249),
  (-118.,33.,22.,25.,11,251),(-116.,62.,28.,17.,8,253),(-118.,98.,34.,26.,8,258),(-113.,141.,32.,22.,13,262),
  (-115.,172.,21.,21.,8,268),(-119.,221.,45.,29.,11,273),(-121.,277.,39.,29.,12,285),(-122.,362.,36.,27.,9,291)]):
  civic((x,y,2.668),pi,k,w,d,h,'post' if j%2 else 'slab',True)
 for x,y,w,d,h,n in [(174.,455.,53.,31.,13,301),(209.,445.,31.,29.,16,303),
     (613.,428.,74.,48.,16,304),(773.,671.,56.,66.,18,311),(981.,532.,41.,62.,21,305),
     (1163.,729.,57.,46.,13,313),(1325.,815.,39.,54.,30,306),(1421.,814.,66.,48.,19,308)]:
  civic((x,y,2.679),0.,n,w,d,h,'glass' if n%3==0 else 'slab')
def build():
 bridge()
 with group('隅田川テラス'):
  sea_wall();bridgeheads();boathouse()
  surface=river.basin('S')
 with group('東駒形と吾妻橋'):
  viaduct();azuma();asahi();honjo()
  # The municipal district continues north of the low Asahi hall with a stepped civic skyline.
  civic((144.7,339.6,2.669),.0,372,44.591,25.219,20,'post',False)
  civic((142.8,381.2,2.68),.0,351,26.107,21.474,9,'glass')
  civic((137.2,420.1,2.682),.0,316,27.471,18.616,7,'slab')
  for j in range(6):
   civic((135.8,493.1+j*36.329,2.67),.0,321+j,28.164,22.467,[9,14,8,6,11,10][j],'slab')
 tower=oshiage.build()
 return tower,surface

