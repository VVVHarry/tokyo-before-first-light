"""Local Zelkova, Ligustrum, river ivy and weeds. Leaf clusters are folded triangles
and curved blades on live stems. Root sockets, cutting scars and weights are metric."""
from form import *
from planting import *
from finishes import *
UP=V((0.,0.,1.))
def vec(a,tilt):
 return V((cos(a)*cos(tilt),sin(a)*cos(tilt),sin(tilt)))
def polar(r):
 return vec(r,0.)
def irregular(b,path,radii,colour,R,n=9):
 X=None;profiles=[]
 phase=R.random()*T
 rings=[1+R.uniform(-.103,.126)+.063*sin(4*a+phase) for a in np.arange(n)*T/n]
 for i,point in enumerate(path):
  nrm=(path[min(i+1,len(path)-1)]-path[max(i-1,0)]).normalized()
  if X is None:X=nrm.orthogonal().normalized()
  else:X=(X-X.dot(nrm)*nrm).normalized()
  Y=nrm.cross(X)
  profiles.append([point+float(radii[i]*rings[j]*R.uniform(.963,1.043))*(X*u+Y*v) for j,(u,v) in enumerate(ring(n))])
 b.loft(profiles,colour)
def bough(b,R,a,q,r,r1,n=4,flex=.081,mat='幹',sides=6):
 length=(q-a).length
 direction=(q-a).normalized()
 control=UP.cross(direction)
 if control.length<.061:control=V((1.,0.,0.))
 control.normalize()
 dx=R.uniform(-1,1)*length*flex;dz=R.uniform(-1,1)*length*flex*.81
 pts=[];rad=[]
 for j in range(n+1):
  k=j/n;f=sin(k*pi)
  pos=a+(q-a)*k+control*f*dx+UP*f*dz
  if j not in [0,n]:pos+=vec(R.random()*T,R.random()*.54)*R.uniform(.01,.29)*flex*length
  pts.append(pos);rad.append(((1-k)*r+k*r1)*R.uniform(.949,1.039))
 if sides<6:b.pipe(pts,rad,mat,sides)
 else:irregular(b,pts,rad,mat,R,sides)
 return pts
def lightblade(b,base,d,w,twist,mat,detailed):
 # Compound double curvature in the silhouette; lower-resolution distant foliage
 # preserves a ridge and a free edge rather than a camera-oriented card.
 tip=base+d
 U=UP.cross(d).normalized()
 if U.length<.9:U=V((1,0,0))
 U=(U*cos(twist)+UP*sin(twist)).normalized()*w*.5
 m=base+d*.428+UP*.195*w
 if detailed:
  b.patch([[base-U*.036,base+UP*.063*w,base+U*.036],[m-U,m+UP*.173*w,m+U],[tip-.143*d-.637*U,tip-.158*d+UP*.049*w,tip-.118*d+.639*U],[tip-U*.017,tip+UP*.015*w,tip+U*.017]],mat,inv=True)
 else:
  j=len(b.v);b.v.extend((base,m-U,m+.177*w*UP,m+U,tip))
  k=b.slot(mat)
  for f in [(0,1,2),(0,2,3),(1,4,2),(4,3,2)]:b.poly(tuple(j+x for x in f),k,True)
def leafset(R,t,level):
 if t=='street':opt=[1,2,3,5,6,8,15,16,18,19]
 elif t=='bay':opt=[0,1,5,6,7,8,14,15,17,19]
 elif t=='z':opt=[1,2,4,6,7,8,14,15,16,19]
 elif t=='court':opt=[0,1,4,5,6,14,15,16,17,19]
 else:opt=[0,1,2,4,5,6,8,14,16,17]
 if level>.74:opt+=opt[2:4]*2
 return [chlorophyll(R.choice(opt),True) for j in range(4)]
def twig(b,R,p,length,angle,tilt,kind,phase,detail,green,rad=.0031):
 q=p+vec(angle,tilt)*length
 base=p
 if detail:
  m=p+(q-p)*.417+vec(angle+1.47,tilt)*length*.124
  b.pipe([p,m,q],[rad,rad*.67,rad*.19],'蔓',4)
 else:b.rod(p,q,rad,'蔓',4,rad*.183)
 for k in range(R.randint(7,13) if detail else R.randint(5,8)):
  f=.09+.91*R.random()
  if detail:
   o=(p+(m-p)*(f/.417)) if f<.417 else m+(q-m)*((f-.417)/.583)
  else:o=p+(q-p)*f
  heading=angle+phase+k*2.399618+R.uniform(-.232,.237)
  slope=R.uniform(-.717,.918)*.896+tilt*.383
  L=R.uniform(.051,.109) if kind=='z' else R.uniform(.058,.127)
  if not detail:L*=1.438
  reach=vec(heading,slope)*L
  w=L*R.uniform(.357,.673)
  mtl=R.choice(green)
  if R.random()>.977:mtl=chlorophyll(R.choice([9,10,12,13]),True)
  lightblade(b,o,reach,w,R.uniform(-.97,.831),mtl,detail)
 return q
def breezes(t):
 # Same gusts reach the leaves first and the heavier main stems afterwards.
 return .52*sin(t*1.782+1.53)+.27*sin(t*3.734)+.18*sin(t*5.11+.73)+.165*sin(t*.467+3.42)
def rig(o,h,seed,windows,level=1):
 v=np.empty((len(o.data.vertices),3),'f4');o.data.vertices.foreach_get('co',v.ravel())
 x,y,z=v.T;fraction=np.clip(z/h,.0,1.25)
 o.shape_key_add(name='Basis',from_mix=False)
 for k in range(2):
  # Multiply by powers of height. No movement of the resined trunk foot.
  compliant=np.clip((fraction-.21)/.819,.0,1.)
  gain=level*compliant**(2.21 if k==0 else 1.43)
  if k==0:
   dx=h*.0114*gain*(1.+.133*np.sin(2.73*x+1.77*y))
   dy=-h*.00532*gain
   dz=-.00517*gain*x
  else:
   dx=.0099*gain*np.sin(4.232*y+2.29*x-z)
   dy=.0148*gain*np.sin(3.003*x-3.*y+.648*z+seed)
   dz=.00911*gain*np.sin(4.104*x-2.03*y+3.46*z)
  data=(v+np.column_stack([dx,dy,dz])).astype('f4')
  key=o.shape_key_add(name='一吹き' if k==0 else '梢',from_mix=False)
  key.data.foreach_set('co',data.ravel());key.slider_min=-1.;key.slider_max=1.
  for start,end in windows:
   for t in np.arange(start-.281,end+.311,.159 if k==0 else .114):
    q=t-seed*.061
    w=.78*breezes(q-.232) if k==0 else .67*breezes(q+.061)*sin(q*9.17+seed*.81)+.18*sin(q*14.)
    key.value=w;key.keyframe_insert(data_path='value',frame=1+float(t)*24)
 linear(o.data.shape_keys)
@lru_cache(None)
def crown(seed,kind='z',detail=False,loc='',quay=False):
 R=random.Random(seed*983+1381)
 with group('植栽 '+kind+' '+str(seed),False) as c:
  b=Shape('欅・幹基部');leaf=Shape('欅・枝先')
  h={'z':7.81,'bay':6.47,'court':3.277,'street':5.745}[kind]
  pruned=kind=='street'
  trunk=h*({'z':.324,'bay':.233,'court':.252,'street':.412}[kind])
  rad=R.uniform(.0179,.0227)*h
  heal=vec(R.random()*T,0.)*(R.uniform(.011,.057)*trunk)
  if quay:
   # Wall-side cuts favour replacement shoots that reach into the light over the river.
   heal+=V((.169,0.,0.))
  def watershoot(azimuth,tilt,reach,p):
   v=vec(azimuth,tilt)*reach
   if quay and p.x+v.x<-.469:
    # Preserve limb length and elevation. Extend towards a free azimuth instead.
    v.x=-min(.121,max(.0,p.x*.314))+.039
    v.y=math.copysign(math.sqrt(max(.001,(reach*cos(tilt))**2-v.x**2)),v.y)
   return p+v
  head=UP*trunk+heal
  stem=bough(b,R,V((0,0,-.116)),head,rad*1.157,rad*.651,8,.035,'bark',14 if detail else 9)
  if detail:
   for i in range(8):
    theta=T*i/8+R.uniform(-.234,.279)
    side=polar(theta)
    bough(b,R,stem[1],side*rad*R.uniform(2.19,5.471)-UP*.081,rad*.672,.011,4,.064,'bark',7)
  count=R.randint(5,8) if kind in ['bay','z'] else R.randint(4,6)
  span=.353 if kind=='z' else .31 if kind=='bay' else .283 if kind=='court' else .197
  headup=R.uniform(.77,1.09)
  for j in range(count):
   ang=2.39996*j+seed*.0764+R.uniform(-.226,.146)
   start=stem[7 if j%3 else 6]
   slope=(j+.36)/count
   reach=(R.uniform(.677,1.057)-.471*slope)*h*span
   height=trunk+(h*headup-trunk)*(.43+.46*slope)
   end=watershoot(ang,0.,reach,heal)+UP*height
   joints=bough(b,R,start,end,rad*(.351+R.random()*.127),.011,6,.193,'bark' if j%2 else '幹',8 if detail else 6)
   if pruned or j%3==2:
    cut=joints[3]+vec(ang+.571,.871)*rad*2.074
    b.rod(joints[3],cut,rad*.381,'bark',8,rad*.307)
    b.rod(cut,cut+(cut-joints[3])*.014,rad*.296,'若木',8)
   for i in range(7 if kind!='court' else 5):
    ratio=i/7
    u=joints[2+(i*3+i//2)%5]
    az=ang+R.uniform(-2.11,2.11)
    tilt=R.uniform(-.147,.829)
    size=R.uniform(.121,.207)*h
    if kind=='street':size*=.844
    q=watershoot(az,tilt,size,u)
    branch=bough(b,R,u,q,.0153 if pruned else .021,.0051,4,.21,'幹',5)
    greens=leafset(R,kind,q.z/h)
    leaves=6 if detail else 5
    for k in range(leaves):
     source=branch[1+R.randrange(4)]
     a=az+R.uniform(-1.631,1.721);z1=tilt+R.uniform(-.646,.67)
     tip=watershoot(a,z1,R.uniform(.264,.594)*size,source)
     b.rod(source,tip,.0057,'若木' if k%2 else '幹',5,.0021)
     size1=R.uniform(.163,.36)*min(1.31,h/5.)
     for v in range(4 if detail else 3):
      j1=.21+v*.261
      base=source+(tip-source)*j1
      twig(leaf,R,base,size1*R.uniform(.57,1.13),a+R.uniform(-1.41,1.26),z1+R.uniform(-.627,.866),kind,ang+k,detail and k%2==0,greens)
  if loc:
   # Keep attachment between branch and petiole by giving both the same displacement field.
   b.add(leaf);ob=b.finish()
   rig(ob,h,seed,{'K':[(7,65)],'E':[(72,81)],'S':[(63,73.5),(195,204)],'R':[(147,196.5)]}[loc])
  else:b.finish();leaf.finish()
 return c
def tree(p,seed,kind='z',s=1.,ang=0.,detail=False,loc='',quay=False):
 return inst('庭木',crown(seed,kind,detail,loc,quay),p,ang,scale=(s,)*3)
@lru_cache(None)
def shrub(seed,wet=True):
 R=random.Random(seed)
 with group('低木・'+str(seed),False) as c:
  b=Shape('ツツジ 枝葉')
  for i in range(7):
   a=T*i/7+R.random()
   q=vec(a,R.uniform(.417,1.271))*R.uniform(.419,.678)
   stem=V((.046*cos(a),.046*sin(a),-.029))
   b.rod(stem,q,.0121,'幹',5,.00347)
   greens=leafset(R,'court',.74)
   for k in range(14):
    pos=q*(.391+.616*R.random())
    az=a+k*2.413
    twig(b,R,pos,R.uniform(.092,.263),az,R.uniform(.13,1.217),'court',i+k,False,greens)
  b.finish()
 return c
def shrubs(p,L=2.,rot=0.,height=1.,interval=.544,seed=18):
 R=random.Random(seed)
 for i in range(max(1,int(L/interval))):
  s=height*R.uniform(.773,1.287)
  o=V(p)+polar(rot+pi/2)*(interval*i)+polar(rot)*R.uniform(-.116,.148)
  inst('生垣',shrub((i*3+seed)%7),o,R.random()*T,scale=(s,s,s*R.uniform(.881,1.232)))

@lru_cache(None)
def weeds(seed):
 R=random.Random(seed+1367)
 with group('線路脇 雑草 '+str(seed),False) as c:
  b=Shape('雑草')
  for i in range(R.randint(21,38)):
   ang=R.uniform(0,T)
   x=R.uniform(-.037,.037);y=R.uniform(-.097,.097)
   blade(b,x,y,-.017,ang,R.uniform(1.179,2.672),R.uniform(.049,.168),R.uniform(.004,.019),R.uniform(.633,2.08),chlorophyll(R.choice([1,2,4,7,8,9,13,18,19]),True),4)
  if seed%3==2:
   for j in range(3):
    a=V((.0,-.044+.033*j,-.019))
    q=a+vec(R.uniform(0,T),1.04)*R.uniform(.231,.381)
    b.rod(a,q,.00274,'蔓',4,.001)
    for k in range(8):
     t=k/8;v=a*(1.-t)+q*t
     leaf=vec(k*2.41,.717)*R.uniform(.024,.063)
     lightblade(b,v,leaf,.021,.33,chlorophyll(R.choice([2,3,4,7]),True),True)
    for k in range(5):
     b.ball(q+.006*polar(T*k/5),(.0047,.0047,.003),'ivory',5,3)
  b.finish()
 return c
def margin(x,lo,hi,z,frequency,seed=4,turn=False):
 R=random.Random(seed)
 n=max(1,round((hi-lo)*frequency))
 for i in range(n):
  s=R.uniform(.417,1.177)
  y=R.uniform(lo,hi)
  X=x+R.uniform(-.042,.042)
  inst('目地草',weeds((i+seed)%7),(y,X,z) if turn else (X,y,z),R.uniform(0,T),scale=(s,s,s*R.uniform(.817,1.19)))
def planter(b,x,y,z,w,d,rot=0):
 b0=Shape('土留')
 b0.box((0,0,.123),(w,d,.239),'kerb',.013)
 b0.frame((0,0,.263),(w+.006,d+.006),.108,.016,.041,'kerb','z',2)
 b0.box((0,0,.277),(w-.071,d-.071,.048),'古土')
 b.add(b0,(x,y,z),rot)
def greenstreet():
 R=random.Random(172)
 with group('品川区・路地植栽'):
  a=Shape('塀・植込')
  for f in [-1,1]:
   for j,(lo,hi) in enumerate([(-18.98,-.121),(.491,8.979),(14.853,20.041),(20.813,44.467)]):
    if lo>0:margin(3.79*f,lo,hi,.079,1.12,106+j+f)
    margin(3.39*f,lo,hi,-.273,.663,38+j+f)
    if j in (1,2,3):margin(6.782*f,lo,hi,-.003,1.86,41+j)
   if f>0:
    for k in range(8):
     x=R.uniform(4.189,5.421);y=R.uniform(15.782,17.056)
     s=R.uniform(.341,.921)
     inst('継電器の横',weeds(k%7),(x,y,-.023),R.random()*T,scale=(s,s,s))
   margin(4.172*f,24.,38.,-.023,1.23,42+f)
  for x,y,w,d in [(10.22,16.236,.881,1.866),(10.998,25.248,.527,2.697),(10.648,30.792,1.167,1.284),(10.397,-4.451,.776,2.464),(10.717,-10.673,1.213,1.448),(10.231,7.107,.641,1.327)]:
   planter(a,x,y,.084,w,d)
   shrubs((x,y-d*.5+.201,.381),d,.0,.786,.412,round(y*31))
  for p,n,scale,r,loc in [((10.264,16.228,.391),54,.876,.03,'K'),((10.69,30.771,.391),19,1.219,.37,''),((10.352,-4.691,.391),31,.969,.71,''),((10.659,-10.404,.393),12,1.048,.11,''),((10.241,7.192,.388),39,.793,.41,'K')]:
   tree(p,n,'court',scale,r,True,loc)
  for j,y in enumerate([-57.14,-53.88,-36.97,-23.95,-14.672,36.553,40.17,47.69,54.036]):
   tree((9.977,y,.089),[11,14,34][j%3],'street',.87+.22*R.random(),R.random()*T)
  for x,y,z in [(-14.43,-59.32,.076),(-13.749,-34.664,.076),(-14.264,-20.001,.076),(-15.222,3.922,-.021),(-11.263,24.376,-.021)]:
   planter(a,x,y,z,1.117,2.911)
   tree((x,y,z+.31),22,'street',.89+.193*R.random(),R.random()*T)
   shrubs((x,y-1.211,z+.29),2.473,.0,.819,.542,round(y*81))
  for x in [22.381,28.634,34.877,51.,60.,71.,78.15]:
   tree((x,15.251,.081),14,'street',.733+.259*R.random(),R.random()*T)
  # Low, narrow boundary beside the corner lots, interrupted for the step-through bicycle.
  for j,(x,y0,y1) in enumerate([(10.614,27.261,29.078),(10.092,-12.771,-8.958),(10.408,-6.813,-5.917),(10.184,.817,2.806),(10.047,21.618,22.442)]):
   n=max(2,round((y1-y0)/.419));W=(y1-y0)/n
   for k in range(3):
    for i in range(n+1):
     lo=max(y0,y0+W*(i-.5 if k%2 else i));hi=min(y1,y0+W*(i+.5 if k%2 else i+1))
     if hi-lo<.027:continue
     a.box((x,(lo+hi)*.5,.191+k*.217),(.143,hi-lo-.006,.211),'brushed' if k==2 else 'kerb',.004)
   a.box((x,(y1+y0)*.5,.736),(.159,y1-y0+.047,.069),'form',.005)
   for y in [y0+.047,y1-.047]:a.box((x,y,1.096),(.051,.051,.676),'アルミ茶' if 'アルミ茶' in palette else 'gi')
   for k in range(7):
    a.box((x-.02,(y1+y0)*.5,.828+.093*k),(.034,y1-y0,.072),'格子' if '格子' in palette else 'mild',.003)
   margin(x-.079,y0,y1,.085,1.73,69+j)
  a.finish()

