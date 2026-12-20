"""Single host, serial hardware limits for preview or final frames on macOS."""
import os,sys,time,subprocess,ctypes,ctypes.util,fcntl,shutil,re,resource,json
from pathlib import Path
from contextlib import contextmanager
root=Path(__file__).resolve().parents[1];cache=root/'work'
class Hold(RuntimeError):pass
def wall():return time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())
def command(*args):
 return subprocess.check_output(args,encoding='utf-8',timeout=10,stderr=subprocess.DEVNULL)
def thermalstate():
 try:
  foundation=ctypes.CDLL('/System/Library/Frameworks/Foundation.framework/Foundation')
  runtime=ctypes.CDLL('/usr/lib/libobjc.A.dylib')
  ptr=ctypes.c_void_p
  cls=runtime.objc_getClass;cls.argtypes=[ctypes.c_char_p];cls.restype=ptr
  sel=runtime.sel_registerName;sel.argtypes=[ctypes.c_char_p];sel.restype=ptr
  send=ctypes.CFUNCTYPE(ptr,ptr,ptr)(('objc_msgSend',runtime))
  number=ctypes.CFUNCTYPE(ctypes.c_long,ptr,ptr)(('objc_msgSend',runtime))
  proc=send(cls(b'NSProcessInfo'),sel(b'processInfo'))
  if not proc:return None
  return number(proc,sel(b'thermalState'))
 except Exception:return None
def vm():
 page=command('/usr/bin/vm_stat')
 p=int(re.search(r'page size of (\d+)',page)[1])
 def read(k):
  m=re.search(k+r':\s*(\d+)',page)
  return round(int(m[1])*p/(1<<20),1) if m else None
 swap=command('/usr/sbin/sysctl','-n','vm.swapusage')
 used=float(re.search(r'used = ([0-9.]+)',swap)[1])
 return {'pressure':int(command('/usr/sbin/sysctl','-n','kern.memorystatus_vm_pressure_level')),
  'free_MB':read('Pages free'),'inactive_MB':read('Pages inactive'),'spec_MB':read('Pages speculative'),
  'compressed_MB':read('Pages occupied by compressor'),'outs_MB':read('Swapouts'),
  'swap_MB':used,'wired_MB':read('Pages wired down')}
def gpu():
 try:
  dump=command('/usr/sbin/ioreg','-r','-d','1','-c','IOAccelerator')
  def read(key):
   s=re.search('"'+key+'"=([0-9]+)',dump)
   return int(s[1]) if s else None
  return {'dev_pct':read('Device Utilization %'),'in_use':read('In use system memory'),'render_pct':read('Renderer Utilization %')}
 except Exception:return {}
def running():
 lines=command('/bin/ps','-A','-o','pid=,%cpu=,comm=')
 busy=[]
 for t in lines.splitlines():
  pid,pct,file=t.split(None,2)
  if int(pid)==os.getpid():continue
  leaf=file.split('/')[-1]
  if leaf in ('Blender','ffmpeg','HandBrakeCLI','HandBrake','Compressor','aerender','Cinema 4D') or float(pct)>249.:
   busy.append((int(pid),leaf,float(pct)))
 return busy
def battery():
 power=command('/usr/bin/pmset','-g','batt')
 match=re.search(r'(\d+)%',power)
 return {'ac':'AC Power' in power,'percent':int(match[1]) if match else None}
def sample():
 t=thermalstate()
 return {'at':wall(),'ts':time.time(),'thermal':t,**vm(),**gpu(),
  'free_GiB':round(shutil.disk_usage(root).free/2**30,4),
  **battery(),
  'busy':running(),'rss_MB':round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/2**20)}
class Guard:
 def __init__(self,path):
  self.path=Path(path);self.frames=[]
 def check(self,tag,remaining=0,byte_limit=0,post=False):
  if (cache/'PAUSE').exists():raise Hold('requested pause')
  x=sample();x['frame']=tag;x['remaining']=remaining
  self.frames.append(x)
  if len(self.frames)>12:self.frames.pop(0)
  with self.path.open('a') as f:f.write(json.dumps(x,separators=(',',':'),ensure_ascii=False)+'\n')
  if not x['ac'] and (x['percent'] is None or x['percent']<=32):raise Hold('low battery')
  if x['thermal'] in (2,3):raise Hold('system temperature serious or critical')
  if x['pressure']>=4:raise Hold('memory pressure critical')
  if x['pressure']>=2 and (len(self.frames)<2 or self.frames[-2]['pressure']>=2):raise Hold('memory pressure warning')
  if x['free_GiB']<6.5+remaining*byte_limit/2**30:raise Hold('insufficient working space')
  conflict=[j for j in x['busy'] if j[1] in ('HandBrakeCLI','aerender') or (j[1] in ('Blender','ffmpeg','HandBrake','Compressor','Cinema 4D') and (j[2]>88. or (len(self.frames)==1 and (x.get('dev_pct') or 0)>80))) or j[2]>330.]
  if conflict:raise Hold('other heavy task active '+str(conflict))
  if len(self.frames)>2:
   prev=self.frames[max(0,len(self.frames)-7)]
   if x['outs_MB'] is not None and prev['outs_MB'] is not None:
    rate=(x['outs_MB']-prev['outs_MB'])/max(.1,x['ts']-prev['ts'])
    if rate>36 or x['swap_MB']-prev['swap_MB']>731.:raise Hold('heavy swap activity')
  if not post and len(self.frames)==1 and x.get('dev_pct',0) and x['dev_pct']>93:raise Hold('accelerator already busy')
  return x
@contextmanager
def exclusive(label):
 p=cache/'queue.lock'
 with p.open('a+') as f:
  try:fcntl.flock(f.fileno(),fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError as e:raise Hold('another process owns the queue') from e
  try:
   f.seek(0);f.truncate()
   f.write(f'{os.getpid()} {wall()} {label}\n');f.flush()
   yield
  finally:
   f.seek(0);f.truncate()
   fcntl.flock(f.fileno(),fcntl.LOCK_UN)
if __name__=='__main__':
 with exclusive('preflight'):
  print(Guard(cache/'host.jsonl').check('preflight'))

