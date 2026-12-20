"""One Blender process, one world, sequentially committed scans. No animation previews.
The outer supervisor owns the fcntl queue. A task plan is not a permit to render:
the ledger, frozen file, cut list and working path are checked again here.
"""
import sys,os,time,json,subprocess,pathlib,math,resource,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import bpy
from photography import gpu,WIDTH,HEIGHT,STOPS,AR,APERTURE
from negative import *
from welfare import Guard,Hold
def confirm(k,frame):
 s=shot_at((frame-1)/FPS);sc=bpy.context.scene
 assert s.world==k and s.first<=frame<=s.last
 assert sc['Reel']==k and sc.render.engine=='CYCLES' and sc.cycles.device=='GPU'
 assert sc.camera.name.startswith(s.id) and sc.frame_current==frame
 assert abs(sc.render.motion_blur_shutter-s.aperture)<.0001 and sc.render.use_motion_blur
 assert sc.view_settings.view_transform=='AgX' and sc.display_settings.display_device=='sRGB'
 assert abs(sc.view_settings.exposure-STOPS[s.index-1])<.0002
 assert sc.render.resolution_x==WIDTH and sc.render.resolution_y==HEIGHT
 assert sc.render.image_settings.color_depth=='16' and sc.render.image_settings.color_mode=='RGB'
 return s
def flush(file):
 with open(file,'rb') as f:os.fsync(f.fileno())
def execute():
 t0=time.monotonic()
 task=load(sys.argv[-1]);version=task['edition'];k=task['world'];mode=task['mode']
 if Path(root/'work/queue.lock').read_text().split()[0]!=str(os.getppid()):raise Hold('no queue owner')
 path=Path(bpy.data.filepath)
 assert path==root/'scene'/version/(k+'.blend')
 ident=digest(manifest(version))
 state,entry=current()
 assert task['fingerprint']==ident==entry['sources'][str(manifest(version))]
 assert digest(path)==entry['sources'][str(path)]
 info=load(manifest(version))
 assert info['gate']==[WIDTH,HEIGHT] and info['total']==TOTAL
 opts=task['frames'];assert len(set(opts))==len(opts)
 if mode=='proof':
  assert state=='reserved' and all(str(f) in info['proofs'] for f in opts)
  proof=True
  run=audit_dir(version)
 elif mode=='master':
  assert state=='claimed' and entry['verdict']=='PASS'
  assert task['claimed']==load(gate)['claimed']
  proof=False
  run=root/'work'/'exposure'/version
  assert load(run/'job.json')['fingerprint']==ident
 else:raise RuntimeError('unauthorized')
 gpu()
 sc=bpy.context.scene
 assert bpy.app.version_string==info['application'].split()[1]
 assert sc['Edition']==version
 native_samples=int(sc.cycles.samples)
 if proof and task.get('samples',0):
  assert task['samples']<=native_samples
  sc.cycles.samples=task['samples']
 sc.render.use_persistent_data=True
 sc.render.threads_mode='FIXED';sc.render.threads=6
 sc.render.image_settings.file_format='PNG'
 sc.render.use_file_extension=True
 guard=Guard(run/'sensors.jsonl')
 scans=run/'scans'
 scans.mkdir(exist_ok=True,parents=True)
 expected=math.ceil(WIDTH*HEIGHT*6.14)+65536
 print('DEVICE READY',wall(),time.monotonic()-t0,'frame count',len(opts),flush=True)
 for j,frame in enumerate(opts):
  tick=time.monotonic()
  token=f'f{frame:05}'
  source=scans/(token+'.png')
  output=root/info['proofs'][str(frame)] if proof else source
  if proof:assert str(output) in entry['stills']
  metadata=scans/(token+'.json')
  work=scans/(token+'.writing.png')
  draft=run/(token+'.tmp.png')
  if any(p.exists() for p in (source,metadata,output,work,draft)):
   raise Hold('no overwrite: '+token)
  ns=task.get('remaining',len(opts))-j
  before=guard.check(frame,ns,expected)
  sc.frame_set(frame);shot=confirm(k,frame)
  sc.render.filepath=str(work)
  print('EXPOSE',wall(),mode,version,frame,shot.id,sc.cycles.samples,flush=True)
  res=bpy.ops.render.render(write_still=True,use_viewport=False)
  if 'FINISHED' not in res or not work.is_file():raise RuntimeError('render did not commit a scan')
  dur=time.monotonic()-tick
  cmd=[str(binpath),'check',str(WIDTH),str(HEIGHT),str(work)]
  subprocess.run(cmd,check=True,timeout=40)
  flush(work)
  data={'n':frame,'k':k,'id':shot.id,'edition':version,'fingerprint':ident,
   'blender':bpy.app.version_string,'type':'AgX/sRGB RGB16','samples':int(sc.cycles.samples),
   'gate':info['gate'],'lens':shot.lens,'shutter':shot.aperture,'time':wall(),
   'cycles_s':round(dur,4),'sha256':digest(work),'bytes':work.stat().st_size}
  # One negative, one display copy with the approved matte. No second render.
  if proof:
   canvas=720 if WIDTH==1280 else 1080
   assert (WIDTH,canvas) in [(1280,720),(1920,1080)]
   subprocess.run([str(binpath),'proof',str(WIDTH),str(HEIGHT),str(work),str(frame),str(shot.lens),str(draft),str(canvas)],check=True,timeout=45)
   data['proof']=digest(draft)
   flush(draft)
  data['wall_s']=round(time.monotonic()-tick,4)
  data['maxRSS_MB']=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/2**20)
  if proof:os.replace(draft,output)
  os.replace(work,source);save_atomic(metadata,data)
  print('COMMIT',json.dumps(data,ensure_ascii=False),flush=True)
  if proof or j==len(opts)-1:guard.check('out-'+token,max(0,ns-1),expected,True)
 print('SEALED',k,len(opts),round(time.monotonic()-t0,3),flush=True)
if __name__=='__main__':execute()

