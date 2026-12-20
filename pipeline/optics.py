"""The materials in this file are editable Cycles shader graphs.
Color chips are albedo sRGB. Temperature offsets and all radiance are scene-linear.
The geometry uses metres so frequently replaced parts retain the same pattern size.
"""
import bpy,math
from pathlib import Path
from functools import lru_cache
root=Path(__file__).resolve().parents[1]
PBR=root/'assets/pbr';PRINT=root/'assets/prints'
def rgb(x):
 if isinstance(x,str):
  x=x.lstrip('#')
  if len(x)==3:x=''.join(c+c for c in x)
  if len(x)!=6:raise ValueError(x)
  def dec(a):return a/12.92 if a<.04045 else ((a+.055)/1.055)**2.4
  return tuple(dec(int(x[i:i+2],16)/255.) for i in (0,2,4))+(1.,)
 if isinstance(x,(int,float)):return (x,x,x,1.)
 return tuple(x[:3])+(1.,)
def colorprod(a,b):
 return tuple(x*y for x,y in zip(rgb(a),rgb(b)))
def bitmap(path,data=False):
 f=Path(path).resolve()
 if not f.is_file():raise FileNotFoundError(str(f))
 i=bpy.data.images.load(str(f),check_existing=True)
 if data and i.colorspace_settings.name!='Non-Color':i.colorspace_settings.name='Non-Color'
 return i
def link(tree,s,node,sock):
 if isinstance(s,bpy.types.NodeSocket):tree.links.new(s,node.inputs[sock])
 else:node.inputs[sock].default_value=s
class Graph:
 def __init__(self,name,chip='808080'):
  m=self.m=bpy.data.materials.new(name);m.use_nodes=True;m.diffuse_color=rgb(chip)
  self.tree=m.node_tree;self.nodes=self.tree.nodes;self.nodes.clear()
  self.out=self.node('OutputMaterial',700,170)
  self._coord=None
 def node(self,kind,x,y,label=''):
  q=self.nodes.new('ShaderNode'+kind);q.location=(x,y)
  if label:q.label=label
  return q
 def put(self,q,**kw):
  for k,v in kw.items():link(self.tree,v,q,k.replace('_',' '))
  return q
 def use(self,n):
  link(self.tree,n.outputs[0],self.out,'Surface')
  return self.m
 def uv(self,channel='Object'):
  if not self._coord:self._coord=self.node('TexCoord',-1660,40)
  return self._coord.outputs[channel]
 def scale(self,v,f,x=-1420,y=90):
  q=self.node('VectorMath',x,y);q.operation='MULTIPLY'
  link(self.tree,v,q,0);q.inputs[1].default_value=(f,f,f) if isinstance(f,(int,float)) else f
  return q.outputs[0]
 def offset(self,v,f,x=-1220,y=90):
  q=self.node('VectorMath',x,y);q.operation='ADD'
  link(self.tree,v,q,0);link(self.tree,f,q,1)
  return q.outputs[0]
 def math(self,op,a,b,x,y):
  q=self.node('Math',x,y);q.operation=op
  link(self.tree,a,q,0);link(self.tree,b,q,1)
  return q.outputs[0]
 def remap(self,s,a,b,u,v,x=-475,y=-160,clamp=True):
  q=self.node('MapRange',x,y)
  q.clamp=clamp
  for j,c in enumerate([s,a,b,u,v]):link(self.tree,c,q,j)
  return q.outputs[0]
 def colors(self,a,b,t,op='MIX',x=-290,y=330):
  q=self.node('MixRGB',x,y);q.blend_type=op
  for i,z in enumerate([t,a,b]):link(self.tree,z,q,i)
  return q.outputs[0]
 def noise(self,v,f,d=2.,rough=.5,x=-985,y=-415,label=''):
  q=self.node('TexNoise',x,y,label)
  self.put(q,Vector=v,Scale=f,Detail=d,Roughness=rough)
  return q.outputs[0]
 def image(self,path,vec=None,data=False,box=False,x=-930,y=270,interp='Linear',wrap='REPEAT'):
  q=self.node('TexImage',x,y)
  q.image=bitmap(path,data);q.interpolation=interp;q.extension=wrap
  if box:q.projection='BOX';q.projection_blend=.14
  if vec is not None:self.put(q,Vector=vec)
  return q
 def bump(self,b,amp,width,x=-35,y=-455,normal=None):
  q=self.node('Bump',x,y)
  self.put(q,Height=b,Distance=width,Strength=amp)
  if normal is not None:self.put(q,Normal=normal)
  return q.outputs[0]
 def surface(self,col,rough,metal=0.,coat=0.,norm=None,rad=0.,sheen=0.,**kw):
  b=self.node('BsdfPrincipled',260,240)
  self.put(b,Base_Color=col,Roughness=rough,Metallic=metal,Coat_Weight=coat,Coat_Roughness=.134,Sheen_Weight=sheen,**kw)
  if norm is not None:self.put(b,Normal=norm)
  if rad:
   self.put(b,Emission_Color=col,Emission_Strength=rad);self.m.cycles.emission_sampling='NONE'
  return self.use(b)
def pigment(name,ch,r=.42,met=0.,coat=0.,kind='',glow=0.):
 g=Graph(name,ch);col=rgb(ch);norm=None;sheen=0.
 if kind:
  uv=g.uv()
  if kind in ['hairline','steel','zinc','rail','polish']:
   sz={'rail':(520,1.9,440),'polish':(12,17,1170),'hairline':(24,7,1550),'steel':(43,3,305),'zinc':(59,64,51)}
   v=g.scale(uv,sz[kind],y=-340)
   a=g.noise(v,1.,1.48,.6,y=-400,label='研磨目')
   b=g.noise(uv,10.,2.1,.56,y=200,label='表面の曇り')
   variance=g.colors(a,b,.28,x=-697,y=-130)
   ampl=.058 if kind=='polish' else .089
   r=g.remap(variance,.18,.83,max(.025,r-ampl),r+ampl)
   col=g.colors(col,g.remap(b,.19,.8,.59,1.,x=-525,y=250),.34,'MULTIPLY')
   norm=g.bump(a,.132 if kind!='zinc' else .21,.000049 if kind!='zinc' else .00048)
  elif kind in ['lacquer','paint','ceramic','abs','rubber','enamel','lining']:
   roughness={'lacquer':(.047,321.,.000038),'paint':(.097,200.,.00013),'ceramic':(.045,28.,.000147),'abs':(.109,668.,.00004),'rubber':(.105,331.,.000128),'enamel':(.072,290.,.000061),'lining':(.115,185.,.00021)}
   spread,d,t=roughness[kind]
   a=g.noise(uv,6.12,2.73,.59,y=200,label='清掃のむら')
   h=g.noise(uv,d,1.74,.55,y=-330,label='梨地')
   r=g.remap(a,.17,.84,max(.015,r-spread),r+spread,x=-341,y=-58)
   norm=g.bump(h,.19,t)
   if kind in ('rubber','paint','lining'):
    col=g.colors(col,g.remap(a,.16,.79,.69,1.,x=-573,y=341),.79,'MULTIPLY')
  elif kind in ['cast','iron','brake','dark','stone','asphalt']:
   a=g.noise(uv,3.45,4.,.73,y=281,label='経年')
   b=g.noise(uv,87.,3.,.68,y=-208,label='酸化')
   fac=g.remap(a,.31,.68,.09,.95,x=-704,y=327)
   col=g.colors(colorprod(ch,.59),colorprod(ch,1.26),fac)
   r=g.remap(b,.21,.84,r-.12,min(1.,r+.19),x=-503,y=-90)
   norm=g.bump(b,.36,.0017 if kind in ['brake','stone','asphalt'] else .00098)
  elif kind in ['cloth','wool','moire','vinyl']:
   uv2=g.scale(uv,(1040,318,705),y=-400)
   a=g.noise(uv,36.,2.18,.74,y=300);b=g.noise(uv2,1.,1.4,.62)
   col=g.colors(colorprod(ch,.64),colorprod(ch,1.16),g.remap(a,.29,.66,.025,.97,x=-520,y=281))
   r=g.remap(b,.15,.83,r-.1,r+.085)
   norm=g.bump(b,.22,.000145);sheen=.224 if kind!='vinyl' else .048
  else:raise ValueError(kind)
 return g.surface(col,r,met,coat,norm,glow,sheen)
def stone(name,base,metres=2.,mult=(1,1,1),rough=1.,depth=.006,drift=.08,metal=.0,coat=.0,wet=0):
 g=Graph(name,'848281')
 coords=g.uv()
 uv=g.scale(coords,(1/metres,)*3,y=140)
 if drift:
  w=g.node('TexNoise',-1660,-300,'施工差')
  g.put(w,Vector=coords,Scale=.47,Detail=1.62)
  uv=g.offset(uv,g.scale(w.outputs['Color'],drift,y=-280),-1160,69)
 tex=lambda key,data,y:g.image(PBR/(base+'_'+key+'.jpg'),uv,data,True,x=-945,y=y).outputs['Color']
 col=tex('Diffuse',False,661)
 rv=tex('Rough',True,237)
 dirt=g.noise(coords,.87,3.46,.67,x=-858,y=-655,label='補修の履歴')
 col=g.colors(col,rgb(mult),1.,'MULTIPLY',x=-557,y=660)
 variation=g.remap(dirt,.22,.75,.69,1.03,x=-313,y=503)
 col=g.colors(col,variation,.71,'MULTIPLY',x=-96,y=609)
 r=g.math('MULTIPLY',rv,rough,-538,158)
 if wet:
  fac=g.remap(dirt,.4,.62,.04,wet,x=-571,y=-659)
  r=g.math('MULTIPLY',r,g.math('SUBTRACT',1.,fac,-340,-452),-94,103)
  col=g.colors(col,(.4,.46,.52,1),fac,'MULTIPLY',x=60,y=515)
  coat=g.math('MULTIPLY',fac,.47,-58,-681)
 norm=None
 if depth>0:
  h=tex('Displacement',True,-187) if (PBR/(base+'_Displacement.jpg')).exists() else rv
  norm=g.bump(h,.62,depth)
 return g.surface(col,r,metal,coat,norm)
def glaze(name,tint,rough=.018,ior=1.515,bow=.0):
 # A double-surface solid with normal incidence entry and exit. Shadow visibility
 # is tinted analytically so that a caustic solver is not needed for fixtures.
 g=Graph(name,tint)
 q=g.node('BsdfGlass',-90,331)
 g.put(q,Color=rgb(tint),Roughness=rough,IOR=ior)
 if bow:
  u=g.uv()
  w=g.noise(u,1.48,2.37,.5,y=130,label='強化ガラスの反り')
  fine=g.noise(u,18.2,3.12,.5,y=-340,label='拭き取り')
  normal=g.bump(w,.52,bow,-408,257)
  g.put(q,Normal=normal,Roughness=g.remap(fine,.29,.76,rough,rough+.032))
 tr=g.node('BsdfTransparent',-100,-54)
 g.put(tr,Color=colorprod(tint,.944))
 lp=g.node('LightPath',-561,-571)
 m=g.node('MixShader',318,113)
 fac=g.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray'],-264,-370)
 for i,v in enumerate([fac,q.outputs[0],tr.outputs[0]]):link(g.tree,v,m,i)
 return g.use(m)
def ink(file,rad=0.,r=.375,metal=.0,alpha=False,chip='b6b4a9',factor=1.):
 return ('print',file,rad,r,metal,alpha,chip,factor)
def printed(file,rad,r,metal,alpha,chip,factor):
 name=f'印刷 {file} {rad:g}'
 g=Graph(name,chip)
 path=PRINT/file
 if not path.suffix:path=path.with_suffix('.png')
 q=g.image(path,g.uv('UV'),wrap='EXTEND')
 c=q.outputs['Color']
 if factor!=1:c=g.colors(c,rgb(factor),1.,'MULTIPLY')
 args={'Alpha':q.outputs['Alpha']} if alpha else {}
 g.surface(c,r,metal,rad=rad,**args)
 return g.m
def chip(c,r=.4,met=0.,coat=0.,kind='',emit=0):
 return ('chip',c,r,met,coat,kind,emit)
def lit(c,rad,r=.27):return chip(c,r,0,0,'',rad)
palette={
 '銅':('654d37',.355,.674,0.,'steel'),
 'satin':('a7a9a8',.285,.83,0,'hairline'),
 'bronze':('af8561',.287,.84,0,'steel'),
 'brass':('b29a62',.254,.82,.07,'polish'),
 'polar':('dddfd9',.285,.05,.084,'abs'),
 'polish':('c1c3c3',.116,.96,.03,'polish'),
 'inox':('acacab',.247,.903,0.,'steel'),
 'silver':('c4c5bf',.267,.8,0.,'hairline'),
 'alu':('a5a6a4',.344,.72,0.,'zinc'),
 'gi':('92938f',.399,.724,0.,'zinc'),
 'tin':('c4c8c9',.46,.57,0.,'zinc'),
 'bolt':('90908a',.354,.826),
 'mild':('5e605c',.413,.65,0,'steel'),
 'weld':('4d4c49',.437,.61,0,'cast'),
 'bogie':('504f4b',.56,.35,0,'cast'),
 'brake':('49423a',.59,.45,0,'brake'),
 'spring':('353434',.499,.49,0,'iron'),
 'axle':('393835',.478,.67,0,'steel'),
 'cast':('645c56',.58,.42,0,'cast'),
 'dull':('777977',.424,.327,0,'cast'),
 'soot':('292825',.635,.181,0,'dark'),
 'rail':('a2a19a',.212,.86,0,'rail'),
 'railweb':('60483a',.58,.46,0.,'brake'),
 'sleeper':('736e67',.72,.1,0.,'stone'),
 'rust':('824931',.661,.2,0.,'brake'),
 'void':('101113',.682,0.),
 'wire':('28292b',.43,.075),
 'rubber':('202123',.516,.009,0.,'rubber'),
 'tread':('323031',.494,.028,0,'rubber'),
 'black':('202328',.259,.042,.112,'abs'),
 'piano':('14191d',.165,.17,.38,'lacquer'),
 'blackmail':('313538',.361,.457,.086,'paint'),
 'blackpaint':('2d3034',.334,.19,.117,'enamel'),
 'chrome':('d5d6d4',.082,.982),
 'gasket':('1b1c1e',.292,.066),
 'cable':('343539',.42,.09),
 'handle':('242427',.304,0.,.15,'abs'),
 'poly':('d4d1ca',.319,.0,.08,'abs'),
 'paper':('c8c7bb',.65,0.),
 'ivory':('dad5c6',.364,.014,.058,'enamel'),
 'buff':('b1aa98',.441,.03,.05,'paint'),
 'white':('d6d6d2',.337,.13,.068,'paint'),
 'whitecoat':('e2e1d9',.222,.14,.26,'enamel'),
 'station':('c9c3b3',.398,.09,.11,'paint'),
 'greybox':('a6a598',.35,.084,.084,'paint'),
 'cream':('c1b8a5',.48,.087,0.,'paint'),
 'blind':('e4af20',.406,.04,.07,'rubber'),
 'zebra':('e6b621',.382,.11,.12,'paint'),
 'lemon':('efc82e',.332,.05,.13,'abs'),
 'green':('378677',.331,.17,.131,'paint'),
 'red':('ba292a',.271,.16,.21,'enamel'),
 'tile':('d7d3ca',.244,.02,.12,'ceramic'),
 'cement':('77746d',.715,.02,0.,'stone'),
 'screen':('15191d',.151,.29,.19),
 'porcelain':('dadbd6',.182,.015,.29,'ceramic'),
 'head':('ffebce',.227,0.,.035,'',16.),
 'tube':('eeeecd',.197,.0,.09,'',5.6),
 'cold':('e2f0fa',.192,.0,.08,'',6.7),
 'toplight':('f3f1e8',.237,.0,.058,'',6.2),
 'redled':('ff320c',.173,.05,.04,'',4.1),
 'goldled':('ffac3a',.187,.05,.08,'',3.2),
 'greenled':('5bea92',.174,.065,.07,'',2.5),
 'lens':('5b1917',.149,.239,.29,'lacquer'),
 'pavement':('807e79',.651,.02,0.,'stone'),
 'grout':('767470',.711,.018,0.,'stone'),
 'slip':('4d4a44',.647,.0,0.,'asphalt'),
}
surfaces={
 'asphalt':('asphalt_02',3.45,(.55,.57,.6),.93,.0045,.036,.016,.0,.68),
 'macadam':('asphalt_02',2.28,(.46,.48,.53),1.,.0051,.079),
 'paleform':('concrete_wall_005',4.12,(1.21,1.18,1.13),.97,.0045,.037),
 'form':('concrete_wall_005',3.86,(.74,.717,.701),1.,.007,.04),
 'tarmac':('gravel_concrete_02',1.43,(.458,.44,.437),.927,.003,.054),
 'wall':('painted_concrete',3.46,(.86,.84,.8),.94,.0017,.06),
 'darkcon':('brushed_concrete_03',2.64,(.33,.304,.292),.914,.005,.07),
 'aggregate':('gravel_concrete_02',2.16,(.8,.81,.824),.98,.0047,.061),
 'brushed':('brushed_concrete_03',2.91,(.797,.778,.74),.927,.0035,.053),
 'kerb':('chipped_concrete',1.63,(.696,.673,.663),.97,.006,.05),
 'wetcon':('concrete_floor_02',2.82,(.526,.527,.55),.864,.004,.045,.023,.13,.684),
 'floor':('concrete_floor_02',3.53,(.828,.835,.844),.94,.0029,.07),
 'ballast':('gravel_floor_03',1.97,(.6,.587,.59),.91,.024,.138),
 'scabs':('rusty_metal_02',1.88,(.69,.642,.626),.949,.0031,.08,.654),
 'worn':('metal_plate',2.24,(.72,.689,.662),.798,.0012,.05,.824),
 'bark':('japanese_zelkova_bark',1.58,(.631,.58,.5),.96,.018,.016),
 'wood':('rough_wood',2.66,(.76,.689,.651),1.,.005,.012),
 'birch':('fine_grained_wood',1.92,(.988,.887,.79),.706,.00015,.014,.018,.2),
 'walnut':('fine_grained_wood',1.87,(.173,.16,.161),.743,.0001,.006,.021,.163)
}
glasses={
 'window':('edf6f4',.009,1.515,.00078),
 'pane':('f8fafa',.005,1.515,.000214),
 'smoke':('a6b6bc',.023,1.512,.00059),
 'marine':('c6e3e5',.014,1.523,.00066),
 'storeglass':('e3ebea',.016,1.51,.00126),
 'lensglass':('f2f0e5',.029,1.51,.0),
 'guardglass':('e6f1f0',.017,1.51,.00075),
 'droplet':('feffff',.011,1.333,0.)
}
@lru_cache(maxsize=None)
def resolve(key):
 if isinstance(key,bpy.types.Material):return key
 if isinstance(key,tuple):
  if key[0]=='print':return printed(*key[1:])
  if key[0]=='chip':return pigment(str(key[1])+' '+str(key[5]),*key[1:])
 if key in surfaces:return stone(key,*surfaces[key])
 if key in glasses:
  if bpy.context.scene.get('Reel')=='R' and (key.startswith('tower') or key=='storeglass'):
   from riverglass import coated
   return coated(key)
  return glaze(key,*glasses[key])
 if key in palette:return pigment(key,*palette[key])
 if key.startswith('#'):return pigment(key,key)
 raise KeyError('Unspecified finish '+repr(key))
@lru_cache(None)
def moquette(k):
 g=Graph('モケット '+k,{'A':'98293b','M':'8e1837','J':'ac735f','K':'753438','B':'344f73'}[k])
 src=g.image(PRINT/(k+'_moq.jpg'),g.uv('UV')).outputs[0]
 thread=g.noise(g.uv(),930.,1.28,.63,y=-357,label='パイル')
 micro=g.bump(thread,.268,.00018)
 g.surface(src,.679,.0,.0,micro,sheen=.192)
 return g.m
