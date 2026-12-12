'use strict';
const $ = id => document.getElementById(id);
function el(tag, text='', className='') {
  const node=document.createElement(tag);
  if(text) node.textContent=text;
  if(className) node.className=className;
  return node;
}
function btn(label, fn, style='') {
  const b=el('button',label,style); b.type='button'; b.addEventListener('click',fn); return b;
}
function softLink(label,to){const a=el('a',label,'button soft');a.href=to;return a;}
function photo(id,i,alt,css='',lazy=false){
  const p=el('img','',css);p.alt=alt;p.decoding='async'; if(lazy)p.loading='lazy';
  p.src='photos/'+id+'-'+i+'.webp';return p;
}
function fig(i,id,alt,lazy=false){
  const f=el('figure'), a=el('a','','expand-photo');a.href='photos/'+id+'-'+i+'.webp';a.target='_blank';a.rel='noopener';a.setAttribute('aria-label','Відкрити повне фото: '+alt);a.append(photo(id,i,alt,'photo',lazy));f.append(a,el('figcaption',alt));return f;
}
const hero=$('hero-image'); hero.querySelector('.hero-placeholder').replaceWith(photo('goth',0,'Вежі Шартрського собору'));
const times=['Усі стилі',...new Set(STYLES.map(s=>s[3]))];
const cardNodes=[];
for (const [id,name,date,era,desc,cues,example] of STYLES){
  const art=el('article','','card');art.id='style-'+id;
  art.append(fig(0,id,example[1],true));
  const holder=el('div','','card-body');holder.append(el('p',date,'date'),el('h3',name),el('p',desc));
  const ul=el('ul','','cue');for(const c of cues.split('|'))ul.append(el('li',c));holder.append(ul);
  const draw=btn('Намалювати з Turtle',()=>openStudio(id,name),'soft');
  draw.setAttribute('aria-label','Намалювати з Turtle: '+name);
  holder.append(draw);art.append(holder);$('cards').append(art);cardNodes.push([era,art]);
}
function filter(time){
  Array.from($('filters').children).forEach(b=>b.setAttribute('aria-pressed',String(b.textContent===time)));
  cardNodes.forEach(([era,node])=>node.hidden=time!=='Усі стилі'&&era!==time);
}
for(const time of times)$('filters').append(btn(time,()=>filter(time)));
filter(times[0]);
for(const s of STYLES)for(const i of [0,1]){
  const data=PHOTOS[s[0]+'-'+i]; if(!data)continue;
  const li=el('li');const a=el('a',s[6+i][1]);a.href=data.commons;
  const lic=el('a',data.license);lic.href=data.license_url;
  li.append(a,document.createTextNode(' · '+data.author+' · '),lic);
  $('credits').append(li);
}
const quiz=$('quiz-body');
let run=[],pos=0,correct=0,missed=[];
function shuffle(seq){
 const a=[...seq];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;
}
function focusTitle(node){node.tabIndex=-1;node.focus({preventScroll:true});}
function intro(){
 const d=el('div','','intro-quiz');d.append(el('h3','Готові роздивлятися?'),el('p','12 фото · 12 стилів · без таймера'));
 d.append(btn('Почати фототест',start));quiz.replaceChildren(d);
}
function start(){run=shuffle(STYLES);pos=0;correct=0;missed=[];question();}
function question(){
 const [id,name,,,desc,,example,challenge,reason,others]=run[pos];
 const wrap=el('div','','question-view');const pict=el('figure');
 const img=photo(id,1,'Фото архітектурного об’єкта для визначення стилю','quiz-picture');
 const caption=el('figcaption','Роздивись арки, матеріал і декор.');pict.append(img,caption);
 const box=el('div','','quiz-info'), p=el('progress');p.max=run.length;p.value=pos;p.setAttribute('aria-label','Пройдено запитань');
 const status=el('p','Запитання '+(pos+1)+' з '+run.length+' · Балів: '+correct,'date');
 const title=el('h3','Який це стиль?');const list=el('div','','choice-list');list.setAttribute('role','group');list.setAttribute('aria-label','Варіанти відповіді');
 const fb=el('p','','feedback');fb.hidden=true;fb.setAttribute('role','status');
 const next=btn(pos===run.length-1?'Показати результат':'Наступне фото',()=>{pos++;if(pos===run.length)result();else question();});next.hidden=true;
 const ordered=shuffle([name,...others.split('|').map(v=>v==='Ар-нуво'?'Модерн (ар-нуво)':v)]);let locked=false;
 for(const choice of ordered){
  const b=btn(choice,()=>{
    if(locked)return;locked=true;
    const ok=choice===name;
    if(ok)correct++;else missed.push([id,name]);
    for(const child of list.children){
     child.disabled=true;
     if(child.textContent===name)child.classList.add('ok');
     else if(child===b)child.classList.add('wrong');
    }
    fb.textContent=(ok?'Так, це ':'Правильна відповідь: ')+name+'. '+reason;
    caption.textContent=challenge[1];img.alt=challenge[1];
    fb.hidden=false;next.hidden=false;p.value=pos+1;
    status.textContent='Запитання '+(pos+1)+' з '+run.length+' · Балів: '+correct;
    next.focus({preventScroll:true});
  });
  list.append(b);
 }
 box.append(status,p,title,list,fb,next);wrap.append(pict,box);quiz.replaceChildren(wrap);focusTitle(title);
}
function result(){
 const d=el('div','','intro-quiz');const title=el('h3','Результат: '+correct+' / '+run.length);
 d.append(title,el('p',missed.length?'Ось стилі, до яких варто повернутися. Відкрий картку й порівняй її ознаки з фото, які тебе збили.':'Усі стилі впізнано! Спробуй знайти одну з цих ознак у будівлі поблизу.'));
 if(missed.length){
  const links=el('div','','actions');for(const [id,name] of missed){const a=softLink(name,'#style-'+id);a.addEventListener('click',()=>filter(times[0]));links.append(a);}d.append(links);
 }
 d.append(btn('Пройти ще раз',start));quiz.replaceChildren(d);focusTitle(title);
}
intro();
const studio=$('studio'), draw=$('draw');
const NS='http://www.w3.org/2000/svg';
let current=null, codePromise=null;
function svg(tag,attrs){const x=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))x.setAttribute(k,v);return x;}
function render(animate=true){
 draw.replaceChildren();
 if(!current)return;
 const shots=TURTLE[current].paths;const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
 const budget=3.2;const delayPer=budget/shots.length;
 for(let i=0;i<shots.length;i++){
  const seg=shots[i],points=seg.points.map(pt=>pt.join(',')).join(' ');
  const delay=i*delayPer;
  if(seg.fill){
   const filled=svg('polygon',{points,fill:seg.fill});
   if(animate&&!reduce){filled.classList.add('paint');filled.style.setProperty('--delay',(delay+.14)+'s');}
   draw.append(filled);
  }
  const edge=svg('polyline',{points,fill:'none',stroke:seg.color,'stroke-width':seg.width,'stroke-linecap':'round','stroke-linejoin':'round'});
  draw.append(edge);
  if(animate&&!reduce){
   const len=edge.getTotalLength();
   edge.style.setProperty('--d',Math.max(len,1));
   edge.style.setProperty('--t',Math.min(.45,Math.max(.09,len/280))+'s');
   edge.style.setProperty('--delay',delay+'s');edge.classList.add('stroke');
  }
 }
}
function openStudio(id,name){
 current=id;
 $('studio-title').textContent=name;$('studio-note').textContent=TURTLE[id].note;
 $('code').textContent='Завантаження коду…';$('code-wrap').open=false;
 $('copy').textContent='Копіювати код';
 $('download').href='python/'+id+'.py';$('download').download='turtle-'+id+'.py';
 codePromise=Promise.resolve(PYTHON_SOURCES[id]);
 codePromise.then(code=>{if(current===id)$('code').textContent=code;}).catch(()=>{if(current===id)$('code').textContent='Не вдалося показати код. Скористайся кнопкою завантаження .py.';});
 studio.showModal(); render(true);
}
$('studio-close').addEventListener('click',()=>studio.close());
$('replay').addEventListener('click',()=>render(true));$('finish-draw').addEventListener('click',()=>render(false));
$('copy').addEventListener('click',async()=>{
 try{const code=await codePromise;await navigator.clipboard.writeText(code);$('copy').textContent='Скопійовано';}
 catch{const selection=getSelection();if(selection){const range=document.createRange();range.selectNodeContents($('code'));selection.removeAllRanges();selection.addRange(range);}$('copy').textContent='Код виділено для копіювання';}
});
