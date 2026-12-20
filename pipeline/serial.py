"""Queue entry point. Read the ledger, commit every file and check the host.
No lease is obtained here. The one-time release step is kept separate.
"""
from negative import *
from welfare import Guard,Hold,exclusive,cache
import subprocess,time
def scanned(folder,ident,n,dimensions,proof=None):
 hdr=folder/f'f{n:05}.json';img=folder/f'f{n:05}.png'
 if not hdr.exists() and not img.exists() and (not proof or not proof.exists()):return False
 if not hdr.exists() or not img.exists():raise Hold('orphaned commit '+str(n))
 d=load(hdr)
 if d['n']!=n or d['fingerprint']!=ident or d['gate']!=dimensions:
  raise Hold(f'{n}: fingerprint or order changed')
 if d['type']!='AgX/sRGB RGB16' or d['sha256']!=digest(img):raise Hold('damaged scan '+str(n))
 if proof and (not proof.exists() or digest(proof)!=d['proof']):raise Hold('damaged proof '+str(n))
 return True
def worker(stage,task):
 path=stage/('task.'+task['world']+'.json')
 save_atomic(path,task)
 label=task['world']+'.'+str(task['frames'][0])
 log=stage/(label+'.log')
 cmd=[str(binary),'-b','--factory-startup','-t','6','--disable-autoexec',
   str(root/'scene'/task['edition']/(task['world']+'.blend')),
   '--python-exit-code','1','-P',str(root/'pipeline/render_worker.py'),'--',str(path)]
 print(wall(),'Start',label,'to',task['frames'][-1],flush=True)
 with open(log,'ab',buffering=0) as out:
  proc=subprocess.Popen(cmd,stdout=out,stderr=subprocess.STDOUT,env=dict(os.environ,PYTHONUNBUFFERED='1'))
  try:ret=proc.wait()
  except KeyboardInterrupt:
   (cache/'PAUSE').touch()
   proc.wait()
   raise
 if ret:
  print(log.read_text(errors='replace')[-1821:])
  raise Hold('interrupted worker '+label+' exit '+str(ret))
 print(wall(),'Closed',label,flush=True)
def run(version,mode):
 info=verify(version)
 stage,entry=current()
 ident=digest(manifest(version));size=info['gate']
 if mode=='proof':
  assert stage=='reserved'
  dest=audit_dir(version)
  targets=sorted(int(n) for n in info['proofs'])
  group=1
 elif mode=='master':
  assert stage=='claimed' and entry['verdict']=='PASS'
  dest=cache/'exposure'/version;dest.mkdir(exist_ok=True,parents=True)
  lock=dest/'job.json'
  if not lock.exists():
   assert not (dest/'scans').exists()
   save_atomic(lock,{'start':wall(),'fingerprint':ident,'claim':load(gate)['claimed'],'frames':TOTAL,'gate':size})
  assert load(lock)['fingerprint']==ident and load(lock)['claim']==load(gate)['claimed']
  targets=range(1,TOTAL+1);group=192
 else:raise ValueError('command')
 guard=Guard(dest/'supervisor.jsonl')
 pending=[]
 def check(n):
  proof=root/info['proofs'][str(n)] if mode=='proof' else None
  return scanned(dest/'scans',ident,n,size,proof)
 for frame in targets:
  if not check(frame):pending.append(frame)
 left=len(pending)
 print(mode,version,'pending',left,'of',len(targets),ident,flush=True)
 i=0
 while i<left:
  guard.check('queue.'+str(pending[i]),left-i,int(size[0]*size[1]*6.14)+65536)
  n=pending[i];key=shot_at((n-1)/FPS).world
  # Unload and release the shared memory between batches. The river
  # assembly has the highest resident footprint of the six locations.
  size_limit=min(group,{'R':16,'S':40,'K':48}.get(key,72))
  j=i+1
  while j<left and j<i+size_limit and pending[j]==pending[j-1]+1 and shot_at((pending[j]-1)/FPS).world==key:j+=1
  block=pending[i:j]
  job={'mode':mode,'world':key,'frames':block,'fingerprint':ident,'edition':version,'remaining':left-i}
  if mode=='master':job['claimed']=load(gate)['claimed']
  worker(dest,job)
  for f in block:
   if not check(f):raise Hold('not committed '+str(f))
  i=j
 print('Complete',mode,version,len(targets),wall(),flush=True)
if __name__=='__main__':
 mode,version=sys.argv[1:3]
 with exclusive(mode+' '+version):
  run(version,mode)

