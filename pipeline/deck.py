"""Common vertical structure and barrier-free pedestrian routes.
All distances here are measured *away* from the track edge, by the local sign f.
Tactile strips are relief geometry with seals and a separate wearing surface.
"""
from form import *
from barrier import ZBASE,EDGE
from finishes import *
def structure(k,edge,f,lo,hi,width,detailed=(0,0)):
 z=ZBASE[k];w=width;L=hi-lo;c=(hi+lo)*.5;X=lambda y:edge+f*y
 b=Shape(k+' ホーム 受梁・退避スペース')
 outdoor=k in 'JK'
 # Hollow refuge under a real concrete cantilever. The beam carries the signal loom.
 shell='brushed' if outdoor else 'darkcon'
 b.box((X(.931+(w-.931)*.5),c,.291),(w-.931,L,1.166),shell,.019)
 b.box((X(.128+(w-.128)*.5),c,z-.161),(w-.128,L,.231),'kerb' if outdoor else 'form',.013)
 b.box((X(.081),c,z-.106),(.169,L,.131),'brushed' if outdoor else 'cement',.007)
 b.box((X(.017),c,z-.054),(.033,L,.064),'kerb' if outdoor else '扉炭',.004)
 if outdoor:b.box((X(.139),c,z-.189),(.283,L,.039),'排水',.004)
 for j in range(ceil(L/4)):
  y=lo+.163+j*3.997
  if y>=hi:break
  b.box((X(.634),y,.258),(.831,.288,1.221),'form',.012)
  b.box((X(.602),y,.742),(.901,.396,.248),'darkcon',.012)
  if not outdoor:continue
  b.box((X(.162),y,.364),(.094,.109,.938),'weld',.009)
  for p in (.352,.656):
   b.box((X(.104),y,p),(.044,.241,.135),'硬鋼',.005)
   for g in [-1,1]:b.cyl((X(.082),y+g*.09,p),.024,.041,'bolt','x',6)
 # Cable trunks and signalling loop run on their own brackets.
 for i in range(4):
  x=X(.239+i*.079)
  b.cyl((x,c,.782-.036*(i%2)),.035 if i<3 else .046,L-.016,'wire' if i%2==0 else 'cable','y',8)
 for j,y in enumerate(np.arange(lo+.33,hi-.164,1.54)):
  b.box((X(.312),y,.694),(.526,.049,.032),'weld')
  b.box((X(.072),y,.761),(.035,.049,.16),'weld')
  b.box((X(.583),y,.797),(.041,.049,.228),'weld')
  if detailed[0]<y<detailed[1]:
   for i in range(4):b.cyl((X(.239+i*.079),y+.07,.782-.036*(i%2)),.042 if i<3 else .05,.036,'mild','y',8)
  if j%5==2:
   b.box((X(.297),y,.563),(.383,.683,.241),'cast',.01)
   b.box((X(.104),y,.563),(.028,.691,.256),'mild',.007)
   b.box((X(.086),y,.563),(.009,.317,.131),'古黄')
 b.finish()
def knurl(k,mode,n,patina=0):
 # Vent holes in the backing are not visible. Stud plate, curled edges and ramped ridges are.
 a=Shape(k+' 誘導タイル '+mode+str(n)+' '+str(patina))
 high=.0051 if k in ['A','M'] else .0049
 top=('黄砂' if k=='A' and mode=='lip' else '古黄' if patina in (1,2) else '誘導' if k=='J' else '警告')
 top2=top if patina!=1 else '誘導'
 for y in [(j+.5)*.3 for j in range(n)]:
  a.box((0,y,-.003),(.2978,.297,.0104),top,.0017)
  if mode in ['stud','lip']:
   for i in range(5):
    for v in range(5):
     x=(i-2)*.054
     dy=y+(v-2)*.054
     a.cyl((x,dy,.0021+high*.5),.01183,high,top2,'z',9,.00694)
   if mode=='lip':
    a.box((.178,y,-.003),(.057,.297,.0101),top,.001)
    a.slab((.177,y,.0046),(.026,.268),.0051,.011,top2,'z',2)
  else:
   for i in range(4):
    x=(i-1.5)*.073
    p=(x,y,.0046) if mode=='bar' else (0,y+x,.0046)
    wh=(.0283,.269) if mode=='bar' else (.263,.0283)
    # The top face is narrower than the base, so raking light catches a thin glint.
    u=rr(*wh,.012,2);v=rr(wh[0]-.008,wh[1]-.008,.009,2)
    a.loft([[(p[0]+i,p[1]+j,.00202) for i,j in u],[(p[0]+i,p[1]+j,.0076) for i,j in v]],top2,s=False)
 return a
def tactile(k,memo,x,y,n,mode='stud',f=1,aged=0):
 if n<1:return
 t=(mode,n,aged)
 if t not in memo:memo[t]=knurl(k,mode,n,aged).finish((x,y+(0 if f>0 else n*.3),ZBASE[k]),0 if f>0 else pi)
 else:clone(memo[t],(x,y+(0 if f>0 else n*.3),ZBASE[k]),0 if f>0 else pi)
def strip(k,f,edge,lo,hi,centres,hero):
 z=ZBASE[k];X=lambda t:edge+f*t
 rng=random.Random(1311+ord(k)+f)
 L=hi-lo;mid=(hi+lo)*.5
 width={'A':1.86,'M':.961,'K':.901,'J':1.26}[k]
 indoor=k in ('M','A')
 b=Shape(k+' 軌道縁 防滑板')
 base=grit(k+' ゴムタイル',{'A':'515252','M':'6f6862','J':'696765','K':'99968b'}[k],.444 if indoor else .511)
 b.box((X(width/2),mid,z-.037),(width,L,.044),'扉炭' if indoor else 'cement')
 e={'A':.313,'M':.291,'K':0,'J':0}[k]
 step=.59 if indoor else .602
 N=round(L/step);step=L/N
 for i in range(N):
  y=lo+(i+.5)*step
  near=hero[0]<y<hero[1]
  w=width-.005
  b.box((X(w/2),y,z-.014),(w,step-.0034,.028),base,.0022 if near else 0)
  if k in 'KJ':
   b.box((X(.081),y,z-.002),(.134,step-.008,.006),'縁朱' if k=='J' else '縁白',.001 if near else 0)
   if k=='J':
    b.box((X(.434),y,z-.0017),(.051,step-.004,.005),'古黄')
   if near:
    for pos in np.arange(.175,.553 if k=='J' else .477,.034):
     b.box((X(pos),y,z+.00028),(.0097,step-.078,.0012),'扉敷' if k=='J' else '古灰',.00046)
    for u in (-1,1):
     for fx in [.105,.454]:
      b.cyl((X(fx),y+u*.242,z+.0011),.0099,.0019,'mild','z',8)
  if k=='A' and near:
   # Separate fasteners recessed along the rubber mounting plate.
   for v in np.arange(.98,1.48,.239):
    for u in [-.044,.0,.044]:
     b.torus((X(v),y+u,z+.0008),.014,.0013,'古灰','z',9,4)
     b.cyl((X(v),y+u,z+.00047),.008,.001,'mild','z',8)
  if k=='M' and near:
   for s in (-1,1):b.cyl((X(.437),y+s*.229,z+.0009),.008,.0015,'bolt','z',9)
 if k=='A':
  b.box((X(.819),mid,z-.001),(.027,L,.004),'縁白')
  b.box((X(.844),mid,z-.001),(.012,L,.005),'mild')
  b.box((X(1.853),mid,z-.001),(.021,L,.006),'古黄')
 elif k=='K':
  b.box((X(.88),mid,z-.007),(.01,L,.014),'白目地')
 elif k=='J':
  b.box((X(1.093),mid,z-.001),(.018,L,.007),'古黄')
  b.box((X(1.115),mid,z-.001),(.019,L,.006),'tread')
  for y in centres:
   b.box((X(1.022),y,z+.00061),(.036,1.243,.0018),'縁白')
   for s in [-1,1]:
    b.box((X(1.174),y+s*.631,z+.00082),(.247,.043,.002),'縁白')
 b.finish()
 cache={}
 # Longitudinal warning course. A clocked tile seam continues under the doors.
 ax={'A':1.65,'M':.727,'K':.702,'J':.749}[k]
 n=floor(L/.3);cursor=0
 while cursor<n:
  count=min(7,n-cursor);p=lo+.3*cursor
  inside=hero[0]-8.<p<hero[1]+7.
  age=1 if rng.random()<.121 and inside else 0
  tactile(k,cache,X(ax),p,count,'lip' if k in 'JA' else 'bar' if k=='M' else 'stud',f,age)
  cursor+=count
 if indoor:
  for ix,y in enumerate(centres):
   # A17 uses a wide field of studs. M20 has bars interrupted by warning blocks.
   if k=='A':
    for v in (.512,.812,1.112):
     tactile(k,cache,X(v),y-.751,5,'stud',f,0)
   elif k=='M':
    tactile(k,cache,X(1.037),y-.753,5,'stud',f,0)
 elif k in 'JK':
  marks=Shape(k+' 整列表示')
  for n,y in enumerate(centres):
   ix=n//(4 if k=='J' else 3)
   p=(9-ix%10 if k=='J' else ix%4)
   # Arabic car number plaque parallel with platform edge, text toward passengers.
   marks.plate((X(1.337 if k=='J' else 1.13),y-.447,z+.003),(.519,.115),ink(k+'_pos'+str(p)),'z',rot=-pi*.5 if f>0 else pi*.5)
   if n%3==2:marks.plate((X(1.633 if k=='J' else 1.433),y+.123,z+.0025),(.675,.143),ink('queue',alpha=True),'z',rot=-pi*.5 if f>0 else pi*.5)
  marks.finish()
 return width
def paving(k,f,edge,lo,hi,width,begin,hero):
 z=ZBASE[k];w=width-begin;X=lambda d:edge+f*d
 a=Shape(k+' ホーム 磁器・目地')
 a.box((X(begin+w*.5),.5*(hi+lo),z-.033),(w,hi-lo,.027),'grout' if k!='M' else '古灰')
 m=k=='M';ash=k=='A'
 if m:
  from underground import STATIONS
  st=STATIONS[k]
  # A 1.2 mm joint recess, with mortar supporting the edge of each tile.
  a.box((X(begin+w*.5),.5*(hi+lo),z-.01065),(w,hi-lo,.0189),'grout')
 if m or ash:
  dx=.414 if m else .299
  count=ceil(w/dx)
  dx=w/count
  n=round((hi-lo)/dx);dy=(hi-lo)/n
  grain=earth(k+' テラゾー '+str(f),'b5b0a6' if m else 'ada595',f,f*edge,width)
  accent=earth(k+' 帯 '+str(f),'927e7e' if m else 'aba395',f,f*edge,width)
  for j in range(n):
   y=lo+(j+.5)*dy
   near=hero[0]<y<hero[1]
   for i in range(count):
    x=X(begin+dx*(i+.5))
    tilem=grain
    if m and (j+i*2+14)%29==0 and i in (1,3,5):
     # Cut courses at the column are made from the field stock, not border tiles.
     pitch=(y-st.shift+2.5)%5.-2.5
     if abs(pitch)>.94 or abs(x-f*st.line)>.68:tilem=accent
    if ash and j%24 in (22,23) and (i%3==2):tilem=accent
    a.box((x,y,z-.011),(dx-.00285,dy-.00285,.022),tilem,.0011 if near else 0)
    if ash and near:
     odd=(j+i)%2
     for u in range(11):
      q=(u-5)*dx/12
      p=(x+q,y,z+.00017) if odd else (x,y+q,z+.00017)
      dims=(.0037,dy-.009,.00043) if odd else (dx-.009,.0037,.00043)
      a.box(p,dims,'古灰')
 else:
  step=1.66 if k=='J' else 1.795
  mat=grit(k+' アスファルト','686762' if k=='J' else '615e5b',.563)
  n=round((hi-lo)/step)
  for j in range(n):
   dy=(hi-lo)/n
   y=lo+(j+.5)*dy
   a.box((X(begin+w*.5),y,z-.012),(w-.0019,dy-.0021,.024),mat,.0008)
   if k=='J':
    for i in range(3):
     p=y+i*dy/3-dy/3.
     a.box((X(begin+.233),p,z-.0011),(.464,dy/3-.003,.003),'古灰',.00068)
     if hero[0]<p<hero[1]:
      for q in range(21):a.box((X(begin+.028+.02*q),p,z+.00067),(.0066,dy/3-.025,.00084),'扉敷')
 a.finish()
def deck(k,edge,f,lo,hi,width,centres,hero):
 with group(k+' 旅客ホーム '+str(edge)):
  structure(k,edge,f,lo,hi,width,hero)
  start=strip(k,f,edge,lo,hi,centres,hero)
  paving(k,f,edge,lo,hi,width,start,hero)
def service_grill(b,p,wh,ax='z'):
 x,y,z=axis(p,ax);w,h=wh
 P=lambda a,d,t:unaxis(x+a,y+d,z+t,ax)
 b.slab(p,wh,.009,.015,'gasket',ax)
 b.frame(P(0,0,.003),wh,.014,.013,.017,'gi',ax)
 for j in range(floor((h-.057)/.023)):
  b.slab(P(0,-h/2+.031+j*.023,.006),(w-.039,.009),.006,.003,'排水',ax,n=2)
 for x1 in (-1,1):
  for y1 in (-1,1):b.cyl(P(x1*(w/2-.013),y1*(h/2-.012),.011),.0051,.005,'bolt',ax,7)

