from pathlib import Path
import json,base64
p=Path('preview/piano');orig=Path('preview/river/index.html').read_text('utf8')
pre=orig[orig.index(' const T='):orig.index(' let energy=')].replace('-310,310,174,-174','-381,381,214,-214').replace('az=.14,el=.31','az=.09,el=.51').replace('az=.14;el=.31','az=.09;el=.51;cam.zoom=1;cam.updateProjectionMatrix()')
pre=pre[:pre.index(' let pivot=')]+""" let pivot=tag.startsWith('k')?[0,-70,62]:[0,0,0]
"""+pre[pre.index(' g.translate'):]
h="""<!doctype html><html lang=zh><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>造乐山河 · 八键山水琴</title><style>*{box-sizing:border-box}body{margin:0;text-align:center;font:15px "Microsoft YaHei",sans-serif;color:#eef5ee;background:#103137}main{width:min(100%,1100px,148vh);margin:auto}header{display:flex;align-items:center;justify-content:space-between;padding:8px 2%}b{font-size:20px}button,a{color:inherit;cursor:pointer;font:inherit;background:#265057;border:none;border-radius:18px;padding:8px 14px;text-decoration:none}button.on{color:#15363c;background:#ffda8e}canvas{display:block;width:100%}#keys{display:flex;gap:4px;padding:0 2%;margin-top:10px}#keys button{flex:1;padding:10px 0;border-radius:4px 4px 12px 12px;color:#15363c;background:#fdf6df;font-size:20px;touch-action:none}#keys .on{background:#ffc451;transform:translateY(4px)}small{display:block;font-size:12px;margin-top:4px}p{font-size:13px;color:#ccdbd6;margin:10px}section{margin:12px auto 35px}img{width:100%;margin-top:8px}video{width:100%}button:disabled{opacity:.55}@media(max-width:550px){header b{font-size:15px}button,a{font-size:13px;padding:7px}#keys small{font-size:10px}}</style>
<main><header><b>造乐山河 · 八键山水琴</b><div><button id="soft" class="on">轻按</button> <button id="hard">重按</button> <a href="#plan">项目方案</a></div></header>
<div id="live"></div><div id="keys"></div><p id="msg">加载中…</p><p>网页用轻重按钮模拟力度，按住 Shift 可重弹。拖动旋转，滚轮缩放，双击复位。</p>
<section><video controls playsinline preload="metadata" src="八键演示.mp4"></video></section><section id="plan"><a href="#">返回弹琴</a><img src="1.png"><img src="2.png"><img src="3.png"></section></main>
<script type=module>
const $=s=>document.querySelector(s),live=$('#live'),msg=$('#msg'),names=['青丘','飞瀑','叠峰','松林','古亭','石桥','高岭','远山'],letters='asdfghjk',hz=[261.63,293.66,329.63,349.23,392,440,493.88,523.25],z=Array(8).fill(0),tar=z.slice(),until=z.slice()
let pos=-34,goal=-34,dir=1,heavy=false,ctx
function mode(h){heavy=h;$('#hard').classList.toggle('on',h);$('#soft').classList.toggle('on',!h)}
$('#hard').onclick=()=>mode(true);$('#soft').onclick=()=>mode(false)
function down(i,h){
 if(!ctx)ctx=new AudioContext();ctx.resume();$('video').pause();let t=ctx.currentTime
 for(let [r,v] of [[1,.17],[2,.062],[3,.025],[4.01,.014]]){
 let a=ctx.createOscillator(),g=ctx.createGain();a.frequency.value=hz[i]*r;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.012);g.gain.exponentialRampToValueAtTime(.00001,t+2/r**.45);a.connect(g).connect(ctx.destination);a.start();a.stop(t+2)}
 tar[i]=h?18:8;until[i]=performance.now()+245;goal+=dir*8.5;if(Math.abs(goal)>=34)dir=-dir
 $('#keys').children[i].classList.add('on');msg.textContent=names[i]+(h?' · 重按 18 mm':' · 轻按 8 mm')+'　｜　小船'+(dir>0?'向右':'向左')+'行进，端点自动折返'
}
function up(i){tar[i]=0;$('#keys').children[i].classList.remove('on')}
names.forEach((n,i)=>{let b=document.createElement('button');b.innerHTML=(i==7?'1′':i+1)+'<small>'+n+' '+letters[i].toUpperCase()+'</small>';b.onpointerdown=e=>{b.setPointerCapture(e.pointerId);down(i,heavy||e.shiftKey)};b.onlostpointercapture=()=>up(i);b.onclick=e=>{if(!e.detail){down(i,heavy);up(i)}};$('#keys').append(b)})
onkeydown=e=>{let i=letters.indexOf(e.key.toLowerCase());if(i>=0&&!e.repeat&&!e.ctrlKey&&!e.metaKey)down(i,heavy||e.shiftKey)}
onkeyup=e=>{let i=letters.indexOf(e.key.toLowerCase());if(i>=0)up(i)}
onblur=()=>names.forEach((_,i)=>up(i))
async function run(){
"""+pre+"""
r.domElement.onwheel=e=>{if(!e.ctrlKey)return;e.preventDefault();cam.zoom=Math.min(2,Math.max(.65,cam.zoom-e.deltaY*.001));cam.updateProjectionMatrix()}
let last=performance.now(),peak=z.slice()
function loop(t){
 requestAnimationFrame(loop);const dt=Math.min(.08,(t-last)/1000);last=t
 const move=(x,y,m)=>x+Math.max(-m,Math.min(m,y-x))
 for(let i=0;i<8;i++){if(t<until[i])peak[i]=Math.max(peak[i],tar[i]||Number($('#keys').children[i].dataset.force||8));else peak[i]=tar[i];z[i]=move(z[i],peak[i],dt*94)}
 pos=move(pos,goal,dt*38)
 for(let {tag,n,o,mat,col} of meshes){
 if(/^m[0-7]$/.test(tag))o.position.z=z[+tag[1]]
 if(tag[0]=='k'){let v=z[+tag[1]];o.rotation.x=v*.0026;if(n=='ivory')mat.color.copy(col).lerp(new T.Color(0xffaf26),Math.min(1,v/8))}
 if(tag=='boat')o.position.x=pos
 if(tag=='moon')o.visible=false
 if(['sun','lantern','diffuser','foam'].includes(n)||n.startsWith('aqua'))mat.emissive.copy(col).multiplyScalar(.6)
 }
 cam.up.set(0,0,1);cam.position.set(1040*Math.sin(az)*Math.cos(el),-34-1040*Math.cos(az)*Math.cos(el),88+1040*Math.sin(el));cam.lookAt(0,-34,88);r.render(scene,cam)
}
resize();requestAnimationFrame(loop);msg.textContent='点下方琴键，或按 A S D F G H J K。按住看景物升起，松手让它落下。'
}
run().catch(e=>{msg.textContent='当前浏览器无法显示三维，请播放下方视频。';console.error(e)})
</script></html>"""
h=h.replace('tar[i]=h?18:8;',"""tar[i]=h?18:8;$('#keys').children[i].dataset.force=tar[i];""").replace('滚轮缩放','Ctrl + 滚轮缩放').replace('src="1.png"','src="1.png"')
(p/'index.html').write_text(h.replace("import('./three.module.js')","import('../river/three.module.js')"),encoding='utf8')
