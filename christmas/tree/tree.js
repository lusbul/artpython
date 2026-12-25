// A bounded interpreter for the documented Python Turtle subset.
// Never executes arbitrary Python or accesses the network/filesystem.
const COLORS={blue:'#1766b5',gold:'#ffd74d',yellow:'#ffd74d',white:'#ffffff',black:'#172b3a',navy:'#142f46',orange:'#e5a436',red:'#b92b36',green:'#26745b',lightblue:'#87b9eb',gray:'#788997',grey:'#788997'};
const START='# POCHATOK PRYKRASY',END='# KINETS PRYKRASY';
function templateFile(type,code,size=120){return '# Art Python | '+type+'\nimport turtle\n\nscreen = turtle.Screen()\nscreen.setup('+String(size+40)+', '+String(size+40)+')\nscreen.bgcolor("#102B40")\nt = turtle.Turtle()\nt.hideturtle()\nt.speed(0)\n\n'+START+'\n'+code.trim()+'\n'+END+'\n\nscreen.mainloop()\n'}
function sourceBody(raw){if(typeof raw!=='string'||raw.length>12000)throw Error('Файл має містити не більше 12 000 символів.');raw=raw.replace(/\r\n?/g,'\n').replace(/^\uFEFF/,'');const a=raw.indexOf(START),b=raw.indexOf(END);if(a>=0||b>=0){if(a<0||b<=a)throw Error('Збережіть обидві позначки початку й кінця.');return raw.slice(a+START.length,b).trim()}return raw.trim()}
function stripComment(s){let q='';for(let i=0;i<s.length;i++){const c=s[i];if(q){if(c===q&&s[i-1]!=='\\')q=''}else if(c==='"'||c==="'")q=c;else if(c==='#')return s.slice(0,i)}return s}
function splitArgs(s){let depth=0,q='',start=0,out=[];for(let i=0;i<s.length;i++){const c=s[i];if(q){if(c===q&&s[i-1]!=='\\')q=''}else if(c==='"'||c==="'")q=c;else if(c==='(')depth++;else if(c===')')depth--;else if(c===','&&depth===0){out.push(s.slice(start,i).trim());start=i+1}}if(q||depth!==0)throw Error('Перевірте дужки та лапки.');if(s.slice(start).trim())out.push(s.slice(start).trim());return out}
function expr(s,vars){
 s=s.trim();if(/^(['"]).*\1$/.test(s)){const x=s.slice(1,-1);if(!/^(#[0-9a-f]{3,6}|[a-z]{1,20})$/i.test(x))throw Error('У рядках використовуйте тільки назви або HEX-коди кольорів.');return x}
 if(/^[a-z_]\w*$/i.test(s)&&Object.hasOwn(vars,s))return vars[s];
 const tokens=s.match(/\d+(?:\.\d*)?|\.\d+|[a-z_]\w*|[()+\-*/]/gi)||[];
 if(tokens.join('')!==s.replace(/\s/g,''))throw Error('Непідтримуваний вираз: '+s);
 let i=0;const val=()=>{const x=tokens[i++];if(x==='-'||x==='+'){const y=val();return x==='-'?-y:y}if(x==='('){const n=sum();if(tokens[i++]!==')')throw Error('Незакрита дужка.');return n}if(/^\d/.test(x||'')||/^\.\d/.test(x||''))return Number(x);if(x&&Object.hasOwn(vars,x)&&typeof vars[x]==='number')return vars[x];throw Error('Невідоме числове значення: '+(x||''))};
 const product=()=>{let n=val();while(tokens[i]==='*'||tokens[i]==='/'){const op=tokens[i++],v=val();n=op==='*'?n*v:n/v}return n};const sum=()=>{let n=product();while(tokens[i]==='+'||tokens[i]==='-'){const op=tokens[i++],v=product();n=op==='+'?n+v:n-v}return n};const n=sum();if(i!==tokens.length||!Number.isFinite(n)||Math.abs(n)>1e5)throw Error('Числовий вираз виходить за межі.');return n
}
function normalizeColor(c){if(typeof c!=='string')throw Error('Колір має бути текстом у лапках.');c=c.toLowerCase();if(/^#[0-9a-f]{6}$/.test(c))return c;if(/^#[0-9a-f]{3}$/.test(c))return '#'+c.slice(1).split('').map(x=>x+x).join('');if(COLORS[c])return COLORS[c];throw Error('Вкажіть HEX-колір, наприклад "#1766B5".')}
function compile(raw,limit=60){
 const body=sourceBody(raw);const lines=body.split('\n').map((s,i)=>({i:i+1,raw:stripComment(s.replace(/\t/g,'    '))})).filter(x=>x.raw.trim()).map(x=>({...x,indent:x.raw.match(/^ */)[0].length,s:x.raw.trim()}));
 if(lines.length>250)throw Error('Залиште до 250 рядків команд.');let instructions=0,ops=[],vars=Object.create(null),x=0,y=0,h=0,down=true,stroke='#fff',fill='#fff',width=1,capture=null;
 const number=v=>{if(typeof v!=='number'||!Number.isFinite(v))throw Error('Очікується число.');return v}
 function extent(px,py,pad=0){if(!Number.isFinite(px)||!Number.isFinite(py)||Math.abs(px)+pad>limit+.0001||Math.abs(py)+pad>limit+.0001)throw Error('Малюнок виходить за межі '+(limit*2)+'×'+(limit*2)+'. Поверніть узгоджені розміри.')}
 function point(nx,ny){number(nx);number(ny);if(down){extent(x,y,width/2);extent(nx,ny,width/2);ops.push({kind:'line',points:[[x,y],[nx,ny]],stroke,width})}if(capture){extent(nx,ny);capture.points.push([nx,ny])}x=nx;y=ny}
 function command(name,args){instructions++;if(instructions>1500||ops.length>3500)throw Error('Забагато команд. Спробуйте менші цикли.');
 const argc=(n,m=n)=>{if(args.length<n||args.length>m)throw Error('Перевірте кількість аргументів '+name+'().')};
 if(['penup','up','pu'].includes(name)){argc(0);down=false}
 else if(['pendown','down','pd'].includes(name)){argc(0);down=true}
 else if(['goto','setpos','setposition'].includes(name)){argc(2);point(number(args[0]),number(args[1]))}
 else if(['setheading','seth'].includes(name)){argc(1);h=number(args[0])%360}
 else if(['left','lt','right','rt'].includes(name)){argc(1);h+=(['left','lt'].includes(name)?1:-1)*number(args[0]);h%=360}
 else if(['forward','fd','backward','back','bk'].includes(name)){argc(1);const n=number(args[0])*(['forward','fd'].includes(name)?1:-1),rad=h*Math.PI/180;point(x+n*Math.cos(rad),y+n*Math.sin(rad))}
 else if(name==='pensize'||name==='width'){argc(1);width=number(args[0]);if(width<=0||width>12)throw Error('Товщина пера: від 1 до 12.')}
 else if(name==='color'){argc(1,2);stroke=normalizeColor(args[0]);fill=normalizeColor(args[1]??args[0])}
 else if(name==='pencolor'){argc(1);stroke=normalizeColor(args[0])}
 else if(name==='fillcolor'){argc(1);fill=normalizeColor(args[0])}
 else if(name==='dot'){argc(1,2);let r=number(args[0])/2;if(r<=0)throw Error('Діаметр має бути додатний.');extent(x,y,r);ops.push({kind:'dot',x,y,r,fill:normalizeColor(args[1]??stroke)})}
 else if(name==='begin_fill'){argc(0);if(capture)throw Error('Спочатку завершіть попередню заливку.');capture={points:[[x,y]],index:ops.length}}
 else if(name==='end_fill'){argc(0);if(!capture)throw Error('Перед end_fill() потрібна begin_fill().');if(capture.points.length>=3)ops.splice(capture.index,0,{kind:'polygon',points:capture.points,fill});capture=null}
 else if(name==='circle'){argc(1,2);const r=number(args[0]),arc=number(args[1]??360);if(!r||Math.abs(arc)>360)throw Error('Коло: радіус ненульовий, дуга до 360°.');const sign=r>0?1:-1,rad=h*Math.PI/180,cx=x-r*Math.sin(rad),cy=y+r*Math.cos(rad),ang=Math.atan2(y-cy,x-cx),steps=Math.max(1,Math.ceil(Math.abs(arc)/12));for(let j=1;j<=steps;j++){const theta=ang+sign*arc*Math.PI/180*j/steps;point(cx+Math.abs(r)*Math.cos(theta),cy+Math.abs(r)*Math.sin(theta))}h=(h+sign*arc)%360}
 else if(['hideturtle','showturtle','ht','st','speed'].includes(name)){}
 else throw Error('Команда t.'+name+'() не підтримується. Використайте команди Turtle із шаблону.');
 }
 function run(start,stop,indent){let i=start;while(i<stop){const row=lines[i];if(row.indent!==indent)throw Error('Перевірте відступи, рядок '+row.i+'.');if(++instructions>1500)throw Error('Забагато команд.');
 try{const loop=row.s.match(/^for ([A-Za-z_]\w*) in range\((.*)\):$/);if(loop){let j=i+1;while(j<stop&&lines[j].indent>indent)j++;if(j===i+1)throw Error('Потрібне тіло циклу.');const a=splitArgs(loop[2]).map(t=>number(expr(t,vars)));if(a.length<1||a.length>3||a.some(n=>!Number.isInteger(n)))throw Error('range() приймає цілі числа.');const min=a.length===1?0:a[0],max=a.length===1?a[0]:a[1],step=a[2]??1;if(step===0||Math.abs(max-min)/Math.abs(step)>80)throw Error('Цикл має містити не більше 80 повторів.');for(let z=min;step>0?z<max:z>max;z+=step){vars[loop[1]]=z;run(i+1,j,lines[i+1].indent)}i=j;continue}
 const assignment=row.s.match(/^([A-Za-z_]\w*)\s*=\s*(.+)$/);if(assignment){vars[assignment[1]]=expr(assignment[2],vars);i++;continue;}
 const call=row.s.match(/^t\.([a-z_]+)\s*\((.*)\)$/);if(!call)throw Error('Пишіть t.команда(...), змінну або for ... in range(...).');command(call[1],splitArgs(call[2]).map(s=>expr(s,vars)));i++;
 }catch(e){if(e.message.startsWith('Рядок '))throw e;throw Error('Рядок '+row.i+': '+e.message)}
 }}
 if(lines.length)run(0,lines.length,0);if(capture)throw Error('Завершіть заливку через t.end_fill().');if(!ops.length)throw Error('Малюнок порожній. Додайте команди малювання.');return {body,ops};
}
function treeDefinition(count){
 // 120 × 120 — одна прикраса, 10 одиниць — відстань між сусідніми прикрасами.
 let rows=5;while(rows*(rows+1)/2<count&&rows<10)rows++;
 const spacing=130,top=(rows-1)*65+145,bottom=-(rows-1)*65-95,maxW=(rows-1)*65+92;
 const shapes=[{outline:'#62492D',fill:'#886344',width:1,points:[[-30,bottom],[30,bottom],[30,bottom-58],[-30,bottom-58],[-30,bottom]]}];
 const commands=['# Стовбур','t.penup()','t.color("#62492D", "#886344")','t.goto(-30, '+bottom+')','t.begin_fill()','t.pendown()','t.goto(30, '+bottom+')','t.goto(30, '+(bottom-58)+')','t.goto(-30, '+(bottom-58)+')','t.goto(-30, '+bottom+')','t.end_fill()'];
 const colors=['#164C3A','#216452','#2D7B63','#398C6C','#4B9B7A'];
 const round=n=>Math.round(n);
 // Ярус малюємо багатокутником: вершина, розлогі гілки й нерівний нижній край.
 for(let r=rows-1;r>=0;r--){
   const cy=(rows-1)*65-r*spacing+25,half=r*65+92,tip=Math.min(top,cy+150);
   const points=[[0,tip],[-round(half*.57),cy+74],[-half,cy-36],[-round(half*.75),cy-24],[-round(half*.58),cy-68],[0,cy-55],[round(half*.58),cy-68],[round(half*.75),cy-24],[half,cy-36],[round(half*.57),cy+74],[0,tip]];
   shapes.push({outline:'#184D40',fill:colors[Math.min(4,Math.floor((rows-1-r)*5/rows))],width:2,points});
   commands.push('', '# Ярус '+(r+1),'t.penup()','t.color("#184D40", "'+colors[Math.min(4,Math.floor((rows-1-r)*5/rows))]+'")','t.pensize(2)','t.goto('+points[0].join(', ')+')','t.begin_fill()','t.pendown()');
   points.slice(1).forEach(p=>commands.push('t.goto('+p.join(', ')+')'));commands.push('t.end_fill()');
 }
 const code=commands.join('\n')+'\n';
 // Спочатку прикраси розподіляються рівномірно, а потім заповнюють проміжки.
 const pool=[];for(let row=0;row<rows;row++)for(let k=0;k<=row;k++)pool.push({x:(k-row/2)*spacing,y:(rows-1)*65-row*spacing+25});
 const slots=[];while(pool.length){let best=0,bestScore=-Infinity;for(let i=0;i<pool.length;i++){const p=pool[i],score=slots.length?Math.min(...slots.map(q=>Math.hypot(p.x-q.x,p.y-q.y))):-Math.hypot(p.x,p.y);if(score>bestScore){best=i;bestScore=score}}slots.push(pool.splice(best,1)[0])}
 const extent=Math.ceil(Math.max(maxW+35,Math.abs(bottom-58)+35,top+42));
 return {rows,slots,extent,code,shapes,ops:compile(code,extent).ops};
}

const TEMPLATES={"snowman":{"name":"Сніговик","icon":"⛄","task":"Змініть колір шарфа і ґудзиків. Додайте орнамент синім і жовтим.","code":"BLUE = \"#1766B5\"\nYELLOW = \"#FFD74D\"\nWHITE = \"#FDFDF5\"\n# Нижня та верхня кульки сніговика\nt.penup()\nt.goto(0, -30)\nt.dot(54, WHITE)\nt.goto(0, 9)\nt.dot(38, WHITE)\n# Оченята\nt.goto(-7, 14)\nt.dot(4, \"#142F46\")\nt.goto(7, 14)\nt.dot(4, \"#142F46\")\n# Ніс\nt.goto(0, 7)\nt.dot(6, \"#E5A436\")\n# Синій шарф\nt.color(BLUE)\nt.pensize(8)\nt.goto(-28, -8)\nt.pendown()\nt.goto(22, -8)\nt.penup()\nt.goto(17, -8)\nt.pendown()\nt.goto(26, -29)\n# Жовті ґудзики\nt.penup()\nfor i in range(3):\n    t.goto(0, -19-i*9)\n    t.dot(6, YELLOW)\n# Шапочка\nt.color(BLUE, BLUE)\nt.goto(-18, 26)\nt.begin_fill()\nt.pendown()\nt.goto(-14, 46)\nt.goto(14, 46)\nt.goto(18, 26)\nt.goto(-18, 26)\nt.end_fill()\nt.penup()\nt.goto(0, 48)\nt.dot(12, YELLOW)"},"ball":{"name":"Куля","icon":"🔵","task":"Створіть візерунок для синьої кульки. Змініть колір ліній або кількість крапок.","code":"BLUE = \"#1766B5\"\nYELLOW = \"#FFD74D\"\nt.penup()\nt.goto(0, -2)\nt.dot(90, BLUE)\n# Золотий обідок\nt.goto(0, -47)\nt.setheading(0)\nt.pencolor(YELLOW)\nt.pensize(3)\nt.pendown()\nt.circle(45)\nt.penup()\n# Декоративні крапки\nfor i in range(7):\n    t.goto(-30 + i*10, 0)\n    t.dot(7, YELLOW)\nfor i in range(5):\n    t.goto(-20 + i*10, 17)\n    t.dot(5, \"#FFF2BA\")\n    t.goto(-20 + i*10, -17)\n    t.dot(5, \"#FFF2BA\")\n# Кріплення кульки\nt.goto(0, 49)\nt.dot(12, YELLOW)"},"star":{"name":"Зірка","icon":"⭐","task":"Оформіть зірку у синьо-жовтих кольорах. Додайте крапки або змініть обведення.","code":"BLUE = \"#1766B5\"\nYELLOW = \"#FFD74D\"\nt.penup()\nt.goto(0, 48)\nt.setheading(-72)\nt.pensize(3)\nt.color(BLUE, YELLOW)\nt.pendown()\nt.begin_fill()\nfor i in range(5):\n    t.forward(34)\n    t.left(72)\n    t.forward(34)\n    t.right(144)\nt.end_fill()\nt.penup()\nt.goto(0, 0)\nt.dot(22, BLUE)\nt.dot(10, \"#FFF2BA\")"},"garland":{"name":"Гірлянда","icon":"💡","task":"Задайте свій ритм синіх і жовтих лампочок. Змініть їхні кольори, не змінюючи розміри прикраси.","code":"BLUE = \"#1766B5\"\nYELLOW = \"#FFD74D\"\n# Дріт гірлянди\nt.penup()\nt.goto(-47, 25)\nt.color(\"#E6DDB9\")\nt.pensize(4)\nt.pendown()\nt.goto(-23, 1)\nt.goto(0, -12)\nt.goto(23, 1)\nt.goto(47, 25)\n# Лампочки\nt.penup()\nt.goto(-42, 11)\nt.dot(16, BLUE)\nt.goto(-22, -11)\nt.dot(16, YELLOW)\nt.goto(0, -26)\nt.dot(16, BLUE)\nt.goto(22, -11)\nt.dot(16, YELLOW)\nt.goto(42, 11)\nt.dot(16, BLUE)\n# Святкові відблиски\nfor i in range(3):\n    t.goto(-24+i*24, 30)\n    t.dot(6, YELLOW)"},"gift":{"name":"Подарунок","icon":"🎁","task":"Змініть кольори пакунка, стрічки або додайте власний орнамент.","code":"BLUE = \"#1766B5\"\nYELLOW = \"#FFD74D\"\nt.penup()\nt.goto(-42, -42)\nt.color(YELLOW, BLUE)\nt.pensize(3)\nt.begin_fill()\nt.pendown()\nt.goto(42, -42)\nt.goto(42, 26)\nt.goto(-42, 26)\nt.goto(-42, -42)\nt.end_fill()\nt.penup()\nt.goto(0, -42)\nt.color(YELLOW)\nt.pensize(10)\nt.pendown()\nt.goto(0, 26)\nt.penup()\nt.goto(-42, 0)\nt.pendown()\nt.goto(42, 0)\nt.penup()\nt.goto(-15, 37)\nt.dot(22, YELLOW)\nt.goto(15, 37)\nt.dot(22, YELLOW)\nt.goto(0, 27)\nt.dot(14, YELLOW)"},"snowflake":{"name":"Сніжинка","icon":"❄️","task":"Змініть довжину одного променя, колір чи візерунок. Збережіть 120 × 120.","code":"BLUE = \"#87B9EB\"\nYELLOW = \"#FFD74D\"\nt.color(BLUE)\nt.pensize(4)\nfor i in range(6):\n    t.penup()\n    t.goto(0, 0)\n    t.setheading(i*60)\n    t.pendown()\n    t.forward(47)\n    t.backward(14)\n    t.left(35)\n    t.forward(13)\n    t.backward(13)\n    t.right(70)\n    t.forward(13)\nt.penup()\nt.goto(0, 0)\nt.dot(19, YELLOW)"},"bell":{"name":"Дзвіночок","icon":"🔔","task":"Оформіть дзвіночок: додайте смужки або змініть колір оздоблення.","code":"BLUE = \"#1766B5\"\nYELLOW = \"#FFD74D\"\nt.penup()\nt.goto(-41, -27)\nt.color(BLUE, YELLOW)\nt.pensize(3)\nt.begin_fill()\nt.pendown()\nt.goto(-27, -11)\nt.goto(-20, 29)\nt.goto(-9, 42)\nt.goto(9, 42)\nt.goto(20, 29)\nt.goto(27, -11)\nt.goto(41, -27)\nt.goto(-41, -27)\nt.end_fill()\nt.penup()\nt.goto(0, -40)\nt.dot(16, BLUE)\nt.goto(-29, -12)\nt.pensize(6)\nt.pendown()\nt.goto(29, -12)\nt.penup()\nt.goto(0, 49)\nt.dot(10, BLUE)"},"mitten":{"name":"Рукавичка","icon":"🧤","task":"Створіть власний орнамент на рукавичці, змініть колір або кількість крапок.","code":"BLUE = \"#1766B5\"\nYELLOW = \"#FFD74D\"\nt.penup()\nt.goto(-26, -42)\nt.color(YELLOW, BLUE)\nt.pensize(3)\nt.begin_fill()\nt.pendown()\nt.goto(26, -42)\nt.goto(26, 30)\nt.goto(15, 47)\nt.goto(-12, 47)\nt.goto(-23, 34)\nt.goto(-23, 8)\nt.goto(-36, 21)\nt.goto(-48, 14)\nt.goto(-43, 0)\nt.goto(-26, -21)\nt.goto(-26, -42)\nt.end_fill()\nt.penup()\nt.goto(-26, -27)\nt.color(YELLOW)\nt.pensize(7)\nt.pendown()\nt.goto(26, -27)\nt.penup()\nfor i in range(5):\n    t.goto(-16+i*8, 10)\n    t.dot(5, YELLOW)\n    t.goto(-16+i*8, 0)\n    t.dot(5, YELLOW)"}};
const API="https://pohon-turtle-tree.lus0561.chatgpt.site";

const $=id=>document.getElementById(id), NS='http://www.w3.org/2000/svg';
const valid=x=>/^[a-f0-9]{48}$/.test(x||'');
let group='',teacher='',device='',mode='snowman',works=[],localWorks=[],drawing=null,busy=false,connected=false,poll=null;
let drafts={};try{const saved=JSON.parse(localStorage.getItem('pohon-turtle-drafts-v1')||'{}');if(saved&&typeof saved==='object')for(const k of Object.keys(TEMPLATES)){if(typeof saved[k]==='string'&&saved[k].length<=12000)drafts[k]=saved[k]}}catch{}
function saveDrafts(){try{localStorage.setItem('pohon-turtle-drafts-v1',JSON.stringify(drafts))}catch{}}
const params=new URLSearchParams(location.hash.slice(1));group=params.get('group')||'';teacher=params.get('teacher')||'';
function randomToken(){return Array.from(crypto.getRandomValues(new Uint8Array(24)),v=>v.toString(16).padStart(2,'0')).join('')}
try{device=localStorage.getItem('pohon-turtle-device')||'';if(!valid(device)){device=randomToken();localStorage.setItem('pohon-turtle-device',device)}}catch{device=randomToken()}
if(!valid(teacher))teacher='';if(!valid(group)&&!(group==='legacy'&&teacher))group='';
let roundState=null,rounds=[],groupBusy=false;let legacyLink='';try{legacyLink=localStorage.getItem('pohon-archive-link')||''}catch{}
let revisionToken='';
function ownTokens(){let arr=[];try{arr=JSON.parse(localStorage.getItem('pohon-turtle-history-v1:'+group)||'[]')}catch{}return [...new Set([device,...(Array.isArray(arr)?arr:[])].filter(valid))].slice(0,55)}
function rememberToken(token){try{localStorage.setItem('pohon-turtle-history-v1:'+group,JSON.stringify([...new Set([token,...ownTokens()])].slice(0,55)))}catch{}}
let retryDraft=null;try{const v=JSON.parse(localStorage.getItem('pohon-turtle-unsent-v2')||'null');if(v&&valid(v.token)&&typeof v.fingerprint==='string')retryDraft=v;}catch{}
async function ornamentToken(g,k,body){
 const raw=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(g+'\n'+k+'\n'+body));
 const fingerprint=Array.from(new Uint8Array(raw),x=>x.toString(16).padStart(2,'0')).join('');
 if(retryDraft?.fingerprint===fingerprint)return retryDraft.token;
 retryDraft={fingerprint,token:randomToken()};try{localStorage.setItem('pohon-turtle-unsent-v2',JSON.stringify(retryDraft))}catch{}
 return retryDraft.token;
}
function e(tag,attrs={},text){const n=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,String(v));if(text!==undefined)n.textContent=text;return n}
function paint(parent,ops){for(const o of ops){if(o.kind==='dot'){parent.append(e('circle',{cx:o.x,cy:o.y,r:o.r,fill:o.fill}));}else if(o.kind==='polygon'){parent.append(e('polygon',{points:o.points.map(p=>p.join(',')).join(' '),fill:o.fill}));}else if(o.kind==='line'){parent.append(e('polyline',{points:o.points.map(p=>p.join(',')).join(' '),fill:'none',stroke:o.stroke,'stroke-width':o.width,'stroke-linecap':'round','stroke-linejoin':'round'}));}}}
function sample(svg,ops){svg.replaceChildren();svg.setAttribute('viewBox','-60 -60 120 120');const g=e('g',{transform:'scale(1,-1)'});paint(g,ops);svg.append(g);}
function saveFile(name,text,type='text/plain;charset=utf-8'){let a=document.createElement('a'),u=URL.createObjectURL(new Blob([text],{type}));a.href=u;a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),3000)}
function setStatus(text,kind=''){const s=$('status');s.textContent=text;s.className='status '+kind;}
function setRoomStatus(text,kind=''){const s=$('roomStatus');s.textContent=text;s.className='status '+kind}
function editorChanged(){drafts[mode]=$('code').value;saveDrafts();drawing=null;$('send').disabled=true;setStatus('Код змінено. Натисніть «Перевірити малюнок».');}
function select(kind){if(!TEMPLATES[kind])return;if(kind!==mode)revisionToken='';mode=kind;document.querySelectorAll('.choice').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.kind===kind)));$('code').value=drafts[kind]??templateFile(TEMPLATES[kind].name,TEMPLATES[kind].code);$('task').textContent=TEMPLATES[kind].task;verify(false);}
function verify(notify=true){try{drawing=compile($('code').value);sample($('preview'),drawing.ops);$('send').disabled=busy||!!group&&(!connected||!roundState?.open);$('send').textContent=revisionToken?'Надіслати виправлену прикрасу':group?'Надіслати прикрасу викладачці':'Додати прикрасу на пробну ялинку';if(notify)setStatus('Малюнок готовий! Розміри 120 × 120 збережено.','good');else setStatus('Змініть код або завантажте свій .py.');return true}catch(x){drawing=null;$('preview').replaceChildren();$('send').disabled=true;setStatus(x.message,'bad');return false}}
function createCards(){for(const [id,v] of Object.entries(TEMPLATES)){const b=document.createElement('button');b.type='button';b.className='choice';b.dataset.kind=id;b.setAttribute('aria-pressed','false');const svg=e('svg',{'aria-hidden':'true'});sample(svg,compile(v.code).ops);const label=document.createElement('span');label.textContent=v.name;b.append(svg,label);b.onclick=()=>{revisionToken='';select(id)};$('choices').append(b)}}
function renderTree(){
 const entries=group?works:localWorks;const def=treeDefinition(entries.length);const svg=$('tree');svg.replaceChildren();svg.setAttribute('viewBox',[-def.extent,-def.extent,def.extent*2,def.extent*2].join(' '));
 // The branches are generated from the same Turtle commands as the downloadable Python tree.
 const bg=e('rect',{x:-def.extent,y:-def.extent,width:def.extent*2,height:def.extent*2,fill:'#102b40',rx:20});svg.append(bg);const g=e('g',{transform:'scale(1,-1)'});paint(g,def.ops);
 entries.forEach((entry,i)=>{const slot=def.slots[i];if(!slot)return;const item=e('g',{transform:'translate('+slot.x+','+slot.y+')'});if(entry.mine){item.append(e('rect',{x:-61,y:-61,width:122,height:122,rx:17,fill:'#ffffff0a',stroke:'#ffe284','stroke-width':3,'stroke-dasharray':'7 5'}))}paint(item,entry.ops);item.append(e('title',{},TEMPLATES[entry.kind]?.name+(entry.mine?' — моя прикраса':'')+' №'+entry.id));g.append(item)});svg.append(g);
 // Labels are outside the flipped Turtle coordinate layer.
 for(const [i,entry] of entries.entries()){if(!entry.mine)continue;const s=def.slots[i];if(s)svg.append(e('text',{x:s.x,y:-s.y+72,'text-anchor':'middle',fill:'#fff2b4','font-size':16,'font-weight':'700'},'Остання моя №'+entry.id))}
 $('count').textContent=entries.length+' '+(entries.length===1?'прикраса':entries.length>=2&&entries.length<=4?'прикраси':'прикрас');
 $('treeIntro').textContent=entries.length?'Кожна прикраса намальована завантаженим кодом Turtle.':(teacher?'Поки немає прийнятих прикрас.':'Поки ялинка без прикрас. Твоя робота може стати першою.');
}
function renderMode(){
 const staff=!!group&&!!teacher;
 document.body.classList.toggle('teacher-mode',staff);
 $('moderationPanel').hidden=!staff;
 $('headerText').textContent=staff?'Режим викладачки · приймайте учнівські прикраси та переглядайте спільну ялинку.':'Створи свою прикрасу за допомогою Python Turtle. Синьо-жовті барви, один розмір, одна ялинка для всієї групи.';
 $('roomEntry').hidden=!!group;$('teacherControls').hidden=!staff;
 $('roomTitle').textContent=group?(roundState?.title||'Спільна ялинка'):'Пробна ялинка на цьому пристрої';
 $('send').textContent=group?'Надіслати прикрасу викладачці':'Додати прикрасу на пробну ялинку';
 if(!group)setRoomStatus('Для спільної ялинки відкрийте групове посилання від викладача. Тут можна потренуватися.');
 renderTree();
}
async function req(path,body,extra={}){
 const r=await fetch(API+path,{method:body?'POST':'GET',headers:{Authorization:'Bearer '+group,'X-Participant-Token':device,...(teacher?{'X-Teacher-Token':teacher}:{}),...(body?{'Content-Type':'application/json'}:{}),...extra},body:body?JSON.stringify(body):undefined,cache:'no-store',credentials:'omit'});const data=await r.json();if(!r.ok)throw Error(data.error||'Не вдалося під’єднатися.');return data
}
let modBusy=false;
function modStatus(text,kind=''){const x=$('moderationStatus');x.textContent=text;x.className='status '+kind;}
function renderPending(rows){
 const list=$('pendingList');list.replaceChildren();$('pendingCount').textContent=rows.length+' очікують';
 if(!rows.length){const empty=document.createElement('div');empty.className='mod-empty';empty.textContent='Поки немає нових прикрас. Вони з’являться тут після надсилання учнями.';list.append(empty);return}
 for(const row of rows){
  const card=document.createElement('article');card.className='mod-card';
  const svg=e('svg',{'aria-label':TEMPLATES[row.kind]?.name||'Прикраса','role':'img'});sample(svg,row.ops);
  const content=document.createElement('div'),h=document.createElement('h3');h.textContent=(TEMPLATES[row.kind]?.name||'Прикраса')+' №'+row.id;
  const btn=document.createElement('button');btn.className='primary';btn.textContent='Прийняти';
  const rev=document.createElement('button');rev.className='revise';rev.textContent='На доопрацювання';
  const decide=async action=>{if(modBusy)return;modBusy=true;btn.disabled=rev.disabled=true;try{const data=await req('/api/moderation',{id:row.id,revision:row.revision,action},{'X-Teacher-Token':teacher});works=data.works;renderTree();renderPending(data.pending);modStatus(action==='revise'?'Прикрасу повернуто на доопрацювання.':'Прикрасу прийнято. Вона вже на ялинці.','good')}catch(err){modStatus(err.message,'bad')}finally{modBusy=false;btn.disabled=rev.disabled=false;refresh()}};
  btn.onclick=()=>decide('approve');rev.onclick=()=>decide('revise');
  content.append(h,btn,rev);card.append(svg,content);list.append(card);
 }
}
async function refreshReturned(){
 const tokens=ownTokens(),data=await req('/api/my-status',{tokens}),rows=data.returned||[],panel=$('returnedPanel'),list=$('returnedList');
 panel.hidden=!rows.length;list.replaceChildren();
 for(const row of rows){
  const token=tokens[row.index];if(!valid(token)||!TEMPLATES[row.kind])continue;
  const reason=document.createElement('p');reason.className='muted';reason.textContent=row.reason||'Викладачка повернула роботу. Змініть прикрасу.';const btn=document.createElement('button');btn.type='button';btn.textContent='Виправити '+TEMPLATES[row.kind].name.toLowerCase()+' №'+row.id;
  btn.onclick=()=>{select(row.kind);revisionToken=token;$('code').value=row.code;drafts[row.kind]=row.code;saveDrafts();verify(true);setStatus('Виправте код і надішліть прикрасу на повторну перевірку.');$('send').textContent='Надіслати виправлену прикрасу';$('code').focus?.()};
  list.append(reason,btn);
 }
}
function timeText(round){
 if(!round)return 'Перевіряємо стан приймання…';
 if(round.legacy)return 'Архів: приймання завершено. Ялинка доступна для перегляду.';
 const left=Math.max(0,round.closesAt-Date.now());if(!round.open||!left)return 'Приймання закрито. Перегляд ялинки доступний.';
 const mins=Math.ceil(left/60000);
 return 'Приймання відкрите ще '+mins+' хв. (до '+new Date(round.closesAt).toLocaleTimeString('uk-UA',{hour:'2-digit',minute:'2-digit'})+').';
}
function paintWindow(){
 $('acceptanceStatus').textContent=group?timeText(roundState):'Пробна ялинка: роботи не надсилаються викладачці.';
 $('send').disabled=busy||!drawing||!!group&&(!connected||!roundState?.open||roundState.closesAt<=Date.now());
 if(teacher){for(const id of ['openHour','extendHour','closeNow'])$(id).disabled=groupBusy||!roundState||roundState.legacy;$('copyJoin').disabled=group==='legacy'&&!legacyLink;}
}
function paintRounds(){
 const sel=$('roundSelect');const current=roundState?.legacy?'legacy':group;
 sel.replaceChildren(...rounds.map(r=>{const opt=document.createElement('option');opt.value=r.group;opt.textContent=r.title+(r.open?' · відкрита':' · архів / закрита');return opt}));
 sel.value=current;paintWindow();
}
async function loadRounds(){if(!teacher)return;const d=await req('/api/sessions');rounds=d.rounds||[];paintRounds()}
async function teacherAction(action){
 if(groupBusy)return;groupBusy=true;paintWindow();
 try{
  const body=action==='create'?{action,title:$('newGroupName').value.trim()}:{action,group,minutes:60};
  const d=await req('/api/sessions',body);rounds=d.rounds||[];if(action==='create'){$('newGroupName').value='';join(d.selected,teacher);modStatus('Створено нову чисту ялинку. Відкрийте приймання на годину.','good')}else{roundState=rounds.find(r=>r.group===group)||roundState;modStatus(timeText(roundState),'good');paintRounds();await refresh()}
 }catch(e){modStatus(e.message,'bad')}finally{groupBusy=false;paintWindow()}
}
async function refresh(){if(!group||busy||modBusy)return;const selected=group;try{
 const data=await req('/api/tree');if(group!==selected)return;works=data.works;connected=true;roundState=data.round||null;
 if(roundState?.legacy&&valid(group)){legacyLink=group;try{localStorage.setItem('pohon-archive-link',group)}catch{}}
 $('roomTitle').textContent=roundState?.title||'Спільна ялинка';
 setRoomStatus(data.reviseMine?(data.reasonMine||'Останню прикрасу повернуто на доопрацювання.'):data.pendingMine?'Прикрасу надіслано. Очікуйте підтвердження викладачки; після нього вона з’явиться на ялинці.':timeText(roundState),'good');
 renderTree();paintWindow();
 if(teacher){try{const mod=await req('/api/moderation');if(group===selected){renderPending(mod.pending);await loadRounds()}}catch(err){modStatus('Не вдалося отримати нові прикраси. '+err.message,'bad')}}else{try{await refreshReturned()}catch{}}
 }catch(err){connected=false;paintWindow();setRoomStatus('Не вдалося оновити спільну ялинку. '+err.message,'bad')}}
function join(newGroup,newTeacher=''){if(!valid(newGroup)&&!(newGroup==='legacy'&&valid(newTeacher))){setRoomStatus('Вставте групове посилання або код.','bad');return}group=newGroup;teacher=valid(newTeacher)?newTeacher:'';roundState=null;works=[];connected=false;revisionToken='';location.hash='group='+group+(teacher?'&teacher='+teacher:'');$('joinInput').value='';renderMode();paintWindow();refresh();clearInterval(poll);poll=setInterval(refresh,6000)}
$('roundSelect').onchange=()=>join($('roundSelect').value,teacher);
$('createGroup').onclick=()=>teacherAction('create');
$('openHour').onclick=()=>teacherAction('open');$('extendHour').onclick=()=>teacherAction('extend');$('closeNow').onclick=()=>teacherAction('close');
setInterval(paintWindow,1000);
$('join').onclick=()=>{let input=$('joinInput').value.trim();try{const u=new URL(input);input=new URLSearchParams(u.hash.slice(1)).get('group')||input}catch{}join(input)};
$('refresh').onclick=refresh;
$('code').addEventListener('input',editorChanged);
$('verify').onclick=()=>verify(true);
$('restore').onclick=()=>{delete drafts[mode];saveDrafts();select(mode);setStatus('Повернули початковий шаблон.');};
$('download').onclick=()=>{if(!verify(false))return;saveFile('prykrasa-'+mode+'.py',templateFile(TEMPLATES[mode].name,drawing.body))};
$('upload').onchange=async()=>{const file=$('upload').files[0];if(!file)return;if(!/\.py$/i.test(file.name)||file.size>48000){setStatus('Оберіть файл Python (.py) до 48 КБ.','bad');return;}try{$('code').value=await file.text();drafts[mode]=$('code').value;saveDrafts();verify(true)}catch(e){setStatus('Не вдалося прочитати файл.','bad')}finally{$('upload').value=''}};
$('send').onclick=async()=>{
 if(teacher||busy||!verify(false))return;
 if(group&&(!roundState?.open||roundState.closesAt<=Date.now())){setStatus('Приймання закрито. Очікуйте, поки викладачка відкриє ялинку.','bad');paintWindow();return;}
 if(!group){if(localWorks.length>=55){setStatus('Пробна ялинка вже заповнена.','bad');return;}localWorks.push({id:localWorks.length+1,kind:mode,ops:drawing.ops,mine:true});renderTree();setStatus('Прикрасу додано до пробної ялинки. Можна створити ще одну.','good');$('send').textContent='Додати ще одну прикрасу';return;}
 busy=true;$('send').disabled=true;setStatus('Надсилаємо прикрасу викладачці…');
 try{
  // Кожне нове надсилання має власний випадковий ідентифікатор, а повтор
  // невдалої спроби використовує той самий, щоб не створити дубліката.
  const token=revisionToken||await ornamentToken(group,mode,drawing.body);
  const data=await req('/api/tree',{kind:mode,code:drawing.body},{'X-Participant-Token':token});
  rememberToken(token);device=token;revisionToken='';try{localStorage.setItem('pohon-turtle-device',device);localStorage.removeItem('pohon-turtle-unsent-v2')}catch{}retryDraft=null;
  works=data.works;renderTree();const mine=works.find(v=>v.mine);roundState=data.round||roundState; if(data.reviseMine){revisionToken=token;setStatus(data.reasonMine||'Така прикраса вже є. Змініть її та надішліть знову.','bad');$('send').textContent='Надіслати виправлену прикрасу';await refreshReturned();}else{setStatus(data.pendingMine?'Прикрасу надіслано! Очікуйте підтвердження викладачки. Після підтвердження вона з’явиться на ялинці.':mine?'Готово! Прикраса на спільній ялинці.':'Прикрасу надіслано. Очікуйте підтвердження.','good');$('send').textContent='Надіслати ще одну прикрасу';}
 }
 catch(e){setStatus(e.message,'bad')}finally{busy=false;paintWindow()}
};
$('treeCode').onclick=()=>{const n=group?works.length:localWorks.length;saveFile('yalynka-bez-prykras.py',blankTreePython(treeDefinition(n)))};
$('saveSvg').onclick=()=>{let svg=$('tree').cloneNode(true);svg.setAttribute('xmlns',NS);saveFile('pohon-yalynka.svg',new XMLSerializer().serializeToString(svg),'image/svg+xml;charset=utf-8')};
$('copyJoin').onclick=async()=>{try{await navigator.clipboard.writeText(location.origin+location.pathname+'#group='+ (group==='legacy'?legacyLink:group));setRoomStatus('Групове посилання скопійовано.','good')}catch{setRoomStatus('Скопіюйте адресу групової сторінки без параметра teacher.')}};
function treePython(def){
 const shapeRows=def.shapes.map(s=>'        ('+JSON.stringify(s.outline)+', '+JSON.stringify(s.fill)+', '+s.width+', '+JSON.stringify(s.points)+')').join(',\n');
 return 'def filled_polygon(t, outline, fill, width, points):\n    """Малює й зафарбовує один багатокутник."""\n    t.penup()\n    t.pensize(width)\n    t.color(outline, fill)\n    t.goto(*points[0])\n    t.pendown()\n    t.begin_fill()\n    for point in points[1:]:\n        t.goto(*point)\n    t.end_fill()\n\n\ndef draw_tree(t):\n    # Перший багатокутник — стовбур, решта — яруси гілок.\n    layers = [\n'+shapeRows+'\n    ]\n    for outline, fill, width, points in layers:\n        filled_polygon(t, outline, fill, width, points)\n\n';
}
function blankTreePython(def){
 const span=def.extent+25,size=Math.min(960,def.extent*2+50);
 return '# Ялинка без прикрас · Art Python\n# Малюємо стовбур та яруси гілок за допомогою Turtle.\n\nimport turtle\n\n'+treePython(def)+'def main():\n    screen = turtle.Screen()\n    screen.setup('+size+', '+size+')\n    screen.setworldcoordinates(-'+span+', -'+span+', '+span+', '+span+')\n    screen.bgcolor("#102B40")\n    screen.tracer(0, 0)\n    t = turtle.Turtle()\n    t.hideturtle()\n    t.speed(0)\n    draw_tree(t)\n    screen.update()\n    screen.mainloop()\n\nif __name__ == "__main__":\n    main()\n';
}
function combinedPython(entries){
 const def=treeDefinition(entries.length),span=def.extent+25,windowSize=Math.min(960,def.extent*2+50);
 const indent=body=>body.trimEnd().split('\n').map(line=>line?'    '+line:'').join('\n');
 const palette=JSON.stringify(COLORS,null,4);
 let content='# Спільна різдвяна ялинка групи «Погонь»\n# Art Python · усі прикраси з учнівських програм Turtle\n# Розмір кожної прикраси: 120 × 120, без масштабування.\n\nimport turtle\n\nPALETTE = '+palette+'\n\n';
 content+=treePython(def);
 content+="# Кожна прикраса має власний початок координат.\n# Цей адаптер переносить лише координати goto(), не змінюючи масштаб.\nclass MovedTurtle:\n    def __init__(self, pen, x, y):\n        self.pen = pen\n        self.x = x\n        self.y = y\n        pen.penup()\n        pen.goto(x, y)\n        pen.setheading(0)\n        pen.color(\"#ffffff\")\n        pen.pensize(1)\n        pen.pendown()\n\n    def goto(self, x, y):\n        self.pen.goto(self.x + x, self.y + y)\n\n    setpos = goto\n    setposition = goto\n\n    # Назви кольорів у редакторі й Turtle мають однакове значення.\n    def color(self, *colors):\n        return self.pen.color(*(PALETTE.get(c.lower(), c) for c in colors))\n\n    def pencolor(self, color):\n        return self.pen.pencolor(PALETTE.get(color.lower(), color))\n\n    def fillcolor(self, color):\n        return self.pen.fillcolor(PALETTE.get(color.lower(), color))\n\n    def dot(self, size, *colors):\n        return self.pen.dot(size, *(PALETTE.get(c.lower(), c) for c in colors))\n\n    def __getattr__(self, name):\n        return getattr(self.pen, name)\n\n";
 entries.forEach((w,i)=>{content+='# Прикраса №'+w.id+' · '+(TEMPLATES[w.kind]?.name||w.kind)+'\ndef ornament_'+String(i+1).padStart(2,'0')+'(t):\n'+indent(sourceBody(w.code))+'\n\n'});
 content+='def main():\n    screen = turtle.Screen()\n    screen.setup('+windowSize+', '+windowSize+')\n    screen.setworldcoordinates(-'+span+', -'+span+', '+span+', '+span+')\n    screen.title("Спільна ялинка · Погонь")\n    screen.bgcolor("#102B40")\n    screen.tracer(0, 0)\n    pen = turtle.Turtle()\n    pen.hideturtle()\n    pen.speed(0)\n\n    draw_tree(pen)\n\n    # Розміщуємо учнівські прикраси на готовій ялинці.\n';
 entries.forEach((w,i)=>{const s=def.slots[i];content+='    ornament_'+String(i+1).padStart(2,'0')+'(MovedTurtle(pen, '+s.x+', '+s.y+'))  # №'+w.id+'\n'});
 content+='\n    screen.update()\n    screen.mainloop()\n\n\nif __name__ == "__main__":\n    main()\n';
 return content;
}
$('exportCode').onclick=async()=>{
 try{const data=await req('/api/export',null,{'X-Teacher-Token':teacher});saveFile('pohon-spilna-yalynka.py',combinedPython(data.works));setRoomStatus('Спільний Python-код підготовлено: окремі функції ялинки та всіх прикрас.','good')}
 catch(e){setRoomStatus(e.message,'bad')}
};

if(!teacher){createCards();select(mode)}renderMode();paintWindow();if(group){refresh();poll=setInterval(refresh,6000)}
