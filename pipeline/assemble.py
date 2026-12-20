"""Build a portable, editable reel from metric source models without rendering."""
import sys,os,time,json,resource,hashlib,gc,importlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from photography import *
def bench():
 return {'rss_GiB':round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024**3,3),'clock':round(time.monotonic()-start,2)}
def setup_screen(sc):
 for screen in bpy.data.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    sp=area.spaces.active
    sp.clip_end=4500;sp.clip_start=.025
    sp.shading.type='SOLID'
    sp.shading.color_type='MATERIAL'
    sp.overlay.show_overlays=False
    sp.region_3d.view_perspective='CAMERA'
    sp.region_3d.view_camera_zoom=12.
    sp.show_gizmo=False
 sc.render.filepath='//output/'+sc['Reel']+'_'
def build(k,reel):
 assert not (root/'scene'/reel/(k+'.blend')).exists()
 wipe();gpu()
 sc=setup(k)
 # Leave Metal to the path tracer. On Apple silicon the GPU, OIDN and
 # compositor share the same physical memory. CPU denoising avoids overlap
 # between the two GPU pools, while retaining high quality and feature passes.
 sc.cycles.denoising_use_gpu=False
 sc.render.compositor_device='CPU'
 sc['Source']='pipeline/assemble.py'
 sc['Edition']=reel
 if k in ('A','M'):
  import underground,fleet
  with group('02　駅・地下鉄'):
   underground.build(k)
  with group('03　電車'):
   fleet.train(k)
 else:
  name={'E':'kuramae','S':'sumidagawa','R':'surugadai','K':'shinagawa'}[k]
  importlib.import_module(name).build()
 if k in ('K','R','S'):
  from instance import link_identical
  link_identical()
 if k in DENSITY:add_scattering(sc,k)
 print('Model',k,bench(),flush=True)
 bpy.context.view_layer.update()
 sc.frame_set(sc.frame_start)
 setup_screen(sc)
 file=root/'scene'/reel/(k+'.blend')
 file.parent.mkdir(parents=True,exist_ok=True)
 # No automatic relinking or external OS paths. Images have been resolved by source path up to this point.
 assert not len(bpy.data.libraries)
 externals=[]
 for image in bpy.data.images:
  if image.source!='FILE':continue
  p=Path(bpy.path.abspath(image.filepath)).resolve()
  assert p.is_file() and p.is_relative_to(root/'assets'),str(p)
  image.filepath='//'+os.path.relpath(p,file.parent)
  externals.append((str(p.relative_to(root)),image.colorspace_settings.name))
 stats={'blender':bpy.app.version_string,'name':sc.name,'reel':k,'edition':reel,'width':WIDTH,'height':HEIGHT,
        'triangles':sum(len(m.loops)-2*len(m.polygons) for m in bpy.data.meshes),
        'meshes':len(bpy.data.meshes),'cameras':len(bpy.data.cameras),'lights':len(bpy.data.lights),
        'collections':len(bpy.data.collections),'objects':len(bpy.data.objects),'materials':len(bpy.data.materials),
        'instances':sum(o.instance_type=='COLLECTION' for o in bpy.data.objects),'animations':len(bpy.data.actions),
        'frames':sum(s.last-s.first+1 for s in shots if s.world==k),'images':len(externals)}
 print('Stats',stats,bench(),flush=True)
 bpy.context.preferences.filepaths.save_version=0
 paths=bpy.ops.wm.save_as_mainfile(filepath=str(file),compress=True,relative_remap=False,check_existing=False)
 assert 'FINISHED' in paths
 stats['bytes']=file.stat().st_size
 stats.update(bench())
 with file.open('rb') as f:stats['sha256']=hashlib.file_digest(f,'sha256').hexdigest()
 print('WRITTEN',stats,flush=True)
 file.with_suffix('.json').write_text(json.dumps({'model':stats,'images':sorted(externals)},ensure_ascii=False,indent=1)+'\n')
if __name__=='__main__':
 start=time.monotonic()
 args=sys.argv[sys.argv.index('--')+1:]
 if not len(args)==2 or args[0] not in LABEL or not args[1].isalnum():raise ValueError('K|S|E|A|M|R directory')
 build(*args)

