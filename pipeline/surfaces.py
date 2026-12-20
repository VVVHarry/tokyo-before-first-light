"""Collect CC0 survey data for urban materials; keep local copies and verification."""
from pathlib import Path
import requests,json,hashlib,time,sys
root=Path(__file__).resolve().parents[1]; bases=root/'assets/pbr';cache=root/'work/ref'
s=requests.Session()
s.headers['User-Agent']='BeforeFirstLight/1.0 (personal Blender project; CC0 texture download)'
def read(u,p,md=None):
 if p.exists() and (md is None or hashlib.md5(p.read_bytes()).hexdigest()==md):return p.read_bytes()
 resp=s.get(u,timeout=50);resp.raise_for_status()
 data=resp.content
 if md:assert hashlib.md5(data).hexdigest()==md
 p.write_bytes(data);time.sleep(.45)
 return data
def collect(name,res='2k',maps=('Diffuse','Rough','nor_gl','Displacement')):
 d=json.loads(read('https://api.polyhaven.com/files/'+name,cache/(name+'.json')))
 table={}
 for m in maps:
  if m not in d:print('skip',m,list(d.keys())[:12]); continue
  files=d[m][res]; key='jpg' if 'jpg' in files else ('hdr' if 'hdr' in files else 'png')
  rec=files[key]; path=bases/(name+'_'+m+'.'+key)
  read(rec['url'],path,rec['md5'])
  table[path.name]=rec
 print(name, res, list(table),flush=True)
 (bases/(name+'.json')).write_text(json.dumps(dict(link='https://polyhaven.com/a/'+name,license='CC0',entries=table),indent=2))
if __name__=='__main__':
 for arg in sys.argv[1:]:
  try:
   if arg[0]=='@':collect(arg[1:],'4k',('hdri',))
   else:collect(*arg.split(':'))
  except Exception as exc:print(arg,exc,flush=True)
