"""Where a specific event leaves traces. All shader sampling in local metres.
The polished walkway ends before the kick plate, damp and dry faces have separate responses.
"""
from optics import *
palette.update({
 '桜パネル':('d4c9c9',.236,.035,.119,'ceramic'),
 '桜タイル':('c3b3b4',.284,.033,.13,'ceramic'),
 '白目地':('b4ada4',.66,.004,0.,'stone'),
 '象牙鋼板':('d5cdc1',.281,.153,.167,'enamel'),
 '白鋼板':('d8d8d5',.299,.128,.141,'enamel'),
 '磁器':('cec9b9',.212,.01,.102,'ceramic'),
 '窯変':('d1cdbf',.262,.01,.077,'ceramic'),
 '真珠':('dadad1',.243,.023,.157,'ceramic'),
 '樋':('a79e8b',.418,.376,0.,'zinc'),
 '扉白':('e1dfd2',.215,.057,.198,'enamel'),
 '扉紅':('d71722',.198,.182,.283,'lacquer'),
 '扉桜':('dc685e',.198,.182,.241,'enamel'),
 '扉銀':('afaba1',.272,.735,.051,'steel'),
 '扉炭':('545350',.317,.594,.051,'hairline'),
 '扉敷':('464442',.642,.193,.0,'rubber'),
 '誘導':('dfb115',.333,.021,.09,'rubber'),
 '警告':('f2c21a',.298,.014,.097,'rubber'),
 '縁白':('ccc6b8',.406,.074,0.,'paint'),
 '鉄灰':('646560',.517,.264,0.,'cast'),
 '古灰':('948b7d',.533,.026,0.,'stone'),
 '青椅子':('293654',.326,.024,.119,'abs'),
 '青緑':('3a736c',.361,.088,.073,'enamel'),
 '縁朱':('d65b37',.453,.05,.0,'paint'),
 '庇':('b9b9af',.421,.317,.05,'paint'),
 '天井':('d4d0c6',.234,.167,.176,'enamel'),
 '鉄青':('6e8481',.448,.13,.05,'paint'),
 '錆赤':('894535',.561,.121,0.,'brake'),
 '断熱':('d3cdb6',.544,.02,.0,'lining'),
 '検査':('659172',.402,.045,.092,'paint'),
 '古黄':('cea522',.473,.051,.03,'paint'),
 '黄砂':('b68a3a',.414,.03,.0,'rubber'),
 '排水':('575248',.478,.286,0.,'cast'),
 '砂埃':('71655a',.789,.014,0.,'dark'),
 '苔':('48442e',.771,.018,0.,'dark')
})
def coord(g,axis,vec=None):
 s=g.node('SeparateXYZ',-1440,498)
 g.put(s,Vector=vec or g.uv());return s.outputs[axis]
def ramp(g,val,a,b,start=.0,stop=1.,x=-635,y=380):
 return g.remap(val,a,b,start,stop,x,y)
def prod(g,a,b,x=-325,y=111):
 return g.math('MULTIPLY',a,b,x,y)
def addval(g,a,b,x=-338,y=220):
 return g.math('ADD',a,b,x,y)
@lru_cache(None)
def earth(name,base='b4aea0',side=0,edge=0.,width=3.,ratio=.52):
 """Baked terrazzo. The same clear wear strip crosses the grout in adjacent tiles."""
 g=Graph(name,base);uv=g.uv()
 a=g.noise(uv,451.,1.59,.68,x=-980,y=227,label='細かい骨材')
 bb=g.noise(uv,128.,2.2,.59,x=-1150,y=459,label='砂利')
 silica=ramp(g,bb,.585,.704,x=-726,y=692)
 pores=ramp(g,a,.325,.251,x=-522,y=429)
 shade=g.colors(colorprod(base,.71),colorprod(base,1.149),ramp(g,a,.272,.71,x=-761,y=118),x=-311,y=512)
 shade=g.colors(shade,rgb('ece2ce'),prod(g,silica,.379,x=-550,y=701),x=-122,y=601)
 shade=g.colors(shade,colorprod(base,.097),pores,x=52,y=536)
 wet=0.
 rough=g.remap(g.noise(uv,7.61,2.18,.74,y=-426,label='洗い磨き'),.234,.82,.219,.379,-515,-319)
 if side:
  x=coord(g,'X')
  dist=addval(g,prod(g,x,side,-1207,775),-edge,-1024,915)
  q=g.noise(uv,1.041,3.62,.658,x=-1542,y=950,label='清掃帯')
  xdist=addval(g,dist,prod(g,q,.427,-1263,1127),-874,995)
  wear=prod(g,ramp(g,xdist,.35,1.395,x=-590,y=967),ramp(g,xdist,width+.39,width-.81,x=-582,y=1176),-369,912)
  rough=addval(g,rough,prod(g,wear,-.048,-320,-280),-82,-195)
  knee=ramp(g,xdist,width-.218,width+.13,.0,.56,x=-282,y=1178)
  shade=g.colors(shade,colorprod(base,.419),knee,x=117,y=883)
 r=addval(g,rough,.032,-103,71)
 h=g.bump(addval(g,a,prod(g,pores,-.36)),.19,.000148,x=141,y=-468)
 return g.surface(shade,r,.022,.034,h)
@lru_cache(None)
def rubbed(name,base,patina='746457',kind='base',rough=.349,rate=1.):
 """Ground-contact rub, shower runoff and later touch-ups. Deliberately not a uniform grunge pass."""
 g=Graph(name,base)
 uv=g.uv();z=coord(g,'Z')
 vec=g.scale(uv,(12.,12.,1.741) if kind=='run' else (4.,5.,21.) if kind in ['base','edge'] else (7.,8.,11.),y=57)
 low=g.noise(vec,1.,4.28,.671,x=-1139,y=205,label='雨筋' if kind=='run' else '作業・擦れ')
 grain=g.noise(uv,158.,2.48,.721,x=-833,y=-496,label='塗膜の起伏')
 breaks=g.noise(uv,27.8,3.55,.69,x=-928,y=604,label='塗膜の割れ')
 t=addval(g,prod(g,low,.607,-706,438),prod(g,breaks,.393,-719,604),-562,506)
 if kind in ['base','run']:
  limit=addval(g,z,prod(g,low,.74,-1305,853),-1016,959)
  floor=ramp(g,limit,.217,1.073,1.,.0,x=-812,y=914)
  grime=prod(g,floor,g.remap(breaks,.28,.63,.04,.54,-517,1102),-375,906)
  t=addval(g,t,prod(g,floor,.079,-494,836),-298,538)
 elif kind=='edge':
  h=g.math('ABSOLUTE',z,0,-1101,785)
  floor=ramp(g,h,.184,.271,.0,1.,x=-871,y=781)
  grime=prod(g,floor,g.remap(breaks,.26,.69,.0,.27,-528,994),-290,1135)
  t=addval(g,t,prod(g,floor,.075,-642,832),-352,689)
 else:grime=0.
 a=ramp(g,t,.617,.696,0.,rate,x=-147,y=519)
 chipmask=ramp(g,t,.647,.687,.0,rate,x=-238,y=775)
 surf=g.colors(rgb(base),colorprod(base,.465),grime,x=-102,y=1081)
 surf=g.colors(surf,colorprod(patina,1.21),a,x=93,y=740)
 surf=g.colors(surf,rgb(patina),chipmask,x=264,y=596)
 r=addval(g,rough,prod(g,a,.217,-227,168),-5,156)
 normal=g.bump(grain,.21,.000326,-409,-614)
 normal=g.bump(chipmask,.31,-.00062,29,-434,normal=normal)
 return g.surface(surf,r,.068,.038,normal)
@lru_cache(None)
def grit(name,base='494b50',gloss=.427,slime=False):
 g=Graph(name,base)
 uv=g.uv()
 dirt=g.image(PBR/'brushed_concrete_03_Diffuse.jpg',g.scale(uv,(.426,.426,.435)),box=True).outputs[0]
 a=g.noise(uv,35.,3.74,.592,x=-983,y=-324)
 w=g.noise(uv,2.04,4.02,.684,x=-1372,y=-696)
 tint=g.colors(colorprod(base,.625),colorprod(base,1.18),ramp(g,a,.26,.71,x=-673,y=336))
 shade=g.colors(tint,dirt,.465,'MULTIPLY',x=47,y=528)
 rough=ramp(g,w,.19,.87,gloss-.09,gloss+.127,x=-483,y=-41)
 if slime:
  shade=g.colors(shade,rgb('363621'),ramp(g,w,.589,.758,x=-383,y=656),x=197,y=699)
 return g.surface(shade,rough,.017,.042,g.bump(a,.36,.0016))
@lru_cache(None)
def oldcon(name,base='877e6d',moss=.53,scale=3.7,metal=0.,chip=0):
 g=Graph(name,base);uv=g.uv()
 uv0=g.scale(uv,(1/scale,1/scale,1/scale))
 tex=g.image(PBR/'concrete_wall_005_Diffuse.jpg',uv0,box=True,y=467)
 a=g.noise(g.scale(uv,(5.04,5.04,.614),y=-291),1.,4.27,.712,y=-189,x=-1147,label='浸水')
 b=g.noise(uv,1.712,4.25,.761,x=-1198,y=761,label='苔・浸み')
 patina=addval(g,prod(g,a,.51,-804,176),prod(g,b,.49,-831,644),-536,711)
 col=g.colors(colorprod(base,1.73),tex.outputs[0],.907,'MULTIPLY',x=-452,y=346)
 stain=ramp(g,patina,.509,.728,0.,moss,x=-339,y=669)
 col=g.colors(col,rgb('27281c' if not metal else '642f13'),stain,x=-104,y=642)
 if chip:
  fa=ramp(g,b,.651,.773,.0,.95,x=-531,y=997)
  col=g.colors(col,rgb('bdb19e'),fa,x=27,y=1056)
 rough=ramp(g,a,.233,.884,.665,.379,x=-502,y=-325)
 h=g.image(PBR/'concrete_wall_005_Displacement.jpg',uv0,True,True,x=-938,y=-611)
 return g.surface(col,rough,metal,.023,g.bump(h.outputs[0],.609,.0078))
