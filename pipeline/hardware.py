"""Door closures, gate rollers, latches, air and brake valves. No people, announcements or samples.
Each cue is placed by the limit switch in the same kinematic clock as scoreboard.py
and barrier.py. The local microphone mostly hears the nearest leaf; two other bays
let us hear a train instead of one isolated machine.
"""
from acoustics import *
import csv
rng=np.random.default_rng(630725)
events=[]
def hit(actor,start,stop,kind):
 events.append([actor,'%.6f'%start,'%.6f'%stop,kind])
def knock(weight=1.,ring=1.,soft=0.,kind='post'):
 # gaskets, spring, latch and shell each have a different decay.
 tones={
  'post':[(109.,.065,.62),(247.,.079,.796),(417.,.028,.49),(713.,.056,.28),(1681,.013,.167)],
  'gate':[(153.,.052,.596),(212.,.037,.54),(586.,.049,.391),(1185.,.048,.268),(2517,.011,.099)],
  'catch':[(246.,.036,.511),(403.,.021,.509),(917.,.029,.427),(1390.,.022,.543),(2580.,.026,.381)],
  'body':[(67.,.084,.792),(97.,.093,.639),(189.,.077,.557),(439.,.049,.282),(718.,.083,.152)],
  'rail':[(133.,.097,.413),(352.,.048,.544),(517.,.11,.307),(1510.,.041,.432),(2398.,.081,.153)],
  'glass':[(192.,.068,.48),(371.,.073,.673),(621.,.079,.486),(1368.,.113,.324),(3406.,.022,.093)]
 }[kind]
 t=times(.483);x=np.zeros(len(t))
 for f,d,g in tones:
  rr=ring*rng.uniform(.968,1.042)
  e=np.exp(-t/(d*rr))
  x+=np.sin(T*(f/weight*rng.uniform(.978,1.02))*(t-.00031*(1.-np.exp(-t/.0038)))+rng.uniform(.05,1.28))*e*g
 x+=grain(rng,len(t),224,8372-5300*soft)*(.493-.243*soft)*np.exp(-t/(.006+soft*.006))
 x+=grain(rng,len(t),97,1009)*.62*np.exp(-t/.028)
 x*=roll(t/(.000328+soft*.0015))
 return fade(x,.00019,.035)
def leak(length,amount=.76,tone=1.,attack=.049,rel=.212):
 t=times(length)
 slow=random_curve(rng,t,7.,.081)
 sibilance=grain(rng,len(t),1434*tone,5910*tone)*.392
 tube=grain(rng,len(t),450*tone,978*tone)*.732
 cavity=grain(rng,len(t),277*tone,3404*tone)*.373
 flow=grain(rng,len(t),102*tone,251*tone)*.437
 tonepipe=np.sin(phase((1908-43*np.exp(-t/.18)+slow*82.)*tone))
 y=(sibilance+tube+cavity+flow+tonepipe*.046)*(1.+slow+random_curve(rng,t,119.,.038))
 y*=edge(t,attack,rel)*np.exp(-amount*t/length)
 return y
def move(line,opening,dur,isgate,mirror):
 u=times(dur+.119)
 r=roll((u-.025)/.024)*roll((dur+.038-u)/.05)
 # Analytical velocity derivative of the same trapezoid as the animation, including the buffer.
 x=np.clip(u/dur,0,1)
 speed=(np.minimum(np.minimum(x/.21,(1.-x)/.21),1.))**.977
 ramp=np.cumsum(speed)/(R*.79*dur)
 p=ramp*(1.079 if isgate else .661)
 tension={'K':.917,'J':1.033,'A':.955,'M':1.076}[line]*(1.+mirror*.018)
 if isgate:tension*=1.226
 freq=tension*(48.32+102.9*speed+2.433*np.sin(p*181.)+1.24*np.sin(p*54.4))
 rotor=phase(freq*rng.uniform(.976,1.018))
 gear1=np.sin(rotor)*.426+np.sin(rotor*2.012+.729)*.287+np.sin(rotor*4.166)*.133
 gear2=np.sin(rotor*4.99+.2*np.sin(rotor*.024))*.129+np.sin(rotor*6.977)*.072
 belt=grain(rng,len(u),214,633)*.537+grain(rng,len(u),781,2622)*.288
 roll1=grain(rng,len(u),61,231)*.799
 roll2=grain(rng,len(u),1136,4782)*.115
 rollmod=(1.+.148*np.sin(p*137.)+.043*np.cos(p*813.)+random_curve(rng,u,18,.128))
 # Level ratio of running gear, rollers and skin. A plenum exhaust is
 # separate from linear motor noise and is absent from the JR leaf.
 rubber,motor,treble={'K':(.414,.254,.291),'J':(.246,.183,.642),
  'A':(.296,.481,.891),'M':(.277,.218,.492)}[line]
 if isgate:rubber,motor,treble=.245,.427,.894
 x=(belt+roll1+roll2)*rubber*rollmod+gear1*motor+gear2*treble
 env=r*speed**.612
 if not isgate and line=='K':
  x+=leak(len(u)/R,.726,1.15,.017,.287)*.562
 if not opening and not isgate:
  # Perishing face seal brushing a door pocket. The pitch changes under pressure.
  s=np.exp(-((u-dur+.184+.034*mirror)/.083)**2)
  x+=s*np.sin(phase(1044.-202*s+28.*np.sin(136*u)))*{'K':.122,'J':.036,'A':.073,'M':.06}[line]
 y=env*x
 for j,q in enumerate(([.04,.263,.488,.692,.759,.88,.96] if not isgate else [.201,.31,.506,.729,.931])):
  pulse=np.exp(-((ramp-q+.002*rng.normal())/(.005+j*.00033))**2)
  y+=pulse*grain(rng,len(u),105,1819)*.251
 return fade(y,.006,.032)
def plant(dst,k,t0,t1,opening,place,vol,bearing):
 for isgate in ([False,True] if k in 'AM' else [False]):
  offset=(.129 if opening else -.111) if isgate else 0.
  start=t0+offset;duration=t1-t0;when=t1+offset
  hit(k,start,when,('站台门' if isgate else '车门')+('开' if opening else '关'))
  scene=track(duration+2.53);pre=.522
  side=bearing+(.081 if isgate else 0.)
  side=np.clip(side,-.69,.69)
  # First a contactor, then the actuator and synchronized but physically separate leaves.
  mix(scene,pre-.138,knock(.883,.713,.11,'catch'),.193,side+.12)
  mix(scene,pre-.079,knock(1.23,.71,.7),.194,side-.05)
  if not isgate:
   release={'K':.316,'J':.024,'A':.119,'M':.077}[k]
   mix(scene,pre-.047,leak(.643 if k=='K' else .416,1.838,.87,.014,.131),release,side+.131)
   if k=='K':
    mix(scene,pre-.021,knock(.873,.59,.127,'catch'),.382,side-.19)
   if k=='J':
    # Linear drive. Quiet running, with a pulse from each worn guide.
    for at in (.418,1.017,1.594):
     mix(scene,pre+at,knock(.93,.452,.37,'rail'),.091,side+at*.22-.23)
   if k=='M':
    mix(scene,pre-.057,knock(1.242,.71,.82,'body'),.284,side+.086)
   if k=='A':
    mix(scene,pre+.061,knock(.818,.61,.17,'gate'),.254,side+.126)
  u=times(duration+.119)
  position=np.array([open_fraction(k,start+t-offset) for t in np.arange(0,duration+.183,.005)])
  q=np.interp(u,np.arange(len(position))*.005,position)
  for j in (-1,1):
   angle=side+j*(.039+.151*q)
   y=move(k,opening,duration,isgate,j)
   mix(scene,pre,y,.283,angle)
   mix(scene,pre+.012,knock(1.09,.663,.51,'gate' if isgate else 'body'),.169,side+.131*j)
   stop=pre+duration+rng.uniform(.0,.007)
   hitpan=side+j*(.217 if opening else .029)
   typ='gate' if isgate else {'K':'post','A':'post','M':'body','J':'body'}[k]
   scale={'A':.967,'K':1.198,'J':.944,'M':1.095}[k]
   mix(scene,stop,knock(scale*rng.uniform(.961,1.074),.716,.657,typ),.398 if not opening else .289,hitpan)
   mix(scene,stop+.0182,knock(1.,.648,.682,'glass'),.17,hitpan)
  if not opening:
   force=.291 if isgate else {'K':.361,'A':.526,'J':.195,'M':.217}[k]
   mix(scene,pre+duration+.096,knock(.94,.528,.067,'catch'),force,side)
   mix(scene,pre+duration+.127,knock(.791,.649,.515,'catch'),force*.446,side+.096)
   if not isgate:
    cut=pre+duration
    if k=='K':
     mix(scene,cut+.122,leak(.989,1.54,1.329,.027,.43),.273,side+.108)
    if k=='A':
     mix(scene,cut+.057,knock(.728,.66,.088,'gate'),.419,side-.085)
     mix(scene,cut+.31,leak(.381,1.942,.621,.018,.129),.154,side+.138)
    if k=='J':
     mix(scene,cut+.032,knock(1.318,1.096,.79,'body'),.417,side+.024)
     mix(scene,cut+.281,knock(.869,.413,.52,'rail'),.104,side-.21)
    if k=='M':
     mix(scene,cut+.106,leak(1.592,.932,1.438,.316,.61),.173,side-.23)
     mix(scene,cut+.789,knock(.879,.783,.39,'body'),.116,side+.19)
  else:
   mix(scene,pre+duration+.066,knock(.879,.447,.08,'catch'),.212,side-.21)
  gain=db(vol+(-3.9 if isgate else 0.))
  # A platform door heard from inside loses its upper octave when
  # the full-height onboard panels close. Its rail remains audible below.
  if isgate and place=='cabin':
   air=np.arange(len(scene))/R-pre
   opening_curve=np.interp(air,np.arange(len(position))*.005,position)
   bleed=.158+.842*opening_curve**.733
   scene=filt(scene,0,1633,2)*.234+scene*bleed[:,None]*.798
  direct=scene*gain
  # Other openings, diffuse and partly screened by pillars.
  mix(direct,.0214,filt(scene,82,3317),gain*.379,-.58)
  mix(direct,.0352,filt(scene,91,2433),gain*.281,.61)
  in_space(dst,start-pre,direct,place,.316 if place!='cabin' else .229)
def valve(dst,k,t,level,p,space,dur,brake=False):
 x=track(dur+.89)
 weight={'A':.841,'K':.906,'M':1.13,'J':1.061}[k]
 mix(x,.0,knock(weight,.91,.31,'catch'),.51,p)
 mix(x,.0154,knock(1.37,.842,.31,'body'),.72,p+.064)
 shape={'K':(.019,.176,.877),'A':(.073,.428,.67),'M':(.041,.32,.831),'J':(.061,.251,.621)}[k]
 stream=leak(dur,2.11 if brake else 1.72,weight,shape[0],shape[1])
 u=times(dur)
 stream*=1.-.415*np.exp(-np.square((u-dur*(.39 if brake else .256))/(.062*weight)))
 vf=filt(stream,178*weight,1766*weight,1)*.594+stream*.406
 mix(x,.034,vf,shape[2],p)
 mix(x,dur*(.286 if k in 'MK' else .471),leak(dur*.611,1.816,.826,.031,.197),.363,p-.229)
 mix(x,dur+.072,knock(1.22,.516,.34,'catch'),.139,p+.079)
 mix(x,dur+.109,leak(.536,2.219,.742,.013,.184),.259,p+.221)
 hit(k,t,t+dur,'制动余压' if brake else '松闸')
 in_space(dst,t,x*db(level),space,.29)
def run():
 dst=track()
 for k,a,b,o,loc,g,p in [
 ('K',37.25,39.65,0,'track',-21.32,.06),
 ('A',95.,96.8,1,'toei',-22.91,-.056),
 ('A',102.,104.35,0,'cabin',-24.62,.389),
 ('M',125.1,126.9,1,'cabin',-23.32,.103),
 ('M',131.3,133.6,0,'cabin',-22.74,-.02),
 ('J',172.8,175.25,0,'track',-21.38,-.084)]:
  plant(dst,k,a,b,o,loc,g,p)
 for pars in [('K',32.92,-34.86,.31,'track',.79),('K',41.486,-27.38,.48,'street',1.064),
 ('A',93.856,-25.62,-.327,'toei',1.271,True),('A',105.736,-28.53,.169,'cabin',.916),
 ('M',123.991,-24.03,.216,'metro',1.123,True),('M',135.256,-28.714,-.158,'cabin',1.113),
 ('J',159.12,-36.33,.413,'track',1.02),('J',176.624,-23.53,-.38,'track',1.13)]:
  valve(dst,*pars)
 # Compressor governor, traction contactors, on-board relay just before movement.
 for t,p,g,typ in [(24.634,.43,-32.4,'post'),(40.049,.32,-29.73,'body'),(42.289,.405,-30.,'body'),
    (104.759,-.418,-35.,'catch'),(105.994,-.436,-29.,'body'),(112.77,.73,-37.,'catch'),
    (134.043,-.599,-31.,'catch'),(135.713,-.43,-30.,'body'),(143.486,.466,-32.,'post'),
    (175.433,-.558,-30.2,'catch'),(177.351,-.38,-27.,'body'),(178.613,.16,-33.,'rail')]:
  a=knock(rng.uniform(.917,1.161),.716,.439,typ)
  mix(dst,t,a,db(g),p)
  mix(dst,t+.0233,filt(a,62,2769),db(g-8),-p*.49)
 stem('03_hardware',filt(dst,38,13254))
 with (root/'docs'/'声画复核'/'门机与风阀.csv').open('w',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(['车辆','起始秒','终止秒','器件'])
  w.writerows(sorted(events,key=lambda a:float(a[1])))
if __name__=='__main__':run()

