"""Foliage with individual blades, petioles, secondary branches and tapered trunks."""
from form import *
from finishes import *
palette.update({
 '陶鉢':('a8664e',.736,.071,.016,'stone'),
 '磁器鉢':('dfd8cd',.443,.041,.07,'ceramic'),
 '黒鉢':('2d3535',.523,.046,.023,'abs'),
 '古土':('362c21',.778,.03,0.,'dark'),
 '幹':('463e32',.703,.066,0.,'dark'),
 '若木':('68563e',.669,.061,0.,'dark'),
 '蔓':('48442b',.651,.067,0.,'dark')
})
@lru_cache(None)
def chlorophyll(i,wet=False):
 col=['253e25','415c2c','537131','749346','628238','2e522d','335834','506036','5a6731','858435','94804b','853c24','c9a054','704527','445727','556e3b','638a49','364c37','6c7a48','556735'][i]
 g=Graph('葉緑素 %02d'%i+(' 雨' if wet else ''),col)
 a=g.node('BsdfPrincipled',-323,394)
 c=g.uv('Generated');noise=g.noise(c,4.,1.33,.53,x=-1016,y=425)
 shade=g.colors(colorprod(col,.719),colorprod(col,1.093),noise,x=-662,y=495)
 g.put(a,Base_Color=shade,Roughness=.327 if wet else .517,Coat_Weight=.111 if wet else .012,Specular_IOR_Level=.297)
 b=g.node('BsdfTranslucent',-336,-105)
 g.put(b,Color=colorprod(col,1.306))
 m=g.node('MixShader',162,238)
 for j,q in enumerate([.249,a.outputs[0],b.outputs[0]]):link(g.tree,q,m,j)
 return g.use(m)
def blade(b,x,y,z,angle,rise,L,w,drop,mat,n=7):
 # Arc from live stem, scooped centre, folded ridge. The underside has a transmitted component.
 d=V((cos(angle),sin(angle),0));u=V((-sin(angle),cos(angle),0));base=V((x,y,z));up=V((0,0,1))
 rows=[]
 for i in range(n+1):
  t=i/n;k=(sin(t*pi)**.62+.006)*w
  pos=base+L*(d*t+up*(rise*t-drop*t*t))
  rows.append([pos+u*(s*k*.5)+up*(.141*k*(1-abs(s))+.136*k*t*s) for s in [-1,0,1]])
 b.patch(rows,mat)
def pot(p,s=1.,plant='spike',seed=622,wet=True):
 rng=random.Random(seed)
 b=Shape('植木鉢 '+str(seed))
 radius=rng.uniform(.136,.173);h=rng.uniform(.232,.301)
 b.lathe(Z,[(radius*.7,.0),(radius*.723,.014),(radius*.78,.024),(radius*.97,h-.047),(radius*1.046,h-.04),(radius*1.057,h-.008),(radius*1.014,h),(radius*.94,h),(radius*.89,h-.024),(radius*.858,h-.075)],rng.choice(['陶鉢','黒鉢','磁器鉢']),n=23)
 b.cyl((0,0,h-.046),radius*.921,.017,'古土','z',21)
 for i in range(17):
  a=rng.uniform(0,T);r=radius*rng.uniform(.145,.867)
  b.ball((r*cos(a),r*sin(a),h-.035),(rng.uniform(.007,.016),.006,.006),'古土' if i%3 else 'sleeper',7,3)
 if plant=='spike':
  b.rod((0,0,h-.045),(.034,.035,h+.672),.034,'若木',10,.022)
  for j in range(14):b.cyl((j*.00245,j*.00254,h+.049*j),.036-.00088*j,.011,'幹','z',10,.029)
  for i in range(46):
   ang=i*2.399963;level=i/46.
   sec=.22+.46*level
   blade(b,.034*level,.035*level,h+sec,ang,rng.uniform(.79,1.534),rng.uniform(.186,.391),rng.uniform(.022,.058),(1.-level)*1.74+.392,chlorophyll(rng.choice([2,4,5,7,9,15,16]),wet))
 elif plant=='grass':
  for i in range(64):
   a=i*2.399963
   blade(b,.046*cos(a),.046*sin(a),h-.047,a,rng.uniform(1.796,2.927),rng.uniform(.126,.284),rng.uniform(.014,.031),rng.uniform(.886,2.822),chlorophyll(rng.choice([1,3,4,6,12,15]),wet),7)
 elif plant=='bush':
  for i in range(14):
   a=i*2.399963;reach=rng.uniform(.06,.208)
   start=V((cos(a)*.032,sin(a)*.032,h-.052));end=V((cos(a)*reach,sin(a)*reach,h+rng.uniform(.081,.481)))
   b.rod(start,end,.0038,'蔓',6,.0023)
   for j in range(14):
    u=j/14.;q=(1-u)*start+u*end
    blade(b,*q,a+j*2.47,rng.uniform(.132,.915),rng.uniform(.052,.102),rng.uniform(.018,.053),rng.uniform(.285,.942),chlorophyll(rng.choice([1,2,3,5,6,15,17]),wet),4)
 o=b.finish(p);o.scale=(s,s,s);return o
