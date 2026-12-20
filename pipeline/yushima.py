"""Mixed lots above the water in Yushima. Cabinetwork, photocopy shop,
former office and the riverside service layers. The street is behind (+X local).
"""
from form import *
from terrace import *
from skyline import fire_stair
def closedwing(b,d,w,base,H,l,m,fr):
 # Service entrance and projecting landing behind the near wall.
 t=Shape('川端・非常口')
 half=d/2
 runs=[(-1.822,.896,base,base+2.131,'access')]
 if l!=1:runs.append((1.496,.811,base+1.063,base+1.982,'bars' if l==0 else 'shoji'))
 gap_wall(t,0,d-.13,base,base+H,runs,m,.187)
 entry(t,(-.032,-1.822,base+1.065),(.889,2.131),'外装黒')
 if l!=1:house_window(t,-.032,1.496,base+1.522,.811,.919,-1,fr,runs[-1][-1])
 t.box((-.183,-1.822,base+2.398),(.539,1.284,.085),'古鉛',.013)
 t.box((-.167,-1.213,base+2.173),(.142,.153,.197),'greybox',.013)
 t.box((-.229,-1.211,base+2.177),(.063,.121,.151),'porcelain',.018)
 b.add(t,(half,.5*w,0),-pi*.5)
def waterside(b,d,w,H,z,l,m,finish):
 # Apertures stop on the structural piers. The corner without glazing houses the press.
 if l==0:gaps=[(-2.69,2.594,z+.821,z+2.187,'bars'),(-.214,1.529,z+1.271,z+2.137,'blinds')]
 elif l==1:gaps=[(-3.12,1.877,z+.051,z+2.15,'curtain'),(-.927,1.794,z+.051,z+2.15,'blinds'),(1.248,1.352,z+.973,z+2.151,'cotton')]
 else:gaps=[(-2.36,3.181,z+.788,z+2.172,'blinds'),(.423,1.734,z+.785,z+2.172,'curtain'),(3.447,.737,z+1.52,z+2.058,'shoji')]
 gap_wall(b,.012,w,z,z+H,gaps,m,.187)
 for v,a,c,e,g in gaps:
  house_window(b,.019,v,(c+e)*.5,a,e-c,-1,finish,g,0.,3 if a>2.5 else 2)
 if l==1:
  b.box((-.439,-1.371,z-.063),(1.026,6.293,.162),'モルタル',.016)
  b.box((-.934,-1.371,z+.386),(.121,6.329,.863),m,.011)
  b.box((-.937,-1.371,z+.842),(.157,6.379,.064),'gi',.008)
  for s in (-4.47,1.708):
   b.box((-.486,s,z+.38),(.937,.14,.859),m,.004)
   b.box((-.494,s,z+.83),(.976,.165,.067),'gi',.004)
  for i in range(9):
   b.cyl((-.935,-4.456+i*.766,z+.919),.023,.206,'alu','z',6)
  b.cyl((-.935,-1.388,z+1.023),.038,6.279,'alu','y',8)
  b.box((-.513,-1.342,z+H-.23),(1.089,6.612,.141),'板白',.011)
  for y in (-4.452,-2.026,1.718):
   b.box((-.867,y,z+H*.5),(.087,.092,H-.373),'gi')
  fanbox(b,(-.356,.667,z+.018),3)
 if l==0:
  fanbox(b,(-.444,3.971,.016),1)
  b.pipe([(-.372,3.676,.441),(-.231,3.43,.544),(-.212,3.377,.945),(.217,3.383,1.402)],.049,'ドレン',7,.12)
 # A pipe bracket, broad outlet and cast-iron shoe have to land independently.
 for i in range(2):
  y=2.405+i*.178
  b.cyl((-.166,y,z+H/2),.058-.025*i,H,'ドレン' if i==0 else 'wire','z',9)
  for h in [.526,H-.391]:
   b.box((-.117,y,z+h),(.197,.037,.049),'satin')
   b.cyl((-.166,y,z+h),.067-.024*i,.056,'gi','z',9)
def press(p,w,d):
 b=Shape('湯島 製本所')
 m=stucco('湯島川端','b9937d',.449)
 mbase=mosaic('azuki','e2d1cb',1.66,.28)
 fr='アルミ茶'
 H=3.121;z0=.131
 b.box((d*.5,.003,-.095),(d+.203,w+.213,.312),'wetcon',.01)
 b.box((d*.511,1.146,-.091),(d+.451,w+2.651,.201),'kerb',.008)
 for i in range(3):
  z=z0+H*i;hi=z+H
  wall=mbase if not i else m
  floorplate(b,d,w,z,'白亜',i)
  waterside(b,d,w,H,z,i,wall,fr)
  closedwing(b,d,w,z,H,i,wall,fr)
  fit_side(b,d*.5,-w*.5,z,d-.133,H,.186,[(-.93,.93,z+.936,z+2.254,'curtain'),(1.068,1.022,z+1.266,z+2.179,'shoji')],wall,fr,0.,pi/2,True)
  if i==0:
   a=Shape('搬入口')
   gap_wall(a,.0,w,z,hi,[(-1.591,4.341,z,z+2.571,'bay'),(2.601,1.047,z,z+2.212,'door')],mbase,.187)
   shutters(a,(-.017,-1.591,z),4.341,2.571,'雨戸')
   entry(a,(-.033,2.601,z+1.106),(1.047,2.212),'アルミ茶')
   letterbox(a,(-.182,3.341,z+.984),2)
   b.add(a,(d,0,0),pi)
  else:
   fit_side(b,d,0,z,w,H,.187,[(u,2.548,z+.872,z+2.144,'blinds' if i==1 else 'curtain') for u in (-3.058,.0,3.058)],wall,fr,0.,pi,True)
  b.box((d*.58,1.783,z+H*.5),(d*.816,.094,H),'wall')
  b.box((d*.51,-1.61,z+H*.5),(.129,.592*w,H),'白亜')
  for q in (0,d):
   b.box((q-.062 if q==0 else q+.066,0,hi-.222),(.233,w+.24,.064),'鳶',.005)
  for s in [-1,1]:
   b.box((d*.5,s*(w*.5+.062),hi-.22),(d+.236,.211,.079),'鳶',.003)
  if i<2:
   fire_stair(b,d*.5,w*.5+1.247,z,H,w,'灰庇','アルミ茶',True)
   for u in [-1,1]:
    v=d*.5+u*1.806
    h=z+H*.25*(1+u)
    b.box((v,w*.5+2.406,h+.378),(1.242,.104,.956),mbase,.01)
    b.box((v,w*.5+2.408,h+.892),(1.256,.132,.079),'古鉛',.005)
    b.box((v,w*.5+2.411,h+1.054),(1.179,.055,.051),'satin')
 flatroof(b,d,w,hi,m,317)
 v=d*.5-1.808
 b.box((v,w*.5+1.252,z0+2*H-.091),(1.177,2.441,.184),'灰庇',.007)
 b.box((v,w*.5+2.406,z0+2*H+.437),(1.242,.1,1.101),m,.01)
 b.box((v,w*.5+2.406,z0+2*H+.987),(1.279,.127,.064),'古鉛')
 for u in (.477,d-.389):
  down(b,[(u,w*.5+.073,hi+.278),(u,w*.5+.189,hi+.023),(u,w*.5+.191,1.572),(u,w*.5+.209,.165)],.048,'古真鍮')
 b.finish(p,pi)
def shed(p,w,d):
 # Low, mono-pitch warehouse. Loading shutter and a raised steel sliding door
 # on the street, short ventilation windows overlooking the river.
 b=Shape('旧倉庫　片流れ')
 m=stucco('旧倉庫 灰','a49f8c',.682)
 b.box((d*.5,0,.037),(d+.278,w+.201,.367),'wetcon',.012)
 h=4.046
 gaps=[(v*w,1.758,2.161,3.219,'bars') for v in [-.282,.105]]
 gap_wall(b,0,w,.215,h,gaps,m,.217)
 for v,a,c,e,g in gaps:house_window(b,.031,v,(c+e)*.5,a,e-c,-1,'古鉛',g,0.,3)
 u=Shape('集配所')
 gap_wall(u,0,w,.215,h+.61,[(-.811,3.878,.214,3.34,'shutter'),(2.061,.958,.216,2.37,'door')],m,.217)
 shutters(u,(-.054,-.811,.215),3.87,3.125,'雨戸')
 entry(u,(-.03,2.061,1.292),(.951,2.154),'鳶')
 b.add(u,(d,0,0),pi)
 for s in [-1,1]:
  b.profile((0,w*.5*s,0),[(.056,.217),(d-.081,.217),(d-.081,h+.62),(.056,h)],.188,m)
  for i in range(5):
   x=(i+.5)*d/5;z=.5*(h+.131*x)
   b.box((x,s*(w*.5+.076),z),(.198,.126,z*2.026),'モルタル')
   b.box((x,s*(w*.5+.076),z*2.028),(.217,.179,.281),'鉄灰')
  b.box(((d-.057)*.5,s*(w*.5+.061),h+.327),(d+.597,.311,.208),'鳶',.018,(0,-.105,0))
 for i in range(6):
  x=i*d/5;z=h+.113*x
  b.box((x,0,z),(.164,w+.408,.161),'古鉛',.004)
  b.box((x,.37*w,1.948),(.157,.163,3.36),'鋼灰' if '鋼灰' in palette else 'mild')
 corrugated(b,((d-.114)*.5,0,h+.452),w+.564,d+.892,'灰庇',.144,.047,'x',(0,-.104,0))
 eaves(b,(-.513,-w*.5-.237,h+.043),(-.513,w*.5+.241,h+.043),.081)
 down(b,[(-.493,.388*w,h+.009),(-.511,.38*w,h-.276),(-.227,.391*w,h-.547),(-.208,.391*w,.652),(-.31,.367*w,.009)],.071,'古鉛')
 for t in (0.,1.):
  b.box((d*.54,t*1.561-.881,h+.623),(.948,.641,.361),'板白',.012)
  b.box((d*.54,t*1.561-.881,h+.873),(1.169,.851,.174),'gi',.014)
  for k in range(4):
   b.box((d*.54-.462,t*1.561-.881,h+.546+.071*k),(.131,.587,.038),'雨戸',r=(0,-.191,0))
 b.finish(p,pi)

def parcels():
 # Each pair of adjoining buildings has its own common wall and maintenance passage.
 base=.605
 press((-37.36,26.347+10.174*.5,base),10.174,6.286)
 house((-37.081,40.137,.608),pi,33,5.671,5.716,2,None,2)
 house((-37.555,47.023,base),pi,35,6.552,6.015,3,None,2)
 from skyline import block
 block((-37.163,55.343,base),pi,67,8.167,6.139,3,'o',1,None)
 # Foundry, cart entrance and the narrow separated store.
 shed((-37.472,64.156,base),7.928,6.252)
 block((-37.912,73.384,base),pi,46,8.175,6.074,2,'m',1,None)
 house((-37.532,82.001,base),pi,34,6.123,5.827,2,None,2)
 block((-37.318,93.246,base),pi,84,8.317,6.226,3,'o',1,None)
 house((-37.917,101.365,base),pi,32,6.443,5.648,3,None,2)
 block((-38.062,110.702,base),pi,43,10.137,6.219,3,'m',0,None)
 block((-37.277,120.831,base),pi,11,8.611,6.258,3,'o',0,5)
 block((-37.309,129.254,base),pi,51,6.719,6.163,2,'m',0,None)
 house((-37.019,138.271,base),pi,27,8.031,6.012,2,None,2)
 # Corrugated service gate at the delivery gap, low walls and a line of drainage.
 b=Shape('湯島 集荷場')
 for y in (85.523,88.529):
  b.box((-40.277,y,1.211),(6.413,.154,1.424),'モルタル',.014)
  b.box((-40.285,y,1.936),(6.514,.199,.106),'gi',.003)
  b.cyl((-37.031,y,1.711),.082,2.31,'古鉛','z',8)
 b.box((-37.082,87.033,2.513),(.245,3.197,.376),'鳶',.012)
 shutters(b,(-37.11,87.035,.615),2.938,1.768,'雨戸',1)
 for y in (24.11,51.04,59.798,68.537,77.754,96.137):
  b.box((-36.317,y,.618),(.573,.288,.024),'古鉛',.002)
  for j in range(17):b.box((-36.56+j*.03,y,.633),(.019,.242,.013),'溝')
 b.finish()
def camphor(p,seed,high,lean):
 from canopy import bough,polar,vec,twig,leafset,UP,rig
 # The taller trunk grew over the parapet. The side facing the street was cut back.
 b=Shape('水路 散開したクスノキ '+str(seed))
 R=random.Random(seed)
 tall=high
 elbow=UP*(.242*tall)+V(lean)*.23
 root=bough(b,R,V((0,0,-.24)),elbow,.227,.149,11,.043,'bark',13)
 main=bough(b,R,root[-1],V(lean)+UP*.673*tall,.142,.063,11,.086,'bark',10)
 for s in (-1,1):
  start=main[2 if s==1 else 4]
  stop=start+V((.06,.167*s,.246))
  b.rod(start,stop,.061,'幹',12,.084)
  b.rod(stop,stop+(stop-start)*.041,.08,'若木',11)
 for i in range(11):
  u=2.398*i+R.random()*.417
  reach=R.uniform(.202,.348)*tall
  if cos(u)<0:reach*=.55
  if i>=8:reach*=.521
  top=UP*(tall*((.591+.231*i/7) if i<8 else R.uniform(.841,.938)))+polar(u)*reach+V(lean)
  start=main[round((i/10)**1.6*10)]
  joints=bough(b,R,start,top,.083-.00183*i,.013,7,.141,'幹',8)
  for j in range(9):
   a=u+j*1.891+R.uniform(-.6,.6)
   dist=R.uniform(.611,1.312)
   if cos(a)<0:dist*=.71
   base=joints[3+j%5]
   tip=base+vec(a,R.uniform(-.471,.912))*dist
   t=bough(b,R,base,tip,.026,.0056,5,.197,'幹',6)
   greens=leafset(R,'bay',tip.z/tall)
   for k in range(5):
    root=t[2+k%4]
    v=a+k*2.84+R.random()
    d=R.uniform(-.194,1.131)
    q=root+vec(v,d)*R.uniform(.363,.759)
    b.rod(root,q,.0062,'若木',5,.0033)
    for offset in [.34,.56,.77,.967]:
     start=root+(q-root)*offset
     twig(b,R,start,R.uniform(.226,.458),v+R.uniform(-2.,2.),d+R.uniform(-.929,.734),'bay',v+k,False,greens)
 ob=b.finish(p)
 rig(ob,tall,seed,[(147,196.5)])
 return ob
