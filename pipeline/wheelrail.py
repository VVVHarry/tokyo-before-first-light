"""Seven moving consists. Coupled drive, wheel/rail and aerodynamic voices.
Pitch branches are estimates matched to the measured features, not vendor models.
"""
from acoustics import *
import trackclock as tc
from scipy.ndimage import gaussian_filter1d
from hardware import knock
rng=np.random.default_rng(20180112)
def profile(k):
 pts,x=tc.profile(k)
 a,b=tc.timespans[k];t=times(b-a)+a
 # Smooth microphone moves only over the cut to avoid a step in the sound pressure.
 def col(j,d=.072):
  v=x[:,j] if not d else gaussian_filter1d(x[:,j],93*d)
  return np.interp(t,pts,v).astype('f')
 v=col(0,.0);s=col(1,.0);strength=col(2)
 pan=col(3,.071)*.784;doppler=col(4,.109);dist=col(5,.19)
 inside=col(6,.292)
 if k in 'AM':
  dep=t>(103. if k=='A' else 130.)
  doppler[dep]=1.
  pan[dep]*=.39
 if k=='M':
  inside=roll((t-141.6)/3.722)
 if k in 'JB':
  pan*=.889
 cutoff={'K':.171,'A':.288,'M':.312,'J':.247,'B':.169,'G':.052,'H':.042}[k]
 # Long consists become line sources. Do not let the nearest axle dominate the entire bed.
 gain=np.minimum(1.389,(strength/cutoff)**(.923 if k in 'KBGH' else .779))
 return t,v,s,gain,pan,doppler,dist,inside
def wheel_noise(k,t,v,s,gain,pan,dist):
 n=len(t);d=tc.direction(k)
 _,code,_,_,cars,_=tc.fleet[k]
 L,_,pitch,axle,r=tc.vehicle[code]
 wheel=phase(v/r/T)
 w=np.sqrt(v/12.43);w*=roll(v/.74)
 h=.5*np.sin(2*wheel+.352)+.32*np.sin(wheel*4.01)+.51*np.sin(wheel*.997+1.177)
 u=grain(rng,n,32.,118.)*.946+grain(rng,n,77.,159.)*.673
 u+=grain(rng,n,166.,353.)*.616
 low=u*(1.+.136*h+random_curve(rng,t,7.4,.068))
 # Bed coupling and a low cavity in the large chambers of the carbody.
 low+=np.sin(wheel*32.12+.363*np.sin(wheel*2.))*roll(v/3.827)*.28
 low+=np.sin(wheel*47.651+.618*np.sin(wheel*3.42))*roll(v/4.861)*.143
 near=1.-.79*roll((dist-7.)/39.)
 rough=grain(rng,n,263.,657.)*.751+grain(rng,n,614.,1312.)*.486
 rough+=grain(rng,n,1218.,2504.)*.214+grain(rng,n,2171.,6079.)*.118
 rough*=1.+.114*np.sin(1.273*wheel)+.057*np.sin(6.418*wheel)+random_curve(rng,t,17.3,.14)
 layer=low+rough*near*(.521+.561*w)
 # Wind alternates with coupling gaps as each lead body crosses the line of sight.
 breath=grain(rng,n,51,196)*.491+grain(rng,n,230,687)*.326+grain(rng,n,1667,4851)*.113
 if k in 'KJB':
  rel=tc.profile(k,44)
  u=np.interp(t,rel[0],gaussian_filter1d(rel[1][:,7],.93))
  delta=np.abs((u+L*.5)%L-L*.5)
  seam=np.exp(-(delta/1.291)**2)*roll(u+.782)*roll(cars*L+.637-u)
  breath*=1.+1.383*seam
  pressure=np.exp(-((u-1.213)/3.73)**2)+.546*np.exp(-((u-(L*cars-.719))/4.12)**2)
  layer+=grain(rng,n,29,70.)*pressure*.796
 layer+=breath*near*(.631*w+.403*w*w)
 return stereo(layer*w*gain,p=pan*.82)
def induction(k,t,v,s,gain,pan,doppler):
 model=tc.fleet[k][1]
 # effective gear ratio, induction slip when powering, static inverter carrier
 ratio,slip,stand,level={'K':(5.93,2.35,394.,1.),
 'A':(6.07,1.771,388.,1.),'M':(6.73,1.92,361.,.911),
 'J':(6.06,2.664,392.,.963),'B':(6.07,1.941,620.,.78)}[model]
 n=len(t);acc=1. if k not in 'AM' else np.where(t<(95 if k=='A' else 125.),-.747,1.)
 mechanical=v/(T*.430)
 # Two moving sources at a time. At changing speeds the gap between sidebands widens.
 electric=2*mechanical*ratio+acc*slip
 electrical=phase(electric*doppler)
 rotor=phase(mechanical*ratio*doppler)
 on=roll(v/.432)
 low=0.
 for mult,amp in [(2.,.091),(6.,.363),(12.,.171),(18.,.106),(24.,.054)]:
  low+=np.sin(mult*electrical+.313*np.sin(rotor*.441+1.36))*amp
 low*=roll(v/3.611)
 # Carrier branches. Each changes regime with speed. The departure and
 # recovery sidebands have different offsets, while wheel resonances stay put.
 if model=='K':
  cf=np.interp(v,[0.,.59,2.41,4.672,6.5,8.9,17.],[stand,411.,793.,800.,800.,813.,814.])
  env=(1.-roll((v-4.719)/1.179))*.886+.137
 elif model=='A':
  cf=np.interp(v,[0.,.678,3.72,5.95,7.16,14.],[stand,395.,623.,862.,896.,941.])
  env=1.-.787*roll((v-6.38)/1.338)
 elif model=='M':
  cf=np.interp(v,[0.,.7,3.72,5.95,7.16,13.6],[stand,366.,384.,401.,452.,872.])
  env=.773-.473*roll((v-7.6)/2.221)
 elif model=='J':
  cf=np.interp(v,[.0,.61,2.817,4.933,9.681,17.],[stand,417.,584.,771.,839.,887.])
  env=.596-.41*roll((v-4.485)/2.941)
 else:
  cf=681.+v*19.58;env=.263
 mf=phase(cf*doppler*(1.+random_curve(rng,t,9.7,.00183)))
 phase2=phase(doppler*(cf*1.008+random_curve(rng,t,8.871,1.347)))
 mod=.427*np.sin(electrical*2.)+.248*np.sin(electrical*5.71)
 inverter=np.sin(mf+mod)*.49+np.sin(phase2+mod*.98)*.206
 inverter+=np.sin(2.*mf+electrical*2.+.317)*.104
 inverter+=np.sin(2.*mf-electrical*2.+1.12)*.086
 inverter+=np.sin(mf+electrical*3.)*.158+np.sin(mf-electrical*3.)*.118
 inverter*=env
 # More harmonics lock to the rotating field after handover to synchronous control.
 ratio2=21. if model in 'KJ' else 15.
 sync=np.sin(electrical*ratio2+.184*np.sin(rotor*1.07))*.134
 sync+=np.sin((ratio2+6.)*electrical)*.083+np.sin(2.004*rotor)*.393
 sync*=roll((v-3.42)/2.049)
 # Helical gear noise is quieter on the coasting river spans.
 gear=np.sin(17.018*rotor+.289*np.cos(rotor*.997))*roll(v/4.13)
 gear*=.124+.149*np.sin(rotor*.744)
 q=.247 if k in 'GH' else .532 if k=='B' else 1.
 gain_tone={'K':2.37,'A':1.56,'M':2.09,'B':1.06,'J':1.738,'G':1.13,'H':1.11}[k]
 x=((low+sync)*1.039+inverter*gain_tone+gear*1.17)*on
 x+=grain(rng,n,117,261)*.361*roll(v/1.87)
 x*=1.+random_curve(rng,t,4.47,.063)+.057*np.sin(1.193*rotor)
 x*=gain*q*level
 if k in 'AM':x*=np.where(t<(95. if k=='A' else 125.),.738,1.027)
 return stereo(filt(x,43,5632),p=pan)
def flange(k,t,v,gain,pan,doppler):
 # Short unstable stick-slip oscillations at low speed. The onset of each burst
 # comes from friction and does not track inverter frequency.
 bursts={'A':[(88.183,.81,1531,.45),(90.717,1.149,1736,.571),(92.036,1.418,2764,.741),(93.484,.441,2267,.682)],
 'M':[(117.47,.86,2284,.347),(119.882,1.814,1320,.558),(122.016,1.291,1964,.49),(123.56,.412,2168,.571)],
 'K':[(48.36,.37,1655,.247),(51.119,.481,2706,.35),(54.418,.49,2387,.261)],
 'G':[(147.847,.951,1740,.34),(152.26,.481,1649,.389),(155.613,.312,1633,.29)],
 'H':[(185.16,.596,1681,.245),(190.36,.593,1756,.287)],
 'J':[(178.2,.128,1856,.243),(184.84,.491,1656,.313),(189.41,.527,1631,.229)],
 'B':[(182.992,.52,2126,.119),(191.24,.62,1559,.209)]}
 y=np.zeros(len(t))
 for at,dur,f,level in bursts[k]:
  u=times(dur)
  off=nsec(at-t[0]);q=slice(off,off+len(u))
  jitter=random_curve(rng,u,47,.0034)+random_curve(rng,u,8.,.0085)
  modulation=.872+.185*np.sin(91.16*u)+.237*np.sin(21.71*u+.13)+random_curve(rng,u,19.73,.239)
  phi=phase(f*doppler[q]*(1.+.019*u/dur+jitter+.008*np.sin(u*77.)))
  x=np.sin(phi)+.203*np.sin(2.014*phi)+.112*np.sin(3.*phi)+.177*np.sin(.474*phi+.11)
  x=x*.791+grain(rng,len(x),f*.77,f*1.93)*.317
  y[q]=level*x*edge(u,.37*dur,.279*dur)*modulation
 return stereo(y*gain*roll(v/.248),p=pan*.786)
def contact(dst,k,t0):
 # Short contacts are generated at all measured axle crossing times. Individual
 # joints excite a broad steel response and a longer, darker second structure.
 for _,car,tr,axle,y,st,at,heard,v,distance,pan in tc.axles(k):
  bridge=k in 'GH'
  below=k in 'AM' and at>(100. if k=='A' else 127.)
  u=times(.392)
  ring=[(75,.064,.716),(124.,.062,.737),(209.,.041,.49),(353.,.034,.486),(496.,.063,.213),
        (712.,.046,.276),(949.,.093,.106),(1681.,.036,.29),(2750.,.044,.096)]
  phase0=rng.uniform(.0,T)
  x=grain(rng,len(u),103,1226)*.931*np.exp(-u/.0134)
  x+=grain(rng,len(u),1281,6085)*.457*np.exp(-u/.00631)
  for i,(f,dec,g) in enumerate(ring):
   freq=f*(1.+.054*math.sin(y*1.2+i)+rng.uniform(-.013,.013))
   x+=np.sin(T*freq*u+phase0+i*.562)*np.exp(-u/dec)*g
  x*=roll(u/.00072)
  if below:
   x=filt(x,53,881)*1.17
  else:x=filt(x,27.,min(9532.,1043.+37900./max(4.471,distance)))
  weight=(9.5 if below else 38.67 if bridge else 7.24)
  g=math.sqrt(min(1.143,v/10.36))*st*rng.uniform(.691,1.081)
  g*=min(1.427,(weight/max(distance,2.71))**1.19)
  if bridge:g*=.753
  if k=='B':g*=.686
  mix(dst,heard-t0,x,g*1.874,pan*.879)
  mix(dst,heard-t0+.0028+rng.uniform(.0,.00237),x,g*.426,pan*.81)
  if bridge or k=='K':
   frame=grain(rng,len(u),46.,149.)*np.exp(-u/.095)*roll(u/.006)
   mix(dst,heard-t0+.0054,frame,g*.819,pan*.73)
def loose(y,k,t0):
 # Plate rattle, service duct and hand straps. Only heard from inside.
 for start,end in {'A':[(106.116,109.44)],'M':[(135.986,147.57)]}[k]:
  for i in range(round((end-start)*3.13)):
   at=rng.uniform(start,end)
   energy=roll(abs(tc.speed(k,at))/6.486)
   q=rng.uniform(-.818,.81)
   r=rng.uniform(.631,1.18)
   for j in range(rng.integers(1,4)):
    a=knock(r,.391,.203,'glass' if i%3 else 'catch')
    mix(y,at-t0+.0191*j,a,.14*energy/(1.+j),q)
def build(k):
 t,v,s,amp,pan,doppler,distance,inside=profile(k)
 a,b=tc.timespans[k]
 # Write in physical order, preserving the side of the track.
 base=wheel_noise(k,t,v,s,amp,pan,distance)
 drive=induction(k,t,v,s,amp,pan,doppler)
 squeal=flange(k,t,v,amp,pan,doppler)
 bump=track(b-a)
 contact(bump,k,a)
 if k in 'AM':loose(bump,k,a)
 extra=track(b-a)
 if k in 'GH':
  # The long girders carry almost an octave below the exposed rail.
  f=39.93+.13*np.sin(4.342*t)
  q=phase(f)
  res=(np.sin(q*1.981)*.493+np.sin(q*3.61)*.237+grain(rng,len(t),46,114)*.782)
  extra+=stereo(res*amp,p=pan*.617)
 if k=='M':
  # Tunnel return grows when the first bogie disappears behind the portal.
  t0=t-a;new=roll((t-141.991)/2.841)
  pulses=.89+.079*np.sin((s-17.83)*T/4.491)+.037*np.cos((s-26.33)*T/11.4)
  wall=(grain(rng,len(t),38,144)+.41*grain(rng,len(t),134,419))*new*pulses
  extra+=stereo(wall,p=-.135)
  extra+=stereo(grain(rng,len(t),160,931)*new*.47,p=.483)
  for i,ms in enumerate([.0268,.0477,.0624,.108]):
   mix(extra,ms,filt(base,65,1259),(.44-i*.082)*new,(-1)**i*.363)
 if k in 'AM':
  room=roll((t-(99.7 if k=='A' else 124.84))/.471)
  base=base*(1.-room[:,None]*.36)+filt(base,17,687)*room[:,None]*.229
  squeal*=.98
 if k=='K':
  # The first nose and the slipstream at the last flat cab.
  for sec,d,pan0 in [(48.024,1.271,.366),(55.931,1.319,-.267)]:
   u=times(d)
   whoosh=grain(rng,len(u),37,196)*.81+grain(rng,len(u),226,741)*.386
   mix(extra,sec-a,whoosh*edge(u,.32,.574),.937,pan0)
 g={'K':-24.7,'A':-25.046,'M':-25.147,'G':-30.896,'H':-30.623,'J':-25.619,'B':-29.837}[k]
 stem=base+drive*.914+bump+squeal*.834+extra*.551
 if k in 'AM':
  stem*=np.where((t>100 if k=='A' else t>125),.726,1.)[:,None]
 if k in 'JB':
  stem=ride(stem,a,[(a,-2.149 if k=='B' else .0),(179.,.0),(183.78,.0),(184.28,-2.567),(192.7,-1.96),(196.,-4.33)],True)
 stage=filt(fade(stem,.678 if k not in 'GH' else .586,.614),29,11176)
 stage*=db(g)
 print(k,'peak',round(float(dbv(peak(stage))),2),'rms',round(float(dbv(rms(stage))),2),flush=True)
 return a,stage
def run():
 dst=track()
 for k in 'KAMGJBH':
  start,x=build(k)
  if k in 'AM':
   split=nsec((100. if k=='A' else 125.)-start)
   in_space(dst,start,x[:split],'toei' if k=='A' else 'metro',.519)
   in_space(dst,start+split/R,x[split:],'cabin',.267,end=start+len(x)/R+.227)
  elif k in 'JB':
   split=nsec(184.-start)
   whole=diffuse(x,'track')
   mask=roll((times(len(whole)/R)+start-183.79)/.442)
   mix(dst,start,whole,.287*(1.-mask))
   decay=diffuse(x,'river');mix(dst,start,decay,.334*roll((times(len(decay)/R)+start-183.79)/.442))
   mix(dst,start,x)
  else:in_space(dst,start,x,'river' if k in 'GH' else 'street',.336 if k!='K' else .213)
 stem('02_rail',dst)
if __name__=='__main__':run()

