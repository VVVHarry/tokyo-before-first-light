"""Station public address, on-board electronics, two independent crossing bells.
The bell follows the signal control circuit. The film camera records the propagation delay.
"""
from acoustics import *
from scoreboard import blink,shot_at,gate_fraction
from toei_signal import name as toei,door,approaching
import departures, csv
rng=np.random.default_rng(163569)
events=[]
def event(t,who,dur,where,description):
 events.append((round(t,5),who,round(dur,5),where,description))
def resonances(x,peaks):
 out=x.copy()
 for f,q,g in peaks:
  b,a=signal.iirpeak(f,q,fs=R)
  out=out+g*signal.lfilter(b,a,x,axis=0)
 return out
def pa(dst,at,tag,space,p,level,width=.31,send=.357,door_transfer=False):
 x=read(audio/'departures'/(tag+'.wav'))
 # Cast bell and compression driver, low cut from horn flare and transformer.
 floor={'toei':279,'metro':196,'track':186}[space]
 x=filt(x,floor,6823)
 x=resonances(x,[(947,4,.176),(1782,2.85,.196),(3113,6,-.142)])
 x=np.tanh(x*1.34)
 x*=db(level)/rms(x)
 yy=track(len(x)/R+.216)
 # The second and third horns point away from the camera and arrive later.
 mix(yy,.0,x,1.,p)
 mix(yy,.0488 if space!='track' else .0315,filt(x,350,4380),.348,-p+.21)
 mix(yy,.0717 if space!='track' else .0933,filt(x,564,3495),-.153,-.72)
 if door_transfer:
  # Standing inside. Glass and door pocket gradually occlude the HF.
  u=times(len(yy)/R)+at
  mask=np.interp(u,np.arange(124.9,134.,.002),[open_fraction('M',v) for v in np.arange(124.9,134.,.002)])
  cutoff=filt(yy,194,1271)
  wet=diffuse(yy,'metro')
  mix(yy,.0,wet,send)
  yy=yy*(.117+.883*mask[:,None])+cutoff*(1-mask[:,None])*.42
  in_space(dst,at,yy,'cabin',.212)
 else:in_space(dst,at,yy,space,send)
 event(at,tag,len(x)/R,space,'发车｜站台号筒与远端反射')
def beeper(note,d,hi,amount=.393,tail=.12,fall=.0):
 t=times(d+tail)
 env=(1.-np.exp(-t/.0026))*np.exp(-np.maximum(t-d,0.)*6.08/tail)
 f=T*note*(t+fall*(1.-np.exp(-t/.029)))
 x=env*(np.sin(f)+amount*np.sin(f*hi+.419)+.087*np.sin(f*3.013))
 return fade(x,.00036,.009)
from coachbell import pair as car_chime
def horn_level(dst,at,dur):
 # Pulse-width variation at the leaf alarm, with a quiet speaker click at switch-off.
 t=times(dur)
 y=np.zeros(len(t))
 for j,(f,g) in enumerate([(908.31,.784),(1121.36,.969),(897.53,.273),(2241.4,.122),(2731.,.086)]):
  ph=T*f*(t+.000041*np.sin(104.*t))+j
  y+=np.sin(ph)*g*(1.+.049*np.cos(T*16.74*t+.12*j))
 y=fade(y,.026,.046);y=filt(np.tanh(.774*y),373,4753)
 room_event(dst,at,y,'track',db(-33.9)/rms(y),-.276,.317)
 event(at,'北品川',dur,'track','侧门附近的电子报知，非品川站歌')
def bell_ring(far,j):
 # Impact component and two very close, decaying modes of the electronic bell.
 # Keep the pitch consistent. Fluctuation is at the horn, never enough to imply music.
 t=times(1.136)
 a=np.zeros(len(t));detune=.99455 if far else 1.
 for i,(f,d,g) in enumerate([(727.1,.143,.789),(753.8,.122,.631),(1454.,.099,.236),(1507.,.128,.312),
      (1710.,.079,.106),(2155.,.07,.182),(2881.,.059,.093),(3006.,.082,.15),(3542.,.044,.049),(4385.,.079,.058)]):
  theta=f*T*detune*(t-.000017*np.exp(-95*t))
  a+=g*np.sin(theta+.781*i)*np.exp(-t/(d*(.986 if far else 1.)))
 a*=roll(t/.00342)
 a+=grain(rng,len(t),852,5403)*(.0091*np.exp(-t/.065)+.078*np.exp(-t/.0037))
 a=np.tanh(a*.641)
 a+=np.roll(a,nsec(.00626))*.112
 return fade(a,.001,.037)
def boom(dst,at,duration,level):
 t=times(duration+.43)
 p=np.clip((t-.08)/duration,0,1)
 x=ramp(t,[(0,0),(.081,0),(.46,.931),(.69,1.),(duration-.551,.981),(duration,.0)],True)
 gear=phase(74.3*x+5.6+.9*np.sin(p*27.83))
 y=(np.sin(gear*1.987)*.473+.35*np.sin(gear*6.39)+np.sin(gear*8.021)*.21+.13*np.sin(gear*12.073))
 gear_scratch=grain(rng,len(t),165,764)*(.191+.061*np.sin(gear*.081))
 y+=(.27*np.sin(t*T*99.81)+gear_scratch)*.91
 y*=x
 for point,g in [(.0,.43),(.096,.195),(duration,.82),(duration+.045,.286),(duration+.104,.19)]:
  u=times(.298)
  clunk=(grain(rng,len(u),81,711)*.52+np.sin(T*99.*u)*.35+grain(rng,len(u),750,3106)*.239)*np.exp(-u/.044)*roll(u/.001)
  a=nsec(point)
  y[a:a+len(u)]+=clunk*(g*2.314)
 room_event(dst,at,fade(y,.001,.081),'street',db(level),-.37,.291)
 event(at,'道口',duration,'street','遮断机齿轮与制动')
def crossing(dst):
 # Relative to the two physical warning units, in the local view axes of the camera.
 crossing=track(34.31)
 first=26.25
 for j in range(67):
  when=first+j*.49
  current=blink(when+.0001)
  assert current==1+j%2
  s=shot_at(when)
  eye,at,*_=s.value(when)
  v=np.array(at)-eye;side=np.array([v[1],-v[0],.0]);side/=np.linalg.norm(side)
  for f in [-1,1]:
   position=(f*5.831,12.-f*2.25,3.69)
   ray=np.array(position)-eye;dist=np.linalg.norm(ray)
   pan=np.dot(ray,side)/dist
   x=bell_ring(f>0,j)
   # The first pairs travel back to a platform. A moving train masks the eastern unit.
   behind=46.547<when<57.37 and f>0
   limit=1772. if behind else np.interp(dist,[3.,8.,29.,51.],[6277.,5318.,3377.,2420.])
   x=filt(x,290,limit)
   y=db(-12.68+rng.uniform(-.16,.16))*(4.72/max(4.,dist))**.881
   if behind:y*=.16
   if f>0:y*=.782
   if when<40.5:y*=.883
   mix(crossing,when-first+dist/343.01+(0.0121 if f>0 else 0),x,y,pan)
  event(when,'京急 警報機 '+str(current),.49,'street','红灯继电器交替，声音另计传播时间')
 # Metal relay and relay cabinet underneath the horn, audible in near shot.
 for j in range(68):
  t=first+j*.49 if j<67 else 58.70
  u=times(.136)
  x=(grain(rng,len(u),408,3520)+.448*np.sin(u*1364*T))*roll(u/.00081)*np.exp(-u/.011)
  g=db(-51. if t<40.5 else -38.1 if t<46.5 else -44.)
  mix(crossing,t-first+.018,x,g,-.51)
 in_space(dst,first,crossing,'street',.236)
 boom(dst,29.7,6.1,-43.)
 boom(dst,58.7,4.45,-29.2)
def signals():
 dst=track()
 crossing(dst)
 horn_level(dst,35.071,1.877)
 pa(dst,97.027,toei,'toei',-.287,-28.86,send=.351)
 pa(dst,126.116,departures.metro,'metro',.218,-25.88,send=.311,door_transfer=True)
 pa(dst,163.849,departures.jr,'track',-.235,-25.77,send=.297)
 for when,a,kind,g,space,p in [(80.571,approaching(),'浅草线接近',-32.44,'toei',-.32),
 (95.122,door('open'),'蔵前站台门开',-34.2,'toei',.174),
 (101.849,door('close'),'蔵前站台门关',-37.5,'cabin',-.49)]:
  room_event(dst,when,a,space,db(g)/rms(a[:nsec(.866)]),p,.412)
  event(when,kind,len(a)/R,space,'站台引导')
 for k,opening,t,p,lv,space in [
  ('K',False,37.382,-.057,-31.62,'track'),
  ('A',True,94.873,-.218,-36.12,'toei'),('A',False,101.829,-.226,-35.38,'cabin'),
  ('M',True,125.021,.192,-34.56,'cabin'),('M',False,131.121,-.167,-34.29,'cabin'),
  ('J',False,172.549,.071,-33.26,'track')]:
  x=car_chime(k,opening)
  # A second emitter behind the jamb, occlusion by the closing leaf.
  if opening:
   x=ride(x,t,[(t,.0),(t+1.13,-1.),(t+1.741,-4.37),(t+2.66,-5.16)],True)
  room_event(dst,t,x,space,db(lv)/rms(x[:R]),p,.239)
  event(t,k,len(x)/R,space,'车门蜂鸣')
  room_event(dst,t+.034,filt(x,422,3182),space,db(lv-10.63)/rms(x[:R]),-.599,.29)
 stem('04_signals',dst)
 with (root/'docs'/'声画复核'/'信号声音.csv').open('w',encoding='utf-8-sig') as file:
  w=csv.writer(file);w.writerow(['起点秒','设备','长度秒','空间','声源'])
  w.writerows(sorted(events))
if __name__=='__main__':signals()

