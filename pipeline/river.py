"""Surface and subsurface construction. Two different wind fetches, both just after rain.

The long waves are real, displaced geometry. Sine/cosine pairs are spatial fields for
successive bands, not identical copies of a noise map. Time propagation follows the
finite-depth dispersion of gravity waves. The short waves are directional capillary fields.
"""
from form import *
from finishes import *
from canopy import breezes
import math
WINDOWS={'S':[(63,73.5),(195.5,203.9)],'R':[(147.,156.9),(183.6,196.3)]}
def shift(g,uv,name,width,vx,vy,scale,x,y):
 q=g.node('VectorMath',x-343,y,'位相 '+name);q.operation='ADD'
 link(g.tree,g.scale(uv,1./width,x-658,y-35),q,0)
 r=q.inputs[1]
 for time in (-1.,215.):
  r.default_value=(-vx*time/width,-vy*time/width,.0)
  r.keyframe_insert(data_path='default_value',frame=1+time*24)
 im=g.image(root/'assets'/'set'/(name+'.png'),q.outputs[0],True,False,x=x-170,y=y)
 return g.math('MULTIPLY',im.outputs[0],scale*8.7,x+172,y)
def water(k):
 urban=k=='R';name='神田川' if urban else '隅田川'
 g=Graph(name+' 水面・屈折','193231')
 uv=g.uv()
 env=shift(g,uv,'sasame',13.471,.201,-.487,.000394 if urban else .000818,-1510,462)
 env2=shift(g,uv,'shigure',7.286,.309,-.178,.000116 if urban else .000228,-1530,75)
 env3=shift(g,uv,'uneri',31.671,.49,-1.019,.001469 if urban else .00318,-1520,-334)
 env4=shift(g,uv,'kaeshi',18.37,.478,.583,.000632 if urban else .00137,-1512,-709)
 small=addval(g,env,env2,-1063,425)
 large=addval(g,env3,env4,-1063,-329)
 gsum=addval(g,small,large,-734,178)
 # Irregular gust footprints calm in the shelter of the abutments. Their scale is metres.
 m=g.node('VectorMath',-1829,-1024,'水面を渡る風');m.operation='ADD'
 link(g.tree,uv,m,0)
 for t in [-2.,216.]:
  m.inputs[1].default_value=(-t*.73,t*1.326,.0)
  m.inputs[1].keyframe_insert(data_path='default_value',frame=t*24+1)
 breeze=g.noise(m.outputs[0],.085 if urban else .042,2.37,.61,-1373,-1034,'凪')
 exposure=ramp(g,breeze,.263,.779,.366,1.12,-813,-863)
 phase=prod(g,gsum,exposure,-625,-151)
 norm=g.bump(phase,.953,1.,-381,11)
 glass=g.node('BsdfGlass',27,87,'air → water')
 g.put(glass,Color=rgb('fbfefe'),Roughness=.0121 if urban else .0186,IOR=1.333,Normal=norm)
 tr=g.node('BsdfTransparent',-8,448)
 g.put(tr,Color=(.82,.873,.841,1))
 lightpath=g.node('LightPath',-609,649)
 m=g.node('MixShader',346,234)
 for j,h in enumerate([lightpath.outputs['Is Shadow Ray'],glass.outputs[0],tr.outputs[0]]):link(g.tree,h,m,j)
 g.use(m)
 absorption=g.node('VolumeAbsorption',213,-228,'川底への減衰')
 g.put(absorption,Color=(.583,.777,.703,1) if urban else (.526,.78,.742,1),Density=1.348 if urban else 1.009)
 link(g.tree,absorption.outputs[0],g.out,'Volume')
 linear(g.tree)
 return g.m
def interval(xa,xb,step,lo,hi,n):
 xs=np.linspace(xa,xb,ceil((xb-xa)/step)+1)
 left=np.geomspace(step,xa-lo,n)[::-1]
 right=np.geomspace(step,hi-xb,n)
 return np.concatenate([xa-left,xs,xb+right])
def basin(k):
 # Close the whole mesh to give a stable medium at grazing angles. No coplanar secondary reflecting sheet.
 city=k=='R'
 if city:
  xs=interval(-33.8,-9.06,.161,-43.,5.,13)
  ys=interval(-8.168,94.7,.166,-261.,563.,41)
  level=-9.015;depth=3.68
 else:
  xs=interval(-85.4,86.224,.443,-104.,115.,16)
  ys=interval(-141.128,56.716,.452,-694.,1113.,37)
  level=0.;depth=6.4
 x,y=np.meshgrid(xs,ys);size=x.size
 v=np.column_stack([x.ravel(),y.ravel(),np.zeros(size)]).astype('f4')
 ny,nx=x.shape
 # Counter-clockwise perimeter, consistent +Z normal on the top and -Z on the bed.
 i=np.arange(size,dtype=np.int32).reshape(ny,nx)
 perimeter=np.concatenate((i[0,:-1],i[:-1,-1],i[-1,:0:-1],i[:0:-1,0]))
 base=v[perimeter].copy();base[:,2]=-depth
 bottom=np.arange(len(perimeter),dtype=np.int32)+size
 allv=np.concatenate([v,base],axis=0)
 faces=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
 sides=np.column_stack([perimeter,bottom,np.roll(bottom,-1),np.roll(perimeter,-1)])
 mesh=bpy.data.meshes.new('神田川 波浪' if city else '隅田川 波浪')
 mesh.from_pydata(allv.tolist(),[],faces.tolist()+sides.tolist()+[bottom[::-1].tolist()],shade_flat=False)
 flags=np.zeros(len(mesh.polygons),dtype=bool);flags[:len(faces)]=True;mesh.polygons.foreach_set('use_smooth',flags)
 mesh.materials.append(water(k));mesh.update()
 ob=obj('水域 '+k,mesh,p=(0.,0.,level))
 ob.shape_key_add(name='平水位',from_mix=False)
 shaft=V((.494,-.871,0))
 rng=np.random.default_rng(13374 if city else 3917)
 bands=([.954,1.123,1.396,1.784,2.09,2.623,3.67,5.27,8.26] if city else [2.454,2.953,3.77,4.397,5.28,6.731,8.476,11.783,15.931,24.771,32.473])
 amps=([.0018,.00186,.0022,.0028,.0032,.0037,.0024,.00169,.0009] if city else [.00631,.0083,.0087,.0121,.0146,.0132,.0167,.0149,.0098,.0081,.00535])
 mask=np.ones(size,'f4')
 if city:
  mask*=.63+.37*np.clip(np.abs(-v[:,0]+v[:,1]-41.)/16,.0,1.)
  mask*=1.-.29*np.clip(np.abs(v[:,0]+21.)/11.,.0,1.)**3
 else:
  mask*=.537+.463*np.clip((np.abs(v[:,1])-2.)/25.,0.,1.)
  mask*=1.-.47*np.clip((np.abs(v[:,0])-63.)/24.,.0,1.)
  for side in (-1,1):
   mask*=1.+.21*np.exp(-np.square((v[:,0]-side*46.)/9.)-np.square(v[:,1]/29.))
 mask=np.clip(mask,.071,1.24)
 for j,(length,a) in enumerate(zip(bands,amps)):
  count=9
  wave=T/length
  # All components in one band share omega. Interference at different headings breaks the crest.
  theta=rng.normal(-1.042,.483,count);theta[4:7]+=(1.33 if j%3 else -2.62)
  zeta=rng.uniform(0,T,count)
  weights=rng.uniform(.28,1.197,count);weights[4:7]*=.644
  weights/=np.linalg.norm(weights)
  omega=sqrt(9.80665*wave*math.tanh(wave*depth))
  motion=[]
  for e in [0,1]:
   field=np.zeros((size,3),'f4')
   for u,q,w in zip(theta,zeta,weights):
    phase=wave*(v[:,0]*float(cos(u))+v[:,1]*float(sin(u)))+float(q)-.5*pi*e
    field[:,2]+=float(w)*np.cos(phase)
    f=-.486*float(w)*np.sin(phase)
    field[:,0]+=float(cos(u))*f
    field[:,1]+=float(sin(u))*f
   delta=field*(a*mask[:,None])
   key=ob.shape_key_add(name=f'λ {length:.2f} m '+('正弦' if e else '余弦'),from_mix=False)
   key.slider_min=-1.;key.slider_max=1.
   data=allv.copy();data[:size]+=delta
   key.data.foreach_set('co',data.ravel())
   for start,end in WINDOWS[k]:
    for tm in np.arange(start-.42,end+.44,1/12):
     key.value=(cos(omega*tm) if not e else sin(omega*tm))*(.906+.062*breezes(tm-.752-.17*j))
     key.keyframe_insert(data_path='value',frame=1+float(tm)*24)
 linear(ob.data.shape_keys)
 # Non-opaque bottom receives the small transmitted portion of the skylight; hydrodynamic surface above it.
 b=Shape('河床の泥砂')
 b.box(((xs[0]+xs[-1])*.5,(ys[0]+ys[-1])*.5,level-depth+.154),(xs[-1]-xs[0]+1.,ys[-1]-ys[0]+1.,.587),chip('544d39' if city else '645844',.91,.0,.0,'stone'))
 b.finish()
 return ob

