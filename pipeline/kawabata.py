"""岸の管理階段. Coordinate system is the railway survey datum.
The return cut is shared between the riverbank, the slabs and the flight.
"""
from ironwork import *
from finishes import oldcon
LIM=15.216
TOP=23.578
LEFT=-37.812
RIGHT=-35.86
DECK=.606
BOTTOM=-1.8955
STEPS=15
PITCH=.329
RISE=(DECK-BOTTOM)/STEPS
TOE=TOP-(STEPS-1)*PITCH
def terrain(b,slope):
 # No part of the old continuous ground section may cross the staircase.
 outer=[(-32.576,-12.),(-32.576,-7.274),(-33.081,-6.72),(-36.41,-2.331),(-38.809,.363),(-49.311,.477),(-49.376,-12.)]
 edge=[(-39.73,-5.),(-38.651,.557),(-37.914,.667),(-38.042,-4.532)]
 from palisade import wedge
 for section in (outer,edge):
  wedge(b,section,slope,limit=LIM)
  b.profile((0,(TOP+683.)/2,0),section,683.-TOP,slope)
 # Behind the steps, an excavated toe. The opening has separate wing walls.
 new=[(-32.576,-12.),(-32.576,-7.274),(-33.081,-6.72),(-36.41,-2.331),
      (-37.872,-2.311),(-37.872,.378),(-49.311,.477),(-49.376,-12.)]
 b.profile((0,(TOP+LIM)/2,0),new,TOP-LIM,slope)
 for a,z,x in [(-264.,LIM,-36.664),(LIM,TOP,LEFT-.065),(TOP,594.,-36.664)]:
  b.box(((x-50.116)/2,(a+z)/2,-.338),(x+50.116,z-a,1.343),'form')
def cheek(b,m):
 # The upper anchorage is continuous except for the stair return and landing.
 for a,z in [(-227.,-4.701),(TOP,226.)]:
  b.box((-37.02,(a+z)/2,-1.011),(2.332,z-a,2.667),m)
def service(a):
 m=oldcon('護岸・打継ぎ','766f61',.792,2.37)
 tor=oldcon('階段・洗い出し','b0a99b',.702,1.73)
 gutter='護岸鋼'
 def solid(x0,x1,y0,y1,z0,z1,mat,d=.0):
  a.box(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),mat,d)
 # An edge beam above the bore sits on an independent return beyond its mouth.
 solid(-38.251,-36.607,6.611,LIM,-1.08,.377,m)
 solid(-38.116,-36.593,10.969,LIM,-3.461,-.881,m)
 solid(-38.149,-36.52,7.01,LIM,.358,.534,'笠木',.008)
 solid(-38.079,LEFT+.013,LIM,TOP,-3.291,.491,m)
 solid(-41.16,LEFT-.042,LIM,TOP,.189,.552,'brushed')
 solid(-41.156,-36.635,7.531,LIM,.136,.547,'brushed')
 # Landing and retaining return at the near end, down to soil.
 solid(LEFT-.061,RIGHT+.216,LIM,TOE+.026,-3.723,BOTTOM-.086,m)
 solid(LEFT-.022,RIGHT+.116,LIM,TOE+.018,BOTTOM-.113,BOTTOM,'点検道')
 solid(LEFT-.108,-34.103,LIM-.146,LIM+.065,-4.381,BOTTOM+.091,m,.007)
 solid(LEFT-.118,-34.076,LIM-.18,LIM+.089,BOTTOM+.087,BOTTOM+.156,'笠木',.011)
 # Grating across the full stair width, with a clean-out panel to one side.
 solid(LEFT,RIGHT,TOE-.234,TOE-.027,BOTTOM-.019,BOTTOM+.005,'暗鋼')
 for v in np.arange(LEFT+.064,RIGHT-.013,.044):
  solid(v-.006,v+.006,TOE-.221,TOE-.031,BOTTOM+.004,BOTTOM+.011,'亜鉛')
 # The upper apron covers the retaining fill without blanking the cut-out.
 solid(-41.665,-35.804,TOP,TOP+2.741,.31,DECK,'kerb')
 solid(LEFT,RIGHT,TOP,TOP+.072,DECK-.089,DECK+.008,'笠木',.005)
 for f in (-1,1):
  x=LEFT+.072 if f<0 else RIGHT-.072
  contour=[(TOE-.032,BOTTOM-.345),(TOP+.02,BOTTOM-.341),(TOP+.015,DECK+.096),(TOE-.025,BOTTOM+RISE+.099)]
  a.profile((x,0,0),contour,.152,m,'x')
  a.beam((x,TOE-.011,BOTTOM+RISE+.092),(x,TOP+.023,DECK+.092),(.186,.059),'笠木',.006,up='X')
 # Treads and risers, separate cast nosings and grooved non-slip inserts.
 for i in range(1,STEPS):
  y=TOP-PITCH*i;z=DECK-RISE*i
  solid(LEFT+.094,RIGHT-.094,y,y+PITCH+.002,BOTTOM-.253,z-.049,m)
  solid(LEFT+.129,RIGHT-.129,y-.022,y+PITCH,z-.055,z,tor,.004)
  solid(LEFT+.179,RIGHT-.179,y+.005,y+.062,z-.009,z+.003,'護岸鋼')
  solid(LEFT+.173,RIGHT-.173,y-.025,y-.012,z-.05,z-.009,'笠木',.003)
  for v in [.023,.04,.056]:a.cyl(((LEFT+RIGHT)/2,y+v,z+.002),.0031,RIGHT-LEFT-.38,'暗鋼','x',6)
 # Handrail returns are bent into each end post. Uprights anchor in the stringer.
 for f in (-1,1):
  x=LEFT+.107 if f<0 else RIGHT-.107
  h0=BOTTOM+RISE+.948;h1=DECK+.948
  # Last return is above the lower landing with a planted sleeve.
  y0=TOE-.303;y1=TOP+.382
  a.pipe([(x,y0,BOTTOM-.034),(x,y0,h0),(x,TOE,h0),(x,TOP,h1),(x,y1,h1),(x,y1,DECK-.022)],.031,'alu',11,.104)
  for y,z in [(y0,BOTTOM),(y1,DECK)]:
   a.cyl((x,y,z+.019),.073,.039,'gi','z',12)
   a.cyl((x,y,z+.067),.041,.071,'溝','z',11)
  for i in (0,3,7,11,14):
   t=i/14;y=TOE+(TOP-TOE)*t;h=h0+(h1-h0)*t
   a.cyl((x,y,h-.437),.026,.881,'gi','z',10)
   a.cyl((x,y,h-.821),.051,.074,'weld','z',10)
   a.cyl((x,y,h-.044),.037,.061,'satin','z',9)
  a.rod((x,TOE,h0-.393),(x,TOP,h1-.393),.017,'gi',9)
 # Set the edge guard on actual kerbs. Do not mask the fronts of the treads.
 solid(LEFT-.229,LEFT-.044,LIM,TOP,.517,.684,'笠木',.006)
 spec_fence(a,a,LEFT-.14,LIM+.09,.679,TOP-LIM-.237,1.021,m='緑青柵',fill='wire',gap=1.53)
 solid(-36.916,-36.655,8.07,LIM,.511,.69,'笠木',.008)
 spec_fence(a,a,-36.764,8.18,.687,LIM-8.32,1.042,m='緑青柵',fill='rod',gap=1.72)
 # Rail perpendicular to the water closes both the upper landing and the foot.
 for y,x0,x1,z,h in [(LIM-.126,LEFT-.143,-36.766,.549,1.143),(LIM-.04,LEFT+.066,-34.199,BOTTOM+.154,1.095)]:
  n=ceil((x1-x0)/1.32)
  for x in np.linspace(x0,x1,n+1):
   a.cyl((x,y,z+h/2),.029,h+.026,'緑青柵','z',9)
   a.cyl((x,y,z+.048),.061,.112,'溝','z',9)
  for dz in [h,h-.413,.188]:a.cyl(((x0+x1)/2,y,z+dz),.027 if dz==h else .018,x1-x0+.023,'緑青柵','x',9)
 # Short runoff scuppers in the headwall below the service path.
 for x in np.arange(-37.526,-34.321,.638):
  a.cyl((x,LIM-.171,-2.243),.055,.226,'硬質管','y',10)
  a.cyl((x,LIM-.284,-2.243),.041,.007,'暗鋼','y',10)

