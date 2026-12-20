"""Read the framing of the locked cut analytically. Does not generate images."""
from scoreboard import *
import numpy as np
def camera(shot,t):
 e,a,f,focus,stop=shot.value(t)
 V=np.asarray(e)
 Z=np.asarray(a)-V;Z/=np.linalg.norm(Z)
 X=np.cross(Z,[0,0,1]);X/=np.linalg.norm(X)
 Y=np.cross(X,Z)
 return V,X,Y,Z,f,focus,stop
def project(shot,t,pt):
 e,x,y,z,f,fd,st=camera(shot,t)
 d=np.asarray(pt,float)-e
 p=d@z
 u=(d@x/p)*f/36+.5;v=.5-(d@y/p)*AR*f/36
 return np.stack([u,v,p],axis=-1)
def rays(shot,t,p,q):
 e,x,y,z,f,fd,st=camera(shot,t)
 return e,z+(p-.5)*36/f*x+(.5-q)*36/AR/f*y
def hits(shot,t,axis,value):
 i='xyz'.index(axis);out=[]
 for x in [0,1]:
  for y in [0,1]:
   e,d=rays(shot,t,x,y)
   if abs(d[i])<1e-8:return None
   dist=(value-e[i])/d[i]
   out.append(e+dist*d)
 return np.array(out)
def check(shotindex,name,verts):
 s=shots[shotindex-1]
 if not len(verts):return
 print(s.id,name)
 for t in [s.start,.5*(s.start+s.end),s.end-1/24]:
  h=project(s,t,verts)
  print(' ',round(t,2),np.round([h[:,0].min(),h[:,0].max(),h[:,1].min(),h[:,1].max(),h[:,2].min()],3))
def rect(p,wh,axis='x',du=(0.,1.),dv=(0.,1.)):
 u=(0,1,0) if axis=='x' else (1,0,0)
 return [add(p,add(mul(u,(a-.5)*wh[0]),(0,0,(b-.5)*wh[1]))) for a in du for b in dv]
if __name__=='__main__':
 p=(-7.323,3.546,2.873);size=(2.614,.42)
 for title,du,dv in [('code',(32/2440,356/2440),(.12,.9)),('name',(488/2440,1195/2440),(.275,.731)),('main',(32/2440,1866/2440),(.12,.9))]:check(17,title,rect(p,size,du=du,dv=dv))
 check(13,'display',rect((-5.56,48.8092,3.57),(2.363,.381),'y'))
 check(13,'clock',rect((-4.01,48.7965,3.635),(.495,.503),'y'))
 check(13,'header',rect((-5.56,48.793,3.863),(2.416,.153),'y'))
 check(4,'KK02',rect((-4.97,-17.085,3.55),(1.826,.468),'y'))
 check(24,'JC03',rect((3.05,-48.696,3.52),(1.814,.496),'y'))
 check(3,'西口',rect((-11.76,-44.56,3.12),(4.12,.7)))
 check(12,'蔵前',rect((0,-.28,2.824),(3.55,.54),'y'))

