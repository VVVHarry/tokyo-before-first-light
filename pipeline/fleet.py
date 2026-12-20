"""Seven working consists. Drivers, materials and visibility are deterministic on reopen."""
from nose import *
from saloon import carriage,leaves,ceiling,throughway,seating,rack
from scoreboard import FPS,shots

# Name, vehicle, direction, first centre, number of cars, pantograph car indices.
SPECS={
 'A':('浅草線・京成高砂','A',1,(-2.05,54,0),8,(1,4,6)),
 'M':('丸ノ内線・池袋','M',1,(-2.05,0,0),6,()),
 'K':('京急本線・品川','K',1,(-1.83,-12,0),4,(1,3)),
 'J':('中央線・東京','J',1,(0,-34,0),10,(1,5,7)),
 'B':('総武線・三鷹','B',-1,(11.64,19.30,0),10,(1,4,8)),
 'G':('御茶ノ水橋梁・池袋','M',-1,(1.86,-45,0),6,()),
 'H':('御茶ノ水橋梁・荻窪','M',1,(-1.86,45,0),6,())}
def vehicle_marks(t,index,car):
 b=Shape(t.name+' 表記 '+str(index+1))
 for f in [-1,1]:
  norm='x' if f>0 else '-x';k=t.code
  yc=-.5*t.slots[-1] if not t.jr else (-4.77 if k=='B' else .0)
  z=1.357 if t.jr else 1.441 if k=='A' else 1.464
  x=f*(seam_x(t,z)+.0027)
  width=.592 if t.jr else .452 if k=='A' else .447
  b.plate((x,yc,z),(width,width*128/728),ink(k+'_num'+str(index),r=.404,alpha=True),norm)
  for y in (t.slots[0]-.859,t.slots[-1]+.859):
   if k in 'JAM':
    b.slab((f*(t.x+.002),y,2.886),(.144,.144),.006,.005,'silver')
    b.plate((f*(t.x+.006),y,2.886),(.138,.138),ink('car%d'%car),norm)
  # Running number inside the vestibule and the maintenance plate under the lower frame.
  if not t.jr:
   y=0.
   b.box((f*(t.x-.258),y+.497,t.floor+1.954),(.011,.219,.058),'satin',.004)
   b.plate((f*(t.x-.2643),y+.497,t.floor+1.954),(.206,.036),ink(k+'_num%d'%index,alpha=True),'-x' if f>0 else 'x')
  b.box((f*(t.x-.006),yc-.37,1.004),(.019,.175,.076),'mild',.003)
  for q in range(4):b.box((f*(t.x+.0048),yc-.398+.015*q,1.016-.0086*q),(.0014,.084-.007*q,.0026),'alu')
  for g in [-1,1]:b.cyl((f*(t.x+.005),yc-.37+g*.077,1.005),.004,.006,'inox','x',7)
 return b
def indication(t,line):
 # A lit repeat lamp above each opening. The lamp extinguishes at interlock.
 if line not in ('A','M','K','J'):return
 s=t.hand
 b=Shape(t.name+' 側灯')
 from optics import pigment
 mat=pigment(line+' 戸閉確認','f91b06',.18,.061,.077,'',4.2)
 for y in t.slots:
  b.slab((s*(t.x+.033),y,3.16),(.119,.034),.003,.013,mat)
  b.slab((s*(t.x-.169),y,t.floor+1.871),(.134,.012),.004,.004,mat)
 o=b.finish()
 a,z={'K':(-2,39.808),'A':(94.89,104.53),'M':(125.019,133.784),'J':(0,175.429)}[line]
 socket=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength']
 for v,w in [(a-.04,0.),(a,5.61),(z,5.61),(z+.04,0.)]:
  socket.default_value=w;socket.keyframe_insert(data_path='default_value',frame=v*24+1)
 linear(mat.node_tree)
def banklight(t,cab,ordinal=0):
 if ordinal:
  # Retain real fixture pitch. The light that reaches a bench and door
  # depends on the divider, its support pole and the nearer overhead rack.
  a=-t.y+(.042 if cab>=0 else 1.84)
  b=t.y-(.042 if cab<=0 else 1.84)
  n=round((b-a)/1.84);pitch=(b-a)/n
  for f in (-1,1):
   for i in range(n):
    y=a+(i+.5)*pitch
    # Adjacent luminaires are replaced in pairs, not pixel sheets.
    bank=(ordinal*53+f*11+i//2*13)%7
    watt=(2.33+.046*bank)*pitch/1.0
    shade=(.985,.957,.915) if bank<=2 else (.951,.967,1.)
    l=light('室内灯 LED '+str(ordinal),(f*.735,y,t.floor+2.071),watt,(.131,pitch-.097),shade,spread=145)
    l.visible_glossy=False;l.visible_transmission=False
  return
 # Continuous paired luminaires of cars seen through the far pane.
 y=t.y-(.969 if cab else .074);center=-.891*cab
 for f in (-1,1):
  for side in (-1,1):
   u=.795 if t.jr else .735
   a=light('室内灯 連結部',(u*f,center+side*y*.5,t.floor+2.071),2.58*y,(.134,y-.116),(.981,.96,.922),spread=146)
   a.visible_glossy=False;a.visible_transmission=False
def lampgroup(t,cab,art,detail,line,ordinal=0):
 with group(t.name+' 本体 '+str(cab)+' '+str(art),False) as c:
  carriage(t,cab,art,ordinal=ordinal);ceiling(t,cab,art,detail)
  if not detail:banklight(t,cab,ordinal)
  throughway(t,cab,art);seating(t,cab,priority=(art%3==1),ordinal=ordinal)
  rack(t,cab,line if detail and line in ('A','M','K','J') else None,ordinal=ordinal)
  shoulders(t,cab)
  for f in [-1,1]:
   if f!=cab:flexible(t,f)
 return c
def train(line):
 name,k,d,base,count,pantos=SPECS[line];t=TYPES[k]
 if line in 'GH':
  from marunouchi_bridge import ORIGIN,RZ
  origin,theta=ORIGIN,RZ
 else:origin,theta=Z,0.
 nframe=drive_frames(line)
 bank={}
 # One rolling assembly per line. Legitimate equipment repeats share geometry.
 with group('編成 '+line+' '+name) as full:
  holder=obj('線路中心 '+name,None,origin,theta)
  truck=rolling(t,line,line=='K')
  with group(name+' 床下・台車',False) as under:
   connect(t,truck);hvac(t,detail=True)
   leaves(t,line if line in 'AMJK' else None,coat=line in 'GH');indication(t,line)
  machinery=[]
  for m in range(2):
   with group(name+' 電装 '+str(m),False) as c:equipment(t,m)
   machinery.append(c)
  if pantos:
   with group(name+' 集電',False) as pa:pantograph(t)
  with group(name+' 全車',False) as tr:
   for j in range(count):
    p=(0,-d*t.length*j,0)
    cab=d if j==0 else -d if j==count-1 else 0
    near=j in {'A':(0,3),'M':(0,),'K':(0,1),'J':(0,1,2)}.get(line,())
    variation=0 if cab or near else j%2
    ordinal=(j+1 if line=='H' else 6-j) if line in 'GH' else 0
    # Both intermediate pairs have the same physical 1-side/2-side seating.
    key=(cab,near,variation)
    if key not in bank:
     art=(j*5+ord(line))%12
     bank[key]=lampgroup(t,cab,art,near,line,ordinal=ordinal)
     if line=='H':
      # Line H is travelling towards Awajicho. Only change the printed inserts.
      for mo in bank[key].objects:reverse_destination(mo)
    inst(name+' 第'+str(j+1)+'車',bank[key],p)
    if cab:
     cm=cab_module(t,j==0)
     if line=='H':
      for mo in cm.objects:reverse_destination(mo)
     inst(name+(' 前' if j==0 else ' 後'),cm,p,0 if cab>0 else pi)
    inst('床下配線',under,p);inst('電装 '+str(j),machinery[j%2],p)
    if j in pantos:inst('集電 '+str(j),pa,(0,p[1]+(-d if j!=count-1 else d)*(5.81 if t.jr else 5.06),0),0 if j!=count-1 else pi)
    number=(count-j-1 if k in 'KA' else j)
    if ordinal:vehicle_marks(t,ordinal-1,ordinal-1).finish(p)
    else:vehicle_marks(t,number,count-j-1 if k in 'AJK' else j).finish(p)
  body=inst('運行 '+line,tr,base,parent=holder)
  sign=-1 if line=='G' else 1
  localkey(body,'location',nframe,lambda sec:base[1]+sign*travel(line,sec),1)
  # Outside the coverage of the location, the other run is not present.
  if line in 'GH':
   for key in ('hide_render','hide_viewport'):
    animate(body,key,[(1,line=='H'),(170*FPS+1,line=='G')],hold=True)
 return body
def reverse_destination(mo):
 if mo.type!='MESH':return
 for sm in mo.material_slots:
  for key in ['cab','destination','next','route']:
   if sm.material.name.startswith('印刷 M_'+key+' '):
    strength=float(sm.material.name.split(' ')[-1].split('.00')[0])
    sm.material=resolve(ink('H_'+key,strength,r=.281))
def place(world_key):
 return {line:train(line) for line in ('JBGH' if world_key=='R' else world_key)}

