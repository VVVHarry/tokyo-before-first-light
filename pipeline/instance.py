"""Share identical static mesh data without touching transforms or materials.
All inputs from Shape are built by from_pydata. Unsupported attributes or
animated vertex data always opt out. Screen-facing ink has its own UV.
"""
import bpy,hashlib,numpy as np
from collections import Counter
def eachmesh():
 for m in list(bpy.data.meshes):
  if m.library or m.shape_keys or m.animation_data or m.has_custom_normals or m.color_attributes:continue
  if len(m.vertices)<24:continue
  if m.keys() or len(m.uv_layers)>1:continue
  if set(m.attributes.keys())-{'position','.edge_verts','.corner_vert','.corner_edge','sharp_face','sharp_edge','material_index','.select_vert','.select_edge','.select_poly','版下'}:continue
  yield m
def sig(m):
 h=hashlib.sha256()
 def attr(seq,field,n,dtype):
  a=np.empty(len(seq)*n,dtype=dtype)
  seq.foreach_get(field,a);h.update(a.tobytes())
 attr(m.vertices,'co',3,'f4')
 attr(m.edges,'vertices',2,'i4')
 attr(m.edges,'use_edge_sharp',1,'?')
 attr(m.loops,'vertex_index',1,'i4')
 attr(m.polygons,'loop_total',1,'i4')
 attr(m.polygons,'use_smooth',1,'?')
 attr(m.polygons,'material_index',1,'i4')
 for u in m.uv_layers:attr(u.data,'uv',2,'f4')
 return h.digest()
def header(m):
 return (len(m.vertices),len(m.edges),len(m.loops),len(m.polygons),tuple(m.materials),tuple(m.uv_layers.keys()))
def link_identical():
 groups=Counter(header(m) for m in eachmesh())
 cache={};n=0;tri=0
 for m in eachmesh():
  key=header(m)
  if groups[key]<2:continue
  label=key+(sig(m),)
  if label not in cache:
   cache[label]=m
   continue
  base=cache[label]
  m.user_remap(base)
  if m.users!=0:raise ValueError('unexpected extra users '+m.name)
  n+=1;tri+=len(m.loops)-2*len(m.polygons)
  bpy.data.meshes.remove(m)
 print('Additional instances',n,'triangles shared',tri,flush=True)
