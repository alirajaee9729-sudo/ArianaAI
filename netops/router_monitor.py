import datetime, json, os, re, sys
from pathlib import Path
import pilot

name = sys.argv[1]
if name not in ('gateway','l2tp'):
    raise SystemExit(2)
pilot.QUERIES.update(traffic=':foreach i in=[/interface find where type="ether"] do={:put ("rx-byte=" . [/interface get $i rx-byte] . " tx-byte=" . [/interface get $i tx-byte])}')
r = pilot.read(name)
def field(key):
    return re.search(r'^\s*'+key+r':\s*([^\n]+)',r['resources'],re.M)[1].strip()
def count(key):
    return int(r[key].strip())
routes = [x for x in r['routes'].splitlines() if 'dst-address=0.0.0.0/0 ' in x]
active = [x for x in routes if 'active=yes' in x or re.search(r'^\s*\d*\s+[A-Za-z]*A\w*\s+dst-address',x)]
traffic = [sum(map(int,re.findall(k+r'=(\d+)',r['traffic']))) for k in ('rx-byte','tx-byte')]
if not re.search(r'rx-byte=\d+ tx-byte=\d+',r['traffic']):
    traffic = None
report = dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    device=name,version=field('version'),uptime=field('uptime'),cpu=field('cpu-load'),
    free_memory=field('free-memory'),interfaces=r['interfaces'].count('name='),
    running=r['interfaces'].count('running=yes'),addresses=r['addresses'].count('address='),
    routes=r['routes'].count('dst-address='),active_defaults=len(active),
    nat=count('nat'),filters=count('filter'),arp=count('neighbors'),rx_tx=traffic)
if not report['interfaces'] or not report['addresses'] or not report['routes']:
    raise SystemExit('invalid inventory')
d=Path(os.environ['STATE_DIRECTORY'])
tmp=d/'current.tmp'
tmp.write_text(json.dumps(report))
tmp.replace(d/'current.json')
if not active:
    raise SystemExit('no active IPv4 default route')
