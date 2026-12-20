"""Buildings with internal slab, light wells, lift cores and stepped service roofs.
Doorway, escape and roof access on the far side are modelled too. Distant façades
reuse built-up floor types; no signs or windows face a tracking camera.
"""
from skyline import *
palette.update({
 'サッシ濃青':('244052',.264,.553,.031,'paint'),
 'サッシ茶':('514741',.296,.568,.045,'steel'),
 'サッシ黒':('292f31',.292,.517,.024,'paint'),
 'サッシ白':('b9b7af',.37,.419,.015,'zinc'),
 '青横目':('456e78',.317,.297,.097,'paint'),
 '外壁浅黄':('c0a68e',.612,.038,.022,'tile'),
 '日除薄':('858576',.551,.18,.087,'zinc'),
 '暗い事務所':('363837',.706,.018,.0,'abs'),
 '内装薄':('858173',.643,.014,.016,'abs'),
 '奥壁':('514f49',.662,.0,.0,'abs'),
 'タイル灰':('938e80',.582,.041,.077,'ceramic'),
 '機械鉄':('6e7578',.342,.593,.061,'zinc'),
 'トタン':('454e56',.344,.485,.061,'paint')})
def rooftop_sign(a,p,w,number,ang=0,rad=.17):
 b=Shape('屋上広告');w=float(w);h=w*.442
 # Framed and trussed, with an unlettered back and four cross braces.
 b.box((0,0,1.14+h*.5),(.464,w,h),'サッシ白',.021)
 b.box((-.23,0,1.14+h*.5),(.071,w-.106,h-.088),'サッシ黒')
 b.plate((-.268,0,1.14+.5*h),(w-.129,h-.112),ink('high%02d'%number,rad),'-x')
 for u in range(4):
  y=w*(u-1.5)*.287
  b.box((.335,y,(h+1.061)/2),(.172,.173,h+1.18),'機械鉄')
  b.box((.334,y,.182),(.427,.482,.371),'kerb',.018)
  b.box((1.924,y,.188),(.428,.447,.387),'kerb',.018)
  girder(b,(.338,y,h+.973),(1.946,y,.226),(.104,.126),'機械鉄',.015,'L')
  if u==3:continue
  b.beam((.354,y,1.174),(.354,y+w*.288,h+.991),(.06,.043),'機械鉄')
  b.beam((.362,y,h+.991),(.362,y+w*.288,1.174),(.06,.049),'機械鉄')
  if rad>=.37:
   b.pipe([(-.018,y+w*.14,h+1.19),(-.151,y+w*.14,h+1.35),(-.759,y+w*.14,h+1.35)],.046,'暗鋼',7,.092)
   b.box((-.804,y+w*.14,h+1.266),(.231,.386,.153),'サッシ黒',.003,r=(0,-.627,0))
   b.box((-.774,y+w*.14,h+1.2),(.225,.369,.04),lit('efd5a3',2.341),r=(0,-.627,0))
 for t in (.798,1.395,h+.855):b.box((.462,0,t),(.072,w-.442,.117),'機械鉄')
 a.add(b,p,ang)
def blade_sign(a,p,width,num,ang):
 b=Shape('袖看板')
 h=width*4.81
 b.box((-.04,0,0),(width,.344,h),'サッシ白',.026)
 for d in (-1,1):
  b.plate((-.04,d*.176,0),(width-.086,h-.103),ink('projection%02d'%num,.387),'y' if d==1 else '-y')
 for u in [-.421,-.177,.303,.441]:
  b.box((width*.605,0,h*u),(width*.624,.237,.156),'機械鉄')
  b.box((width*.866,0,h*u),(.205,.424,.394),'日除薄')
 a.add(b,p,ang)
def rental(x,y,z,w,d,h,num,seed,k,frame,glazing,material):
 b=Shape('共用部 風除室')
 b.box((d*.5,0,.067),(d+.14,w+.124,.162),'kerb')
 for f in [-1,1]:
  b.box((d*.5,w*.5*f,h*.5),(d,.191,h),material)
  for u in [.024,d-.186]:
   b.box((u,f*(w*.5-.75),h*.5),(.359,1.42,h),material)
  b.box((.603*d,f*.214*w,h*.5),(.583*d,.144,h),'奥壁')
  b.box((.968*d,f*.244*w,1.571),(.151,w*.459,3.162),frame)
 b.box((d-.145,0,h*.5),(.243,w-.04,h),material)
 opening=w-2.73
 b.box((.936,0,h-.459),(2.262,opening+.434,.897),frame)
 b.box((.371,0,.284),(.113,opening,.49),'古灰')
 for i in range(7):
  v=(i-3)*opening/7
  if i==3:
   b.box((.266,v,1.394),(.441,opening/7,2.759),'暗い事務所',.057)
   b.box((.014,v,1.351),(.023,opening/7-.111,2.537),glazing)
   b.box((-.051,v,1.247),(.083,.074,.961),'alu')
  else:b.box((.297,v,.5*h),(.031,opening/7-.071,h-.702),glazing)
  b.box((.241,v-opening/14.,.5*h),(.233,.086,h-.217),frame)
 b.box((3.586,0,h*.5),(.176,w,h),'内装薄')
 b.box((-.397,0,h-.287),(1.515,w+.121,.212),material)
 b.finish((x,y,z))
def facade(b,U,D,H,code,k,front,far,inset,occupied=False,screen=0):
 # Local normal -X. Columns at actual bays; grouped colours are shared by one suite.
 isglass=k=='glass'
 wall,trim,metal,glass=front
 rng=random.Random(code*1489+6561)
 n=max(3,round(U/(1.624 if isglass else 2.37 if k=='slab' else 2.947)))
 module=U/n
 sill,head=(.724,.219) if isglass else (.937,.461) if k=='post' else (.639,.585)
 post=.09 if isglass else .261 if k=='post' else .137
 box=.112 if isglass else .316
 if not isglass:
  b.box((-.046,0,sill*.5),(box,U+.084,sill),wall)
  b.box((-.046,0,H-head*.5),(box,U+.092,head),wall)
 else:
  b.box((0,0,sill*.5),(.211,U+.072,sill),trim)
  b.box((0,0,H-head*.5),(.193,U+.094,head),trim)
 b.box((-.125,0,sill-.043),(.193,U+.161,.085),metal)
 b.box((-.194,0,H-.072),(.121,U+.094,.111),metal)
 if isglass:b.box((-.179,0,sill*.423),(.042,U+.083,.316),glass)
 if screen==48:
  # Neutral stone over the spandrel returns under a projecting lip.
  b.box((-.289,0,sill-.074),(.471,U+.092,.114),metal)
  b.box((-.54,0,sill-.056),(.071,U+.092,.194),'サッシ濃青')
 if screen==35:
  b.box((-.317,0,H-head+.028),(.749,U-.041,.111),trim)
  b.box((-.706,0,H-head-.031),(.072,U-.043,.227),'日除薄')
 if inset:
  b.box((1.838,0,H*.5),(.086,U-.258,H),'奥壁')
 else:b.box((2.731,0,H*.5),(.173,U-.078,H),'暗い事務所')
 y0=0.;panels=0
 light=False
 for j in range(n+1):
  y=(j-.5*n)*module
  b.box((-.037 if not isglass else -.153,y,H*.5),(.24 if far else .313,post,H),metal if k!='post' else wall)
  if screen in (48,32,35) and (j in (0,n) or j%(3 if screen==48 else 2)==0):
   b.box((-.364,y,H/2),(.565,.164,H),metal if screen!=35 else trim)
   b.box((-.638,y,H/2),(.037,.173,H),'サッシ白' if screen==35 else trim)
  if j==n:break
  u=y+.5*module
  if not panels:
   panels=rng.choice([2,2,3,3,4,5])
   v=rng.random()
   light=v<(.169 if k!='post' else .097)
   c=rng.choice(['fff3ce','ffc77f','ffdfb0','c7e5f2','ffefc8'])
   if light:back=lit(c,rng.choice([.228,.542,.745,.761,.384]))
   elif v<.389:back=rng.choice(['奥壁','内装薄','日除薄'])
   else:back=None
   blind=rng.uniform(.36,.98)
   # One shade height and tilt per suite, not a coin-flip for each panel.
   blindkey=code*71+j*17
   shades=occupied and not light and blindkey%10<6
   b.box((1.028,y,H*.5),(2.081,.121,H),'内装薄')
  panels-=1
  # Windows are closed sections, with opaque spandrel and an inner wall several metres back.
  b.box((-.07 if isglass else .041,u,(sill+H-head)*.5),(.022,module-post+.018,H-head-sill+.007),glass)
  if screen in (27,76,37):
   # Insets behind the projection of a maintenance sill protect the sash.
   b.box((-.326,u,sill+.043),(.423,module-.018,.087),'日除薄')
   b.box((-.011,u,H-head-.459),(.139,module-.022,.073),metal)
  if screen and not light and blindkey%4!=0:
   hh=(H-head-sill)*blind
   b.box((.157,u,H-head-hh*.5),(.025,module-post-.021,hh),'羽根 卵殻' if blindkey%2 else '羽根 銀白')
   b.box((.136,u,H-head-hh),(.047,module-post-.015,.041),metal)
  elif shades:
   from riverglass import slats
   slats(b,u,module-post-.027,H-head,(H-head-sill)*(.186+.796*blind),blindkey)
  elif back:
   portion=blind if light or isglass else .98
   hh=(H-head-sill)*portion
   b.box((.466,u,H-head-hh*.5),(.031,module-.039,hh),back)
   if not far and hh>.61:
    for i in range(3):b.box((.443,u+(i-1)*module*.269,H-head-hh*.5),(.038,.034,hh),'内装薄')
  if not isglass and (j+code)%4!=0:b.box((-.057,u,H*.5),(.157,.053,H),metal)
  if isglass and j%3==2:b.box((-.224,y,H*.5),(.469,.139,H),'サッシ濃青')
  if k=='post' and j%2==0:
   b.box((-.275,y,H*.5),(.31,.397,H),wall)
   if not far:b.box((-.441,y,H*.5),(.027,.211,H),trim)
  if not far and j%2==1:
   b.box((1.113,u,H-.182),(.321,.649*module,.069),lit('efe4c9',1.27) if light else '日除薄')
def tower(w,d,lev,kind,seed,far=True,crown=None,banner=None):
 R=random.Random(seed*21097)
 m=outside(seed,0)
 trim=R.choice(['日除薄','タイル灰','機械灰','サッシ茶']) if kind!='glass' else R.choice(['青横目','サッシ濃青','壁青'])
 metal=R.choice(['サッシ茶','サッシ黒','サッシ濃青','日除薄','サッシ白']) if kind!='glass' else 'サッシ濃青'
 glass=R.choice(['towerjade','towerclear','towerbronze','towergrey']) if kind!='glass' else ('towerjade' if seed%2==0 else 'towergrey')
 screen=0
 if world().get('Reel')=='R':
  from riverglass import coated
  gmap={(32,4):'青灰複層',(35,6):'銅色熱線吸収',(48,11):'青緑ハーフミラー',
        (27,7):'旧館透明',(37,6):'旧館透明',(76,10):'青灰複層',(28,9):'青緑ハーフミラー',(29,12):'青灰複層'}
  if (seed,lev) in gmap:
   screen=seed
   glass=coated('tower'+gmap[(seed,lev)])
 g=(m,trim,metal,glass)
 ht=4.297;H=(3.634 if kind=='glass' else 3.339 if kind=='slab' else 3.116)+.071*(seed%3)
 with group('市街 ビル '+str(seed)+' '+str(lev)+'階',False) as col:
  rental(0,0,0,w,d,ht,lev,seed,kind,metal,glass,m)
  fitted=world().get('Reel')=='R' and (seed,lev) in [(23,12),(35,10),(62,7),(29,11),(41,9),(14,9)]
  n=3 if far else 5
  floors={}
  for j in range(1,lev):
   k=j if fitted or screen else (j*11+j//2+seed)%n
   if k in floors:
    clone(floors[k],(0,0,ht))
   else:
    b=Shape('階 '+str(k))
    b.box((d*.5,0,-.062),(d-.093,w-.122,.186),'古灰')
    b.box((d*.5,0,H*.514),(d*.386,w*.347,H),'奥壁')
    for face,(x,y,dimensions,rot) in enumerate([(0,0,w,0),(d,0,w,pi),(d*.5,-w*.5,d,pi/2),(d*.5,w*.5,d,-pi/2)]):
     a=Shape('外壁')
     facade(a,dimensions,d if face<2 else w,H,seed*11+k+31*face,kind,g,far,face!=0,fitted,screen if face in (0,2) else 0)
     b.add(a,(x,y,0),rot)
    floors[k]=b.finish((0,0,ht))
   ht+=H
  b=Shape('屋上 設備と保守用梯子')
  b.box((d*.5,0,ht-.014),(d+.038,w+.019,.189),'brushed')
  b.frame((d*.5,0,ht+.232),(d+.168,w+.196),.563,0,.182,m,'z')
  b.box((d*.624,-w*.117,ht+1.477),(.327*d,.402*w,2.892),m)
  b.box((d*.621,-w*.117,ht+2.893),(.343*d,.421*w,.233),metal)
  for i in range(3):
   v=.319*w
   u=d*(.197+.217*i)
   b.box((u,v,ht+.673),(.211*d,1.685,1.223),'機械灰')
   for h in [.189,.319,.446,.581,.71]:
    b.box((u,v-.876,ht+.25+h),(.216*d,.063,.047),'機械鉄')
   b.cyl((u,v,ht+1.327),.624,.121,'暗鋼','z',14)
  for f in [-1,1]:
   b.cyl((d*.423,-.164*w+.337*f,ht+1.724),.042,3.253,'サッシ白','z',8)
   for i in range(9):b.cyl((d*.423,-.164*w,ht+.217+.31*i),.026,.681,'機械鉄','y',6)
  if seed%4==1:aerial(b,.56*d,-.147*w,ht+3.011,.25,1.344)
  if crown is not None:
   width=min(d*.706,9.68)
   rooftop_sign(b,(d*.51,-.397*w,ht+.114),width,crown,pi*.5,.48 if seed%2 else .135)
  if banner is not None:blade_sign(b,(-1.142,-.394*w,ht*.538),1.397,banner,0)
  b.finish()
 return col
def civic(p,a,seed,w,d,stories,kind='slab',far=True,crown=None,banner=None):
 # Footprint origin: centre of the ground plan. Main entrance faces local -x.
 center=V(p)-matrot(a)@V((.5*d,0,0))
 return inst('ビル '+str(seed),tower(w,d,stories,kind,seed,far,crown,banner),center,a)

