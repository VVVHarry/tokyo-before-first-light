"""Generate two spatially periodic short wave spectra. Height in physical units is set in river.py.
The inverse FFT is only used to make normal-detail data. No illumination, colour or images are baked.
"""
from pathlib import Path
from PIL import Image
import numpy as np
def create(name,n,width,peak,direction,arc,bandwidth,seed):
 rng=np.random.default_rng(seed)
 f=np.fft.fftfreq(n,width/n)
 y,x=np.meshgrid(-f,f,indexing='ij')
 k=np.maximum(.00001,np.hypot(x,y))
 cosphi=np.abs(x*np.cos(direction)+y*np.sin(direction))/k
 decay=np.exp(-.5*(np.arccos(np.minimum(1.,cosphi))/arc)**2)
 power=np.exp(-.5*(np.log(k*peak)/bandwidth)**2)*decay/k**2
 power[0,0]=0.
 phases=np.fft.fft2(rng.normal(size=(n,n)))
 phi=np.fft.ifft2(np.sqrt(power)*phases).real
 phi/=phi.std()
 print(name,n,'x',n, 'seamless period',width,'slope rms per mm',np.round([q.std()*.001*n/width for q in np.gradient(phi)],4).tolist())
 phi=np.clip(.5+phi/8.7,0,1)
 path=Path(__file__).resolve().parents[1]/'assets'/'set'
 Image.fromarray(np.round(phi*65535.).astype('uint16')).save(path/f'{name}.png')
if __name__=='__main__':
 create('sasame',1536,13.471,.186,-1.137,.39,.337,4268)
 create('shigure',1280,7.286,.097,-.419,.477,.42,8524)
 create('uneri',1536,31.671,.704,-1.046,.314,.378,6582)
 create('kaeshi',1024,18.37,.385,.814,.518,.412,4884)

