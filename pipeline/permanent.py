"""Permanent way, service walk and contact gear. Local railway axis +Y, rail top Z=0.
A nominal flangeway and a separate check rail, never intersecting the running curve.
"""
from form import *
from optics import *
from running_gear import TYPES,wire_height
palette.update({
 '湿軌':('a5a2a3',.155,.935,.017,'rail'),
 '頭頂':('b9b8ae',.168,.895,.024,'rail'),
 '砕石1':('564940',.83,.05,0.,'stone'),
 '砕石2':('696053',.78,.044,0.,'stone'),
 '砕石3':('6d6664',.776,.034,0.,'stone'),
 '砕石4':('484138',.78,.071,0.,'brake'),
 '砕石5':('413834',.829,.058,0.,'brake'),
 '砕石6':('665748',.81,.048,0.,'stone'),
 'ネジ':('775b48',.624,.277,0.,'iron'),
 '錆留':('503c30',.53,.416,0.,'iron'),
 '留金':('7b644d',.46,.511,0.,'brake'),
 '絶縁':('5d3c2f',.276,.077,.13,'ceramic'),
 '銅':('654d37',.355,.674,0.,'steel'),
 '給電':('514733',.433,.647,0.,'paint'),
 '硬鋼':('685b4c',.468,.616,0.,'iron'),
 '軌道':('82766e',.617,.009,0.,'stone'),
 '第三軌条':('998762',.558,.01,0.,'lining')
})
def steelrail(b,x,y,L,wet=False):
 # Forged 50 kg/m section. Slightly oxidised edges of the crown are left unworn.
 q=[(.065,-.153),(.065,-.141),(.021,-.129),(.012,-.124),(.008,-.116),(.008,-.06),(.011,-.048),(.019,-.044),(.032,-.041),(.033,-.014),(.031,-.006),(.028,-.003),(.024,-.001)]
 b.profile((x,y,0),q+[(-u,z) for u,z in q[::-1]],L,'railweb')
 b.profile((x,y,0),[(-.028,-.0029),(-.025,-.00051),(-.011,-.00006),(.0,0),(.021,-.00015),(.026,-.0009),(.028,-.003)],L,'湿軌' if wet else '頭頂',s=True)
def tie(k,detail=True,seed=1,wood=False):
 t=TYPES[k];g=t.rail*.5+.033;w=g+.586
 q=Shape('PCまくらぎ '+str(seed))
 q.box((0,0,-.282),(2*w,.241,.118),'wood' if wood else 'sleeper',.015 if detail else 0)
 if wood:
  q.box((0,0,-.219),(2*w-.008,.24,.098),'wood',.008)
 else:
  for f in [-1,1]:
   outline=[(f*.001,-.251),(f*w,-.251),(f*w,-.212),(f*(w-.076),-.178),(f*(g-.145),-.178),(f*.188,-.219),(f*.001,-.219)]
   q.profile(Z,outline,.221,'軌道')
   q.box((f*g,0,-.169),(.36,.19,.016),'rubber')
 for f in [-1,1]:
  x=f*g
  q.box((x,0,-.157),(.366,.189,.011),'錆留',.0026 if detail else 0)
  for m in (-1,1):
   X=lambda a:x+m*a
   q.box((X(.103),.0,-.137),(.076,.115,.04),'ネジ',.006 if detail else 0)
   if not detail:continue
   q.box((X(.089),0,-.119),(.092,.102,.018),'留金',.004,r=(0,-.105*m,0))
   q.cyl((X(.112),0,-.105),.024,.013,'鉄座' if '鉄座' in palette else 'cast','z',11)
   q.cyl((X(.112),0,-.095),.0189,.02,'ネジ','z',6,s=False)
   for y in (-.043,.043):
    q.pipe([(X(.048),y,-.134),(X(.043),y,-.113),(X(.062),y,-.099),(X(.079),y,-.099),(X(.135),y,-.121)],.009,'硬鋼',6,.012)
   q.cyl((X(.157),.049*m*f,-.151),.013,.008,'錆留','z',6)
   if seed%4==1:q.box((X(.112),.0,-.084),(.021,.004,.003),'ivory')
 return q
def bonding(b,x,y,g,indoor=False):
 for f in (-1,1):
  X=lambda delta:x+f*(g+delta)
  for s in [-1,1]:
   b.box((X(.018*s),y,-.086),(.013,.594,.059),'railweb',.003)
   for j in [-.223,-.121,-.053,.053,.121,.223]:
    b.cyl((X(.028*s),y+j,-.082),.022,.009,'留金','x',9)
    b.cyl((X(.04*s),y+j,-.082),.016,.024,'錆留','x',6,s=False)
  b.pipe([(X(.011),y-.359,-.069),(X(.059),y-.356,-.071),(X(.134),y-.286,-.125),(X(.134),y+.19,-.131),(X(.042),y+.332,-.079),(X(.014),y+.331,-.083)],.008,'wire' if indoor else '銅',7,.064)
  b.box((X(.0),y-.028,-.0073),(.069,.0035,.013),'硬鋼')
def ballast(seed,g,N=720):
 # Crushed stone over a continuous bed. Grain sizes and rust differ next to the foot.
 rng=random.Random(seed)
 b=Shape('道床 バラスト '+str(seed))
 for i in range(N):
  x=rng.uniform(-1.573,1.573);y=rng.uniform(-.314,.314)
  near=abs(abs(x)-g)<.198
  if abs(y)<.131 and abs(x)<g+.543:continue
  rad=rng.uniform(.013,.040);w=rad*rng.uniform(.61,1.49)
  h=rad*rng.uniform(.594,1.15)
  z=-.2645+.0124*cos(x*3+y)+rng.uniform(-.007,.012)
  m='砕石'+str(rng.choice([1,4,5,5,6] if near else [1,2,2,3,4,5,6]))
  theta=rng.uniform(0,T);a,beta=cos(theta),sin(theta)
  n=rng.choice([4,5,5,6])
  base=[]
  for u,v in ring(n):
   k=rng.uniform(.68,1.23)
   base.append((k*(rad*u*a-w*v*beta),k*(w*v*a+rad*u*beta),rng.uniform(-.37,.31)))
  skew=rng.uniform(-.51,.51)*rad;skew2=rng.uniform(-.31,.51)*w
  b.loft([[(x+i*.6,y+j*.6,z-h) for i,j,o in base],[(x+i,y+j,z+o*h) for i,j,o in base],[(x+i*.428+skew,y+j*.36+skew2,z+(.673+.41*o)*h) for i,j,o in base]],m,s=False)
 return b
def contactrail(b,x,a,z,hand):
 # The running surface is exposed on top. Protective backboard faces the service passage.
 n=ceil((z-a)/4.2)
 u=x+hand*1.286
 for i in range(n):
  p=a+(i+.5)*(z-a)/n
  span=(z-a)/n
  b.box((u,p,.069),(.146,span-.002,.031),'cast',.004)
  b.box((u,p,.11),(.048,span-.002,.066),'railweb')
  b.box((u,p,.150),(.104,span-.001,.034),'rail',.006)
  b.box((u+hand*.133,p,.112),(.039,span-.028,.233),'第三軌条',.0058)
  b.box((u+hand*.132,p,.228),(.052,span-.025,.018),'buff')
  for j in [-1,1]:
   y=p+j*span*.272
   b.box((u,y,-.213),(.412,.231,.16),'cast',.011)
   b.cyl((u,y,-.049),.076,.196,'絶縁','z',10)
   for dz in [-.097,-.046,.005]:b.cyl((u,y,dz),.109,.036,'絶縁','z',10,.072)
   b.box((u,y,.048),(.198,.139,.031),'weld')
   b.box((u+.159*hand,y,-.016),(.022,.094,.37),'gi')
   b.cyl((u+.177*hand,y,.169),.014,.025,'bolt','x',6,s=False)
def roadbed(k,x,lo,hi,third=0,focus=None,bridge=False,check=False,slab=False):
 with group('軌道 '+k+' '+str(x)):
  assert hi>lo
  t=TYPES[k];g=t.rail*.5+.033
  rng=random.Random(int((x+54.8)*69)+ord(k))
  b=Shape('レール・継ぎ目')
  span=hi-lo;mid=(hi+lo)*.5
  for f in [-1,1]:
   v=x+f*g
   steelrail(b,v,mid,span,k=='K')
   if check:
    b.box((v-.193*f,mid,-.101),(.092,span,.095),'railweb',.007)
    b.box((v-.166*f,mid,-.079),(.021,span,.119),'錆留',.004)
  for y in np.arange(lo+6.35,hi-.3,18.75 if k=='K' else 25.):
   if focus and focus[0]-21<y<focus[1]+21:bonding(b,x,y,g)
  if third:contactrail(b,x,lo,hi,third)
  b.finish()
  q=Shape('路盤・側溝')
  if slab:
   q.box((x,mid,-.573),(3.76,span,.53),'darkcon')
   for s in [-1,1]:
    q.box((x+s*.99,mid,-.311),(1.4,span,.147),'tarmac',.013)
    q.box((x+s*.294,mid,-.236),(.064,span,.045),'cement',.005)
  elif bridge:
   q.box((x,mid,-.439),(3.59,span,.196),'scabs')
  else:
   if k=='J':
    from trackbed import parallel
    parallel(q,x,lo,hi)
   else:q.box((x,mid,-.441),(3.56,span,.356),'ballast')
   for f in [-1,1]:
    q.box((x+1.683*f,mid,-.347),(.344,span,.119),'tarmac')
  q.finish()
  sleepers={};stones={}
  count=round(span/.628)
  for i in range(count):
   y=lo+(i+.5)*span/count
   near=focus and focus[0]<y<focus[1]
   if near and k=='K' and 9.77<y<14.23:continue
   wood=bridge or (k=='K' and 8.83<y<15.16)
   seed=(i%4 if near else 0)
   kind=bool(near),seed,wood
   p=(x+rng.uniform(-.004,.004),y+rng.uniform(-.006,.006),0)
   rz=rng.uniform(-.006,.006)
   if kind in sleepers:clone(sleepers[kind],p,rz)
   else:sleepers[kind]=tie(k,near,seed,wood).finish(p,rz)
   if k=='J' and not slab and not bridge and -76.<y<145.:
    from trackbed import ballast_tile
    j=(i*13+int(x*4)+rng.randrange(6))%19
    if j in stones:clone(stones[j],p,rz+(i%2)*pi)
    else:stones[j]=ballast_tile(j,g).finish(p,rz+(i%2)*pi)
   elif near and not slab and not bridge:
    j=(i*5+rng.randrange(4))%14
    m=1360 if k=='K' else 427
    if j in stones:clone(stones[j],p,rz+(i%2)*pi)
    else:stones[j]=ballast(2874+j,g,m).finish(p,rz+(i%2)*pi)
def insulator(q,a,b,material='porcelain',n=5,w=.081):
 d=V(b)-V(a)
 q.rod(a,b,w*.45,material,9)
 for i in range(n):
  p=V(a)+(i+.143)/n*d
  q.rod(p,p+d*.48/n,w,material,11,w*.647)
 for c in [a,b]:q.rod(V(c)-.04*d,V(c)+.04*d,w*.61,'cast',10)
def rigid_contact(k,x,lo,hi,top):
 # Rigid catenary in the subway. Clamped under the tunnel beam.
 y=.5*(lo+hi);h=wire_height(TYPES[k])
 q=Shape('剛体架線')
 q.cyl((x,y,h+.008),.008,hi-lo,'銅','y',9)
 q.box((x,y,h+.063),(.068,hi-lo,.096),'mild',.006)
 q.box((x,y,h+.114),(.106,hi-lo,.013),'alu')
 for i,v in enumerate(np.arange(lo+.75,hi,4.33)):
  q.box((x,v,top-.032),(.708,.156,.067),'weld',.006)
  q.box((x,v,h+.122),(.244,.147,.056),'cast')
  insulator(q,(x,v,h+.142),(x,v,top-.06),'絶縁',n=3,w=.084)
  for f in (-1,1):q.cyl((x+f*.241,v,top-.073),.026,.033,'bolt','z',6)
 q.finish()
def contact(k,x,ys,anchor=.897):
 t=TYPES[k];h=wire_height(t)
 b=Shape(t.name+' トロリー線・ハンガー')
 for j,(a,z) in enumerate(zip(ys,ys[1:])):
  N=ceil((z-a)/4.62)
  # Alternating stagger distributes wear over the pantograph shoe.
  U=lambda t0:x+(-1 if j%2 else 1)*.135*(1.-2*t0)
  P=lambda u:(U(u),a+u*(z-a),h+.0076)
  C=lambda u:(U(u),a+u*(z-a),h+anchor-.243*4*u*(1-u))
  b.rod(P(0),P(1),.0076,'銅',9)
  b.pipe([C(i/(N*3)) for i in range(N*3+1)],.009,'wire',6)
  for q in range(1,N):
   u=q/N;b.rod(P(u),C(u),.0047,'給電',6)
   for r in [P(u),C(u)]:b.cyl(r,.015,.072,'硬鋼','y',8)
  b.cyl(P(0),.013,.198,'銅','y',8)
  b.box((U(0),a,h+.025),(.035,.068,.036),'weld',.003)
 b.finish()
