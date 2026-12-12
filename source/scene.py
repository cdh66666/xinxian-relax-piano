import bpy as b,math,os
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES';s.cycles.samples=6;s.cycles.use_denoising=True
s.render.resolution_x=1480;s.render.resolution_y=820;s.render.resolution_percentage=100
s.world=b.data.worlds.new('studio');s.world.color=(.48,.53,.54)
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
def mat(name,col,metal=0,light=0):
 m=b.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF')
 rgba=[(int(col[i:i+2],16)/255)**2.2 for i in (0,2,4)]+[1];p.inputs['Base Color'].default_value=rgba;p.inputs['Metallic'].default_value=metal
 p.inputs['Emission Color'].default_value=rgba;p.inputs['Emission Strength'].default_value=light
 return m
cream=mat('porcelain','f4e9ce');teal=mat('lake','226061');dark=mat('ink','113e42');jade=mat('jade','49988a');pale=mat('celadon','89c9b3');red=mat('cinnabar','d64c26');brass=mat('brass','e5ae59',.64);lit=mat('LED','ffad36',0,4);sky=mat('diffuser','fff1cd',0,1.6);table=mat('studio','b2c9c5')
def finish(n,m,r=0):
 o=b.context.object;o.name=n;o.data.materials.append(m)
 if r:
  a=o.modifiers.new('round','BEVEL');a.width=r;a.segments=5;a.harden_normals=True
  o.modifiers.new('normals','WEIGHTED_NORMAL')
 return o
def box(n,x,y,z,w,d,h,m,r=1):
 b.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=b.context.object;o.dimensions=(w,d,h);b.ops.object.transform_apply(location=False,rotation=False,scale=True);return finish(n,m,r)
def cyl(n,x,y,z,r,h,m):
 b.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=h,location=(x,y,z));return finish(n,m,min(r*.14,1))
def shape(n,x,y,z,pts,d,m,r=1):
 N=len(pts);mesh=b.data.meshes.new(n);mesh.from_pydata([(x+u,y+v,z+w) for v in (-d/2,d/2) for u,w in pts],[],[tuple(range(N)),tuple(reversed(range(N,2*N)))]+[(i,i+N,(i+1)%N+N,(i+1)%N) for i in range(N)])
 o=b.data.objects.new(n,mesh);s.collection.objects.link(o);b.context.view_layer.objects.active=o;finish(n,m,r)
box('desk',0,0,-16,6000,6000,32,table)
box('foot',0,0,6,480,175,12,dark,5);box('body',0,0,31,500,190,44,cream,13)
box('lake',0,8,54,472,110,4,teal,1.9)
box('frame',0,80,137,472,17,184,dark,8)
box('backlight',0,70,137,450,5,164,sky,2)
for i in range(8):
 x=(i-3.5)*52
 box('beat'+str(i+1),x,-32,57,42,5,2,lit if i==3 else pale,.8)
 box('tile'+str(i+1),x,15,60,50,49,8,dark if i!=3 else brass,3)
def hill(x,y,w,h,m):
 shape('mountain',x,y,64,[(a*w,c*h) for a,c in [(-.5,0),(-.49,.21),(-.31,.56),(-.23,.76),(-.08,.96),(.02,1),(.14,.91),(.27,.61),(.43,.42),(.5,0)]],9,m,2)
for i,H in [(0,70),(1,129),(2,92),(6,112),(7,62)]:
 x=(i-3.5)*52
 hill(x,30,49,H,pale if i%2 else jade);hill(x-6,18,35,H*.68,teal);hill(x+8,6,32,H*.41,jade if i%2 else pale)
for x,h in [(-37,50),(-17,74),(-26,39)]:
 y=6 if h==39 else 24
 cyl('pine trunk',x,y,64+h/2,2,h,brass)
 for j in range(3):
  b.ops.mesh.primitive_cone_add(vertices=32,radius1=13-j*2,radius2=.5,depth=h*.39,location=(x,y,64+h*(.42+j*.19)));finish('pine',dark if j==0 else teal if j==1 else jade,.6)
for x in (11,41):
 for y in (5,25):cyl('pillar',x,y,83,2.4,38,red)
box('pavilion',26,15,83,19,15,33,sky)
for z,w in [(101,48),(119,37)]:
 box('beam',26,15,z,w-9,31,5,red)
 shape('roof',26,15,z,[(-w*.5,0),(w*.5,0),(w*.5,6),(w*.3,5),(0,20),(-w*.3,5),(-w*.5,6)],36,dark)
cyl('finial',26,15,140,2,10,brass)
arc=[(-24,0),(-17,0)]+[(17*math.cos(a*.1*math.pi),18*math.sin(a*.1*math.pi)) for a in range(9,0,-1)]+[(17,0),(24,0)]+[(24*math.cos(a*.1*math.pi),27*math.sin(a*.1*math.pi)) for a in range(1,10)]
shape('arch',78,15,64,arc,24,red)
for j in range(7):
 for k in range(3):cyl('speaker',-210+j*6,-71+k*6,53,1.6,.65,dark)
cyl('dial',206,-66,62,17,18,brass);box('index',206,-57,71.4,2,11,.8,dark,.2)
cyl('play',155,-66,56,10,6,red)
for i in range(8):cyl('progress',(i-3.5)*31,-66,53.6,3,1.2,lit if i==3 else brass)
for loc,pow,size in [((-340,-320,620),6700000,480),((400,50,450),2800000,350)]:
 b.ops.object.light_add(type='AREA',location=loc);o=b.context.object;o.data.energy=pow;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(Vector((0,0,80))-o.location).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.clip_end=10000
for name,loc,scale in [('hero',(390,-930,460),656),('front',(0,-1050,220),594),('top',(-350,-800,990),649)]:
 cam.location=loc;cam.rotation_euler=(Vector((0,0,108))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale;s.render.filepath=os.path.abspath(name+'.png')
 if name=='hero':b.ops.wm.save_as_mainfile(filepath=os.path.abspath('V1.blend'))
 b.ops.render.render(write_still=True)

