"""2000 series on the Kanda River. Varying incidence in open air.
The front coating and the glass body have different material slots.
"""
from form import *
from optics import Graph,rgb,link,chip,ink
@lru_cache(None)
def laminated(coating):
 # Absorption per face, green grey. Front surface adds a weak metallic lobe.
 # Fresnel dielectric handles the changing grazing angle on both surfaces.
 grey='dfebe8'
 g=Graph('側窓・外層皮膜' if coating else '側窓・合わせ硝子',grey)
 glass=g.node('BsdfGlass',-201,414)
 g.put(glass,Color=rgb(grey),IOR=1.514)
 u=g.uv()
 wipe=g.noise(u,27.4,2.3,.52,x=-1049,y=138,label='清掃後の拭き筋')
 rough=g.remap(wipe,.251,.76,.013,.036,-686,86)
 normal=g.bump(g.noise(u,2.29,2.11,.48,x=-1071,y=-300,label='圧延の揺れ'),.52,.00061,-626,-110)
 g.put(glass,Roughness=rough,Normal=normal)
 bs=glass
 if coating:
  film=g.node('BsdfAnisotropic',-203,186,'外面の薄膜')
  g.put(film,Color=rgb('e8f4f4'),Roughness=rough,Normal=normal)
  bs=g.node('MixShader',45,331)
  for i,v in enumerate((.294,glass.outputs[0],film.outputs[0])):link(g.tree,v,bs,i)
 # Pass diffuse illumination with the same nominal attenuation, as elsewhere
 # in the train, to avoid having to reconstruct specular path caustics.
 straight=g.node('BsdfTransparent',-100,-137)
 g.put(straight,Color=tuple(q*(.68 if coating else .959) for q in rgb(grey)[:3])+(1.,))
 paths=g.node('LightPath',-450,-462)
 indirect=g.math('MAXIMUM',paths.outputs['Is Shadow Ray'],paths.outputs['Is Diffuse Ray'],-191,-288)
 surf=g.node('MixShader',346,155)
 for i,v in enumerate((indirect,bs.outputs[0],straight.outputs[0])):link(g.tree,v,surf,i)
 return g.use(surf)
def end_on(ordinal,side):
 return side==(1 if ordinal==6 else -1)
def service(ordinal,side):
 return side==(1 if ordinal%2 else -1)
def clearance(ordinal,side,i,f):
 # Restricted upper opening after rain. Only one sash of the pair can drop.
 # A train has mixed ventilation states. Values are in metres.
 if i not in (1,2):return 0.
 branch=(ordinal+2*i+(1 if f<0 else 0))%5
 return (0.,.094,.159,0.,0.)[branch] if side*f>0 else 0.
def glass(a,f,p,w,h,r,seed,bow):
 # Mild roller wave and edge restraint in the solid geometry. A 9 mm
 # laminate, closed at the perimeter. Sub-mm fall of the middle of a light.
 x,y,z=p
 base=rr(w,h,r,8)
 C=[]
 for p0,p1 in zip(base,base[1:]+base[:1]):
  n=max(1,ceil(math.dist(p0,p1)/.189))
  C.extend(lerp(p0,p1,k/n) for k in range(n))
 def loop(s,side):
  points=[]
  for v,u in C:
   q=v*s;t=u*s
   curve=bow*(1-(q*2/w)**2)*(1-(t*2/h)**2)
   bias=.000216*sin(seed+q*4.96+t*1.92)*s
   points.append((x+f*(curve+bias)+side*.0045,y+q,z+t))
  return points
 # Rays at the two faces travel through the clear body and the coated
 # face once each. The narrow edges remain uncoated inside the seals.
 steps=(.058,.244,.468,.673,.831,.935,1.)
 rows=[loop(s,-1) for s in steps]+[loop(s,1) for s in steps[::-1]]
 n=len(C);last=len(rows)-1
 start=len(a.ids)
 a.loft(rows,laminated(False))
 k=a.slot(laminated(True))
 for i in range(last):
  if i==len(steps)-1:
   for j in range(n):a.smooth[start+i*n+j]=0
  elif (i>len(steps)-1)==(f>0):
   for j in range(n):a.ids[start+i*n+j]=k
 a.ids[-1 if f>0 else -2]=k

def wide(a,t,f,index,ordinal,y,z,W,H):
 X=lambda d:f*(t.x-d)
 # Fixed light, neighbouring vertically sliding sash, felt guide and the
 # brushed top extrusion. The small OPEN marking is fixed to moving glass.
 yspan=(W-.032)*.5
 for side in (-1,1):
  g=clearance(ordinal,side,index,f)
  centre=y+side*(.5*yspan+.004)
  seed=ordinal*30+f*19+index*3+side
  movable=side*f>0
  w=yspan-.008;h=H-.030
  glass(a,f,(X(.028 if movable else .021),centre,z-g),w,h,.043,seed,.00089*sin(seed*117.39))
  top=z+.5*h-g
  if movable:
   a.box((X(.031),centre,top-.005),(.024,w-.016,.018),'polish',.0028)
   a.box((X(.045),centre,top-.006),(.011,w-.03,.007),'rubber',.0015)
   a.box((X(.059),centre,top-.006),(.023,w-.044,.009),'satin',.0016)
   a.box((X(.043),centre,z+.5*h-.004),(.017,w,.013),'gasket',.001)
   a.plate((X(.0344),centre,top-.085),(.048,.055),ink('maruOpen',alpha=True),'-x' if f>0 else 'x')
   for q in (-1,1):
    Y=centre+q*(w*.5-.012)
    a.box((X(.039),Y,z-.004),(.013,.012,h-.023),'gasket',.0024)
    a.box((X(.048),Y,z-.004),(.013,.023,h-.026),'alu',.0023)
    a.box((X(.052),Y-q*.022,top-.043),(.049,.049,.053),'silver',.009)
    a.box((X(.081),Y-q*.022,top-.043),(.012,.051,.027),'rubber',.0035)
  elif index==1:
   a.plate((X(.027),centre,z+.317),(.25,.069),ink('hold',factor=.79),'-x' if f>0 else 'x')
def port(a,t,f,y,z,w,ordinal,inner):
 X=lambda d:f*(t.x-d)
 # The rolled red reveal surrounds a true round cut-out. Fit and rubber
 # sit at different depths from the larger silver interior finishing ring.
 n=13;diam=.973;D=diam
 outer=rr(w,1.17,.00042,n)
 a.annulus((X(.006),y,z+.001),outer,rr(D,D,D*.5,n),.012,t.coat)
 for off,th,od,rim,finish in [(.005,.021,D+.024,.026,'gasket'),(.013,.031,D-.008,.013,'polish'),(.024,.019,D-.027,.016,'rubber')]:
  a.frame((X(off),y,z),(od,od),th,od*.5,rim,finish,n=n)
 glass(a,f,(X(.024),y,z),D-.037,D-.037,D*.5,ordinal+f*111,.00046*sin(ordinal*1.13+f))
 if inner:
  a.annulus((X(.105),y,z+.001),outer,rr(D-.025,D-.025,D*.5,n),.027,t.inside)
  for off,th,od,rim,finish in [(.067,.075,D-.018,.023,'化粧板'),(.114,.016,D+.062,.052,'satin'),(.121,.011,D-.033,.011,'rubber')]:
   a.frame((X(off),y,z),(od,od),th,od*.5,rim,finish,n=n)
 sense=1 if y>0 else -1
 inspect=y+sense*.788
 a.slab((X(-.001),inspect,z+.106),(.236,.434),.004,.021,'gasket')
 a.slab((X(-.003),inspect,z+.106),(.224,.423),.005,.017,t.coat)
 a.slab((X(-.006),inspect,z+.01),(.071,.053),.007,.006,'丸ノ内窓柱')
 a.cyl((X(-.012),inspect,z+.011),.009,.014,'bolt','x',10)
 if end_on(ordinal,sense):
  a.plate((X(-.0034),y-.67*sense,3.118),(.376,.132),ink('maruZone'),'x' if f>0 else '-x')
@lru_cache(None)
def priority_fabric():
 from optics import PRINT
 g=Graph('優先席・琥珀のモケット','bc6a22')
 src=g.image(PRINT/'M_moq.jpg',g.uv('UV')).outputs[0]
 dye=g.node('HueSaturation',-499,271,'橙色の区別')
 g.put(dye,Hue=.588,Saturation=1.104,Value=1.05,Color=src)
 yarn=g.noise(g.uv(),928.,1.43,.649,y=-375)
 return g.surface(dye.outputs['Color'],.663,0.,0.,g.bump(yarn,.267,.00017),sheen=.181)
def end_fixture(b,t,f,y,hands,ordinal):
 # End with the short bench. y at its centre; hands points to the gangway.
 X=lambda d:f*(t.x-.133-d)
 z=t.floor
 normal='-x' if f>0 else 'x'
 p=y-hands*1.30
 if service(ordinal,f):
  b.box((X(.026),p,z+.773),(.067,1.042,.207),'化粧板',.009)
  b.box((X(.078),p,z+.91),(.175,1.075,.044),'handle',.013)
  b.box((X(.062),p,z+.752),(.016,.897,.109),'幕板',.006)
  b.plate((X(.0708),p,z+.753),(.431,.077),ink('maruSocket'),normal)
  for side in (-1,1):
   u=p+.356*side
   b.box((X(.077),u,z+.760),(.019,.086,.084),'handle',.007)
   for sign in (-1,1):b.box((X(.0873),u+sign*.0065,z+.763),(.002,.00237,.009),'blackpaint',.0004)
   b.rod((X(.048),u,z+.679),(X(.117),u,z+.679),.008,'satin',9)
   b.cyl((X(.119),u,z+.679),.014,.01,'satin','x',12)
 else:
  b.slab((X(.045),p,z+.836),(1.241,.119),.108,.044,'handle',n=8)
  b.box((X(.025),p,z+.163),(.067,1.14,.225),'化粧板',.012)
  for i in range(6):b.box((X(.059),p,z+.132+.017*i),(.004,1.088,.006),'幕板')
  b.pipe([(X(.011),p-.55,z+.669),(X(.101),p-.55,z+.663),(X(.101),p+.55,z+.663),(X(.011),p+.55,z+.669)],.016,'satin',14,.043)
  q=p-hands*.469
  b.box((X(.013),q,z+1.231),(.052,.153,.285),'室内桜',.012)
  b.plate((X(.0397),q,z+1.346),(.144,.036),ink('alarm'),normal)
  b.cyl((X(.042),q,z+1.133),.031,.019,'吊紅','x',19)
  for j in range(7):b.box((X(.041),q,z+1.225+j*.011),(.008,.108,.005),'mild')
  for j in (-1,1):
   b.cyl((X(.011),p+j*.55,z+.669),.031,.018,'alu','x',14)
def panel_line(t,ordinal,f,lo,hi,j):
 # 8/8 between doors, 4 at the other end and 2 next to each free space.
 if j in (1,2):return 8,(lo+hi)*.5,False
 sense=1 if j==3 else -1
 short=end_on(ordinal,sense)
 n=2 if short else 4
 return n,((hi if sense>0 else lo)-sense*(.119+.46)) if short else (lo+hi)*.5,short
