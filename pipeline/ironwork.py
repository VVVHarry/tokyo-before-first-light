"""Steelwork, downpipes and weather screens shared by the exterior locations.
Sections are formed in three dimensions. A coordinate transform orients the fabrication."""
from form import *
from finishes import *
palette.update({
 '波板':('a5a397',.464,.398,.0,'zinc'),
 '溝':('6e7067',.473,.553,.0,'zinc'),
 'コラム':('9b9d8c',.421,.316,.07,'paint'),
 '亜鉛':('a09f96',.48,.582,0.,'zinc'),
 '欄干':('c9c6b5',.357,.068,.1,'paint'),
 '硬質管':('aaa99d',.399,.04,.024,'abs'),
 '束石':('8e8e87',.583,.039,.0,'stone'),
 'リブ':('5b6765',.415,.304,.0,'paint'),
 '錆青':('386563',.471,.327,.0,'paint'),
 '欅':('534534',.617,.087,.0,'dark'),
 '薄汚':('766758',.608,.147,.0,'cast')
})
def section(w,h,t=.008,kind='H'):
 u,v=w*.5,h*.5
 if kind=='H':
  return [(-u,-v),(u,-v),(u,-v+t),(t/2,-v+t),(t/2,v-t),(u,v-t),(u,v),(-u,v),(-u,v-t),(-t/2,v-t),(-t/2,-v+t),(-u,-v+t)]
 if kind=='C':return [(-u,-v),(u,-v),(u,-v+t),(-u+t,-v+t),(-u+t,v-t),(u,v-t),(u,v),(-u,v)]
 if kind=='L':return [(-u,-v),(u,-v),(u,-v+t),(-u+t,-v+t),(-u+t,v),(-u,v)]
 if kind=='T':return [(-u,v),(u,v),(u,v-t),(t/2,v-t),(t/2,-v),(-t/2,-v),(-t/2,v-t),(-u,v-t)]
 raise ValueError(kind)
def girder(b,p,q,wh,m,t=.008,section_type='H',up=(0,0,1),twist=0):
 # Local width, depth, then length. Local depth points up unless vertical.
 a,d=V(p),V(q);u=d-a
 n=u.normalized();x=V(up).cross(n)
 if x.length<.0001:x=V((1,0,0))
 x.normalize();y=n.cross(x)
 R=Matrix((x,y,n)).transposed()
 if twist:R=R@matrot(twist)
 b.profile(.5*(a+d),section(*wh,t,section_type),u.length,m,'z',rot=R)
def studs(b,p,cols,rows,step,r=.013,m='bolt',normal='x'):
 ax=normal[-1];s=-1 if normal[0]=='-' else 1
 u,v,z=axis(p,ax)
 for i in range(cols):
  for j in range(rows):
   a=u+(i-.5*(cols-1))*step[0];t=v+(j-.5*(rows-1))*step[1]
   b.cyl(unaxis(a,t,z+s*r*.183,ax),1.338*r,r*.426,m,ax,12)
   b.cyl(unaxis(a,t,z+s*r*.662,ax),r,.943*r,m,ax,6,s=False)
def brace(b,p,q,w,m='溝',thick=.008):
 b.beam(p,q,(w,thick),m)
def corrugated(b,p,across,length,mat='波板',wave=.126,h=.026,u='y',R=None):
 # Extruded alternating flats and flanks. Thickness rather than a two-sided plane.
 n=max(2,round(across/wave));dx=across/n
 top=[]
 for j in range(n):
  x=j*dx-across/2
  top.extend([(x,-h*.51),(x+.17*dx,-h*.51),(x+.37*dx,h*.49),(x+.633*dx,h*.49),(x+.833*dx,-h*.51)])
 top.append((.5*across,-h*.51))
 # Split into lengths so caps remain stable even at grazing angles.
 for j in range(0,len(top)-1,60):
  pts=top[j:j+61];outline=pts+[(x,z-.0023) for x,z in pts[::-1]]
  b.profile(p,outline,length,mat,u,rot=R)
def eaves(b,p,q,r=.072,m='樋'):
 # Open rolled zinc gutter, with real depth, clips, lip and end covers.
 u,v=V(p),V(q);n=(v-u).normalized();xx=V((0,0,1)).cross(n).normalized();yy=n.cross(xx)
 A=Matrix((xx,yy,n)).transposed()
 shape=[(-r,.19*r)]+[(r*cos(pi+pi*i/12),r*sin(pi+pi*i/12)) for i in range(13)]+[(r,.35*r)]
 shape2=[(x*.941,z*.955+.0017) for x,z in shape]
 b.profile((u+v)*.5,shape+shape2[::-1],(v-u).length,m,'z',rot=A)
 for a in [u,v]:
  b.profile(a,shape,.005,m,'z',rot=A)
 for i in [0,-1]:
  x,z=shape[i];t=x*xx+z*yy
  b.rod(u+t,v+t,.0047,'alu',9)
 for f in np.linspace(.01,.99,max(2,ceil((v-u).length/.796))):
  O=u+float(f)*(v-u)
  b.pipe([O+xx*x*1.032+yy*z*1.032 for x,z in shape],.0048,'亜鉛',6)
def down(b,path,r=.052,mat='硬質管',head=True):
 b.pipe(path,r,mat,12,.115)
 if head:
  h=V(path[0]);b.cyl(tuple(h),r*1.101,r*1.16,'gi','z',14,r*1.928)
 for p,q in zip(path,path[1:]):
  d=V(q)-V(p);l=d.length;n=d.normalized()
  if l<.38:continue
  for s in ([.148,l-.148] if l>.57 else [l*.5]):
   u=V(p)+float(s)*n;b.rod(u-n*.026,u+n*.026,r+.006,mat,12)
   b.rod(u+n*.018,u+n*.027,r+.008,'gi',12)
  if l>2:
   for s in np.arange(.694,l-.345,1.311):
    u=V(p)+float(s)*n;b.rod(u,u+n*.039,r+.005,'satin',12)
    b.box(u+V((0,.0,.02)),(r*2.19,r*.351,.035),'gi',.003)
def tubes(b,path,r=.019,count=4,offset=(.058,0,0),mat='cable',end=True):
 for j in range(count):
  pts=[V(o)+j*V(offset) for o in path]
  b.pipe(pts,r,mat,8,.121)
  if end:
   for o,p in ((pts[0],pts[1]),(pts[-1],pts[-2])):
    n=(p-o).normalized()
    b.rod(o,o+n*.079,r*1.403,'mild',9)
def spec_fence(a,b,x,y,z,L,h,f=1,gap=1.946,m='欄干',fill='rod'):
 # Main axis Y. Resting on z. Return panels for roofs, edge fences and stair wells.
 n=ceil(abs(L)/gap);step=L/n
 for j in range(n+1):
  v=y+step*j
  a.box((x,v,z+.051),(.143,.142,.103),'束石',.009)
  a.box((x,v,z+.11),(.131,.129,.019),'weld',.002)
  a.box((x,v,z+.5*(h+.121)),(.057,.056,h-.083),m,.003)
  a.box((x,v,z+h+.023),(.069,.066,.018),m,.003)
  if b:
   studs(b,(x,v,z+.123),2,2,(.092,.089),.009,'bolt','z')
  if j==n:break
  u=v+step
  for dh in [h-.055,.189]:a.box((x,(v+u)*.5,z+dh),(.045,abs(step)-.053,.033),m,.0027)
  if fill=='rod':
   count=round(abs(step)/.117)
   for t in range(1,count):
    a.box((x,v+step*t/count,z+(h+.137)*.5),(.017,.016,h-.237),m)
  elif fill=='wire':
   for q in range(1,6):
    a.rod((x,v,z+.177+(h-.24)*q/6),(x,u,z+.177+(h-.24)*q/6),.005,'wire',5)
  elif fill=='chain':
   # square diagonal mesh clipped at each panel so the lattice does not drift into the next bay
   top=h-.066;low=.192
   for d in [-1,1]:
    for start in np.arange(low-abs(step)+.008,top,.098):
     lo=max(.0,low-start);hi=min(abs(step),top-start)
     if hi-lo<.011:continue
     t0=v if d>0 else u;sign=d*(1 if step>0 else -1)
     a.rod((x+d*.002,t0+lo*sign,z+start+lo),(x+d*.002,t0+hi*sign,z+start+hi),.0028,m,4)
def hanger_wire(b,p,q,low,r=.012,m='wire',N=11,bow=0):
 # Short messenger cable with parabolic sag matched at its two ties.
 u,v=V(p),V(q);x=(v-u).cross(V((0,0,1))).normalized()
 b.pipe([u+(v-u)*(i/N)+(x*bow-V((0,0,low)))*(4*i*(N-i)/N**2) for i in range(N+1)],r,m,6)
def shutters(b,p,w,h,tint='station',f=-1,d=.031,step=.067,ends=True):
 x,y,z=p;X=lambda q:x+q*f
 n=round(h/step);span=h/n
 b.box((x,y,z+h/2),(d,w,h),'mild')
 for j in range(n):
  q=z+(j+.5)*span
  # Slat, overlapping heel and the weather line are at different depths.
  b.box((X(d*.5),y,q),(d*.55,w-.014,span-.003),tint,.0026)
  b.box((X(d*.847),y,q-span*.336),(.007,w-.018,.01),tint,.0018)
 for g in [-1,1]:
  b.box((x,y+g*w*.5,z+.5*h),(.104,.068,h+.038),'mild',.006)
  b.box((X(.058),y+g*w*.5,z+.5*h),(.026,.081,h+.027),tint,.004)
 if ends:
  b.box((x,y,z+h+.079),(.233,w+.132,.201),tint,.013)
  b.box((X(.031),y,z+.011),(.072,w-.083,.027),'rubber',.004)
  b.box((X(.052),y,z+.078),(.039,w-.079,.101),tint,.007)
  b.cyl((X(.078),y,z+.077),.024,.021,'polish','x',14)
  b.box((X(.089),y,z+.079),(.007,.003,.023),'black')
  for u in [-.311,.311]:b.slab((X(.071),y+u*w,z+.138),(.138,.044),.02,.017,'weld','x')
def electrical(b,p,whd,mat='greybox',f=-1,inkfile=None):
 x,y,z=p;w,h,d=whd
 X=lambda a:x+f*a
 b.box(p,(d,w,h),mat,.016)
 b.box((X(.5*d),y,z),(.016,w-.027,h-.023),'gasket',.007)
 b.box((X(.5*d+.01),y,z),(.018,w-.038,h-.036),mat,.006)
 b.box((X(.5*d+.019),y+w*.323,z-h*.137),(.027,.041,.136),'mild',.004)
 b.box((X(.5*d+.032),y+w*.323,z-h*.136),(.019,.022,.092),'polish',.0024)
 for g in (-1,1):
  b.box((X(.5*d+.024),y-w*.467,z+h*.31*g),(.021,.018,.169*h),'satin',.003)
  for s in (-1,1):b.cyl((X(.5*d+.023),y+s*w*.391,z+.436*h*g),.006,.006,'bolt','x',6)
 if inkfile:b.plate((X(.5*d+.021),y,z+h*.21),(w*.668,min(.131,h*.269)),ink(inkfile),'-x' if f<0 else 'x')
 b.box((X(.013),y,z+h*.5),(d+.082,w+.075,.037),mat,.006,r=(0,.055*f,0))
 for i in range(int(h/.144)):
  b.box((X(.5*d+.027),y,z-h*.43+i*.021),(.012,w*.587,.009),'mild',r=(0,.211*f,0))

