"""Passenger compartment. Swept upholstery, framed screens, handholds, real throughway.
Seat swatches and poster layouts are printed in this project's assets/prints.
"""
from rolling import *
from optics import moquette
def spline(q,n=3,closed=True):
 a=[V(z) for z in q];N=len(q);pts=[]
 for i in range(N if closed else N-1):
  u,v=a[i],a[(i+1)%N]
  m=(v-a[i-1])*.5 if i>0 or closed else v-u
  k=(a[(i+2)%N]-u)*.5 if i<N-2 or closed else v-u
  for j in range(n):
   x=j/n
   pts.append(tuple((1-3*x*x+2*x*x*x)*u+(3*x*x-2*x*x*x)*v+x*(1-x)**2*m-x*x*(1-x)*k))
 if not closed:pts.append(tuple(a[-1]))
 return pts
def pad(b,t,f,y,w,back,index,priority=False):
 # Real rolled nose, clipped underside and a slight pressure valley at the centre.
 z=t.floor
 X=lambda d:f*(t.x-.133-d)
 if back:
  outline=[(.014,.477),(.026,.731),(.029,.816),(.045,.855),(.083,.854),(.103,.804),(.111,.702),(.126,.608),(.165,.493),(.149,.432),(.101,.421),(.033,.43)]
  pivot=(.078,.626)
 else:
  outline=[(.094,.356),(.091,.407),(.126,.444),(.192,.436),(.27,.423),(.358,.438),(.466,.454),(.523,.44),(.546,.411),(.536,.368),(.5,.337),(.393,.326),(.156,.33)]
  pivot=(.303,.39)
 curve=spline(outline,2)
 if signed(curve)<0:curve=curve[::-1]
 N=len(curve);loops=[];uvs=[]
 # Underside upholstery creases terminate under the extrusion.
 for frac,shrink in [(-1,.136),(-.986,.075),(-.947,.029),(-.86,.011),(-.552,0),(-.1,0),(.33,0),(.696,.0),(.882,.013),(.951,.026),(.989,.081),(1,.151)]:
  loop=[];uv=[]
  for j,(a,h) in enumerate(curve):
   v=(1.-frac**2);crease=.0016*sin(4*index+frac*13+h*6.8)
   if back:
    r=a+(.009+crease)*frac**2-.0041*v
    q=h
    u=(h-.441)/.413
   else:
    r=a-.008*frac**4
    q=h-.012*max(0,1.-2*abs((a-.32)/.43))*v+crease-.006*frac**6
    u=(a-.08)/.47
   r+=(pivot[0]-r)*shrink;q+=(pivot[1]-q)*shrink
   loop.append((X(r),y+(.5*w-.001)*frac,z+q))
   uv.append((.5+.5*frac,u))
  loops.append(loop);uvs.append(uv)
 mat=moquette(t.code) if back and not priority else ('優先' if priority else t.seats)
 if priority=='橙':
  from portalglass import priority_fabric
  mat=priority_fabric() if back else t.seats
 k=b.slot(mat);start=len(b.v)
 for loop in loops:b.v.extend(loop)
 # In world coordinates, d(distance from wall) x d(height) has normal sign(f) Y.
 for i in range(len(loops)-1):
  for j in range(N):
   a=j;d=(a+1)%N;m=start+i*N
   face=(m+a,m+d,m+d+N,m+a+N)
   uv=[uvs[i][a],uvs[i][d],uvs[i+1][d],uvs[i+1][a]]
   if f<0:face=face[::-1];uv=uv[::-1]
   b.poly(face,k,True,uv if back else None)
 for i,seq in [(0,range(N-1,-1,-1)),(len(loops)-1,range(N))]:
  q=list(seq);q.reverse() if f<0 else None
  b.poly(tuple(start+i*N+j for j in q),k,False,[uvs[i][j] for j in q] if back else None)
 # The piping is physically sewn to each cap.
 if not back:
  for i in (2,9):
   b.pipe(loops[i],.00173,'炭' if t.code=='M' else t.seats,5,closed=True)
def nested(outer,hole,centre):
 # Contour intersections from a point visible to every part of the moulding.
 # Retain the exact directions of vertices in both contours.
 def spoke(theta,poly):
  dx,dy=cos(theta),sin(theta)
  tx,ty=centre
  hits=[]
  for (x0,y0),(x1,y1) in zip(poly,poly[1:]+poly[:1]):
   ux,uy=x1-x0,y1-y0
   den=dx*uy-dy*ux
   if abs(den)<1e-9:continue
   dd=((x0-tx)*uy-(y0-ty)*ux)/den
   f=((x0-tx)*dy-(y0-ty)*dx)/den
   if -.00001<=f<=1.00001 and dd>0:hits.append(dd)
  if not hits:raise ValueError((tx,ty,theta))
  return min(hits)
 a,b=[],[]
 cx,cy=centre
 bearings=sorted(set(round(atan2(y-cy,x-cx),6) for x,y in outer+hole))
 for ang in bearings:
  u=spoke(ang,outer);v=min(spoke(ang,hole),u-.043)
  dx,dy=cos(ang),sin(ang)
  a.append((cx+dx*u,cy+dy*u));b.append((cx+dx*v,cy+dy*v))
 return a,b
def divider(b,t,f,y,end=False):
 k=t.code;z=t.floor;X=lambda d:f*(t.x-.127-d)
 cream='室内桜' if k=='M' else '室内白'
 # Bent metal reveal with the taper and curl of the upper screen.
 edge=[(.008,.145),(.064,.115),(.502,.157),(.581,.217),(.58,.426),(.53,.652),(.46,.817),(.328,.993),(.207,1.093),(.021,1.162),(.007,1.115)]
 prof=spline(edge,2)
 if k=='M':
  prof=spline([(.008,.111),(.415,.137),(.54,.14),(.554,.22),(.56,.642),(.568,.87),(.522,.951),(.385,1.035),(.148,1.14),(.017,1.12)],3)
 if k=='K':
  prof=spline([(.01,.129),(.515,.141),(.572,.237),(.556,.504),(.467,.79),(.261,1.059),(.119,1.154),(.018,1.16)],3)
 panel=[(X(d),z+h) for d,h in prof]
 if k in 'MA':
  if k=='M':
   cut=[(.224,1.061),(.36,1.009),(.489,.916),(.514,.875),(.503,.696),(.463,.683),(.31,.77),(.21,.89),(.139,1.01)]
  else:cut=[(.068,1.047),(.212,.987),(.337,.887),(.405,.749),(.447,.543),(.387,.514),(.121,.556),(.064,.622)]
  outer,inside=nested(panel,[(X(d),z+h) for d,h in spline(cut,2)],(X(.358 if k=='M' else .244),z+(.88 if k=='M' else .747)))
  b.annulus((0,y,0),outer,inside,.042,cream,'y')
  b.profile((0,y,0),inside,.009,'smoke' if k=='M' else 'guardglass','y')
 else:b.profile((0,y,0),panel,.042,cream,'y')
 b.pipe([(u,y,w) for u,w in panel],.024,'satin' if k!='K' else 'ivory',10,closed=True)
 for a in [-1,1]:
  yy=y+a*.0222
  if k in 'MA':
   if k=='M':
    shape=spline([(.024,.151),(.496,.176),(.513,.423),(.507,.577),(.307,.709),(.18,.816),(.028,1.04)],2)
    b.profile((0,yy,0),[(X(d),z+h) for d,h in shape],.0029,'walnut','y')
   b.pipe([(x,yy,h) for x,h in inside],.006,'silver',7,closed=True)
   # Silk screen dots taper at the edge of the cab divider.
   for i in range(12):
    for j in range(11):
     d=.128+i*.022+j*.003
     h=.633+j*.021-.073*i/11
     if k=='M':h+=.198;d+=.065
     if h>1.03-(d-.15)*.5:continue
     xx,zz=X(d),z+h
     count=0
     for (u,v),(tx,ty) in zip(inside,inside[1:]+inside[:1]):
      if (v<=zz<ty or ty<=zz<v) and u+(tx-u)*(zz-v)/(ty-v)>xx:count+=1
     if count%2 and a==1:b.cyl((xx,y+.0047,zz),.0016+i*.00045,.00058,'satin' if k=='A' else '幕板','y',6)
  elif t.jr:
   b.slab((X(.268),yy,z+.54),(.395,.215),.008,.026,'化粧板','y')
   for j in range(3):
    for i in range(5):
     b.cyl((X(.144+i*.058),yy+a*.004,z+.488+j*.048),.0085,.007,cream,'y',8)
  else:
   for j in range(13):
    b.box((X(.309),yy,z+.383+j*.018),(.314,.003,.003),'buff')
 # rail rising from top edge toward rack; several sections are curved, not elbows
 mat=chip('ed9d28',.291,.013,.086,'abs') if end else 'polish' if k!='K' else '京急紺'
 pts=[(X(.486),y,z+.696),(X(.492),y,z+.81),(X(.441),y,z+1.046),(X(.353),y,z+1.316),(X(.338),y,z+1.55),(X(.396),y,z+1.826)]
 if k=='M':pts=[(X(.556),y,z+.794),(X(.552),y,z+1.027),(X(.493),y,z+1.254),(X(.4),y,z+1.539),(X(.428),y,z+1.829)]
 b.pipe(spline(pts,5,False),.016,mat,12)
 b.cyl(pts[-1],.025,.065,'satin','y',12)
 b.cyl(pts[0],.024,.06,'satin','z',12)
def seating(t,cab,priority=False,ordinal=0):
 x=t.x;z=t.floor;k=t.code
 for f in (-1,1):
  b=Shape(t.name+(' 山側' if f<0 else ' 海側')+' 腰掛・袖仕切り')
  X=lambda d:f*(x-.132-d)
  for lo,hi,j in t.zones(cab):
   w=hi-lo;cy=.5*(lo+hi)
   if w<1.21:continue
   n=7 if w>3.15 else 5 if w>2.54 else 3
   total=min(.475*n,w-.246);step=total/n
   amber=ordinal and j in (0,3)
   if ordinal:
    from portalglass import panel_line,end_fixture
    n,cy,short=panel_line(t,ordinal,f,lo,hi,j)
    step=.46;total=step*n
    assert lo+.041<cy-total/2<cy+total/2<hi-.041
    if short:end_fixture(b,t,f,cy,1 if j==3 else -1,ordinal)
   # Triangular cast hangers cantilever the seat from the side beam.
   b.box((X(.209),cy,z+.278),(.347,total,.125),'mild',.014)
   b.box((X(.358),cy,z+.274),(.046,total-.01,.098),'幕板',.0054)
   b.box((X(.352),cy,z+.32),(.11,total-.011,.019),'satin',.0031)
   for y in (cy-.37*total,cy,cy+.37*total):
    b.profile((0,y,z),[(X(.003),.07),(X(.043),.064),(X(.438),.268),(X(.438),.307),(X(.01),.312)],.049,'alu')
    b.box((X(.024),y,z+.187),(.051,.15,.265),'cast',.006)
    for iy in (-.045,.045):b.cyl((X(.054),y+iy,z+.123),.013,.016,'bolt','x',6)
   for row in range(n):
    yc=cy-.5*total+step*(row+.5)
    for back in [0,1]:pad(b,t,f,yc,step,back,row+f*9+j*3,'橙' if amber else priority and j==0 and not ordinal)
   for s in (-1,1):
    yy=cy+s*(total*.5+.024)
    divider(b,t,f,yy,amber)
   if k=='M' and not ordinal:
    for a in [-1,1]:b.box((X(.012),cy+a*(total*.5-.014),z+1.22),(.013,.053,.724),'walnut',.0015)
   for jj in ([3,5] if n==8 else [2,5] if n==7 else [2] if n==5 else []):
    p=cy-total*.5+step*jj
    # Polished steel pole curls under the front of the seat.
    path=[(X(.064),p,z+.861),(X(.187),p,z+.861),(X(.247),p,z+.778),(X(.284),p,z+.638),(X(.42),p,z+.608),(X(.555),p,z+.61),(X(.599),p,z+.701),(X(.597),p,z+1.124),(X(.526),p,z+1.625),(X(.492),p,z+1.84)]
    if t.jr:path=[(X(.267),p,z+.289),(X(.524),p,z+.299),(X(.587),p,z+.365),(X(.594),p,z+.556),(X(.593),p,z+.801),(X(.486),p,z+1.13),(X(.427),p,z+1.412),(X(.436),p,z+1.837)]
    if k=='K':path=[(X(.056),p,z+.884),(X(.292),p,z+.82),(X(.366),p,z+.636),(X(.359),p,z+.529),(X(.292),p,z+.436)]
    b.pipe(spline(path,4,False),.014,'polish',12)
    for q in (path[0],path[-1]):b.ball(q,.0205,'satin',10,6)
  b.finish()
def handstrap(t,variant,high):
 # Local origin at the stainless suspension tube.
 k=t.code
 a=Shape(t.name+' 吊手 '+str(variant))
 c='吊白' if k=='K' else 'ミトン' if k=='A' else 'handle'
 if variant==2:c='lemon'
 strap='ベルト' if k in 'MJ' else 'carry' if 'carry' in palette else 'poly'
 cuff='吊紅' if k=='M' else 'ivory' if k in 'KA' else 'handle'
 # A folded strap wraps over the top of the rail. It has two stitched edges.
 tail=-.118 if not high else -.075
 band=[(.011,tail),(.017,-.022),(.019,0)]+[(.019*cos(j*pi/10),.019*sin(j*pi/10)) for j in range(1,11)]+[(-.017,-.022),(-.011,tail),(-.007,tail),(-.012,-.022)]+[(.0158*cos(j*pi/10),.0158*sin(j*pi/10)) for j in range(10,-1,-1)]+[(.013,-.022),(.007,tail)]
 a.profile(Z,band,.029,strap,'y')
 for f in (-1,1):
  for side in (-1,1):
   a.rod((f*.0118,side*.0123,tail+.014),(f*.017,side*.0123,-.016),.00047,'wire' if strap=='ベルト' else 'ivory',5)
  a.cyl((0,f*.018,0),.0183,.0041,'satin','y',14)
 a.cyl((0,0,tail+.0036),.0105,.031,cuff,'y',18)
 a.box((0,0,tail+.003),(.030,.034,.064),cuff,.004)
 for f in [-1,1]:
  a.cyl((f*.0157,0,tail+.006),.0063,.0025,'polish','x',16)
  a.cyl((f*.0171,0,tail+.006),.0037,.0016,'mild','x',6)
  a.cyl((f*.0178,0,tail+.006),.0027,.0011,'bolt','x',9)
 a.box((0,0,tail-.041),(.025,.029,.024),c,.004)
 if k=='M':
  raw=[(0,-.04),(-.022,-.069),(-.048,-.11),(-.062,-.144),(-.059,-.176),(-.041,-.201),(0,-.212),(.041,-.201),(.059,-.176),(.062,-.144),(.048,-.11),(.022,-.069)]
 elif k in 'KA' and (k=='K' or variant==1):
  raw=[(.065*sin(j*T/22),-.11+.065*cos(j*T/22)) for j in range(22)]
 else:
  raw=[(0,-.043),(-.02,-.055),(-.052,-.111),(-.067,-.15),(-.06,-.168),(-.034,-.172),(.034,-.172),(.06,-.168),(.067,-.15),(.052,-.111),(.02,-.055)]
 shape=spline(raw,4 if k=='M' else 3)
 hull=[(x,0,tail+h) for x,h in shape]
 radii=[.0092+.0031*max(0,(-h-.078)/.128) for x,h in shape]
 a.pipe(hull,radii,c,12 if k=='M' else 9,closed=True)
 if k=='M':a.pipe([(x,-r*.985,tail+h) for (x,h),r in zip(shape,radii)],.00039,'blackpaint',5,closed=True)
 return a
def dynamics(start,stop,code,omega=.318):
 # Damped pendulum in the accelerating train. The mount translates with the car.
 # RK4 isn't necessary at this step size. Record every second film frame.
 step=1/144
 angle=vel=0.;samples=[]
 freq=sqrt(9.81/omega)
 for j in range(round((stop-start)/step)+1):
  v=start+j*step
  acc=(travel(code,v+.043)+travel(code,v-.043)-2*travel(code,v))/(.043**2)
  dv=-(9.81*sin(angle)+acc*cos(angle))/omega-1.46*vel
  vel+=dv*step;angle+=vel*step
  if j%12==0:samples.append((v,angle))
 return samples
def rack(t,cab,motion=None,ordinal=0):
 x=t.x;z=t.floor;k=t.code;h=z+1.991
 b=Shape(t.name+' 荷棚・握り棒')
 arms={}
 swing=[]
 if motion is not None:
  for v in range(4):swing.append(dynamics(*{'A':(79,111),'M':(108,149),'J':(155,198),'K':(0,59)}[motion],motion,.318+.008*v))
 rng=random.Random(1403)
 for f in [-1,1]:
  X=lambda d:f*(x-.132-d)
  railx=f*(x-.655 if k=='M' else x-.688)
  for lo,hi,j in t.zones(cab):
   w=hi-lo;cy=.5*(lo+hi)
   if w<1.29:continue
   L=w-.292
   # Upper rail and clamps, pierced luggage tray and two curved brackets.
   b.rod((railx,lo+.011,h),(railx,hi-.011,h),.0157,'polish',14)
   for yy in [lo+.063,cy,hi-.063]:
    b.cyl((railx,yy,h),.023,.047,'satin','y',18)
    b.rod((railx,yy,h),(railx+f*.054,yy,z+2.147),.013,'polish',14)
    b.box((railx+f*.054,yy,z+2.155),(.066,.08,.036),'ivory',.006)
   zh=z+1.835
   for m in range(9):
    a=X(.041+m*.051)
    b.rod((a,cy-L/2,zh),(a,cy+L/2,zh),.0095 if m<8 else .016,'polish',10)
   for v in range(ceil(L/.58)+1):
    y=cy+L*(v/ceil(L/.58)-.5)
    b.pipe([(X(.017),y,zh+.101),(X(.019),y,zh-.012),(X(.437),y,zh-.012),(X(.456),y,zh+.018)],.013,'satin',9,.022)
    b.box((X(.012),y,zh+.051),(.032,.051,.14),'化粧板',.006)
    b.cyl((X(.031),y,zh+.058),.0063,.007,'bolt','x',6)
   for v in [-1,1]:
    y=cy+v*(L*.5-.038)
    b.pipe([(X(.448),y,zh),(railx,y,h),(railx,y,z+2.151)],.0124,'polish',12,.07)
    b.cyl((railx,y,h),.024,.048,'satin','y')
   num=9 if w>3.65 else 8 if w>3 else 5 if w>2.4 else 3
   for m in range(num):
    yy=cy+(m-(num-1)/2)*((.372 if k=='M' else .385) if w>3.654 else (L-.413)/(num-1))
    if num%2 and m==num//2:yy+=.066
    variant=2 if j==0 and k=='J' else 1 if j==0 and k=='A' else 0
    if ordinal and j in (0,3):variant=2
    high=(m%4==3 and k in 'AJ')
    point=(railx,yy,h)
    state=variant,high
    if state in arms:node=clone(arms[state],point)
    else:
     node=handstrap(t,variant,high).finish(point)
     arms[state]=node
    node.rotation_euler.y=rng.uniform(-.026,.026)
    node.rotation_euler.z=rng.uniform(-.081,.081)
    if motion:
     slot=(j+m+f)%len(swing)
     # A shared action per mass group keeps the scene responsive.
     ref=arms.get(('swing',slot))
     if ref:
      node.animation_data_create()
      node.animation_data.action=ref.animation_data.action
      node.animation_data.action_slot=ref.animation_data.action_slot
     else:
      animate(node,'rotation_euler',[(1+round(v*24),a) for v,a in swing[slot]],0)
      arms[('swing',slot)]=node
 b.finish()
def ceiling(t,cab,art=0,lights=True):
 k=t.code;z=t.floor;x=t.x;y=t.y;L=2*y
 start=-y+(.042 if cab>=0 else 1.84)
 end=y-(.042 if cab<=0 else 1.84)
 span=end-start;cen=(end+start)*.5
 b=Shape(t.name+' 天井・風道・照明')
 roof=Shape(t.name+' 屋根・雨樋')
 # Extrusion over the saloon including continuous seam and rain gutters.
 R=3.62 if k=='A' else 3.643 if k=='M' else 3.696 if t.jr else 3.658
 edge=[(x,3.275),(x-.005,3.353),(x-.027,3.425),(x-.062,3.493),(x-.118,3.535),(x-.21,3.563)]
 top=edge+[(x*.78,R-.062),(x*.59,R-.034),(x*.37,R-.011),(x*.18,R-.003)]
 crown=top+[(0,R)]+[(-u,w) for u,w in top[::-1]]
 full=crown+[(u*.981,w-.036) for u,w in crown[::-1]]
 roof.profile((0,cen,0),full,span,'幕板' if k=='A' else t.coat if k in 'KM' else 'alu','y',True)
 for f in [-1,1]:
  for i in range(5):
   u=x*(.17+i*.154);q=R-.12*(u/x)**2
   roof.box((f*u,cen,q),(.021,span-.003,.017),'alu' if k not in 'KM' else t.coat,.003)
  roof.box((f*(x+.004),cen,3.292),(.019,span,.016),'幕板' if k=='A' else t.coat,.003)
  roof.box((f*(x+.013),cen,3.283),(.014,span,.024),'satin',.003)
  roof.box((f*(x+.023),cen,3.287),(.006,span,.027),'alu')
  for p in np.arange(start+.3,end-.1,1.34):
   roof.box((f*(x+.022),p,3.295),(.011,.041,.04),'mild',.002)
  # Interior crown returns in short molded sections. The true rib line sits behind.
  shell=[(f*(x-.095),z+1.986),(f*(x-.12),z+1.908),(f*(x-.193),z+1.911),(f*(x-.322),z+2.039),(f*(x-.465),z+2.154),(f*(x-.596),z+2.183),(f*.31,z+2.178),(f*.28,z+2.236),(f*.036,z+2.236),(f*.036,z+2.34),(f*(x-.112),z+2.29)]
  b.profile((0,cen,0),shell,span,'化粧板','y')
  zlight=z+2.153
  u=.735 if k in 'MKA' else .795
  for xx,h in [(x-.214,z+1.92),(x-.469,z+2.156),(.303,z+2.158),(.281,z+2.203)]:
   b.box((f*xx,cen,h-.007),(.022,span,.027),'ivory',.0029)
  # Brushed ventilation slots form the spine. Opaque vanes reveal the dark air duct.
  b.box((f*.081,cen,z+2.211),(.152,span,.023),'mild')
  for i in range(6):
   b.box((f*(.023+i*.026),cen,z+2.184),(.013,span-.025,.052),'satin' if k=='M' else '化粧板',.002)
  b.box((f*.226,cen,z+2.196),(.139,span,.056),t.inside,.003)
  # Mounts, panels, seals and recessed light trays at the real ballast spacing.
  count=round(span/1.84);step=span/count
  for j in range(count):
   p=start+step*(j+.5)
   b.box((f*.516,p,z+2.161),(.399,step-.006,.029),t.inside,.003)
   b.box((f*.082,p-step*.5+.02,z+2.173),(.155,.036,.039),'poly',.003)
   b.box((f*.226,p-step*.5+.021,z+2.165),(.136,.013,.014),'satin')
   b.box((f*u,p,zlight+.009),(.223,step-.014,.065),'station',.006)
   b.box((f*u,p,zlight-.023),(.177,step-.031,.025),'alu',.003)
   b.box((f*u,p,zlight-.037),(.145,step-.053,.022),'gasket',.0036)
   lum='toplight' if k in 'MKJ' else 'cold' if j%4!=2 else 'toplight'
   for side in (-1,1):
    b.box((f*u+side*.081,p,zlight-.046),(.013,step-.018,.021),'ivory',.0017)
   if k in 'KB':
    for s in [-1,1]:
     b.cyl((f*u+s*.034,p,zlight-.05),.019,step-.125,lum,'y',12)
     for sy in [-1,1]:
      b.cyl((f*u+s*.034,p+sy*(step/2-.066),zlight-.05),.021,.043,'satin','y',10)
   else:b.box((f*u,p,zlight-.05),(.135,step-.088,.025),lum,.011)
   if lights:
    # Exposed diffuser and direct luminaire are co-located, with no second glossy reflection.
    lamp=light('室内灯 '+k,(f*u,p,zlight-.082),(4.67 if k=='M' else 4.95)*step/1.81,(.131,step-.097),(.92,.955,1.) if lum=='cold' else (1.,.95,.878),spread=146)
    lamp.visible_glossy=False;lamp.visible_transmission=False
   # Inspection panel, air return and two slotted fasteners.
   a=.434
   b.frame((f*a,p,z+2.145),(.157,step-.118),.008,.014,.0043,'satin','z',3)
   if j%2==1:
    for q in range(28):b.box((f*a,p+(q-13.5)*.018,z+2.144),(.108,.007,.005),'mild',.001)
   for sy in [-1,1]:b.cyl((f*a,p+sy*(step*.5-.106),z+2.141),.007,.006,'bolt','z',8)
  # LEDs over each door are paired with electronic information and a physical frame.
  for j,p in enumerate(t.slots):
   xx=x-.194
   for sy in [-1,1]:
    b.box((f*(xx-.012),p+sy*.50,z+2.009),(.055,.299,.212),t.inside,.011)
    for iv in range(6):
     b.box((f*(xx-.042),p+sy*.505,z+2.041-iv*.008),(.005,.106,.003),'mild')
   b.box((f*xx,p,z+2.018),(.086,.808,.289),'化粧板',.017)
   for g in [-1,1]:
    field=(k if k!='B' else 'B')+'_next' if g>0 else 'wide%02d.jpg'%((art+j+f)%12)
    Y=p+g*.192
    b.slab((f*(xx-.043),Y,z+2.018),(.373,.228),.012,.014,'screen',n=4)
    b.plate((f*(xx-.0504),Y,z+2.018),(.342,.193),ink(field,.643 if g>0 else .451,r=.27),'-x' if f>0 else 'x')
    b.slab((f*(xx-.054),Y,z+2.018),(.359,.209),.005,.009,'pane')
   for q in (-1,1):b.box((f*(xx-.061),p+q*.361,z+1.885),(.012,.104,.018),'mild',.003)
   if k=='M':
    b.plate((f*(xx-.048),p,z+1.89),(.55,.026),ink('M_series',alpha=True),'-x' if f>0 else 'x')
  # Lightly curved advertisement stock climbs over the luggage rack.
  for l,h,j in t.zones(cab):
   w=h-l
   if w<1.3:continue
   m=round((w-.2)/1.0)
   for q in range(m):
    yc=l+(q+.5)*w/m;wh=min(1.05,w/m-.034)
    image='wide%02d.jpg'%((art+q+3*j+f)%12)
    grid=[]
    for stepper in range(11):
     d=stepper/10.
     X=f*(x-.215-.261*d-.024*sin(pi*d))
     zz=z+1.941+.191*d
     # U points right from the reader, V up.
     grid.append([(X,yc+f*wh*.5,zz),(X,yc-f*wh*.5,zz)])
    b.patch(grid,ink(image,r=.47),textured=True)
    for row in (grid[0],grid[-1]):b.rod(row[0],row[1],.0057,'polish',8)
    b.pipe([v[1] for v in grid],.004,'ivory',6)
 # Suspended transverse panels hung at defined points on the air return.
 for j,Y in enumerate([-5.28,.12,5.29]):
  if not start<Y<end:continue
  zh=z+1.94
  for xq in [-.376,.376]:
   b.box((xq,Y,zh+.206),(.022,.024,.147),'polish',.003)
   b.cyl((xq,Y,zh+.14),.019,.031,'satin','y',10)
  b.box((0,Y,zh+.139),(.931,.041,.043),'satin',.008)
  b.box((0,Y,zh-.002),(.898,.006,.241),'paper')
  for sy in [-1,1]:
   b.plate((0,Y+sy*.0036,zh-.002),(.894,.239),ink('wide%02d.jpg'%((art+8+j+sy)%12),r=.493),'y' if sy>0 else '-y')
  b.rod((-.449,Y,zh-.125),(.449,Y,zh-.125),.0039,'alu',8)
 b.finish();roof.finish()
def throughway(t,cab,art=0):
 x=t.x;z=t.floor;k=t.code
 b=Shape(t.name+' 妻面・貫通扉')
 for sy in (-1,1):
  cabend=sy==cab
  end=t.y-(1.86 if t.code=='A' else 1.88 if t.jr else 1.887) if cabend else t.y-.03
  Y=lambda d:sy*(end-d)
  W=.832 if not cabend else .69
  offset=(-.34 if k=='M' else .0) if cabend else 0.
  name='y' if sy<0 else '-y'
  if not cabend:
   # Flexible concertina joint around central opening. Metal nose ties to the next vestibule.
   b.annulus((0,Y(0),z+.975),rr(2*x-.047,2.439,.155,6),shift2(rr(W,1.893,.053,6),0,-.017),.083,'幕板','y')
   thickness=t.length*.5-end
   for j in range(7):
    lip=(j%2)*.034
    b.frame((0,Y(-(j+.5)*thickness/7),z+.95),(W+.236+lip*2,2.11+lip*2),thickness/7,.109+lip,.081+lip,'rubber' if j%2==0 else 'gasket','y',5)
   b.box((0,Y(-.105),z-.016),(W+.045,.407,.038),'satin',.004)
  else:
   b.box((0,Y(-.022),z+1.982),(x*2-.178,.119,.296),t.inside,.016)
  b.frame((offset,Y(.081),z+.959),(W+.117,1.974),.113,.057,.062,'satin','y',6)
  b.frame((offset,Y(.118),z+.961),(W+.058,1.925),.076,.038,.024,'gasket','y',6)
  mat='birch' if k=='A' else t.inside
  b.annulus((offset,Y(.098),z+.943),rr(W-.006,1.893,.015,6),shift2(rr(W-.174,.858,.073,6),0,.344),.039,mat,'y')
  b.frame((offset,Y(.11),z+1.287),(W-.142,.901),.047,.079,.034,'引戸','y')
  b.frame((offset,Y(.115),z+1.287),(W-.192,.852),.047,.062,.014,'rubber','y')
  b.slab((offset,Y(.1),z+1.286),(W-.191,.861),.011,.061,'window' if not cabend else 'marine','y')
  b.box((offset,Y(.119),z+.066),(W-.029,.009,.115),'引戸',.002)
  b.pipe([(offset+W*.426,Y(.127),z+.782),(offset+W*.426,Y(.176),z+.809),(offset+W*.426,Y(.176),z+1.127),(offset+W*.426,Y(.128),z+1.143)],.0107,'polish',10,.052)
  b.plate((offset,Y(.121),z+.631),(.207,.076),ink('care'),name)
  for f in (-1,1):
   lo=offset*f+W*.5+.055;hi=x-.111
   w=hi-lo;xc=f*(lo+w*.5)
   if not cabend or w<.423:
    b.box((xc,Y(.079),z+1.066),(w-.002,.073,2.174),t.inside,.006)
   else:
    b.annulus((xc,Y(.079),z+1.07),rr(w-.002,2.16,.019,5),shift2(rr(w-.165,.974,.061,5),0,.194),.071,t.inside,'y')
    b.frame((xc,Y(.104),z+1.264),(w-.139,.996),.048,.071,.025,'rubber','y')
    b.slab((xc,Y(.085),z+1.264),(w-.162,.982),.009,.059,'marine','y')
   if not cabend:
    A=min(.485,w-.094)
    b.box((xc,Y(.13),z+1.281),(A+.025,.021,1.414*A+.025),'satin',.004)
    b.plate((xc,Y(.1413),z+1.281),(A,A*1.414),ink('poster%02d.jpg'%((art+sy+f*3+6)%12)),name)
    if f>0:
     b.box((xc,Y(.126),z+.685),(A-.032,.023,.304),'station',.005)
     for j in range(12):b.box((xc,Y(.141),z+.819-.024*j),(A-.079,.013,.006),'mild')
    else:
     b.slab((xc,Y(.145),z+.738),(.16,.243),.046,.02,'poly','y',4)
     b.plate((xc,Y(.17),z+.811),(.131,.046),ink('alarm'),name)
     b.cyl((xc,Y(.185),z+.688),.032,.022,'red','y',16)
   if w>.303:
    b.box((xc,Y(.142),z+.079),(w-.011,.024,.127),'satin',.002)
    b.plate((xc,Y(.123),z+1.894),(min(w-.043,.661),.125),ink(k+'_route'),name)
  b.box((offset,Y(.105),z+2.038),(W+.12,.123,.233),t.inside,.014)
  b.plate((offset,Y(.168),z+2.045),(W-.139,.157),ink(k+'_route'),name)
 b.finish()
