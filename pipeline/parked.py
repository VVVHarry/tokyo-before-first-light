"""Unattended step-through city bicycles. Rear stand, fenders, reflectors,
brake housings, wire baskets and valve stems follow the frame planes."""
from form import *
from finishes import *
def wheel(b,y,back,body):
 r=.338;z=r
 b.torus((0,y,z),r-.0197,.021,'tread','x',39,7)
 b.torus((0,y,z),r-.033,.009,'gi','x',41,6)
 b.torus((0,y,z),r-.041,.008,'satin','x',41,6)
 b.cyl((0,y,z),.032,.142,'chrome','x',13)
 b.cyl((0,y,z),.014,.191,'alu','x',8)
 for side in [-1,1]:
  b.cyl((.059*side,y,z),.051,.014,'mild','x',13)
  b.cyl((.092*side,y,z),.019,.025,'gi','x',6,s=False)
  for j in range(18):
   t=(j+(.5 if side<0 else 0))*T/18
   a=t+.364*(-1 if j%2 else 1)
   b.rod((.053*side,y+.042*cos(a),z+.042*sin(a)),(.004*side,y+.296*cos(t),z+.296*sin(t)),.0016,'satin',4)
 b.cyl((0,y+.132,z+.092),.016,.023,'反射黄' if '反射黄' in palette else 'lemon','x',7)
 b.rod((0,y+.276,z),(0,y+.302,z),.004,'rubber',6)

 lo=-.127 if back else -.339
 hi=pi+.219 if back else pi-.196
 paths=[]
 for u in [-1,0,1]:
  v=.351+.009*(1-abs(u))
  paths.append([(.032*u,y+v*cos(q),z+v*sin(q)) for q in np.linspace(lo,hi,24)])
 b.patch(paths,body)
 for side in [-1,1]:
  for t in ([2.87,1.444] if back else [.141,1.554]):
   b.rod((.083*side,y,z),(.034*side,y+.348*cos(t),z+.348*sin(t)),.0047,'gi',5)
  b.rod((.077*side,y,z),(0.,y+(.353 if back else -.084),.672),.011 if back else .017,body,8)
 if back:
  b.slab((.0,y-.365,z+.081),(.058,.074),.019,.011,'lens','y')
  b.box((.0,y-.346,z+.095),(.081,.021,.106),'blackmail',.009)
 else:
  b.cyl((-.072,y+.093,z+.251),.044,.107,'silver','y',12,.057)
  b.cyl((-.072,y+.151,z+.251),.048,.011,'porcelain','y',12)
  b.ball((-.072,y+.162,z+.251),(.047,.018,.045),'lensglass',12,5)
def basket(b):
 y=.693;z=.739
 # Tapered wire basket follows the flat bottom and its upper tie bar.
 for i,(w,d,h) in enumerate([(.327,.251,.0),(.338,.267,.067),(.376,.314,.224),(.385,.315,.243)]):
  p=[(u,y+v,z+h) for u,v in rr(w,d,.044,3)]
  b.pipe(p,.0066 if i==3 else .0041,'blackmail',5,closed=True)
 for u in [-1,1]:
  for j in range(11):
   t=(j-5)*.074
   b.rod((t*.327,y+u*.126,z),(t*.385,y+u*.158,z+.245),.0026,'blackpaint',5)
  for j in range(9):
   t=(j-4)*.087
   b.rod((.164*u,y+t*.251,z),(.193*u,y+t*.315,z+.245),.0024,'blackpaint',5)
  b.rod((.076*u,.519,.341),(.126*u,y+.094,z),.007,'alu',6)
  b.rod((.051*u,.52,.679),(.128*u,y-.079,z),.008,'alu',6)
 for k in range(8):b.cyl((-.121+.034*k,y,z),.0034,.239,'blackmail','y',5)
 b.slab((0.,y+.155,z+.157),(.164,.091),.009,.015,'weld','y',3)
 b.slab((0.,y+.161,z+.162),(.138,.063),.009,.011,'poly','y',3)
@lru_cache(None)
def bicycle(style):
 body=chip(['6d3434','c4c4b8','344354','318a82','292929','a68959'][style%6],.251,.42,.143,'enamel')
 with group('自転車 '+str(style),False) as c:
  b=Shape('買物自転車')
  wheel(b,-.536,True,body);wheel(b,.536,False,body)
  b.pipe([(0,.439,.707),(0.,.356,.52),(0.,.237,.334),(0.,.116,.267),(0.,-.135,.295)],.027,body,9,.071)
  b.pipe([(0.,.411,.612),(0.,.236,.313),(.0,.028,.329),(0,-.161,.389)],.02,body,8,.081)
  b.rod((0,-.109,.257),(0,-.249,.754),.022,body,8)
  b.rod((0,-.243,.723),(0,-.294,.895),.016,'silver',8)
  b.cyl((0,-.226,.701),.03,.046,'mild','z',9)
  b.rod((0,.47,.562),(0,.369,.91),.027,body,9)
  b.rod((0,.394,.841),(0,.349,1.038),.02,'satin',9)
  for e in [-1,1]:
   b.rod((.061*e,-.535,.338),(.021*e,-.111,.266),.009,body,6)
   b.rod((.052*e,-.538,.337),(.079*e,-.671,.727),.006,'gi',6)
   b.rod((.063*e,-.535,.338),(.153*e,-.623,.018),.009,'mild',6)
  b.cyl((0,-.623,.013),.012,.339,'mild','x',9)
  for y in [-.656,-.511,-.442]:
   b.cyl((0,y,.737),.006,.23,'gi','x',6)
  b.pipe([(-.108,-.386,.735),(-.108,-.773,.735),(.108,-.773,.735),(.108,-.386,.735)],.009,'gi',7,.038,closed=True)
  b.pipe([(0.,-.282,.835),(0.,-.281,.887),(0.,-.203,.889)],.019,'weld',7,.031)
  b.ball((0,-.329,.912),(.093,.141,.038),'rubber',13,7)
  b.ball((0,-.208,.909),(.045,.076,.033),'tread',12,5)
  b.pipe([(-.257,.171,1.082),(-.256,.348,1.068),(-.17,.401,.998),(.0,.365,1.016),(.173,.401,.998),(.257,.343,1.068),(.257,.165,1.082)],.014,'satin',9,.043)
  for e in [-1,1]:
   b.rod((e*.25,.155,1.084),(e*.255,.281,1.079),.021,'handle',8)
   b.rod((e*.243,.29,1.078),(e*.211,.164,1.067),.0076,'satin',7)
   b.pipe([(e*.246,.291,1.068),(e*.222,.406,1.072),(e*.133,.499,.989),(0,.479,.901),(.046*e,.427,.686)],.0032,'wire',5,.077)
  b.cyl((.188,.34,1.077),.039,.038,'polish','z',11,.029)
  b.cyl((0,-.117,.264),.048,.199,'mild','x',10)
  b.cyl((.068,-.117,.264),.093,.032,'gi','x',16)
  b.slab((.067,-.327,.293),(.618,.159),.045,.076,body,'x',5,(.147,0,0))
  for e in [-1,1]:
   b.rod((e*.111,-.117,.264),(e*.113,-.117+e*.129,.264+e*.073),.011,'silver',7)
   b.box((e*.166,-.117+e*.129,.264+e*.073),(.103,.056,.024),'blackmail',.003)
   b.box((e*.169,-.147+e*.129,.264+e*.073),(.073,.008,.016),'lemon')
  if style%5!=4:basket(b)
  b.finish()
 return c
def park(p,rot=0,style=0):
 return inst('二輪車',bicycle(style),p,rot)
def shinagawa():
 with group('北品川・駐輪場'):
  park((10.664,17.724,.083),.097,2)
  park((10.927,20.867,.083),-.138,0)
  park((11.361,23.842,.083),1.32,1)
  park((10.449,5.376,.083),pi-.038,3)
  park((10.791,-1.834,.083),.084,5)
  park((11.177,-8.467,.083),.337,4)
  park((-15.13,-37.023,.073),-pi*.418,3)
  park((-14.674,-36.245,.073),1.19,1)
  park((-14.831,-35.393,.073),1.233,0)

