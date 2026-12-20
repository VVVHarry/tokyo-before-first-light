"""Capillary-gravity impulse on a shallow 4.98 mm film. Hankel superposition
with k-dependent absorption. Cache stores radial displacement relative to still water.
The localized rebound and the droplets leaving its rim are animated separately.
"""
from pathlib import Path
import numpy as np
from scipy.special import j0
dest=Path(__file__).resolve().parents[1]/'assets/set'
def cache():
 # Near the impact, resolution follows the narrow crown. Beyond the edge of the
 # depression a buried closing ring seals the hull.
 r=np.r_[np.linspace(.00004,.021,27),np.linspace(.022,.132,89),np.linspace(.1335,.3015,85),np.linspace(.304,.449,39),.52]
 t=np.r_[np.linspace(.0,.11,16),np.arange(.12,.593,1/79),np.arange(.605,1.37,1/58),np.arange(1.377,2.31,.0309),2.349]
 k=np.arange(1.,2451.,1.2)
 d=.00498;g=9.80665;rho=998.;gamma=.072
 w=np.sqrt((g*k+gamma/rho*k*k*k)*np.tanh(k*d))
 # Axisymmetric velocity from a negative Gaussian moment with zero area.
 front=np.exp(-.5*(k*.00479)**2)*k**3
 front*=1.531/np.sum(front)
 wt=w[:,None]*t[None,:]
 modes=-(front/w)[:,None]*np.sin(wt)*np.exp(-(.439+3.42e-6*k*k+.00067*k)[:,None]*t)
 surf=(j0(r[:,None]*k)@modes).T
 # Separate early cavity and crown. It cannot cut through the gravel bed.
 x=r[None,:];time=t[:,None]
 rim=np.exp(-((x-.00429-time*.289)/(.00149+.047*time))**2)*np.exp(-((time-.013)/.014)**2)
 splash=np.exp(-(x/(.0023+time*.017))**2)*np.exp(-((time-.055)/.014)**2)
 wet=1.-np.exp(-time/.0045)
 shape=surf*(.092+.908*(1-np.exp(-time/.051)))
 shape=shape/np.sqrt(1.+(shape/.0036)**2)
 shape+=wet*(rim*.00578+splash*.0121)
 # The darker aggregate, verges and the meniscus drain energy from the front as it exits.
 shape*=np.clip((2.349-time)/.44,0,1)*np.clip((.34-x)/.11,0,1)
 np.savez(dest/'ripples.npz',r=r,t=t,shape=shape)
 print('Saved',len(t),'times',len(r),'radial knots')
 for target in [.008,.017,.033,.055,.075,.1,.16,.25,.4,.7,1.,1.3,1.7,2.]:
  j=np.argmin(abs(t-target));h=shape[j]
  q=np.abs(h)>.000015
  print('t %.4f lowest %.3f mm highest %.3f mm leading radius %.3f m'%(t[j],1000*min(h),1000*max(h),max(r[q],default=0)))
if __name__=='__main__':cache()
