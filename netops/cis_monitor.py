import collector, pilot, os, json, datetime, re
from pathlib import Path
for k in ('vpn','events','neighbors','default'):
    collector.CHECKS.pop(k)
data=pilot.read('cis1')
if any(v.get('rc') != 0 for v in data.values()):
    raise SystemExit('Incomplete SSH collection')
def value(k):
    return data[k]['data']
services=[line.split()[0] for line in value('services').splitlines() if line.strip()]
def inspect_paths(links,addresses,routes,units):
    flags={name:set(raw.split(',')) for name,raw in re.findall(r'^\d+: ([\w.-]+)(?:@[^:]+)?: <([^>]*)>',links,re.M)}
    status={}
    for name in ('gre1','tun1'):
        errors=[]
        if name not in flags: errors.append('missing')
        else:
            if not {'UP','LOWER_UP'} <= flags[name]: errors.append('link_down')
            if not re.search(r'^\d+: '+name+r'(?:@\S+)?\s+inet ',addresses,re.M): errors.append('no_ipv4')
            if not re.search(r'\bdev '+name+r'(?:\s|$)',routes): errors.append('no_route')
        if name=='tun1' and 'ssh-tun1.service' not in units: errors.append('service_down')
        status[name]=','.join(errors) or 'link_ready'
    return status
report=dict(tunnel_status=inspect_paths(value('tunnels'),value('interfaces'),value('routes'),services),utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    system=value('system'),load=value('cpu').split()[:3],memory=value('memory'),
    disk=value('disk'),default_route=any(x.startswith('default ') for x in value('routes').splitlines()),
    vpn_services=[s for s in services if s.startswith(('ocserv.','openvpn'))],
    tunnels=re.findall(r'^\d+: ((?:gre[1-9]\d*|tun\d+))(?:@[^:]+)?:',value('tunnels'),re.M),
    failed=value('failed'))
dest=Path(os.environ['STATE_DIRECTORY'])
tmp=dest/'current.tmp'
tmp.write_text(json.dumps(report))
tmp.replace(dest/'current.json')
print('checks',len(data),'vpn',report['vpn_services'],'failed',report['failed'])
