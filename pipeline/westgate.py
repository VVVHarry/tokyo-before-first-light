"""KK02 west gate and connected former shop. West is negative X.
Dimensions in metres. The view of the turnstiles is along the actual access route."""
from form import *
from finishes import *
from stationworks import latch,panel,fluorescent,clock,board,alarm,fire,speaker,luminaire,tv
from automat import vendor,recycle
from deck import service_grill,knurl
palette.update({
 '西口支柱':('a6b9b7',.325,.24,.064,'paint'),
 '西口腰壁':('658882',.395,.018,.059,'paint'),
 '西口壁':('cec2a7',.56,.019,.0,'lining'),
 '赤い帯':('c96884',.266,.084,.167,'enamel'),
 '桃色':('d3768a',.269,.137,.241,'abs'),
 '鋳鉄':('3b3834',.425,.253,.057,'iron'),
 '看板':('171e27',.316,.284,.147,'paint'),
 '空色':('296ca2',.291,.16,.179,'paint'),
 '珊瑚':('a33a45',.244,.138,.183,'abs'),
 '裁断':('e0b623',.313,.147,.047,'abs'),
 'ケイカル':('b6afa0',.534,.006,0.,'lining'),
 'しっくい':('afa58e',.586,.001,0.,'stone'),
 '筐体':('7e8385',.259,.821,.037,'hairline'),
 '鈍黒':('393e3e',.312,.139,.15,'abs'),
 '古銅':('594b37',.369,.588,.097,'steel'),
 'ドア木':('5b4032',.449,.136,.065,'paint'),
 '暗赤':('784432',.428,.153,.043,'paint'),
 '赤庇':('ab422f',.52,.044,.045,'cloth'),
 '照灰':('cac7b8',.291,.083,.126,'abs')
})
FLOOR=.072
def turnstile(j):
 a=Shape('自動改札機 '+str(j+1))
 # Folded back sheet, equipment chest and two differently keyed ends.
 a.box((0,0,.041),(1.798,.299,.078),'gasket',.009)
 a.box((0,0,.102),(1.756,.306,.096),'mild',.013)
 a.box((0,0,.412),(1.718,.286,.579),'筐体',.024)
 a.box((0,0,.773),(1.759,.294,.293),'piano',.041)
 a.box((0,0,.881),(1.688,.266,.097),'blackpaint',.035)
 a.box((0,0,.727),(1.769,.301,.031),'鈍黒',.009)
 ic=j in (1,2)
 for u in [-1,1]:
  X=lambda t:t*u
  enabled=(j in [0,1,2] if u<0 else j!=0)
  upper='桃色' if ic else '鈍黒'
  sect=[(.544,.08),(.853,.08),(.943,.419),(.943,.797),(.93,.871),(.889,.921),(.845,.934),(.544,.934)]
  a.profile(Z,[(X(x),y) for x,y in sect],.289,'筐体','y')
  a.slab((X(.748),0,.817),(.421,.231),.282,.078,'鈍黒','y',8)
  a.slab((X(.838),0,.736),(.226,.273),.301,.041,upper,'y',5)
  a.slab((X(.89),0,.904),(.119,.081),.247,.036,'black','y',6)
  a.slab((X(.951),0,.454),(.246,.279),.014,.009,'black')
  a.plate((X(.959),0,.445),(.188,.244),ink('turn'+str((2 if ic else 0) if enabled else 1),1.465),'-x' if u<0 else 'x')
  a.slab((X(.954),0,.736),(.224,.222),.014,.017,'screen')
  a.plate((X(.962),0,.782),(.196,.055),ink('pink' if ic else 'ticket',.171),'-x' if u<0 else 'x')
  if not ic:
   a.box((X(.961),0,.708),(.023,.169,.048),'裁断',.006)
   a.box((X(.974),0,.712),(.014,.115,.014),'gasket',.002)
  else:
   a.plate((X(.963),0,.687),(.109,.109),ink('reader',.493),'-x' if u<0 else 'x')
  # IC contact pad and the fare screen are separately raked to the observer.
  A=.214*u
  P=lambda off:(X(.646)+off*sin(A),.0,.948+off*cos(A))
  a.slab(P(0),(.284,.238),.056,.039,'handle','z',6,rot=(0,A,0))
  a.slab(P(.031),(.25,.209),.016,.023,'選択','z',6,rot=(0,A,0))
  a.slab(P(.041),(.18,.169),.009,.022,lit('368bcc',.687),'z',5,rot=(0,A,0))
  rx=matrot((0,A,0))@matrot(-u*pi/2)
  a.plate(P(.0466),(.162,.158),ink('reader',.471),'z',rx)
  a.slab((X(.287),0,.943),(.192,.19),.035,.015,'gasket','z')
  a.plate((X(.287),0,.962),(.127,.169),ink('touch',.459),'z',rot=-u*pi/2)
  a.slab((X(.289),0,.966),(.139,.179),.005,.006,'pane','z')
  for f in [-1,1]:
   a.box((X(.361),f*.146,.427),(.626,.013,.521),'mild',.006)
   a.box((X(.361),f*.151,.427),(.614,.014,.511),'筐体',.004)
   for ux in (-1,1):latch(a,(X(.361+ux*.273),f*.16,.658),'y',f,.008)
   for i in range(3):
    a.slab((X(.131+.271*i),f*.155,.773),(.077,.042),.018,.016,'gasket','y',4)
    a.cyl((X(.131+.271*i),f*.169,.773),.009,.009,'screen','y',10)
   a.box((X(.728),f*.151,.478),(.112,.037,.449),'鈍黒',.021)
   a.box((X(.726),f*.173,.487),(.103,.017,.392),'桃色' if ic else 'ケイカル',.006)
   a.cyl((X(.812),f*.153,.612),.018,.038,'polish','y',12)
  a.box((X(.133),0,.953),(.058,.205,.028),'mild',.007)
  a.box((X(.132),0,.97),(.013,.175,.011),'greenled' if enabled else 'redled',.004)
 return a
def machine(i):
 # Ticket machine, front +X. Console, sloping screen, coin trays and protective dividers.
 b=Shape('券売機 '+str(i+1));brand='空色' if i else '珊瑚'
 b.box((0,0,.815),(.693,.762,1.629),'扉炭',.011)
 b.box((.351,0,.399),(.018,.756,.665),'筐体',.005)
 for f in (-1,1):
  b.box((.379,.345*f,1.031),(.263,.059,.855),'返却',.007)
  b.box((.446,.36*f,.881),(.233,.02,.396),'mild',.003)
 b.box((.397,0,.718),(.314,.75,.095),'返却',.013)
 b.box((.431,0,1.487),(.262,.741,.219),'greybox',.013)
 b.box((.499,0,1.545),(.144,.711,.132),'扉白',.008)
 b.plate((.572,0,1.547),(.664,.124),ink('booth'+str(i),.436),'x')
 b.box((.529,0,1.425),(.027,.697,.048),'tube',.003)
 for f in (-1,1):
  b.box((.46,.281*f,1.211),(.125,.093,.443),brand,.015,r=(0,-.287,0))
 b.box((.463,0,1.224),(.088,.546,.426),'void',.018,r=(0,-.287,0))
 b.frame((.505,0,1.236),(.536,.423),.023,.018,.027,'鈍黒','x',4,rot=(0,-.287,0))
 b.plate((.51,0,1.238),(.486,.376),ink('booth_ui'+str(i),.568),'x',rot=(0,-.287,0))
 b.slab((.517,0,1.24),(.496,.387),.006,.004,'pane','x',3,rot=(0,-.287,0))
 b.box((.478,0,.923),(.189,.646,.198),'alu',.006)
 for f in (-1,1):
  b.box((.584,.16*f,.927),(.055,.285,.163),'mild',.007)
  b.box((.614,.159*f,.899),(.023,.209,.062),'handle',.004)
  b.box((.63,.165*f,.91),(.013,.168,.012),'void')
  b.box((.628,.159*f,.889),(.015,.159,.008),'greenled',.002)
  b.plate((.613,.157*f,.973),(.134,.041),ink('vending_bill' if f>0 else 'ticket'),'x')
 b.box((.52,0,.73),(.384,.741,.032),'hardtray' if 'hardtray' in palette else 'silver',.006)
 b.box((.615,.13,.765),(.149,.248,.041),'鈍黒',.011)
 b.cyl((.604,.131,.779),.069,.028,'screen','z',18)
 for f in (-1,1):b.box((.521,.34*f,.827),(.266,.012,.194),'alu',.006)
 b.box((.58,0,.664),(.233,.538,.094),'扉炭',.005)
 for g in [-1,1]:
  b.box((.658,g*.127,.658),(.119,.219,.061),'ivory',.007)
  b.box((.721,g*.127,.661),(.011,.164,.029),'screen')
  b.box((.716,g*.127,.639),(.035,.184,.009),'裁断')
 b.box((.353,0,.2),(.02,.718,.056),'mild',.005)
 return b
def counters():
 x=-10.927
 b=Shape('駅務室 外壁')
 for y,w in [(-44.39,.21),(-43.14,.18),(-40.599,.223),(-39.11,2.852)]:
  for z,d,m in [(.364,.69,'西口腰壁'),(1.949,2.478,'西口壁'),(3.271,.526,'庇')]:
   b.box((x,y,z),(.349,w,d),m,.009)
  b.box((x-.177,y,.076),(.014,w,.073),'mild')
 # Recess, high fare map and consoles close to the ticket gate.
 b.box((x+.45,-41.876,1.758),(.464,2.43,3.417),'mild',.014)
 b.box((x,-41.865,2.786),(.361,2.474,1.316),'西口壁',.004)
 b.box((x,-41.865,.273),(.36,2.454,.433),'西口腰壁')
 b.box((x-.087,-41.875,1.156),(.091,2.316,1.45),'筐体',.007)
 panel(b,(x-.192,-41.867,2.243),(2.319,.937),'ticketmap',-1,.101,'mild',.298,True,True)
 for j in range(2):
  p=(x+.114,-42.399+1.003*j,FLOOR+.046)
  machine(j).finish(p,pi)
  b.box((x-.343,p[1],.109),(.528,1.003,.113),'kerb',.004)
 b.box((x-.436,-41.882,.831),(.359,2.238,.056),'silver',.0026)
 b.box((x-.589,-41.879,.819),(.071,2.235,.065),'mild',.006)
 # Ticket office, jambs, sash, inner desk and communication plate.
 y=-43.764
 b.box((x,y,.446),(.307,1.132,.811),'西口腰壁')
 b.box((x,y,.898),(.57,1.177,.083),'satin',.007)
 b.box((x,y,2.746),(.33,1.162,1.502),'西口壁')
 b.frame((x-.087,y,1.476),(1.146,1.138),.127,.018,.051,'西口支柱')
 b.slab((x-.092,y,1.538),(1.012,.911),.011,.006,'storeglass')
 b.box((x-.117,y,1.548),(.062,.023,.946),'satin',.002)
 b.box((x-.135,y,1.084),(.084,1.102,.037),'alu',.004)
 b.box((x-.043,y,.965),(.063,.157,.115),'rubber',.007)
 b.plate((x-.105,y+.264,1.58),(.267,.454),ink('stationnotice'),'-x')
 b.cyl((x-.123,y-.252,1.427),.082,.071,'satin','x',19)
 for i in range(8):b.cyl((x-.161,y-.252+.037*cos(i*T/8),1.426+.037*sin(i*T/8)),.007,.004,'void','x',8)
 panel(b,(x-.171,y,2.187),(1.029,.26),'office',-1,.061,'mild',.597,True)
 b.box((x+.813,y,.871),(1.423,1.172,.067),'birch',.007)
 b.box((x+.483,y,1.209),(.168,.617,.384),'blackmail',.021)
 b.box((x+.59,y,1.146),(.068,.426,.256),'screen',.011)
 b.box((x+.496,y,.973),(.089,.117,.202),'mild',.013)
 b.box((x+1.008,-42.012,3.257),(2.569,5.217,.107),'天井')
 b.box((x+2.163,-41.732,1.756),(.134,5.618,3.47),'wall')
 b.box((x+1.181,-44.362,1.465),(2.241,.135,2.794),'西口壁')
 b.box((x+1.061,-44.438,1.52),(1.906,.024,.919),'storeglass',.008)
 b.box((x+1.061,-44.47,1.015),(2.211,.285,.069),'satin',.007)
 b.box((x+.877,-41.577,1.184),(.678,1.679,2.19),'greybox',.006)
 for j in range(8):
  b.box((x+.508,-41.577,.355+j*.224),(.106,1.597,.203),'ivory',.004)
  b.box((x+.446,-41.59,.341+j*.224),(.045,.233,.041),'inox',.001)
 fluorescent(b,(x+1.187,-43.12,3.132),1.986,True,False,2.396)
 panel(b,(x-.181,-39.998,1.57),(.549,.933),'stationnotice',-1,.033,'alu',0.,True)
 panel(b,(x-.181,-39.338,1.571),(.493,.855),'notice',-1,.031,'alu')
 panel(b,(x-.181,-39.984,2.246),(.537,.271),'nosmoke',-1,.036,'alu')
 b.box((x-.203,-40.37,1.595),(.064,.043,3.127),'西口支柱',.005)
 b.finish()
def entry_x():
 for j,y in enumerate([-47.859,-46.933,-46.021,-44.998]):
  turnstile(j).finish((-9.497,y,FLOOR))
 board(-8.811,-46.337,2.496,1.66,.436,'boothdir','westout',3.479,'mild',.134,.718,True,pi*1.5)
 clock((-10.364,-46.847,2.887),.524,3.478,pi*1.5,'K',-414)
 counters()

from ironwork import *
def access():
 # Pavement, trench and internal stair run. 7 x 147.6 mm risers to the west platform.
 z=FLOOR
 a=Shape('西口 敷居・動線')
 a.box((-10.411,-44.061,-.067),(6.094,13.124,.256),'form')
 a.box((-9.892,-44.016,.031),(4.919,13.164,.082),'floor',.003)
 # Narrower strip along the frontage is exposed to rain.
 a.box((-12.493,-44.029,.042),(1.612,13.231,.057),'tarmac',.003)
 for y in [-50.201,-48.887,-44.885,-42.788,-40.707,-38.625]:
  a.box((-12.041,y,.071),(1.942,.007,.003),'grout')
 a.box((-12.019,-44.04,.071),(.007,12.872,.003),'grout')
 for i in range(7):
  dh=(1.105-z)/7
  x=-8.391+(i+.5)*.316
  a.box((x,-46.361,z+(i+1)*dh*.5),(.316,3.343,(i+1)*dh),'brushed',.003)
  a.box((x-.081,-46.36,z+(i+1)*dh-.001),(.151,3.305,.005),'kerb')
  a.box((x-.115,-46.361,z+(i+1)*dh+.001),(.056,3.301,.004),'slip',.001)
  for k in range(3):
   a.box((x-.143+k*.006,-46.36,z+(i+1)*dh+.003),(.003,3.301,.004),'silver')
 for f in [-1,1]:
  u=-46.361+1.662*f
  a.profile((0,u,z),[(-8.394,0),(-6.139,0),(-6.139,1.247),(-8.394,.201)],.079,'cement','y')
  pts=[(-8.723,u,z),(-8.353,u,z),(-6.203,u,1.105),(-5.89,u,1.105)]
  for x,q,h in pts:
   a.cyl((x,q,h+.414),.021,.847,'satin','z',14)
   a.cyl((x,q,h+.024),.058,.048,'alu','z',13)
  for r in [.633,.847]:a.pipe([(x,q,h+r) for x,q,h in pts],.022,'inox',12,.19)
  a.box((-7.169,u,z+.412),(2.149,.059,.695),'brushed')
 # Standing markers, two lines of yellow tactiles and access to the fare machines.
 for x,y,n,mode,rot in [(-14.469,-46.133,14,'bar',-pi/2),(-11.984,-46.67,17,'bar',0),(-12.287,-42.76,4,'stud',0),(-11.685,-42.76,4,'stud',0),(-10.671,-46.349,3,'stud',0),(-8.581,-46.349,3,'stud',0),(-5.806,-46.349,3,'stud',0)]:
  a.add(knurl('K',mode,n,1 if x<-12.3 else 0),(x,y,z if x<-6.1 else 1.105),rot)
 a.finish()
def booth_shell():
 b=Shape('旧西口 瓦棒・桁')
 g=Shape('西口 鉄骨')
 crest=rubbed('西口 雨樋・破風','a7a99e','594738','run',.46,.847)
 pale=rubbed('西口 鋼柱','a7bcb8','6b5442','base',.38,.841)
 # Outer canopy and beam web continue past the charging bay. Welded I-profiles sit on concrete footings.
 for i,y in enumerate([-49.421,-43.16,-37.639]):
  x=-11.931
  g.box((x,y,.148),(.324,.316,.194),'束石',.009)
  g.box((x,y,.246),(.301,.286,.021),'weld',.003)
  studs(g,(x,y,.253),2,2,(.231,.21),.014,'bolt','z')
  col=Shape('古柱 '+str(i))
  girder(col,Z,(0,0,3.353),(.174,.169),pale,.013)
  for u in [-1,1]:col.box((u*.067,0,1.677),(.039,.156,3.353),'西口支柱',.004)
  col.box((0,0,.119),(.199,.199,.246),pale,.004)
  for u in [.084,2.239,2.478,3.064,3.266]:
   col.box((0,0,u),(.199,.213,.039),'庇' if u<3 else 'gi',.003)
   for f in [-1,1]:col.cyl((-.104,.079*f,u),.008,.014,'bolt','x',6)
  col.finish((x,y,.252))
  g.box((x,y,3.561),(.301,.339,.04),'西口支柱',.003)
  girder(g,(x-.318,y,3.616),(-7.18,y,3.707),(.147,.212),'コラム',.011)
  for s in [-1,1]:
   g.box((x+s*.15,y,3.59),(.264,.257,.162),'西口支柱',.0044)
   studs(g,(x+.144*s,y-.132,3.577),2,2,(.117,.091),.013,'bolt','-y')
  if i==1:
   g.plate((x-.091,y,1.753),(.134,.413),ink('address'),'-x')
   down(g,[(x+.133,y+.063,3.792),(x+.137,y+.086,3.244),(x+.122,y+.114,2.863),(x+.132,y+.116,.239),(x+.166,y+.155,.115)],.038,'硬質管')
 for x in [-12.123,-11.704,-10.663,-9.41,-8.116,-7.28]:
  girder(g,(x,-50.321,3.627),(x,-37.301,3.627),(.11,.139),'庇',.009)
 girder(g,(-11.913,-50.305,3.503),(-11.913,-37.436,3.503),(.157,.282),'西口支柱',.012)
 # Main sign hung below the folded edge, slightly forward of the row of uprights.
 board(-12.064,-44.654,3.014,3.824,.696,'K_west',top=3.459,cover='看板',depth=.201,power=.913,rot=-pi/2)
 luminaire('駅名灯 下面',(-12.085,-44.664,2.648),1.269,(.094,3.528),(.871,.929,1.))
 # Fascia flutes are visible from below. The panels have real laps and two rolled edges.
 corrugated(b,(-9.751,-43.855,3.837),13.117,5.519,crest,.168,.078,'x',(0,-.019,0))
 b.box((-12.381,-43.818,3.682),(.107,13.135,.149),'庇',.006)
 eaves(b,(-12.241,-50.332,3.776),(-12.241,-37.409,3.776),.074,'亜鉛')
 b.box((-9.879,-50.318,3.719),(5.17,.099,.196),'庇',.004)
 b.box((-9.742,-37.391,3.692),(5.33,.089,.176),'亜鉛',.008)
 for x in [-11.191,-9.731,-8.147]:
  for j in range(5):
   y=-49.075+2.472*j
   if x>-9.85 and y>-44.:continue
   fluorescent(b,(x,y,3.338-.032*(j%2)),2.271,True,(j+1)%3>0,2.796)
   for s in (-1,1):
    b.box((x,y+s*.878,3.484),(.036,.037,.341),'greybox',.003)
 # Hanging placard blank on street side, and wiring beside the roof beam.
 b.box((-11.865,-40.859,2.902),(.117,2.421,1.027),'mild',.007)
 for j in range(4):
  y=-41.759+.6*j
  b.box((-11.928,y,2.902),(.026,.594,.998),'station',.004)
  b.box((-11.946,y,2.902),(.016,.55,.952),'暗赤' if j==1 else '古銅',.003)
  b.plate((-11.79,y,2.906),(.537,.879),ink('poster%02d.jpg'%(j+3)),'x')
 for v in range(5):
  hanger_wire(b,(-11.676+.039*v,-49.913,3.611),(-11.686+.039*v,-43.212,3.602),.214+.008*v,.0135)
  hanger_wire(b,(-11.728+.047*v,-43.212,3.602),(-11.726+.047*v,-37.59,3.621),.157+.014*v,.0116)
 # Service conduit at the back, cabinet, narrow out-of-hours shutter and wall at platform return.
 b.box((-9.563,-49.364,1.866),(3.92,.183,3.611),'西口壁',.013)
 b.box((-9.563,-49.264,.421),(3.927,.059,.719),'西口腰壁',.002)
 panel(b,(-10.34,-49.151,1.467),(.491,.673),'notice',-1,.031,'silver')
 b.box((-8.333,-49.247,1.467),(.922,.085,1.542),'white',.009)
 b.plate((-8.333,-49.201,1.467),(.863,1.437),ink('poster08.jpg'),'y')
 b.box((-8.096,-48.773,2.724),(.101,1.077,1.215),'station')
 b.plate((-8.151,-48.773,2.726),(.897,.841),ink('stationnotice'),'-x')
 b.box((-8.01,-44.541,2.7),(.189,.184,1.761),'西口支柱')
 b.box((-8.031,-45.262,3.352),(.147,6.416,.173),'西口支柱')
 fire((-10.875,-48.937,.072),-1)
 tv((-11.182,-48.612,3.207),2.586,.371)
 speaker((-11.28,-45.739,3.146),-1.38,.291,.416)
 g.finish();b.finish()
def station_annex():
 b=Shape('駅舎北 待避・連絡扉')
 y=-38.176
 b.box((-9.517,-37.098,1.911),(3.417,1.16,3.846),'西口壁',.012)
 b.box((-9.668,-39.198,3.617),(3.162,5.27,.216),'ケイカル')
 b.box((-10.66,-39.273,1.69),(.687,4.72,3.281),'西口壁')
 b.box((-11.03,-39.271,.379),(.069,4.639,.794),'西口腰壁')
 b.box((-11.081,y,1.134),(.124,1.151,2.13),'西口支柱',.008)
 b.frame((-11.144,y,1.134),(1.144,2.131),.057,.011,.031,'alu')
 b.box((-11.161,y-.402,1.038),(.057,.043,.223),'satin',.005)
 b.plate((-11.157,y,1.739),(.253,.435),ink('notice'),'-x')
 b.box((-11.452,-38.712,2.373),(1.458,2.826,.129),'空色',.016)
 for u in [-39.977,-39.781,-37.421]:
  b.beam((-11.226,u,2.064),(-11.862,u,2.312),(.031,.04),'gi')
 b.box((-11.501,-38.783,.031),(1.32,2.561,.096),'brushed',.008)
 b.finish()
 inst('駅前 白自販機',vendor(2),(-11.184,-38.616,.081),pi)
 recycle((-11.283,-37.673,.081),pi)

def awning(x,y,z,w,canopy,front,small=0):
 b=Shape('巻上げテント 武藤商店')
 # Fixed rectangular steel perimeter, roof pitches to the street; sag between pipe hoops.
 width=w;segments=6;X=lambda r:x-r;theta=.249
 for i in range(segments+1):
  v=y+width*(i/segments-.5)
  b.pipe([(x,v,z+.609),(X(1.054),v,z+.551),(X(1.226),v,z+.031),(x,v,z-.009)],.019,'鋳鉄',8,.053)
  b.box((X(.052),v,z+.124),(.104,.044,1.099),'weld',.004)
  for u in (-.344,.499):b.cyl((X(.117),v,z+u+.117),.012,.028,'bolt','x',6)
  if i==segments:continue
  grid=[]
  for j in range(5):
   f=j/4;row=[]
   for k in range(13):
    s=k/12.
    row.append((X(1.084*(1-f)),v+s*width/segments,z+.579+.083*f-.022*sin(f*pi)*sin(s*pi)))
   grid.append(row)
  b.patch(grid,canopy,True)
 # The front valance is stitched at intervals. Raised printing follows this changing cross-section.
 def sheet(offset):
  out=[]
  for j in range(7):
   t=j/6;row=[]
   for q in range(8*segments+1):
    f=q/(8*segments)
    sag=.0135*sin(f*segments*pi)**2
    u=1.238-.154*t+offset-sag*sin(pi*t)
    row.append((X(u),y+w*(.5-f),z+.007+.574*t-.51*sag*(1-t)))
   out.append(row)
  return out
 b.patch(sheet(0.),front,textured=False)
 b.patch(sheet(.0017),ink('awning',alpha=True,r=.529),textured=True)
 for j in range(segments+1):
  v=y+w*(j/segments-.5)
  b.rod((X(1.241),v,z+.017),(X(1.088),v,z+.575),.0044,'暗赤',7)
 for q,h in [(1.24,z+.009),(1.082,z+.578)]:b.rod((X(q),y-.5*w,h),(X(q),y+.5*w,h),.009,'赤庇',9)
 for f in [-1,1]:
  v=y+w*.5*f
  outline=[(X(1.24),z+.013),(X(1.084),z+.577),(X(.031),z+.652),(X(.026),z-.011)]
  b.profile((0,v,0),outline,.012,front)
  b.rod((X(1.213),v,z+.007),(x,v,z-.008),.009,'暗赤',9)
  b.beam((x,v,z-.107),(X(1.095),v,z-.089),(.062,.041),'暗赤',.006)
 b.box((x-.373,y,z+.551),(.781,w,.036),'暗赤',.003)
 b.box((X(.572),y,z+.115),(.142,w-.08,.201),'溝',.014)
 b.finish()
def curtain(b,p,w,h,nz=8,folds=12,mat='断熱'):
 x,y,z=p
 rows=[[(x+.026*sin(T*j/6)+.014*sin(T*j/9)*r/nz+.009*sin(r*pi/nz),y+w*(j/(folds*6)-.5),z+h*(r/nz-.5)+.013*cos(j*2.414)*(1-r/nz)**3) for j in range(6*folds+1)] for r in range(nz+1)]
 b.patch(rows,mat,True)
def sash(b,p,wh,thick=.076,frame='古銅',f=-1,split=2,curtains=False):
 x,y,z=p;w,h=wh;X=lambda q:x+f*q
 b.frame(p,(w,h),thick,.004,.043,frame,'x',3)
 for j in range(split):
  w0=(w-.067)/split+.031;y0=y+(j+.5-split/2)*(w0-.031)
  u=(-1 if j%2 else 1)*.022
  b.frame((X(u),y0,z),(w0,h-.061),.036,.004,.033,frame,'x',3)
  b.frame((X(u),y0,z),(w0-.052,h-.117),.028,.003,.009,'rubber','x',3)
  b.slab((X(u),y0,z),(w0-.063,h-.126),.007,.004,'storeglass','x',3)
  if curtains:curtain(b,(X(u-.146),y0,z),w0,h-.051,folds=10+j)
  b.box((X(u+.022),y0+(w0*.5-.018),z-.035),(.031,.025,.117),frame,.003)
 b.box((X(.028),y,z-h*.5-.018),(.143,w+.055,.041),frame,.006)
def tobacco_shop():
 from planting import pot
 b=Shape('北品川一丁目 商店・二階')
 x=-10.997;y=-52.941;W=5.964
 wall=rubbed('外板 焼き付け塗装','8c573e','593529','run',.427,.641)
 canvas=rubbed('商店 天幕 退色','bb523e','703827','run',.571,.336)
 # Two upper rooms, bearing studs underneath the eaves and a set-back doorway.
 b.box((-9.104,y,.009),(4.457,W,.128),'brushed',.007)
 b.box((-9.042,y,2.911),(4.264,W,.229),'ドア木',.012)
 b.box((-9.042,y,5.868),(4.364,W,.191),'ドア木',.009)
 for g in (-1,1):
  v=y+(W*.5-.057)*g
  b.box((-9.038,v,2.952),(4.184,.113,5.856),wall,.003)
  for j in range(17):
   b.box((-11.037+j*.243,v+g*.059,4.44),(.017,.031,2.79),'暗赤',.001)
 b.box((-7.263,y,3.05),(.181,W,5.844),'しっくい')
 b.box((-8.107,y,1.77),(1.613,W-.163,3.38),'ドア木')
 b.box((-10.177,-54.787,1.381),(1.453,2.016,2.711),'white')
 b.box((-10.041,-50.923,1.392),(1.802,1.87,2.831),'ドア木')
 for v in [-50.124,-50.762,-51.977,-53.863,-55.828]:
  b.box((x,v,1.433),(.189,.141,2.743),'古銅',.007)
  b.box((x-.047,v,.235),(.173,.152,.357),'kerb',.006)
 b.box((x+.033,y,2.57),(.193,W-.191,.613),'暗赤',.007)
 b.box((x-.109,y,2.207),(.253,W-.216,.189),'greybox',.009)
 # Hinged two-panel door, metal grille, notice and a short hung shop sign.
 sash(b,(x+.145,-52.924,1.197),(1.811,2.134),.123,'古銅',-1,2)
 b.box((x-.057,-52.061,1.185),(.238,.169,2.01),'ドア木',.014)
 b.box((x+.063,-52.939,.278),(.05,1.803,.315),'古銅',.009)
 b.pipe([(x-.017,-52.857,.833),(x-.104,-52.857,.905),(x-.104,-52.857,1.287),(x-.017,-52.857,1.352)],.016,'silver',12,.047)
 for z in [.824,1.363]:b.cyl((x+.012,-52.857,z),.029,.141,'satin','x')
 b.box((x-.128,-52.306,1.579),(.023,.406,.139),'ドア木',.004)
 b.plate((x-.14,-52.306,1.576),(.399,.133),ink('closed'),'-x')
 b.pipe([(x-.118,-52.489,1.641),(x-.121,-52.306,1.779),(x-.122,-52.117,1.641)],.003,'銅',7,.013)
 b.box((x+.051,-53.238,1.694),(.014,.431,.132),'blackpaint',.004)
 b.plate((x+.043,-53.238,1.694),(.419,.118),ink('hours'),'-x')
 b.plate((x-.148,-52.037,1.217),(.169,.128),ink('age_notice'),'-x')
 curtain(b,(x+.409,-53.446,1.247),.665,1.974,folds=9,mat=chip('7f8890',.652,kind='cloth'))
 curtain(b,(x+.409,-52.304,1.248),.485,1.969,folds=8,mat=chip('919696',.672,kind='cloth'))
 shutters(b,(x+.048,-54.824,.085),1.879,2.034,'ケイカル')
 # Inside, shop counter/stock runs back into the shuttered recess, including the blind angle.
 b.box((-9.306,-53.107,.503),(.667,1.59,.903),'walnut',.011)
 b.box((-9.334,-53.074,.987),(.721,1.619,.064),'birch',.006)
 for l in range(5):
  b.box((-9.407,-52.128,1.06+l*.224),(1.663,.36,.022),'birch',.002)
  for h in range(9):
   b.box((-10.094+h*.151,-52.149,1.143+l*.224),(.114,.32,.146),['暗赤','断熱','mild','paper','古黄'][(13*l+h)%5],.003)
 b.box((x-.401,-51.367,.043),(.917,1.316,.092),'wetcon',.005)
 b.box((x-.173,-50.522,1.179),(.469,.431,2.238),'ドア木',.008)
 b.box((x-.401,-50.526,1.391),(.041,.418,1.522),'satin',.004)
 b.box((x-.429,-50.529,1.392),(.018,.349,1.492),'gasket',.003)
 b.plate((x-.443,-50.524,1.773),(.304,.467),ink('pickup'),'-x')
 # Faceted timber rainscreen, top-storey windows and a rack for flower pots.
 for v,w in [(y+W/2-.546,1.094),(y-W/2+1.299,2.599)]:
  b.box((x+.026,v,4.432),(.128,w,2.87),wall,.005)
 for z,L in [(3.128,.469),(5.431,.911)]:
  b.box((x+.031,y,z),(.127,W,L),wall,.004)
 for i in range(30):
  v=y+(i-14.5)*.193
  for z,H in ([(5.432,.912),(3.122,.443)] if -53.382<v<-51.081 else [(4.426,2.809)]):
   b.box((x-.025,v,z),(.026,.016,H),wall,.0014)
 sash(b,(x-.045,-52.186,4.193),(2.341,1.681),.136,'古銅',-1,2,True)
 b.box((x-.199,-52.18,5.074),(.488,2.561,.049),'古銅',.006)
 shutters(b,(x-.189,-51.615,3.359),1.107,1.648,'古銅',-1,.022,.047,False)
 b.box((x-.229,-52.197,3.356),(.397,2.456,.041),'ドア木',.004)
 for n in range(17):
  y0=-53.326+n*.142
  b.cyl((x-.409,y0,3.566),.0077,.393,'古銅','z',8)
 for z in (3.383,3.761):
  b.cyl((x-.409,-52.188,z),.016,2.433,'古銅','y',10)
  for s in [-1,1]:b.rod((x-.426,-52.188+1.196*s,z),(x-.023,-52.188+1.196*s,z),.014,'古銅',9)
 for j in range(7):
  pot((x-.223,-53.075+j*.282,3.382),.42+.077*(j%3),'bush' if j in (1,6) else 'grass' if j==4 else 'empty',184+j)
 for i in range(2):corrugated(b,(-9.033,y+(-1 if i==0 else 1)*1.478,6.377),4.684,3.387,'古銅',.316,.024,u='y',R=((.344 if i==0 else -.344),0,0))
 b.cyl((-9.053,y,6.974),.073,4.708,'古銅','x',11)
 down(b,[(x-.158,-50.069,5.925),(x-.158,-50.069,5.678),(x-.123,-50.073,2.691),(x-.157,-50.059,1.94),(x-.166,-50.051,.091)],.044,'古銅')
 for n in range(3):
  hanger_wire(b,(x-.189,-50.484+n*.05,5.794),(x-.182,-50.842+n*.019,2.306),.123,.006,'wire',12,.191+n*.053)
 b.finish()
 awning(x-.031,y,2.081,W+.082,canvas,canvas)
 inst('白自販機',vendor(1),(-11.133,-51.387,.095),pi)
 pot((-11.752,-50.405,.077),1.16,'spike',237)
 pot((-11.471,-52.019,.076),.791,'grass',227)
 pot((-11.364,-53.864,.076),1.,'bush',4418)
def build():
 with group('北品川 西口'):
  entry_x();access();booth_shell();station_annex()
 with group('武藤商店 前'):
  tobacco_shop()

