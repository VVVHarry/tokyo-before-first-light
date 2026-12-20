"""JR 御茶ノ水, the former narrow islands beside the Kanda.
Track chainages measured from just east of the platform's head. All positions in metres.
"""
from ironwork import *
from stationworks import *
from deck import deck,EDGE,ZBASE
from permanent import roadbed,insulator
from suspension import spans,suspension
from running_gear import wire_height
from rolling import TYPES
from scoreboard import shots
ZP=ZBASE['J']
RAILS=(0.,7.8,11.64,19.44)
PLATFORMS=(3.90,15.54)
# Eastbound 10th car is first in direction of travel. Centre chainages are fixed by fleet.SPECS.
LO,HI=-223.,-13.
BAY=6.047
ROWS=[-47.69+(5-n)*BAY for n in range(34)]
palette.update({
 '伝声棟':('88877b',.399,.295,.065,'zinc'),
 '脇白':('b9b5a2',.416,.371,.026,'paint'),
 '明り':('ccc7b1',.426,.2,.13,'paint'),
 '送電鼠':('7c8075',.453,.371,.018,'zinc'),
 '足元注意':('ba6925',.394,.071,.146,'paint'),
 'モルタル留め':('929080',.642,.1,.03,'stone'),
 '衛生鋼':('b1b2ad',.254,.833,.097,'steel'),
 '枕木黒':('3c3834',.559,.232,.046,'dark'),
 '導線':('61584c',.516,.302,.071,'zinc'),
})
@lru_cache(None)
def paint(style='frame'):
 v,p,r,c={'frame':('bbb29b','715741',.418,1.162),'roof':('898578','584433',.563,.912),'post':('c7bea8','755239',.357,.86),'ladder':('9d9a88','685745',.414,.91)}[style]
 return rubbed('御茶ノ水 '+style,v,p,'run',r,c)
def deckwork(x,number):
 hero=(-78.,-13.) if number==4 else (-34.,-16.)
 for ix,f in enumerate((1,-1)):
  rail=x-3.9*f;edge=rail+EDGE['J']*f;w=3.9-EDGE['J']
  marks=[-34.-20*j+s for j in range(10) for s in (7.2,2.4,-2.4,-7.2)]
  deck('J',edge,f,LO,HI,w,marks,hero)
  a=Shape('列車別整列標')
  if (number-ix) in [2,3]:
   for ii in range(350):
    a.box((edge+f*.081,LO+(ii+.5)*.6,ZP+.00226),(.135,.592,.00178),'誘導')
  for j in range(10):
   y=-34.-20*j
   a.plate((edge+1.408*f,y,ZP+.0037),(.869,.141),ink('J_feet'),'z',rot=-f*pi/2)
   for v in (-4.71,4.82):
    a.plate((edge+1.672*f,y+v,ZP+.0034),(.744,.123),ink('J_queue'),'z',rot=-f*pi/2)
  a.finish()
 # Both ends gated. The guardrail is solidly bolted through the course, with a hinged access leaf.
 for f,y in [(1,HI-.62),(-1,LO+.59)]:
  b=Shape('ホーム端 乗務員扉')
  for d in [-1,1]:
   for v in [.45,1.827]:
    u=x+d*v
    b.box((u,y,ZP+.024),(.178,.186,.046),'gi',.005)
    studs(b,(u,y,ZP+.048),2,2,(.133,.132),.009,'bolt','z')
    b.cyl((u,y,ZP+.53),.03,1.07,'欄干','z',12)
   for h in [.182,.599,1.041]:b.rod((x+d*.451,y,ZP+h),(x+d*1.823,y,ZP+h),.022,'欄干',10)
   for i in range(10):b.cyl((x+d*(.536+i*.131),y,ZP+.607),.009,.824,'脇白','z',7)
  b.frame((x,y,ZP+.598),(.82,.863),.033,.039,.039,'欄干','y')
  for v in range(-3,4):b.cyl((x+v*.105,y,ZP+.601),.01,.796,'欄干','z',8)
  for h in [.247,.961]:
   b.box((x-.421,y,ZP+h),(.114,.031,.053),'weld')
   b.cyl((x-.438,y,ZP+h),.022,.102,'alu','z',11)
  b.box((x,y-f*.033,ZP+.76),(.52,.039,.306),'ivory',.007)
  b.plate((x,y-f*.054,ZP+.76),(.512,.302),ink('J_restricted'),'-y' if f==1 else 'y')
  b.finish()
def column(variant):
 """Riveted Y bracket. The bottom plates carry horizontal thrust back into a bolted socket."""
 b=Shape('二股鋼柱・小屋梁 '+str(variant))
 m=paint();v=paint('post')
 b.box((0,0,ZP+.081),(.316,.374,.174),'kerb',.017)
 b.box((0,0,ZP+.171),(.315,.35,.029),'weld',.004)
 studs(b,(0,0,ZP+.185),2,2,(.23,.264),.017,'bolt','z')
 b.slab((0,0,2.067),(.269,.303),1.612,.058,v,'z',6)
 b.slab((0,0,2.878),(.274,.309),.031,.05,'alu','z')
 b.cyl((0,0,3.552),.114,1.391,m,'z',20)
 for h,r in [(1.335,.163),(2.035,.158),(2.903,.15),(3.869,.13),(3.967,.143),(4.063,.157)]:
  if h<2.893:b.frame((0,0,h),(.284,.317),.028,.057,.013,'silver' if h>1.37 else 'gi','z')
  else:b.cyl((0,0,h),r,.034,'脇白','z',16)
 b.box((0,0,4.049),(.298,.274,.066),m,.006)
 for s in (-1,1):
  girder(b,(0,0,4.209),(s*2.675,0,4.782),(.172,.183),m,.012)
  for g in [-1,1]:
   outline=[(s*.009,3.986),(s*.127,3.989),(s*.423,4.184),(s*1.498,4.433),(s*1.498,4.574),(.011*s,4.263)]
   b.profile((0,g*.085,0),outline,.016,m,'y')
   for d in (.068,.242,.4,.628,.956,1.363):
    b.cyl((s*d,g*.099,4.17+d*.216),.017,.022,v,'y',9)
    b.ball((s*d,g*.11,4.17+d*.216),(.016,.008,.016),m,8,4)
   for d in (.062,.119):b.cyl((s*d,g*.099,4.042),.018,.022,'gi','y',7)
  girder(b,(.084*s,0,3.866),(.718*s,0,4.322),(.093,.099),m,.008)
  b.box((s*.124,0,3.899),(.029,.172,.182),m,.004)
  studs(b,(s*.139,0,3.898),2,2,(.117,.093),.012,'gi','x' if s>0 else '-x')
  b.box((s*2.66,0,4.79),(.032,.197,.24),'送電鼠',.004)
  b.box((s*1.921,0,4.423),(.123,.077,.24),v,.004)
  b.box((s*1.921,0,4.326),(.247,.088,.039),'satin',.003)
  b.box((s*1.917,0,4.367),(.222,.11,.014),'送電鼠')
  b.pipe([(s*.658,-.105,4.255),(s*1.753,-.105,4.491),(s*1.834,-.105,4.386),(s*1.948,-.105,4.363)],.013,'cable',6,.049)
 for d in [.32,.756,1.556]:
  b.cyl((-.177,.094,ZP+d+.03),.024,.034,'satin','z',10)
  b.box((-.143,.094,ZP+d),(.067,.033,.035),'greybox',.002)
 b.pipe([(-.177,.094,1.123),(-.177,.094,3.755),(-.177,.158,3.912),(-.4,.158,4.222),(-.756,.158,4.244)],.0176,'硬質管',9,.079)
 if variant==1:
  b.box((0,-.132,3.216),(.239,.042,.556),m,.004)
  b.plate((0,-.155,3.216),(.225,.541),ink('J_chevron'),'-y')
  b.box((0,.132,3.22),(.239,.042,.542),m,.004)
  b.plate((0,.155,3.22),(.225,.539),ink('J_chevron'),'y')
  for f in (-1,1):b.cyl((0,.157*f,3.449),.012,.008,'bolt','y',6)
 if variant==2:
  down(b,[(.011,.286,4.503),(.011,.298,4.061),(.065,.248,3.868),(.065,.248,1.152),(.065,.248,.974)],.066,'脇白')
  for h in (1.252,2.179,3.622):
   b.box((.065,.179,h),(.142,.119,.04),'alu',.003)
   b.cyl((.065,.248,h),.073,.031,'satin','z',14)
 return b
def conduit(b,x,y,span,z,dense):
 # An open telecommunications rack, with ladder rungs, fibre bundles, cable ties and feeders.
 for d in (-1,1):
  u=x+d*.238
  girder(b,(u,y-span/2,z),(u,y+span/2,z),(.035,.103),'伝声棟',.006,'L')
 b.box((x,y+.011,z+.115),(.549,.046,.048),'伝声棟',.004)
 for j in range(20 if dense else 13):
  t=y+span*((j+.5)/(20 if dense else 13)-.5)
  b.box((x,t,z-.031),(.466,.026,.017),'送電鼠')
 for j in range(8):
  u=x+(j-3.5)*.053
  z0=z+.004+.016*(j%3==1)
  pts=[(u+.004*sin(k*pi*.25)*(-1)**j,y+span*(k/16-.5),z0-.009*sin(k*pi/4)**2) for k in range(17)]
  b.pipe(pts,.022 if j%2==0 else .0245,'wire' if j%3 else '導線',7)
  if dense:
   for k in [-1.,1.]:b.cyl((u,y+k*span*.25,z0),.026,.042,'satin' if j%2 else 'cable','y',8)
 for i in [-1,1]:
  b.box((x+i*.228,y,z+.209),(.026,.044,.419),'脇白')
  b.cyl((x+i*.228,y,z-.073),.021,.041,'bolt','z',6)

def bay_kit(type_,boost):
 """A 6 m drainage bay. The higher outer flange is carried by the purlins."""
 w=BAY
 with group('鋼板屋根 '+str(type_)+' '+str(boost),False) as kit:
  a=Shape('上家・波板と雨押え')
  m=paint('ladder');plate=paint('roof')
  a.box((0,0,4.456),(.388,w,.068),'溝',.008)
  for u in (-1,1):
   a.box((u*.179,0,4.523),(.032,w,.157),'送電鼠',.003)
   girder(a,(u*.109,-w/2,4.366),(u*.109,w/2,4.366),(.091,.151),'脇白',.009)
   x0,x1=.153,2.833
   slope=.213
   P=lambda d,y,z=0:(u*d,y,4.564+slope*d+z)
   def flute(r,s,mat):
    L=(s-r)*sqrt(1+slope*slope)
    corrugated(a,P((r+s)*.5,0),w-.002,L+.003,mat,.148,.03,'x',R=(0,-u*atan2(slope,1),0))
   # Daylight strip is broken up by the structural rails and the metal sheets.
   if type_==1 or (type_==3 and u==1):
    flute(x0,x1,plate)
   else:
    flute(x0,.465,plate)
    flute(1.175,x1,plate)
    a.box(P(.82,0),(.737,w-.003,.009),'pane',.002,r=(0,-u*atan2(slope,1),0))
    for y in [-.423*w,-.22*w,0,.22*w,.423*w]:
     a.beam(P(.404,y,-.026),P(1.226,y,-.026),(.037,.066),'脇白')
    for j in [.454,1.181]:
     a.box(P(j,.0,.02),(.087,w,.044),'亜鉛',.005,r=(0,-u*atan2(slope,1),0))
   for d in [.217,.459,1.175,1.961,2.694]:
    girder(a,P(d,-w/2,-.172),P(d,w/2,-.172),(.127,.267 if d in [.217,2.694] else .237),m,.009,'C')
    for t in [-2.414,-1.207,0,1.207,2.414]:
     a.cyl(P(d,t,.022),.012,.054,'gi','z',8)
     a.cyl(P(d,t,.051),.017,.012,'bolt','z',7)
   # The paler eave strip has two turned hems and a very narrow outward overhang.
   a.box(P(2.81,0,-.123),(.057,w,.252),'脇白',.004)
   a.box(P(2.803,0,-.248),(.087,w,.026),'送電鼠',.005)
   a.box(P(2.745,0,.023),(.203,w,.018),'亜鉛',.003)
   for t in [-.25*w,.25*w]:
    girder(a,P(.17,t,-.132),P(2.748,t,-.132),(.061,.189),m,.006,'L')
   # Interleaving horizontal cable rack, flanges, mounting strip, line of open T8 fixtures.
   girder(a,(u*1.921,-w/2,4.266),(u*1.921,w/2,4.266),(.197,.112),m,.006,'C')
   for y in [-w*.244,w*.244]:
    fluorescent(a,(u*1.921,y,4.128),2.41,True,type_ in [0,3] and not (u==-1 and y<0),0.,broken=type_==3 and y<0 and u==1)
   if boost:
    for j in (-1,1):
     luminaire('構内照明４灯',(u*1.921,j*w*.244,4.042),5.581,(.185,2.302),(.864,.931,1.) if type_==0 and u==1 else (1.,.917,.756))
   else:
    luminaire('構内照明４灯',(u*1.921,0,4.042),10.134,(.17,5.426),(1.,.951,.825))
   a.pipe([(u*1.771,-w/2,4.271),(u*1.771,-w*.12,4.231),(u*1.771,w/2,4.271)],.016,'cable',8)
   for y in [-2.46,-.471,.471,2.46]:
    a.box((u*1.921,y,4.226),(.261,.035,.076),'alu',.003)
   # Primary loom above the Chuo track, smaller communication cables at the opposite edge.
   if u>0:conduit(a,u*1.48,0,w,4.057,boost)
   else:
    for i in range(5):
     v=-.983+.055*i
     hanger_wire(a,(v,-w/2,4.248),(v,w/2,4.248),.059+.014*(i%3),.024 if i==2 else .019,'cable',N=11)
    for t in [-w*.416,.0,w*.416]:
     for j in (-1,1):a.cyl((-.875+.166*j,t,4.316),.007,.371,'alu','z',8)
     a.box((-.875,t,4.142),(.366,.055,.024),'送電鼠',.003)
   if type_ in (0,1):
    brace(a,P(.27,-w*.489,-.289),P(2.564,w*.487,-.292),.037,'伝声棟')
    brace(a,P(.27,w*.489,-.287),P(2.564,-w*.487,-.279),.037,'伝声棟')
  a.finish()
 return kit
def folded_rail(a,x,y):
 # Original double height stainless guard at the small step near the head of the platform.
 b=Shape('折り返し防護柵')
 m='衛生鋼';length=2.375
 b.box((0,0,ZP+.061),(.589,length,.123),'縁朱',.017)
 b.box((0,0,ZP+.126),(.584,length-.004,.021),'足元注意',.005)
 b.box((0,0,ZP+.145),(.465,length-.038,.021),'tread',.004)
 for f in (-1,1):
  u=f*.192
  b.pipe([(u,-1.102,ZP+.135),(u,-1.102,ZP+.92),(u,-.759,ZP+1.07),(u,1.103,ZP+1.07),(u,1.103,ZP+.128)],.0228,m,13,.149)
  for t in [-1.102,0,1.103]:
   if t==0:b.cyl((u,t,ZP+.584),.021,.954,m,'z',14)
   b.cyl((u,t,ZP+.168),.056,.049,'inox','z',16)
   for j in range(7):b.cyl((u,t,ZP+.215+j*.089),.0238,.088,'誘導' if j%2==0 else 'black','z',11)
  b.cyl((u,0,ZP+.607),.018,2.21,m,'y',12)
  b.rod((u,0,ZP+.889),(.489*f,0,ZP+.729),.019,m,11)
  b.cyl((u,0,ZP+.9),.028,.059,'satin','z',15)
  b.pipe([(f*.51,0,ZP+.003),(f*.51,0,ZP+.716),(u,0,ZP+.861)],.022,m,13,.086)
  for j in range(6):b.cyl((f*.51,0,ZP+.16+j*.086),.0236,.086,'誘導' if j%2 else 'blackpaint','z',12)
  b.cyl((f*.51,0,ZP+.012),.062,.031,'silver','z',17)
 b.finish((x,y,0))
def structural_beam(a,x,y,half=2.129,h=4.012):
 for f in [-1,1]:
  u=x+f*(half-.136)
  a.box((u,y,(4.69+h)/2),(.087,.099,4.69-h),'伝声棟')
  a.box((u,y,4.601),(.137,.103,.042),'亜鉛')
 girder(a,(x-half,y,h),(x+half,y,h),(.111,.087),'送電鼠',.007,'C')
def wayfinding(x,n):
 a=Shape('駅名標の吊り金具')
 for y in [-48.6,-19.38,-80.55,-125.07,-148.33,-208.23]:
  structural_beam(a,x,y)
  for f in (-1,1):
   no=str(n-int(f>0))
   X=x+f*(.85 if f<0 else .972)
   # Left face of platform 4 and the upper lip are both in the 66 mm field.
   w=1.844 if f<0 else 1.741
   L='J_way'+no+'L';R='J_way'+no+'R'
   board(X,y,3.52,w,.546,L if f<0 else R,R if f<0 else L,top=3.981,depth=.175,power=2.374,tag='乗り場 '+no)
 for y in [-27.913,-64.861,-114.12,-155.32,-180.3,-217.06]:
  for j,f in enumerate((-1,1)):
   no=str(n-j);u=x+f*1.513
   # A positive 90 degrees aims the front plate towards +X, the rear towards -X.
   board(u,y,3.547,2.069,.555,'J_name'+no,'J_rev'+no,4.016,'mild',.139,.759,True,pi/2,tag='駅名標')
   girder(a,(u,y-1.226,4.051),(u,y+1.226,4.051),(.079,.079),'送電鼠',.007,'C')
   for v in [-1.124,1.124]:a.cyl((u,y+v,4.33),.022,.556,'亜鉛','z',9)
 for y in [-37.335,-73.978,-132.2,-188.63]:
  structural_beam(a,x,y,1.792)
  clock((x-.841,y,3.573),.543,4.019,0,'A',tshift=16*60)
  board(x+.705,y,3.568,1.832,.428,'J_exit' if y>-131. else 'J_west',top=4.014,depth=.174,power=.831)
 for j,s in enumerate(ROWS):
  if j in (12,13,14,15,25,26,27,28):continue
  if j%3==1 and j not in [1,4,10]:
   for f in (-1,1):
    alarm((x+.151*f,s,ZP),f,True,2.97)
    u=x+f*.246
    a.box((u,s,3.104),(.225,.239,.407),'white',.006)
    for g in (-1,1):a.plate((u,s+.121*g,3.104),(.216,.389),ink('J_sos'),'-y' if g<0 else 'y')
   if j%2:fire((x+.138,s+.399,ZP),1)
  elif j%3!=2:
   for q,f in enumerate((-1,1)):
    panel(a,(x+f*.142,s,2.386),(.198,.758),'J_post'+str(n-q),f,.029,'ivory',0.,False,True)
  if j%4==2:
   speaker((x-.491,s,3.784),.177 if j%8==2 else pi-.13,.192,.507,False)
  if j%7==0:
   tv((x+1.21,s,3.835),-.297 if j%14==0 else pi+.275,.543)
 for y in [-20.4,-25.10,-44.735,-213.05]:
  folded_rail(a,x,y)
 a.finish()
def roof(x,number,kit):
 """Each regular bay sits independently on its two pillars. Two openings lead into the station building."""
 posts={}
 for i,y in enumerate(ROWS):
  # Above the paid-area stairwells this primary beam gives way to portal supports.
  if i in [12,13,14,15,25,26,27,28]:continue
  v=2 if i%4==0 else 1 if i%3==1 else 0
  if v not in posts:posts[v]=column(v).finish((x,y,0))
  else:clone(posts[v],(x,y,0))
 for j in range(len(ROWS)-1):
  y=ROWS[j]-BAY*.5
  if j in [11,12,13,14,15,24,25,26,27,28]:continue
  key=[1,0,2,1,3,0,1,2,1][j%9],j in range(11) and number==4
  if key not in kit:kit[key]=bay_kit(*key)
  inst('上家一間 '+str(j+1),kit[key],(x,y,0))
 for i in [0,-1]:
  a=Shape('上家木口')
  for f in (-1,1):
   girder(a,(x,ROWS[i],4.381),(x+f*2.837,ROWS[i],4.957),(.087,.361),'脇白',.007,'C')
  a.finish()

def concourse(k,ya,yb):
 """Over-track access. Two flights separated by an intermediate landing, paid corridor common to the islands."""
 high=7.926;mid=(ya+yb)*.5
 A=Shape('橋上駅舎 柱と床 '+str(k))
 west=k==2
 for y in [ya+.558,mid-2.611,yb-.55]:
  girder(A,(-2.711,y,7.263),(22.96,y,7.263),(.624,.874),'送電鼠',.037)
  for x in [-2.394,9.718,21.827]:
   A.box((x,y,.135),(.628 if x!=9.718 else .485,.788,1.014),'brushed',.045)
   girder(A,(x,y,.61),(x,y,7.248),(.421,.468),'脇白',.037)
   A.box((x,y,.655),(.503,.649,.082),'weld',.011)
   A.box((x,y,6.734),(.471,.591,.372),'伝声棟',.008)
   for f in (-1,1):
    if x<0 and f==-1 or x>20 and f==1:continue
    # Clearance over the full pantograph envelope.
    girder(A,(x+f*.101,y,5.988),(x+f*1.083,y,6.989),(.327,.278),'送電鼠',.014)
 for x in PLATFORMS:
  # Stair climbs to the west and emerges in the opening between transverse beams.
  y0=yb-1.716
  count=40
  d=.299;rise=(high-ZP)/count;landing=1.587
  foot=y0-count*d-landing
  width=1.95
  for q in [0,1]:
   beg=y0-q*(d*20+landing);h0=ZP+q*20*rise
   for j in range(20):
    z=h0+(j+1)*rise
    y=beg-(j+.5)*d
    A.box((x,y,z-.124),(width,d+.0002,.248),'kerb',.004)
    A.box((x,y+.134,z), (width-.071,.054,.009),'tread',.002)
    A.box((x,y+.151,z-.039),(width-.072,.008,.039),'警告')
   for f in (-1,1):
    u=x+f*(width/2-.063);end=beg-d*20;h=h0+20*rise
    girder(A,(u,beg,h0-.146),(u,end,h-.151),(.153,.286),'溝',.013)
    A.beam((u,beg,h0+.376),(u,end,h+.359),(.06,.975),'明り',.009)
    for level in [.751,.977]:
     A.rod((u-f*.051,beg,h0+level),(u-f*.051,end,h+level),.026,'衛生鋼',11)
     A.rod((u-f*.051,end,h+level),(u-f*.051,end-landing,h+level),.026,'衛生鋼',11)
    for v in range(6):
     A.cyl((u,beg-v*d*4,h0+v*rise*4+.492),.026,1.002,'欄干','z',9)
   if q==0:
    A.box((x,beg-d*20-landing/2,h-.126),(width,landing,.252),'brushed',.013)
    for f in [-1,1]:
     A.box((x+f*(width*.5-.068),beg-d*20-landing*.5,(h+ZP)*.5),(.108,landing,h-ZP+.027),'モルタル留め')
     A.box((x+f*.81,beg-d*20-.197,(h+ZP)*.5),(.196,.261,h-ZP),'brushed')
  for f in [-1,1]:
   for p,q in [(ya,foot-.06),(y0-3.845,yb)]:
    if q-p>.04:A.box((x+f*.547,(p+q)/2,high-.168),(1.094,q-p,.336),'brushed',.006)
   girder(A,(x+1.192*f,ya,7.423),(x+1.192*f,yb,7.423),(.239,.437),'伝声棟',.016)
   spec_fence(A,None,x+1.124*f,foot,high,y0-3.845-foot,1.211,fill='rod')
   for j in range(10):
    yi=ya+1.421+j*(yb-ya-2.96)/9
    fluorescent(A,(x+1.872*f,yi,6.714),2.314,True,k==1,1.022)
    A.cyl((x+1.872*f,yi,7.169),.026,.819,'送電鼠','z',8)
   A.box((x+f*.899,mid,2.817),(.163,.238,3.415),'古灰',.007)
  A.box((x,y0-11.31,2.783),(1.707,.176,3.339),'古灰',.009)
  A.box((x,y0-11.49,2.817),(1.53,.238,2.451),'greybox',.023)
  A.box((x,y0-11.632,2.816),(1.396,.053,2.303),'ivory',.008)
  girder(A,(x,yb-.419,4.115),(x,yb-.419,6.952),(.143,.176),'脇白',.013)
  A.box((x,yb-.419,4.164),(1.71,.213,.172),'伝声棟',.007)
  board(x,yb-.419,3.784,2.28,.502,'J_west' if west else 'J_exit',top=4.122,cover='mild')
 for x0,x1 in [(-2.921,PLATFORMS[0]-1.094),(PLATFORMS[0]+1.094,PLATFORMS[1]-1.094),(PLATFORMS[1]+1.094,26.54)]:
  A.box(((x0+x1)/2,mid,high-.168),(x1-x0,yb-ya,.336),'brushed',.007)
 for y in [ya,yb]:
  A.box((11.805,y,high-.293),(29.482,.325,.724),'脇白',.019)
  A.box((11.805,y,high+.316),(29.482,.277,.649),'明り',.016)
  A.box((11.805,y,high+2.921),(29.482,.246,1.573),'欄干',.013)
  for j in range(17):
   u=11.806+(j-8)*1.728
   A.box((u,y,high+1.378),(1.713,.028,1.511),'marine',.005)
   A.box((u+.843,y,high+1.378),(.081,.161,1.537),'溝',.006)
 for f in (-1,1):
  u=11.805+14.532*f
  for z,h in [(.504,1.013),(2.961,1.332)]:
   A.box((u,mid,high+z),(.395,yb-ya,h),'脇白',.015)
  for j in range(14):
   v=(yb-ya)/14;y=ya+(j+.5)*v
   A.box((u,y,high+1.648),(.044,v-.014,1.314),'window')
   A.box((u,y+v/2,high+1.711),(.249,.124,1.64),'伝声棟')
  for y in [ya+.042,yb-.042]:
   down(A,[(u+.455*f,y,high+3.919),(u+.371*f,y,high+3.457),(u+.371*f,y,high-.658),(u+.177*f,y,high-.979),(u+.177*f,y,-.02)],.093,'亜鉛')
 A.box((11.799,mid,high+3.76),(30.072,yb-ya+.714,.329),'古灰',.007)
 for j in range(8):
  y=ya+(j+.5)*(yb-ya)/8
  for x in PLATFORMS:
   fluorescent(A,(x,y,high+3.484),2.383)
   girder(A,(x-6.393,y,high+3.556),(x+6.393,y,high+3.556),(.148,.142),'送電鼠')
 A.finish()
def islands():
 kits={}
 for x,n in zip(PLATFORMS,[4,2]):
  with group(str(n)+'・'+str(n-1)+'番線 御茶ノ水'):
   deckwork(x,n)
   roof(x,n,kits)
   wayfinding(x,n)
 for k,i in enumerate([11,24]):
  concourse(1+k,ROWS[i+5],ROWS[i])
def steelwork(b,y,index,here=True):
 h=6.926
 for x in [-2.453,21.711]:
  b.cyl((x,y,.09),.337,.866,'form','z',11)
  b.box((x,y,.541),(.527,.532,.066),'weld',.006)
  studs(b,(x,y,.579),2,2,(.392,.388),.026,'bolt','z')
  if index%3==1:
   b.cyl((x,y,h/2+.486),.229,h-.173,'brushed','z',16,.166)
   b.cyl((x,y,h+.397),.18,.087,'送電鼠','z',12)
   for u in [h-.342,h+.218,2.74,.778]:
    b.cyl((x,y,u),.188+(7.-u)*.009,.094,'溝','z',14)
  else:
   girder(b,(x,y,.582),(x,y,7.315),(.349,.352),'溝',.018)
   b.box((x,y,7.337),(.374,.375,.042),'送電鼠')
   for z in (1.942,h-.318,h+.252):
    b.box((x,y,z),(.432,.432,.041),'溝')
    for j in [-1,1]:
     b.box((x+j*.183,y,z),(.026,.409,.227),'溝',.004)
     if here:studs(b,(x+j*.197,y,z),2,2,(.267,.148),.021,'gi','x' if j>0 else '-x')
  girder(b,(x,y,5.716),(x+(.942 if x<0 else -.942),y,6.641),(.133,.142),'送電鼠',.009)
  b.box((x,y,6.694),(.398,.437,.232),'送電鼠',.005)
  for z in (4.773,5.543,5.917):
   u=x+(-.362 if x<0 else .362)
   b.box(((x+u)/2,y,z),(.513,.079,.076),'溝')
   insulator(b,(u,y,z+.033),(u,y,z+.261),'porcelain',3,.068)
 if index%4==0:
  girder(b,(-2.703,y,h),(22.045,y,h),(.318,.679),'送電鼠',.017)
  for u in np.arange(-2.323,21.85,1.322):
   for s in (-1,1):b.box((u,y+.084*s,h),(.017,.158,.629),'溝')
 else:
  m='送電鼠'
  for f in [-1,1]:
   v=y+f*.196
   for z in [h+.294,h-.294]:girder(b,(-2.743,v,z),(22.084,v,z),(.072,.091),m,.009,'L')
   for j in range(29):
    u=-2.582+.844*j
    b.beam((u,v,h-.286),(u+.429,v,h+.286),(.04,.052),m)
    b.beam((u+.429,v,h+.286),(u+.844,v,h-.286),(.04,.052),m)
    if not j%2:
     b.box((u,v,h),(.047,.046,.62),m)
     b.box((u,v,h-.233),(.173,.047,.132),'溝',.007)
     b.box((u,y,h+.264),(.062,.411,.056),m)
     if here:studs(b,(u,v+.03*f,h-.224),2,2,(.106,.059),.009,'bolt','y' if f>0 else '-y')
def railway():
 # Separate route bed under the right-of-way; JR at grade exits east on embankment.
 with group('中央・総武線 架線柱と軌道'):
  poles=[-316,-290,-264,-242,-221,-201,-177,-147,-124,-98,-72.6,-49.5,-24.3,-3.7,18.7,39.1,62.3,88.2,113.,140.1,168.,198.,228.,258.,288.,319.,350.,382.,415.,448.,481.,514.,547.,580.,613.,646.]
  a=Shape('線路高架と保守空間')
  a.box((9.706,165.,-.877),(25.107,962.,.794),'darkcon')
  from trackbed import aisle,aggregate
  a.box((9.706,165.,-.432),(24.987,962.,.188),aggregate(1))
  for i,x in enumerate(PLATFORMS):aisle(i,x)
  for x in [-2.42,9.72,21.814]:
   a.box((x,165,-.305),(.532,962.,.202),'brushed',.012)
   a.cyl((x-.261,165,-.153),.076,962.,'wire','y',8)
  a.finish()
  for i,x in enumerate(RAILS):
   if i==0:focus=(-58.6,117.)
   elif i==1:focus=(-72.,108.)
   else:focus=(-28.,99.)
   roadbed('J',x,poles[0],poles[-1],focus=focus)
   spans(x,poles)
  # Feeders are supported above and outside the pantograph's swept width.
  prototype={}
  for j,y in enumerate(poles):
   full=-102<y<129
   bridge=any(a0<y<b0 for a0,b0 in [(-193,-162),(-115,-82)])
   k=(j%3,j%4==0,full)
   if not bridge:
    if k not in prototype:
     a=Shape('架線柱 トラス')
     steelwork(a,0,j,full)
     prototype[k]=a.finish((0,y,0))
    else:clone(prototype[k],(0,y,0))
   b=Shape('支持点 '+str(j+1))
   for v in (-1,1):
    u=(-2.453 if v<0 else 21.711)+v*.362
    if j:
     for z in (5.034,5.804,6.178):
      hanger_wire(b,(u,poles[j-1],z),(u,y,z),.41 if z>5.1 else .33,.019 if z>5.1 else .014,'wire')
   if bridge:
    b.box((9.66,y,6.806),(24.977,.173,.361),'溝')
    for x in [-2.392,9.718,21.827]:b.box((x,y,7.167),(.202,.192,.681),'送電鼠')
   for x in RAILS:suspension(b,x,y,j)
   b.finish()
def build():
 islands()
 railway()

