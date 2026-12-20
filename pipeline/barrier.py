"""A17 and M20 platform screen gates. The machine flanks, skirt and translating
leaf are separate physical sections, with real openings and viewing glass at A17.
Geometry starts at the top of the platform. Local +x faces waiting passengers.
"""
from form import *
from finishes import *
from scoreboard import open_fraction
ZBASE={'A':1.119,'M':1.101,'K':1.105,'J':1.113}
EDGE={'A':3.513,'M':3.516,'K':3.34,'J':1.611}
XS=3.666
R=.0
def platform_motion(k,t):
 # The gate moves farther than the leaf, starting later and catching the edge first on close.
 f=open_fraction(k,t-.129 if t<{'A':100,'M':129}[k] else t+.111)
 return max(0.,min(1.,f))
def gatekeys(k):
 t0,t1,t2,t3={'A':(95.,96.8,102.,104.35),'M':(125.1,126.9,131.3,133.6)}[k]
 return list(np.linspace(t0+.129,t1+.129,33))+list(np.linspace(t2-.111,t3-.111,36))
def gatebody(k,side,active):
 # Length of travel 1.08 m, 2.14 m opening. Soft compression from maintenance gasket.
 isA=k=='A';s=side
 h=1.176 if isA else 1.123
 w=1.034;X=-.043;y=s*.537
 zz=.095+h/2
 b=Shape('可動戸'+(' 浅草線' if isA else ' 丸ノ内線'))
 if isA:
  inner=(.627,.685);center=.019
  b.annulus((X,y,zz),rr(w,h,.007,4),shift2(rr(*inner,.009,4),.019*s,center),.047,'扉白','x')
  b.frame((X,y+.019*s,zz+center),inner,.039,.009,.014,'扉炭')
  b.frame((X+.002,y+.019*s,zz+center),(.604,.658),.018,.006,.009,'gasket')
  b.slab((X,y+.019*s,zz+center),(.599,.646),.011,.006,'guardglass')
  for f in (-1,1):
   b.box((X+f*.014,y+.019*s,zz+center-.312),(.007,.563,.003),'satin')
 else:
  b.box((X,y,zz),(.051,w,h),'扉白',.0054)
  for f in [-1,1]:
   b.box((X+f*.026,y+s*.426,zz),(.0026,.194,h-.003),'扉紅',.0012)
 for f in [-1,1]:
  b.box((X,y+f*(w*.5+.004),zz),(.039,.012,h-.001),'blackmail',.0032)
 b.box((X,y-s*(w*.5+.015),zz),(.047,.011,h+.001),'rubber',.0024)
 b.box((X,y,zz+.5*h-.004),(.054,w,.011),'whitecoat',.0031)
 b.box((X,y,zz-.5*h+.011),(.055,w,.026),'扉銀',.002)
 for j in (0,1):
  b.cyl((X,y+(.318-j*.636),zz+h*.5+.0016),.0071,.0018,'bolt','z',11)
 node=b.finish()
 if active:localkey(node,'location',gatekeys(k),lambda v:1.079*s*platform_motion(k,v),1)
 return node
def electronics(b,k,side,detail=True,paired=True):
 # Unpainted rear jamb with a slotted aperture, sensor glass and compression seal.
 a=k=='A';s=side;h=1.405 if a else 1.295
 y=1.077*s
 front=.148;back=-.133
 for x,u in [(-.111,.047),(.07,.148)]:
  b.box((x,y+s*.013,h*.5), (u,.048,h-.049),'扉白' if a else '扉銀',.005)
  b.box((x,y-s*.013,h*.506),(u-.007,.008,h-.081),'扉炭',.003)
 for j in (0,1):
  b.box((-.042,y+.018*s,.044 if j==0 else h-.05),(.101,.069,.079),'扉白' if a else '扉銀',.002)
 if not detail:return
 for z in [.219,.924]:
  b.slab((.066,y-s*.021,z),(.079,.134),.011,.013,'gasket','y')
  for g in [-1,1]:
   b.cyl((.067,y-s*.028,z+.032*g),.019,.008,'black','y',14)
   b.cyl((.067,y-s*.034,z+.032*g),.014,.006,'screen','y',13)
   b.ball((.067,y-s*.036,z+.032*g),(.011,.006,.011),'lensglass',12)
   b.cyl((.096,y-s*.028,z+.054*g),.0035,.003,'bolt','y',7)
 for f in [-1,1]:
  x=.083+(.059 if f>0 else -.166)
  for q in [.138,.655,1.137]:
   b.cyl((x,y-s*.021,q),.006,.005,'bolt','y',7)
 if not paired:return
 y=s*1.405
 # Local control box and key switches with a rain lip on the platform face.
 z=h-.089
 if a:
  b.box((-.004,y,h+.006),(.183,.317,.016),'satin',.004)
  b.box((.007,y,h+.015),(.132,.267,.004),'mild',.0014)
  b.plate((.007,y,h+.0178),(.118,.241),ink('spec'),'z',rot=-pi/2)
  for f in (-1,1):b.cyl((-.064,y+f*.118,h+.018),.006,.004,'bolt','z',10)
 if s>0:
  b.box((front+.002,y+.201,z-.026),(.012,.145,.075),'扉白' if a else '扉銀',.006)
  b.plate((front+.0088,y+.199,z-.026),(.124,.055),ink('spec'),'x')
  for f in [-1,1]:b.cyl((front+.01,y+.202+.063*f,z-.026),.0044,.003,'bolt','x',6)
def trunk(k,length,s,detail,hasblink):
 # Manufactured half-pocket. Each side has an individual removable panel and flange.
 h=1.405 if k=='A' else 1.295
 a=k=='A';steel='扉白' if a else '扉銀'
 b=Shape(k+' 駆動部')
 Y=lambda v:s*(1.076+v)
 w=length-.011;y=Y(length/2)
 b.box((.065,y,h*.493),(.144,w,h-.047),'mild',.005)
 b.box((-.104,y,h*.493),(.042,w,h-.048),'鉄灰',.005)
 b.box((-.066,y,.053),(.101,w,.064),'weld')
 b.box((.005,y,.036),(.293,w,.041),'扉炭',.002)
 b.box((.003,y,.073),(.284,w,.052),'扉白' if a else 'mild',.002)
 b.box((-.128,y,h*.513),(.015,w-.002,h-.081),steel,.0038)
 b.box((.142,y,h*.515),(.012,w-.021,h-.094),steel,.003)
 # Folded top has a sloped driver-side chamfer.
 outline=[(-.141,h-.058),(-.141,h-.004),(-.132,h+.004),(.029,h+.004),(.146,h-.024),(.153,h-.055)]
 b.profile((0,y,0),outline,w,steel)
 b.box((.148,y,h-.061),(.005,w,.006),'gasket')
 b.box((.15,y,.108),(.008,w,.014),'mild',.001)
 b.box((.144,Y(.015),h*.512),(.018,.022,h-.091),steel,.004)
 if a:
  b.box((.149,y,h-.204),(.0027,w-.031,.116),'扉桜')
  b.box((-.136,y,h-.204),(.0026,w-.034,.116),'扉桜')
 for q in range(2):
  p=Y(.089 if q==0 else length-.089)
  z=h-.106 if a else h-.137
  b.cyl((.151,p,z),.028,.008,'polish','x',14)
  b.cyl((.156,p,z),.02,.004,'mild','x',10)
  b.cyl((.159,p,z),.016,.004,'silver','x',12)
  b.box((.161,p,z),(.003,.005,.023),'gasket',r=(.21*s,0,0))
 if detail:
  for v in (.057,length-.057):
   for z in [.136,.593,h-.077]:
    b.cyl((.152,Y(v),z),.006,.009,'bolt','x',9)
    b.box((.157,Y(v),z),(.001,.008,.0015),'mild')
  for n in range(max(5,round(length/.054))):
   b.slab((-.136,Y(.133+n*.046),.236),(.021,.116),.003,.009,'gasket',n=2)
  if a:
   b.slab((-.023,Y(.779),h+.003),(.244,.125),.011,.019,'mild','z')
   b.slab((-.023,Y(.779),h+.009),(.213,.101),.008,.013,'lens','z')
  else:
   b.slab((-.041,Y(.372),h+.003),(.129,.032),.011,.013,'mild','z')
   b.slab((-.041,Y(.372),h+.011),(.103,.021),.009,.008,'lens','z')
  for i in [-1,1]:b.cyl((.031,Y(.913+.119*i),h+.008),.009,.006,'silver','z',8)
  if hasblink:
   lamp=Shape('扉作動灯')
   lamp.slab((-.023 if a else -.041,Y(.779 if a else .372),h+.0144 if a else h+.0162),(.198,.085) if a else (.096,.016),.004,.006,'redled','z')
   q=lamp.finish()
   edges=gatekeys(k);times=[edges[0],edges[32],edges[33],edges[-1]]
   pulses=[]
   for lo,hi in zip(times[::2],times[1::2]):
    pulses.append((lo-.24,-.022))
    for v in np.arange(lo-.174,hi,.395):
     pulses.extend([(v,.0),(v+.198,-.022)])
    pulses.append((hi+.218,-.022))
   localkey(q,'location',[x for x,y in pulses],dict(pulses).__getitem__,2,True)
 electronics(b,k,s,detail,s<0 if a else s>0)
 return b.finish()
def halfmodule(k,w,s,active,detail):
 with group(k+' 可動式ホーム柵 '+str(w),False) as c:
  gatebody(k,s,active);trunk(k,w,s,detail,active)
 return c
def gates(k,f,centres,lo,hi,zone):
 # z rotation compensates for both platform side and reading direction.
 a=k=='A';h=1.405 if a else 1.295
 platform=2 if f<0 else 1;active=f<0
 base=ZBASE[k]
 sgn=(-f)
 gatepitch=1.076
 cache={}
 with group(k+str(platform)+'番線 ホーム柵'):
  b=Shape(k+' 番号・足元・乗車位置')
  m=Shape(k+' 敷居・インターロック')
  for n,y in enumerate(centres):
   i=n//3;door=n%3;cc=(len(centres)//3-i-1 if k=='M' else i)
   # Serial numbers increase toward the same end when viewed from either side.
   co=(cc if f<0 else len(centres)//3-1-cc)
   fd=door if f<0 else 2-door
   hero=(zone[0]<y<zone[1] and active)
   r=pi if f<0 else 0
   # Local +X faces out onto platform. With a half turn local Y decreases.
   for s in [-1,1]:
    g=s*f
    y0=centres[n+g] if 0<=n+g<len(centres) else y+g*5.3
    w=round(abs(y0-y)*.5-gatepitch,4)
    key=w,s,active,hero
    if key not in cache:cache[key]=halfmodule(k,w,s,active,hero)
    inst('戸袋 '+str(co+1)+'-'+str(fd+1),cache[key],(f*XS,y,base),r)
   X=lambda x:f*(XS+x);nx='-x' if f<0 else 'x'
   u=y+f*1.274
   b.plate((X(.153),u,base+h-.262 if not a else base+h-.351),(.313,.125),ink('%s_do%d%d'%(k,co,fd)),nx)
   b.plate((X(-.138),u,base+h-.249),(.312,.124),ink('%s_do%d%d'%(k,co,fd)),'x' if f<0 else '-x')
   if n%3!=0:
    b.plate((X(.1521),y-f*1.51,base+.889),(.268,.219),ink('guard'),nx)
   if hero:
    b.plate((X(.152),u,base+.645),(.288,.066),ink('caution_edge'),nx)
    b.plate((X(.152),y-f*2.24,base+.964),(.182,.275),ink('away'),nx)
   if n%2:
    b.plate((X(.152),y+f*2.31,base+.567),(.123,.054),ink('spec'),nx)
   # Slotted sliding sill with rubber combs and vertical alignment grooves.
   m.box((X(-.034),y,base+.001),(.247,2.153,.035),'satin',.004)
   for d in range(8):
    m.box((X(-.135+d*.029),y,base+.019),(.009,2.149,.002),'gasket')
   for s in (-1,1):
    for d in range(4):
     m.cyl((X(-.119+.051*d),y+s*.974,base+.02),.008,.003,'bolt','z',7)
   m.box((X(.094),y,base+.011),(.027,2.161,.016),'扉炭',.002)
   # Front of the yellow strip, not on top of studs.
   b.plate((X(.25),y+f*.678,base+.0023),(.469,.105),ink('caution_edge'),'z',rot=r-pi/2)
   b.plate((X(1.158 if not a else 1.211),y+f*.366,base+.0024),(.804,.177),ink(k+'_pos'+str(co)),'z',rot=r-pi/2)
   if a:
    for side in [-1,1]:
     for j in range(9):
      b.box((X(.219+.045*j),y+side*1.126,base+.0014),(.021,.095,.0014),'古黄',r=.445)
   if not a or n%2:
    for u in np.arange(-1.54,1.56,.152):m.box((X(.367),y+u,base+.0015),(.031,.109,.0018),'縁白',r=-.315)
  # End sections with returns and an attended service exit.
  for s in [-1,1]:
   bound=centres[0]-2.65 if s<0 else centres[-1]+2.65
   far=lo if s<0 else hi
   length=abs(far-bound)
   groups=ceil(length/1.64)
   for j in range(groups):
    length1=length/groups
    cy=bound+s*(j+.5)*length1
    m.box((X(0),cy,base+.659),(.17,length1-.008,1.31),'扉銀' if not a else '扉白',.011)
    m.box((X(0),cy,base+1.316),(.189,length1-.008,.043),'silver',.007)
    if a:m.box((X(.086),cy,base+1.14),(.003,length1-.031,.124),'扉桜')
    if j==0:b.plate((X(.087),cy,base+.825),(.291,.239),ink('guard'),nx)
  m.finish();b.finish()
def travel_conflicts():
 for k in 'AM':
  dt=0.
  times=np.linspace(*((94.147,105.755) if k=='A' else (124.515,135.653)),901)
  for t in times:
   diff=1.079*platform_motion(k,t)-.661*open_fraction(k,t)
   dt=min(dt,diff)
  print(k,'lost aperture, m (capture/release)',round(dt,5))

