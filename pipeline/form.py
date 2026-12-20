"""Metric parts library for Blender. Authored as solid sections and fitted profiles.
A Shape is one fabricated assembly in the Outliner. Small hardware is batched.
Local forward is +Y, YZ is the cross section on an x-normal wall. Z up.
"""
import bpy, mathutils, math, random
from mathutils import Vector,Matrix,Euler
from math import pi,sin,cos,sqrt,radians,atan2,acos,exp,ceil,floor
from pathlib import Path
from functools import lru_cache
from array import array
from contextlib import contextmanager
import numpy as np
root=Path(__file__).resolve().parents[1]
Z=(0,0,0);T=2*pi
V=Vector
def world():return bpy.context.scene
def target():return _groups[-1] if _groups else world().collection
_groups=[]
def collection(name,link=True):
 q=bpy.data.collections.new(name)
 if link:target().children.link(q)
 return q
@contextmanager
def group(name,link=True):
 c=collection(name,link) if isinstance(name,str) else name
 _groups.append(c)
 try:yield c
 finally:_groups.pop()
def obj(name,data=None,p=Z,r=Z,parent=None,c=None):
 q=bpy.data.objects.new(name,data)
 (c or target()).objects.link(q)
 if parent is not None:q.parent=parent
 q.location=p
 if isinstance(r,(int,float)):q.rotation_euler.z=r
 elif isinstance(r,mathutils.Quaternion):q.rotation_euler=r.to_euler()
 else:q.rotation_euler=r
 if data is None:q.empty_display_size=.18
 return q
def inst(name,c,p=Z,r=Z,parent=None,scale=None):
 q=obj(name,None,p,r,parent)
 q.instance_type='COLLECTION';q.instance_collection=c
 if scale is not None:q.scale=scale
 return q
def light(name,p,w,dims,color=(1,1,1),aim=(0,0,-1),parent=None,spread=160,kind='AREA'):
 d=bpy.data.lights.new(name,kind);d.energy=w;d.color=color
 if kind=='AREA':
  d.shape='RECTANGLE';d.size,d.size_y=dims;d.spread=radians(spread)
 elif kind=='SUN':d.angle=radians(dims)
 else:d.shadow_soft_size=float(dims)
 q=obj(name,d,p,V(aim).to_track_quat('-Z','Y'),parent)
 return q
def axis(p,a='z'):
 x,y,z=p
 if a=='x':return (y,z,x)
 if a=='y':return (x,z,y)
 return p
def unaxis(u,v,t,a):
 return (t,u,v) if a=='x' else ((u,t,v) if a=='y' else (u,v,t))
def crossmat(a):
 return Matrix(((0,0,1),(1,0,0),(0,1,0))) if a=='x' else Matrix(((1,0,0),(0,0,1),(0,1,0))) if a=='y' else Matrix.Identity(3)
def transverse(a,ang):
 return Matrix.Rotation(ang,3,a.upper())
def matrot(r):
 if r is None:return None
 if isinstance(r,Matrix):return r
 if isinstance(r,(float,int)):return Matrix.Rotation(r,3,'Z')
 return Euler(r).to_matrix()
def unit(p):return V(p).normalized()
def lerp(p,q,x):return tuple(a+(b-a)*x for a,b in zip(p,q))
@lru_cache(maxsize=1000)
def rr(w,h,r=0,n=4):
 assert w>0 and h>0,(w,h)
 if r<=0:return ((.5*w,-.5*h),(.5*w,.5*h),(-.5*w,.5*h),(-.5*w,-.5*h))
 r=min(.49996*w,.49996*h,r)
 x=.5*w-r;y=.5*h-r
 o=[]
 for k,(s,t) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
  for i in range(n+1):
   a=pi*.5*(k+i/n)
   o.append((s*x+r*cos(a),t*y+r*sin(a)))
 return tuple(o)
def path_round(path,r=.04,n=4,closed=False):
 path=[V(p) for p in path];out=[]
 for i,c in enumerate(path):
  if not closed and i in (0,len(path)-1):out.append(c);continue
  a=path[i-1]-c;b=path[(i+1)%len(path)]-c
  rd=min(a.length*.49,b.length*.49,r)
  u=c+a.normalized()*rd;v=c+b.normalized()*rd
  for j in range(n+1):
   t=j/n;out.append((1-t)**2*u+2*(1-t)*t*c+t*t*v)
 return out
def shift2(profile,dx,dy):return [(u+dx,v+dy) for u,v in profile]
def spin2(profile,r):return [(u*cos(r)-v*sin(r),u*sin(r)+v*cos(r)) for u,v in profile]
def scale2(profile,w,h):return [(u*w,v*h) for u,v in profile]
def signed(q):return sum(q[k-1][0]*p[1]-q[k-1][1]*p[0] for k,p in enumerate(q))
def circle(r,n):return [(u*r,v*r) for u,v in ring(n)]
@lru_cache(None)
def ring(n):return tuple((cos(i*T/n),sin(i*T/n)) for i in range(n))
cube=((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1))
cube_polys=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
class Shape:
 def __init__(self,name):
  self.name=name
  self.v=[];self.f=[];self.ids=array('i');self.smooth=array('b')
  self.slots={};self.uv={};self.nloops=0;self.bev={}
 def slot(self,m):
  return self.slots.setdefault(m,len(self.slots))
 def poly(self,x,k,s=False,uv=None):
  self.f.append(x);self.ids.append(k);self.smooth.append(s)
  if uv is not None:self.uv[self.nloops]=uv
  self.nloops+=len(x)
 def face(self,vs,m,s=False,uv=None):
  j=len(self.v);self.v.extend(vs)
  self.poly(tuple(range(j,j+len(vs))),self.slot(m),s,uv)
 def box(self,p,size,m,b=0,r=None):
  x,y,z=p;w,d,h=size
  if min(size)<=0:raise ValueError((self.name,p,size,m))
  if b:
   b=min(b,min(size)*.46)
   if b>.000025:
    self.bevelbox(p,size,m,b,r);return
  j=len(self.v);k=self.slot(m)
  if r is None:self.v.extend((x+u*w*.5,y+v*d*.5,z+t*h*.5) for u,v,t in cube)
  else:
   R=matrot(r);o=V(p)
   self.v.extend(tuple(o+R@V((u*w*.5,v*d*.5,t*h*.5))) for u,v,t in cube)
  for a,c,d,e in cube_polys:self.poly((j+a,j+c,j+d,j+e),k)
 def bevelbox(self,p,size,m,b,r=None):
  # Three tangent points per corner. Geometry remains explicit and editable.
  g=len(self.v);k=self.slot(m);R=matrot(r);o=V(p)
  a,c,d=(x*.5 for x in size)
  for x,y,z in cube:
   for u,v,w in [(a,c-b,d-b),(a-b,c,d-b),(a-b,c-b,d)]:
    t=(x*u,y*v,z*w)
    self.v.append(tuple(o+R@V(t)) if R else (t[0]+p[0],t[1]+p[1],t[2]+p[2]))
  for path,f in bevel_polys:self.poly(tuple(j+g for j in path),k,f)
 def loft(self,loops,m,closed=False,caps=True,s=True,flip=False):
  n=len(loops[0]);j=len(self.v);N=len(loops)
  if n<3 or N<2:raise ValueError(self.name)
  k=self.slot(m)
  for row in loops:
   assert len(row)==n
   self.v.extend(reversed(row) if flip else row)
  for i in range(N if closed else N-1):
   a=j+i*n;b=j+((i+1)%N)*n
   for t in range(n):
    u=(t+1)%n
    self.poly((a+t,a+u,b+u,b+t),k,s)
  if caps and not closed:
   self.poly(tuple(reversed(range(j,j+n))),k)
   a=j+(N-1)*n;self.poly(tuple(range(a,a+n)),k)
 def profile(self,p,outline,depth,m,ax='y',s=False,rot=None):
  if signed(outline)<0:outline=outline[::-1]
  x0,x1,x2=axis(p,ax)
  if rot is None:loops=[[unaxis(u+x0,v+x1,c+x2,ax) for u,v in outline] for c in (-.5*depth,.5*depth)]
  else:
   R=matrot(rot)@crossmat(ax);o=V(p)
   loops=[[tuple(o+R@V((u,v,c))) for u,v in outline] for c in (-.5*depth,.5*depth)]
  self.loft(loops,m,s=s,flip=ax=='y')
 def slab(self,p,wh,depth,r,m,ax='x',n=5,rot=None):
  self.profile(p,rr(*wh,r,n),depth,m,ax,r>0,rot)
 def frame(self,p,wh,depth,r,rim,m,ax='x',n=5,rot=None):
  w,h=wh
  if r>0:r0=max(.00015,r-rim)
  else:r0=0
  self.annulus(p,rr(w,h,r,n),rr(w-rim*2,h-rim*2,r0,n),depth,m,ax,rot)
 def annulus(self,p,outer,inner,depth,m,ax='x',rot=None):
  assert len(outer)==len(inner) and signed(outer)>0 and signed(inner)>0
  x,y,z=axis(p,ax);d=depth*.5
  if rot:R=matrot(rot)@crossmat(ax);o=V(p)
  loops=[]
  for q,c in [(outer,-d),(outer,d),(inner,d),(inner,-d)]:
   if rot:loops.append([tuple(o+R@V((u,v,c))) for u,v in q])
   else:loops.append([unaxis(u+x,v+y,c+z,ax) for u,v in q])
  self.loft(loops,m,closed=True,s=False,flip=ax=='y')
 def rod(self,a,b,r,m,n=10,r2=None,caps=True,s=True):
  p=V(a);q=V(b);h=q-p
  if h.length<.000001:return
  d=h.normalized()
  X=d.orthogonal().normalized();Y=d.cross(X)
  sec=[X*x+Y*y for x,y in ring(n)]
  R=r if r2 is None else r2
  self.loft([[tuple(p+u*r) for u in sec],[tuple(q+u*R) for u in sec]],m,s=s,caps=caps)
 def cyl(self,p,r,h,m,ax='z',n=16,r2=None,s=True):
  u,v,c=axis(p,ax)
  self.rod(unaxis(u,v,c-h*.5,ax),unaxis(u,v,c+h*.5,ax),r,m,n,r2,s=s)
 def lathe(self,p,rz,m,ax='z',n=24,closed=False,s=True):
  x,y,z=axis(p,ax)
  self.loft([[unaxis(u*r+x,v*r+y,w+z,ax) for u,v in ring(n)] for r,w in rz],m,closed=closed,s=s,flip=ax=='y')
 def torus(self,p,r,tube,m,ax='z',n=24,sides=8):
  self.lathe(p,[(r+u*tube,v*tube) for u,v in ring(sides)],m,ax,n,True)
 def ball(self,p,size,m,n=16,rings=10):
  x,y,z=p
  if isinstance(size,(int,float)):u=v=w=size
  else:u,v,w=size
  self.loft([[(x+cos(a)*u*i,y+cos(a)*v*j,z+w*sin(a)) for i,j in ring(n)] for a in [pi*(.499-.998*k/rings) for k in range(rings,-1,-1)]],m)
 def beam(self,a,b,wh,m,bev=0,up='Y'):
  p,q=V(a),V(b);h=q-p
  if h.length<.000001:return
  self.box((p+q)*.5,(*wh,h.length),m,bev,h.to_track_quat('Z',up).to_matrix())
 def pipe(self,path,r,m,n=8,corner=0,closed=False,steps=4):
  if corner:pts=path_round(path,corner,steps,closed)
  else:pts=[V(p) for p in path]
  sections=[]
  for j,c in enumerate(pts):
   q=pts[(j+1)%len(pts)];p=pts[j-1]
   N=(q-c).normalized() if j==0 and not closed else (c-p).normalized() if j==len(pts)-1 and not closed else ((q-c).normalized()+(c-p).normalized()).normalized()
   if j==0:X=N.orthogonal().normalized();old=N
   if j:X=old.rotation_difference(N)@X
   old=N
   X=(X-N*X.dot(N)).normalized();Y=N.cross(X)
   A=r if isinstance(r,(int,float)) else r[j]
   sections.append([tuple(c+A*(u*X+v*Y)) for u,v in ring(n)])
  self.loft(sections,m,closed=closed)
 def plate(self,p,wh,m,normal='-x',rot=None,uv=(0,0,1,1)):
  # normal outward toward reader. Vertical is always +Z except a horizontal page.
  w,h=wh;ax=normal[-1];f=-1 if normal[0]=='-' else 1
  if ax=='z':A=V((1,0,0));B=V((0,f,0))
  elif ax=='x':A=V((0,f,0));B=V((0,0,1))
  else:A=V((-f,0,0));B=V((0,0,1))
  if rot:R=matrot(rot);A=R@A;B=R@B
  self.page(p,w*A,h*B,m,uv)
 def page(self,p,u,v,m,uv=(0,0,1,1)):
  a,b,c,d=uv;P=V(p);U=V(u)*.5;W=V(v)*.5
  self.face([tuple(t) for t in [P-U-W,P+U-W,P+U+W,P-U+W]],m,uv=[(a,b),(c,b),(c,d),(a,d)])
 def patch(self,grid,m,inv=False,s=True,textured=False):
  I=len(grid);J=len(grid[0]);k=self.slot(m)
  g=len(self.v)
  for row in grid:
   assert len(row)==J
   self.v.extend(row)
  for i in range(I-1):
   for j in range(J-1):
    a=g+i*J+j;f=(a,a+1,a+J+1,a+J)
    uv=None
    if textured:
     uv=[(j/(J-1),i/(I-1)),((j+1)/(J-1),i/(I-1)),((j+1)/(J-1),(i+1)/(I-1)),(j/(J-1),(i+1)/(I-1))]
     if inv:uv.reverse()
    self.poly(f[::-1] if inv else f,k,s,uv)
 def add(self,other,p=Z,r=None,size=None):
  j=len(self.v);g=self.nloops
  R=matrot(r)
  if size is not None:R=(R or Matrix.Identity(3))@Matrix.Diagonal(V(size))
  if R:
   assert R.determinant()>0
   self.v.extend(tuple(R@V(v)+V(p)) for v in other.v)
  else:
   x,y,z=p;self.v.extend((u+x,v+y,w+z) for u,v,w in other.v)
  self.f.extend(tuple(a+j for a in f) for f in other.f)
  self.smooth.extend(other.smooth)
  lut=[self.slot(m) for m in other.slots]
  self.ids.extend(lut[x] for x in other.ids)
  for key,val in other.uv.items():self.uv[key+g]=val
  self.nloops+=other.nloops
 def finish(self,p=Z,r=Z,parent=None,keep=False,c=None):
  if not self.v:return None
  from optics import resolve
  mesh=bpy.data.meshes.new(self.name)
  mesh.from_pydata(self.v,[],self.f,shade_flat=False)
  for item in self.slots:mesh.materials.append(resolve(item))
  mesh.polygons.foreach_set('material_index',self.ids)
  mesh.polygons.foreach_set('use_smooth',np.frombuffer(self.smooth,dtype=np.bool_))
  if self.uv:
   data=np.zeros((self.nloops,2),dtype='f4')
   for j,val in self.uv.items():data[j:j+len(val)]=val
   layer=mesh.uv_layers.new(name='版下',do_init=False)
   layer.data.foreach_set('uv',data.ravel())
  mesh.update()
  node=obj(self.name,mesh,p,r,parent,c)
  if not keep:self.__init__(self.name)
  return node
def bevel_topology():
 fs=[];edges={}
 for loop,i in zip(cube_polys,(2,2,1,0,1,0)):
  fs.append((tuple(v*3+i for v in loop),False))
  for a,b in zip(loop,loop[1:]+loop[:1]):
   if (b,a) in edges:
    k=edges[b,a];fs.append(((3*b+i,3*a+i,3*a+k,3*b+k),False))
   edges[a,b]=i
 for i,(x,y,z) in enumerate(cube):
  fs.append((tuple(3*i+j for j in ([0,1,2] if x*y*z>0 else [2,1,0])),True))
 return fs
bevel_polys=bevel_topology()
def clone(o,p,r=Z,name=None,parent=None):
 return obj(name or o.name,o.data,p,r,parent)
def current_action_curves(q):
 a=q.animation_data.action
 for layer in a.layers:
  for strip in layer.strips:
   for bag in strip.channelbags:
    for f in bag.fcurves:yield f
def linear(q,hold=False,key=None):
 if q.animation_data and q.animation_data.action:
  for f in current_action_curves(q):
   if key is not None and key!=f.data_path:continue
   for k in f.keyframe_points:k.interpolation='CONSTANT' if hold else 'LINEAR'
def animate(q,key,values,index=-1,hold=False):
 for f,value in values:
  if index>=0:getattr(q,key)[index]=value
  else:setattr(q,key,value)
  q.keyframe_insert(data_path=key,index=index,frame=f)
 linear(q,hold,key)
def localkey(q,key,ts,fn,ix=-1,hold=False):
 animate(q,key,((round(24*t,4)+1,fn(t)) for t in ts),ix,hold)
def wipe():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 sc=world();sc.unit_settings.system='METRIC'
 sc.unit_settings.scale_length=1
 sc.unit_settings.length_unit='METERS'
 sc.render.fps=24
