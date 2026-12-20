"""Cladding for M20. The edge is folded into the joint, over an aluminium jacket.
All radius and joint dimensions here are in metres. No camera-dependent coordinates.
"""
from form import *
from finishes import *
@lru_cache(None)
def porcelain(n):
 t=('cbc2ce','ccc2cf','c9c1cc')[n]
 g=Graph('御茶ノ水　淡藤色の曲面板 '+str(n+1),t)
 v=g.uv()
 # Two optical lobes, a polished skin and the opaque body of the fired coat.
 a=g.noise(v,4.28,3.21,.56,-1100,389,label='清拭の広がり')
 m=g.noise(g.scale(v,(9.,9.,48.),y=-242),1.07,2.7,.61,-1060,24,label='拭き跡')
 p=g.noise(v,432.,1.3,.612,-1093,-370,label='表面')
 q=g.noise(v,21.7,1.79,.59,-1162,-673,label='わずかなうねり')
 tone=g.remap(a,.198,.861,.955,1.027,-748,556)
 c=g.colors(rgb(t),tone,1.,'MULTIPLY',-440,511)
 r=g.remap(g.colors(a,m,.314,x=-745,y=173),.212,.812,.114,.237,x=-466,y=38)
 n1=g.bump(q,.315,.000278,-599,-620)
 n2=g.bump(p,.219,.000046,-288,-331,n1)
 g.surface(c,r,.025,.311,n2,IOR=1.535)
 q=next(x for x in g.nodes if x.type=='BSDF_PRINCIPLED')
 link(g.tree,g.remap(m,.21,.76,.063,.136,x=-266,y=-71),q,'Coat Roughness')
 link(g.tree,n1,q,'Coat Normal')
 return g.m
def tile(b,w,a,z,idx,j,close):
 # Four shells each have a 3.1 mm seam and two rounded returns. Their small
 # radius changes the grazing reflection while the central face remains a true arc.
 mat=porcelain((idx+2*j)%3) if idx<4 else '青緑' if idx==4 else '真珠'
 segs=34 if close else 14
 if not close:
  b.cyl((0,0,(a+z)/2),w,z-a,mat,'z',segs*4)
  return
 # Centre seam at each diagonal. The backing cylinder sits 4 mm below the glaze.
 for s in range(4):
  u=(s*.5+.25)*pi
  h=.00156/w
  d0=u+h;d1=u+pi/2-h
  nang=[(d0,.00154),(d0+.00018/w,.00067),(d0+.000619/w,.000172)]
  line=nang+[(d0+.00151/w+((d1-d0)-.00302/w)*k/segs,0.) for k in range(segs+1)]
  line+=[(d1+d0-t,l) for t,l in reversed(nang)]
  # Inner boundary follows the outer arc. This is a sealed piece with a hidden backing.
  ring=[]
  for t,l in line:ring.append(((w-l)*cos(t),(w-l)*sin(t)))
  for t,l in reversed(line):
   ring.append(((w-.0052)*cos(t),(w-.0052)*sin(t)))
  # Roll the two horizontal edges 1.3 mm towards the core. The returns are
  # tangent to each corner. At distances of several metres this reads as a pinlight.
  cross=[(a,.00139),(a+.000256,.000602),(a+.000673,.000181),(a+.00148,0.),
         (z-.00148,0.),(z-.000673,.000181),(z-.000256,.000602),(z,.00139)]
  loops=[]
  for v,d in cross:
   loops.append([(x*(1-d/w),y*(1-d/w),v) for x,y in ring])
  b.loft(loops,mat)
def plinth(b,w,near):
 # The concrete core continues through the tile bed. The precast heel, flexible
 # toe and folded ferrule seat below finished floor, independent of grout depth.
 n=96 if near else 64
 r=w+.013
 b.lathe(Z,[(r-.003,-.018),(r,-.008),(r,.126),(r-.0005,.129),(r-.004,.132)],'aggregate','z',n)
 b.lathe(Z,[(r-.002,-.008),(r+.009,-.008),(r+.009,.013),
  (r+.0084,.014),(r+.0051,.0155),(r+.0039,.0165),
  (r+.0039,.024),(r+.0029,.025),(r-.002,.025)],'weld','z',n,True)
 b.lathe(Z,[(r+.004,-.014),(r+.022,-.014),(r+.022,.0007),
  (r+.019,.0014),(r+.0155,.0022),(r+.0128,.004),(r+.0108,.0064),
  (r+.009,.0115),(r+.004,.0115)],'gasket','z',n,True)
 b.torus((0,0,.137),w+.002,.006,'satin','z',n,7)
def clad(b,w,h,j,near):
 b.cyl((0,0,h*.5),w-.00393,h,'扉炭','z',128 if near else 48)
 for i,(a,z) in enumerate([(.139,.684),(.688,1.237),(1.241,1.791),(1.795,2.345),(2.35,2.394),(2.396,h)]):
  tile(b,w,a,z,i,j,near)
 if not near:
  for i in range(4):
   u=(i*.5+.25)*pi
   b.cyl((w*cos(u),w*sin(u),h*.5),.00145,h-.263,'扉炭','z',5)
 for v in (2.338,2.396):b.torus((0,0,v),w,.0021,'alu','z',80 if near else 48,5)
