import os,sys,math,json
exec(open('river.py',encoding='utf8').read().split('b.app.handlers.frame_change_pre')[0])
for o in list(s.objects):
 n=o.name
 if n.startswith(('speaker','progress','index','dial','play','beat','boatbulb','ripples','star')):b.data.objects.remove(o,do_unlink=True);continue
 if n=='body':o.dimensions=(500,270,83);o.location=(0,-40,11.5)
 if n=='foot':o.dimensions=(484,251,12);o.location=(0,-40,-36)
 if n=='desk':o.location.z=-58
 if n=='boatcabin':o.data.materials[0]=cream
 if n in ('moon','sun'):o.location.z=190
 if n=='lake':o.dimensions.y=133;o.location.y=-4
 if n=='river':o.location.y=-42
 if n.startswith('boat'):o.location.y-=16
 if n.startswith('fall'):emit(o.data.materials[0],.85)
for i in (3,4):box('post%d'%i,(i-3.5)*52,15,35,41,39,42,teal,3)
ivory=mat('ivory','fff7de');black=mat('keyboard','10383e');gold=mat('goldkey','ffb73d',.2,.65)
box('keybed',0,-115,54,428,103,4,black,2)
for j in range(9):
 for k in range(3):cyl('speaker',-237+k*6,-145+j*7,53,1.65,.5,dark)
cyl('dial',230,-112,60,12,14,brass);box('index',230,-105,67.3,1.6,7,.6,dark,.2)
for i in range(8):
 x=(i-3.5)*52
 box('key'+str(i),x,-115,62,49,93,12,ivory,3)
 box('strip'+str(i),x,-78,68,35,4,.7,brass,.3)
 b.ops.object.text_add(location=(x,-140,68.15))
 o=b.context.object;o.name='num'+str(i);o.data.body=str(i+1) if i<7 else "1'";o.data.align_x='CENTER';o.data.align_y='CENTER';o.data.size=19;o.data.extrude=.06;o.data.materials.append(dark);b.ops.object.convert(target='MESH')
 box('wave'+str(i),x,-61,56.3,41,2,.6,foam,.2)
b.context.view_layer.update()
group=[]
for o in s.objects:
 if o.type!='MESH':continue
 n=o.name;tag='fixed'
 if n.startswith(('mountain','tile','fall','arch','pine','pillar','roof','finial','beam','pavilion','post')):
  x=sum((o.matrix_world@Vector(u)).x for u in o.bound_box)/8;tag='m'+str(round(x/52+3.5))
 if n.startswith(('key','num','strip')) and n!='keybed':tag='k'+n[-1]
 if n.startswith('boat'):tag='boat'
 if n in ('sun','moon'):tag=n
 group.append((o,tag,o.matrix_world.copy()))
events=[[.5,0,0],[1.5,2,0],[2.5,4,0],[3.5,4,1],[4.5,1,1],[5,2,1],[5.5,3,1],[6,4,1],[6.5,5,1],[7,6,1],[7.5,7,1],[8.5,6,1],[9,4,0],[9.5,2,0],[10,1,1],[10.5,0,1],[11.25,3,0],[12,5,1],[12.75,4,1],[13.5,0,1],[14,2,1],[14.5,4,1],[15,7,1]]
json.dump(events,open('keys.json','w'))
if 'sample' in sys.argv:
 exec(open('export3d.py',encoding='utf8').read().split('s.frame_end=456;')[-1].split('os.sep',1)[1].split('json.dump(notes')[0].replace('preview/river/parts.json','preview/piano/parts.json'))
def pose(z,dx,day,az=95,el=636,scale=646,focus=(0,-34,88)):
 for o,tag,m in group:
  o.matrix_world=m
  if tag[0]=='m' and tag!='moon':o.matrix_world=Matrix.Translation((0,0,z[int(tag[1])]))@m
  if tag[0]=='k':
   h=z[int(tag[1])]
   o.matrix_world=around((m.translation.x,-70,62),'X',h*.0026)@m
   if o.name.startswith('key'):o.data.materials[0]=gold if h>1 else ivory
   if o.name.startswith('strip'):o.data.materials[0]=lit if h>1 else brass
  if tag=='boat':o.matrix_world=Matrix.Translation((dx,0,0))@m
  if tag in ('sun','moon'):o.hide_render=(tag=='sun')!=(day>.4)
 col=(.042+.958*day,.103+.77*day,.265+.33*day,1)
 for k in ['Base Color','Emission Color']:node(sky)[k].default_value=col
 emit(b.data.materials['lantern'],.8+3*(1-day)+z[4]*.16)
 for o,e in lights:o.data.energy=e*(.49+.51*day)
 s.world.color=tuple(v*(.5+.5*day) for v in (.48,.53,.54))
 c.location=(az,-1050,el);c.rotation_euler=(Vector(focus)-c.location).to_track_quat('-Z','Y').to_euler();c.data.ortho_scale=scale
def change(scene,*args):
 t=(scene.frame_current-1)/24;z=[0]*8;dx=-34
 for j,(u,i,h) in enumerate(events):
  if t<u:continue
  a=t-u;hold=.48 if j in [0,1,2,3,22] else .23
  z[i]=max(z[i],(18 if h else 8)*smooth(a/.19)*(1-smooth((a-hold)/.22)))
  dx+=8.5*(1 if j%16<8 else -1)*smooth(a/.38)
 pose(z,dx,1-smooth((t-7.5)/3),100*cos(t*.34),653+86*sin(.55*t),756)
s.frame_start=1;s.frame_end=396;s.render.filepath=os.path.abspath('pianoframes/')+os.sep
if 'sample' in sys.argv:
 s.cycles.samples=12;s.render.resolution_x=1600;s.render.resolution_y=900
 for n,i,h,dx,day,az,el,scale,focus in [('cover',4,18,-17,.82,260,688,800,(0,-34,88)),('night',5,18,34,0,-150,610,751,(0,-34,88)),('map',1,18,-34,1,0,755,716,(0,-34,88)),('light',4,8,-17,1,0,420,298,(15,-43,99)),('heavy',4,18,-17,1,0,420,298,(15,-43,99)),('left',2,18,-34,.5,0,510,332,(0,-45,86)),('right',6,18,34,.5,0,510,332,(0,-45,86)),('top',0,0,-34,1,0,1570,755,(0,-35,80))]:
  z=[0]*8;z[i]=h;pose(z,dx,day,az,el,scale,focus);s.render.filepath=os.path.abspath('key'+n+'.jpg');b.ops.render.render(write_still=True)
else:
 b.app.handlers.frame_change_pre.append(change);b.ops.render.render(animation=True)

