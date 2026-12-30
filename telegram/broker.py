import sys,subprocess,json
q=sys.stdin.buffer.readline(256).decode().strip()
devices=['aiagent','cis1','l2tp','gateway']
queries={a+' '+d for d in devices for a in ['وضعیت','شبکه','رم','پردازنده','دیسک','تونل','روتر']}
if q not in queries: sys.exit(1)
p=subprocess.run(['/opt/ariana-gpt/local.py',q],capture_output=True,timeout=32,text=True)
if p.returncode or 'N8N_VERIFIED' not in p.stdout: sys.exit(1)
lines=p.stdout.splitlines()
data=json.loads(lines[0].split(' ',2)[2])
out=[q,lines[1],f"سن داده: {data['age_seconds']} ثانیه"]
for key,val in data.items():
    if key not in ('utc','age_seconds','device','failed_units','rx_tx'):
        out.append(f"{key}: {val}")
print('\n'.join(out)[:2000])
