"""Fingerprints for a single frozen edit. This module neither renders nor claims a review."""
import hashlib,os,sys,json,shutil,re
from pathlib import Path
from scoreboard import shots,FPS,TOTAL,shot_at
from welfare import wall
root=Path(__file__).resolve().parents[1]
gate=root/'review/gate/ledger.json'
binpath=root/'work/bin/print'
binary=Path('/Applications/Blender.app/Contents/MacOS/Blender')
colors=binary.parents[1]/'Resources/5.3/datafiles/colormanagement'
frames=(40,2828,4518)
def load(path):return json.loads(Path(path).read_text())
def digest(file):
 h=hashlib.sha256()
 with Path(file).open('rb') as f:
  while data:=f.read(1<<21):h.update(data)
 return h.hexdigest()
def current():
 data=load(gate)
 return data['stage'],data['rounds'][-1] if data['rounds'] else {}
def save_atomic(path,data):
 path=Path(path);temp=path.with_suffix(path.suffix+'.tmp')
 with temp.open('w') as f:
  f.write(json.dumps(data,indent=1,sort_keys=True,ensure_ascii=False)+'\n')
  f.flush();os.fsync(f.fileno())
 os.replace(temp,path)
def audit_dir(edition):
 if not re.fullmatch('v(?:0[1-9]|[1-9][0-9]+)',edition):raise ValueError('invalid version')
 return root/'review'/edition
def manifest(edition):return audit_dir(edition)/'source.json'
def relative(p):return str(p.relative_to(root))
def summary(edition):
 edition_root=root/'scene'/edition
 spectra=[edition_root/(k+'.blend') for k in sorted({s.world for s in shots})]
 records={file.stem:load(file.with_suffix('.json')) for file in spectra}
 images=sorted({root/name for item in records.values() for name,cs in item['images']})
 for file in spectra:
  assert digest(file)==records[file.stem]['model']['sha256'],file.name
 for k,meta in records.items():
  assert meta['model']['edition']==edition
  audit=load(root/'work'/('audit.'+edition+'.'+k+'.json'))
  assert len(audit['checks'])==3*sum(s.world==k for s in shots)
  assert not audit['near']
 # Only inputs to image generation, editorial timing and sound matter for the render.
 # Keep a copy of generators for the exact edition. No installation path is part of the publishable manifest.
 src=audit_dir(edition)/'build'
 src.mkdir(parents=True,exist_ok=False)
 for file in sorted((root/'pipeline').iterdir()):
  if file.suffix in ('.py','.cpp'):shutil.copy2(file,src/file.name)
 deps=spectra+images+sorted(edition_root.glob('*.json'))+list(src.iterdir())+[
  root/'audio/cinema/mix/始発以前.wav',root/'work/animatic/lock.txt',root/'docs/镜头表.csv',
  binpath]
 if digest(root/'pipeline/scoreboard.py')!=digest(root/'src/scoreboard.py'):raise ValueError('locked cut changed')
 ocio={str(file.relative_to(colors)):digest(file) for file in colors.rglob('*') if file.is_file()}
 return {'edition':edition,'createdUTC':wall(),'application':'Blender 5.3.1 Cycles Metal','blender':digest(binary),
  'color':ocio,'delivery':'sRGB AgX display scan / BT.709 transfer + matrix / scope active',
  'fps':FPS,'total':TOTAL,'gate':[records['K']['model']['width'],records['K']['model']['height']],
  'program':[[s.first,s.last,s.id] for s in shots],
  'proofs':{str(f):relative(audit_dir(edition)/f'f{f:05}.png') for f in frames},
  'files':{relative(p):digest(p) for p in sorted(set(deps))}}
def verify(edition,source=True):
 requested=manifest(edition);info=load(requested)
 assert info['edition']==edition
 assert digest(binary)==info['blender']
 for name,h in info['color'].items():
  if digest(colors/name)!=h:raise RuntimeError('OCIO mismatch '+name)
 for name,h in info['files'].items():
  if digest(root/name)!=h:raise RuntimeError('changed dependency '+name)
 if source:
  for p in (audit_dir(edition)/'build').iterdir():
   if p.suffix not in ('.py','.cpp'):continue
   assert digest(root/'pipeline'/p.name)==info['files'][relative(p)],p.name
  stage,entry=current()
  assert str(requested) in entry['sources'] and entry['sources'][str(requested)]==digest(requested)
  for name,key in entry['sources'].items():
   if digest(name)!=key:raise RuntimeError('ledger source mismatch')
  assert set(entry['stills'])=={str(root/name) for name in info['proofs'].values()}
 return info
def plans(edition):
 entry=load(manifest(edition));src=[manifest(edition)]+sorted((root/'scene'/edition).glob('*.blend'))
 return list(map(str,src)),[str(root/m) for m in entry['proofs'].values()]
if __name__=='__main__':
 task,edition=sys.argv[1:3]
 if task=='freeze':
  path=manifest(edition);assert not path.exists()
  stage,_=current();assert stage in ('ready','revise')
  assert len(load(gate)['rounds'])+1==int(edition[1:])
  info=summary(edition)
  save_atomic(path,info)
  verify(edition,False)
  print(digest(path),len(info['files']),'frozen files;',len(info['color']),'color-managed files.')
 elif task=='check':
  print('Verified',verify(edition)['edition'])
 elif task=='reserve':
  import subprocess
  verify(edition,False)
  sources,files=plans(edition)
  script=Path(sys.argv[3])
  subprocess.run([sys.executable,script,'status',gate.parent],check=True)
  subprocess.run([sys.executable,script,'reserve',gate.parent,'--source',*sources,'--stills',*files,'--change',sys.argv[4]],check=True)
 else:raise ValueError('freeze|check|reserve')

