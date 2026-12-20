"""丸ノ内線 神田川橋りょう. Local longitudinal coordinate is north-east to south-west.
The rail datum includes the depth of the JR ballast trough and the reinforced tunnel deck.
"""
from ironwork import *
from stationworks import *
from permanent import roadbed,insulator
from canopy import shrubs,tree,margin
from scoreboard import shots
METRO=-5.735
ORIGIN=(-21.,20.,METRO)
RZ=-pi/4
PORTAL=22.116
palette.update({
 'ガード':('b8b6aa',.371,.33,.082,'paint'),
 '橋梁灰':('71685d',.413,.516,.064,'zinc'),
 '古赤':('764533',.475,.497,.029,'iron'),
 '赤錆':('58392c',.591,.245,.022,'iron'),
 '遮音板':('aaada5',.417,.205,.072,'paint'),
 '笠木':('a3a495',.573,.019,.014,'stone'),
 '通信線':('453f37',.531,.197,.0,'dark'),
 '灯金物':('8c918c',.364,.366,.0,'zinc'),
 '澱み':('282619',.624,.0,.0,'dark'),
})
def shell():
 # Plate girders, built-up crossheads, expansion bearings and the rail-side screens.
 b=Shape('神田川橋りょう 36 m')
 side=rubbed('神田川橋りょう 鋼板の雨筋','c9c9c1','8c7a69','run',.42,.92)
 truss=rubbed('神田川橋りょう 主桁','744837','45291b','run',.509,1.23)
 for f in [-1,1]:
  x=f*3.865
  # Rounded tips of the acoustic covers and their top edge are visible against the dark river.
  outline=[(-18.,-1.33),(18.,-1.33),(18.,-.114)]
  for i in range(8):
   a=pi*.5*i/7
   outline.append((17.472+.528*cos(a),-.081+.528*sin(a)))
  for i in range(8):
   a=pi*.5+pi*.5*i/7
   outline.append((-17.472+.528*cos(a),-.081+.528*sin(a)))
  b.profile((x,0,0),outline,.108,side,'x')
  b.pipe([(x+.049*f,v,w+.011) for v,w in outline[3:]],.016,'ガード',8)
  b.box((x-.046*f,0,-1.312),(.23,35.99,.066),'橋梁灰',.008)
  b.box((x-.033*f,0,.403),(.103,34.948,.064),'遮音板',.004)
  for y in np.linspace(-17.02,17.02,17):
   b.box((x-.187*f,y,-.452),(.069,.117,1.686),'橋梁灰')
   b.beam((x-.225*f,y,.288),(x-.511*f,y,-.546),(.046,.058),'古赤')
   b.box((x-.112*f,y,-.683),(.171,.172,.777),'遮音板',.003)
   b.box((x+.0549*f,y,-.424),(.002,.007,1.641),'遮音板')
   for h in (-1.073,.291):
    b.cyl((x+.056*f,y,h),.019,.011,'gi','x',7)
  for k in [1.021,2.824]:
   girder(b,(k*f,-18.,-.924),(k*f,18.,-.924),(.471,1.023),truss,.036)
   for y in np.arange(-17.61,17.951,1.081):
    b.box((k*f,y,-.921),(.442,.027,.947),'赤錆')
    b.box((k*f,y,-.517),(.473,.242,.112),'古赤',.006)
  for y in [-17.217,17.217]:
   b.box((1.886*f,y,-1.478),(3.766,.714,.136),'古赤',.01)
   for k in (1.021,2.824):
    u=k*f
    b.box((u,y,-1.58),(.552,.663,.164),'cast',.021)
    b.box((u,y,-1.674),(.619,.7,.075),'溝',.008)
    for p in [-1,1]:b.cyl((u+.227*p,y,-1.667),.036,.13,'硬鋼','z',8)
  # A red longitudinal wiring trough, rail joints, lamps and cable trays.
  b.box((f*3.494,0,-.236),(.371,38.862,.237),'赤錆',.003)
  for d in [3.346,3.403,3.473,3.557]:
   b.cyl((f*d,0,-.097),.034,38.86,'通信線','y',7)
  for i in range(66):
   b.box((f*3.487,-19.123+i*.587,-.04),(.391,.023,.039),'橋梁灰')
  for i in range(36):
   b.box((.24*f,-17.5+i,-.218),(.427,.968,.097),'鉄灰',.011)
   b.box((f*3.112,-17.5+i,-.208),(.221,.914,.058),'古赤')
   for j in [-1,1]:
    b.cyl((f*3.11,-17.5+i+.277*j,-.173),.023,.021,'bolt','z',8)
  for i,y in enumerate([-15.136,-7.469,1.596,10.149,16.741]):
   u=3.593*f
   b.box((u,y,.131),(.103,.157,.639),'灯金物',.013)
   b.box((u,y,.447),(.158,.216,.163),'笠木',.008)
   b.box((u-.082*f,y,.448),(.012,.173,.11),'polar',.004)
  for y in [-13.002,12.907]:
   u=3.522*f
   b.box((u,y,.39),(.139,.351,1.174),'笠木',.013)
   b.box((u,y,1.018),(.222,.408,.171),'灯金物',.009)
   b.box((u,y,1.011),(.243,.339,.066),'古灰')
   b.plate((u-.072*f,y,.688),(.176,.383),ink('equip'),'-x' if f>0 else 'x')
 for j in range(29):
  y=-17.595+j*1.257
  girder(b,(-3.806,y,-.979),(3.806,y,-.979),(.155,.57),truss,.019)
  if j<28:
   for t in [-1,1]:b.beam((2.794*t,y,-1.361),(.961*t,y+1.258,-1.361),(.087,.077),'橋梁灰')
 b.box((0,0,-.486),(7.417,36.06,.155),'古赤',.006)
 b.finish()
def culvert(f):
 """Entrance pair with a thin central pier, independent haunches and deep ventilated bores.
    Local ±Y emerging under the railway and the Ochanomizu terrace respectively.
 """
 p=PORTAL;L=165.
 b=Shape('坑口 '+('淡路町方' if f==1 else '御茶ノ水方'))
 wall=oldcon('明かり口 '+str(f),'6a675f',.918,2.75)
 liner=oldcon('地下 躯体 '+str(f),'49463f',.617,4.37)
 zt=4.123
 for d in [-1,1]:
  b.box((4.004*d,p+.12,1.706),(.617,1.266,5.048),wall,.039)
  b.box((4.042*d,p+L*.5,1.655),(.587,L,4.961),liner)
  b.box((4.069*d,p+L*.5,1.113),(.626,L,.254),'古灰')
  b.box((3.509*d,p+L*.5,-.067),(.51,L,.637),'darkcon')
  # Short taper at the crown, above and beyond the rooftop condenser's swept section.
  for g in [-1,1]:
   u=d*1.86+g*1.723
   b.profile((0,p+L*.5,0),[(u+.168*g,4.154),(u-.415*g,4.152),(u+.164*g,3.518)],L,liner,'y')
  b.box((4.029*d,p-.537,1.917),(.769,.258,4.612),wall,.019)
  b.box((4.233*d,p-2.15,-1.133),(.519,4.284,2.984),wall,.027)
  b.box((3.923*d,p-2.15,-.273),(.286,4.271,.641),'brushed',.017)
  b.profile((0,p-.778,0),[(.115*d,4.368),(4.953*d,4.396),(4.953*d,4.184),(3.713*d,3.884),(2.91*d,4.108),(.834*d,4.123),(.112*d,3.541)],.578,wall)
  for i in range(5):
   u=3.614*d;h=.361+i*.116
   b.pipe([(3.583*d,17.667,.109),(3.583*d,20.383,.113+.023*i),(u,21.111,h),(u,p+L-.001,h)],.029,'cable' if i%2 else '通信線',7,.142)
  for j in range(17):
   y=p+.341+j*2.688
   b.box((3.658*d,y,.534),(.111,.063,1.263),'橋梁灰')
   b.box((3.584*d,y,.826),(.158,.051,.04),'灯金物')
   b.rod((3.55*d,y,.317),(3.55*d,y,.863),.014,'gi',7)
   if j%4==0:
    b.box((3.687*d,y,2.517),(.111,.161,.366),'gi',.016)
    b.slab((3.618*d,y,2.518),(.136,.292),.066,.04,lit('ffc986',1.83),'x',5)
   if j%3==0:b.box((3.741*d,y,2.416),(.089,.079,3.459),'古灰')
  # The marker ladder and outer inspection conduit end at the retaining wing, below the running rail.
  b.pipe([(4.316*d,p-1.744,-2.397),(4.316*d,p-1.744,.813),(4.351*d,p-.926,1.124),(4.351*d,p-.806,3.867)],.041,'硬質管',9,.209)
  b.box((4.342*d,p-.865,1.871),(.268,.317,.673),'鉄灰',.027)
 # Roof bottom 4.13m. Top remains below the underside of the JR trough.
 b.box((0,p+L/2,4.28),(8.794,L+.073,.294),liner)
 b.box((0,p+L/2,-.857),(8.618,L+.052,.718),liner)
 b.box((0,p+.713,1.874),(.263,2.567,4.556),wall,.021)
 b.box((0,p+L*.5,1.834),(.241,L,4.639),liner)
 b.box((0,p-.754,2.048),(.238,.366,4.209),wall,.021)
 b.box((0,p+L-.31,1.832),(8.731,.526,4.72),'void')
 # Pier on each bank. The bearing surfaces match the bottom flange pads on the span.
 b.box((0,19.327,-2.978),(8.682,4.872,2.532),wall,.044)
 b.box((0,17.426,-1.845),(8.765,1.236,.268),'brushed',.016)
 b.box((0,20.304,-.954),(8.281,4.548,.936),wall,.019)
 for d in [-1,1]:
  b.cyl((d*2.828,17.244,-4.336),.801,4.286,wall,'z',22)
  b.box((d*2.83,17.263,-2.383),(2.023,1.909,.356),'brushed',.077)
 # Side ladder and graded panel guards.
 for u in [-3.154,-2.717]:
  b.cyl((u,16.694,-2.878),.035,2.653,'亜鉛','z',10)
  for h in (-3.518,-2.61,-1.833):b.rod((u,16.694,h),(u,17.,h),.026,'gi',8)
 for j in range(9):
  b.cyl((-2.935,16.694,-3.997+j*.307),.018,.448,'亜鉛','x',8)
 b.finish(Z,0 if f>0 else pi)
 for d in [-1,1]:
  luminaire('坑内灯 '+str(f),(d*3.573*f,(p+.77)*f,2.46),1.25,(.486,.299),(1.,.706,.483),aim=(-d*f,0,-.67),spread=155)
def build():
 with group('丸ノ内線 神田川橋梁',False) as bridge:
  shell()
  for f in [-1,1]:
   roadbed('M',f*1.86,-184.,184.,third=-f,bridge=True,check=True,focus=(-22.,22.))
   culvert(f)
 return inst('丸ノ内線 河川部',bridge,ORIGIN,RZ)
