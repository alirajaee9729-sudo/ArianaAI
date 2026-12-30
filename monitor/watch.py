import datetime as dt, json, os, re, time, subprocess as sp, socket, sqlite3
from pathlib import Path
from zoneinfo import ZoneInfo
base=Path('/var/lib/ariana-watch')
now=int(time.time())
local=dt.datetime.now(ZoneInfo("Asia/Tehran"))
db=sqlite3.connect(base/'watch.db')
db.executescript("""create table if not exists incidents(id integer primary key,k text,opened int,closed int,detail text);
create table if not exists queue(id integer primary key,ts int,msg text,sent int);
create table if not exists reports(day text primary key,body text);
create table if not exists samples(ts int,cpu real,ram real,disk real);""")
def run(*a):
    return sp.run(a,capture_output=True,text=True,timeout=10).stdout.strip()
def active(u):
    return run('systemctl','is-active',u)=='active'
def cpu():
    v=list(map(int,Path('/proc/stat').read_text().splitlines()[0].split()[1:9]))
    return sum(v),v[3]+v[4]
def atomic(obj):
    p=base/'panel.tmp'
    p.write_text(json.dumps(obj))
    p.replace(base/'panel.json')
bad={}
def flag(k,reason,evidence):
    bad[k]=reason+' | '+str(evidence)[:160]
first=cpu()
time.sleep(1)
last=cpu()
usage=round(100*(1-(last[1]-first[1])/max(1,last[0]-first[0])),1)
mem={k:int(v) for k,v in re.findall(r'^(MemTotal|MemAvailable):\s+(\d+)',Path('/proc/meminfo').read_text(),re.M)}
ram=round(100*(1-mem['MemAvailable']/mem['MemTotal']),1)
v=os.statvfs('/')
disk=round(100*(1-v.f_bavail/v.f_blocks),1)
db.execute('insert into samples values(?,?,?,?)',(now,usage,ram,disk))
def resource(name,x,limit):
    if x>=limit: flag(name,'مصرف بالاتر از آستانه',f'{x} >= {limit}')
resource('aiagent/RAM %',ram,90)
resource('aiagent/disk %',disk,85)
recent=db.execute('select cpu from samples where ts>? order by ts desc limit 3',(now-300,)).fetchall()
if len(recent)==3: resource('aiagent/CPU %',min(x[0] for x in recent),90)
try:
    s=sp.run(['/opt/ariana-panel/control'],input='["summary"]\n',text=True,capture_output=True,timeout=14,check=True)
    data=json.loads(s.stdout)
except Exception:
    data={}
    flag('collector','جمع‌آوری ناموفق','summary unavailable')
for u in ['nginx','docker','ariana-panel','openvpn-client@ai-mgmt','ariana-dns-recovery.timer','ariana-core-check.timer','ariana-tg-route']:
    if not active(u): flag(u,'سرویس غیرفعال',run('systemctl','show',u,'-p','Result','-p','SubState'))
for u in ['ariana-core-check','ariana-health','ariana-core-backup','ariana-phase9-test']:
    if run('systemctl','is-failed',u)=='failed':
        flag(u,'خطای سرویس آزمایشی' if u.endswith('-test') else 'اجرای ناموفق',run('systemctl','show',u,'-p','Result','-p','ExecMainStatus'))
services=data.get('services',{})
for name in ['ariana-core-db-1','ariana-core-n8n-1','ariana-core-runners-1']:
    services.setdefault(name,'missing')
for name,status in services.items():
    if status!='active' and (not status.startswith('Up ') or 'unhealthy' in status):
        flag(name,'سرویس یا کانتینر آماده نیست',status)
for name,(mode,_,dev) in data.get('routes',{}).items():
    if dev!={'vpn':'tun0','direct':'ens160','internal':'blocked','custom':'ens160'}[mode]:
        flag(name+'/route','ناهماهنگی مسیر',mode+' '+dev)
for name,o in data.get('devices',{}).items():
    try:
        age=now-int(dt.datetime.fromisoformat(o['utc']).timestamp())
        if not -20<=age<=600:
            flag(name+'/freshness','پایش قدیمی',str(age)+'s')
            continue
        if not o.get('default_route',o.get('active_defaults')): flag(name+'/route','مسیر پیش‌فرض موجود نیست',name)
        if name=='cis1':
            for unit in re.findall(r'[A-Za-z0-9@_.-]+\.service',o['failed']):
                flag(name+'/'+unit,'سرویس ناموفق در آخرین نمونه',unit)
            for unit in ['ocserv.service','openvpn-server@server.service']:
                if unit not in o['vpn_services']: flag(name+'/'+unit,'سرویس در فهرست فعال نیست',unit)
            for nic,kind in [('gre1','GRE'),('tun1','SSH')]:
                state=o.get('tunnel_status',{}).get(nic,'unknown')
                if state!='link_ready':
                    flag('cis1/'+kind+'/'+nic,'وضعیت غیرعادی رابط تونل',state)
            if 'tun0' not in o['tunnels']: flag('cis1/tun0','رابط تونل دیده نشد',o['tunnels'])
            resource('cis1/disk %',int(o['disk'].rstrip('%')),85)
            resource('cis1/RAM %',round(100*int(o['ram'][1])/int(o['ram'][0])),90)
            resource('cis1/load5',float(o['load'][1]),8)
        if name in ('l2tp','gateway'):
            resource(name+'/CPU %',int(o['cpu'].rstrip('%')),90)
            if o['free_memory'].endswith('MiB') and float(o['free_memory'][:-3])<64:
                flag(name+'/memory','حافظه آزاد پایین',o['free_memory'])
            if not o['running']:flag(name+'/link','هیچ رابط فعالی وجود ندارد',0)
    except Exception:flag(name+'/data','داده ناقص',name)
if not Path('/sys/class/net/tun0').exists():flag('VPN','رابط موجود نیست','tun0')
dns=run('dig','@127.0.0.1','-p','5353','example.com','A','+short','+time=3','+tries=1')
if not re.search(r'^\d+\.\d+\.\d+\.\d+',dns,re.M):flag('DNS','پاسخ معتبر دریافت نشد','resolver')
def probe(url):
    return run('runuser','-u','ariana-tg','--','curl','-4','--noproxy','*','-m','6','-s','-o','/dev/null','-w','%{http_code}',url)
if data.get('routes',{}).get('telegram',[''])[0]!='internal':
    if probe('https://1.1.1.1/')[:1] not in ('2','3') and probe('https://8.8.8.8/')[:1] not in ('2','3'):
        flag('HTTPS','احتمال اختلال مسیر تلگرام یا مقصدهای آزمون','2 TLS probes failed')
from collections import Counter
import hashlib
errors=Counter()
for line in run('journalctl','--since=-10min','-p','err','-n','250','--no-pager','-o','json','--output-fields=MESSAGE,_SYSTEMD_UNIT').splitlines():
    try:
        row=json.loads(line)
        unit=row.get('_SYSTEMD_UNIT','')
        if not re.fullmatch(r'(ariana-[a-zA-Z0-9@_.-]+|docker|nginx|openvpn-client@ai-mgmt)\.service',unit): continue
        pattern=re.sub(r'\d+','#',str(row.get('MESSAGE',''))[:300])
        errors[unit,hashlib.sha256(pattern.encode()).hexdigest()[:10]]+=1
    except ValueError: continue
for (unit,code),count in errors.most_common(5):
    if count>=5: flag(unit+'/repeat/'+code,'خطای مشابه طی ده دقیقه؛ لاگ سرویس بررسی شود',count)
for k in list(bad):
    if k=='HTTPS':
        bad[k]+=' | '+('ابتدا وضعیت تونل بررسی شود' if 'VPN' in bad else 'بررسی مسیر خروجی و محدودیت مقصد')
    if k=='cis1/kdump.service': bad[k]+=' | احتمال تنظیم نبودن حافظه crashkernel؛ علت قطعی نیازمند لاگ مقصد است'
    if k.endswith('/freshness'): bad[k]+=' | احتمال قطع ارتباط یا توقف جمع‌آوری'
    if k.endswith('/disk %'): bad[k]+=' | رشد لاگ‌ها و بکاپ‌ها بررسی شود'
prior={k:i for i,k in db.execute('select id,k from incidents where closed is null')}
messages=[]
for k,detail in bad.items():
    if k not in prior:
        db.execute('insert into incidents(k,opened,detail) values(?,?,?)',(k,now,detail))
        count=db.execute('select count(*) from incidents where k=? and opened>?',(k,now-86400)).fetchone()[0]
        messages.append('🔴 '+k+' — '+detail+(' • تکرار '+str(count) if count>1 else ''))
for k,i in prior.items():
    if k not in bad:
        if 'collector' in bad or (k=='HTTPS' and data.get('routes',{}).get('telegram',[''])[0]=='internal') or k.split('/')[0]+'/freshness' in bad or k.split('/')[0]+'/data' in bad:continue
        db.execute('update incidents set closed=? where id=?',(now,i))
        messages.append('🟢 بازیابی '+k)
def enqueue(text):
    db.execute('insert into queue(ts,msg) values(?,?)',(now,text[:3600]))
if messages:enqueue('آریانا | '+local.strftime('%H:%M')+'\n'+'\n'.join(messages))
day=local.date().isoformat()
if local.hour>=9 and not db.execute('select 1 from reports where day=?',(day,)).fetchone():
    stats=db.execute('select count(*),max(cpu),max(ram),max(disk) from samples where ts>?',(now-86400,)).fetchone()
    text=f'گزارش آریانا {day} • {stats[0]} نمونه در ۲۴ ساعت اخیر\nاوج CPU {stats[1]}٪، RAM {stats[2]}٪، دیسک {stats[3]}٪\nهشدارهای فعال {len(bad)}'
    db.execute('insert into reports values(?,?)',(day,text))
    enqueue(text)
db.execute('update incidents set detail=? where k=? and closed is null',(bad.get('cis1/kdump.service',''),'cis1/kdump.service')) if 'cis1/kdump.service' in bad else None
db.execute('delete from samples where ts<?',(now-30*86400,))
db.commit()
db.row_factory=sqlite3.Row
rows=lambda sql:[dict(r) for r in db.execute(sql)]
atomic(dict(ts=now,cpu=usage,ram=ram,disk=disk,active=rows('select * from incidents where closed is null'),history=rows('select * from incidents order by id desc limit 40'),daily=rows('select * from reports order by day desc limit 7'),pending=db.execute('select count(*) from queue where sent is null').fetchone()[0]))
print('watch',len(bad),'transitions',len(messages))
