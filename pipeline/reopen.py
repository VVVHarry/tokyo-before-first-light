"""Read-only audit from a new Blender process with the containing directory moved.
Does not rely on source paths saved in the file or set a missing image search directory."""
import os,sys,json,collections,hashlib,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from photography import *
from bpy_extras.object_utils import world_to_camera_view
def optical_hit(sc,dg,origin,ray):
 layers=[];start=V(origin)
 for _ in range(10):
  ok,p,n,i,o,mx=sc.ray_cast(dg,start,ray,distance=4200.)
  if not ok:break
  mat=o.data.materials[o.data.polygons[i].material_index].name
  layers.append([mat,round((p-origin).length,4),round(n.dot(ray),4),o.name])
  if mat not in ('window','pane','marine','lensglass','storeglass','towerclear','側窓・外層皮膜','側窓・合わせ硝子','smoke','guardglass','droplet'):break
  start=p+ray*.0001
 return layers
file=Path(bpy.data.filepath)
meta=json.loads(file.with_suffix('.json').read_text())
newroot=file.parents[2]
with file.open('rb') as fh:assert meta['model']['sha256']==hashlib.file_digest(fh,'sha256').hexdigest()
sc=world();k=sc['Reel']
assert k==file.stem
assets=[];sizes=0;changes=[]
for i in bpy.data.images:
 if i.source!='FILE':continue
 assert i.filepath.startswith('//'),i.filepath
 path=Path(bpy.path.abspath(i.filepath)).resolve()
 assert path.is_file() and path.is_relative_to(newroot/'assets'),str(path)
 assert i.filepath=='//'+os.path.relpath(path,file.parent)
 assets.append([str(path.relative_to(newroot)),i.colorspace_settings.name])
 sizes+=path.stat().st_size
assert sorted(assets)==meta['images'],(len(assets),len(meta['images']))
assert sc.render.engine=='CYCLES' and sc.view_settings.view_transform=='AgX'
assert sc.view_settings.use_white_balance and sc.display_settings.display_device=='sRGB'
assert sc.unit_settings.scale_length==1 and sc.unit_settings.system=='METRIC'
assert sc.render.fps==24 and sc.render.fps_base==1
assert sc.render.use_motion_blur and sc.render.motion_blur_position=='CENTER'
assert sc.render.use_compositing and len(sc.compositor_effects)==1
assert list(sc.compositor_effects)[0].node_group is not None
assert not len(bpy.data.libraries) and not any(x.library for x in bpy.data.objects)
assert not any(x.type=='FONT' for x in bpy.data.objects)
print('Assets',k,len(assets),sizes,collections.Counter(i[1] for i in assets),flush=True)
print('Scene',sc.name,sc.render.resolution_x,sc.render.resolution_y,sc.cycles.samples,sc.cycles.device,sc.view_settings.look,flush=True)
checks=[];risk=[]
for s in shots:
 if s.world!=k:continue
 for f in [s.first,(s.first+s.last)//2,s.last]:
  sc.frame_set(f)
  dg=bpy.context.evaluated_depsgraph_get()
  cam=sc.camera;lens=cam.data
  assert cam.name.startswith(s.id),(f,cam.name)
  assert abs(sc.render.motion_blur_shutter-s.aperture)<1e-5
  assert abs(sc.view_settings.exposure-STOPS[s.index-1])<1e-5
  assert lens.dof.use_dof and lens.sensor_fit=='HORIZONTAL'
  assert lens.sensor_width==APERTURE and abs(lens.dof.aperture_fstop-s.stop)<1e-4
  p,a,mm,fd,stop=s.value((f-1)/FPS)
  assert abs(lens.lens-mm)<1e-4
  c=world_to_camera_view(sc,cam,V(a))
  assert max((V(p)-cam.location).length,abs(lens.dof.focus_distance-fd),abs(c.x-.5),abs(c.y-.5))<.0002
  record={'shot':s.id,'frame':f,'focus':round(fd,4),'focal':mm,'stop':stop,'shutter':s.aperture,'ev':STOPS[s.index-1],'rays':[]}
  # Nine points are only numeric sightline checks, never a light/preview pass.
  for u,v in [(0.,0.),(-.402,0.),(.402,0.),(0.,-.392),(0.,.392),(-.461,-.413),(.461,-.413),(-.461,.414),(.461,.414)]:
   ray=(cam.matrix_world.to_quaternion()@V((u*APERTURE,v*APERTURE/AR,-mm))).normalized()
   layers=optical_hit(sc,dg,cam.location,ray)
   record['rays'].append(layers)
   if layers and layers[0][1]<.26:risk.append((f,u,v,layers[0]))
  checks.append(record)
  if f==(s.first+s.last)//2:
   print(' SIGHT',s.id,f,[tuple(z[0][:2]) if z else None for z in record['rays'][:5]],flush=True)
res={'key':k,'images':len(assets),'bytes':sizes,'checks':checks,'near':risk}
Path(sys.argv[-1]).write_text(json.dumps(res,ensure_ascii=False,indent=1)+'\n')
print('OPENED',k,len(checks),'CLOSE',len(risk),risk[:2],flush=True)

