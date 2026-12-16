(()=>{
 const trigger=document.querySelector('[data-ap-open-code]')
 const open=document.createElement('button')
 open.className='ap-code-trigger'
 open.id='ap-edit'
 open.textContent='Редагувати й запускати'
 trigger.after(open)
 const box=document.createElement('dialog')
 box.id='ap-studio'
 box.innerHTML=`<header><strong>Редактор Python</strong><button id="ap-close">Закрити ×</button></header>
 <div class="ap-tools"><button id="ap-run">▶ Запустити код</button><button id="ap-stop" disabled>Зупинити</button><button id="ap-reset">Відновити зразок</button></div>
 <div class="ap-grid"><textarea aria-label="Код Python" wrap="off" spellcheck="false" autocapitalize="off"></textarea>
 <div><div id="ap-status" role="status"></div><div id="ap-art"></div></div></div>
 <div class="ap-tools"><button id="ap-copy">Копіювати код</button><a id="ap-save">Завантажити .py</a><a href="https://yepython.pp.ua/" target="_blank" rel="noopener">ЄPython ↗</a></div>
 <small>Зміни в редакторі зберігаються до оновлення сторінки.</small>`
 document.body.append(box)
 const get=id=>box.querySelector('#ap-'+id),code=box.querySelector('textarea'),status=get('status'),art=get('art'),drafts=new Map()
 let key,original,frame,timer,url,version=0,program
 function save(){
  drafts.set(key,code.value)
  URL.revokeObjectURL(url)
  get('save').href=url=URL.createObjectURL(new Blob([code.value],{type:'text/plain;charset=utf-8'}))
 }
 function stop(){
  clearTimeout(timer);art.replaceChildren();frame=null;get('stop').disabled=true;status.textContent=''
 }
 code.oninput=save
 get('close').onclick=()=>box.close()
 box.onclose=()=>{version++;stop()}
 addEventListener('hashchange',()=>box.close())
 get('stop').onclick=()=>{stop();status.textContent='Зупинено'}
 get('reset').onclick=()=>{stop();code.value=original;save()}
 get('copy').onclick=async()=>{
  try{await navigator.clipboard.writeText(code.value);get('copy').textContent='Скопійовано ✓';setTimeout(()=>get('copy').textContent='Копіювати код',1600)}
  catch{code.select();status.textContent='Скопіюйте виділений текст.'}
 }
 function disable(flag){
  for(const item of [code,get('run'),get('copy'),get('reset')])item.disabled=flag
  get('save').hidden=flag
 }
 open.onclick=async()=>{
  const token=++version,link=document.getElementById('download')
  key=link.href
  get('save').download=link.download
  code.value='';disable(true);box.showModal();box.scrollTop=0
  status.textContent='Завантажуємо код…'
  try{
   const u=new URL(key);u.searchParams.set('editor','2')
   const r=await fetch(u)
   if(!r.ok)throw Error()
   const s=await r.text()
   if(token!==version)return
   original=s;code.value=drafts.get(key)??s;save();disable(false);status.textContent='Натисніть «Запустити код», щоб побачити малюнок.'
  }catch{if(token===version)status.textContent='Не вдалося отримати код. Закрийте редактор і спробуйте ще раз.'}
 }
 get('run').onclick=()=>{
  stop();program=code.value
  const [,w,h]=program.match(/screen\.setup\((\d+),\s*(\d+)\)/)||[0,560,560]
  frame=document.createElement('iframe')
  frame.sandbox='allow-scripts';frame.title='Малюнок Turtle'
  frame.style.aspectRatio=w+'/'+h
  frame.src='../assets/paint.html?w='+w+'&h='+h
  frame.dataset.state='loading';art.append(frame);get('stop').disabled=false
  status.textContent='Запускаємо Python…'
  timer=setTimeout(()=>{stop();status.textContent='Час вичерпано. Перевірте інтернет і цикли в коді.'},25000)
 }
 addEventListener('message',e=>{
  if(!frame||e.source!==frame.contentWindow)return
  const m=e.data||{}
  if(m.ready&&frame.dataset.state==='loading'){frame.dataset.state='running';frame.contentWindow.postMessage(program,'*');status.textContent=''}
  if(m.out)status.textContent+=m.out
  if(m.done||m.error){
   clearTimeout(timer);status.textContent+=m.error||(program.includes('ontimer(')?'Анімація':'Виконано ✓')
   frame.dataset.state=m.error?'error':'done'
  }
 })
})()
