"""The four operators. Outer skin, door pockets, moving leaves, glazed openings.
The vertical origin is the rail crown. Nominal centres of coupled cars are 18 or 20 m.
"""
from form import *
from optics import palette,chip,lit,ink,resolve
from scoreboard import open_fraction,travel,mounted_shake
from dataclasses import dataclass
palette.update({
 '京急朱':('bb1029',.24,.168,.42,'lacquer'),
 '京急白':('e5dfce',.241,.139,.321,'enamel'),
 '茜':('d71324',.215,.194,.39,'lacquer'),
 '丸ノ内窓柱':('b41625',.23,.16,.36,'lacquer'),
 '浅草朱':('e45459',.24,.142,.33,'lacquer'),
 '歌舞伎黒':('20202b',.198,.276,.319,'lacquer'),
 '中央快速':('f0731d',.285,.119,.245,'enamel'),
 '総武':('e7b927',.261,.145,.256,'enamel'),
 '室内白':('e6e1d5',.294,.014,.13,'enamel'),
 '室内桜':('e3d3c9',.32,.018,.078,'enamel'),
 '床灰':('8c9193',.313,.03,.047,'vinyl'),
 '床藤':('635e68',.362,.08,.0,'vinyl'),
 '床砂':('b4a889',.369,.045,.019,'vinyl'),
 '床黒':('454349',.434,.031,.0,'rubber'),
 '床赤':('ac5056',.341,.073,.08,'vinyl'),
 '床桃':('cf7f81',.33,.036,.097,'vinyl'),
 '床扉':('e7b62e',.389,.015,.068,'rubber'),
 '化粧板':('cbc6b8',.327,.051,.13,'enamel'),
 '車体銀':('a4a4a6',.321,.87,.023,'hairline'),
 '戸袋':('888b8e',.253,.89,0.,'hairline'),
 '真砂':('88847d',.484,.227,0.,'cast'),
 '幕板':('44474c',.369,.37,0.,'paint'),
 '引戸':('b9b6af',.223,.83,.0,'hairline'),
 'ミトン':('766454',.342,.06,.061,'abs'),
 '座布':('5b5664',.685,0.,0.,'wool'),
 '座茶':('674345',.553,0.,.074,'cloth'),
 '葡萄':('703637',.519,0.,.114,'cloth'),
 '藍':('343d56',.63,.0,0,'wool'),
 '優先':('716081',.616,0.,0.,'wool'),
 '炭':('383338',.606,0.,0.,'cloth'),
 '京急紺':('1c314d',.343,.16,.076,'abs'),
 '吊紅':('ac2524',.309,.096,.117,'abs'),
 '吊白':('d9d6c9',.279,.0,.06,'abs'),
 'ベルト':('302f2e',.506,0.),
})
@dataclass(frozen=True)
class Train:
 code:str
 name:str
 width:float
 length:float
 floor:float
 pitch:float
 wheelbase:float
 wheel:float
 coat:str
 stripe:str
 inside:str
 seats:str
 glass:str
 rail:float
 @property
 def x(self):return self.width*.5
 @property
 def y(self):return self.length*.5-.226 if self.code!='A' else 8.75
 @property
 def slots(self):return (-7.2,-2.4,2.4,7.2) if self.code in 'JB' else (-5.3,0.,5.3)
 @property
 def hand(self):return 1 if self.code=='J' else -1
 @property
 def jr(self):return self.code in 'JB'
 @property
 def finish(self):return {'M':'床桃','A':'床砂','J':'床砂','K':'床灰','B':'床灰'}[self.code]
 @property
 def side(self):return self.coat
 def zones(self,cab):
  front=self.y-(1.86 if self.code=='A' else 1.88 if self.jr else 1.887)
  lo=-front if cab<0 else -self.y+.023
  hi=front if cab>0 else self.y-.023
  for j,y in enumerate((*self.slots,hi+.659)):
   up=y-.659
   if up>lo+.014:yield lo,up,j
   lo=y+.659
TYPES={t.code:t for t in [
 Train('A','都営5500形',2.760,18.,1.130,12.,2.1,.430,'車体銀','浅草朱','室内白','座布','window',1.435),
 Train('K','京急新1000形',2.830,18.,1.134,12.,2.1,.430,'京急朱','京急白','室内白','座茶','marine',1.435),
 Train('M','丸ノ内2000系',2.780,18.,1.105,12.,2.0,.430,'茜','silver','室内桜','炭','window',1.435),
 Train('J','中央E233系',2.950,20.,1.130,13.8,2.1,.430,'車体銀','中央快速','室内白','座茶','marine',1.067),
 Train('B','総武E231系',2.950,20.,1.130,13.8,2.1,.430,'車体銀','総武','室内白','藍','marine',1.067),
]}
def spans(lo,hi,limits,base):
 start=lo
 for a,b,m in limits:
  if b<=lo or a>=hi:continue
  if start<a:yield start,min(a,hi),base
  yield max(start,a),min(hi,b),m
  start=max(start,b)
 if start<hi:yield start,hi,base
def lining(t):
 if t.code=='K':return [(1.684,3.041,t.stripe)]
 if t.jr:return [(1.509,1.829,t.stripe),(3.071,3.238,t.stripe)]
 if t.code=='A':return [(3.098,3.248,t.stripe)]
 if t.code=='M':return [(3.042,3.20,t.stripe)]
 return []
def seam_x(t,z):
 # E233 lower side returns toward the longitudinal beams.
 return t.x-(min(.054,max(0,1.42-z)*.058+max(0,1.127-z)*.151) if t.jr else 0)
def shell_band(a,t,f,y,w,lo,hi,metal=None):
 for z0,z1,mat in spans(lo,hi,lining(t) if metal is None else [],metal or t.coat):
  if z1-z0<.0002:continue
  sublevels=[z0]+[z for z in (1.12,1.26,1.42) if z0<z<z1 and t.jr]+[z1]
  face=[(f*seam_x(t,z),z) for z in sublevels]
  back=[(x-f*.012,z) for x,z in face[::-1]]
  a.profile((0,y,0),face+back,w,mat,'y')
def window_shape(t,w):
 width=min(w-1.303,2.37 if w>3.62 else 2.071)
 if w<3.:width=min(1.63,w-1.021)
 return max(.32,width)
def window(a,t,f,lo,hi,index,inner,layout,ordinal=0):
 s=t.code;yc=(lo+hi)*.5;w=hi-lo;xx=t.x;fl=t.floor;X=lambda d:f*(xx-d)
 oy=yc
 W=window_shape(t,w);H=.939 if s=='A' else .943 if t.jr else .882
 z=fl+1.274;rad=.115 if t.jr else .093 if s=='A' else .061
 skin=t.stripe if s=='K' else t.coat
 shell_band(a,t,f,yc,w,fl-.211,z-.584)
 shell_band(a,t,f,yc,w,z+.586,3.31)
 # Exterior pressed panel around the aperture. The inner liner is a separate moulding.
 offset=(-1 if index==0 else 1)*max(0,.704-(w-W)*.5) if w<3. else 0
 yc+=offset
 outer=shift2(rr(w,1.17,.0004,6),-offset,0)
 if ordinal and w>1.69 and index in (0,3):
  from portalglass import port
  port(a,t,f,oy,z,w,ordinal,inner)
 elif w>1.69:
  a.annulus((X(.006),yc,z+.001),outer,rr(W+.027,H+.027,rad+.015,6),.012,skin)
  a.frame((X(.006),yc,z),(W+.042,H+.042),.025,rad+.019,.025,'gasket',n=7)
  a.frame((X(.015),yc,z),(W+.004,H+.004),.029,rad+.004,.012,'polish',n=7)
  a.frame((X(.024),yc,z),(W-.022,H-.022),.021,rad-.008,.015,'rubber')
  if ordinal:
   from portalglass import wide
   wide(a,t,f,index,ordinal,yc,z,W,H)
  else:a.slab((X(.024),yc,z),(W-.032,H-.032),.009,rad-.016,t.glass,n=9)
  if W>=1.5:
   a.box((X(.018),yc,z),(.042,.026,H-.022),'satin',.0026)
   a.box((X(-.0034),yc,z),(.003,.012,H-.031),'rubber')
   a.box((X(.052),yc,z),(.044,.033,H-.019),'polish',.002)
   a.box((X(.075),yc,z),(.006,.016,H-.04),'gasket')
   if s in 'AKB':
    a.box((X(.039),yc+W*.25,z+.11),(.023,W*.5-.03,.018),'silver',.0016)
    a.box((X(.051),yc+W*.25,z+.115),(.009,W*.5-.047,.007),'rubber')
   for sign in ([] if ordinal else [-1,1]):
    a.box((X(.077),yc+sign*.099,z+.304),(.029,.127,.026),'alu',.0033)
    a.box((X(.096),yc+sign*.09,z+.298),(.011,.031,.011),'gasket')
  # Every occupied leaf travels inside a pocket. No slider cuts the glass.
  if inner:
   a.annulus((X(.105),yc,z+.001),outer,rr(W-.021,H-.027,rad-.003,6),.027,t.inside)
   a.frame((X(.084),yc,z),(W+.004,H+.004),.081,rad,.026,'化粧板',n=8)
   a.frame((X(.118),yc,z),(W+.055,H+.055),.015,rad+.029,.023,'satin',n=7)
   a.frame((X(.121),yc,z),(W+.025,H+.025),.013,rad+.014,.016,'rubber',n=6)
   a.frame((X(.124),yc,z),(W-.005,H-.005),.009,rad-.004,.009,'polish',n=6)
   a.box((X(.148),yc,z-H/2-.024),(.058,W-.098,.031),'silver',.0061)
   a.box((X(.173),yc,z-H/2-.007),(.016,W-.122,.012),'化粧板',.002)
   if s in 'MJA':
    a.rod((X(.141),yc-W*.465,z-.184),(X(.141),yc+W*.465,z-.184),.0108,'polish',12)
    for sy in (-1,1):
     a.cyl((X(.141),yc+sy*W*.471,z-.184),.015,.074,'satin','y',12)
     a.box((X(.109),yc+sy*W*.477,z-.184),(.061,.035,.063),'alu',.005)
   # Tokyo window notices occupy a small part of one light, never both.
   if not ordinal and (index==1 or (index==2 and s=='K')):
    a.plate((X(.0292),yc-.61,z+.254),(.281,.092),ink('hold',factor=.83),'-x' if f>0 else 'x')
 else:
  a.box((X(.006),oy,z+.001),(.012,w,1.17),skin)
  if inner:a.box((X(.106),oy,z+.001),(.029,w,1.17),t.inside,.0017)
 yc=oy
 if inner:
  for low,high in [(fl,z-.584),(z+.586,3.305)]:
   a.box((X(.106),yc,(low+high)*.5),(.027,w,high-low),t.inside,.001)
  for side in (-1,1):
   by=yc+side*(w*.5-.015)
   a.box((X(.117),by,fl+.977),(.029,.03,1.974),'引戸',.0023)
   a.box((X(.115),by-side*.026,fl+.965),(.016,.019,1.93),'化粧板',.001)
  # Door pockets carry narrow posters, with a retaining lip and recessed glazing.
  if w>2.85 and layout is not None:
   for sy in (-1,1):
    Y=yc+sy*(w+W)*.25
    panel=min(.462,(w-W)*.36)
    a.box((X(.125),Y,2.515),(.019,panel+.027,panel*1.414+.029),'satin',.0037)
    a.plate((X(.135),Y,2.515),(panel,panel*1.414),ink('poster%02d'%((index*3+layout+(2 if sy>0 else 4)+(1 if f<0 else 0))%12)+'.jpg',r=.287),'-x' if f>0 else 'x')
    a.slab((X(.138),Y,2.515),(panel+.002,panel*1.414+.002),.003,.003,'pane',n=2)
 # Car class, routing panel and black pressure seals under edges.
 if index==1 and hi-lo>2.2:
  mid_y=yc+.046
  a.slab((X(-.005),mid_y,3.007),(.78,.201),.024,.048,'gasket',n=5)
  a.slab((X(-.016),mid_y,3.007),(.749,.176),.017,.035,'screen',n=6)
  a.plate((X(-.025),mid_y,3.007),(.702,.153),ink(s+'_destination',1.52,.295),'-x' if f<0 else 'x')
  a.slab((X(-.028),mid_y,3.007),(.728,.166),.004,.024,'pane',n=6)
 for side in (-1,1):
  a.box((X(.0017),yc+side*(w*.5-.011),fl+.96),(.0064,.013,1.921),'satin' if t.jr or s=='A' else skin,.0014)
 if s=='M':
  # The pulse wave is inlaid in the silver header.
  for k in range(max(1,round(w/.803))):
   unit=w/max(1,round(w/.803))
   for b in (-1,1):
    a.pipe([(X(-.0022),lo+(k+i/20)*unit,3.138+.032*b*sin(T*i/20)) for i in range(21)],.0043,'茜',5)
def sill(a,t,f,y,inner):
 z=t.floor
 X=lambda d:f*(t.x-d)
 shell_band(a,t,f,y,1.318,z-.211,z-.059)
 shell_band(a,t,f,y,1.318,z+1.881,3.31)
 a.box((X(.058),y,z-.034),(.168,1.354,.057),'alu',.0044)
 a.box((X(.078),y,z-.007),(.206,1.337,.014),'satin',.002)
 a.box((X(-.015),y,z-.052),(.022,1.367,.023),'satin',.002)
 for k in range(8):a.box((X(-.013+k*.024),y,z+.0003),(.005,1.331,.002),'mild')
 for j in (-1,1):
  # Return at the slotted reveal, with a felt seal on either side of the pocket.
  for x in (.015,.085):
   a.box((X(x),y+j*.658,z+.941),(.023,.023,1.889),'satin',.0015)
   a.box((X(x+(.014 if x<.03 else -.014)),y+j*.66,z+.938),(.005,.031,1.886),'rubber')
  if inner:
   a.box((X(.101),y+j*.668,z+.941),(.032,.041,1.89),'polish',.002)
   a.box((X(.136),y+j*.671,z+1.016),(.014,.023,1.78),'lemon',.0011)
   if t.code in 'MJ':
    A=y+j*.723
    a.pipe([(X(.123),A,z+.224),(X(.198),A,z+.262),(X(.206),A,z+.489),(X(.206),A,z+1.58),(X(.18),A,z+1.673),(X(.121),A,z+1.721)],.014,'polish',12,.075)
    for h in (.227,1.717):a.cyl((X(.13),A,z+h),.025,.028,'satin','x',14)
   if t.jr:
    a.slab((X(-.005),y+j*.739,z+1.076),(.094,.227),.019,.019,'mild')
    a.cyl((X(-.016),y+j*.739,z+1.103),.033,.015,'polish','x')
    a.cyl((X(-.024),y+j*.739,z+1.103),.024,.011,'lemon','x')
    a.cyl((X(-.031),y+j*.739,z+1.103),.018,.005,'polar','x')
 if inner:
  a.box((X(.114),y,z+1.997),(.12,1.341,.237),t.inside,.01)
  a.box((X(.156),y,z+1.891),(.043,1.326,.037),'化粧板',.006)
  a.slab((X(.159),y,z+1.871),(.142,.016),.018,.005,'lens',n=5)
 a.slab((X(-.004),y,3.159),(.169,.077),.019,.017,'mild',n=3)
 a.slab((X(-.021),y,3.16),(.134,.048),.022,.014,'lens',n=4)
def leaf(q,t,f,d,y,interior=True,coat=False):
 # Both skins stop short of the central rubber, and fold into a recessed tray.
 # At full travel the leading edge of the glass stays clear of the pocket window.
 z=t.floor;X=lambda a:f*(t.x-a);jc=t.code
 yy=y+d*.3305
 ctrl='浅草朱' if jc=='A' else '引戸' if t.jr else t.coat
 outer='京急白' if jc=='K' else ctrl
 inn='引戸' if jc in 'KA' else t.inside
 zw=z+1.182
 W,H=(.418,1.025) if jc=='A' else (.43,1.111) if t.jr else (.411,1.077)
 # The bottom of the Keikyu window and waist band are separated by enamel.
 if jc=='K':H=1.012;zw=z+1.222
 R=.084 if jc in 'KM' else .061
 lo=1.684 if jc=='K' else zw-H*.5-.06;hi=zw+.5*H+.073
 pp=shift2(rr(W,H,R,6),d*.019,zw-(hi+lo)*.5)
 for outside,xx,paint in [(True,.0355,outer),(False,.0645,inn)]:
  q.annulus((X(xx),yy,(hi+lo)/2),rr(.641,hi-lo,.0005,6),pp,.008,paint)
  q.box((X(xx),yy,(lo+z+.009)*.5),(.008,.641,lo-z-.009),ctrl if outside else inn)
  q.box((X(xx),yy,(hi+z+1.896)*.5),(.008,.641,z+1.896-hi),paint)
 q.frame((X(.05),yy+d*.019,zw),(W+.023,H+.023),.042,R+.012,.026,'gasket',n=7)
 q.frame((X(.05),yy+d*.019,zw),(W+.031,H+.031),.039,R+.017,.008,'polish',n=7)
 if coat:
  from portalglass import glass
  glass(q,f,(X(.05),yy+d*.019,zw),W-.027,H-.027,R-.012,y*19+d*f,.00027)
 else:q.slab((X(.05),yy+d*.019,zw),(W-.027,H-.027),.008,R-.012,'window',n=8)
 q.box((X(.05),y+d*.0075,z+.944),(.042,.015,1.882),'rubber',.0026)
 q.box((X(.05),y+d*.646,z+.944),(.031,.018,1.882),'引戸',.0014)
 q.box((X(.05),yy,z+.018),(.034,.636,.022),'mild')
 if interior:
  q.box((X(.0698),yy,z+.067),(.003,.633,.115),'satin',.0012)
  for i in (-1,1):
   q.cyl((X(.0721),yy+i*.25,z+.072),.0042,.0025,'bolt','x',8)
  q.box((X(.0692),y+d*.037,z+.994),(.0025,.037,1.738),'lemon')
  q.box((X(.0694),yy,z+1.831),(.0024,.598,.007),'mild')
  if jc!='K':
   for out in (-1,1):
    norm='x' if f*out==1 else '-x'
    isA=jc=='A'
    q.plate((X(.05-out*(.00557 if coat else .0046)),yy+d*.019,zw-.189 if isA else zw+.036),(.175,.175) if isA else (.217,.09),ink('caution_round' if isA else 'care',r=.437,alpha=isA),norm)
   q.plate((X(.0715),yy,z+1.797),(.233,.052),ink('hold'),'-x' if f>0 else 'x')
 # Recessed pull on opening edge and a separate maintenance key.
 q.slab((X(.029),y+d*.103,z+.325),(.044,.136),.006,.019,'satin',n=4)
 q.slab((X(.025),y+d*.103,z+.325),(.023,.113),.004,.01,'mild',n=4)
 q.box((X(.0226),y+d*.096,z+.322),(.002,.003,.079),'gasket')
 q.cyl((X(.028),y+d*.57,z+.202),.011,.008,'bolt','x')
def carriage(t,cab=0,art=0,inner=True,ordinal=0):
 k=t.code;x=t.x;L=t.y*2;z=t.floor
 a=Shape(t.name+' 外板・窓・敷居')
 floor=Shape(t.name+' 台枠・床材')
 floor.box((0,0,z-.134),(2*x-.184,L-.021,.192),'幕板',.019)
 floor.box((0,0,z-.029),(2*x-.171,L-.043,.056),t.finish,.006)
 if inner:
  if k in 'MAJ':
   w=.638 if k=='M' else .53
   for side in (-1,1):
    if not ordinal:floor.box(((x-w*.5-.103)*side,0,z-.006),(w,L-.087,.015),'床赤' if k=='M' else '床黒')
   for q in t.slots:
    for side in (-1,1):
     if ordinal:
      floor.box(((x-.215)*side,q,z-.003),(.142,1.308,.011),'床扉')
     else:floor.box(((x-.346)*side,q,z-.003),(.445,1.346,.011),'床扉' if k!='M' else '床桃')
   for y in [j*1.75 for j in range(-4,5)]:
    floor.box((0,y,z-.004),(2*x-.238,.0035,.0093),'真砂')
 for f in (-1,1):
  for lo,hi,i in t.zones(cab):window(a,t,f,lo,hi,i,inner,art,ordinal)
  for y in t.slots:sill(a,t,f,y,inner)
  # kick rail, outboard extrusion and underside brackets
  floor.box((f*(x-.215),0,z-.239),(.16,L-.081,.092),'bogie',.008)
  floor.box((f*(x-(.095 if t.jr else .037)),0,z-.204),(.036,L-.078,.031),'satin' if k!='M' else '茜',.003)
  for y in range(-8,9,2):floor.box((f*(x-.278),y,z-.241),(.331,.077,.157),'cast',.005)
  # double-sided pulse/exterior trim on the overdoor band is clear of cab nose.
  if k=='M':
   for y in t.slots:
    a.pipe([(f*(x+.002),y-.658+j*.1316,3.138+.032*sin(j*T/10)) for j in range(11)],.005,'茜',6)
 floor.finish();a.finish()
def leaves(t,opening,travel_range=None,coat=False):
 for f in (-1,1):
  for d in (-1,1):
   b=Shape(t.name+(' 左' if f<0 else ' 右')+(' 後扉' if d<0 else ' 前扉'))
   for y in t.slots:leaf(b,t,f,d,y,True,coat)
   o=b.finish()
   if f==t.hand and opening:
    tr={'K':(37.25,39.65),'A':(95,96.8,102,104.35),'M':(125.1,126.9,131.3,133.6),'J':(172.8,175.25)}[opening]
    ts=[v for i in range(0,len(tr),2) for v in np.linspace(tr[i],tr[i+1],39)]
    localkey(o,'location',ts,lambda t0:d*.661*open_fraction(opening,t0),1)
