"""Four door header transducers. Envelope and partial relationships from public in-cabin
listening examples, never an imported recording. Positions in a pair are in seconds.
"""
from acoustics import *
# Upper pitch, lower pitch, pulse spacing, upper note length, lower note hold, release constant.
bells={'K':(634.7,501.1,.936,.277,.285,.089),
       'A':(811.6,607.4,.993,.223,.361,.128),
       'M':(797.1,596.5,.998,.221,.365,.151),
       'J':(812.4,605.8,.995,.217,.398,.129)}
# Relative harmonic SPL in the field includes the ceiling, enclosure and microphone.
# Retain the characteristic strong 5th on the Keikyu, 3rd and sustained fundamental on JR.
ratios={'K':((1.,.053,.566,.162,.527,.026,.082),(.81,.049,.527,.081,1.,.031,.137)),
        'A':((1.,.049,.366,.027,.087), (1.,.054,.203,.033,.089)),
        'M':((1.,.064,.169,.031,.091),(1.,.031,.087,.039,.053)),
        'J':((1.,.025,.471,.018,.066),(1.,.029,.084,.026,.051))}
def pair(k,opening):
 hi,lo,space,h,d,tail=bells[k]
 count=2 if k=='K' else 3
 # A buzzer starts at the electromechanical release. A closing circuit mutes
 # the last hold when both leaves reach the catch. Opening has no such cutoff.
 length=(count-1)*space+h+d+tail*4.6
 dst=np.zeros(nsec(length))
 for i in range(count):
  for gate,(f,duration,strength) in enumerate([(hi,h,.741 if k=='J' else .97),(lo,d,1.)]):
   t=times(duration+tail*4.4)
   q=(f+(.19 if opening else -.12))*(t-.000006*np.exp(-t/.008))
   y=np.zeros_like(t)
   for j,a in enumerate(ratios[k][gate],1):
    y+=a*np.sin(T*j*(q+.00036*np.sin(T*(8.7+i*.117)*t))+.047*j)
   # Short header ringing at the beginning of each electrical edge.
   y+=.067*np.sin(T*(f*3.08)*t)*np.exp(-t/.012)
   e=(1.-np.exp(-t/.0033))*(.716+.284*np.exp(-t/.051))
   e*=np.exp(-np.maximum(t-duration,0)/tail)
   if gate==0:e*=np.exp(-np.maximum(t-duration,0)/.064)
   e*=1.+.022*np.sin(T*98.6*t+.58*i)
   amp=strength*(1.-.061*i)
   start=nsec(i*space+gate*h)
   dst[start:start+len(y)]+=fade(y*e,.001,.023)*amp
 if k!='K' and not opening:
  shut={'J':2.55,'M':2.517,'A':2.611}[k]
  dst=dst[:nsec(shut+.247)]
  dst*=np.exp(-np.maximum(np.arange(len(dst))/R-shut,0)/.049)
 return fade(filt(np.tanh(dst*.932),282,5260),.0005,.036)

