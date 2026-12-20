"""A folded, damaged sheet discharges into a repair at the crossing threshold.
The water-air interface is a sealed, nonplanar shell. All impact shapes are stored
in the Blender file. Bubbles, aggregate, rolled lips and droplets are geometry.
"""
from form import *
from finishes import *
from scoreboard import clamp,smooth
SET=root/'assets/set'
ORIGIN=(-6.610,14.150,.643)
WATER=-.0126
TIMES=(2.020,4.730,205.900,208.630)
RHO=998.
GRAVITY=9.80665
RADIUS=.00289
H0=.00732
# The drop's lower pole touches the surface at the nominated time.
FALL=sqrt(2*(ORIGIN[2]-H0-RADIUS-WATER)/GRAVITY)
@lru_cache(None)
def coat(road=False):
 g=Graph('細粒舗装・溜水' if road else '白いガードレール・押し跡','524f4b' if road else 'cbc9be')
 nm='inlet_' if road else 'zinc22_'
 def tex(key,y,data=True):
  return g.image(SET/(nm+key),g.uv('UV'),data,x=-1070,y=y,wrap='EXTEND').outputs[0]
 c=tex('albedo.jpg' if road else 'paint.png',626,False)
 r=tex('rough.png' if road else 'gloss_loss.png',217)
 h=tex('micro.png' if road else 'profile.png',-136)
 s=tex('coat.png' if road else 'oxide.png',-579)
 m=.013 if road else prod(g,.789,s,-574,0)
 clear=prod(g,.419,s,-555,-355) if road else g.remap(r,.09,.53,.284,.014,-258,-328)
 n=g.bump(h,.49 if road else .639,.00124 if road else .00071)
 return g.surface(c,r,m,clear,n)
from rolledstrip import transverse_section,stations,heights
def bow(y,z):
 # Local bend at the end. The heel that touches the drop is the low point.
 d=exp(-(z/.068)**2)
 dy=exp(-(y/.032)**2)
 return (.00113*sin(y*21.1)+.00048*sin(y*83+z*3)*d-.00014*sin(z*12),.0021*(1-d*dy)+.00157*(1-cos(y*25.))+y*.0021)
def sheeting(b):
 outline=transverse_section()
 ys=stations()
 mat=coat(False)
 def vertex(x,z,y):
  dx,dz=bow(y,z)
  # The nose of the panel is not a freshly cut razor edge. Small crease in the corner.
  y1=y+(.0064*exp(-((z-.046)/.044)**2)+.0107*(.5+.5*cos(z*5)))*exp(-((y+.072)/.019)**2)
  return (x+dx,y1,z+dz)
 outer=[];inner=[]
 for j,(x,z) in enumerate(outline):
  dx,dz=np.subtract(outline[min(len(outline)-1,j+1)],outline[max(0,j-1)])
  norm=.00215/sqrt(dx*dx+dz*dz)
  outer.append([vertex(x,z,y) for y in ys])
  inner.append([vertex(x+dz*norm,z-dx*norm,y) for y in ys])
 # Increasing Y then increasing Z gives +X. This is the road-facing -X side.
 b.patch(outer,mat,inv=True,textured=True)
 # The trimmer and sheet form a single part. This changes only the allocation
 # of map samples to the stretched steel section, not a single vertex.
 height=heights()
 for loop,uvs in b.uv.items():
  b.uv[loop]=[(u,height[round(v*(len(height)-1))]) for u,v in uvs]
 b.patch(inner,'gi')
 b.patch([outer[0],inner[0]],'scabs',inv=True)
 b.patch([outer[-1],inner[-1]],'scabs')
 for i in [0,-1]:
  edge=[a[i] for a in outer];back=[a[i] for a in inner]
  b.patch([edge,back],'scabs',inv=i==-1)
  b.pipe(edge,.00049,'weld',7)
 return outer

def rail_furniture():
 b=Shape('路肩・防護柵端部')
 surf=sheeting(b)
 # A turned end strip and a laminated return at the lowest edge.
 seq=[(x+.005,y+.002,z+.0007) for x,y,z in (row[0] for row in surf)]
 b.pipe(seq,.0034,'ivory',10)
 seam=Shape('折り返し・水切り')
 heel=[surf[4][j] for j in range(0,len(surf[4]))]
 seam.pipe(heel,.00076,'scabs',8)
 seam.finish(ORIGIN)
 ivory=rubbed('路肩白紛','d3d6c9','776344','run',.293,.853)
 for u,y in enumerate((.108,1.406)):
  # Sleeved post below wet level, core, rear spacer plate and U bracket.
  ground=.0405
  x=.145;z=ground-ORIGIN[2]
  if not u:
   # Keep the fence post fully inside the curb, out of the traffic lane.
   y0=.349
  else:y0=y
  b.cyl((x,y0,z+.402),.0567,.992,ivory,'z',38)
  b.lathe((x,y0,z),[(.054,.875),(.060,.883),(.061,.898),(.058,.903),(.043,.907),(.001,.911)],'ivory',n=36)
  b.lathe((x,y0,z),[(.083,.0),(.085,.023),(.071,.032),(.068,.052),(.061,.062)],'worn',n=32)
  b.box((x,y0,z+.017),(.203,.19,.039),'scabs',.008)
  if not u:b.box((x,y0,z-.014),(.252,.266,.142),'kerb',.007)
  for sign in (-1,1):
   for sx in (-1,1):
    z1=z+.046
    b.cyl((x+.074*sx,y0+sign*.069,z1-.006),.016,.0035,'mild','z',30)
    b.cyl((x+.074*sx,y0+sign*.069,z1+.004),.013,.019,'weld','z',6,s=False)
    b.cyl((x+.074*sx,y0+sign*.069,z1+.011),.008,.019,'bolt','z',16)
  b.box((.069,y0,.159),(.077,.152,.152),'gi',.008)
  b.box((.026,y0,.153),(.016,.235,.092),'worn',.004)
  for z2 in (.12,.184):b.torus((x,y0,z2),.057,.005,'mild','z',27,6)
  for off in [-.064,.064]:
   b.cyl((.12,y0+off,.152),.0068,.219,'gi','x',11)
   b.cyl((.22,y0+off,.152),.0147,.019,'weld','x',6,s=False)
  # White painted domed heads. Slit aligned by hand on the weather side.
  for v,h in [(y0-.067,.154),(y0+.067,.154),(y,.154),(-.029,.066),(-.029,.233)]:
   if u and v<0:continue
   xx=.0159 if h==.154 else -.0339
   xx+=bow(v,h)[0]
   b.lathe((xx,v,h+.0019),[(.0068,-.0112),(.0117,-.0095),(.0143,-.007),(.0157,-.005),(.0162,-.0032),(.0146,.0018)],ivory if v>0 else 'scabs','x',32)
   b.cyl((xx-.002,v,h+.0019),.0187,.00233,'bolt','x',32)
   b.cyl((xx+.0144,v,h+.0019),.008,.031,'worn','x',15)
   b.cyl((xx+.017,v,h+.0019),.0122,.012,'weld','x',6,s=False)
   b.torus((xx-.0014,v,h+.0019),.0182,.0007,'rust','x',29,5)
 b.finish(ORIGIN)
 # Small prismatic amber insert on the terminal facing traffic, independent of the signal.
 a=Shape('視線誘導標 端子')
 a.box((.033,.013,.189),(.051,.093,.039),'gi',.005)
 a.cyl((.046,-.041,.189),.059,.044,'blackmail','y',32)
 a.cyl((.046,-.061,.189),.053,.011,'bolt','y',32)
 a.cyl((.046,-.066,.189),.049,.013,'反射黄' if '反射黄' in palette else 'lemon','y',37)
 for x in range(-8,9):
  for v in range(-8,9):
   if x*x+v*v>71:continue
   a.cyl((.046+.00556*x,-.0727,.189+.00556*v),.00284,.00173,chip('db8b17',.211,.38,.072),'y',6,.00059,s=False)
 a.torus((.046,-.068,.189),.052,.003,'blackpaint','y',37,8)
 a.finish(ORIGIN)
def skin():
 # A bead caught on oxide remains after the free mass leaves. Several old drops
 # never collect enough water to release. All are separate dielectric surfaces.
 R=random.Random(142)
 b=Shape('露・付着')
 outline=transverse_section()
 for i in range(623):
  y=R.uniform(-.056,.518)
  j=R.choice([6,7,9,9,10,10,10,11,11,11,12,12,13,14,14,15,16,17,18,18,20,24,25,25,31])
  t=R.random()
  x,z=lerp(outline[j],outline[j+1],t)
  dx,dz=bow(y,z)
  r=.000198+R.random()**3*.00134
  if -.005<y<.005:continue
  b.ball((x+dx-r*.092,y,z+dz),(.58*r,r,r*R.uniform(1,1.93)),'droplet',9 if r>.00086 else 6,6 if r>.00086 else 4)
 for i in range(68):
  y=R.uniform(-.059,.458)
  if abs(y)<.009:continue
  r=R.uniform(.00024,.00193)
  dx,dz=bow(y,.0)
  zrad=r*R.uniform(.94,1.57)
  if -.058<y<.102:continue
  b.ball((dx,y,dz+.00039),(.86*r,r*1.379,zrad),'droplet',13,8)
 # Smaller pinned beads are retained on the same fold. Their height is
 # measured from the actual lowest, downward-facing sheet, not the solder.
 for v,rx,ry,h in [(-48.3,.91,1.18,.374),(-24.8,.659,.93,.319),(-21.7,1.55,2.42,.846),
                    (14.66,.82,1.19,.421),(38.8,1.83,2.92,1.13),(72.4,1.37,1.77,.722),(83.9,.955,1.418,.661)]:
  loops=[]
  for i in range(11):
   s=(i+.068)/10.068
   u=sin(s*1.449)
   pts=[]
   for x,y in ring(21):
    yy=(v+ry*y*u*(1+.088*y))*.001
    xx=(-.16+rx*x*u)*.001
    dx,dz=bow(yy,.0)
    z=-2.15-h*(1-u*u)+.253*u**4+.222*rx*abs(x)*u*u
    pts.append((xx+dx,yy,.001*z+dz))
   loops.append(pts)
  loops.append([(x,y,-.00089) for x,y,z in loops[-1]])
  b.loft(loops,'droplet')
 # Beaded water running between the curl and an old scratch.
 for y0 in [.0002,.0201,.1047,.223]:
  path=[];rad=[]
  for j in range(9,16):
   x,z=outline[j];y=y0+sin(z*116)*.00091
   dx,dz=bow(y,z)
   path.append((x+dx+.0003,y,z+dz))
   rad.append(R.uniform(.00056,.00098))
  b.pipe(path,rad,'droplet',8)
 b.finish(ORIGIN)
def write_key(ob,name,pts):
 block=ob.shape_key_add(name=name,from_mix=False)
 values=np.asarray(pts,dtype='f4').flatten()
 assert len(values)==3*len(block.data)
 block.data.foreach_set('co',values)
 return block
# The lowest point is the back face of the folded stock, 2.150 mm below
# transverse_section()[4]. The narrow bead of solder is inside the return.
# Use millimetres inside this subassembly. Convert on writing the shape keys.
ND=52
LAT=24
CAP=.009
START=2.34
SEPARATION=H0*1000-1.321*RADIUS*1000
@lru_cache(None)
def feather():
 g=Graph('水中の仮断面・無屈折','ffffff')
 return g.use(g.node('BsdfTransparent',-389,146,'水から水へ'))
def attachment(t):
 # Origin of the fluid throat. Two regions of the same liquid share this
 # circumference. Inertial capillary pinching localises in the last few ms.
 q=clamp(1+t/START)
 wet=q*(.71+.29*smooth(q/.133))
 r=wet**(1./3.)
 strain=smooth((t+.136)/.136)
 hold=max(0.,-t)
 c=1.0/(1.+(hold/.035)**4)**(1./6.)
 neck=1.866*r*c*(hold/.035)**(2./3.) if hold>0 else 0.
 neck=max(CAP,neck)
 h=3.312+(SEPARATION-3.312)*strain
 h-=(1.-smooth((t+START)/.238))*(3.312-3.064)
 if t>0:h=3.064+(SEPARATION-3.064)*exp(-t*88.)*cos(t*204.)
 return r,strain,h,neck
def massprofile(t,s):
 phase=t-s
 if phase<=0:
  u,stretch,height,rt=attachment(phase)
  u=max(.0037,u)
  R=RADIUS*1000*u
  bottom=R*(1.10+.221*stretch)
  top=(2.558+(1.321*RADIUS*1000-2.558)*stretch)*u
  h=height+top
  # Squared radius is a polynomial in axial distance, fitted to conserve
  # discharged volume as the waist narrows. Its derivative vanishes at both
  # ends. It approaches a free ellipsoid as the liquid pinches off.
  k=3.31+91.*exp(phase/.00253)
  coverage=2/3-2/((k+1)*(k+3))
  a=sqrt(max(.00012,(4*R**3/3.-top*(1-coverage)*rt**2)/(2*bottom/3.+coverage*top)))
 else:
  elapsed=min(phase,FALL+.009)
  h=(H0+.5*GRAVITY*elapsed*elapsed)*1000
  ell=1.+.321*exp(-elapsed*24)*cos(elapsed*135)
  a=1000*RADIUS/sqrt(ell)
  top=bottom=1000*RADIUS*ell
  rt=CAP;k=1024
 out=[]
 for j in range(-LAT,LAT+1):
  v=sin(j*pi/(2*LAT))
  z=(bottom if v<0 else top)*v-h
  b=max(min(.012,a*.17),a*sqrt(max(0,1-v*v))) if v<0 else sqrt(rt**2+(a*a-rt*rt)*(1.-v*v)*(1.-v**k))
  out.extend((.001*x*b,.001*y*b,.001*z) for x,y in ring(ND))
 return out
@lru_cache(None)
def contact_line():
 # Pinning is broader along the unbroken rolled lip. Follow the bent sheet
 # in both directions and wind around the two flanks. Top ring enters metal.
 src=transverse_section()
 outer=[]
 for i in range(1,8):
  x,z=src[i];dx,dz=np.subtract(src[i+1],src[i-1])
  k=.00215/sqrt(dx*dx+dz*dz)
  outer.append(((x+k*dz)*1000,(z-k*dx)*1000))
 xs,zs=zip(*outer)
 pts=[]
 for x,y in ring(ND):
  theta=atan2(y,x)
  W=1.+.039*cos(3*theta+.62)+.019*sin(7*theta)+.016*cos(12*theta+.372)
  v=y*(8.54+1.08*y)*W
  u=-.16+x*(3.654+.32*x)*W
  b,c=bow(v*.001,0.)
  w=np.interp(u,xs,zs)+1000*c
  pts.append((x,y,u+1000*b,v,w))
 return pts
def neckprofile(t):
 # Independent of any camera, with a short recoil before recharging.
 p=next((t-(a-FALL) for a in TIMES if t<=a-FALL+.234),-START)
 if p < -START:p=-START
 u,stretch,h,rt=attachment(p)
 # A settled collar exists between consecutive drops and throughout the gap.
 out=[]
 for j in range(22):
  v=j/21.
  q=1-v
  # The liquid meets the pendant surface with a vertical tangent. At the
  # outside it turns up the steel. The last strip sinks into the return.
  a=q**4;b=4*v*q**3;c=6*v*v*q*q;d=4*v**3*q;e=v**4
  for x,y,U,V,W in contact_line():
   xx,yy=x*rt,y*rt
   # A slightly wider and shallower shoulder along the rail than across it.
   lo=.136+.038*y*y
   frac=c*lo+d*.756+e
   X=xx+(U-xx)*frac;Y=yy+(V-yy)*frac
   z=-a*h-b*(h-.439*(h-2.68))-c*(2.780-.118*u)+d*(-2.9+.49*(W+2.15))+e*(W+.273)
   out.append((X*.001,Y*.001,z*.001))
 # Bury a planar cap wholly within the steel so it cannot shade across a
 # non-planar join. On the return the water phase meets the steel first.
 out.extend((x*.582,y*.677,-.000225) for x,y,z in out[-ND:])
 return out
def build_keys(label,fn,keys,collar=False):
 # Matching boundary vertices. No glass in the cut between adjacent pieces
 # of liquid, no secondary refraction or duplicate specular lobe there.
 a=Shape(label);base=fn(keys[0]);n=ND
 a.loft([base[j:j+n] for j in range(0,len(base),n)],'droplet')
 a.ids[-2 if collar else -1]=a.slot(feather())
 o=a.finish(ORIGIN);o.shape_key_add(name='Basis',from_mix=False)
 for j in range(1,len(keys)):
  t=keys[j]
  block=write_key(o,f'接触 {j:03d}',fn(t))
  for v,q in [(keys[j-1],0.),(t,1.)]+([(keys[j+1],0.)] if j<len(keys)-1 else []):
   block.value=q;block.keyframe_insert(data_path='value',frame=1+v*24)
 linear(o.data.shape_keys)
 return o
def animated_mass():
 neck=[];drops=[]
 for i,moment in enumerate(TIMES):
  s=moment-FALL
  series=list(np.linspace(s-START,s-START+.072,10))+list(np.linspace(s-START+.081,s-.184,36))+list(np.linspace(s-.168,s-.040,14))+list(np.linspace(s-.037,s-.004,16))+[s-.002,s-.001,s]
  neck.extend(series+[s+dt for dt in (.001,.002,.003,.005,.007,.010,.013,.017,.022,.030,.045,.060,.092,.124,.2)])
  series+=list(np.arange(s+.001,moment,1/288))+[moment,moment+.002,moment+.004,moment+.009]
  drops.append(build_keys('水滴 '+str(i),lambda t:massprofile(t,s),series))
 build_keys('水切り・濡れ膜',neckprofile,sorted(set(neck)),True)
 return drops
def well_grid():
 z=np.load(SET/'inlet_height.npy')[::-1].astype('f4')
 x,y=np.meshgrid(np.linspace(-.80,.80,z.shape[1]),np.linspace(-.48,.48,z.shape[0]))
 # Ease into the paver before the plinth, through a laid metal repair on this side.
 fade=np.clip((.177-y)/.048,0,1.)
 edge=np.minimum(np.clip((.792-abs(x))/.052,.0,1.),np.clip((y+.474)/.099,.0,1.))
 z=-.01868+edge*fade*(z+.01868)
 # The water should sink naturally below the lip at the northern limit too.
 z+=.0099*np.exp(-((y-.195)/.046)**2)*edge
 return np.stack([x,y,z],axis=2).astype('f4')
def bed(grid):
 a=Shape('踏切・窪みの舗装')
 # The abutment capping begins at y=.166 relative to centre. Strip inside the cap
 # is retained under concrete. The former paint line ends in a straight joint.
 surf=grid[:226,:,:]
 a.patch(surf,coat(True),textured=True)
 # Preserve the original surveyed UV mapping on the cropped loaded rows.
 for k in a.uv:a.uv[k]=[(x,y*225/(len(grid)-1)) for x,y in a.uv[k]]
 a.finish((*ORIGIN[:2],0))
def ground_at(grid,x,y):
 iy=(y+.48)/.96*304;ix=(x+.8)/1.6*504
 i=min(303,int(iy));j=min(503,int(ix))
 z=grid[:,:,2]
 return float((1.-iy+i)*((1.-ix+j)*z[i,j]+(ix-j)*z[i,j+1])+(iy-i)*((1.-ix+j)*z[i+1,j]+(ix-j)*z[i+1,j+1]))
def surface(grid):
 a=Shape('水鏡・毛細重力波')
 cache=np.load(SET/'ripples.npz')
 r=cache['r'];t=cache['t'];elevation=cache['shape']
 n=121;theta=np.arange(n)[::-1]*T/n
 x=r[:,None]*np.cos(theta);y=r[:,None]*np.sin(theta)
 # Transition to a buried elliptical skirt and clamp at the concrete foundation.
 fade=np.clip((r[:,None]-.208)/.312,0,1)
 y=y*(1.-.394*fade)
 x=x*(1.-.082*fade)
 # A light draught from the south-east gives a trace of anisotropy.
 x*=(1+.0049*np.sin(theta*3+.624)*np.clip((r[:,None]-.005)*17,0,1))
 y*=1.003
 dirt=np.zeros_like(x)
 for ix in range(len(r)):
  for j in range(n):dirt[ix,j]=ground_at(grid,x[ix,j],y[ix,j])-WATER
 fringe=np.exp(-((dirt-.00003)/.00125)**2)*np.clip((r[:,None]-.107)*29.,0,1)
 ht=fringe*.00035+.0000098*np.sin(x*147+y*194)*np.sin(x*127-y*45)*np.clip(r[:,None]*17.,0,1)
 av=np.stack([x,y,ht],axis=2)
 # A sealed glass surface with a separate base under the displaced aggregate.
 bottom=av[-1].copy();bottom[:,2]=-.037
 a.loft(list(av)+[bottom],'droplet',s=True)
 o=a.finish((*ORIGIN[:2],WATER))
 o.shape_key_add(name='Basis',from_mix=False)
 rim=np.sin(11*theta+1.12)+np.sin(18*theta+1.469)*.48+np.sin(3*theta-.17)*.651
 for i,delta in enumerate(elevation[1:-1],1):
  if max(abs(delta))<.000003:continue
  frame=av.copy()
  crown=np.exp(-((r-.00429-t[i]*.289)/(.00149+.047*t[i]))**2)*exp(-((t[i]-.015)/.014)**2)
  wave=delta[:,None]+.000996*rim*crown[:,None]
  frame[:,:,2]+=wave*(1.-.695*fringe)
  block=write_key(o,f'波紋 {i:03d}',np.vstack((frame,bottom[None,:,:])))
  for j,moment in enumerate(TIMES):
   for a,b in [(-1,0),(0,1 if j in [0,2] else .928),(1,0)]:
    block.value=b;block.keyframe_insert(data_path='value',frame=1+(moment+t[i+a])*24)
 linear(o.data.shape_keys)
 return o
def spray():
 R=random.Random(183)
 for i,moment in enumerate(TIMES):
  for j in range(13):
   a=Shape('しぶき %d/%02d'%(i+1,j))
   q=R.uniform(.000214,.000849)
   v=R.uniform(.276,.491) if j else .548
   start=moment+R.uniform(.008,.024) if j else moment+.051
   z=.0024 if j else .00931
   d=R.uniform(.101,.329) if j else .0116
   offset=.0072 if j else .0
   theta=T*R.random()
   a.ball(Z,(q,q,q*1.19),'droplet',10,6)
   o=a.finish()
   def flying(t):
    u=t-start
    rr=offset+u*d
    return (ORIGIN[0]+rr*cos(theta),ORIGIN[1]+rr*sin(theta),WATER+z+u*(v-.5*GRAVITY*u))
   end=start+(v+sqrt(v**2+2*GRAVITY*(z+.0057)))/GRAVITY
   localkey(o,'location',np.linspace(start,end,22),flying)
   animate(o,'scale',[(1+t*24,(r,)*3) for t,r in [(start-.001,.001),(start+.001,1.),(end-.012,1.),(end,.001)]])
def litter(grid):
 # Orange and olive zelkova fragments have washed into the meniscus.
 from planting import chlorophyll,blade
 a=Shape('踏切・縁石の砂')
 R=random.Random(71625)
 colors=[chip(c,.31,.04,.142,'stone') for c in ['4b3e34','686052','5c5242','998574','433f39','332f29','a99e8a','82776b','4f4d48','433f37']]
 for j in range(1183):
  x=R.uniform(-.477,.55);y=R.uniform(-.351,.164)
  z=ground_at(grid,x,y)
  if y<.094 and R.random()<.48:continue
  if (z<WATER-.0009 and R.random()<.57) or x*x+y*y<.048**2:continue
  size=R.uniform(.00053,.00345)*(1+.81*(y>.108))*(1+.15*sin(38*x))
  h=R.uniform(.29,.77)*size
  m=R.choice(colors)
  n=R.choice([5,6,7,7])
  levels=[]
  for k,r,dm in [(-.67,.73,.0),(0,.95,.319),(.58,.733,-.25),(.99,.375,.185)]:
   row=[]
   for i in range(n):
    r1=r*size*R.uniform(.84,1.141);theta=i*T/n+dm
    row.append((x+r1*cos(theta),y+r1*sin(theta)*.775,z+h*(k+R.uniform(-.096,.096))))
   levels.append(row)
  a.loft(levels,m,s=False)
 a.finish((*ORIGIN[:2],0))
 a=Shape('流れ葉・葉脈')
 for j,(x,y,ang,L,w,c) in enumerate([(-.12,.076,2.63,.053,.022,10),(.198,-.142,1.023,.043,.014,13),(.108,-.073,-.489,.025,.0109,9),(-.18,-.109,2.819,.014,.0071,13),(-.016,.141,.42,.062,.024,11),(.291,-.213,-.34,.044,.018,8),(.314,-.013,.184,.019,.011,13)]):
  d=V((cos(ang),sin(ang),0));e=V((-sin(ang),cos(ang),0));p=V((x,y,0));n=16
  rows=[];spine=[]
  z0=max(WATER+.00017,ground_at(grid,x,y)+.00023)
  for k in range(n+1):
   t=k/n;q=(sin(t*pi)**.685+.002)*w*(.953+.094*cos(k*pi))
   mid=p+d*(L*t)+e*(.044*L*sin(pi*t))
   row=[]
   for side in (-1,-.41,0,.41,1):
    vx,vy,_=mid+.5*q*side*e
    z=max(z0-.00018*t,ground_at(grid,vx,vy)+.00023)
    z+=.0024*sin(pi*t)*(1.-abs(side))+.00056*sin(6*t+j)*side+.0016*max(0,2*t-1)**3
    row.append((vx,vy,z))
   rows.append(row);spine.append(row[2])
  a.patch(rows,chlorophyll(c,True),inv=True)
  a.pipe([V(spine[0])-d*(L*.141)]+spine,.00024,'蔓',5)
  for i in range(3,14,2):
   for k in (0,4):a.pipe([rows[i][2],rows[i+1][1 if not k else 3],rows[i+2][k]],.000063,'苔',4)
 # Grass has escaped from one actual joint in the curb.
 for x,y in [(.268,.155),(-.133,.157),(-.173,.161)]:
  for j in range(12):
   blade(a,x+R.uniform(-.008,.008),y,-.008,R.uniform(3.34,6.13),R.uniform(1.13,2.11),R.uniform(.018,.063),R.uniform(.0013,.0043),R.uniform(.17,1.268),chlorophyll(R.choice([1,2,4,8,10,15]),True),6)
 a.finish((*ORIGIN[:2],0))
def guard():
 with group('雨上がり・防護柵'):
  rail_furniture()
  skin()
  drops=animated_mass()
 with group('雨上がり・水溜まり'):
  grid=well_grid()
  bed(grid);litter(grid)
  pool=surface(grid)
  spray()
 return drops,pool

