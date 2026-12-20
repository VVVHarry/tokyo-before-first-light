"""The waiting city: five beds with different perspective, no voices.
Water detail is a combination of a low impulse and short-lived entrained air.
The hit table is shared with the geometry in afterrain.py, read without loading Blender.
"""
from acoustics import *
import ast,csv
rng=np.random.default_rng(220344)
def impacts():
 module=ast.parse((root/'pipeline/afterrain.py').read_text())
 for node in module.body:
  if isinstance(node,ast.Assign) and getattr(node.targets[0],'id','')=='TIMES':
   return ast.literal_eval(node.value)
 raise LookupError('impact table')
def bubble(a,f,d,semit=.22):
 # An air pocket contracts after entrainment. Its ringing rises and damps quickly.
 e=roll(a/.000363)*np.exp(-a/d)
 p=T*f*((1.+semit)*a-semit*d*(1.-np.exp(-a/d)))
 return np.sin(p)*e
def drop(level,detail=1.):
 t=times(.248)
 thud=rng.uniform(271.,419.)
 base=grain(rng,len(t),173,698)*.279+grain(rng,len(t),801,5886)*.491
 x=.675*base*np.exp(-t/.00317)*roll(t/.00017)
 x+=bubble(t,thud,.00917,.077)*.311
 x+=bubble(t,rng.uniform(838,913),.00571,-.173)*.394
 offset=rng.uniform(.0046,.00841)
 core=3.256/rng.uniform(.001288,.001958)
 x+=bubble(np.maximum(t-offset,.0),core,.011, .117)*.418
 # Resonant volume trapped by the wake. Change its pitch and pitch travel slightly on each fall.
 back=np.maximum(0.,t-offset-.00374)
 x+=bubble(back,core*.714,.0114,.164)*.327
 x+=bubble(np.maximum(0.,back-.0133),core*1.24,.0064,.123)*.116
 x+=bubble(np.maximum(t-offset-.00291,.0),core*1.671,.00764,.209)*.195
 x+=grain(rng,len(t),1892,8928)*np.exp(-t/.017)*roll(t/.0062)*.117
 # Falling wavelet and the satellites coming back to rest.
 for q,g in zip([.023,.044,.073,.101,.131],[.38,.19,.23,.131,.049]):
  u=np.maximum(t-q*rng.uniform(.862,1.068),0.)
  x+=detail*g*bubble(u,rng.uniform(1270.,5286.),rng.uniform(.0032,.0099))*.692
  x+=detail*g*grain(rng,len(t),681,4814)*np.exp(-u/.00271)*roll(u/.000372)
 return (x*db(level)).astype('f')
def fan(d,hz,g,p=.0,rpm=24,origin=0.,age=0.):
 t=times(d)
 drift=1.+random_curve(rng,t,.43,.00047)
 motor=phase(hz*drift)
 x=np.zeros(len(t))
 for k,a in [(1.,.343),(2.,.46),(3.,.189),(4.,.141),(6.,.074),(8.,.042),(12.,.018)]:
  x+=np.sin(k*motor+rng.uniform(.0,T))*a
 rotor=phase(rpm*(1.+random_curve(rng,t,.621,.0061)))
 blade=.356*np.sin(5*rotor)+.169*np.sin(10.*rotor)+.169*np.sin(rotor*12.1)
 rustle=(1.+.078*np.sin(5.*rotor)+np.sin(rotor*(1+.028*age))*.186)*grain(rng,len(t),118,549)
 air=grain(rng,len(t),474,1551)*.21+grain(rng,len(t),1110,4509)*.064
 air+=.62*grain(rng,len(t),55,179)
 out=(x+blade+rustle*.531+air)*(1.+random_curve(rng,t,.69,.091))
 return stereo(fade(out,.072,.183),p=p)*db(g)
def wind(d,kind='street',level=-45):
 t=times(d)
 x=track(d)
 shape={'street':(1,.91,.54,.274,.125),'shop':(.98,1.18,.568,.304,.134),
 'station':(.812,.832,1.,.529,.215),'sub':(1.,1.18,.966,.396,.184),'cabin':(.721,.651,.476,.313,.098),
 'big':(1.188,1.075,.471,.319,.146),'abutment':(1.113,.93,.461,.226,.102)}[kind]
 swell=1.+np.clip(random_curve(rng,t,.482,.141),-.231,.329)
 for (lo,hi),g in zip([(34.,83.),(78.,176.),(186.,451.),(395.,1631.),(1779.,6593.)],shape):
  moist=grain(rng,len(t),lo,hi,True)
  width=np.interp(lo,[33.,110.,390.,1620.],[.211,.39,.687,.914])
  w=(1.+np.clip(random_curve(rng,t,rng.uniform(.183,.966),.16),-.29,.32))*swell
  x+=stereo(moist,width)*np.float32(g)*w[:,None]
 return x*db(level)
def passing(d,time,p,g,v=12.,h=8.2,wet=.7):
 # Diffuse road noise, refracted behind a facade, no on-screen vehicle.
 t=times(d)
 z=(t-time)*v
 distance=np.sqrt(h*h+z*z)
 fd=h/distance
 pos=.85*p*z/distance
 wave=phase(64.38*(1.-(v/343.)*z/distance)*(.972+.042*roll(t/d)))
 motor=np.sin(wave)*.541+.403*np.sin(2.01*wave)+.191*np.sin(3.022*wave)+.203*np.sin(4.773*wave)
 air=grain(rng,len(t),51,211)*1.23+grain(rng,len(t),167,555)*.637
 hiss=grain(rng,len(t),668,2150)*.473+grain(rng,len(t),1450,6203)*.191
 hiss*=fd**.953*wet*(1.+random_curve(rng,t,9.1,.079))
 x=(motor+air+hiss)*fd**1.271
 return stereo(fade(x,.478,.618),p=pos)*db(g)
def birds(d,level,spread=.54):
 # A few soft short phrases in the distance rather than a repeated birdsong loop.
 y=track(d)
 for j0,when in enumerate(np.sort(rng.uniform(.0,d-.625,max(1,round(d*.307))))):
  pan=rng.uniform(-spread,spread);f=rng.uniform(2230.,3960.);v=rng.uniform(.51,1.)
  start=when
  v*=.163 if j0%4==1 else .56
  for j in range(int(rng.choice([1,1,2,2,3]))):
   t=times(rng.uniform(.083,.164));p=t/t[-1]
   a,b,c=rng.uniform(.683,1.01),rng.uniform(1.15,1.37),rng.uniform(.461,.96)
   freq=f*ramp(p,[(0,a),(.19+.093*(j%3),b),(.594+.077*j,.94+.056*j0),(1.,max(.715,c))],True)
   ph=phase(freq+107.*np.cos(t*T*(56.34+21.2*j))+39.*np.cos(T*t*122.08))
   voice=(np.sin(ph)*(.82+.18*np.sin(2.05*T*p))+.253*np.sin(1.431*ph)+.24*grain(rng,len(t),2110,5214))
   voice*=edge(t,.0137,t[-1]*.651)
   mix(y,start,voice,db(level)*v,pan)
   start+=t[-1]+rng.uniform(.047,.118)
 return filt(y,1220,5470)

def line_hum(d,center,level,pan,mod=.639):
 t=times(d)
 a=phase(center+random_curve(rng,t,.791,.087))
 y=np.zeros(len(t))
 for h,w in [(1,.49),(2,.78),(3,.174),(4,.31),(5,.082),(6,.069),(8,.056),(11,.021)]:
  y+=w*np.sin(h*a+rng.uniform(.0,T))
 y+=(grain(rng,len(t),435,4137)*.064+grain(rng,len(t),831,1724)*.073)*(1.+.642*np.sin(a*2.))
 y*=1.+random_curve(rng,t,.78,.091)*mod
 return stereo(y,p=pan)*db(level)
def streetsets(dst):
 opening=wind(7.72,'street',-48.86)
 opening+=line_hum(7.72,50.,-48.194,.463)
 opening+=birds(7.72,-49.6)
 mix(opening,.017,passing(6.6,3.89,-1,-47.91,11.43,11.9,.76))
 mix(opening,1.029,drop(-39.28),p=.831)
 mix(opening,5.44,drop(-42.23),p=-.384)
 mix(dst,-.27,fade(opening,.784,.697))
 # The shop-front machine: a switch, rotor, and the small obstruction of the first grille.
 shop=wind(15.87,'shop',-45.49)
 shop+=birds(15.87,-45.6)
 mix(shop,.192,fan(9.188,49.99,-40.7,.547,18.369))
 motor=fan(6.61,50.,-38.67,.57,37.69,age=1.)
 u=times(6.61)
 motor*=ramp(u,[(.0,.0),(.053,.891),(.36,1.07),(.732,.731),(4.67,.679),(6.61,.043)],True)[:,None]
 onset=times(.91)
 motor[:len(onset)]+=stereo(np.sin(phase(38+42*roll(onset/.441)))*edge(onset,.072,.714),p=.436)*db(-39.17)
 mix(shop,1.416,motor)
 for at,v in [(1.36,-31.72),(1.392,-34.11),(12.457,-44.44)]:
  t=times(.131);x=grain(rng,len(t),223,2607)*roll(t/.00076)*np.exp(-t/.0171)
  mix(shop,at,x,db(v),.505)
 mix(shop,5.97,passing(8.5,3.106,1,-38.394,9.016,12.57,.891))
 for i in range(8):mix(shop,rng.uniform(1,15.39),drop(rng.uniform(-42,-33)),p=rng.uniform(-.694,.799))
 mix(shop,7.084,fan(8.41,50.,-44.2,-.518,25.029))
 mix(dst,6.539,fade(shop,.805,.598))
 # Two parts of the same street with the booth roof and the track well between them.
 canopy=wind(19.47,'station',-44.743)
 canopy+=line_hum(19.47,50.,-51.14,-.573)
 canopy+=birds(19.47,-47.76)
 mix(canopy,.17,fan(18.87,81.9,-42.81,.576,27.33))
 mix(canopy,3.73,passing(8.72,3.94,-1,-48.47,10.,15.4))
 in_space(dst,21.543,fade(canopy,.841,.758),'track',.156,end=41.38)
 road=wind(24.36,'street',-43.71)
 road+=line_hum(24.36,50.,-49.281,-.436)
 mix(road,17.72,birds(6.502,-42.51))
 mix(road,.484,passing(9.381,4.76,1,-44.81,14.777,20.63))
 mix(road,17.07,passing(7.06,4.096,1,-46.126,9.,25.56))
 for i in range(15):mix(road,rng.uniform(.1,23.8),drop(rng.uniform(-44.8,-34.87)),p=rng.uniform(-.73,.71))
 mix(dst,39.893,fade(road,1.07,1.381))
 # Shophouse staircase. Reflections of Edo-dori give way to an extraction fan on the landing.
 stair=wind(8.92,'shop',-44.05)
 mix(stair,.0,passing(7.96,1.773,-1.,-36.776,12.46,6.21,.649))
 mix(stair,1.023,fan(7.88,50.,-40.39,-.173,36.17))
 stair+=line_hum(8.92,99.93,-53.42,.624)
 for t in (2.12,4.418,7.66):mix(stair,t,drop(-34.85),p=.494)
 in_space(dst,72.362,fade(stair,.969,1.76),'passage',.242,end=81.34)
 # Reprise of the transformer beside the crossing.
 out=wind(10.731,'street',-48.374)
 out+=line_hum(10.731,50.,-50.831,.416)
 mix(out,.13,passing(6.263,2.17,1,-47.2,11.48,14.915))
 mix(out,2.14,birds(7.671,-54.71))
 mix(out,2.031,drop(-44.23),p=.371)
 mix(out,7.067,drop(-40.25),p=-.637)
 mix(dst,202.553,fade(out,1.337,1.81))
 # Four exact primary contacts and the split-off bead along the pressed steel return.
 for i,t in enumerate(impacts()):
  p=[-.069,-.034,.078,.114][i]
  a=drop([-20.31,-18.94,-19.12,-19.94][i])
  room_event(dst,t+.00331,a,'street',1.,p,.157)
  mix(dst,t+.0492,drop(-31.67,.413),p=p+.067)
def wash(d,reach,wall):
 # Short capillary slaps and a longer exchange with the bridge pier.
 t=times(d);swells=.78+.196*np.sin(t*3.191)+.174*np.sin(5.801*t+.87)+random_curve(rng,t,1.436,.12)
 y=track(d)
 for j in range(2):
  surf=grain(rng,len(t),109,398)*.756+grain(rng,len(t),426,1469)*.512+grain(rng,len(t),1250,5221)*.167
  y[:,j]=surf*(swells+random_curve(rng,t,4.,.14))*.374
 for i in range(round(d*reach)):
  at=rng.uniform(.0,d-.76)
  u=times(rng.uniform(.18,.771))
  sw=roll(u/.049)*np.exp(-u*rng.uniform(5.,13.))
  angle=rng.uniform(-.886,.886)
  wet=grain(rng,len(u),195,661)*.621+grain(rng,len(u),671,1631)*.5+grain(rng,len(u),937,4950)*.18
  g=rng.uniform(.35,1.369)
  mix(y,at,wet*sw,g,angle)
  for j in range(rng.integers(1,6)):
   a=rng.uniform(.008,.173)
   f=10.**rng.uniform(2.258,3.44)
   z=np.maximum(.0,u-a)
   burst=bubble(z,f,rng.uniform(.006,.037),rng.uniform(-.217,.387))
   mix(y,at,burst,g*rng.uniform(.059,.463),angle+.044*j)
  if i%7==3:
   slap=grain(rng,len(u),59,288)*1.176+np.sin(phase(112.+78.*np.exp(-7*u)))*.633
   mix(y,at,slap*sw,wall*g,angle)
 return y
def waterfronts(dst):
 for i,(a,d,g,span) in enumerate([
  (62.636,11.593,-37.16,'bridge'),(146.487,11.127,-42.37,'river'),
  (183.164,13.73,-40.443,'river'),(195.199,9.601,-35.84,'bridge')]):
  wide=span=='bridge'
  x=wind(d,'big' if wide else 'abutment',-42.91 if wide else -43.41)
  x+=wash(d,11 if wide else 8,1.151 if wide else .813)*db(g)
  x+=birds(d,-47 if wide else -52)
  mix(x,.216,passing(d-.46,rng.uniform(2.1,d-2.36),1.-2.*(i%2),-44.073 if wide else -48.716,15.154,27.435,.711))
  if wide:
   # A slow, low engine carried down the water. Slight beating between two different shafts.
   u=times(d)
   q=phase(43.1+.14*np.sin(.6*u)+random_curve(rng,u,.397,.17))
   engine=.473*np.sin(q*1.017)+.342*np.sin(q*1.974)+np.sin(2*q)+.241*np.sin(4*q)+.186*np.sin(q*5.025)
   engine+=.59*grain(rng,len(u),91,216)
   mix(x,0,engine,db(-44.38),np.interp(u,[0,d],[-.6,.27]))
   # Loose float hardware, with two small returns.
   for z in (1.74,5.487,7.104):
    u=times(.372)
    y=grain(rng,len(u),574,2947)*np.exp(-u/.0133)
    for f in (548.,1261.,1944.6,3618.):
     y+=np.sin(u*T*f)*np.exp(-u/.0743)*.293
    mix(x,z,y*roll(u/.000497),db(-39.8),-.466)
    mix(x,z+.038,filt(y,173,1695),db(-45.1),-.316)
  in_space(dst,a,fade(x,.999,1.099),span,.259,end=a+d+.44)
def underground(dst):
 for k,start,end,inside,loc,g in [('A',79.49,109.964,100.,'toei',-44.392),('M',108.936,147.994,125.,'metro',-44.241)]:
  d=inside-start+.36;dx=end-inside+.442
  x=wind(d,'sub',g)
  x+=line_hum(d,50.047,-45.09,-.541)
  x+=fan(d,50.,-44.382,.38,27.63 if k=='M' else 32.541)
  # Beyond one column, a ballast with an intermittent high partial.
  t=times(d)
  hum=(np.sin(t*T*201.1)*.683+.44*np.sin(t*T*403.12)+.174*np.sin(t*T*1428.31))
  hum*=.671+.243*np.sin(2.146*t)+.144*random_curve(rng,t,2.)
  mix(x,.0,hum,db(-46.468),-.47)
  in_space(dst,start,fade(x,.817,.644),loc,.327,end=inside+.519)
  y=wind(dx,'cabin',-46.04)
  y+=fan(dx,81.997 if k=='A' else 77.89,-43.83,-.227,29.02 if k=='A' else 31.148)
  y+=line_hum(dx,61.24 if k=='A' else 59.95,-48.24,.136)
  # Intrusion through the nearest pair of doors, then a small displacement of air as they close.
  z=wind(dx,'sub',-42.394)
  tu=np.arange(0,dx+.125,.023)
  f=np.interp(times(dx),tu,[open_fraction(k,inside-.442+v) for v in tu])
  y+=z*(.144+.834*f[:,None])
  in_space(dst,inside-.442,fade(y,.713,.881),'cabin',.19,end=end+.147)
def run():
 dst=track()
 streetsets(dst)
 waterfronts(dst)
 underground(dst)
 # Under the JR roof. Hornless distant traffic on the bridge, then wind in the cable trays.
 x=wind(28.726,'station',-43.77);x+=line_hum(28.726,49.967,-47.254,.57)
 x+=birds(28.726,-47.314,.713)
 mix(x,.457,fan(21.881,66.27,-43.776,-.379,37.921))
 mix(x,3.789,passing(9.54,3.722,1,-44.391,9.685,14.89))
 mix(x,12.39,passing(11.12,6.6,-1,-45.053,11.3,19.666))
 for t in [2.326,7.957,18.747]:mix(x,t,drop(-35.79),p=.516)
 in_space(dst,155.963,fade(x,.873,1.271),'track',.208,end=184.89)
 stem('01_city',fade(filt(dst,30,14477,3),.436,1.379))
if __name__=='__main__':run()

