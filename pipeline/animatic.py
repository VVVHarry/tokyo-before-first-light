"""Coarse blocking viewport. Geometry and timing only. Never used for film frames."""
from scoreboard import *
import numpy as np,moderngl,sys,subprocess,math
from PIL import Image,ImageDraw
from functools import lru_cache
root=Path(__file__).resolve().parents[1]; dest=root/'work/animatic'
W,H=480,201
ctx=moderngl.create_standalone_context(require=330)
p=ctx.program(vertex_shader='''#version 330
uniform mat4 mvp;
uniform mat4 model;
in vec3 pos;
in vec3 color;
out vec3 outc;
void main(){gl_Position=mvp*model*vec4(pos,1.0);
outc=color;}''',fragment_shader='''#version 330
in vec3 outc;out vec4 col;
void main(){float z=1./gl_FragCoord.w;col=vec4(mix(outc,vec3(.52,.52,.55),1.-exp(-z*.0012)),1.);}''')
ctx.enable(moderngl.DEPTH_TEST)
fbo=ctx.simple_framebuffer((W,H),components=3);fbo.use()
def unit(v):return v/np.linalg.norm(v)
def mvp(eye,aim,f,*_):
 e=np.array(eye)
 z=unit(e-aim);x=unit(np.cross([0,0,1],z));y=np.cross(z,x)
 t=np.eye(4);t[:3,:3]=[x,y,z];t[:3,3]=-t[:3,:3]@e
 a=f/18.;n=.032;far=5100.
 return np.array([[a,0,0,0],[0,a*AR,0,0],[0,0,-(far+n)/(far-n),-2*far*n/(far-n)],[0,0,-1,0]])@t
def transform(x=0,y=0,z=0,rz=0,ry=0):
 c=cos(rz);s=sin(rz);u=cos(ry);v=sin(ry)
 return np.array([[c*u,-s,c*v,x],[s*u,c,s*v,y],[-v,0,u,z],[0,0,0,1]])
def write(uniform,m):p[uniform].write(m.T.astype('f4').tobytes())
cube=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]])*.5
faces=np.array([[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]])[:,[0,1,2,0,2,3]].reshape(-1)
shade=np.repeat([.4,1.,.81,.64,.76,.89],6).reshape(-1,1)
class Block:
 def __init__(self):self.buff=[]
 def box(self,x,y,z,w,d,h,c=.65,r=0):
  v=cube*(w,d,h)
  if r:v=v@transform(rz=r)[:3,:3].T
  self.buff.append(np.hstack([v[faces]+(x,y,z),shade*(np.ones(3)*c)]))
 def bake(self):
  self.vb=ctx.buffer(np.concatenate(self.buff).astype('f4').tobytes());self.va=ctx.simple_vertex_array(p,self.vb,'pos','color');self.buff=[]
  return self
 def draw(self,m):
  write('model',m);self.va.render(moderngl.TRIANGLES)
yellow=(.92,.75,.23); red=(.82,.115,.17);pink=(.97,.32,.35);blue=(.16,.36,.67)
schemes={'K':(2.83,18,red),'A':(2.76,18,pink),'M':(2.78,18,red),'J':(2.95,20,(1,.45,.06)),'B':(2.91,20,yellow)}
def slots(key):return (-7.2,-2.4,2.4,7.2) if key in 'JB' else (-5.3,0,5.3)
@lru_cache(None)
def car(key,which):
 w,d,acc=schemes[key]
 a=Block();b=a.box
 base=red if key in 'MK' else .62
 faces=slots(key)
 if which in [1,-1]:
  for sign in (-1,1):
   for yy in faces:
    x=sign*(w/2-.057);y=yy+.325*which
    for dz,h in ((1.46,.72),(2.92,.32)):b(x,y,dz,.052,.65,h,base if key!='A' else acc)
    for side in (-1,1):b(x,y+.27*side,2.28,.052,.1,1.,.58)
  return a.bake()
 b(0,0,1.02,w,d-.45,.19,.26);b(0,0,3.39,w,d-.45,.34,.53)
 b(0,0,3.73,1.6,0.47*d,.29,.33)
 for y in (-d*.33,d*.33):b(0,y,.56,w*.85,3.12,.85,.14)
 b(0,0,.64,1.95,d*.4,.62,.27)
 for x in (-.5*w,.5*w):
  b(x,0,3.14,.057,d-.46,.22,acc)
  low=-d/2+.24
  for door in (*faces,d/2+.41):
   high=door-.65;L=high-low;cy=(high+low)/2
   b(x,cy,1.48,.09,L,.77,base);b(x,cy,1.73,.106,L,.245,acc)
   b(x,cy,2.98,.08,L,.22,base)
   b(x,low+.21,2.37,.091,.42,1.07,base);b(x,high-.21,2.37,.091,.42,1.07,base)
   b(x*.7,cy,1.38,.59,L-.14,.37,.24);b(x*.86,cy,1.75,.12,L-.14,.53,acc)
   for r in range(int(L/.4)):
    b(x*.5,low+.25+.4*r,3.046,.028,.041,.365,.46)
    b(x*.5,low+.25+.4*r,2.83,.036,.127,.13,.17)
   low=door+.65
  b(x*.55,0,3.18,.19,d-.78,.081,1.3)
 for sk in (-1,1):
  b(0,sk*(d/2-.255),2.15,w-.15,.07,2.3,.44)
  b(0,sk*(d/2-.2),2.36,w-.4,.05,1.24,.12)
  b(0,sk*(d/2-.18),1.49,w-.12,.065,.46,acc)
  b(0,sk*(d/2-.12),1.05,w-.35,.08,.45,.4)
 return a.bake()
def drawcar(key,mat,val=0):
 car(key,0).draw(mat)
 for i in (-1,1):car(key,i).draw(mat@transform(y=.64*val*i))
@lru_cache(None)
def wall(world):
 a=Block();b=a.box
 # Track gauge is internal, with 65mm crowns.
 def rail(x,y,l,g=1.435,z=0):
  b(x,y,z-.34,3.12,l,.26,.18)
  for s in [-1,1]:b(x+s*(g+.065)/2,y,z-.09,.072,l,.18,.48)
 def edge(x,y,l,w,c=.57):
  b(x,y,.52,w,l,1.15,c);b(x,y,1.112,w,l,.035,.63)
  for side in [-1,1]:
   b(x+side*(w/2-.58),y,1.134,.31,l,.016,yellow)
   b(x+side*(w/2-.18),y,1.134,.055,l,.016,.88)
 if world=='K':
  b(0,0,-.42,170,300,.25,.23)
  for side in (-1,1):
   rail(1.83*side,0,260)
   L=108 if side==-1 else 77
   edge(side*5.39,-L/2,L,4)
   b(side*5.37,-L/2,4.53,4.43,L,.26,.41)
   for y in range(-5,-L,-5):
    b(side*6.1,y,2.79,.2,.2,3.53,.57)
    b(side*5.29,y,4.31,4.15,.21,.2,.32)
    b(side*4.35,y,4.13,.21,3.53,.08,1.3)
   for y in (-17,-48,-70):
    b(side*4.97,y,3.55,1.87,.15,.52,.9);b(side*4.97,y-.083,3.38,1.8,.025,.119,blue)
   for y in range(-2,-L,-8):
    if side<0 and -54<y<-34:continue
    b(side*7.24,y-3.6,2.79,.22,7.98,3.48,.48)
   for y in (-15,-30,-62):b(side*7.05,y,2.59,.21,2.45,.74,1.)
  b(-13,-35,-.112,15,177,.2,.34);b(0,12,-.11,74,4.37,.21,.44)
  b(-9.54,-45.3,3.68,4.8,14.3,.25,.55);b(-11,-41.5,1.53,.5,4,3.04,.65)
  b(-11.6,-44.56,3.12,.27,4.12,.7,1.1)
  for i in range(4):b(-9.42,-47.45+i*.87,.52,1.77,.28,1.05,.44)
  b(-8.88,-53.14,3.2,4.4,5.8,6.4,.39);b(-11.63,-53.11,2.49,1.22,5.15,.57,red)
  for i in range(3):
   b(-11.43,-51.33-i*1.22,1,.87,1.19,2,.84);b(-11.885,-51.33-i*1.22,1.37,.08,1.04,.82,1.1)
  for y in (-85,-62,-41,-22,-1,20,41):
   for side in (-1,1):b(5.3*side,y,3.55,.285,.28,7.6,.31)
   b(0,y,6.54,11,.28,.55,.37)
  for sign in (-1,1):
   x=5.82*sign;y=12-2.25*sign
   b(x,y,1.94,.16,.16,3.88,yellow)
   b(x,y,3.85,.21,1.08,.26,.58)
   b(x,y,1.36,.31,.63,.39,.09)
   b(x-sign*.43,y,.45,.43,.43,.9,yellow)
  b(-6.61,14.15,.681,.084,.158,.07,.66);b(-6.61,14.15,.638,.018,.018,.024,.86);b(-6.61,15.47,.889,.09,2.72,.422,.39)
  for i in range(-5,9):
   if i==1:continue
   h=6.2+abs((i+2)*4.3%11);b(13.2,i*8.,h/2,7.64,7.85,h,.48)
   h2=7+(i+3)*9.8%12;b(-27.13,i*8.,h2/2,9.,7.94,h2,.6)
 if world in ('M','A'):
  isA=world=='A';w=7.71 if not isA else 8.58;l=168 if isA else 133
  b(0,0,-.3,2*w,l,.22,.13)
  for side in (-1,1):
   t=2.05*side
   rail(t,0,400)
   edge(side*(3.56+w)/2,0,l,w-3.56)
   b(w*side,0,2.26,.21,l,4.72,.71)
   b(side*(3.4+w)/2,0,4.345,w-3.4,l,.21,.78)
   b(side*(3.44+w)/2,0,4.9,w-3.32,l,1.,.16)
   b(0,0,4.84,6.83,411,.51,.16)
   for y in range(-90,91,5):
    b(0,y,2.12,.6,.7,4.88,.31 if isA else .65)
    xq=-6.53 if isA else -5.26
    b(-side*xq,y+.66 if isA else y-.91,2.72,.49,.5,3.16,.66)
    b(4.13*side,y,4.171,.288,4.98,.09,1.25)
    b((w-1.)*side,y,4.17,.31,3.73,.088,1.25)
   for yy_raw in range(-72,77,18):
    yy=yy_raw+(0 if isA else 9)
    for i in slots('A'):
     b(side*3.61,yy+i+1.851,1.81,.34,1.503,1.38,.89 if isA else .49)
     b(side*3.61,yy+i-1.851,1.81,.34,1.5,1.38,.89 if isA else .49)
    b(side*3.61,yy+9,1.81,.34,2.26,1.38,.69)
   for y in range(-57,60,12):
    b((w-.185)*side,y+.38,2.37,.17,4.93,2.02,.85)
    b((w-.275)*side,y+.38,3.12,.052,4.85,.13,red)
    b((w-.51)*side,y-3.74,1.48,.77,3.66,.47,blue)
  if isA:
   b(-5.56,49,3.64,2.46,.38,.631,.47)
   b(-5.54,48.79,3.54,2.37,.06,.368,.07)
   b(-5.73,48.743,3.791,2.01,.05,.118,.9);b(-4.01,48.83,3.635,.53,.212,.552,.68)
  else:
   b(-5.977,37,3.614,2.321,.24,.446,.96)
   b(-7.43,48.42,2.376,.18,4.56,2.21,.87);b(-7.321,48.42,3.194,.052,4.3,.09,red);b(-7.32,48.42,2.984,.052,4.29,.323,1.15)
  for s in (-1,1):
   b(0,s*(l/2+65),2.43,.56,129,5.2,.17)
   b(-3.81,s*(l/2+65),2.43,.32,129,5.2,.17)
   for yy in np.arange(l/2+4,l/2+123,12):
    b(-3.6,s*yy,3.07,.23,1.86,.17,1.)
 if world=='E':
  b(0,-4.6,-.13,60,9.2,.22,.38)
  for side in (-1,1):
   b(5.16*side,3,6.4,7.31,6,12.8,.51)
   b(4.43*side,-.055,1.61,5.37,.22,3.15,.39)
   b(1.57*side,2.7,1.42,.31,5.81,4.7,.65)
  b(0,2.7,7.58,3.14,5.86,9.03,.57);b(0,-.133,2.824,3.55,.27,.54,.94)
  b(1.51,-.81,4.27,.29,1.34,1.41,blue)
  for j in range(16):b(0,.29+j*.31,-.112-.15*j,2.88,.34,.191,.48)
  b(0,5.93,1.,3.5,.32,9.3,.24)
 if world=='R':
  rail(0,0,500,1.067);rail(7.8,0,500,1.067);rail(11.64,0,500,1.067);rail(19.44,0,500,1.067)
  edge(3.9,-118,210,4.54);edge(15.54,-118,210,4.54)
  for x in (3.9,15.54):
   b(x,-118,4.75,5.61,210,.21,.55)
   for y in range(-18,-194,-6):
    b(x,y,2.79,.21,.4,3.42,.51)
    b(x,y,4.36,5.22,.19,.47,.39)
    for side in (-1,1):b(x+side*1.87,y,4.21,.17,5.71,.1,1.25)
   b(x-.85,-48.6,3.52,1.86,.19,.54,.87)
  b(8.5,20,-5,21.,420,9.58,.41)
  b(-22,148,-9.,41,470,.27,(.13,.24,.27))
  b(-21,20,-3.69,7.83,62.,1.385,.63,-pi/4)
  b(-45,101,-4.,9.15,410,9.,.47)
  b(-14,-31.66,9.,91.,12.4,2.48,.58)
  b(-22,116,2.09,55.,8.,2.82,.37)
  for s in (-1,1):
   for i in range(15):
    h=12+((i+1)*7.4+s*9.6)%24
    b(29. if s>0 else -51.,i*13.-40,h/2.,15.,12.89,h,.49+s*.08)
   b(8*s-22,223,20,14.,22.,45.,.43)
 if world=='S':
  b(0,0,-.25,300,1370,.5,(.24,.32,.39))
  for side in (-1,1):b(113*side,0,1.49,58,1300,3.,.45)
  b(0,0,6.66,190,20,1.23,.56)
  for s in (-1,1):
   b(46*s,0,3,5.86,24,7.2,.49)
   for i in range(19):
    h=13.1*(1.-((i-9)/9)**2)+.3;b((i-9)*5.,s*8.6,7.22+h/2,1.,1.,h,blue)
  for j in range(-8,27):
   h=13.+(j*5.7%24);b(105+(j*2%4),j*18.,h/2.,19.,17.74,h,.55)
  for i in range(12):b(1294,761,25+i*50,64-4*i,64-4*i,50,.74)
  b(1294,761,350,66,66,36,.64);b(1294,761,450,32,32,22,.63);b(1294,761,608,6,6,52,.72)
 return a.bake()
@lru_cache(None)
def small(w):
 a=Block()
 if w=='gate':a.box(0,-2.375,0,.065,4.75,.084,yellow)
 if w=='lamp':a.box(0,0,0,.21,.42,.42,(1.2,.09,.02))
 if w=='off':a.box(0,0,0,.21,.42,.42,(.13,.1,.1))
 if w=='door':
  a.box(0,0,.175,.07,1.11,.35,.86)
  a.box(0,0,1.14,.07,1.11,.27,.8)
  for h in (-1,1):a.box(0,h*.46,.66,.07,.172,.69,.84)
 return a.bake()
def main(w,t):
 fbo.clear(.62,.68,.75,1.)
 if w in ('A','M'):fbo.clear(.04,.046,.06,1.)
 wall(w).draw(transform(y=-45 if w=='M' else 0))
 if w=='K':
  m=transform(-6.25,14.25,.92)
  u=gate_fraction(t)
  # boom rotates upwards around a horizontal axle
  v=-pi*.477*(1-u);m[1:3,1:3]=[[cos(v),-sin(v)],[sin(v),cos(v)]];small('gate').draw(m)
  for i in (-1,1):small('lamp' if blink(t)==(i+3)//2 else 'off').draw(transform(-5.87,14.25+i*.29,2.83+i*.235))
  for j in range(4):drawcar('K',transform(-1.83,-12-18*j+travel('K',t)),open_fraction('K',t))
 if w in ('A','M'):
  a=open_fraction(w,t)
  for j in range(-4 if w=='A' else -5,5):
   if j>=(-4 if w=='A' else -5) and j<=(3 if w=='A' else 0):drawcar(w,transform(-2.05,18*j+travel(w,t)),a)
   for k in slots(w):
    for i in (-1,1):
     small('door').draw(transform(-3.551,18*j+k+i*(.555+1.02*a),1.14))
     small('door').draw(transform(3.551,18*j+k+i*.555,1.14))
 if w=='R':
  for j in range(10):
   drawcar('J',transform(0,-34.-20*j+travel('J',t)),open_fraction('J',t))
   drawcar('B',transform(11.64,19.3+20*j+travel('B',t)))
  line='G' if t<170 else 'H'
  sign=-1 if line=='G' else 1
  for j in range(6):
   q=(travel(line,t)-18*(j-2.5))*sign
   mat=transform(-21,20,-3.,-pi/4)@transform(-1.86*sign,q,0)
   drawcar('M',mat)
def view(s,t):
 write('mvp',mvp(*s.value(t)));main(s.world,t)
 return Image.frombytes('RGB',(W,H),fbo.read(components=3,alignment=1)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
def panels():
 for j in range(0,len(shots),6):
  im=Image.new('RGB',(W*3,(H+17)*min(6,len(shots)-j)))
  d=ImageDraw.Draw(im)
  for i,s in enumerate(shots[j:j+6]):
   for k,r in enumerate((.01,.5,.98)):
    t=s.start+s.dur*r;im.paste(view(s,t),(k*W,i*(H+17)))
    d.text((k*W+8,i*(H+17)+H),f'{s.id}   {t:06.2f} s      {s.lens} mm',fill='white',font_size=13)
  im.save(dest/f'block_{j+1:02}.jpg',quality=89)
def movie(fps):
 args=['ffmpeg','-nostdin','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-i',str(dest/'temp.wav'),'-filter:v','pad=480:202:0:0','-c:v','libx264','-pix_fmt','yuv420p','-threads','2','-crf','22','-preset','veryfast','-c:a','aac','-b:a','112k','-movflags','+faststart',str(dest/'timing.mp4')]
 with subprocess.Popen(args,stdin=subprocess.PIPE) as pipe:
  for i in range(DURATION*fps):
   t=i/fps;pipe.stdin.write(view(shot_at(t),t).tobytes())
  pipe.stdin.close();assert pipe.wait()==0
if __name__=='__main__':
 if len(sys.argv)>1:movie(int(sys.argv[1]))
 else:panels()
