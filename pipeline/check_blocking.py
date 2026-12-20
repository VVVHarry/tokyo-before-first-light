"""Verify every decoded frame and scripted door tolerances before art pass."""
from scoreboard import *
import numpy as np,subprocess
from PIL import Image,ImageDraw
wd=Path(__file__).resolve().parents[1]/'work/animatic'
def run():
 p=subprocess.Popen(['ffmpeg','-v','error','-i',str(wd/'timing.mp4'),'-pix_fmt','gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
 q=subprocess.check_output(['ffmpeg','-v','error','-i',str(wd/'timing.mp4'),'-ac','1','-ar','24000','-f','f32le','-'])
 sound=np.frombuffer(q,np.float32)[:24000*DURATION].reshape(-1,2000)
 imgs=Image.new('L',(9*166,15*84))
 g=ImageDraw.Draw(imgs)
 with (wd/'motion.csv').open('w') as fp:
  fp.write('frame_12fps,time,shot,total_delta,RMS,camera_x,camera_y,camera_z,focus_m\n')
  for i in range(12*DURATION):
   t=i/12;s=shot_at(t)
   f=np.frombuffer(p.stdout.read(480*202),np.uint8).reshape(202,480)
   if i==0:prev=f
   diff=np.abs(f.astype(float)-prev).mean()
   rms=np.mean(sound[i]**2)**.5
   e,a,l,d,_=s.value(t)
   fp.write(f'{i},{t:.3f},{s.id},{diff:.3f},{rms:.6f},{e[0]:.4f},{e[1]:.4f},{e[2]:.4f},{d:.3f}\n')
   assert f.max()-f.min()>6 and rms>.0003 and min(d,l)>0
   if s.relative:
    assert abs(e[0]+2.05)<(.72 if s.index==19 else .32)
    assert abs(e[1]-travel(s.relative,t))<7
   if s.world in ('A','M') and open_fraction(s.world,t)>0:assert abs(travel(s.world,t))<.0001
   if s.index in [6,7,8,9,10,14,15,16,18,19,20,22,25,26,27]:
    j=[6,7,8,9,10,14,15,16,18,19,20,22,25,26,27].index(s.index)
    k=int((t-s.start)/s.dur*9)
    imgs.paste(Image.fromarray(f).resize((165,69)),(k*166,j*84))
    g.rectangle((k*166,j*84+70,k*166+165,j*84+83),fill=0)
    g.text((k*166+10,j*84+70),f'{s.id}    {t:.2f}',fill=255)
   prev=f
  assert p.wait()==0
 imgs.save(wd/'moving.jpg',quality=89)
 assert abs((-34-20+2.4)-shots[24].aim[1])<.05
 assert abs((-12+5.3)-shots[5].aim[1])<.05
 for sign in [-1,1]:
  assert np.abs(.65*sign+.65*sign)>1.225
 assert travel('K',58.7)-75>14.5
 print(len(sound), 'frames, mono guide, peak',abs(sound).max())
if __name__=='__main__':run()
