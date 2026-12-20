"""聖橋。A reinforced concrete arch with open spandrels.
The projecting pedestrian deck is aligned to the committed upstream viewpoint.
"""
from ironwork import *
from stationworks import *
from finishes import *
from permanent import insulator
from utility import streetlamp
palette.update({
 '隅石':('928d7e',.574,.105,.019,'stone'),
 '欄干石':('a5a195',.61,.067,.022,'stone'),
 '信緑':('336e59',.448,.314,.056,'paint'),
 '錆緑':('4d7970',.417,.452,.088,'paint'),
 '塗鋼緑':('467671',.443,.374,.027,'paint'),
 '梁水':('708e90',.482,.329,.046,'paint'),
 '分水':('7f857b',.487,.393,.021,'zinc'),
})
X0=-20.853
CY=-36.557
H=9.724
DECK=21.641
def arch(i,c,half,spring,rise):
 return spring+rise*sqrt(max(.0,1.-((i-c)/half)**2))
def archstrip(b,y,thick,center,r,z,h,width,d,h2,mat,n=60,top=False):
 # Work on a true elliptical section while the trim and lower arch keep their own profiles.
 inner=[(center-r*cos(j*pi/n),z+h*sin(j*pi/n)) for j in range(n+1)]
 if top:outer=[(center+r,z+h+width),(center-r,z+h+width)]
 else:
  outer=[(center-(r+d)*cos(j*pi/n),z+(h+h2)*sin(j*pi/n)) for j in range(n,-1,-1)]
 b.profile((0,y,0),inner+outer,thick,mat)
def crossing():
 half=16.791;start=-4.381;rise=12.48
 a=Shape('聖橋 下部工')
 old=oldcon('聖橋 堅枠','b1aa9c',.395,6.113)
 new=oldcon('聖橋 防水補修','bfbbae',.267,4.536)
 stone=oldcon('聖橋 隅石','797268',.81,3.71)
 # Compression ring and the inside face over the channel.
 archstrip(a,CY,DECK-.921,X0,half,start,rise,.0,.894,.758,new,88)
 for f in [-1,1]:
  Y=CY+f*(DECK*.5-.621)
  archstrip(a,Y,.347,X0,half-.103,start,rise-.039,.0,1.121,.933,new,88)
  for j in range(1,41):
   t=pi*j/41
   a.rod((X0-half*cos(t),Y+.175*f,start+rise*sin(t)),(X0-(half+.873)*cos(t),Y+.175*f,start+(rise+.784)*sin(t)),.009,'欄干石',5)
 for s in [-1,1]:
  c=X0+s*(half+.936)
  a.box((c,CY,-6.31),(1.966,DECK+.213,4.653),stone,.087)
  a.box((c,CY,-8.893),(2.503,DECK+.894,.987),'darkcon',.088)
  a.box((c,CY,-4.386),(2.218,DECK+.583,.381),'隅石',.053)
  for y in [CY-DECK*.5,CY+DECK*.5]:
   for v in range(7):a.box((c,y,-4.97-v*.521),(1.944,.281,.489),stone,.014)
  # The three characteristic perforations diminish towards the crown.
  xi=0.
  for k,(r,gap,spring) in enumerate([(1.259,.447,7.167),(.96,.442,7.233),(.674,.41,7.393)]):
   outside=half+1.254-xi;inside=outside-2*r
   cen=X0+s*(outside-r)
   hi=8.817
   z0=arch(X0+inside,X0,half+.887,start,rise+.673)
   sp=hi-r-.237
   archstrip(a,CY,DECK-1.223,cen,r,sp,r,.269,0,0,old,22,True)
   for d in [outside+.07,inside-.07]:
    zh=arch(X0+d,X0,half+.831,start,rise+.587)
    w=.344 if k>0 else .377
    h=hi-zh
    a.box((X0+s*d,CY,(hi+zh)/2),(w,DECK-1.194,h),old,.027)
   # Haunch filling under each opening, with a curved bottom following the deck arch.
   za=arch(X0+outside,X0,half+.926,start,rise+.586)
   zi=arch(X0+inside,X0,half+.926,start,rise+.586)
   pts=[(X0+s*v,arch(X0+v,X0,half+.92,start,rise+.577)) for v in np.linspace(inside,outside,16)]
   a.profile((0,CY,0),pts+[(X0+s*outside,max(za-.062,start+.032)),(X0+s*inside,zi+.079)],DECK-1.284,new)
   xi+=2*r+gap
  inn=half+1.254-xi
  poly=[(X0+s*v,arch(X0+v,X0,half+.924,start,rise+.673)) for v in np.linspace(0,inn+.36,22)]
  a.profile((0,CY,0),poly+[(X0+s*(inn+.36),8.956),(X0,8.956)],DECK-1.264,old)
 # Side abutments and beam across the rail throat.
 for x,w in [(-41.228,4.024),(-2.935,.862),(23.817,2.09)]:
  a.box((x,CY,3.742),(w,DECK-.263,9.526),old,.045)
  a.box((x,CY,8.208),(w+.206,DECK-.126,.546),'欄干石',.021)
  a.box((x,CY,-1.048),(w+.226,DECK+.378,.749),stone,.017)
 for y in np.linspace(CY-DECK*.432,CY+DECK*.432,12):
  girder(a,(-3.391,y,8.276),(24.,y,8.276),(.694,1.077),'分水',.046)
  for x in np.arange(-2.852,24.,2.216):
   a.box((x,y,8.292),(.073,.663,.974),'送電鼠' if '送電鼠' in palette else '分水')
 a.finish()
 roadway()

def roadway():
 a=Shape('聖橋 道路と高欄')
 L=92.48;c=-11.742
 a.box((c,CY,H-.598),(L,DECK-.472,.803),'brushed',.048)
 a.box((c,CY,H-.182),(L,DECK-.529,.134),'tarmac',.019)
 a.box((c,CY,H-.093),(L+.008,14.17,.109),'asphalt')
 for d in [-1,1]:
  y=CY+d*(DECK*.5-.168)
  a.box((c,y,H-.464),(L,.431,.85),'欄干石',.021)
  a.box((c,y,H-.788),(L,.506,.159),'隅石',.009)
  a.box((c,y,H-.154),(L,.507,.117),'欄干石',.009)
  a.box((c,CY+d*8.802,H-.059),(L,3.557,.243),'cement',.006)
  a.box((c,CY+d*7.114,H-.011),(L,.201,.176),'kerb',.018)
  for i in range(106):
   x=c+(i-52.5)*L/106.
   a.box((x,CY+8.897*d,H+.074),(L/106-.004,3.353,.027),'brushed' if i%27 else 'kerb')
  # Massive posts, plinth and two stone belts with separate wrought infill.
  span=L/33.
  for j in range(34):
   x=c-L*.5+j*span
   pillar=j%4==0 or j==33
   width=.441 if pillar else .223
   a.box((x,y,H+.54),(width,.345 if pillar else .252,1.138),'欄干石',.024)
   a.box((x,y,H+1.103),(width+.088,.438 if pillar else .327,.094),'隅石',.017)
   if pillar:
    a.box((x,y,H+.191),(.56,.449,.36),'隅石',.009)
    a.box((x,y,H+.987),(.479,.401,.098),'kerb',.013)
   if j==33:continue
   for h,w,q in [(.134,.413,.27),(1.011,.317,.178)]:
    a.box((x+span/2,y,H+h),(span,w,q),'欄干石',.016)
   for n in range(11):
    u=x+.27+(span-.54)*n/10
    a.box((u,y,H+.562),(.073,.103,.752),'護岸鋼' if '護岸鋼' in palette else '分水',.006)
   for z in (.35,.819):
    a.box((x+span/2,y,H+z),(span,.115,.047),'分水',.008)
  for x in [c-37.,c-16.,c+6.,c+27.,c+42.]:
   streetlamp(a,(x,CY+d*7.422,H+.087),5.97,1,True,d*pi/2,1.697)
  for x in np.arange(c-L*.5+1.827,c+L*.5,5.148):
   a.box((x,CY+3.338*d,H-.038),(3.137,.146,.006),'縁白')
  a.box((c,CY+d*6.688,H-.038),(L,.149,.006),'縁白')
  a.cyl((c,y-.411*d,H-1.011),.074,L,'溝','x',12)
 for f in (-1,1):
  a.box((c+f*(L*.5+28.),CY,H-.371),(56.,DECK,.636),'asphalt',.029)
  a.box((c+f*(L*.5+28.4),CY,(H-1.079)/2),(57.,DECK, H-.194),'form',.092)
 a.finish()
def shohei():
 b=Shape('昌平橋 赤いアーチ')
 h=1.473
 x=-20.36
 y=234.1
 for i in range(4):
  archstrip(b,y+(i-1.5)*3.35,1.21,x,12.881,-4.53,4.018,.44,.42,.411,'錆赤',37)
 for i in range(23):
  v=x+(i-11)*1.144
  height=arch(v,x,12.883,-4.536,4.013)
  b.box((v,y,(height+.973)*.5),(.174,11.319,.973-height),'枕木黒' if '枕木黒' in palette else 'mild')
 for f in [-1,1]:
  v=x+15.2*f
  b.box((v,y,-4.951),(5.123,13.231,12.239),'brushed')
  for q in (-1,1):
   b.box((v,y+6.253*q,-3.767),(1.477,1.484,11.545),'kerb')
  b.box((x,y+6.221*f,h+1.173),(34.173,.173,.16),'古灰')
  for j in range(30):b.box((x+(j-14.5)*1.153,y+6.221*f,h+.569),(.161,.151,1.273),'古灰')
 b.box((x,y,h-.247),(34.381,12.722,.636),'古灰')
 b.finish()
def blue_frame():
 # Upper railway bridge, a steel frame with splayed V legs over the cut.
 b=Shape('総武本線 神田川 橋脚・架道部')
 k='梁水'
 h=9.76
 for j in range(3):
  x0=(j-1)*4.155
  for d in [-1,1]:
   b.box((x0,24.294*d,-4.314),(1.807,3.322,7.56),'brushed',.063)
   b.box((x0,24.294*d,-.416),(2.046,3.758,.492),'古灰',.043)
   b.box((x0,24.294*d,.103),(1.384,2.441,.643),'分水',.043)
   girder(b,(x0,24.294*d,.362),(x0,13.226*d,h-2.034),(.748,1.058),k,.091)
   b.beam((x0,24.294*d,.362),(x0,13.226*d,h-2.034),(.634,.912),k,.019)
   b.beam((x0,24.294*d,.362),(x0,24.294*d,h-2.034),(.721,1.023),'塗鋼緑',.031)
   b.box((x0,d*16.143,h-1.932),(1.331,5.93,.659),k,.031)
   for l in [.18,.47,.72]:
    v=(24.294-11.068*l)*d
    z=.362+(h-2.396)*l
    b.box((x0,v,z),(.849,.288,1.291),k,.0,r=(-.638*d,0,0))
   b.box((x0,24.249*d,h-1.985),(1.115,2.457,.631),k,.031)
  girder(b,(x0,-29.614,h-1.379),(x0,29.614,h-1.379),(.746,1.444),'塗鋼緑',.057)
  b.box((x0,0,h-1.359),(.534,59.313,1.326),'信緑')
  for y in np.arange(-29.421,29.442,.839):
   b.box((x0,y,h-1.387),(.755,.094,1.34),'塗鋼緑')
 for d in [-1,1]:
  for v,z in [(24.241,-.281),(13.582,h-2.114),(24.23,h-2.112)]:
   b.box((0,v*d,z),(9.518,1.984,.881),k,.079)
  for j in range(3):
   x=(j-1)*3.573
   b.box((x,29.399*d,-.511),(1.285,1.811,15.572),'form',.073)
  b.box((0,29.375*d,7.368),(9.816,2.569,.637),'brushed',.063)
 for y in np.arange(-28.539,28.811,3.231):
  girder(b,(-4.467,y,h-1.614),(4.467,y,h-1.614),(.327,.674),k,.057)
  for q in [-1,1]:b.beam((4.191*q,y,h-1.992),(.0,y+2.707,h-1.992),(.197,.172),'分水')
 b.finish()
def matsuzumi():
 # Parallel tied arches. Arch ribs stand above the two tracks, with overhead sway bracing.
 b=Shape('松住町架道橋')
 h=9.76
 y0=32.741
 half=35.98
 def point(i,s,z=0):
  t=i/44.;return (s*4.33,y0+2.*half*t,h-.322+z+14.811*4*t*(1-t))
 for s in [-1,1]:
  b.box((s*4.33,y0+half,h-1.167),(.739,half*2.04,1.572),'信緑',.038)
  for j in range(44):
   p=point(j,s);q=point(j+1,s)
   rim='信緑'
   b.beam(p,q,(.647,.991),rim,.022)
   for dz in [-.497,.497]:b.beam(point(j,s,dz),point(j+1,s,dz),(.758,.062),'錆緑')
   if j%2==0:
    b.box((s*4.33,p[1],h-1.212),(.791,.263,1.439),'錆緑')
    if 0<j<44:
     girder(b,(p[0],p[1],h-.456),(p[0],p[1],p[2]),(.281,.294),'信緑',.053)
     b.box(p,(.77,.259,1.04),'錆緑',.014)
     b.box((p[0],p[1],h),(.657,.511,.872),'信緑',.008)
     if j in range(8,37):
      if s==-1:girder(b,point(j,s),point(j,-s),(.331,.541),'信緑',.034)
      if j<36:b.beam(point(j,s),point(j+2,-s),(.21,.217),'錆緑')
      b.beam(point(j,s,-1.917),tuple(lerp(point(j,s),point(j,-s),.197)),(.279,.261),'塗鋼緑')
  for y in [y0,y0+2*half]:
   b.box((s*4.18,y,4.106),(1.922,2.281,8.269),'brushed',.043)
   b.box((s*4.187,y,7.868),(2.196,3.771,.626),'溝')
   b.box((s*4.08,y,8.411),(1.213,2.155,.378),'分水')
 for y in [y0,y0+2*half]:
  b.box((0,y,7.246),(10.811,2.869,1.457),'brushed')
 for j in range(16):
  y=y0+4.786*j
  girder(b,(-4.437,y,h-1.392),(4.437,y,h-1.392),(.339,.961),'塗鋼緑',.034)
 b.finish()
def upper():
 # The distant alignment is condensed and vertically separated from the foreground JR right of way.
 h=9.76
 a=-154.411;z=203.531
 with group('総武線 松住町・神田川',False) as c:
  blue_frame();matsuzumi()
  b=Shape('高架の軌道・側道')
  b.box((0,(a+z)*.5,h-.571),(9.543,z-a,.452),'分水')
  b.box((0,(a+z)*.5,h-.274),(8.89,z-a,.155),'ballast')
  for s in [-1,1]:
   u=s*4.654
   spec_fence(b,None,u,a,h-.325,z-a,1.327,m='錆緑',fill='wire',gap=3.13)
   for k in (-1,1):
    b.box((s*1.964+k*.568,(a+z)*.5,h-.071),(.081,z-a,.14),'硬鋼')
   for y in np.arange(a+.381,z,.674):
    b.box((s*1.964,y,h-.162),(2.189,.251,.097),'枕木黒' if '枕木黒' in palette else '溝')
   for y in [-133,-107,-81,-53,-27,-4,21,48,71,97,123,149,176,201]:
    u=4.053*s
    b.cyl((u,y,h+3.117),.128,7.082,'brushed','z',10,.096)
    b.box((u,y,h+.069),(.411,.42,.831),'古灰')
    if s>0:b.box((0,y,h+6.536),(8.939,.206,.316),'分水')
    insulator(b,(s*1.92,y,h+6.44),(s*1.92,y,h+5.961),'porcelain',4,.143)
   for d in [5.18,5.95]:b.cyl((s*1.92,(a+z)/2,h+d),.019,z-a,'wire','y',5)
  for q,r in [(a,-29.613),(29.61,32.81),(104.719,z)]:
   b.box((0,(q+r)*.5,h-1.023),(8.941,r-q,.827),'brushed')
  for y in [-141.1,-114.4,-88.3,-64.2,121.47,143.69,165.22,185.41,203.37]:
   for s in [-1,1]:b.box((s*2.652,y,4.186),(1.572,1.723,8.49),'form',.08)
   b.box((0,y,h-1.876),(8.914,2.133,1.282),'笠木' if '笠木' in palette else 'kerb')
  b.finish()
 return inst('遠方 斜めの総武線',c,(-21.,149.29,0),.702)
def build():
 with group('聖橋・松住町・昌平橋'):
  crossing();shohei();upper()
