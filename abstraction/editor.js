(()=>{
const el=id=>document.getElementById(id),code=el('python'),status=el('feedback'),play=el('execute'),reset=el('restore'),area=el('result'),drafts=new Map()
let frame,source,id,url,timer
function clear(){clearTimeout(timer);area.replaceChildren();frame=null;status.textContent=''}
function save(){
 drafts.set(id,code.value)
 URL.revokeObjectURL(url)
 el('download').href=url=URL.createObjectURL(new Blob([code.value],{type:'text/plain;charset=utf-8'}))
}
code.oninput=save
reset.onclick=()=>{code.value=source;save();clear()}
play.onclick=()=>{
 clear()
 const program=code.value
 frame=document.createElement('iframe')
 frame.title='Результат виконання Python'
 frame.sandbox='allow-scripts'
 frame.src='runner.html'
 frame.dataset.state='loading'
 status.textContent='Запускаємо Python…'
 area.append(frame)
 timer=setTimeout(()=>{clear();status.textContent='Час вичерпано. Перевірте інтернет і цикли у програмі.'},25000)
 function receive(e){
 if(!frame||e.source!==frame.contentWindow)return
 const m=e.data||{}
 if(m.ready&&frame.dataset.state==='loading'){frame.dataset.state='running';frame.contentWindow.postMessage(program,'*');status.textContent=''}
 if(m.out)status.textContent+=m.out
 if(m.done||m.error){clearTimeout(timer);status.textContent+=m.error||'Виконано ✓';frame.dataset.state=m.error?'error':'done'}
 }
 window.onmessage=receive
}
async function load(){
 clear()
 id=location.hash.slice(1)
 if(!/^0[1-9]$|^1[012]$/.test(id))return
 const key=id
 code.value=''
 code.disabled=play.disabled=reset.disabled=true
 try{
 const r=await fetch('code/'+key+'.py?v=19d8e00')
 if(!r.ok)throw Error()
 const s=await r.text()
 if(key!==id)return
 source=s;code.value=drafts.get(id)??source
 code.disabled=play.disabled=reset.disabled=false
 save()
 }catch{if(key===id)status.textContent='Код не завантажився. Оновіть сторінку.'}
}
addEventListener('hashchange',load);load()
})()
document.getElementById('edit-now').onclick=()=>document.getElementById('python').scrollIntoView({block:'center'})
