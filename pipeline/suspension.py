"""JR direct current overhead. Two parallel feeder-messengers, one trolley wire.
Distances are in metres. Retain a clear underside for the moving collector strip.
The support and the internodal span share a coordinate function at every portal.
"""
from form import *
from optics import palette
from permanent import insulator
from running_gear import wire_height
from rolling import TYPES
H=wire_height(TYPES['J'])
HEAD=H+.897
TROLLEY='硬銅トロリ'
PAIR='き電ちょう架線'
TIES='ハンガ線'
MOUNT='支持金具'
ARM='曲線引金具'
palette.update({
 TROLLEY:('4b4336',.524,.386,.008,'paint'),
 PAIR:('292d29',.572,.284,.01,'paint'),
 TIES:('49463b',.526,.362,.012,'paint'),
 MOUNT:('7c7c70',.415,.594,.025,'zinc'),
 ARM:('55594c',.51,.412,.032,'zinc')
})
def offset(j):
 return -.135 if j%2 else .135
def height(u,length):
 # Sag scales with the square of the span. The suspension level stays fixed.
 return HEAD-.000351*length*length*4*u*(1.-u)
def lower(b,x,y,length):
 # A copper-alloy clip captures the waisted part, never the running face.
 for s in (-1,1):
  b.box((x+s*.0109,y,H+.0178),(.0119,length,.021),ARM)
 b.box((x,y,H+.0305),(.033,length,.011),MOUNT)
 b.cyl((x,y,H+.023),.006,.049,'硬鋼','x',8)
def head(b,x,y,z,large):
 l=.204 if large else .069
 a=.030 if large else .019
 b.box((x,y,z+.012),(.207,l*.632,.033),ARM)
 for f in [-1,1]:
  u=x+f*.083
  b.cyl((u,y,z),a,l,MOUNT,'y',8)
  if large:
   for s in [-1,1]:b.cyl((u,y+s*.058,z+.029),.013,.031,'硬鋼','z',6)
def spans(x,ys):
 b=Shape('総武・中央　き電ちょう架式　硬銅トロリ')
 for j,(a,z) in enumerate(zip(ys,ys[1:])):
  L=z-a
  def U(u):return x+offset(j)*(1-2*u)
  def P(u):return (U(u),a+u*L,H+.0076)
  def C(u,side):return (U(u)+side*.083,a+u*L,height(u,L))
  # A contact line is straight between the stagger points. Oriented 12-gon
  # gives an exact lower vertex independent of the span direction.
  A=V(P(0));B=V(P(1));axis=(B-A).normalized();cross=axis.cross(V((0,0,1)))
  b.loft([[tuple(p+(.0076*s)*cross+V((0,0,v*.0076))) for v,s in ring(12)] for p in (A,B)],TROLLEY,caps=True,s=True)
  n=ceil(L/4.9)
  for side in (-1,1):
   b.pipe([C(i/(3*n),side) for i in range(3*n+1)],.0124,PAIR,8)
  for i in range(1,n):
   u=i/n;v=U(u);y=a+u*L;high=height(u,L)
   lower(b,v,y,.078)
   head(b,v,y,high,False)
   for side in (-1,1):
    b.rod((v+side*.008,y,H+.032),(v+side*.077,y,high-.004),.00442,TIES,6)
   if i%2==0:b.box((v,y,high-.082),(.167,.023,.012),MOUNT)
 b.finish()
def suspension(b,x,y,j):
 u=x+offset(j)
 s=1 if u>x else -1
 # The twin cable saddle is bolted to an insulator, not a free end.
 b.box((u,y,6.622),(.204,.457,.061),'cast')
 insulator(b,(u,y,6.592),(u,y,HEAD+.076),'絶縁',6,.076)
 b.cyl((u,y,HEAD+.069),.019,.128,MOUNT,'z',9)
 b.box((u,y,HEAD+.041),(.217,.141,.033),'硬鋼')
 head(b,u,y,HEAD,True)
 lower(b,u,y,.159)
 # Curved pull-off, pin and its rear steady. Maintain the ±0.74 m contact zone.
 joint=(u+.901*s,y,H+.298)
 heel=(u+1.425*s,y,6.242)
 b.cyl((u,y,H+.064),.028,.074,ARM,'y',10)
 b.box((u,y,H+.045),(.031,.057,.038),MOUNT)
 b.pipe([(u,y,H+.067),(u+.258*s,y,H+.154),joint],.0175,ARM,9)
 b.rod(joint,heel,.023,ARM,9)
 b.cyl(joint,.052,.142,MOUNT,'y',9)
 b.cyl(joint,.021,.186,'硬鋼','y',8)
 b.rod((u+1.246*s,y,HEAD+.034),(u+1.427*s,y,HEAD+.034),.022,ARM,8)
 b.rod((u+1.427*s,y,HEAD+.034),heel,.021,MOUNT,8)
 insulator(b,heel,(u+1.425*s,y,6.612),'porcelain',5,.078)
 b.box((u+1.425*s,y,6.625),(.162,.45,.079),'送電鼠')
 # Soft bonding lead to a clamp on the messenger. A free-hanging loop takes
 # the thermal displacement of the wire without pulling the steady arm.
 b.pipe([(u+.08*s,y,HEAD+.012),(u+.351*s,y-.112,HEAD-.177),
        (u+.647*s,y-.096,H+.406),joint],.012,TIES,8,.093)
def fine_coverage(sc):
 # A small cable has a fractional pixel footprint on the sensor. Preserve
 # original path tracing samples where a cable is visible, before scattering
 # and optical effects. This pass has no screenspace geometry or colour.
 layer=sc.view_layers[0]
 a=layer.aovs.add();a.type='VALUE';a.name='SuspensionArea';layer.update_render_passes()
 assert a.is_valid
 for name in [PAIR,TROLLEY,TIES,ARM,MOUNT]:
  mat=bpy.data.materials[name];nt=mat.node_tree
  out=nt.nodes.new('ShaderNodeOutputAOV');out.aov_name=a.name;out.location=(378,674)
  out.inputs['Value'].default_value=1.
 c=sc.compositing_node_group
 r=next(o for o in c.nodes if o.type=='R_LAYERS')
 assert r.outputs.get('Noisy Image') and r.outputs.get(a.name)
 dst=[edge.to_socket for edge in r.outputs['Image'].links]
 fit=c.nodes.new('ShaderNodeMath');fit.operation='MULTIPLY'
 fit.use_clamp=True;fit.inputs[1].default_value=2.86
 fit.location=(-981,601);fit.label='細線の占有率'
 c.links.new(r.outputs[a.name],fit.inputs[0])
 q=c.nodes.new('ShaderNodeMix');q.data_type='RGBA'
 q.location=(-589,384);q.label='細い架線・元の光線サンプル'
 for slot,sock in [(0,fit.outputs[0]),(6,r.outputs['Image']),(7,r.outputs['Noisy Image'])]:
  c.links.new(sock,q.inputs[slot])
 for sock in dst:c.links.new(q.outputs[2],sock)

