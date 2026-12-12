import os,sys,bpy as b,math
sys.path.insert(0,os.getcwd())
from dance import *
from mathutils import Vector,Matrix
b.ops.wm.open_mainfile(filepath=os.path.abspath('V1.blend'))
s=b.context.scene;c=s.camera
c.location=(201,-1050,419);c.rotation_euler=(Vector((0,0,115))-c.location).to_track_quat('-Z','Y').to_euler();c.data.ortho_scale=633
s.render.resolution_x=1024;s.render.resolution_y=576;s.cycles.samples=4;s.cycles.seed=5;s.render.use_persistent_data=True
prefs=b.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX';prefs.get_devices()
for dev in prefs.devices:dev.use=dev.type=='OPTIX'
s.cycles.device='GPU';s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96
group=[];lights=[];posts=[]
b.context.view_layer.update()
for o in list(s.objects):
 if o.name.startswith(('beat','progress')):
  lights.append((o,round(o.location.x/(52 if o.name.startswith('beat') else 31)+3.5)));continue
 if not o.name.startswith(('mountain','tile','pine','pillar','beam','roof','pavilion','finial','arch')):continue
 x=(o.matrix_world@Vector(o.bound_box[0])).x*.5+(o.matrix_world@Vector(o.bound_box[6])).x*.5
 idx=round(x/52+3.5)
 group.append((o,idx,o.matrix_world.copy()))
for i in range(8):
 x=(i-3.5)*52
 b.ops.mesh.primitive_cube_add(size=1,location=(x,15,36));o=b.context.object;o.dimensions=(40,37,40);b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 a=o.modifiers.new('round','BEVEL');a.width=2;a.segments=3;o.data.materials.append(b.data.materials['lake']);posts.append(o)
b.data.materials['LED'].node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=10
os.makedirs('motion',exist_ok=True)
s.cycles.denoiser='OPTIX'
s.cycles.use_denoising=True
s.frame_start=1;s.frame_end=456
s.render.filepath=os.path.abspath('quick/')+os.sep
def change(scene,*args):
 j=scene.frame_current-1

 t=j/F;z=[lift(t,i) for i in range(8)]
 for i,o in enumerate(posts):o.location.z=36+z[i]
 for o,i,m in group:
  mat=Matrix.Translation((0,0,z[i]))
  if o.name.startswith('pine'):
   pivot=Vector((m.translation.x,m.translation.y,64))
   mat=mat@Matrix.Translation(pivot)@Matrix.Rotation(.14*math.sin(10*t)*z[3]/40,4,'X')@Matrix.Translation(-pivot)
  o.matrix_world=mat@m
 for o,i in lights:o.data.materials[0]=b.data.materials['LED' if z[i]>22 else ('celadon' if o.name.startswith('beat') else 'brass')]
b.app.handlers.frame_change_pre.append(change)
b.ops.render.render(animation=True)

