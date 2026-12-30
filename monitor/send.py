import sys,os,sqlite3,subprocess,time
from pathlib import Path
if os.getuid()!=0:
    sys.path.insert(0,'/opt/ariana-telegram')
    import bot
    bot.token,uid=(Path(os.environ['CREDENTIALS_DIRECTORY'])/'telegram').read_text().splitlines()
    try:
        msg=bot.api('sendMessage',chat_id=int(uid),text=sys.stdin.read(),protect_content=True)
        if msg['chat']['id']!=int(uid) or msg['chat']['type']!='private':sys.exit(1)
        print(msg['message_id'])
    except Exception:sys.exit(1)
else:
    db=sqlite3.connect('/var/lib/ariana-watch/watch.db')
    for i,text in db.execute('select id,msg from queue where sent is null order by id limit 3').fetchall():
        p=subprocess.run(['systemd-run','--quiet','--pipe','--wait','--collect','-p','User=ariana-tg','-p','NoNewPrivileges=yes','-p','ProtectSystem=strict','-p','ProtectHome=yes','-p','RuntimeMaxSec=55','-p','RestrictAddressFamilies=AF_INET AF_UNIX','-p','LoadCredentialEncrypted=telegram:/etc/ariana-credentials/telegram.cred','/usr/bin/python3','-I',__file__],input=text,text=True,capture_output=True,timeout=60)
        if p.returncode or not p.stdout.strip().isdigit():sys.exit('delivery deferred')
        db.execute('update queue set sent=? where id=?',(int(time.time()),i))
        db.commit()
        print('Telegram accepted',i,p.stdout.strip())
        time.sleep(1.1)
