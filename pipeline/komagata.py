"""駒形橋, riveted tied arch over the Sumida.
A main through span, two deck arches and four cylindrical stone vantage points.
"""
from ironwork import *
from stationworks import *
from finishes import *
from utility import streetlamp
from palisade import wetface
from roadhardware import loops
HALF=38.85
OUTER=74.80
W=22.
H=7.257
palette.update({
 '群青':('4575b6',.379,.301,.119,'paint'),
 '橋脚青':('6a90b3',.408,.279,.088,'paint'),
 '水色手摺':('789aba',.385,.261,.096,'paint'),
 '青ボルト':('5583ad',.34,.374,.072,'paint'),
 'ランプ青':('4a6d82',.359,.286,.184,'paint'),
 '桁青影':('3a6090',.448,.307,.064,'paint'),
 '薄い縁':('9ba5aa',.527,.139,.054,'zinc'),
 '円柱花崗岩':('9c927e',.65,.0,.072,'stone'),
 '化粧目地':('625d55',.775,.0,.0,'stone'),
 '円柱下':('6e685e',.628,.014,.084,'stone'),
 '水垢':('3a382c',.673,.022,.132,'stone'),
 '基礎青':('697985',.481,.277,.097,'paint'),
 'グリル鋼':('253536',.497,.514,.017,'steel'),
 '扇格子':('2d5463',.324,.328,.043,'paint')})
@lru_cache(None)
def colour(label):
 a,b,r,s={'arch':('507ab8','4f5c67',.372,.983),
 'side':('6790bd','70553e',.408,.628),'rail':('89aaca','785333',.389,.656),
 'lower':('356395','3f4e62',.446,.771),'lamps':('527594','605b46',.351,.927)}[label]
 return rubbed('駒形橋 '+label,a,b,'run',r,s)
def rib_main(x):
 # Centreline of the arch. Springs sit below the tie; the outer flange rises over the two portals.
 return 5.84+13.811*(1.-(x/HALF)**2)
def rib_side(x):
 p=(abs(x)-40.037)/33.828
 return 2.049+3.24*4*p*(1-p)
def deck_height(x):
 # Rise across the bridge crown, with a 1.5% maximum approach gradient.
 return H-.632*(x/OUTER)**2
def soffit(x):return deck_height(x)-.769
def masonry(b,x,y,z0,z1,r,n,m,offset,bevel=.012):
 # Each piece is an annular sector with splayed longitudinal joints.
 for j in range(n):
  start=T*(j+offset)/n+.0029;end=T*(j+1+offset)/n-.0029
  count=max(3,round(64/n))
  rim=[]
  for rad,level in [(r-.152,z0),(r-bevel,z0),(r,z0+bevel),(r,z1-bevel),(r-bevel,z1),(r-.152,z1)]:
   rim.append((rad,level))
  rings=[[(x+rad*cos(a),y+rad*sin(a),z) for rad,z in rim] for a in np.linspace(start,end,count+1)]
  b.loft(rings,m,caps=True,s=False,flip=True)
def stone_piers():
 wall=oldcon('駒形橋 橋脚 石','a49987',.62,2.634)
 stone=oldcon('駒形橋 欄干 斑','b1a694',.603,2.11)
 trim=oldcon('駒形橋 化粧石 補修','999082',.519,3.011)
 # A wet belt and much darker water mark at the bottom, independent of the dry coping.
 g=Graph('増水の痕','544d41')
 z=coord(g,'Z')
 m=g.noise(g.scale(g.uv(),(4.1,4.1,2.)),1.2,3.9,.724)
 c=ramp(g,addval(g,z,prod(g,m,.225)),.19,.469,.0,.9)
 col=g.colors(rgb('28271d'),rgb('726854'),c)
 wet=g.surface(col,ramp(g,z,.0,.498,.137,.621),0.,.089,g.bump(m,.404,.008))
 R=random.Random(552)
 for q in [-1,1]:
  x=q*HALF
  b=Shape('橋脚 '+str(q))
  r=2.195
  b.box((x,0,-3.369),(5.772,26.608,3.247),'form',.137)
  b.box((x,0,1.953),(4.28,21.069,8.615),'化粧目地',.149)
  for f in [-1,1]:
   y=f*10.442
   b.cyl((x,y,2.277),r-.034,8.241,'化粧目地','z',48,r-.119)
   b.cyl((x,y,-.844),r+.149,2.077,'水垢','z',52,r+.144)
   b.cyl((x,y,.212),r+.176,.236,wet,'z',52,r+.161)
   b.cyl((x,y,.388),r+.131,.128,'円柱下','z',52)
   for j in range(11):
    bottom=.461+j*.492
    radius=r+.039-.0169*j
    masonry(b,x,y,bottom,bottom+.483,radius,17,[wall,trim,wall,wall,stone][(j+int(q>0))%5] if j>=2 else wet if j==0 else trim,.5*(j%2))
   for zz,h,rr0 in [(5.835,.137,2.164),(5.98,.171,2.241),(6.161,.193,2.311),(6.354,.211,2.378),(6.56,.277,2.441),(6.822,.269,2.469),(7.007,.121,2.471)]:
    b.cyl((x,y,zz),rr0,h,stone if zz>6.2 else trim,'z',48,rr0+.028)
    b.cyl((x,y,zz+h*.5-.007),rr0+.039,.026,'円柱花崗岩','z',48)
   # A small belvedere just beyond the pavement, wing walls align to the rail.
   for i in range(13):
    angle=pi*i/12*f
    u=x+2.246*cos(angle);v=y+2.246*sin(angle)
    b.box((u,v,7.614),(.37,.321 if i%3 else .479,1.135),stone,.039,r=angle)
    b.box((u,v,7.846),(.398,.367 if i%3 else .477,.151),'円柱花崗岩',.011,r=angle)
   b.annulus((x,y,7.116),circle(2.484,52),circle(1.942,52),.288,trim,'z')
   # Only the river-facing half of the parapet is solid: walkway access is open from the other side.
   for i in range(12):
    c0=pi*(i+.5)/12*f
    rr0=2.262
    u=x+rr0*cos(c0);v=y+rr0*sin(c0)
    b.box((u,v,8.111),(.514,.661,.241),stone,.021,r=c0)
    b.box((u,v,8.239),(.572,.679,.069),'円柱花崗岩',.011,r=c0)
   # Pier navigation lamp at mid-height. Fixed brackets, frosted enclosure and supply line.
   u=x-.171;v=y+f*2.242
   b.box((u,v,3.489),(.531,.331,.218),'護岸鋼',.02)
   b.cyl((u,v+.023*f,3.892),.216,.607,'polar','z',17)
   b.cyl((u,v+.023*f,4.213),.271,.211,'灯緑','z',17,.047)
   for p in range(6):
    t=p*pi/3
    b.cyl((u+.221*cos(t),v+.023*f+.221*sin(t),3.901),.017,.721,'灯緑','z',7)
   b.pipe([(u-.221,v,3.503),(u-.312,v,3.177),(u-.3,v-.228*f,3.132)],.034,'灯緑',7,.08)
   for side in (-1,1):
    b.box((x+side*1.817,y-.614*f,7.793),(.856,1.148,1.535),stone,.066)
    b.box((x+side*1.819,y-.614*f,8.546),(.911,1.196,.159),'円柱花崗岩',.019)
  for side in (-1,1):
   for j in range(12):
    for k in range(10):
     b.box((x+side*(2.187-.006*j),(k-4.5)*2.081,.539+j*.517),(.19,2.073,.511),trim if j not in [0,1] else wet,.008)
  b.finish()
def span(x0,x1,y,n,large=True,near=False):
 b=Shape('大アーチ' if large else '側径間 アーチ')
 beamcol=colour('arch' if large else 'side')
 web=colour('lower') if y>0 else beamcol
 zfun=rib_main if large else rib_side
 w=.781 if large else .641
 h=1.361 if large else .826
 sign=1 if y>0 else -1
 def P(x,dz=0,dy=0):
  return (float(x),y+dy,zfun(x)+dz)
 # A curved web is lofted through tangent sections. Two flanges, paired ribs and three rows of fasteners.
 def ribbon(offset,w0,depth,mat):
  q=[(-w0*.5,-depth*.5),(w0*.5,-depth*.5),(w0*.5,depth*.5),(-w0*.5,depth*.5)]
  b.loft([[(x,y+a,zfun(x)+v+offset) for a,v in q] for x in np.linspace(x0,x1,n*4+1)],mat,s=False)
 ribbon(0.,w,h,web)
 for s in (-1,1):
  ribbon(s*h*.5,w+.136,.061,beamcol)
  ribbon(s*(h*.5-.111),w+.022,.062,beamcol)
  if large:ribbon(s*.234,w+.041,.031,beamcol)
 for j in range(n+1):
  x=x0+(x1-x0)*j/n
  if j not in [0,n]:
   b.box(P(x),(.129,w+.143,h+.037),beamcol,.009)
   b.box(P(x),(.049,w+.23,h+.049),beamcol,.008)
   for s in (-1,1):
    b.box(P(x,h*.34*s),(.184,w+.212,.159),beamcol,.003)
    if near:
     for v in [-.039,.039]:
      for pos in [-.41,-.114,.163,.422]:
       b.cyl(P(x+v,h*pos,sign*(w*.5+.092)),.024,.039,'青ボルト','y',6)
  if near and j<n:
   for k in range(8):
    u=x+(x1-x0)/n*(k+.51)/8.
    for dz in [-h*.354,h*.357,.027] if large else [-h*.329,h*.356]:
     b.cyl(P(u,dz,sign*(w*.5+.026)),.021,.039,'青ボルト','y',8)
  if j in [0,n] or large and j%2!=0:continue
  top=zfun(x)-(h*.46 if large else -h*.497)
  base=deck_height(x)-.37 if large else soffit(x)
  h1=abs(top-base)
  if h1<.22:continue
  if large:
   b.box((x,y,(base+top)*.5),(.318,.441,h1),beamcol,.024)
   for f in (-1,1):
    b.box((x+f*.161,y,(base+top)*.5),(.055,.481,h1),beamcol,.006)
    b.box((x,y+f*.238,(base+top)*.5),(.187,.033,h1-.16),beamcol,.004)
   for zz in [base+.176,top-.217]:
    b.box((x,y,zz),(.473,.546,.57),web,.014)
    b.box((x,y,zz+.284),(.513,.583,.066),beamcol,.006)
    for dz in (-.111,.067):studs(b,(x,y+sign*.278,zz+dz),2,1,(.324,.12),.027,'青ボルト','y' if sign>0 else '-y')
  else:girder(b,(x,y,base+.071),(x,y,top-.037),(.212,.291),beamcol,.032)
 b.finish()

def beams():
 for f in [-1,1]:
  span(-HALF,HALF,f*7.218,36,True,f<0)
  for a in range(6):
   y=(a-2.5)*3.962
   span(-73.864 if f<0 else 40.037,-40.037 if f<0 else 73.864,y,17,False,a==0)
 b=Shape('駒形橋 横支材')
 beamcol=colour('arch')
 # Perforated portal frames, transverse and plan bracing between the two main arch ribs.
 for n in range(4,15):
  x=HALF*(n/9.-1);h=rib_main(x)
  u=HALF*((n+1)/9.-1)
  long=n in (4,14);depth=1.338 if long else .816
  for j in [-1,1]:
   b.box((x,0,h+j*depth*.5),(.519,14.327,.126),beamcol,.013)
  for j in range(21):
   y=(j-10)*.671
   p=(x,y-.336,h-depth*.45);q=(x,y+.335,h+depth*.45)
   if j%2:p=(p[0],p[1],q[2]);q=(x,y+.335,h-depth*.45)
   b.beam(p,q,(.156,.098),beamcol,.004)
   if j%4==1:b.box((x,y+.33,h),(.148,.128,depth),beamcol)
  for s in (-1,1):
   b.box((x,s*6.891,h),(.537,.394,depth+.079),'桁青影',.007)
   b.beam((x,s*6.918,h-.56),(x,s*5.117,h-depth*.42),(.247,.219),beamcol)
   if long:
    b.beam((x,s*7.18,h-3.126),(x,s*4.381,h-.513),(.334,.277),beamcol,.017)
    b.beam((x,s*7.13,h-2.638),(x,s*5.136,h-.751),(.385,.241),beamcol)
   if n!=14:
    b.beam((x,s*6.946,h+.325),(u,-s*6.946,rib_main(u)+.325),(.169,.123),beamcol,.009)
    b.beam((x,s*6.869,h-.331),(u,-s*6.869,rib_main(u)-.331),(.098,.099),beamcol,.007)
 for s in [-1,1]:
  for f in (-1,1):
   b.box((s*37.919,f*7.218,6.041),(3.433,.927,.737),beamcol,.017)
   girder(b,(s*30.213,f*7.217,rib_main(30.213)-.497),(s*35.513,f*7.217,6.471),(.318,.231),beamcol,.037)
 b.finish()
def lantern(b,p,arms=2):
 # Old blue lamp standard, with two drums and four narrow vertical light breaks.
 x,y,z=p
 m=colour('lamps')
 b.cyl((x,y,z+.185),.186,.372,m,'z',16,.148)
 b.cyl((x,y,z+2.414),.103,4.439,m,'z',18,.061)
 for h,r in [(.161,.187),(.372,.167),(.441,.147),(3.946,.086),(4.267,.069),(4.619,.084)]:
  b.cyl((x,y,z+h),r,.063,'ランプ青','z',16)
 for s in ([-1,1] if arms==2 else [1]):
  u=x+.69*s
  b.rod((x,y,z+4.136),(u,y,z+4.136),.052,m,10)
  b.pipe([(x,y,z+3.856),(x+s*.028,y,z+4.044),(x+s*.193,y,z+4.098),(u,y,z+4.101)],.039,m,9,.098)
  b.cyl((u,y,z+4.146),.145,.819,'polar','z',16)
  for j in range(6):
   a=T*j/6;b.cyl((u+.139*cos(a),y+.139*sin(a),z+4.146),.023,.794,'グリル鋼','z',6)
  for h in [3.71,4.578]:b.cyl((u,y,z+h),.179,.089,m,'z',16)
  b.cyl((u,y,z+4.681),.188,.193,m,'z',18,.073)
  b.cyl((u,y,z+4.769),.052,.141,'薄い縁','z',13)
def pilot(x,y):
 b=Shape('駒形橋 橋灯')
 u,v=x,y
 b.box((u,v,7.706),(1.194,1.194,1.391),'円柱花崗岩',.07)
 for z,w,h in [(8.394,1.293,.259),(8.567,1.319,.131),(8.671,.986,.128)]:
  b.box((u,v,z),(w,w,h),'欄干石' if '欄干石' in palette else '円柱花崗岩',.019)
 b.cyl((u,v,10.188),.347,3.038,'polar','z',18)
 for j in range(12):
  a=T*j/12
  b.box((u+.352*cos(a),v+.352*sin(a),10.19),(.082,.049,3.087),'扇格子',.008,r=a)
  for i in range(8):
   z=8.937+i*.358
   for s in [-1,1]:b.rod((u+.331*cos(a+s*.218),v+.331*sin(a+s*.218),z-.145),(u+.353*cos(a),v+.353*sin(a),z+.158),.012,'扇格子',6)
 b.cyl((u,v,11.758),.394,.433,'ランプ青','z',26,.507)
 b.cyl((u,v,12.991),.051,2.137,'ランプ青','z',16,.039)
 b.ball((u,v,14.082),(.081,.081,.118),'基礎青',10,6)
 b.finish()
def road():
 t=Shape('隅田川 歩道と車道')
 m=colour('rail');beamcol=colour('side')
 n=86;dx=2*OUTER/n
 for i in range(n):
  x=-OUTER+(i+.5)*dx;h=deck_height(x)
  slope=atan2(deck_height(x-dx*.5)-deck_height(x+dx*.5),dx)
  A=(0,slope,0)
  t.box((x,0,h-.491),(dx+.002,21.784,.529),'darkcon',r=A)
  t.box((x,0,h-.203),(dx+.002,14.106,.184),'asphalt',r=A)
  t.box((x,0,h-.108),(dx+.002,.142,.013),'誘導',r=A)
  if not i%2:girder(t,(x,-10.941,h-.849),(x,10.941,h-.849),(.284,.337),'桁青影',.026)
  for f in [-1,1]:
   y=f*10.933
   t.box((x,f*8.971,h-.12),(dx+.001,3.982,.229),'brushed',.004,r=A)
   t.box((x,f*6.946,h-.098),(dx+.003,.164,.193),'kerb',r=A)
   t.box((x,f*7.555,h-.004),(dx-.009,.366,.015),'黄砂',r=A)
   t.box((x,f*6.53,h-.107),(dx+.001,.145,.013),'路面白',r=A)
   if i%3:t.box((x,f*3.33,h-.107),(dx+.001,.162,.013),'路面白',r=A)
   t.box((x,y,h-.214),(dx+.001,.267,.514),'古灰',.007,r=A)
   t.box((x,y,h-.554),(dx+.006,.198,.326),beamcol,.006,r=A)
   for z in [-.751,-.434]:t.box((x,y,h+z),(dx+.005,.284,.031),m,.002,r=A)
   if abs(abs(x)-HALF)>2.37:
    t.box((x,y,h+1.062),(dx+.007,.184,.162),m,.009,r=A)
    t.box((x,y,h+.156),(dx+.002,.119,.073),m,.002,r=A)
    t.box((x-dx*.5,y,deck_height(x-dx*.5)+.557),(.11,.176,1.115),m,.005)
    for j in range(1,11):
     u=x+dx*(j/11-.5)
     t.box((u,y,deck_height(u)+.593),(.046,.081,.886),m,.004)
    for j in range(6):t.cyl((x+(j-2.5)*dx/6.,y+f*.123,h-.591),.014,.057,'青ボルト','y',6)
   for j in range(4):
    t.rod((x-dx*.5,f*(9.321+j*.291),deck_height(x-dx*.5)-.761),(x+dx*.5,f*(9.321+j*.291),deck_height(x+dx*.5)-.761),.113,'亜鉛' if j in [0,1] else '溝',8)
 for f in [-1,1]:
  y=f*8.642
  for x in [-64.14,-46.64,-34.63,-17.233,0,17.233,34.63,46.64,64.14]:
   lantern(t,(x,y,deck_height(x)),2)
  for s in (-1,1):pilot(s*HALF,9.417*f)
 t.finish()
def bridge():
 with group('駒形橋'):
  stone_piers()
  beams()
  road()

