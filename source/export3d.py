import os,sys,math,json
import bpy as b
from mathutils import Vector, Matrix
sys.path.insert(0,os.getcwd())
from dance import *
from math import sin,cos,pi
exec(open('scene.py',encoding='utf8').read().split('for name,loc,scale')[0].replace('x,-32,57,42,5','x,-43,57,42,3').replace('26,15,83,19,15,33,sky','26,15,83,19,15,38,mat("lantern","ff9933",0,4)').replace('w-9,31','w-9,27').replace('],36,dark','],27,dark').replace('101,48','101,43').replace('for x in (11,41)','for x in (13,39)').replace('for y in (5,25)','for y in (6,24)').replace('for x,h in [(-37,50),(-17,74),(-26,39)]','for x,h in [(-36,50),(-16,74),(-26,39)]').replace('radius1=13','radius1=10'))
exec(open('fast.py').read().split('s.render.resolution_x')[1].split('group=[]')[0].join(['s.render.resolution_x','']))
s.cycles.denoiser='OPTIX';s.cycles.samples=5
data=b.data.objects
s.render.resolution_x=1152;s.render.resolution_y=648
water=mat('water','168088',.36,.13);foam=mat('foam','82eae8',0,1.6)
box('river',0,-26,56.45,447,29,.9,water,.4)
for i in range(22):
 box('ripples',(i*71)%416-209,-37+(i%2)*22,57.12,7+(i*7)%17,.74,.44,foam,.2)
shape('boat',0,-26,57,[(-32,14),(-14,8),(14,8),(32,14),(20,0),(-20,0)],15,red)
box('boatdeck',0,-26,65,40,15,2,brass)
box('boatcabin',-2,-26,72,22,12,12,mat('boatlight','ffb444',0,3))
for x in (-13,-3,8):box('boatpost',x,-32,72,1.7,2,13,dark)
shape('boatroof',-2,-26,78,[(-17,0),(17,0),(17,4),(11,3),(0,9),(-11,3),(-17,4)],18,dark)
cyl('boatmast',17,-26,76,.9,22,brass)
b.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=3,location=(17,-26,85));finish('boatbulb',mat('glow','ff5813',0,4))
for i in range(3):
 for r in range(14):
  box('fall_%d_%d'%(i,r),-133+i*4,-.3,67+5.25*r,3,2,5.25,mat('aqua%d_%d'%(i,r),'4ccff3',0,2),.35)
for name,x,col,r in [('sun',-48,'ff5414',22),('moon',68,'d5f8ff',18)]:
 o=cyl(name,x,62,0,r,3,mat(name,col,0,2.4));o.rotation_euler.x=pi/2
for i in range(26):
 o=cyl('star',((i*87)%408)-204,65,158+((i*29)%55),.62+(i%3)*.22,.8,mat('starlight','d1faff',0,1) if i==0 else b.data.materials['starlight']);o.rotation_euler.x=pi/2
for i in [0,1,2,5,6,7]:box('post%d'%i,(i-3.5)*52,15,35,41,39,42,teal,3)
c=cam
b.context.view_layer.update()
group=[]
for o in list(s.objects):
 if o.type!='MESH':continue
 x=sum((o.matrix_world@Vector(u)).x for u in o.bound_box)/8
 i=round(x/52+3.5)
 n=o.name;tag='fixed'
 if n.startswith(('mountain','post','tile','fall','arch')) and i in (0,1,2,5,6,7):tag='m'+str(i)
 if n.startswith('pine'):tag='pine'+str(round(x))
 if n.startswith(('pillar','roof','finial','beam','pavilion')):tag='tower'
 if n.startswith('boat'):tag='boat'
 if n in ('sun','moon'):tag=n
 if n.startswith(('beat','progress')):tag='led'+str(round(x/(52 if n.startswith('beat') else 31)+3.5))
 o['part']=tag
 group.append((o,tag,o.matrix_world.copy()))
def node(m):return m.node_tree.nodes.get('Principled BSDF').inputs
def emit(m,e):node(m)['Emission Strength'].default_value=e
def around(p,axis,theta):return Matrix.Translation(p)@Matrix.Rotation(theta,4,axis)@Matrix.Translation(-Vector(p))
def smooth(v):v=max(0,min(1,v));return v*v*(3-2*v)
lights=[(o,o.data.energy) for o in s.objects if o.type=='LIGHT']
def change(scene,*args):
 t=(scene.frame_current-1)/24
 night=smooth((t-6.7)/4.2)*(1-smooth((t-17.3)/1.7));warm=sin(night*pi)
 col=(1-.985*night,.88-.84*night-.26*warm,.6-.48*night-.21*warm,1)
 for k in ['Base Color','Emission Color']:node(sky)[k].default_value=col
 emit(b.data.materials['starlight'],night*5)
 emit(b.data.materials['lantern'],.5+night*6+lift(t,4)/12)
 emit(foam,.4+night*.8)
 for o,e in lights:o.data.energy=e*(1-.79*night)
 s.world.color=tuple(v*(1-.71*night) for v in (.48,.53,.54))
 z=[lift(t,j) for j in range(8)]
 for o,tag,m in group:
  tr=Matrix.Identity(4)
  if tag.startswith('m') and tag!='moon':
   i=int(tag[1]);tr=Matrix.Translation((0,0,z[i]*(.52 if i==5 else .84)+5*(1-cos(2*pi*t-i*.85))*sin(pi*t/19)**.5))
  if tag.startswith('pine'):
   x=int(tag[4:]);tr=around((x,6 if x==-26 else 24,64),'Y',(.107+.035*cos(t*2*pi))*sin(t*pi*2))
  if tag=='tower':tr=around((26,15,64),'Z',t*2*pi/19)
  if tag=='boat':tr=Matrix.Translation((-177*cos(2*pi*t/19),0,0))
  if tag=='sun':tr=Matrix.Translation((0,0,29+162*smooth(t/2.5)*(1-smooth((t-7.15)/2.7))))
  if tag=='moon':tr=Matrix.Translation((0,0,29+159*smooth((t-9)/2.6)*(1-smooth((t-16.6)/2.35))))
  if o.name.startswith('star'):tr=Matrix.Translation((0,3*(1-night),0))
  if tag.startswith('led'):o.data.materials[0]=lit if z[int(tag[3])]>22 else (pale if o.name.startswith('beat') else brass)
  if o.name.startswith('fall'):
   _,i,r=o.name.split('_');emit(o.data.materials[0],.3+4*(.5+.5*sin(int(r)*.91+int(i)*1.9+14*t))**4)
  o.matrix_world=tr@m
 c.location=(182*cos(2*pi*t/19),-1050,392+60*cos(4*pi*t/19));c.rotation_euler=(Vector((0,0,112))-c.location).to_track_quat('-Z','Y').to_euler();c.data.ortho_scale=613+12*cos(2*pi*t/19)
s.frame_start=1;s.frame_end=456;s.render.filepath=os.path.abspath('riverframes/')+os.sep
b.context.view_layer.update()
deps=b.context.evaluated_depsgraph_get()
res={}
for o,tag,m in group:
 ob=o.evaluated_get(deps);mesh=ob.to_mesh();mesh.calc_loop_triangles()
 matl=o.data.materials[0];name=matl.name
 key=tag+'|'+name
 if key not in res:res[key]=[list(node(matl)['Base Color'].default_value)[:3],[],[]]
 rgb,vs,ix=res[key];offset=len(vs)//3
 for v in mesh.vertices:vs.extend(round(k,3) for k in (m@v.co))
 for tri in mesh.loop_triangles:ix.extend(offset+i for i in tri.vertices)
 ob.to_mesh_clear()
json.dump(res,open('preview/river/parts.json','w'),separators=(',',':'))
json.dump(notes,open('preview/river/notes.json','w'))

