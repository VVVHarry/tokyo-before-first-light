"""Glazing and inside-mounted shades for the two sides of the Kanda.
The coating acts on reflection. Body tint acts on transmission, once per
closed panel. Model an optically thin parallel plate with the real perimeter
and both physical surfaces. There are no lookup images of the skyline.
"""
from form import *
from optics import Graph,rgb,link,palette
# Single-pass linear transmittance through the coloured substrate after a
# reflection. The neutral coating constant supplements clear-glass Fresnel.
spec={
 'tower青緑ハーフミラー':(.216,(.386,.661,.578),(.428,.857,.968),.053),
 'tower銅色熱線吸収':(.047,(.614,.496,.377),(.971,.817,.679),.059),
 'tower旧館透明':(.043,(.908,.96,.903),(.967,.982,.981),.036),
 'tower青灰複層':(.096,(.649,.831,.811),(.787,.866,.976),.049),
 'towerclear':(.119,(.813,.893,.889),(.971,.985,.994),.032),
 'towerjade':(.197,(.507,.768,.686),(.761,.953,.959),.045),
 'towergrey':(.186,(.619,.713,.721),(.913,.967,.999),.027),
 'towerbronze':(.171,(.756,.613,.464),(.996,.897,.756),.040),
 'storeglass':(.041,(.889,.936,.921),(.984,.995,1.),.034),
}
@lru_cache(None)
def coated(name):
 coating,tint,reflect,r=spec[name]
 g=Graph(name,tuple(.32*v for v in tint))
 g.out.location=(1310,131)
 geom=g.node('NewGeometry',-1441,616)
 w=g.noise(g.uv(),.647,1.37,.49,y=0,label='板ガラスの反り')
 d=g.noise(g.uv(),13.61,2.64,.54,y=-381,label='水拭き')
 norm=g.bump(w,.825,.0056 if name!='storeglass' else .0036,-721,2)
 fres=g.node('Fresnel',-426,494,'入射角')
 g.put(fres,IOR=1.52,Normal=norm)
 reflectance=g.remap(fres.outputs[0],0.,1.,coating,1.,-190,549)
 specular=g.node('BsdfAnisotropic',4,113,'実景の反射')
 g.put(specular,Color=rgb(reflect),Roughness=g.remap(d,.29,.84,r,r+.027,-427,-205),Normal=norm)
 transparent=g.node('BsdfTransparent',4,348,'着色透過')
 g.put(transparent,Color=rgb(tint))
 # Apply the combined optical transfer at entry only, including shadow rays.
 m=g.node('MixShader',433,261,'板硝子')
 for i,s in enumerate([reflectance,transparent.outputs[0],specular.outputs[0]]):link(g.tree,s,m,i)
 leave=g.node('BsdfTransparent',583,-61,'裏面')
 both=g.node('MixShader',921,159)
 for i,s in enumerate([geom.outputs['Backfacing'],m.outputs[0],leave.outputs[0]]):link(g.tree,s,both,i)
 mat=g.use(both)
 mat['normal_R']=coating+(1.-coating)*(.52/2.52)**2
 mat['normal_T_rgb']=[v*(1.-mat['normal_R']) for v in tint]
 return mat
palette.update({
 '羽根 銀白':('c9c9bd',.542,.197,.022,'zinc'),
 '羽根 卵殻':('d1c7a9',.527,.108,.018,'lining'),
 '羽根 薄青':('9faeae',.481,.196,.014,'zinc'),
 'レール アルミ':('93958d',.401,.621,.013,'zinc')
})
def slats(b,u,width,top,h,code,side=False):
 # Venetian blind. Slats are shingled and catch daylight at a different
 # angle from the sill and the draw rail. One operation per office.
 run=.212 if side else .239
 def point(x,y,z):return (u+y,side[0]-x*side[1],z) if side else (x,u+y,z)
 m=['羽根 銀白','羽根 卵殻','羽根 薄青','羽根 銀白'][code%4]
 b.box(point(run,0,top-.019),(width,.078,.041) if side else (.078,width,.041),'レール アルミ')
 gap=.042
 n=max(3,int((h-.055)/gap))
 rot=.246+.147*(code%6)
 for i in range(n):
  p=point(run,0,top-.047-i*gap)
  if side:b.box(p,(width,.053,.0019),m,r=(rot*side[1],0,0))
  else:b.box(p,(.053,width,.0019),m,r=(0,rot,0))
 stop=top-.044-n*gap
 b.box(point(run,0,stop),(width,.046,.019) if side else (.046,width,.019),m)
 for s in (-1,1):
  b.cyl(point(run-.022,s*width*.369,(top+stop)/2),.0025,top-stop,'暗鋼','z',5)

