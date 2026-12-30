const $=id=>document.getElementById(id),root=$('root'),esc=v=>String(v??'').replace(/[&<>"']/g,x=>'&#'+x.charCodeAt(0)+';'),btn=(k,t,c='')=>'<button type="button" class="'+c+'" data-k="'+k+'">'+esc(t)+'</button>',grid=a=>'<div class="grid">'+a.join('')+'</div>',card=(t,v)=>'<article><h3>'+esc(t)+'</h3>'+v+'</article>',row=(a,b)=>'<div class="row"><small>'+esc(a)+'</small><bdi>'+esc(b)+'</bdi></div>',date=t=>new Date(t*1000).toLocaleString('fa-IR'),brand='<span id="logo"></span>آریانا'
let data,page=0,timeout
function toast(m){$('msg').textContent=m;clearTimeout(timeout);timeout=setTimeout(()=>$('msg').textContent='',5000)}
async function api(k,b={}){let r=await fetch('/api/'+k,{method:'POST',headers:{'Content-Type':'application/json','X-Panel':'1'},body:JSON.stringify(b)});if(r.status===401)login();if(!r.ok)throw Error(r.status===429?'کمی صبر کنید':(await r.json().catch(()=>({}))).detail||'خطا در اتصال');return r.json()}
function login(){data=null;page=0;root.innerHTML='<form><h1>'+brand+'</h1><p>مرکز مدیریت زیرساخت</p><label>نام کاربری<input id="user" dir="ltr" autocomplete="username" required></label><label>رمز عبور<input type="password" dir="ltr" id="pw" autocomplete="current-password" required></label><br><button class="primary" style="width:100%">ورود امن</button></form>';root.querySelector('form').onsubmit=async e=>{e.preventDefault();try{await api('login',{user:$('user').value,password:$('pw').value});await load()}catch(e){toast(e.message)}}}
async function load(){data=await api('data');render()}
const names=['داشبورد','سرورها','شبکه','VMware','میکروتیک','تونل‌ها','مسیر سرویس‌ها','گفت‌وگوی محلی','هشدارها','تاریخچه','مرکز تأیید','گزارش‌ها','کاربران']
const modes={vpn:'VPN آریانا',direct:'اینترنت مستقیم سرور',internal:'بدون خروجی خارجی',custom:'VPN با استثنای مستقیم'}
function render(){
let d=data,D=d.devices,alerts=[],cards=[],network=[],tunnels=[]
for(let [n,o] of Object.entries(D)){
let age=Math.floor((Date.now()-Date.parse(o.utc))/1000),fresh=age>=-30&&age<=600
if(!fresh)alerts.push(n+' • داده قدیمی یا ناموجود')
if(o.failed)alerts.push(n+' • '+o.failed)
if(o.default_route===false||o.active_defaults===0)alerts.push(n+' • مسیر پیش‌فرض ندارد')
let v=row('سن داده',o.utc?age+' ثانیه':'—')
if(o.cpu)v+=row('نسخه',o.version)+row('پردازنده',o.cpu)+row('حافظه آزاد',o.free_memory)+row('زمان کار',o.uptime)+row('NAT / Filter',o.nat+' / '+o.filters)
if(o.load)v+=row('بار ۱، ۵ و ۱۵ دقیقه',o.load.join(' / '))+row('رم مصرفی / کل (MiB)',o.ram.slice().reverse().join(' / '))+row('دیسک',o.disk)+'<progress max="100" value="'+parseInt(o.disk)+'"></progress>'
cards.push(card(n,v))
network.push(card(n,o.cpu?row('رابط فعال / کل',o.running+' / '+o.interfaces)+row('مسیرها',o.routes)+row('پیش‌فرض فعال',o.active_defaults)+row('ARP',o.arp)+row('دریافت / ارسال (بایت)',(o.rx_tx||[]).join(' / ')):row('مسیر پیش‌فرض',o.default_route?'دارد':'نامشخص')))
if(o.load)tunnels.push(card(n,row('VPN',o.vpn||o.vpn_services?.join(', '))+row('رابط‌ها',o.tunnels?.join(', '))+(o.tunnel_status?row('GRE · gre1',o.tunnel_status.gre1)+row('SSH · tun1',o.tunnel_status.tun1):'')))
}
let services=Object.entries(d.services).map(([k,v])=>{if(!v.startsWith('Up ')&&v!='active'||v.includes('unhealthy'))alerts.push(k+' • '+v);return row(k,v)}).join('')
let watch=d.watch||{},hist=watch.history||[],daily=watch.daily||[]
if(!watch.ts||Date.now()/1000-watch.ts>180)alerts.push('پایش مرکزی به‌روز نیست')
for(let a of watch.active||[])if(!alerts.some(x=>x.includes(a.k.split('/').pop())))alerts.push(a.k+' • '+a.detail)
let metrics=card('پایش مرکزی',row('آخرین بررسی',watch.ts?date(watch.ts):'—')+row('CPU / RAM / Disk (%)',[watch.cpu,watch.ram,watch.disk].join(' / '))+row('صف تلگرام در زمان پایش',watch.pending))
let incidents=card('تاریخچه رخدادها',hist.map(a=>row(date(a.opened),a.k)+row(a.closed?'بازیابی '+date(a.closed):'فعال',a.detail)+'<hr>').join('')||'بدون رخداد')
let recovery=d.repair||{history:[],candidates:[]}
let repairs=card('بازیابی سرویس‌ها',recovery.error?'وضعیت بازیابی در دسترس نیست':recovery.candidates.map(n=>btn('repair:'+n,'پیشنهاد بازیابی '+n)).join('')||'مورد حساس نیازمند تأیید نیست')+card('نتایج بازیابی',recovery.history.map(r=>row(date(r.ts),r.unit+' • '+r.actor+' • '+r.result)+'<details><summary>شواهد قبل و بعد</summary><pre>'+esc(r.before)+'\n'+esc(r.after)+'</pre></details>').join('')||'هنوز عملیاتی ثبت نشده')
let pending=d.tasks.filter(t=>t.status==='pending')
let warn=alerts.map(a=>'<p class="warn">'+esc(a)+'</p>').join('')||'هشداری ثبت نشده'
let route=Object.entries(d.routes).map(([s,[m,c,dev]])=>card(s.toUpperCase(),row('سیاست',modes[m])+row('مسیر بررسی‌شده',dev)+row('استثنا',c||'—')+(d.admin?'<select id="m'+s+'">'+Object.entries(modes).map(([k,v])=>'<option value="'+k+'" '+(m==k?'selected':'')+'>'+v+'</option>').join('')+'</select><input dir="ltr" id="c'+s+'" placeholder="CIDR" value="'+esc(c)+'">'+btn('req:'+s,'ثبت درخواست') :'')))
let pages=[()=>grid([['تجهیزات',cards.length],['هشدارها',alerts.length],['در انتظار تأیید',pending.length]].map(([k,v])=>card(k,'<strong>'+v+'</strong>')))+card('وضعیت فعلی',warn)+metrics+grid(cards)+card('سرویس‌ها',services),
()=>grid(cards.slice(0,2))+card('سرویس‌ها',services),()=>grid(network),()=>card('VMware','اتصال ESXi طبق تصمیم مدیر به تعویق افتاده است.'),()=>grid(cards.slice(2)),()=>grid(tunnels),
()=>grid(route)+card('دامنه تغییر','فقط اتصال‌های جدید IPv4 حساب سرویس تغییر می‌کنند. DNS تلگرام از مسیر VPN می‌ماند. حالت سفارشی یک CIDR عمومی را مستقیم می‌فرستد. مسدودسازی تلگرام پاسخ‌گویی ربات را قطع می‌کند. مسیر GPT اعتبار مصرف نمی‌کند. درخواست را تا ۱۵ دقیقه در مرکز تأیید بررسی کنید.')+grid([card('PostgreSQL','شبکه داخلی ایزوله • ثابت'),card('MCP / NetOps','محلی و مدیریتی • ثابت'),card('DNS','VPN اختصاصی • ثابت')]),
()=>card('دستیار محلی','<p>پرسش‌های مشخص، بدون اتصال به OpenAI</p><input id="q" placeholder="وضعیت cis1">'+btn('ask','ارسال','primary')+['شبکه gateway','روتر l2tp','تونل aiagent','وضعیت cis1'].map((q,i)=>btn('sample:'+i,q)).join('')+'<pre id="answer"></pre>'),
()=>card('هشدارها',warn)+metrics+incidents,()=>card('فعالیت پنل',d.events.map(e=>row(date(e.ts),e.actor+' • '+e.action)).join('')),
()=>repairs+card('عملیات نیازمند تأیید',Object.entries({backup:'پشتیبان‌گیری',refresh:'پایش سرور',check:'سلامت هسته',cis1:'پایش CIS1',gateway:'پایش Gateway',l2tp:'پایش L2TP'}).map(([k,v])=>btn('op:'+k,v)).join(''))+card('درخواست‌ها',d.tasks.map(t=>row('#'+t.id+' '+date(t.ts),t.actor+' • '+t.service+' • '+(modes[t.mode]||'عملیات')+' '+t.cidr+' • '+t.status)+(t.mode=='repair'?'<pre>systemctl restart '+esc(t.service)+'</pre><p>ریسک وقفه و از دست رفتن درخواست جاری. وضعیت پیش از اجرا دوباره بررسی می‌شود. بازگشت پردازش قبلی ممکن نیست. مهلت تأیید ۱۵ دقیقه است.</p>':'')+(t.status=='pending'?btn('approve:'+t.id,'اعمال','primary')+btn('reject:'+t.id,'رد'):'')+'<hr>').join('')||'درخواستی ثبت نشده'),
()=>card('گزارش‌های روزانه',daily.map(r=>'<p>'+esc(r.body)+'</p>').join(''))+card('گزارش لحظه‌ای',btn('export','دریافت JSON')+row('زمان گزارش',date(Date.now()/1000)))+grid(network),
()=>card('مدیریت دسترسی',d.users.map(u=>row(u.name,u.role)+(u.role=='viewer'?btn('remove:'+u.name,'حذف'):'')).join('')+'<input id="uname" placeholder="نام کاربری" dir="ltr"><input type="password" id="pass" autocomplete="new-password" placeholder="رمز جدید، حداقل ۱۴ نویسه">'+btn('add','افزودن مشاهده‌گر')+btn('password','تغییر رمز'))]
root.innerHTML='<header><h1>'+brand+'</h1><div>'+esc(d.user)+' '+btn('refresh','به‌روزرسانی')+btn('exit','خروج')+'</div></header><aside>'+names.map((n,i)=>!d.admin&&[9,10,12].includes(i)?'':btn('p:'+i,n,i==page?'on':'')).join('')+'</aside><section><h2>'+names[page]+'</h2>'+pages[page]()+'</section>'
}
root.onclick=async e=>{
let key=e.target.dataset.k;if(!key)return
let [k,id]=key.split(':');e.target.disabled=true
try{
if(k=='p'){page=+id;return render()}
if(k=='exit'){await api('logout');return login()}
if(k=='refresh')return await load()
if(k=='export'){let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}));a.download='ariana.json';a.click();return}
if(k=='ask'||k=='sample'){if(id)$('q').value=e.target.textContent;$('answer').textContent='در حال بررسی…';$('answer').textContent=await api('chat',{q:$('q').value});return}
if(k=='repair'){await api('repair',{unit:id})}else if(k=='op'){await api('operation',{op:id})}else if(k=='req'){await api('request',{service:id,mode:$('m'+id).value,cidr:$('c'+id).value});page=10}
else if(['approve','reject'].includes(k)){if(!confirm((k=='approve'?'تأیید و اجرای ':'رد ')+id+' ؟'))return;let task=data.tasks.find(t=>t.id==id),command='systemctl restart '+task.service;if(k=='approve'&&task.mode=='repair'&&!confirm('تأیید صریح دستور '+command))return;await api(k,{id:+id,confirm:command})}
else {if(k=='remove'&&!confirm('کاربر حذف شود؟'))return;await api(k,{name:id||$('uname').value,password:$('pass').value})}
await load();toast('ثبت شد')
}catch(err){toast(err.message)}finally{e.target.disabled=false}}
load().catch(()=>login())
setInterval(()=>{if(data&&[0,1,2,4,5,8,11].includes(page))load().catch(e=>toast(e.message))},60000)
