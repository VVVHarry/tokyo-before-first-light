"""Wheelsets, suspension castings, underbody equipment and current collection.
One moving wheel assembly per axle. The exterior bearing covers belong to the truck.
"""
from rolling import *
def facebolts(b,c,r,n,dx=.014,length=.025,mat='bolt',angle=0,axis='x'):
 u,v,zz=axis_pos=globals()['axis'](c,axis)
 for i in range(n):
  a=angle+i*T/n
  b.cyl(unaxis(u+r*cos(a),v+r*sin(a),zz,axis),dx,length,mat,axis,6,s=False)
def wheelset(t,detail):
 b=Shape(t.name+' 輪軸')
 R=t.wheel;G=t.rail*.5
 b.cyl(Z,.093,t.rail+.738,'axle','x',24)
 for f in [-1,1]:
  # Machined flange sits against the gauge face; 1:40 conical running surface.
  def turn(seq,mat):
   points=[(r,f*(G+d)) for r,d in seq]
   b.lathe(Z,points if f>0 else points[::-1],mat,'x',72 if detail else 36,True)
  turn([(.339,-.041),(.421,-.041),(.452,-.034),(.458,-.022),(.457,-.014),(.45,-.01),(.439,-.006),(.432,.004),(.430,.034),(.428,.087),(.424,.098),(.416,.101),(.342,.101),(.337,.092)],'rail')
  turn([(.101,-.064),(.168,-.064),(.182,-.046),(.196,-.029),(.272,-.001),(.309,-.008),(.337,-.038),(.402,-.038),(.402,.099),(.35,.099),(.314,.056),(.259,.043),(.211,.052),(.175,.084),(.149,.126),(.097,.126)],'axle')
  xx=f*(G+.058)
  for rd,ds in [(.293,.008),(.171,.011),(.354,.007)]:
   b.torus((f*(G+.1 if rd>.3 else G+.059),0,0),rd,ds,'brake','x',36,6)
  b.cyl((f*(G-.122),0,0),.229,.087,'mild','x',20)
  b.cyl((f*(G-.118),0,0),.238,.057,'rail','x',24)
  if detail:
   for r in (.241,.32):
    facebolts(b,(f*(G+.055),0,0),r,8,.022,.018,'soot',angle=.15)
   for j in range(2):
    b.box((f*(G+.101),.37*(-1+2*j),.038),(.003,.046,.008),'cream')
   for a in np.arange(0,pi*2,.393):
    b.box((f*(G-.12),.196*cos(a),.196*sin(a)),(.095,.041,.017),'brake',r=(a,0,0))
 return b
def suspension(b,t,f,cy,q,h,detail):
 # Coiled primary spring, top hat, rubber shoe, washers and captive centre pin.
 def spring(y,xx):
  x=f*xx
  b.cyl((x,y,.449),.124,.273,'soot','z',14)
  if detail:
   pts=[(x+.101*cos(a),y+.101*sin(a),.31+.249*a/(T*5.15)) for a in np.linspace(.0,T*5.15,89)]
   b.pipe(pts,.023,'spring',7)
  else:
   for i in range(5):b.cyl((x,y,.336+i*.047),.116,.029,'spring','z',12)
  for z in (.319,.58):
   b.cyl((x,y,z),.129,.027,'bogie','z',14)
   b.cyl((x,y,z+.018),.121,.02,'cast','z',14)
 x=f*q;z=t.wheel
 if t.code=='K':
  for v in [-1,1]:spring(cy+.224*v,q)
  b.box((x,cy,.265),(.224,.736,.078),'bogie',.013)
  b.box((x,cy,.292),(.235,.709,.037),'cast',.008)
  for v in [-1,1]:
   b.box((f*(q+.088),cy+.295*v,.239),(.072,.08,.053),'cast',.008)
   b.cyl((f*(q+.089),cy+.296*v,.207),.035,.031,'bolt','z',6)
   b.rod((f*(q-.045),cy+.257*v,.261),(f*(q-.045),cy+.257*v,.573),.017,'axle')
  b.profile((x,cy,z),[(-.155,-.128),(-.102,.162),(-.043,.203),(.043,.203),(.102,.162),(.155,-.128)],.153,'bogie')
 else:
  spring(cy-h*.231,q-.02)
  b.beam((x,cy,z),(x,cy-h*.556,.325),(.155,.151),'bogie',.021)
  b.cyl((x,cy-h*.545,.335),.119,.218,'bogie','x',16)
  b.cyl((f*(q+.12),cy-h*.545,.335),.067,.092,'axle','x',14)
  b.box((x,cy,.555),(.19,.238,.211),'bogie',.019)
  b.cyl((x,cy,.68),.142,.07,'spring','z',12)
  b.cyl((x,cy,.732),.155,.067,'cast','z',12)
 # Bearing housing with pivot plate and retaining bolts.
 b.cyl((x,cy,z),.144,.287,'bogie','x',22)
 b.cyl((f*(q+.144),cy,z),.121,.053,'cast','x',20)
 b.cyl((f*(q+.165),cy,z),.091,.041,'weld','x',20)
 b.cyl((f*(q+.19),cy,z),.066,.013,'axle','x',20)
 facebolts(b,(f*(q+.177),cy,z),.104,6,.012,.027,angle=.11)
 if detail:
  b.torus((f*(q+.19),cy,z),.087,.0041,'brake','x')
  b.torus((f*(q+.143),cy,z),.137,.0071,'soot','x')
  b.rod((f*(q+.203),cy-.031,z),(f*(q+.203),cy+.031,z),.003,'cream',6)
  b.pipe([(f*(q+.194),cy,z+.009),(f*(q+.216),cy+h*.039,z+.02),(f*(q+.218),cy+h*.16,z+.14),(f*(q+.2),cy+h*.184,z+.275),(f*(q+.141),cy+h*.34,z+.312),(f*(q+.016),cy+h*.372,.804)],.008,'wire',7,.031)
  for dy in (.062,.311):
   b.box((f*(q+.102),cy+dy*h,.746),(.068,.067,.095),'mild',.0054)
   b.cyl((f*(q+.141),cy+dy*h,.75),.022,.018,'bolt','x',6)
def bogie(t,detail=True):
 b=Shape(t.name+' 台車枠・ばね装置')
 q=t.rail/2+.325 if not t.jr else .936
 L=t.wheelbase*.5
 z=t.wheel
 b.box((0,0,.615),(q*2,.51,.229),'bogie',.032)
 # Traction machine cylinders, axle reduction gear and flexible conduits.
 for s in (-1,1):
  cy=L*s
  b.box((0,s*.515,.55),(q*1.97,.188,.29),'weld',.023)
  b.cyl((0,s*.583,.45),.219,t.rail*.69,'cast','x',24)
  x=s*(t.rail*.5-.266)
  b.cyl((x,cy,.433),.296,.199,'weld','x',21)
  b.cyl((x,cy,.433),.303,.11,'cast','x',18)
  b.beam((x,cy,.419),(x,.57*s,.437),(.286,.185),'cast',.017)
  for j in range(7):b.cyl((x-s*(.123+j*.047),s*.56,.449),.227,.018,'bogie','x',14)
  for f in [-1,1]:
   suspension(b,t,f,cy,q,s,detail)
   # Actual blocks stop a few millimetres short of wheel tread.
   Y=cy+s*.487;X=f*(t.rail*.5+.022)
   b.box((X,Y,.459),(.185,.088,.257),'brake',.015)
   b.box((X,Y+s*.089,.493),(.196,.118,.349),'cast',.016)
   b.beam((X,Y+s*.051,.551),(f*q,Y,.76),(.052,.074),'weld',.013)
   if detail:
    b.rod((X,Y,.411),(X,Y+s*.103,.808),.016,'axle')
    b.pipe([(X,Y,.636),(X,Y+s*.199,.544),(f*q,Y+s*.173,.366),(f*(q+.06),Y+s*.053,.42),(f*(q+.052),Y,.689)],.014,'wire',7,.064)
    b.box((f*q,Y,.712),(.208,.144,.173),'bogie',.012)
    b.cyl((f*(q+.11),Y,.711),.047,.044,'weld','x')
 # Top yoke, cast openings, spring seats and bolster.
 for f in [-1,1]:
  x=f*q
  outline=[(-1.645,.789),(-1.583,.827),(-.51,.838),(-.389,.782),(.389,.782),(.498,.838),(1.558,.827),(1.643,.792),(1.641,.651),(1.545,.613),(.768,.645),(.601,.58),(.493,.365),(.419,.296),(-.419,.296),(-.493,.365),(-.601,.58),(-.768,.645),(-1.543,.613),(-1.641,.651)]
  b.profile((x,0,0),outline,.191,'bogie','x')
  b.profile((f*(q+.103),0,0),[(-.575,.624),(-.46,.442),(-.358,.352),(.358,.352),(.46,.442),(.575,.624),(.486,.686),(-.486,.686)],.042,'cast','x')
  b.pipe([(f*(q+.099),y,w) for y,w in outline],.016,'cast',7,.041,True,3)
  b.cyl((x,0,.667),.286,.148,'soot','z',22)
  for j in range(3):b.torus((x,0,.614+.067*j),.234,.051,'spring','z',20,7)
  b.cyl((x,0,.811),.274,.069,'bogie','z',20)
  b.cyl((x,0,.89),.216,.103,'axle','z',16)
  b.box((x,0,.948),(.533,.588,.087),'cast',.016)
  b.box((f*(q+.134),0,.538),(.069,.689,.157),'bogie',.014)
  b.box((f*(q+.17),0,.54),(.022,.62,.117),'cast',.004)
  for h in [-1,1]:
   b.cyl((f*(q+.187),h*.264,.532),.034,.048,'bolt','x',6)
   b.cyl((f*(q+.218),h*.264,.532),.022,.017,'mild','x',12)
   b.beam((f*(q+.124),h*.17,.388),(f*(q+.117),h*.372,.68),(.056,.077),'bogie',.004)
  b.box((f*(q+.276),.072,.714),(.061,.282,.102),'mild',.005)
  b.box((f*(q+.312),.072,.714),(.009,.252,.083),'satin')
  for i in [-1,1]:
   b.cyl((f*(q+.32),.072+i*.108,.714),.008,.006,'bolt','x',6)
  if detail:
   for j in range(11):b.box((f*(q+.318),.02+j*.011,.719),(.002,.005,.031),'axle')
   # Moulded ribs and safety keeper beneath the secondary spring.
   for i in range(5):
    b.box((f*(q+.118),i*.095-.192,.416),(.035,.018,.149),'bogie',.005)
   at=f*(q+.195)
   b.pipe([(at,-1.49,.775),(at,-1.34,.841),(at,-.659,.791),(at,-.443,.694),(at,-.307,.672),(at,-.258,.445)],.0115,'wire',8,.061)
   b.pipe([(at,.441,.427),(at,.51,.316),(at,.626,.324),(at,.744,.598),(at,.761,.815),(at,.876,.853)],.012,'wire',7,.053)
   b.rod((f*(q+.07),-.609,.527),(f*(q+.081),-.687,.859),.029,'mild')
  if t.code=='M':
   b.box((f*1.095,-.269,.36),(.298,.11,.207),'soot',.015)
   b.beam((f*1.08,-.269,.327),(f*1.192,-.269,.105),(.057,.081),'axle',.009)
   b.box((f*1.192,-.269,.126),(.117,.426,.04),'brake',.008)
   b.box((f*1.192,-.269,.098),(.096,.382,.016),'rail',.004)
 b.finish()
def equipment(t,variant=0):
 a=Shape(t.name+' 床下機器・補助電源')
 x=t.x
 a.box((0,0,.792),(1.47,8.37,.217),'axle',.015)
 for i in range(21):
  a.box((0,-4.116+i*.403,.861),(2*x-.506,.075,.127),'weld',.006)
 for side in [-1,1]:
  for j in range(3):
   a.cyl((side*(.308+j*.136),0,.731-j*.072),.037,9.23,'wire','y',10)
  x0=side*(x-.224)
  lengths=[1.59,1.077,1.849,1.29,1.453] if variant==0 else [1.033,1.186,2.16,1.72,1.178]
  start=-sum(lengths)*.5-.22
  for ix,L in enumerate(lengths):
   y=start+L*.5;start+=L+.113;v=(ix+variant+side)%4
   h=(.52,.408,.504,.417)[v];m=['mild','bogie','weld','cast'][v]
   x1=x0-side*.316
   if v!=0:
    a.box((x1,y,.85-h*.5),(.632,L,h),m,.013)
    a.box((x0,y,.85-h*.5),(.033,L-.067,h-.041),'bogie',.008)
    a.frame((x0+side*.03,y,.85-h*.5),(L-.049,h-.018),.052,.023,.021,'cast')
    if v==1 or v==3:
     # Perforated sheet is backed by a recessed radiator, opened slat by slat.
     a.box((x0+side*.035,y,.85-h*.5),(.021,L-.086,h-.072),'soot')
     rows=8 if v==1 else 6
     for j in range(rows):
      zz=.793-(h-.114)*j/(rows-1)
      a.box((x0+side*.061,y,zz),(.036,L-.097,.011 if v==1 else .016),'mild',.002,r=(0,side*.21,0))
     for j in range(1,25 if v==1 else 7):
      a.box((x0+side*.061,y-L*.5+.04+(L-.08)*j/(25 if v==1 else 7),.85-h*.5),(.014,.008 if v==1 else .018,h-.069),'cast')
     a.box((x0+side*.086,y,.845-h*.5),(.014,.194,.055),'satin',.003)
     for i in range(8):a.box((x0+side*.0936,y-.061+i*.017,.844-h*.5),(.002,.009,.026),'mild')
    else:
     for jj in range(2):
      a.box((x0+side*.03,y+L*(jj-.5)*.46,.85-h*.5),(.042,L*.451,h-.075),'cast',.006)
      for g in [-1,1]:
       a.box((x0+side*.061,y+L*(jj-.5)*.46+g*L*.156,.829-h*.5),(.029,.036,.095),'bolt',.003)
    for f in [-1,1]:
     a.box((x1,y+f*(L*.5-.127),.869),(.722,.068,.124),'bogie',.0043)
     for g in [-1,1]:
      a.cyl((x0+side*.064,y+f*(L*.5-.059),.85-.5*h+g*(h*.5-.041)),.012,.023,'bolt','x',6)
   else:
    for j in range(2):
     a.cyl((x1+side*(j-.5)*.32,y,.599),.161,L-.154,'bogie','y',20)
     for g in [-1,1]:
      a.ball((x1+side*(j-.5)*.32,y+g*(L*.5-.084),.599),(.161,.071,.161),'bogie',14,9)
      a.cyl((x1+side*(j-.5)*.32,y+g*.29*L,.599),.166,.041,'cast','y',16)
      a.box((x1+side*(j-.5)*.32,y+g*.29*L,.798),(.088,.05,.194),'weld')
   a.pipe([(x1,start-.063,.76),(x1+side*.096,start-.024,.544),(x1+side*.124,start-.053,.423),(x1,start-.135,.391),(x1,start-.327,.51)],.024,'wire',9,.08)
 a.finish()
def drive_frames(line):
 from scoreboard import shots
 start,end={'A':(79,110),'M':(109,148),'K':(-1,64),'J':(156,197),'B':(156,197),'G':(147,157),'H':(183,197)}[line]
 return np.arange(start,end+.043,1/12)
def rolling(t,line,detail=True):
 with group(t.name+' 走行装置 '+str(line),False) as c:
  bogie(t,detail)
  L=t.wheelbase*.5
  w=wheelset(t,detail).finish((0,-L,t.wheel))
  w2=clone(w,(0,L,t.wheel))
  if line:
   d=-1 if line=='G' else 1
   localkey(w,'rotation_euler',drive_frames(line),lambda v:-d*travel(line,v)/t.wheel,0)
   w2.animation_data_create()
   w2.animation_data.action=w.animation_data.action;w2.animation_data.action_slot=w.animation_data.action_slot
 return c
def connect(t,truck):
 for f in [-1,1]:inst(t.name+' 台車 '+str(f),truck,(0,t.pitch*.5*f,0))
def roof_height(t):
 return 3.62 if t.code=='A' else 3.643 if t.code=='M' else 3.696 if t.jr else 3.658
def wire_height(t):
 return {'K':5.164,'J':5.18,'B':5.18,'A':4.369}[t.code]
def hvac(t,detail=True):
 k=t.code;z=roof_height(t)
 # A recessed condenser grille sits above the fan, with fastened side access panels.
 a=Shape(t.name+' 冷房装置・送風機')
 base='alu' if t.jr else 'tin' if k=='M' else 'gi'
 L=5.86 if t.jr else 4.04 if k!='M' else 4.638
 W=1.782 if t.jr else 1.69
 H=.307 if k!='M' else .216
 P=H+z
 a.box((0,0,z+.027),(W-.167,L-.12,.133),'mild',.023)
 a.box((0,0,z+H*.5),(W,L,H),'alu',.03)
 a.box((0,0,P-.012),(W+.008,L+.013,.037),base,.009)
 for f in [-1,1]:
  x=W*.5*f
  a.box((x,0,z+.052),(.025,L-.04,.055),'mild',.004)
  for j in [-1,1]:
   a.box((x,j*(L*.5-.336),z+H*.541),(.022,.545,H-.096),base,.008)
   for m in range(4):
    a.box((x+f*.012,j*(L*.5-.411+m*.048),z+H*.548),(.012,.023,H*.414),'mild',r=(.22*j,0,0))
   a.box((x+f*.032,j*L*.307,z),(.169,.091,.041),'cast',.006)
   a.cyl((x+f*.093,j*L*.307,z+.044),.018,.042,'bolt','z',6)
  a.box((x,0,z+H*.525),(.021,L-1.221,H-.112),'soot')
  for m in range(6):
   a.box((x+f*.019,0,z+.074+m*(H-.127)/5),(.027,L-1.226,.009),'satin',r=(0,.186*f,0))
  for m in range(13):
   a.box((x+f*.028,(-.5+m/12)*(L-1.21),z+H*.52),(.017,.017,H-.068),'alu')
  for j in range(4):
   Y=(j-1.5)*(L-.217)/4
   a.box((f*W*.354,Y,P+.019),(.348,(L-.298)/4,.028),'tin' if k=='M' else 'gi',.007)
   for h in [-1,1]:
    a.cyl((f*W*.347,Y+h*(L-.714)/8,P+.038),.013,.01,'bolt','z',6)
  Y=f*L*.278
  a.frame((0,Y,P+.014),(1.,1.),.037,.063,.039,'mild','z')
  a.cyl((0,Y,P+.013),.44,.019,'soot','z',32)
  a.cyl((0,Y,P+.027),.109,.033,'mild','z',14)
  for i in range(8):
   angle=i*T/8
   a.profile((0,Y,P+.025),spin2([(.071,-.039),(.329,-.165),(.413,-.109),(.403,-.024),(.083,.023)],angle),.016,'bogie','z')
  for m in range(1,10 if detail else 6):
   a.torus((0,Y,P+.051),.44*m/(9 if detail else 5),.0058,'alu','z',24,5)
  for m in range(5):
   a.rod((0,Y,P+.049),(.44*cos(m*T/5),Y+.44*sin(m*T/5),P+.049),.006,'satin',6)
  a.cyl((0,Y,P+.055),.046,.012,'bolt','z',16)
  for j in [-1,1]:
   for u in [-1,1]:a.cyl((j*.471,Y+u*.467,P+.037),.013,.014,'bolt','z',6)
 a.box((0,0,P+.018),(.967,L*.234,.026),base,.006)
 for i in range(23):a.box((0,(i-11)*.029,P+.035),(.827,.009,.008),'mild')
 a.finish()
def pantograph(t,sy=1):
 k=t.code;z=roof_height(t);top=wire_height(t)
 a=Shape(t.name+' シングルアーム集電装置')
 # Insulators have individual skirts. Arm is proportioned to current wire height.
 for f in [-1,1]:
  x=f*.49
  a.box((x,0,z+.056),(.079,1.405,.16),'cast',.012)
  for g in [-1,1]:
   y=g*.538
   a.cyl((x,y,z+.152),.079,.146,'porcelain','z',14)
   for i in range(4):
    a.cyl((x,y,z+.12+i*.031),.105,.019,'ivory','z',14,.071)
   a.cyl((x,y,z+.219),.089,.044,'mild','z')
   facebolts(a,(x,y,z+.244),.071,4,.011,.012,axis='z')
  a.box((x,0,z+.255),(.064,1.344,.079),'satin',.009)
  a.box((0,f*.54,z+.283),(1.147,.092,.107),'alu',.009)
 low=z+.32
 knee=low+(top-low)*.466
 x0=.498*sy;x1=-.941*sy;x2=.076*sy
 a.cyl((0,x0,low),.065,1.073,'satin','x')
 a.cyl((0,x1,knee),.057,.54,'mild','x')
 a.cyl((0,x2,top-.142),.032,.698,'polish','x')
 for f in [-1,1]:
  x=f*.137
  # Main pantograph arm, articulated knee and stabilizer links.
  a.beam((x,x0,low),(x,x1,knee),(.057,.074),'satin',.011)
  a.beam((f*.174,x1,knee),(f*.388,x2,top-.143),(.036,.055),'alu',.007)
  a.rod((x*.54,x0-.212*sy,low-.05),(x*.54,x1-.017*sy,knee-.071),.016,'mild')
  a.rod((f*.179,x1,knee-.046),(f*.398,x2-.073*sy,top-.149),.013,'satin')
  a.rod((f*.174,x1,knee),(f*.162,x1+.127*sy,knee-.089),.022,'mild')
  a.cyl((f*.261,x1,knee),.039,.036,'bolt','x',6)
  a.box((f*.382,x2,top-.098),(.046,.111,.11),'axle',.008)
  a.rod((f*.382,x2-.176,top-.045),(f*.382,x2+.176,top-.045),.016,'satin')
  a.box((0,x2+f*.137,top-.043),(1.486,.063,.038),'alu',.0057)
  a.box((0,x2+f*.137,top-.012),(1.474,.057,.024),'soot',.004)
  for q in [-1,1]:
   a.pipe([(q*.694,x2+f*.137,top-.025),(q*.816,x2+f*.137,top-.029),(q*.898,x2+f*.112,top-.091),(q*.986,x2+f*.104,top-.227),(q*1.034,x2+f*.097,top-.28)],.0146,'satin',9,.078)
   a.rod((q*.912,x2+f*.111,top-.117),(q*.962,x2+f*.104,top-.199),.0161,'zebra')
  a.cyl((f*.314,-sy*.181,z+.333),.072,.538,'spring','y',12)
  for j in range(13):
   a.torus((f*.314,-sy*.181-.25+j*.041,z+.333),.076,.008,'cast','y',10,5)
  a.box((f*.332,-sy*.417,z+.299),(.157,.16,.144),'axle',.014)
 a.pipe([(.439,x0,z+.282),(.714,x0+.218,z+.13),(.811,x0+.127,z+.047),(.854,x0+.489,z+.038),(.792,x0+1.328,z+.033)],.022,'wire',9,.094)
 a.finish()
def shoulders(t,cab):
 a=Shape(t.name+' 屋上配管・列車無線')
 z=roof_height(t)
 for f in [-1,1]:
  for j in range(3 if t.code!='M' else 2):
   x=f*(.938+.049*j)
   p=z-.068-j*.008
   a.pipe([(x,-6.516,p-.052),(x,-6.455,p),(x,-4,p+.008),(x,2.671,p+.008),(x,6.133,p),(x,6.382,p-.033)],.016 if j==0 else .012,'wire' if j!=2 else 'alu',9,.082)
  for j in range(-6,7):
   a.box((f*.992,j,z-.056),(.218,.044,.044),'satin',.004)
   for g in [-1,1]:a.cyl((f*.992+g*.087,j,z-.022),.01,.014,'bolt','z',6)
  if not cab or cab!=f:
   a.box((0,f*(t.y-.688),z+.032),(.728,.666,.118),'幕板',.017)
   for j in range(8):a.box((0,f*(t.y-.944+j*.071),z+.1),(.611,.053,.042),'alu',.004,r=(f*.237,0,0))
  if cab and cab==f:
   a.box((0,f*(t.y-2.248),z+.047),(.45,.468,.092),'gi',.009)
   a.cyl((0,f*(t.y-2.248),z+.124),.182,.082,'ivory','z',22,.162)
   a.cyl((0,f*(t.y-2.248),z+.166),.153,.023,'white','z',18,.085)
   a.cyl((.531,f*(t.y-2.328),z+.103),.033,.274,'poly','z',12,.017)
 a.finish()
def flexible(t,f):
 k=t.code;z=.785
 a=Shape(t.name+' 連結器・ジャンパ線')
 Y=lambda d:f*(t.y+d)
 a.box((0,Y(-.078),z),(.264,.78,.175),'weld',.028)
 a.box((0,Y(.139),z),(.371,.136,.206),'cast',.014)
 a.box((0,Y(.164),z-.124),(.219,.122,.123),'mild',.014)
 for s in (-1,1):
  for j in range(3):
   x=s*(.842-.071*j)
   a.cyl((x,Y(-.019),z+.041),.039,.121,'mild','y',12)
   a.pipe([(x,Y(-.044),z+.049),(x,Y(.019),z-.117),(x-.049*s,Y(.143),z-.256+j*.043),(x-.221*s,Y(.267),z-.272+j*.038)],.022,'wire',8,.088)
 a.finish()
