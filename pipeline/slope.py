"""Riparian ivy on the Kanda retaining works. Distances in metres.
Leaders from cracks travel sideways along horizontal repair lips, rooting a
second time when they cross a drain. Only stems close to the face adhere.
"""
from form import *
from canopy import chlorophyll,lightblade,vec
from finishes import *
# Centre of a leaking joint, depth below rail datum, lateral extents, fall, vigour.
# Leave uncolonised sections at the new outfalls, above the tunnel, and where
# the upper revetment was renewed. This is not a scatter of identical objects.
patches=[
 (-45.0,1.24,2.44,4.2,1.23,.6),(-34.6,2.30,2.47,1.39,1.17,.4),
 (-26.24,1.52,3.12,5.16,2.01,.5),(-16.93,1.17,2.94,1.84,1.56,.56),
 (-10.69,1.19,1.35,5.51,2.65,.84),(-3.83,3.24,3.87,2.39,1.51,.69),
 (.28,1.45,3.36,1.56,1.82,.96),(7.01,1.29,4.71,2.24,3.18,1.),
 (11.92,2.73,1.73,3.76,1.51,.89),(17.78,1.32,1.92,3.31,2.31,.77),
 (23.06,1.24,1.49,.43,1.81,.86),
 (46.39,1.5,1.43,3.92,1.56,.96),(48.67,2.34,3.74,2.97,2.3,1.),
 (52.86,1.25,1.51,1.03,1.04,.55),(58.14,1.44,1.86,5.4,1.97,1.),
 (60.32,2.34,4.15,1.44,1.6,.88),(63.39,1.27,2.88,3.15,3.14,.98),
 (69.22,3.42,2.87,2.06,1.04,.62),(72.23,1.17,1.39,3.91,1.35,.95),
 (76.65,1.97,3.28,2.57,1.58,.76),(81.11,1.26,.76,1.85,2.03,.65),
 (86.84,1.66,2.6,4.02,2.7,.93),(88.6,2.93,1.68,4.05,1.29,.86),
 (94.6,1.34,3.76,1.67,1.04,.82),(102.16,2.69,3.91,3.07,1.48,.64),
 (104.8,1.14,1.66,4.91,2.76,.97),(112.,1.51,2.73,4.75,2.51,.79),
 (118.26,1.23,.9,1.2,1.7,.57),(142.77,1.16,2.11,3.08,2.,.5),
 (152.66,1.53,4.,3.16,2.,.46),(159.,1.11,2.87,4.16,2.55,.62),
 (174.31,1.44,6.2,3.19,1.39,.51),(180.4,1.54,2.01,1.,1.12,.63)]

def cling():
 from mathutils.bvhtree import BVHTree
 solids=[]
 for name in ('橋台切取り','法面吹き付け工とアンカー'):
  m=bpy.data.objects[name].data
  solids.append(BVHTree.FromPolygons([v.co.copy() for v in m.vertices],[tuple(p.vertices) for p in m.polygons]))
 def face(y,d):
  hits=[mesh.ray_cast((-7.87,y,-d),(1,0,0),5.445)[0] for mesh in solids]
  hits=[p.x for p in hits if p is not None]
  assert hits,(y,d)
  return min(hits)
 def xyz(y,d,out):
  return V((face(y,d)-out,y,-d))
 steps=shoots=leaves=0
 for idx,(centre,level,left,right,drop,vigor) in enumerate(patches):
  R=random.Random(49713+751*idx)
  greens=[chlorophyll(R.choice([0,2,4,5,6,7,14,15,16,17,18]),True) for j in range(5)]
  tips=[chlorophyll(R.choice([1,3,8,12,14,19]),True) for j in range(2)]
  russet=chlorophyll(R.choice([9,10,13]),False)
  b=Shape('上擁壁 葉脈 '+str(idx+1).zfill(2))
  seed=xyz(centre,level,-.035)
  def node_leaf(p,factor,sign,wet,color=None):
   nonlocal leaves
   # Leaves unfurl above the runner, then hang down in the shade of larger leaves.
   length=R.uniform(.109,.186)*factor
   az=pi+sign*R.uniform(.37,1.39)
   tilt=R.uniform(-1.075,.36)
   gem=p+vec(az,R.uniform(-.684,.603))*R.uniform(.035,.078)
   b.rod(p,gem,.0027,'蔓',3,.0014,caps=False)
   if color is None:color=R.choice(greens) if R.random()<wet else russet
   lightblade(b,gem,vec(az+R.uniform(-.25,.25),tilt)*length,
              length*R.uniform(.68,.97),sign*R.uniform(.38,1.44),color,False)
   leaves+=1
  def leader(a,sweep,fall,arch,rad,hue,second=False):
   nonlocal steps,shoots
   shoots+=1
   path=[a];motion=R.random()*T
   reach=sqrt(sweep**2+fall**2)
   n=max(4,ceil(reach/R.uniform(.066,.092)))
   base=R.uniform(.079,.172)
   outward=R.uniform(.036,.144)
   wiggle=R.uniform(.074,.246)*min(1.,reach)
   for i in range(1,n+1):
    t=i/n
    y=a.y+t*sweep+wiggle*sin(t*pi)*sin(t*5.8+motion)+.021*sin(t*23+motion)
    d=-a.z+fall*t+arch*sin(t*pi)+.037*sin(11*t)*sin(t*pi)
    if d<.36 or d>5.763 or 25.12<y<43.77:break
    offset=(base+outward*sin(t*pi)+.031*sin(11*t+motion))*min(1.,t*7.2)
    p=xyz(y,d,offset)
    path.append(p)
   if len(path)<3:return []
   # Flex stems smoothly over projecting stops, never project them back into the wall.
   for _ in range(2):
    for i in range(1,len(path)-1):
     p=path[i];p.x=min(p.x,.34*path[i-1].x+.32*p.x+.34*path[i+1].x)
   b.pipe(path,[rad*(1.-.767*i/(len(path)-1)) for i in range(len(path))],'蔓',4)
   for i in range(1,len(path)):
    p=path[i];steps+=1
    t=i/(len(path)-1)
    size=(1.-.282*t*t)*R.uniform(.796,1.092)
    if R.random()>.076:
     node_leaf(p,size,1 if i%2 else -1,hue,R.choice(tips) if t>.84 and R.random()<.233 else None)
     node_leaf(p,size*.936,-1 if i%2 else 1,hue)
     if R.random()<.61*vigor:node_leaf(p,size*.831,R.choice([-1,1]),hue)
    if not second and i%4==1:
     socket=xyz(p.y,p.z*-1.,-.013)
     b.rod(socket,p,.0072,'蔓',4,.0053)
   return path
  hand=R.choice([-1,1])
  for sign,span in [(-1,left),(1,right)]:
   run=leader(seed,sign*span,R.uniform(-.412,.733),R.uniform(-.303,.462),.014,.967)
   assert len(run)>=3
   cursor=R.uniform(.09,.19)
   while cursor<span:
    index=min(len(run)-1,max(1,int(cursor/span*len(run))))
    a=run[index]
    # Old gaps are crossed by secondary shoots. Light-seeking tips turn upward.
    extension=R.uniform(.486,1.161)*(.754+.237*sin(centre*.775+cursor*1.264))
    sweep=(R.uniform(-1.33,1.17)+hand*.46)*extension
    fall=drop*extension
    if R.random()<.218:sweep*=1.53;fall*=-.427
    q=leader(a,sweep,fall,R.uniform(-.291,.451),.0075,R.uniform(.922,.996),True)
    if len(q)>7:
     u=R.uniform(.219,.66)
     leader(q[int(u*len(q))],-sweep*.37+R.uniform(-.89,.77),R.uniform(-.461,.79),
            R.uniform(-.219,.19),.0049,.982,True)
    cursor+=R.uniform(.109,.284)/vigor
  built=b.finish()
  built['root y']=centre;built['depth']=level;built['arms']=[left,right]
  built['root position']=list(seed)
 print('Leaders, internodes, folded leaves',shoots,steps,leaves,flush=True)

