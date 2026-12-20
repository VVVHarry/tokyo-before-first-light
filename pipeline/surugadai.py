"""御茶ノ水、湯島、外神田。Mixed river front, setbacks, service roads and the skyline."""
from district import *
from roadhardware import loops,sidewalk,curb
from utility import streetlamp,run_cables
from terrace import house
from canopy import tree,shrubs
from permanent import insulator
from stationworks import panel
import ochanomizu,marunouchi_bridge,palisade,hijiri,river,fleet
def north_bank():
 a=Shape('湯島 高低差と生活道')
 # Upper service road, independent shelf for the narrow plots. Their garden steps overlook the river.
 a.box((-50.121,75.,.433),(11.157,317.,.089),'asphalt')
 a.box((-43.008,76.,.452),(3.862,314.,.176),'brushed')
 a.box((-56.494,76.,.469),(2.121,314.,.178),'点検道')
 a.box((-38.779,87.827,-.677),(5.796,128.398,2.382),'brushed')
 a.box((-38.721,89.177,.547),(5.983,125.734,.118),'kerb')
 a.box((-35.934,88.178,.737),(.248,127.72,.449),'欄干石',.013)
 for y in np.arange(-75.,232.,4.871):a.box((-50.219,y,.481),(.149,2.511,.007),'路面白')
 for x in [-45.321,-54.751]:a.box((x,73.,.481),(.143,311.,.007),'路面白')
 for i,y in enumerate(np.arange(-17.,144.,19.522)):
  streetlamp(a,(-44.328,y,.535),6.137,1,i%5!=1,0.,1.736)
  if i%3!=1:loops(a,-44.517,y+1.132,.539,y+12.312,.878,spacing=2.20)
 for y in [17.51,53.614,103.147,132.88]:
  for j in range(7):
   a.box((-53.552+j*1.221,y,.483),(.619,2.944,.012),'路面白')
 from kawabata import service
 service(a)
 a.finish()
 run_cables([(-43.911,t) for t in [-15.551,6.457,25.382,48.977,69.942,91.439,110.75,133.95,153.87]],.551,pi,2,9,False,-1.)
 import yushima
 yushima.parcels()
 for x,yy,w,d,h,k,i,bn in [
   (-65.67,-5.,23.,16.,12,'post',53,None),(-64.92,18.21,17.8,14.25,7,'slab',74,0),
   (-71.337,44.92,28.415,23.,13,'glass',14,None),(-65.832,69.18,14.,15.,10,'post',35,1),
   (-66.33,86.04,13.4,15.55,7,'slab',62,None),(-68.634,104.6,18.61,20.,11,'slab',29,4),
   (-75.43,127.4,22.86,19.,10,'glass',22,18),(-77.13,150.5,17.8,17.,7,'post',37,None)]:
  civic((x,yy,.449),pi,i,w,d,h,k,False,None,bn)
 # Set-back row and tower blocks to the north.
 for x,yy,w,d,h,k,i in [
   (-104.,3.,39.,28.,13,'slab',16),(-96.,45.,35.,23.,19,'glass',84),
   (-109.,79.,23.,41.,15,'slab',38),(-101.,111.,32.,21.,11,'post',61),
   (-102.,152.,40.,28.,16,'post',24),(-56.,246.,15.,16.,9,'glass',28),
   (-80.,270.,19.,18.,12,'post',27),(-114.,294.,39.,36.,21,'slab',33)]:
  civic((x,yy,.432),pi,i,w,d,h,k,True,1 if i==27 else None)
def city():
 # The covered footway maintains a continuous foundation through the JR side strengthening works.
 m=oldcon('南擁壁 地衣','67695d',.823,5.34)
 b=Shape('駿河台 側道・擁壁')
 b.box((23.839,47.,-.359),(2.83,588.,.838),'brushed')
 b.box((24.226,31.,-1.113),(3.328,662.,1.837),m)
 b.box((111.,182.,-.264),(174.67,947.,.628),'cement')
 b.box((29.2,33.,.051),(8.733,518.,.134),'asphalt')
 b.box((24.083,-70.,3.211),(1.026,295.,7.364),m,.026)
 b.box((24.085,-70.,6.971),(1.111,295.,.189),'笠木',.007)
 b.box((24.101,122.,1.647),(1.097,89.3,4.814),m,.019)
 for i in range(2):
  b.cyl((23.467,-71.,1.771+i*.223),.096,284.,'硬質管','y',10)
 for y in np.arange(-212.,69.,7.162):
  b.box((23.486,y,1.857),(.266,.189,.633),'亜鉛',.009)
  b.cyl((23.504,y,2.075),.044,.296,'古灰','z',9)
  b.cyl((23.281,y,1.77),.023,.616,'銀' if '銀' in palette else 'gi','z',6)
 for i in range(9):
  y=-89.61+i*6.522
  panel(b,(23.542,y,4.387),(3.064,2.17),'poster%02d.jpg'%((i*5)%12),-1,.157,'alu',.016,False)
 for y in np.arange(-190.,222.,22.762):
  if -58.<y<-18:continue
  streetlamp(b,(25.422,y,.079),6.051,1,True,pi,1.417)
 b.finish()
 # Ground-mounted buildings flanking the side road. Gaps follow the two distinct bridge approaches.
 for x,yy,w,d,h,k,i,sign in [
   (47.,-138.,37.,26.,14,'slab',40,None),
   (48.,-86.,39.,25.,18,'glass',22,16),
   (46.833,4.59,48.282,23.,17,'glass',6,None),
   (43.58,39.73,17.019,18.91,9,'slab',14,7),
   (44.996,105.929,18.771,21.,12,'post',23,3),
   (45.639,126.741,15.43,22.,9,'post',41,None),
   (41.25,145.,14.815,15.,8,'slab',32,5),
   (47.414,165.,19.6,22.,14,'slab',39,18),
   (44.642,199.,31.1,22.,12,'glass',26,6),
   (47.1,238.,29.,25.,11,'slab',83,None)]:
  civic((x,yy,.043),0.,i,w,d,h,k,yy>136 or yy<-46,None,sign)
 for x,y,w,d,h,j in [(72.,90.,24.,21.,15,72),(71.,134.,32.,21.,18,73),(79.,177.,34.,27.,11,14),
    (72.,214.,21.,22.,16,88),(72.,261.,28.,18.,7,84),(109.,101.,27.,32.,16,77),
    (114.,145.,45.,29.,20,22),(99.,223.,23.,23.,12,27),(136.,189.,28.,29.,15,42),(104.,285.,37.,27.,13,17)]:
  civic((x,y,.038),0.,j,w,d,h,['glass','post','slab'][j%3])
 # Across the far bend, a shallower tower above each roofline keeps the district porous.
 b=Shape('外神田 遠方街路')
 b.box((-13.,387.,-.208),(308.,271.,.676),'古灰')
 b.finish()
 for j,(x,y,w,d,h,c,ad) in enumerate([
  (-69.,304.,17.2,19.,8,74,1),(-45.,302.,21.2,20.,6,37,None),
  (-34.9,278.,12.,15.,4,32,17),(-17.,284.,15.2,15.,6,35,None),
  (-21.,318.,19.5,21.,7,27,4),(36.381,282.,21.31,22.,10,51,None),
  (41.,321.,24.71,24.,8,48,5),(66.,311.,15.,24.,11,43,18),
  (-123.,363.,23.,33.,14,53,None),(-87.,376.,33.,41.,18,66,None),
  (-51.,347.,28.,28.,10,76,6),(-17.,369.,23.,30.,11,48,2),
  (37.,377.,18.,19.,12,29,None),(78.,364.,23.,24.,18,44,None),
  (131.,368.,32.,36.,13,63,None)]):
  # The streets on the far side of the bend are skew to the railway.
  # Turn complete footprints, including the cores, entrance and roof equipment.
  azimuth={1:4.3,2:-12.6,3:12.67,4:-17.54,10:7.71,11:-9.38,12:-13.71}.get(j,0)
  civic((x,y,.13),pi/2+radians(azimuth),c,w,d,h,['post','slab','glass','slab','slab'][j%5],True,None,ad)
 # Lower buildings along the line.
 y=111.07
 for j in range(6):
  w=[7.813,8.377,9.618,6.957][j%4]
  block((25.213,y,.041),0.,21+j,w,6.311,3+int(j%3==0),'m' if j in [1,4] else 'o',0,[12,None,14,6,None,7][j])
  y+=w+1.747
def jrsignal(x,y,greens=True,switch=None):
 b=Shape('三灯式出発信号機')
 b.cyl((0,0,.126),.267,.919,'brushed','z',13)
 b.cyl((0,0,.607),.23,.143,'溝','z',13)
 b.cyl((0,0,2.481),.122,3.912,'分水','z',14,.095)
 body='blackpaint'
 b.slab((0,-.157,4.18),(.583,1.352),.141,.286,body,'y',6)
 b.slab((0,-.086,4.18),(.527,1.287),.276,.257,'鉄灰','y',6)
 b.box((0,.131,4.19),(.361,.319,1.163),'cast',.087)
 for n,col in enumerate(['1fc57e','ffc53b','ff2b13']):
  h=4.18+.412*(1-n)
  b.cyl((0,-.232,h),.171,.065,'black','y',19)
  b.cyl((0,-.278,h),.134,.041,'mild','y',21)
  on=(greens and n==0) or (not greens and n==2)
  g=Graph('JR信号 '+str(y)+' '+str(n),col)
  em=g.node('Emission',0,0)
  g.put(em,Color=rgb(col),Strength=7.16 if on else .047);g.use(em)
  g.m.cycles.emission_sampling='NONE'
  if switch and n!=1:
   q=em.inputs['Strength']
   for t,l in [(switch-.065,on),(switch+.018,not on)]:
    q.default_value=7.16 if l else .036;q.keyframe_insert(data_path='default_value',frame=1+t*24)
  b.cyl((0,-.307,h),.108,.037,g.m,'y',24)
  b.ball((0,-.325,h),(.119,.032,.119),'lensglass',21,10)
  b.patch([[(.162*cos(q),-.349-.171*j-.117*j*sin(q),h+.162*sin(q)) for q in np.linspace(0,pi,20)] for j in range(2)],'blackpaint',s=True)
 for d in [-1,1]:b.cyl((.204*d,.207,1.911),.022,3.287,'亜鉛','z',8)
 for j in range(11):b.cyl((0,.207,.536+j*.288),.023,.509,'亜鉛','x',7)
 b.finish((x,y,0))
def build():
 with group('千代田と文京'):
  north_bank();city()
 with group('線路と連絡橋'):
  ochanomizu.build()
  marunouchi_bridge.build()
  jrsignal(-2.214,-9.33,True,183.62)
  jrsignal(9.692,-8.97,False)
  jrsignal(-2.086,43.872,True,190.638)
  jrsignal(-2.219,119.17,True)
 with group('神田川と河岸'):
  palisade.build();hijiri.build()
  surface=river.basin('R')
 from suspension import fine_coverage
 fine_coverage(world())
 return fleet.place('R'),surface

