from pathlib import Path
import fitz,base64,json
p=Path('preview/piano')
doc=fitz.open('造乐山河·八键山水琴-项目方案与报价.pdf')
assert len(doc)==3
for j,page in enumerate(doc):
 page.get_pixmap(matrix=fitz.Matrix(1.8,1.8)).save(str(p/f'{j+1}.png'))
 print(j+1,len(page.get_images()),page.get_text()[-105:])
h=(p/'index.html').read_text('utf8')
h=h.replace('let last=performance.now()',"""const ray=new T.Raycaster(),touches=new Map()
r.domElement.addEventListener('pointerdown',e=>{
 let box=r.domElement.getBoundingClientRect()
 ray.setFromCamera(new T.Vector2((e.clientX-box.left)/box.width*2-1,1-(e.clientY-box.top)/box.height*2),cam)
 let hit=ray.intersectObjects(meshes.filter(m=>m.tag.startsWith('k')).map(m=>m.o))[0]
 if(hit){drag=false;let i=+meshes.find(m=>m.o===hit.object).tag[1];touches.set(e.pointerId,i);down(i,heavy||e.shiftKey)}
})
r.domElement.addEventListener('lostpointercapture',e=>{if(touches.has(e.pointerId)){up(touches.get(e.pointerId));touches.delete(e.pointerId)}})
let last=performance.now()""").replace('点下方琴键','点击琴身或下方琴键')
(p/'index.html').write_text(h,encoding='utf8')
def uri(q,ty):
 data=q.read_bytes()
 if q.name=='three.module.js':data=data.replace(b'./three.core.js',b'three.core.js')
 return 'data:'+ty+';base64,'+base64.b64encode(data).decode()
h=h.replace("import('../river/three.module.js')","import('three.module.js')").replace('<script type=module>','<script type="importmap">'+json.dumps({'imports':{n:uri(Path('preview/river')/n,'text/javascript') for n in ['three.core.js','three.module.js']}})+'</script><script type=module>')
h=h.replace("fetch('parts.json')","fetch('"+uri(p/'parts.json','application/json')+"')")
for name in ['1.png','2.png','3.png','八键演示.mp4']:
 h=h.replace('src="'+name+'"','src="'+uri(p/name,'image/png' if name.endswith('png') else 'video/mp4')+'"')
Path('八键山水琴-互动体验.html').write_text(h+'<!--'+Path('preview/river/LICENSE').read_text('utf8')+'-->',encoding='utf8')
