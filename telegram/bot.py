import os,time,json,socket,http.client,subprocess,ipaddress,sqlite3,secrets
from pathlib import Path
HOST='api.telegram.org'
HELP="""آریانا | پایش فقط‌خواندنی
نمونه‌ها
وضعیت cis1
شبکه gateway
روتر l2tp
تونل aiagent
رم aiagent
پردازنده cis1
دیسک cis1
/status بررسی سرور مدیریت
/history پنج درخواست اخیر
/review ثبت درخواست بررسی دستی پس از تأیید
/cancel لغو درخواست"""
def api(method,**body):
    host=subprocess.check_output(['/usr/bin/dig','@127.0.0.1','-p','5353',HOST,'A','+short','+tries=1','+time=4'],timeout=6,text=True)
    addr=next(a for a in host.splitlines() if a.replace('.','').isdigit() and ipaddress.IPv4Address(a).is_global)
    c=http.client.HTTPSConnection(HOST,timeout=42)
    c._create_connection=lambda endpoint,*args,**kw:socket.create_connection((addr,443),10)
    try:
        c.connect()
        c.sock.settimeout(42)
        c.request('POST','/bot'+token+'/'+method,json.dumps(body),{'Content-Type':'application/json'})
        r=c.getresponse()
        if r.status!=200: raise RuntimeError(r.status)
        return json.loads(r.read(3000000))['result']
    finally: c.close()
def allowed(m,uid):
    return m.get('chat',{}).get('type')=='private' and m['chat'].get('id')==uid and m.get('from',{}).get('id')==uid and not m['from'].get('is_bot',False)
def query(q):
    with socket.socket(socket.AF_UNIX) as s:
        s.settimeout(40)
        s.connect('/run/ariana-tg.sock')
        s.sendall((q+'\n').encode())
        answer=s.makefile('rb').read(4096).decode().strip()
        if not answer: raise ValueError()
        return answer
def audit(q,status):
    with db:
        db.execute('insert into history values(datetime("now"),?,?)',(q,status))
        db.execute('delete from history where rowid <= (select max(rowid)-1000 from history)')
    print(status,flush=True)
def handle(q):
    global pending
    if q in ('/start','/help'): return HELP
    if q=='/history':
        return '\n'.join(' '.join(r) for r in db.execute('select * from history order by rowid desc limit 5')) or 'بدون سابقه'
    if q=='/cancel':
        pending=None
        return 'لغو شد'
    if q=='/review':
        pending=(secrets.token_hex(4),time.time()+120)
        return 'فقط درخواست بررسی دستی ثبت می‌شود. هیچ تغییری اجرا نمی‌شود. برای تأیید تا دو دقیقه بفرستید\n/confirm '+pending[0]
    if q.startswith('/confirm '):
        if not pending or pending[1]<time.time() or q!='/confirm '+pending[0]: return 'تأیید نامعتبر یا منقضی'
        pending=None
        audit('review','pending_admin')
        return 'درخواست بررسی در تاریخچه ثبت شد.'
    if q=='/status': q='وضعیت aiagent'
    q=' '.join(q.lower().replace('ي','ی').replace('ك','ک').replace('گیت وی','gateway').replace('آریانا','aiagent').split())
    if len(q.split())!=2: return HELP
    a,d=q.split()
    if d not in ('aiagent','cis1','gateway','l2tp') or a not in ('شبکه','رم','پردازنده','وضعیت','تونل','دیسک','روتر'): return HELP
    if (a in ('دیسک','تونل') and d in ('l2tp','gateway')) or (a=='روتر' and d in ('cis1','aiagent')): return HELP
    answer=query(q)
    audit(q,'n8n_verified')
    return answer
def main():
    global db,token,pending
    token,uid=(Path(os.environ['CREDENTIALS_DIRECTORY'])/'telegram').read_text().splitlines()
    uid=int(uid)
    db=sqlite3.connect(Path(os.environ['STATE_DIRECTORY'])/'audit.db')
    db.execute('create table if not exists history(ts text,action text,result text)')
    db.execute('create table if not exists cursor(id integer primary key,n integer)')
    pending=None
    me=api('getMe')
    if not me['is_bot'] or api('getWebhookInfo')['url']: raise RuntimeError()
    print('BOT_READY',flush=True)
    offset=next(db.execute('select n from cursor where id=1'),(0,))[0]
    while True:
        try:
            for u in api('getUpdates',offset=offset,limit=5,timeout=25,allowed_updates=['message']):
                offset=u['update_id']+1
                with db: db.execute('replace into cursor values(1,?)',(offset,))
                m=u.get('message',{})
                if uid==me['id'] and m.get('text','').strip().lower().split('@')[0] in ('/id','/start','/status') and allowed(m,m.get('from',{}).get('id')) :
                    api('sendMessage',chat_id=m['chat']['id'],text='شناسه شخصی شما '+str(m['chat']['id']),protect_content=True)
                    audit('id','id_delivered')
                    continue
                if not allowed(m,uid):
                    print('DENIED',flush=True)
                    continue
                q=m.get('text','').strip()[:150]
                if time.time()-m.get('date',0)>600 and q!='/start': continue
                try: answer=handle(q)
                except Exception:
                    audit('request','failed')
                    answer='گزارش آماده نشد. وضعیت پایش را بررسی کنید.'
                api('sendMessage',chat_id=uid,text=answer,protect_content=True)
                audit('command','delivered')
        except Exception as e:
            print('POLL_ERROR',type(e).__name__,flush=True)
            time.sleep(20)
if __name__=='__main__':
    try: main()
    except Exception as e:
        print('START_ERROR',type(e).__name__,flush=True)
        raise SystemExit(1)
