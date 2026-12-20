"""Lead cab body shops. All windscreens have an aperture, reveal, laminated glass,
working inner face, head and tail lamp housings, wiper arms and visible driving desk.
Local cab axes +Y toward the front, +X to driver's right.
"""
from saloon import spline,nested
from running_gear import *
def returnlen(t):return (1.86 if t.code=='A' else 1.88 if t.jr else 1.887)
def front_depth(t,x,z):
 u=(x/t.x);u2=u*u
 base=t.y
 if t.code=='M':
  return base+.116-.198*u2-.067*u2*u2-.057*(z-1.37)-.072*max(0,z-2.553)**2
 if t.code=='A':
  return base+.179-.164*u2-.043*u2*u2-.107*(z-1.13)-.039*max(0,z-2.49)**2
 if t.jr:return base+.083-.11*u2-.056*u2*u2-.067*(z-1.21)-.091*max(0,z-2.528)**2
 return base+.084-.132*u2-.044*u2*u2-.052*(z-1.539)-.092*max(0,z-2.31)**2
def shellloop(t,seq,dy=0.):
 return [(u,front_depth(t,u,h)+dy,h) for u,h in seq]
def frontal(b,t,outline,dy,thick,mat,soft=False):
 # On curved panels build concentric surface strips, preserving the machining of the edge.
 shp=outline if signed(outline)>0 else outline[::-1]
 mid=(sum(p[0] for p in shp)/len(shp),sum(p[1] for p in shp)/len(shp))
 curves=[shellloop(t,[lerp(mid,p,k) for p in shp],dy) for k in [.002,.21,.475,.695,.85,1]]
 back=[[(x,y-thick,z) for x,y,z in loop] for loop in curves[::-1]]
 b.loft(curves+back,mat,s=soft)
def frontal_trim(b,t,outer,inner,dy,thick,mat):
 a=outer if signed(outer)>0 else outer[::-1]
 d=inner if signed(inner)>0 else inner[::-1]
 assert len(a)==len(d)
 # outward (+Y) normals imply clockwise winding seen in X,Z.
 rows=13 if max(math.dist(u,v) for u,v in zip(d,a))>.281 else 2
 sections=[shellloop(t,[lerp(x,y,i/(rows-1)) for x,y in zip(d,a)],dy) for i in range(rows)]
 # A hard return is separated from the smoothly stretched outer face.
 b.loft(sections,mat,caps=False,s=True)
 b.loft([sections[-1],shellloop(t,a,dy-thick),shellloop(t,d,dy-thick),sections[0]],mat,caps=False,s=False)
def boundary(b,t,upper,lower,dy,mat):
 assert len(upper)==len(lower)
 b.patch([shellloop(t,upper,dy),shellloop(t,lower,dy)],mat,s=True)
def rim(b,t,outline,r,dy,mat):
 b.pipe(shellloop(t,outline,dy),r,mat,9,closed=True)
def glass_profile(t):
 if t.code=='M':
  return spline([(0,1.922),(.476,1.945),(.921,2.015),(1.109,2.131),(1.164,2.486),(1.123,2.944),(.948,3.165),(.52,3.239),(0,3.259),(-.52,3.239),(-.948,3.165),(-1.123,2.944),(-1.164,2.486),(-1.109,2.131),(-.921,2.015),(-.476,1.945)],5)
 if t.code=='A':return spline([(0,2.006),(.592,2.007),(.958,2.056),(1.047,2.433),(1.098,3.008),(.921,3.138),(0,3.159),(-.921,3.138),(-1.098,3.008),(-1.047,2.433),(-.958,2.056),(-.592,2.007)],6)
 if t.jr:return spline([(0,1.945),(.86,1.956),(1.071,2.013),(1.183,2.96),(1.097,3.214),(0,3.261),(-1.097,3.214),(-1.183,2.96),(-1.071,2.013),(-.86,1.956)],6)
 return shift2(rr(2.527,1.381,.153,13),0,2.562)
def capoutline(t):
 w=t.x;H=roof_height(t)
 half=[(0,.936),(.28*w,.936),(.59*w,.936),(.83*w,.947),(.948*w,.976),(.969*w,1.047),(.974*w,1.257),(.987*w,1.597),(.989*w,1.908),(.989*w,2.371),(.987*w,2.854),(.974*w,3.122),(.952*w,3.271),(.913*w,3.361),(.839*w,3.434),(.718*w,H-.137),(.54*w,H-.086),(.344*w,H-.061),(0,H-.051)]
 return spline(half+[(-u,h) for u,h in half[-2:0:-1]],4)
def midscale(poly,c,x,y):return [(c[0]+(u-c[0])*x,c[1]+(v-c[1])*y) for u,v in poly]
def outer_cab(b,t):
 k=t.code;x=t.x;y=t.y;roof=roof_height(t);start=y-returnlen(t)
 frame='whitecoat' if k=='A' or t.jr else t.coat
 hull=capoutline(t);screen=glass_profile(t)
 # Connect front perimeter to the end of the saloon, leaving true side openings for access.
 for f in (-1,1):
  bodyend=y-.804
  W=bodyend-start;cy=(start+bodyend)/2
  Wd=min(.755,W-.066);H=1.878;C=cy+.022
  for lo,hi in [(start,C-Wd/2),(C+Wd/2,bodyend)]:
   if hi>lo:shell_band(b,t,f,(lo+hi)*.5,hi-lo,.934,3.291)
  shell_band(b,t,f,C,Wd,.933,1.034)
  shell_band(b,t,f,C,Wd,1.034+H,3.288)
  # Driver access door, key and external grab bars.
  fill='戸袋' if k=='A' or t.jr else t.coat
  b.frame((f*(x-.054),C,1.973),(Wd+.053,H+.05),.108,.044,.052,'gasket',n=6)
  b.annulus((f*(x-.045),C,1.973),rr(Wd-.016,H-.021,.021,7),shift2(rr(Wd-.237,.807,.044,7),0,.329),.076,fill)
  b.frame((f*(x-.021),C,2.302),(Wd-.221,.823),.056,.054,.026,'satin',n=7)
  b.frame((f*(x-.023),C,2.302),(Wd-.26,.786),.044,.036,.016,'rubber',n=7)
  b.slab((f*(x-.014),C,2.302),(Wd-.281,.761),.009,.026,'marine',n=6)
  b.slab((f*(x+.003),C-Wd*.347,1.617),(.082,.148),.019,.017,'mild',n=4)
  b.cyl((f*(x+.017),C-Wd*.347,1.624),.02,.025,'polish','x',12)
  b.box((f*(x+.042),C-Wd*.347+.049,1.642),(.025,.14,.032),'satin',.007)
  b.cyl((f*(x+.015),C-Wd*.347,1.582),.008,.014,'brass','x',9)
  b.pipe([(f*(x+.004),C+Wd*.53,1.452),(f*(x+.045),C+Wd*.53,1.499),(f*(x+.045),C+Wd*.53,2.313),(f*(x+.004),C+Wd*.53,2.345)],.0114,'polish',11,.047)
  for j in range(3):
   b.box((f*x,C+Wd*.47,1.195+j*.601),(.038,.024,.088),'satin',.004)
   b.box((f*(x+.017),C+Wd*.47,1.197+j*.601),(.018,.017,.101),'mild',.002)
  if k=='K':
   for m in [-1,1]:
    oo=.059*m+.305*m
    b.box((f*(x-.001),C+oo,2.343),(.013,.041,1.287),'京急白',.003)
   b.box((f*(x-.001),C,1.79),(.013,Wd-.062,.188),'京急白')
  if k=='A':
   q=start-.536
   b.plate((f*(x+.003),q,2.987),(.798,.104),ink('A_series',alpha=True),'x' if f>0 else '-x')
   b.profile((f*(x+.002),q,2.322),[(-.459,-.514),(.454,-.514),(.454,.514),(-.459,.514)],.005,'歌舞伎黒','x')
   for j in range(4):
    yy=2.704-j*.187
    b.profile((f*(x+.0058),q,yy),[(-.367+j*.162,.035),(.381,.035),(.381,-.079),(-.184+j*.162,-.079)],.002,'brass','x')
 # Radiused corners continue from the windshield border into sheet metal panels.
 # Side opening limits share a common plane, maintained through the roof and edge.
 def rear(u,h):
  if h<1.039:
   xx=seam_x(t,h)*max(-1.,min(1.,u/(x*.94)))
   return xx,.932
  if h<3.28:return math.copysign(seam_x(t,h),u),h
  d=abs(u)/x
  v=math.copysign(min(x,abs(u)*1.037),u)
  q=roof-.122*d*d
  if d>.83:q=min(q,h+.031)
  if d>.95:q=h+.015
  return v,q
 rails=[]
 for u,h in hull:
  backx,backh=rear(u,h)
  yfront=front_depth(t,u,h)
  steps=[]
  for i in range(11):
   a=i/10;ease=1-(1-a)**3
   steps.append((u*(1-ease)+backx*ease,yfront-(yfront-(y-.804))*a,h+(backh-h)*a))
  rails.append(steps)
 # Both faces of the laminate are retained; the aperture has a flange behind.
 for i in range(len(rails)):
  j=(i+1)%len(rails)
  a0,a1=rails[i],rails[j]
  b.patch([a0,a1],frame,inv=True,s=True)
  b.patch([[(u*.977,v,.987*w+.026) for u,v,w in r] for r in [a0,a1]],'化粧板',s=True)
 # Crown between the access door and the long roof.
 upper=[(x,3.289),(x-.012,3.389),(x-.051,3.46),(x-.119,3.539),(x-.247,3.571),(x*.55,roof-.035),(x*.31,roof-.009)]
 upper=upper+[(0,roof)]+[(-u,h) for u,h in upper[::-1]]
 b.profile((0,(start+y-.804)/2,0),upper+[(u*.986,h-.054) for u,h in upper[::-1]],y-.804-start+.015,frame if k!='A' else '幕板','y',True)
 b.box((0,start+.64,3.333),(x*1.88,1.298,.053),t.inside,.012)
 # Frontal metal surrounding the recessed articulated glass.
 out,inn=nested(hull,screen,(0,2.58))
 disp=midscale(inn,(0,2.58),1.038,1.05)
 frontal_trim(b,t,out,disp,0,.051,frame)
 frontal_trim(b,t,disp,inn,-.003,.068,'gasket')
 frontal(b,t,inn,-.026,.012,'marine',True)
 rim(b,t,inn,.008,-.012,'mild')
 for d,section in [(-.066,inn),(-.039,disp)]:rim(b,t,section,.015,d,'rubber')
 # Different frontal treatments are laid over the shared flange, not over the window.
 if k=='M':
  belt=spline([(0,1.384),(.354,1.423),(.711,1.56),(1.042,1.812),(1.197,2.07),(1.228,2.54),(1.164,3.111),(.947,3.304),(0,3.383),(-.947,3.304),(-1.164,3.111),(-1.228,2.54),(-1.197,2.07),(-1.042,1.812),(-.711,1.56),(-.354,1.423)],5)
  u,v=nested(belt,screen,(0,2.58))
  frontal_trim(b,t,u,v,.009,.012,'piano')
  rim(b,t,u,.0085,.015,'茜')
 elif k=='A':
  shape=[(-.418,.941),(.418,.941),(.938,1.997),(1.145,2.997),(1.028,3.336),(.814,3.459),(0,3.493),(-.814,3.459),(-1.028,3.336),(-1.145,2.997),(-.938,1.997)]
  u,v=nested(shape,screen,(0,2.58));frontal_trim(b,t,u,v,.011,.012,'歌舞伎黒')
  for side in [-1,1]:
   p=[(side*u,z) for u,z in [(.416,.946),(.998,1.991),(1.2,3.071),(1.138,3.267),(1.043,3.369),(1.097,3.082),(.927,2.005),(.384,.946)]]
   grid=[shellloop(t,p[:4],.025),shellloop(t,p[4:][::-1],.025)]
   b.patch(grid,'浅草朱',s=True)
   b.pipe(shellloop(t,[(side*.439,.973),(side*.98,1.98),(side*1.165,2.913),(side*1.093,3.314)],.025),.017,'浅草朱',8,.095)
 elif t.jr:
  shape=shift2(rr(2.57,1.738,.204,12),0,2.556)
  u,v=nested(shape,screen,(0,2.58));frontal_trim(b,t,u,v,.006,.02,'piano')
  for f in [-1,1]:
   p=[(f*1.044,1.705),(f*1.382,1.705),(f*1.402,1.384),(f*1.076,1.384)]
   frontal(b,t,p,.014,.011,t.stripe)
  b.plate((.67,front_depth(t,.67,1.799)+.026,1.799),(.549,.054),ink('J_series',alpha=True),'y',rot=-.085)
  if k=='B':
   boundary(b,t,[(u,1.638) for u in np.linspace(-1.179,1.179,14)],[(u,1.439) for u in np.linspace(-1.179,1.179,14)],.016,t.stripe)
 else:
  outline=shift2(rr(2.663,.403,.082,10),0,1.666)
  frontal(b,t,outline,.009,.009,'京急白')
  b.plate((-.474,front_depth(t,-.474,1.661)+.031,1.661),(.826,.26),ink('K_series',alpha=True),'y',rot=.073)
 # Centre emergency door and draw seam. Passenger cabin remains empty.
 if k in 'KMA':
  xx=.235 if k=='M' else .663 if k=='K' else .488
  wid=.671 if k=='M' else .777
  up=2.96 if k=='M' else 3.087 if k=='K' else 2.849
  for sx in [-1,1]:
   x0=xx+sx*wid*.5
   pts=shellloop(t,[(x0,z) for z in np.linspace(1.013,up,15)],.031)
   b.pipe(pts,.009,'gasket',8)
   b.pipe([(x0+sx*.015,y-.007,z) for ux,y,z in pts if z>1.81],.017,'mild',10)
  b.rod((xx-wid*.5,front_depth(t,xx,up)+.03,up),(xx+wid*.5,front_depth(t,xx,up)+.03,up),.017,'mild')
  if k=='M':
   q=shift2(rr(.624,1.431,.042,9),xx,2.171)
   rim(b,t,q,.016,.037,'幕板')
   rim(b,t,shift2(rr(.556,1.087,.051,8),xx,2.29),.014,.044,'gasket')
  for u in (-.049,.056):b.box((xx+wid*.49,front_depth(t,xx+wid*.49,1.527)+.035,1.527+u),(.026,.021,.077),'polish',.003)
def optics_box(b,t,forward):
 k=t.code
 for f in [-1,1]:
  x=f*(.932 if k=='K' else .974 if k=='M' else 1.108 if k=='A' else 1.017)
  z=1.237 if k=='K' else 1.412 if k=='M' else 1.714 if k=='A' else 3.077
  hull=shift2(rr(.369,.159,.072,8),x,z)
  if k=='A':hull=shift2(spin2(rr(.087,.372,.043,6),-f*.315),x,z)
  if k=='M':
   hull=[(x+f*u,z+v) for u,v in spline([(-.116,.003),(-.059,-.073),(.044,-.097),(.12,-.037),(.139,.074),(.074,.143),(-.024,.085)],4)]
  frontal(b,t,hull,.046,.054,'piano',True)
  rim(b,t,hull,.008,.05,'polish' if k=='M' else 'mild')
  count=5 if k=='A' else 2
  for j in range(count):
   if k=='A':u=x+f*(j-2)*.019;h=z+(j-2)*.063;R=.027
   elif k=='M':u=x+f*(j-.5)*.092;h=z+(j-.5)*.078;R=.047 if j==0 else .033
   else:u=x+f*(j-.5)*.152;h=z;R=.059
   glow='head' if forward else 'redled'
   if k=='K' and forward:glow='lens'
   Y=front_depth(t,u,h)
   b.cyl((u,Y+.055,h),R+.01,.024,'polish','y',18)
   b.cyl((u,Y+.066,h),R,.014,glow,'y',19)
   b.ball((u,Y+.074,h),(R,.014,R),'lensglass',14,7)
   if k not in 'K' and forward and j==0:
    light('前照灯',(u,Y+.099,h),6.8 if t.jr else 3.9,(.091,.075),(1.,.876,.746),(0,1,-.127),spread=34)
  if k=='K':
   u=f*1.033;z=3.019;Y=front_depth(t,u,z)
   b.slab((u,Y-.061,z),(.237,.177),.097,.058,'mild','y')
   b.slab((u,Y+.006,z),(.186,.138),.041,.052,'head' if forward else 'screen','y')
   if forward:light('前照灯',(u,Y+.071,z),9.57,(.16,.091),(1.,.805,.61),(0,1,-.155),spread=31)
 # Wipers, multijoint arms seated in spindle nuts.
 for i,u in enumerate((-.627,.421)):
  x=u if k!='M' else u+.221
  h=1.921 if k!='K' else 1.846
  Y=front_depth(t,x,h)
  b.cyl((x,Y+.054,h),.032,.055,'mild','y',12)
  b.cyl((x,Y+.084,h),.021,.018,'bolt','y',6)
  dx=.296 if i==0 else -.271
  if k=='K':dx=.081 if i==0 else -.063
  if k=='M':dx=.368 if i==0 else -.293
  for d in (-.012,.012):
   b.pipe(shellloop(t,[(x+d,h),(x+d+dx*.29,h+.109),(x+d+dx*.76,h+.342),(x+d+dx,h+.533)],.083),.007,'blackpaint',7,.037)
  b.pipe(shellloop(t,[(x+dx*.62,h+.217),(x+dx,h+.533),(x+dx*1.53,h+.927)],.064),.013,'rubber',9,.078)
  b.box((x+dx,front_depth(t,x+dx,h+.533)+.072,h+.533),(.041,.048,.055),'mild',.005)
 # Display is within a recessed hood behind the upper portion of glazing.
 h=2.984 if k=='A' else 3.084
 if k=='K':h=2.926
 w=1.207 if k=='K' else 1.44
 Y=front_depth(t,0,h)
 b.slab((0,Y-.196,h),(w+.098,.269),.167,.046,'blackpaint','y')
 b.slab((0,Y-.102,h),(w+.021,.23),.036,.037,'screen','y')
 b.plate((0,Y-.08,h),(w-.035,.198),ink(k+'_cab',1.87 if forward else .42,r=.274),'y')
def guide(t,b):
 x=t.x;y=t.y;Y=lambda d:y-d;z=t.floor
 # Automatic coupler with cheek plates, bridge, pins and flange.
 b.box((0,Y(.31),.733),(.365,1.009,.181),'axle',.014)
 b.cyl((0,Y(-.154),.729),.178,.279,'cast','y',19)
 b.box((0,Y(-.227),.733),(.412,.134,.268),'bogie',.023)
 b.frame((0,Y(-.292),.731),(.401,.255),.054,.034,.034,'satin','y',6)
 b.box((0,Y(-.307),.728),(.285,.038,.181),'weld',.017)
 b.box((-.065,Y(-.382),.731),(.129,.179,.126),'mild',.012)
 b.cyl((-.066,Y(-.445),.729),.027,.089,'bolt','z',6)
 b.box((0,Y(-.109),.449),(.376,.311,.13),'alu',.014)
 b.box((0,Y(-.256),.449),(.349,.033,.096),'mild',.009)
 for f in [-1,1]:
  b.box((f*.204,Y(.013),.638),(.058,.302,.233),'mild',.011)
  for h in [.622,.831]:b.cyl((f*.163,Y(-.314),h),.018,.033,'bolt','y',6)
  b.pipe([(f*.304,Y(.247),.837),(f*.43,Y(-.008),.706),(f*.407,Y(-.132),.414),(f*.293,Y(-.073),.312),(f*.219,Y(.191),.407)],.022,'wire',9,.085)
  # Tapered skirting stops above the railhead. Cut-out gives sight of the knuckle.
  if t.code=='M':
   shape=[(.413,1.127),(1.329,1.12),(1.228,.733),(.877,.391),(.463,.411)]
   mat='幕板'
  elif t.code=='K':
   shape=[(.391,.979),(1.309,1.01),(1.267,.515),(1.089,.316),(.373,.292),(.372,.414),(.604,.437),(.636,.711)]
   mat='poly'
  elif t.code=='A':
   shape=[(.461,.994),(1.322,1.073),(1.219,.634),(.97,.393),(.493,.304)]
   mat='whitecoat'
  else:
   shape=[(.438,.958),(1.361,.937),(1.299,.466),(1.114,.373),(.358,.328),(.282,.409),(.503,.695)]
   mat='alu'
  b.profile((0,Y(.221),0),[(f*r,h) for r,h in shape],.153,mat,'y')
  for j in [-1,1]:
   if t.jr:
    b.box((f*.95,Y(.134),.732+j*.052),(.409,.025,.029),'mild',.005)
   elif t.code=='M':
    b.box((f*.866,Y(.118),.828+j*.041),(.508,.053,.026),'幕板',.004)
   elif t.code=='K':
    b.box((f*.694,Y(.139),.62+j*.168),(.014,.016,.233),'satin',.003)
   else:
    b.box((f*.853,Y(.137),.538+j*.049),(.305,.018,.045),'浅草朱',.006)
   b.cyl((f*.772,Y(.139),.731+j*.069),.014,.036,'bolt','y',6)
  b.box((f*(t.x-.146),Y(1.01),.772),(.279,.669,.094),'bogie',.013)
  for n in range(9):b.box((f*(t.x-.148),Y(1.274-n*.063),.823),(.261,.028,.012),'alu')
def console(b,t):
 # Unattended driving position, inset indicators, service cabinet and auxiliary bench.
 k=t.code;z=t.floor;y=t.y;w=t.x
 b.profile((0,y-1.19,1.131),[(-w+.092,0),(w-.092,0),(w-.092,.027),(-w+.092,.027)],1.65,'床黒','y')
 b.box((0,y-.345,1.517),(t.width-.453,.409,.767),'幕板',.026)
 for f in (-1,1):
  c=f*.687
  b.box((c,y-.539,1.66),(.957,.539,.167),'blackpaint',.018)
  b.box((c,y-.493,1.844),(.937,.207,.301),'mild',.021,r=(-.23,0,0))
  b.box((c,y-.382,1.987),(.971,.446,.036),'rubber',.01)
  b.slab((c,y-.608,1.862),(.456,.212),.041,.016,'screen','y',rot=(-.235,0,0))
  b.box((c-f*.291,y-.622,1.886),(.084,.035,.146),'gasket',.006)
  for j in range(5):
   x=c+f*(.033+j*.046)
   b.cyl((x,y-.75,1.754),.018,.024,'gasket','z',12)
   b.cyl((x,y-.75,1.769),.013,.01,['red','lemon','green','black','polar'][j],'z',12)
  for j in range(4):
   b.box((c-.167+j*.071,y-.61,1.838),(.057,.01,.033),'greenled' if j==1 else 'screen',.003)
  if f==1:
   b.cyl((c+.26,y-.719,1.771),.062,.055,'cast','z',18)
   b.rod((c+.26,y-.719,1.782),(c+.252,y-.766,1.914),.011,'polish')
   b.cyl((c+.238,y-.772,1.918),.027,.146,'black','x',16)
   b.cyl((c,y-1.305,1.371),.074,.497,'axle','z',14)
   b.box((c,y-1.224,1.624),(.407,.412,.093),'床黒',.043)
   b.box((c,y-1.415,1.851),(.39,.094,.469),'炭',.035,r=(-.128,0,0))
  b.box((f*(w-.211),y-.662,2.45),(.131,.136,1.061),'化粧板',.027)
  b.box((f*(w-.27),y-.594,2.557),(.197,.182,.117),'blackpaint',.013)
  b.rod((f*(w-.234),y-.561,2.597),(f*(w-.226),y-.597,3.241),.013,'wire',9)
 b.box((0,y-.598,3.27),(1.426,.429,.098),'化粧板',.007)
def cab_module(t,forward):
 with group(t.name+(' 先頭' if forward else ' 後尾')+' 運転台',False) as c:
  b=Shape(t.name+' 前頭構体')
  outer_cab(b,t);b.finish()
  b=Shape(t.name+' 標識灯・行先表示・ワイパー')
  optics_box(b,t,forward);b.finish()
  b=Shape(t.name+' スカート・電気連結器')
  guide(t,b);b.finish()
  b=Shape(t.name+' 主幹制御器・運転席')
  console(b,t);b.finish()
 return c
