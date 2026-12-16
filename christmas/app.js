'use strict';
const $ = id => document.getElementById(id);
const scene=$('canvas'), ctx=scene.getContext('2d');
const backdrop=document.createElement('canvas');backdrop.width=520;backdrop.height=520;
const backCtx=backdrop.getContext('2d');
let filter='all',model=null,selected=null,request=0,raf=0,running=false;
let frame=0,count=0,elapsed=0,stamp=0,copyData='';
const dataCache=new Map();
function element(name, text, cls){const e=document.createElement(name);if(text)e.textContent=text;if(cls)e.className=cls;return e;}
function cards(){
 const container=$('cards');container.replaceChildren();
 for(const item of PROJECTS.filter(p=>filter==='all'||p.motion===(filter==='motion'))){
  const card=element('a','','card');card.href='#'+item.id;
  const img=element('img');img.src='media/'+item.id+'.webp';img.alt='';img.loading='lazy';img.width=520;img.height=520;
  const caption=element('div','','caption');
  caption.append(element('p',item.motion?'Анімація':'Малюнок','chip'),element('h3',item.title),element('p',item.tag,'chip'));
  card.append(img,caption);container.append(card);
 }
}
for (const button of $('filters').querySelectorAll('button')){
 button.addEventListener('click',()=>{
  filter=button.dataset.filter;
  for(const b of $('filters').querySelectorAll('button'))b.setAttribute('aria-pressed',String(b===button));
  cards();
 });
}
function clear(context,bg){
 context.setTransform(1,0,0,1,0,0);context.fillStyle=bg;context.fillRect(0,0,520,520);
}
function paint(context,ops){
 context.save();context.translate(260,260);context.scale(1,-1);
 context.lineJoin='round';context.lineCap='round';
 for(const o of ops){
  context.beginPath();
  if(o[0]==='d'){context.arc(o[1],o[2],o[3],0,Math.PI*2);context.fillStyle=o[4];context.fill();}
  else {
    const points=o[1];context.moveTo(...points[0]);for(let i=1;i<points.length;i++)context.lineTo(...points[i]);
    if(o[4]){context.fillStyle=o[4];context.fill();}
    context.lineWidth=o[3];context.strokeStyle=o[2];context.stroke();
  }
 }
 context.restore();
}
function render(){
 if(!model){clear(ctx,'#0d2437');return;}
 if(selected.motion){
  ctx.drawImage(backdrop,0,0);paint(ctx,model.frames[frame]);$('status').textContent='Кадр '+(frame+1)+' з '+model.frames.length;
 }else{
  clear(ctx,model.bg);paint(ctx,model.ops.slice(0,count));
  $('status').textContent=Math.floor(100*count/model.ops.length)+'% · '+count+' з '+model.ops.length+' команд';
 }
}
function stop(){running=false;if(raf)cancelAnimationFrame(raf);raf=0;$('pause').disabled=true;$('play').disabled=!model;}
function tick(t){
 if(!running||!model)return;
 if(!stamp)stamp=t;
 elapsed+=Math.min(60,t-stamp)*Number($('speed').value);stamp=t;
 if(selected.motion){
  const next=Math.floor(elapsed/4000*model.frames.length)%model.frames.length;
  if(next!==frame){frame=next;render();}
 }else {
  const next=Math.min(model.ops.length,Math.floor(elapsed/3800*model.ops.length));
  if(next!==count){count=next;render();}
  if(count===model.ops.length){stop();return;}
 }
 raf=requestAnimationFrame(tick);
}
function play(){
 if(running||!model)return;
 if(!selected.motion && count===model.ops.length){elapsed=0;count=0;render();}
 running=true;stamp=0;$('pause').disabled=false;$('play').disabled=true;raf=requestAnimationFrame(tick);
}
$('play').addEventListener('click',play);$('pause').addEventListener('click',stop);
$('reset').addEventListener('click',()=>{stop();elapsed=0;frame=0;count=0;render();});
$('finish').addEventListener('click',()=>{stop();if(model){count=model.ops.length;frame=7;elapsed=selected.motion?frame*4000/model.frames.length:3800;render();}});
$('speed').addEventListener('input',()=>{$('speed-label').value=$('speed').value+'×';});
$('png').addEventListener('click',()=>{if(!selected||!model)return;scene.toBlob(blob=>{if(!blob)return;const a=element('a');const url=URL.createObjectURL(blob);a.href=url;a.download='turtle-christmas-'+selected.id+'.png';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);});});
$('copy').addEventListener('click',async()=>{
 try{
  if(!copyData&&selected){const r=await fetch($('download').href);if(!r.ok)throw Error();copyData=await r.text();}
  if(!copyData)throw Error();await navigator.clipboard.writeText(copyData);$('copy-status').textContent='Код скопійовано.';
 }catch{$('copy-status').textContent='Не вдалося скопіювати. Скористайтеся кнопкою «Завантажити .py».';}
});
function goto(el,item){
 if(item){el.hidden=false;el.href='#'+item.id;}
 else{el.hidden=true;el.removeAttribute('href');}
}
async function route(){
 const ix=PROJECTS.findIndex(x=>location.hash==='#'+x.id);
 const token=++request;model=null;stop();$('video').pause();$('copy-status').textContent='';copyData='';
 if(ix<0){selected=null;$('project').hidden=true;$('gallery').hidden=false;return;}
 selected=PROJECTS[ix];const id=selected.id;$('gallery').hidden=true;$('project').hidden=false;
 $('project-error').hidden=true;$('status').textContent='Завантажуємо малюнок…';$('core').textContent='';$('png').disabled=true;$('copy').disabled=true;
 for(const key of ['reset','finish'])$(key).disabled=true;
 $('project-title').textContent=selected.title;$('desc').textContent=selected.note;
 $('tag').textContent=(selected.motion?'АНІМАЦІЯ':'МАЛЮНОК')+' · '+selected.tag;
 $('task').textContent=selected.task;
 $('finish').textContent=selected.motion?'Показати кадр':'Показати малюнок';
 goto($('prev'),PROJECTS[ix-1]);goto($('next'),PROJECTS[ix+1]);
 scene.setAttribute('aria-label',selected.title);
 $('video').src='media/'+id+'.mp4';$('video').poster='media/'+id+'.webp';
 $('download').href='code/'+id+'.py?v=studio3';$('download').download='turtle-christmas-'+id+'.py';
 $('project-title').focus({preventScroll:true});$('project').scrollIntoView({block:'start',behavior:'instant'});
 render();
 try{
  if (!dataCache.has(id)) {
   const r=await fetch('data/'+id+'.json');
   if(!r.ok)throw Error('Не вдалося завантажити малюнок.');
   dataCache.set(id,await r.json());
  }
  if(token!==request)return;
  model=dataCache.get(id);
  clear(backCtx,model.bg);paint(backCtx,model.ops);
  frame=selected.motion?7:0;count=model.ops.length;
  elapsed=selected.motion?frame*4000/model.frames.length:3800;stamp=0;
  $('core').textContent=model.core.replace(/^( *)rng = random[.]Random[(]([^)]*)[)]/gm,'$1random.seed($2)\n$1rng = random').replaceAll('monotonic','time');
  for(const key of ['play','reset','finish','png','copy'])$(key).disabled=false;
  render();
 }catch{
  if(token!==request)return;
  $('project-error').textContent='Малюнок не завантажився. Оновіть сторінку або скористайтеся відео чи файлом Python.';$('project-error').hidden=false;$('status').textContent='';
 }
}
window.addEventListener('hashchange',route);
cards();route();
