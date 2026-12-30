import hashlib,hmac,secrets,sqlite3,socket,json,time,re,threading,os
from pathlib import Path
from fastapi import FastAPI,Request,Response,HTTPException
from fastapi.responses import FileResponse
app=FastAPI(docs_url=None,redoc_url=None,openapi_url=None)
lock=threading.Lock()
db=sqlite3.connect('/var/lib/ariana-panel/panel.db',check_same_thread=False)
db.row_factory=sqlite3.Row
db.executescript("""create table if not exists users(name text primary key,pw text,role text);
create table if not exists tasks(id integer primary key,ts integer,actor text,service text,mode text,cidr text,status text);
create table if not exists events(ts integer,actor text,action text);""")
def hashpw(p,s=None):
    s=s or secrets.token_hex(16)
    return s+':'+hashlib.scrypt(p.encode(),salt=s.encode(),n=16384,r=8,p=1).hex()
if not db.execute("select 1 from users").fetchone():
    p=Path('/var/lib/ariana-panel/initial')
    db.execute("insert into users values('ariana',?,'admin')",(hashpw(p.read_text().strip()),))
    db.commit()
    p.unlink()
sessions={}
def call(*args):
    with socket.socket(socket.AF_UNIX) as s:
        s.settimeout(48)
        s.connect('/run/ariana-panel-control.sock')
        s.sendall(json.dumps(args).encode()+b'\n')
        try: return json.load(s.makefile())
        except ValueError: raise HTTPException(502,'کنترل سرویس پاسخ معتبر نداد')
def require(test):
    if not test: raise HTTPException(403,'درخواست مجاز نیست یا داده نادرست است')
def event(u,a):
    db.execute('insert into events values(?,?,?)',(int(time.time()),u,a))
    db.commit()
@app.get('/')
def home():return FileResponse('index.html')
@app.get('/ui.js')
def js():return FileResponse('ui.js',media_type='application/javascript')
@app.post('/api/{action}')
def api(action:str,b:dict,request:Request,response:Response):
    require(request.headers.get('origin')=='https://ai.erfan-rajaee.ir' and request.headers.get('x-panel')=='1')
    now=int(time.time())
    token=request.cookies.get('__Host-session','')
    with lock:
        for t in list(sessions):
            if sessions[t][1]<now: sessions.pop(t)
        if action=='login':
            u=b.get('user','')
            row=db.execute('select * from users where name=?',(u,)).fetchone()
            password=b.get('password','')
            if not row or not hmac.compare_digest(row['pw'],hashpw(password,row['pw'].split(':')[0])):
                event('-','ورود ناموفق')
                raise HTTPException(401,'نام کاربری یا رمز اشتباه است')
            token=secrets.token_urlsafe(36)
            sessions[token]=(u,now+3600)
            response.set_cookie('__Host-session',token,secure=True,httponly=True,samesite='strict',max_age=3600)
            event(u,'ورود')
            return True
        if token not in sessions:raise HTTPException(401,'ورود لازم است')
        u=sessions[token][0]
        admin=db.execute('select role from users where name=?',(u,)).fetchone()[0]=='admin'
        if action=='logout':
            sessions.pop(token)
            response.delete_cookie('__Host-session',secure=True,httponly=True,samesite='strict')
            return True
        if action=='data':
            data=dict(user=u,admin=admin)
            for k,sql in [('users','select name,role from users'),('tasks','select * from tasks order by id desc limit 60'),('events','select * from events order by rowid desc limit 100')]:
                data[k]=[dict(r) for r in db.execute(sql)] if admin else []
        elif action=='chat':
            q=b.get('q','').strip().lower().replace('ي','ی').replace('ك','ک').replace('گیت وی','gateway').replace('آریانا','aiagent')
            require(re.fullmatch(r'(وضعیت|شبکه|رم|پردازنده|دیسک|تونل|روتر) (aiagent|gateway|cis1|l2tp)',q))
            event(u,q)
        else:
            require(admin)
            if action=='repair':
                unit=b['unit']
                require(unit in ('ariana-test-review','ariana-tg'))
                snapshot=call('repair','plan',unit)
                db.execute("insert into tasks values(NULL,?,?,?,?,?,'pending')",(now,u,unit,'repair',snapshot))
                event(u,'پیشنهاد بازیابی '+unit)
            elif action=='operation':
                op=b.get('op')
                require(op in ('backup','refresh','check','cis1','gateway','l2tp'))
                db.execute("insert into tasks values(NULL,?,?,?,?,?,'pending')",(now,u,op,'operation',''))
                event(u,'درخواست عملیات '+op)
            elif action=='request':
                s,m,c=b['service'],b['mode'],b.get('cidr','').strip()
                require(s in ('telegram','gpt','n8n','runners') and m in ('vpn','internal','direct','custom'))
                if m=='custom':
                    import ipaddress
                    try: net=ipaddress.IPv4Network(c)
                    except ValueError: raise HTTPException(400,'CIDR نامعتبر')
                    require(net.prefixlen>=8 and net.is_global)
                else:c=''
                db.execute("insert into tasks values(NULL,?,?,?,?,?,'pending')",(now,u,s,m,c))
                event(u,'درخواست مسیر '+s+' '+m)
            elif action in ('approve','reject'):
                r=db.execute("select * from tasks where id=? and status='pending'",(b['id'],)).fetchone()
                require(r and (action=='reject' or now-r['ts']<900))
                status='rejected'
                if action=='approve':
                    if r['mode']=='repair':
                        require(b.get('confirm')=='systemctl restart '+r['service'])
                        db.execute("update tasks set status='executing' where id=?",(r['id'],))
                        event(u,'تأیید مدیر #'+str(r['id'])+' '+b['confirm'])
                        try:
                            result=call('repair','execute',r['service'],u,r['id'],r['cidr'])
                        except Exception:result='check_required'
                        db.execute('update tasks set status=? where id=?',(result,r['id']))
                        event(u,result+' #'+str(r['id']))
                        require(result=='verified')
                        return True
                    event(u,'آغاز اعمال '+str(r['id']))
                    try:
                        require((call('operation',r['service']) if r['mode']=='operation' else call('route',r['service'],r['mode'],r['cidr'])) is True)
                        status='applied'
                    except Exception:
                        db.execute("update tasks set status='failed' where id=?",(r['id'],))
                        event(u,'خطای عملیات')
                        raise
                db.execute('update tasks set status=? where id=?',(status,r['id']))
                event(u,status+' #'+str(r['id']))
            elif action in ('add','remove','password'):
                name=b['name']
                require(re.fullmatch('[a-zA-Z0-9_-]{3,30}',name))
                if action=='remove':
                    require(name!=u)
                    db.execute("delete from users where name=? and role='viewer'",(name,))
                else:
                    require(14<=len(b['password'])<=128)
                    pw=hashpw(b['password'])
                    if action=='add':
                        require(not db.execute('select 1 from users where name=?',(name,)).fetchone())
                        db.execute("insert into users values(?,?,'viewer')",(name,pw))
                    else:db.execute('update users set pw=? where name=?',(pw,name))
                for t in list(sessions):
                    if sessions[t][0]==name and t!=token:sessions.pop(t)
                event(u,action+' '+name)
            else:raise HTTPException(404)
            return True
    if action=='chat':return call('chat',q) or 'گزارش موجود نیست'
    if admin:
        try:data['repair']=call('repair','list')
        except Exception:data['repair']={'history':[],'candidates':[],'error':True}
    return dict(data,**call('summary'))
