"""Loop pile sample swatches in unit-space. Bespoke jacquard patterns for five fleets."""
from paper import *
def pattern():
 w,h=1024,896
 rnd=np.random.default_rng(33551)
 for c in 'AMKJB':
  bg={'A':'#962e37','M':'#29292b','K':'#794444','J':'#b48463','B':'#314c70'}[c]
  a=Sheet(w,h,bg)
  if c=='M':
   for y in range(-20,h+20,14):
    for x in range(-12,w+12,14):
     u=(x-512)/435
     s=(1-abs(u)**1.28+.052*cos(y/149))
     if s>0:a.dot(x+(y%28)//3,y,1+9.4*s,'#af1d37' if x%3 else '#c3223d')
   for x in range(0,w,18):
    a.line([(x,0),(x,h)],'#432736',1)
  if c=='A':
   for row in range(-1,10):
    y=row*112
    for col in range(-2,11):
     x=col*109+row%2*54
     a.poly([(x-54,y+55),(x+54,y+55),(x,y-56)],['#632934','#982b32','#a73546','#822739','#bb3c3f','#cc5551'][(row*5+col*7)%6])
     a.poly([(x-30,y+33),(x+30,y+33),(x,y-33)],['#972537','#ae333e','#cc4e47','#692535'][(row*5+col*3)%4])
     a.line([(x-46,y+47),(x+46,y+47),(x,y-46),(x-46,y+47)],'#94283d',4)
  if c=='J':
   for i in range(1670):
    x,y=rnd.integers([-18,-30],[w,h])
    width=int(rnd.integers(7,32));height=int(rnd.integers(17,51))
    a.rect(x,y,width,height,rnd.choice(['#bf735d','#a96656','#df9668','#d9b681','#b68365','#b89977','#936350','#e5ac81','#b6875c','#d8aa7b','#d78758','#b76551','#c69e86']))
  if c=='K':
   for x in range(45,w,172):
    a.rect(x,0,10,h,'#602f32');a.rect(x-5,0,4,h,'#8b5d58');a.rect(x+11,0,5,h,'#884947')
  if c=='B':
   for i in range(0,w,42):
    for j in range(0,h,47):
     a.line([(i,j),(i+18,j+23),(i+5,j+32)],'#66829c' if (i+j)%5 else '#4a6c88',5)
  ar=np.asarray(a.im).astype(float)
  y,x=np.mgrid[:h,:w]
  noise=rnd.normal(0,.054,(h,w))+.051*np.sin(TAU*x/4.7)+.038*np.cos(TAU*(y/5.4+x/13.2))
  ar*=np.clip(1.+noise,.57,1.28)[:,:,None]
  Image.fromarray(np.clip(ar,0,255).astype('uint8')).save(dest/(c+'_moq.jpg'),quality=93,subsampling=0)
TAU=2*pi
if __name__=='__main__':pattern()
