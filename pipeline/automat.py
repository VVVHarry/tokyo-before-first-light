"""Vending bank, doorstep and interior versions. Local front +X.
The visible secondaries are moulded display samples, not a row of full bottles in a fridge."""
from form import *
from finishes import *
from stationworks import panel,luminaire,latch
from drink_list import catalog
palette.update({
 '冷白':('e0e0d8',.246,.128,.131,'enamel'),
 '飲赤':('ac191c',.238,.154,.134,'lacquer'),
 '飲青':('135082',.274,.126,.123,'lacquer'),
 '予備':('6f7968',.423,.248,.044,'paint'),
 '返却':('adaeaa',.317,.886,.054,'hairline'),
 '硬貨口':('cac9c0',.196,.811,.158,'polish'),
 'ツマミ':('e18724',.267,.0,.144,'abs'),
 '選択':('2e4866',.136,.18,.23,'lacquer'),
})
def drink(ix,seed=0):
 word,tip,en,c,fg,liq,cap,shape,price=catalog[ix]
 b=Shape(word+' 展示サンプル')
 pet=shape in ['tea','pet','short']
 h={'tea':.191,'pet':.201,'short':.154,'coffee':.114,'can':.136}[shape]
 r=.032 if shape not in ['coffee','short'] else .028 if shape=='coffee' else .0343
 liquid=chip(liq,.217,.046,.157,'abs',.164 if pet else .035)
 capmat=chip(cap,.272,.04,.1,'abs')
 if pet:
  # Embossed PET shoulder and five-lobe standing ring. Cap has break band and fine ribs.
  z0=.029;z1=h-.056
  shape=[(.017,.002),(.024,.001),(.029,.003),(r,.009),(r,.016),(r-.002,.019),(r,.021),(r,.023),(r-.001,.026),(r-.0006,z0),(r-.0006,z1),(r,z1+.002),(r-.0014,z1+.006),(r,z1+.009),(r-.0005,z1+.016),(.029,h-.036),(.018,h-.026),(.013,h-.024),(.013,h-.011)]
  b.lathe(Z,shape,liquid,n=20)
  for i in (0,1):
   b.torus((0,0,h-.022+i*.003),.0146,.0012,capmat,'z',15,4)
  b.cyl((0,0,h-.009),.0145,.017,capmat,'z',21)
  for i in range(10):
   a=T*i/10;b.cyl((.0145*cos(a),.0145*sin(a),h-.0087),.00047,.013,capmat,'z',4)
  b.cyl((0,0,h-.001),.014,.002,capmat,'z',16,.012)
  for i in range(5):b.ball((.016*cos(i*T/5),.016*sin(i*T/5),.0048),(.011,.011,.0047),liquid,7,4)
 else:
  z0=.007;z1=h-.011
  b.lathe(Z,[(r-.006,.001),(r-.004,0),(r,.006),(r,z1),(r-.004,h-.004),(r-.004,h-.001),(r-.006,h)],'silver',n=22)
  for z in [.002,h-.001]:b.torus((0,0,z),r-.004,.0011,'polish','z',20,5)
  b.slab((.003,0,h+.0003),(.018,.009),.0008,.0034,'bolt','z',n=3)
 # Printed film wraps around the display sample. Seam faces the rear.
 grid=[[(cos(a)*(r+.00038),sin(a)*(r+.00038),z) for a in [T*(j/24-.5) for j in range(25)]] for z in (z0,z1)]
 b.patch(grid,ink('label%02d'%ix,.121,.233,.209 if not pet else .07),textured=True)
 return b
def vendor(idx,on=True,indoor=False):
 rng=random.Random(2338+idx);W=1.146;depth=.739;H=1.831;X=depth
 with group('飲料自販機 '+str(idx),False) as c:
  coat=['飲赤','冷白','冷白'][idx]
  b=Shape('本体 ドア')
  b.box((.299,0,.968),(.582,W-.012,1.715),coat,.022)
  b.box((.587,0,.98),(.047,W-.023,1.677),'blackmail',.009)
  for f in [-1,1]:
   y=(W*.5-.0345)*f
   b.box((.658,y,.967),(.172,.067,1.723),coat,.016)
   b.box((.741,.519*f,.981),(.011,.023,1.574),'silver',.003)
   for z in [.197,.768,1.462,1.616]:
    b.cyl((.574,f*.572,z),.017,.154,'satin','z',11)
    for g in [-1,1]:b.cyl((.574,f*.572,z+.067*g),.021,.015,'gi','z',10)
   # Rear vents and sealed side panel joints.
   for z0 in [.226,1.633]:
    b.box((.126,.571*f,z0),(.159,.009,.224),coat,.003)
    for j in range(8):
     b.box((.122,.577*f,z0+(j-3.5)*.022),(.124,.005,.009),'mild',.001)
     b.box((.122,.58*f,z0+.004+(j-3.5)*.022),(.131,.008,.007),coat,.0012,r=(.42*f,0,0))
   b.plate((.343,.572*f,1.008),(.457,.107),ink('vending_brand%d'%idx,alpha=True),'-y' if f<0 else 'y')
  b.box((.661,0,.522),(.158,W-.097,.83),coat,.012)
  b.box((.654,0,1.802),(.171,W-.069,.058),coat,.013)
  b.box((.658,0,.934),(.176,W-.067,.042),coat,.009)
  b.box((.654,0,.921),(.194,W-.116,.021),'alu',.007)
  b.box((.668,0,.199),(.177,1.114,.19),coat,.009)
  for j in range(8):
   b.box((.754,.0,.139+.017*j),(.007,.961,.008),'mild')
   for g in [-1,1]:
    b.box((.759,.241*g,.144+.017*j),(.014,.452,.009),coat,.002,r=(0,.46,0))
  for u in (-.508,-.449,.0,.449,.508):b.box((.758,u,.205),(.016,.014,.146),coat,.0017)
  b.plate((.7413,-.151,.838),(.62,.144),ink('vending_brand%d'%idx,alpha=True),'x')
  # Collection flap and moulded finger space, leading into a dark slide.
  b.slab((.757,-.136,.424),(.746,.186),.048,.043,'blackmail')
  b.frame((.784,-.136,.424),(.716,.165),.063,.034,.023,'mild')
  b.slab((.783,-.136,.424),(.678,.125),.018,.03,'void')
  b.box((.809,-.136,.439),(.015,.664,.097),'smoke',.004,r=(0,-.153,0))
  b.box((.819,-.136,.402),(.017,.633,.022),'silver',.004)
  b.plate((.822,-.136,.452),(.244,.075),ink('vending_take'),'x')
  # IC terminal, return lever and validator.
  b.slab((.766,.356,.701),(.318,.414),.069,.027,'handle')
  b.slab((.795,.356,.703),(.286,.395),.024,.016,'blackmail')
  b.slab((.806,.287,.812),(.125,.145),.035,.014,'選択')
  b.slab((.824,.287,.821),(.114,.102),.011,.019,'piano')
  b.cyl((.831,.287,.819),.044,.008,lit('68c1ce',1.949 if on else .0),'x',22)
  b.cyl((.837,.287,.819),.039,.005,'screen','x',19)
  b.plate((.84,.287,.819),(.077,.024),ink('vending_pay',.527 if on else 0.),'x')
  b.slab((.817,.429,.837),(.119,.064),.027,.012,'硬貨口')
  b.slab((.832,.429,.837),(.065,.009),.004,.004,'gasket')
  b.cyl((.823,.419,.738),.033,.068,'ツマミ','x',17)
  b.box((.868,.414,.715),(.023,.029,.078),'ツマミ',.008,r=(-.571,0,0))
  b.box((.825,.356,.63),(.061,.196,.099),'handle',.011)
  b.box((.853,.356,.617),(.023,.191,.035),'mild',.005)
  b.box((.865,.356,.617),(.007,.15,.008),'void')
  b.box((.866,.356,.609),(.004,.142,.004),'greenled' if on else 'lens')
  b.plate((.857,.357,.654),(.161,.046),ink('vending_bill'),'x')
  b.slab((.76,.358,.415),(.186,.153),.046,.024,'blackmail')
  b.box((.789,.357,.405),(.015,.156,.09),'void',.006)
  b.plate((.784,.359,.47),(.119,.035),ink('vending_coin'),'x')
  b.box((.807,.353,.384),(.033,.159,.038),'硬貨口',.006)
  b.cyl((.753,.479,.343),.025,.029,'satin','x',13)
  latch(b,(.773,.479,.343),'x',1,.016)
  b.plate((.742,.063,.648),(.111,.163),ink('vending_id'),'x')
  b.box((.746,-.255,.642),(.028,.445,.211),'greybox',.006)
  b.plate((.7606,-.255,.642),(.428,.2),ink('vending_promo%d'%idx,.147),'x')
  # Adjustable feet and anti-tip rails bolted through concrete plinths.
  for g in (-1,1):
   b.box((.379,.427*g,.018),(.752,.167,.036),'gi',.004)
   for fx in [.111,.633]:
    b.cyl((fx,.427*g,.062),.048,.044,'weld','z',12)
    b.cyl((fx,.427*g,.097),.019,.058,'bolt','z',9)
    for vv in [-1,1]:b.cyl((fx,.427*g+.061*vv,.041),.012,.013,'bolt','z',6,s=False)
  b.finish()
  b=Shape('陳列台・商品見本')
  b.box((.609,0,1.367),(.039,1.057,.858),lit('e9ecd7',.831 if on else 0))
  b.frame((.721,0,1.362),(1.049,.851),.035,.023,.026,'gasket')
  b.frame((.727,0,1.362),(1.032,.835),.027,.019,.014,'satin')
  b.slab((.733,0,1.362),(1.015,.815),.006,.011,'pane')
  stock=[[[12,12,13,14,15,16,21,21,20,17],[1,1,3,2,4,5,9,0,10,6],[0,2,3,7,8,18,12,14,21,19]],
   [[0,0,10,10,9,9,4,3,1,7],[6,5,11,20,19,8,15,16,13,12],[13,21,14,12,2,2,15,18,17,17]],
   [[0,0,1,2,1,7,7,3,4,9],[4,6,5,11,17,17,12,13,15,21],[18,12,12,13,14,8,2,1,3,7]]][idx]
  samples={}
  for j,row in enumerate(stock):
   z=1.548-j*.269
   b.box((.671,0,z-.024),(.126,1.012,.053),'cold' if on else 'polar',.0045)
   b.box((.721,0,z-.035),(.021,1.001,.063),'silver',.0038)
   b.box((.681,0,z+.217),(.091,1.006,.018),'toplight' if on else 'ivory',.004)
   if on:luminaire('見本棚 LED',(.709,0,z+.203),1.125,(.048,.93),(.927,.974,1.),(-.154,0,-1),125)
   for n,ix in enumerate(row):
    y=(n-4.5)*.097
    p=(.676,y,z+.006);r=rng.uniform(-.091,.091)
    if ix in samples:clone(samples[ix],p,r)
    else:samples[ix]=drink(ix).finish(p,r)
    temp=j==2 and ix in (1,2,3,7,8,12,13,14,15,16,17,18,21)
    price=catalog[ix][-1]
    sold=rng.random()<.048
    b.plate((.7328,y,z-.025),(.081,.041),ink('v%d%d'%(int(temp),price),.517 if on else 0.),'x')
    # Button on the outer side of the window, insulated by a separate carrier moulding.
    b.slab((.748,y,z-.056),(.089,.028),.022,.013,'blackmail',n=3)
    b.slab((.759,y,z-.056),(.077,.021),.009,.01,'選択',n=4)
    b.slab((.764,y,z-.056),(.047,.009),.005,.004,lit('ed8258' if temp else '578dd9',1.417) if not sold and on else 'screen',n=3)
    if sold:b.plate((.767,y,z-.056),(.033,.01),ink('vending_alert',1.15),'x')
  if on:luminaire('自販機 拡散板',(.779,.0,1.384),1.616,(.983,.775),(.812,.938,1.),(1,0,-.204))
  b.finish()
 return c
def recycle(p,rot=0):
 b=Shape('空き容器回収箱')
 b.box((.231,0,.376),(.453,.428,.732),'冷白',.024)
 b.box((.236,0,.123),(.451,.431,.019),'greybox',.002)
 b.box((.241,0,.783),(.467,.444,.105),'greybox',.024)
 b.box((.233,0,.851),(.432,.419,.065),'冷白',.018)
 for f in (-1,1):
  b.cyl((.268,.092*f,.882),.081,.009,'silver','z',24)
  b.cyl((.268,.092*f,.888),.065,.006,'gasket','z',24)
  b.cyl((.268,.092*f,.892),.057,.003,'void','z',24)
 b.plate((.459,0,.579),(.347,.104),ink('vending_recycle'),'x')
 b.finish(p,rot)
