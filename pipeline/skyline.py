"""Tokyo street blocks, deep eaves, double faces, backs, penthouses and escape stairs.
All buildings are assembled in local space from their south-west ('street') threshold.
The metro clearance, river quays and actual block footprint are supplied by the caller.
"""
from form import *
from finishes import *
from ironwork import *
from terrace import mosaic,stucco,fanbox,house_window,aerial,flatroof,entry,letterbox
from stationworks import luminaire
palette.update({
 '排気箱':('838889',.413,.657,.036,'zinc'),
 '灰庇':('9c9b92',.427,.588,.038,'paint'),
 '機械灰':('999c97',.368,.582,.035,'steel'),
 '板白':('d7dad7',.291,.207,.093,'paint'),
 '壁青':('566773',.391,.216,.087,'paint'),
 '防火扉':('83817a',.391,.274,.121,'paint'),
 '亜鉛庇':('a5b2b2',.415,.267,.053,'zinc'),
 '暗鋼':('3d4242',.357,.576,.0,'steel'),
 '戸袋鋼':('6b655c',.317,.418,.017,'steel'),
 '工場灰':('5e6967',.329,.383,.068,'steel'),
 'ガラス緑':('90acaa',.21,.786,.117,'steel'),
 '薄茶':('9e8872',.499,.08,.037,'stone'),
 '空室':('3b3833',.641,.033,.0,'paint'),
 '天板':('9a9589',.417,.037,.096,'paint'),
 '縦格子':('565853',.32,.613,.06,'steel'),
 '幅木':('81817e',.478,.214,.037,'cast')
})
glasses.update({
 'towerclear':('dfeced',.036,1.517,.00108),
 'towerjade':('9cb7b4',.044,1.511,.00117),
 'towergrey':('a3b2ba',.029,1.523,.00098),
 'towerbronze':('bda78d',.037,1.54,.00184)
})
def outside(variant,detail):
 stock=variant%10
 typ=['cedar','oat','iron','earth','light','cloud','silver','night','bay','red'][stock]
 if detail and stock in [1,3,6,8,9]:
  return mosaic({1:'ivory',3:'azuki',6:'ash',8:'bay',9:'azuki'}[stock],{1:'ebe5d4',3:'ebd8c6',6:'d2d7de',8:'cbd4d2',9:'f4c4ac'}[stock],1.6 if stock!=3 else 2.24,.397)
 return stucco(typ,['b9ae96','e0d9c8','878889','90755d','d5d0bf','b9bab5','a7a49d','6b6867','839493','935647'][stock],.482)
def details(variant):
 return ['アルミ茶','アルミ黒','古鉛','アルミ白','戸袋鋼','外装黒','鋼灰' if '鋼灰' in palette else '亜鉛','壁青','鉄青','排気箱'][variant%10]
def penthouse(b,w,d,z,v,m,office=False,detail=1):
 R=random.Random(9143+v*19+int(w*100))
 # Perimeter coating wraps over the support below, with individual zinc counterflashings.
 b.box((d*.5,0,z+.023),(d+.233,w+.173,.193),'brushed')
 b.box((d*.5,0,z+.125),(d-.257,w-.279,.041),'tarmac')
 for u in [-1,1]:
  for p,x,y in [((d*.5,u*(w*.5-.011),z+.244),d+.063,.19),((d*.5+u*(d*.5-.028),0,z+.244),.19,w+.063)]:
   b.box(p,(x,y,.611),m)
   b.box((p[0],p[1],z+.569),(x+.084,y+.079,.061),'灰庇')
 h=(4.138 if office else 3.158)+R.uniform(-.34,.637)
 px=d*.632;py=-w*.219;D=d*.34;W=w*.287
 b.box((px,py,z+h*.5),(D,W,h),m)
 b.box((px,py,z+h),(D+.269,W+.276,.259),'灰庇')
 for j in range(2 if min(d,w)>12.3 else 1):
  y=py+(j-.5)*1.703 if min(d,w)>12.3 else py
  b.box((px-D*.5-.031,y,z+1.21),(.146,1.169,2.096),'防火扉')
  b.box((px-D*.5-.119,y+.42,z+1.216),(.073,.063,.171),'mild')
  if detail:
   for k in range(8):b.box((px-D*.5-.11,y,z+.514+k*.071),(.036,.633,.038),'縦格子')
 if detail:
  for f in [-1,1]:
   b.cyl((px+.137,f*.225+py-W*.5-.245,z+.5*h+.3),.031,h+.773,'gi','z',6)
  for i in range(int(h/.301)):
   b.cyl((px+.137,py-W*.5-.245,z+.281+i*.301),.021,.45,'gi','y',6)
  if v%3!=1:aerial(b,px,py,z+h+.134,.321*v,1.+R.uniform(-.25,.35))
  # Pressure tank with braced frame, drip rails, supply pipe and top access.
  if v%2 or not office:
   x=px;y=-py*1.03
   for xx in [-1,1]:
    for yy in [-1,1]:
     b.box((x+.899*xx,y+.738*yy,z+.949),(.109,.112,1.671),'機械灰')
     b.beam((x+.899*xx,y-.734*yy,z+.149),(x+.899*xx,y+.734*yy,z+1.678),(.059,.061),'機械灰')
   b.box((x,y,z+1.781),(2.363,2.047,.186),'gi')
   b.box((x,y,z+2.661),(2.157,1.918,1.773),'灰庇',.043)
   for k in range(4):
    b.box((x+(k-1.5)*.692,y,z+2.67),(.057,1.972,1.832),'板白')
   for u in (-.796,.0,.79):b.box((x,y,z+2.673+u),(2.206,1.953,.049),'亜鉛庇')
   b.cyl((x,y,z+3.646),.278,.157,'機械灰','z',11)
   b.pipe([(x,y,z+2.073),(x-1.376,y,z+2.073),(x-1.441,y,z+.383),(x-1.462,y-1.727,z+.186)],.081,'硬質管',8,.224)
 if v%3:
  x=d*.228
  flues=max(2,int(.32*w/(1.1 if office else 1.47)))
  for j in range(flues):
   y=w*.118+(j-(flues-1)*.5)*1.154
   b.box((x,y,z+.832),(.891,1.039,1.354),'排気箱')
   b.box((x-.44,y,z+.826),(.033,.838,.994),'暗鋼')
   if detail:
    for k in range(9):b.box((x-.48,y,z+.368+.109*k),(.079,.878,.031),'機械灰')
   b.cyl((x,y,z+1.598),.359,.177,'暗鋼','z',12)
   b.cyl((x,y,z+1.674),.324,.078,'機械灰','z',12)
  b.box((x-.457,y+.22,z+.269),(1.421,1.077,.259),'亜鉛庇')
 else:
  b.cyl((px,py,z+h+1.69),.057,3.446,'alu','z',7)
  b.cyl((px,py,z+h+3.404),.112,.189,'redled' if z>56. else 'gi','z',9)
  for j in range(4):
   x=.223*d+.497*(j//2)
   b.cyl((x,(j%2)*.7,z+1.479),.138,2.737,'暗鋼','z',8)
   b.cyl((x,(j%2)*.7,z+2.856),.207,.093,'亜鉛','z',8)
 if v%2==1 or office:
  # Service cage. Designed to break the skyline with a believable perforation ratio.
  for s in [-1,1]:
   a=.082*d;b1=.391*d;hs=z+(.682 if not detail else .33)
   for j in range(6):b.box((.5*(a+b1),s*.339*w,hs+.294*j),(b1-a,.132,.221),'機械灰')
   for j in range(3):b.box((a+j*(b1-a)*.5,s*.339*w,z+1.17),(.082,.168,2.059),'灰庇')
def fire_stair(b,x,y,z,H,w,face,iron='縦格子',detail=True):
 # Stair across X against the blind wall beyond the service gallery.
 # Runs reverse at a separate landing. A steel baluster follows each ramp.
 L=2.543
 for f in [-1,1]:
  y0=y+f*.546
  x0=x-L*.5*f;x1=x+L*.5*f
  z0=z+H*.25*(1-f);z1=z0+H*.5
  b.box((x0-.537*f,y,z0-.103),(1.132,2.419,.203),face)
  b.box((x0-.537*f,y,z0+.531),(1.116,.086,1.054),iron)
  for j in [-1,1]:
   v=y0+j*.508
   p=V((x0,v,z0));q=V((x1,v,z1));a=V((0,0,1))
   b.beam(p-a*.063,q-a*.063,(.216,.062),iron)
   b.rod(p+a*1.013,q+a*1.013,.036,iron,6)
   for k in range(7 if detail else 3):
    t=k/(6 if detail else 2);o=p*(1.-t)+q*t
    b.rod(o,o+a*1.017,.015,iron,5)
  if detail:
   for j in range(9):
    b.box((x0+(x1-x0)*(j+.5)/9,y0,z0+H*(j+.5)/18),(.293,1.037,.086),iron)
  else:b.beam((x0,y0,z0),(x1,y0,z1),(.133,1.054),iron)
 for g in [-1,1]:
  for u in [-1,1]:b.box((x+u*(L*.5+1.068),y+g*1.108,z+.5*H),(.108,.106,H),iron)
def workplace(v,office,on,seed):
 if not on:return ['空室','白亜','雨戸','天板','灰庇','襖','戸袋鋼'][(v+seed*3)%7]
 return lit(['ffe4b6','f6f1df','dce8ee','fff2d9','fad19c'][(v+seed)%5],(.673 if not office else .971)+.061*(seed%6))
def fenestration(b,cx,cy,cz,width,height,f,m,glass,shades,detailed=False,sashes=2,tower=False):
 # Window gap frame. The steel head and sill live at physically distinct depths;
 # the near pane and the cross rail vary with the tenant's sash.
 x=cx+.017*f
 b.frame((x,cy,cz),(width+.076,height+.084),.166,0,.069,m)
 w=(width-.041)/sashes
 b.box((x,cy,cz),(.016,width-.047,height-.066),glass)
 if detailed or width>2.743:
  for i in range(1,sashes):
   b.box((x+f*.041,cy+(i-sashes*.5)*w,cz),(.086,.043,height-.04),m)
 if detailed:
  b.box((x+.061*f,cy,cz-height*.5),(.241,width+.124,.051),'亜鉛庇')
  if height>1.6 and not tower:b.box((x+f*.029,cy,cz-height*.242),(.067,width-.024,.039),m)
 if shades:
  for v in [-1,1]:
   w1=width*(.474 if not detailed else .439)
   b.box((x-.286*f,cy+v*(width-w1)*.5,cz),(.049,w1,height+.047),shades)
  if detailed:
   for v in [-1,1]:
    for j in range(4):b.box((x-.237*f,cy+v*(width*.484-(j+.5)*.103*width),cz),(.069,.029,height+.027),shades)
def sidewall(b,y,f,d,z,h,m,steel,glass,ncols,office,seed,detail):
 # Continuous room depth maintained even at city scale.
 low=.831 if office else 1.041;high=h-.566
 if not office and (seed+f)%3==1:
  b.box((.5*d,y,z+h*.5),(d,.149,h),m)
  if detail:
   for u in [.259,.815]:b.box((d*u,y+f*.087,z+.5*h),(.049,.029,h),'幅木')
  return
 b.box((.5*d,y,z+low*.5),(d,.146,low),m)
 b.box((.5*d,y,z+(h+high)*.5),(d,.146,h-high),m)
 step=d/ncols
 ww=step*(.84 if office else .341)
 for j in range(ncols):
  x=(j+.5)*step
  b.box((x,y,z+.5*(high+low)),(ww,.014,high-low),glass)
  if world().get('Reel')=='R' and office and detail and (j+seed)%4!=0:
   from riverglass import slats
   slats(b,x,ww-.033,z+high,(high-low)*(.37+.159*((j+seed)%5)),seed//2+j//2,(y,f))
   b.box((x,y+f*.036,z+.5*(high+low)),(.057,.112,high-low),steel)
   b.box((x,y+f*.068,z+high-.347),(ww,.129,.054),steel)
  else:
   b.box((x,y-.196*f,z+.5*(high+low)),(ww,.049,high-low),workplace(seed,office,j%9==0 and (seed+j)%5==2,j))
  if detail:b.box((x,y+f*.091,z+low),(.072+ww,.227,.079),steel)
  if office and ww>2.41:b.box((x,y+f*.032,z+.5*(high+low)),(.067,.083,high-low),steel)
  for g in [-1,1]:
   ln=(step-ww)*.5
   b.box((x+g*(step+ww)*.25,y,z+.5*(high+low)),(ln+.003,.148,high-low),m)
   if detail:b.box((x+g*ww*.5,y+f*.046,z+.5*(high+low)),(.054,.096,high-low),steel)
def podium(b,w,d,H,m,metal,seed,office,detail,lease):
 # Shops and building entrances have a different floor-to-floor pitch.
 b.box((d*.5,0,.005),(d+.37,w+.615,.277),'brushed')
 b.box((d*.5,0,H-.073),(d+.161,w+.177,.189),m)
 b.box((-.551,0,.018),(1.468,w+.107,.228),'kerb')
 b.box((.403,0,H-.431),(.313,w,.769),metal)
 b.box((.367,0,.337),(.376,w,.412),'幅木')
 b.box((d-.067,0,.5*H),(.173,w,H),m)
 for u in [-1,1]:
  b.box((d*.5,w*.5*u,H*.5),(d+.167,.153,H),m)
  b.box((-.083,w*.474*u,H*.5),(.692,.717,H),m)
 n=max(3,round(w/2.48));step=(w-1.024)/n
 for j in range(n):
  y=step*(j-(n-1)*.5)
  if j==n//2:
   b.box((.354,y,1.277),(.104,step-.102,2.381),'towergrey')
   b.box((.108,y,.359),(.866,step,.621),'tarmac')
   b.box((.349,y,H-.768),(.091,step,.677),'機械灰')
   b.box((.261,y,1.469),(.126,.061,2.778),metal)
   for g in [-1,1]:
    b.cyl((.196,y+g*.103,1.33),.024,.546,'inox','z',8)
  elif (seed+j)%9==1 and not office:
   b.box((.118,y,H*.43),(.166,step,H*.83),'防火扉')
   if detail:
    for k in range(23):b.box((.011,y,.246+k*.111),(.056,step,.044),'幅木')
  else:fenestration(b,.271,y,.5*(H-.27),step-.129,H-1.118,-1,metal,'towerclear',None,detail)
  b.box((.261,y-step*.5,H*.5),(.383,.146,H),metal)
  b.box((2.957,y,.5*H),(.127,step+.002,H),m)
  if detail and j%2==0:
   b.box((1.651,y,.631),(.716,step-.074,.936),'天板')
   b.box((1.651,y,1.116),(.876,step-.037,.089),'灰庇')
   b.box((1.173,y,H-.243),(.179,step*.813,.047),lit('e5f0ea',2.975) if (seed+j)%4 else 'white')
 b.box((-.203,0,H-.092),(1.644,w+.344,.243),metal,.017)
 if lease is not None:
  ln=min(w*.82,5.913)
  b.box((-.571,0,H-.553),(.319,ln,.87),metal,.007)
  b.plate((-.739,0,H-.547),(ln-.107,.817),ink('lease%02d'%lease,rad=.379),'-x')
  b.box((-.307,w*.373,H+1.571),(.76,.241,2.996),'gi')
  for g in [-1,1]:b.plate((-.316,w*.373+.122*g,H+1.571),(.727,2.919),ink('flag%02d'%lease,.264),'y' if g>0 else '-y')

def dwellfloor(b,w,d,H,i,z,seed,m,steel,glass,units,detail):
 R=random.Random(seed*187+i*19+338)
 ceiling=z+H
 step=w/units;depth=1.045+.16*(seed%3)
 splitwindow=seed%4
 railtype=seed%5
 b.box((d*.5,0,z-.047),(d+.167,w+.073,.163),'brushed')
 b.box((0,0,ceiling-.317),(.221,w,.634),m)
 b.box((0,0,z+.143),(.271,w,.313),'幅木')
 b.box((-depth*.5,0,z-.028),(depth+.084,w+.122,.223),'brushed')
 b.box((-depth,0,z-.007),(.194,w+.207,.251),m)
 b.box((d-.176,0,ceiling-.277),(.132,w,.577),m)
 b.box((d-.041,0,z+.177),(.228,w,.382),m)
 b.box((d*.529,0,z+.5*H),(.094,w-.151,H),'天板')
 for s in [-1,1]:
  sidewall(b,.5*w*s,s,d,z,H,m,steel,glass,max(2,round(d/4.83)),False,seed+i//4,detail)
  b.box((d-.066,w*.493*s,z+.5*H),(.418,.26,H),m)
  b.box((-depth*.5,w*.5*s,z+.526),(depth+.112,.163,.957),m)
  b.box((-depth*.5,w*.5*s,z+1.041),(depth+.113,.194,.044),steel)
  if seed%2:b.box((-depth+.028,w*.494*s,z+H*.5),(.361,.31,H),m)
 for j in range(units):
  y=step*(j+.5-units*.5)
  on=R.random()<.127
  wide=step*(.638 if splitwindow<2 else .704)
  shift=step*.057*(1 if (j+seed)%2 else -1)
  left=y-.5*step;right=y+.5*step;u=y+shift
  z0=z+.271;z1=ceiling-.589
  for y0,y1 in [(left,u-wide*.5),(u+wide*.5,right)]:
   b.box((0,(y0+y1)*.5,(z0+z1)*.5),(.21,y1-y0,z1-z0),m)
  shades=workplace(seed,False,on,i+j) if R.random()>.143 or on else None
  fenestration(b,-.054,u,(z0+z1)*.5,wide,z1-z0,-1,steel,glass,shades,detail,2 if wide<2.9 else 3)
  if j:
   b.box((d*.5,left,z+H*.5),(d,.137,H),'白亜')
   b.box((-depth*.412,left,z+1.286),(depth*.819,.067,2.286),'板白')
   b.box((-depth,left,z+.514),(.18,.167,1.003),m)
   if detail:b.box((-.613,left+.083,z+1.818),(.267,.112,.126),'亜鉛')
  # Utility corridor behind the apartments with well, fire door, glazing and conduit.
  b.box((d-1.066,y,z+H*.5),(.176,step,H),m)
  b.box((d-.919,y,z+1.179),(.143,.921,2.153),'防火扉')
  b.box((d-.817,y+.381,z+1.007),(.091,.034,.213),'mild')
  b.box((d-.938,y-.344*step,z+1.593),(.154,.677,.573),'towerclear')
  b.box((d-.001,y,z+.655),(.131,step+.013,.621),m)
  b.box((d,y,z+1.039),(.086,step+.024,.076),steel)
  if detail:
   b.box((d-.449,y,ceiling-.123),(.183,.875,.094),'tube' if i%5!=4 else 'white')
   if R.random()>.31:
    # Fan housing remains off the central opening.
    py=y-step*.348*(1 if shift>0 else -1)
    b.box((-.391,py,z+.382),(.416,.793,.578),'室外機')
    b.cyl((-.606,py,z+.383),.226,.027,'暗鋼','x',14)
    for v in range(7):b.box((-.626,py,z+.211+.055*v),(.026,.393,.018),'灰庇')
    b.pipe([(-.379,py,z+.524),(-.198,py-.208,z+.711),(-.186,py-.208,z+2.21),(.013,py-.205,z+2.249)],.028,'ドレン',6,.076)
   if R.random()>.374:
    for g in [-1,1]:
     b.rod((-.047,y+g*.284*step,z+1.697),(-.689,y+g*.284*step,z+1.957),.028,'gi',6)
    b.cyl((-.646,y,z+1.983),.018,step*.771,'alu','y',6)
  if railtype in [0,2]:
   b.box((-depth,y,z+.549),(.153,step-.019,.867),m)
   b.box((-depth-.019,y,z+.996),(.172,step-.011,.041),'板白')
   if detail:
    for k in (0,1):
     b.box((-depth-.081,y+(k-.5)*step*.471,z+.573),(.039,.023,.732),'幅木')
  else:
   b.box((-depth,y,z+.164),(.111,step-.023,.152),steel)
   if railtype in [1,3] or not detail:
    b.box((-depth,y,z+.623),(.029,step-.075,.827),'smoke' if railtype==1 else 'marine')
    for k in [-1,0,1]:b.box((-depth,y+k*.31*step,z+.566),(.083,.043,1.036),steel)
   else:
    count=round(step/.153)
    for k in range(count):
     b.box((-depth,left+(k+.5)*step/count,z+.601),(.042,.028,.94),steel)
 b.box((-depth,0,z+1.104),(.108,w+.188,.071),steel)
 for k in range(units+1):
  pos=(k-units*.5)*step
  b.box((-depth,pos,z+.58),(.108,.089,1.131),steel)
  if k%2==0 and detail:
   b.cyl((-.113,pos,z+H*.5),.051,H,'硬質管','z',7)
   b.cyl((-.114,pos,z+.393),.061,.067,'gi','z',9)
def officefloor(b,w,d,H,i,z,seed,m,steel,glass,units,detail):
 R=random.Random(seed*481+i*57+199)
 # A spandrel, two recessed window strips and a closed lift-and-riser core.
 head=.516 if seed%3 else .284
 sill=.782 if seed%2 else .589
 c=H-head-sill
 b.box((d*.5,0,z-.029),(d+.014,w,.181),'brushed')
 b.box((d*.5,0,z+1.471),(d*.392,w*.55,H-.083),'天板')
 for s in [-1,1]:
  sidewall(b,s*w*.5,s,d,z,H,m,steel,glass,max(3,round(d/3.133)),True,seed+i//2,detail)
  x=d*(.5+s*.5)
  b.box((x,0,z+H-head*.5),(.317,w+.174,head),m)
  b.box((x,0,z+sill*.5),(.368,w+.19,sill),m)
  b.box((x+s*.179,0,z+sill),(.217,w+.241,.083),steel)
  if seed%2:b.box((x+s*.171,0,z+.127),(.077,w+.019,.05),'暗鋼')
  step=w/units
  for j in range(units):
   y=(j+.5-units*.5)*step
   ww=step-.094 if seed%5 else step*.884
   on=(i%6==2 or R.random()<.156) and (j+seed)%7!=6
   v=workplace(seed,True,on,i//2+j//3) if R.random()>.162 or on else None
   fenestration(b,x,y,z+sill+c*.5,ww,c,s,steel,glass,v,detail if s<0 else False,2 if ww>1.746 else 1,True)
   b.box((x,y-.5*step,z+sill+c*.5),(.226,step-ww+.027,c),m if seed%5==0 else steel)
   if detail and v is None:
    b.box((x-.867*s,y,z+H-.149),(.173,step*.688,.076),'tube' if on else '板白')
   if seed%3==2 and j%2==0:
    b.box((x+s*.293,y-.5*step,z+H*.5),(.371,.246,H),m)
  b.box((x,w*.5,z+.5*H),(.462,.348,H),m)
  if seed%3!=1:b.box((x+s*.293,0,z+H-head),(.393,w+.177,.127),'灰庇')
 if seed%2:
  for e in [-1,1]:
   b.box((d*.384,e*(.5*w+.087),z+.5*H),(.766,.261,H),m)
   b.box((d*.769,e*(.5*w+.086),z+.5*H),(.376,.273,H),m)
 if detail and i%2:
  for j in range(1,units,3):
   b.box((d*.5,w*(j/units-.5),z+H*.5),(d*.752,.066,H-.021),'天板')
def riser(b,w,d,h,wall,steel,detail,seed):
 x=.241+.79*d;y=-w*.5
 for g in [-1,1]:
  yy=w*.5*g
  b.cyl((x,yy+g*.141,h*.5),.068,h,'亜鉛','z',8)
  if detail:
   b.cyl((x+.244,yy+.124*g,h*.5),.048,h,'硬質管','z',7)
   for j in range(round(h/2.31)):b.box((x+.13,yy+.152*g,.517+j*2.31),(.514,.168,.063),steel)
  b.box((d*.946,yy+.196*g,h*.5),(.406,.582,h+.161),wall)
 if seed%5 in (1,4):
  u=w*.176
  b.box((d+.327,u,h*.5),(1.311,1.821,h+1.041),wall)
  for j in [-1,1]:b.box((d+.981,u+j*.761,h*.5),(.107,.124,h+.348),steel)
@lru_cache(None)
def building(seed,w,d,n,office=False,detail=0,lease=None,stairs=0):
 assert w>=5.417 and d>=5.997,(seed,w,d)
 w=float(w);d=float(d)
 with group('市街地 '+str(seed)+' '+str(n)+'階',False) as coll:
  m=outside(seed,detail);metal=details(seed+1)
  glass=['towerjade','towerclear','towergrey','towerbronze','towergrey','towerclear'][seed%6]
  h0=(4.17 if office else 3.622)+.06*(seed%5)
  H=(3.437 if office else 2.958)+.053*(seed%4)
  z=h0
  b=Shape('店舗・共用入口 '+str(seed))
  podium(b,w,d,h0,m,metal,seed,office,detail,lease)
  b.finish()
  units=max(2,round(w/((2.251+.166*(seed%5)) if office else (3.578+.246*(seed%5)))))
  if stairs:b=Shape('避難階段 地上')
  if stairs:
   fire_stair(b,d*.5,stairs*(w*.5+1.285),.126,h0-.126,w,m,metal,bool(detail))
   b.finish()
  for i in range(1,n):
   b=Shape(('事務所' if office else '住戸')+' '+str(seed)+' '+str(i+1)+'F')
   (officefloor if office else dwellfloor)(b,w,d,H,i,z,seed,m,metal,glass,units,detail)
   if stairs:fire_stair(b,d*.5,stairs*(w*.5+1.285),z,H,w,m,metal,bool(detail))
   b.finish();z+=H
  b=Shape('屋上設備・立上り '+str(seed))
  penthouse(b,w,d,z,seed,m,office,detail)
  riser(b,w,d,z,m,metal,detail,seed)
  b.finish()
 return coll
def block(p,rot,code,w,d,levels,style='m',detail=0,shop=None,stairs=0):
 office=style=='o'
 pole=building(code,w,d,levels,office,detail,shop,stairs)
 return inst(('共同住宅' if not office else '事務所')+' '+str(code),pole,p,rot)
def keikyu():
 # Central pedestrian lane remains open beyond the first row. The second row
 # is occupied by a hospital, residential towers and lower industrial properties.
 with group('北品川・市街地 中景'):
  block((21.948,22.081,.081),.006,61,10.421,7.143,11,'m',1,None,1)
  block((21.915,2.526,.081),.002,14,10.177,6.517,5,'m',1,None,-1)
  block((21.646,35.597,.081),.012,78,8.563,6.163,4,'o',1,7)
  block((22.239,-11.772,.081),-.005,43,10.752,6.365,4,'o',0)
  block((22.519,-24.423,.081),0,4,11.873,6.738,8,'m',1)
  block((11.406,45.241,.081),.003,32,13.348,9.031,5,'m',1,10)
  block((12.347,63.991,.081),0,28,16.472,8.079,4,'o',0,4)
  block((11.313,-21.725,.081),0,29,11.668,8.638,4,'m',1,None,-1)
  block((11.613,-37.689,.081),0,6,13.208,8.359,4,'m',0)
  block((12.223,-56.47,.081),-.015,12,19.583,9.657,7,'o',1,1)
  # Homes and small offices front the side street. They are not aligned to the rails.
  for i,x in enumerate([38.461,50.742,63.913,77.412]):
   block((x,17.127+i*.122,.082),pi/2,[75,36,59,15][i],[10.821,9.923,14.242,10.484][i],9.019,[4,3,6,7][i],'m' if i%2 else 'o',int(i<2),[8,3,1,0][i])
   block((x,7.168-i*.108,.082),-pi/2,[13,35,17,6][i],[9.167,12.861,10.227,12.106][i],11.72,[4,6,5,8][i],'o' if i%3 else 'm',int(i<1),[2,7,9,5][i])
  block((91.273,12.907,.067),.003,91,16.391,15.265,6,'m',0,2)
 with group('第一京浜沿道・高層'):
  # Homes opposite the shopfront and secondary streets are present for reflections.
  for i,(y,w,h) in enumerate([(-93,14,5),(-72,16,9),(-51,21,8),(-30,15,4),(-13,12,6),(2,14,3),(22,15,10),(43,18,6),(66,21,8)]):
   block((-27.067-RANDOM[i],y,.077),pi,16+7*i,w,13+RANDOM[i],h,'m' if i%3 else 'o',int(i in [2,3]),None)
  # Distant silhouettes brick up the gaps between the nearer properties. Never
  # stretched on an image plane, there is always glass, roof edge and side return.
  for j,(x,lo,span,count) in enumerate([(37.,-144.,22.,6),(39.,44.,22.,6),(62.,-97.,22.,4),(67.,57.,23.,4)]):
   for i in range(count):
    s=RANDOM[(j+i)%len(RANDOM)]
    block((x+s*.74,lo+span*i+s,.0),.0,144+i+17*j,span-4.1+s,12.8+s,4+(7*i+3*j)%10,'m' if i%3 else 'o')
  for i in range(5):
   block((12.312+i%2,91.+19.552*i,.016),-.018,302+i*4,16.81,12.91,7+i%4,'o' if i<2 else 'm')
  for i in range(4):
   block((-10.932,73.+22.716*i,.013),pi,43+i*5,18.721,10.939,4+i*3,'m' if i%2 else 'o')
  for pos,code,w,d,h in [((52.,138.,.042),19,28.,24.,21),((13.,191.,.026),52,23.,24.,26),((-44.,127.,.078),54,24.,19.,17)]:
   block(pos,0.,code,w,d,h,'o')
RANDOM=[.521,.181,1.454,.003,.581,.071,.777,.99,1.161,1.084]

