"""Synchronise sound to the vehicle origin, axle offsets, and actual microphone.
No duplicate rolling-stock sizes: read the numerical model definitions with ast.
"""
from acoustics import *
from scoreboard import shot_at
import ast, csv
def models(file):
 return ast.parse((root/'pipeline'/(file+'.py')).read_text()).body
def assignment(file,key):
 return next(z.value for z in models(file) if isinstance(z,ast.Assign) and getattr(z.targets[0],'id',None)==key)
fleet=ast.literal_eval(assignment('fleet','SPECS'))
vehicle={ast.literal_eval(a.args[0]):[ast.literal_eval(v) for v in a.args[3:8]] for a in assignment('rolling','TYPES').generators[0].iter.elts}
metro=ast.literal_eval(assignment('marunouchi_bridge','METRO'))
bridge=ast.literal_eval(assignment('marunouchi_bridge','ORIGIN').elts[0]),ast.literal_eval(assignment('marunouchi_bridge','ORIGIN').elts[1]),metro
# A few joints change timbre across the run. Film-world chainages, not route survey data.
sections={'K':[(9.72,.761),(14.26,.594),(38.981,.479)],
 'A':[(-10.443,.41),(16.02,.534),(42.13,.702),(68.36,.691)],
 'M':[(-55.76,.556),(-30.694,.569),(-7.221,.736),(14.361,.551),(23.087,.96),(50.27,.689),(72.12,.815)],
 'G':[(17.73,.752),(-16.598,.918)],
 'H':[(-16.598,.748),(17.73,.878)],
 'J':[(-68.743,.495),(-40.715,.761),(-13.162,.537),(8.73,.834),(32.01,.917),(57.84,.62)],
 'B':[(-67.462,.601),(-42.701,.461),(-14.71,.719),(13.361,.593)]}
timespans={'K':(40.87,63.591),'A':(79.81,109.615),'M':(109.261,147.798),
 'G':(147.01,156.816),'H':(183.64,196.232),'J':(176.617,196.43),'B':(168.56,195.98)}
def direction(k):return -1 if k=='G' else 1
def loc(k,t):
 v=fleet[k][3][1]+direction(k)*travel(k,t)
 return v
def speed(k,t):return (loc(k,t+.002)-loc(k,t-.002))*250.
def observer(k,t):
 s=shot_at(t)
 e,a,*_=s.value(t)
 # If a transition overlaps the next location, keep the microphone within its original room.
 world=k if k in 'KMA' else 'R'
 if s.world!=world:
  s=min([z for z in shots if z.world==world],key=lambda z:min(abs(t-z.start),abs(t-z.end)))
  e,a,*_=s.value(min(s.end,max(t,s.start)))
 eye=np.array(e);v=np.subtract(a,e)
 right=np.array([v[1],-v[0],.0]);right/=np.linalg.norm(right)
 if k in 'GH':
  ca=math.sqrt(.5);rotation=np.array([[ca,-ca,0],[ca,ca,0],[0,0,1]])
  eye=rotation@(eye-bridge);right=rotation@right
 return eye,right
def relative(k,t,y):
 eye,right=observer(k,t)
 ray=np.array([fleet[k][3][0],y,.447])-eye
 dist=np.linalg.norm(ray)
 return dist,np.dot(ray,right)/max(.01,dist)
def profile(k,fps=93):
 a,b=timespans[k]
 points=a+np.arange(0,b-a+.027,1/fps)
 _,code,direction_,pos,N,_=fleet[k]
 L,_,pitch,axle,radius=vehicle[code]
 data=[]
 for t in points:
  v=speed(k,t);y=loc(k,t)
  heads=y-direction_*L*np.arange(N)
  d=np.concatenate((heads+pitch*.5,heads-pitch*.5))
  eye,right=observer(k,t)
  ray=np.empty((len(d),3))
  ray[:,0]=pos[0]-eye[0];ray[:,1]=d-eye[1];ray[:,2]=.543-eye[2]
  distance=np.sqrt(np.sum(ray*ray,axis=1))
  attenuation=1./(distance**2+.987)
  if k in 'GH':
   attenuation*=.006+.994*(1.-roll((abs(d)-18.)/6.046))
  weight=attenuation/(np.sum(attenuation)+1.e-10)
  pan=(ray@right)/distance
  doppler=1./(1.+v/343.0*ray[:,1]/distance)
  amplitude=np.sqrt(np.sum(attenuation))
  head_out=float(np.sum(weight*np.clip(np.abs(d)-21.,0.,4.))/4.) if k=='M' and t>135.8 else 0.
  data.append([abs(v),y,amplitude,np.sum(weight*pan),np.sum(weight*doppler),
   np.sum(weight*distance),head_out,float(direction_*(y-eye[1])+.5*L)])
 return points,np.array(data)
def axles(k):
 a,b=timespans[k]
 _,code,direction_,pos,N,_=fleet[k]
 L,_,pitch,axle,radius=vehicle[code]
 moving=loc(k,b)>loc(k,a)
 sign=1 if moving else -1
 for car in range(N):
  for tr in [1,-1]:
   for wheel in [1,-1]:
    offset=direction_*(-car*L+tr*pitch/2.+wheel*axle/2.)
    for y,strength in sections[k]:
     target=y-offset
     if not sign*loc(k,a)<=sign*target<=sign*loc(k,b):continue
     before=a;after=b
     for _ in range(44):
      t=.5*(before+after)
      if loc(k,t)*sign>=target*sign:after=t
      else:before=t
     t=(before+after)*.5;v=abs(speed(k,t))
     if v<.19:continue
     assert abs(loc(k,t)+offset-y)<1.e-6
     dist,pan=relative(k,t,y)
     gap=dist/(531. if k in 'AM' and t>{'A':100,'M':125}[k] else 343.1)
     yield (k,car+1,1 if tr==1 else 2,1 if wheel==1 else 2,y,strength,t,t+gap,v,dist,pan)
def table():
 data=sorted([v for k in timespans for v in axles(k)],key=lambda v:v[6])
 with (root/'docs'/'轮轨声音.csv').open('w',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(['列车','车次序','转向架','轴','本地接缝米','强度','越缝秒','声达秒','速度 m/s','距离米','声像'])
  w.writerows([[round(v,6) if isinstance(v,(float,np.floating)) else v for v in item] for item in data])
 for k in timespans:
  ts,ds=profile(k)
  print(k,len([v for v in data if v[0]==k]),'time, speed, y, amplitude, pan, doppler, distance, inside tunnel, front')
  print(np.round(np.column_stack([ts,ds])[::372],3))
if __name__=='__main__':table()

