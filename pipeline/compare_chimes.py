"""Reference consists of magnitude statistics from public playback only.
Measures onset correspondence and spectral envelopes, not perceptual equivalence.
"""
from departures import *
from scipy.ndimage import gaussian_filter1d
import json
def features(w,f):
 bins=[75,155,245,360,460,550,680,800,930,1100,1370,1830,2380,3200,4600,6400]
 y=w**2
 p=np.stack([y[(f>=a)&(f<b)].sum(axis=0) for a,b in zip(bins,bins[1:])])
 # Suppress dB-floor and normalize both independently
 db=10*np.log10(1e-10+p.sum(axis=0))
 g=10*np.log10((p.sum(axis=1)+1e-10)/(p.sum()+1e-9))
 a=np.maximum(w[:,4:]-w[:,:-4],0).sum(axis=0)
 pk=gaussian_filter1d(a,1.23)
 ps=signal.find_peaks(pk,distance=7,prominence=.067*pk.max())[0]+2
 return (db-db.max(),g,p,ps)
def compare(tag,name,a,b,notes):
 d=np.load(root/f'work/study/spect_{tag}.npz');start=round((a-float(d['src']))*100);count=round((b-a)*100)
 m=d['mag'][:,start:start+count].astype(float);f=d['f']
 y1,g1,p1,ps1=features(10**(m/20),f)
 sr,s=wavfile.read(dest/(name+'.wav'))
 s=s.astype(float);s/=abs(s).max()
 f,t,w=signal.stft(signal.resample_poly(s,1,2),24000,nperseg=2048,noverlap=1808,nfft=8192)
 y2,g2,p2,ps2=features(abs(w[:len(m),:count]),f[:len(m)])
 event=sorted(set(round(n.t,2) for n in notes if n.ch!=1))
 report={'label':name,'ref_start_s':a,'duration_s':round(b-a,3),'n_attacks':len(event),
 'normalized_band_diff_dB':np.round(g2-g1,2).tolist(),
 'mean_absolute_band_dB':round(float(np.mean(abs(g2-g1))),3),
 'tail_last_750ms_mean_dB':round(float(np.mean(y2[-75:]-y1[-75:])),3),
 'rms_envelope_corr':float(np.corrcoef(y1,y2)[0,1]),
 'spectral_cosine':round(float(np.mean((np.sqrt(p1*p2)).sum(axis=0)/(np.sqrt(p1.sum(axis=0)*p2.sum(axis=0))+1e-12))),3),
 'onset_residual_ms':[round((e-ps1[np.argmin(abs(ps1-e*100))]*.01)*1000) if e>0 else 0 for e in event]}
 print(report)
 return report
if __name__=='__main__':
 data=[compare('JR',jr,48.95,57.7,list(jc03())),compare('M20',metro,698.38,704.05,list(m20()))]
 (root/'docs'/'旋律对照.json').write_text(json.dumps(data,indent=2,ensure_ascii=False))
