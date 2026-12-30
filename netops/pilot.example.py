"""Manual read-only adapters. No target is enabled until credentials are provisioned."""
import os
import subprocess
from pathlib import Path
from collector import linux

TARGETS = {"linux1": ("192.0.2.11",1010), "l2tp": ("192.0.2.19",1010), "gateway": ("192.0.2.1",1010)}
QUERIES = {
    "interfaces": "/interface print terse without-paging proplist=name,type,running,disabled",
    "addresses": "/ip address print terse without-paging proplist=address,interface,disabled",
    "routes": "/ip route print terse without-paging proplist=dst-address,gateway,active",
    "nat": "/ip firewall nat print count-only",
    "filter": "/ip firewall filter print count-only",
    "resources": "/system resource print",
    "neighbors": "/ip arp print count-only",
}

def read(name):
    if name not in TARGETS:
        raise PermissionError("not enrolled")
    host, port = TARGETS[name]
    creds = Path(os.environ["CREDENTIALS_DIRECTORY"])
    key, known = creds/name, creds/"known_hosts"
    if not key.is_file() or not known.is_file():
        raise PermissionError("missing key or verified host inventory")
    prefix = ["ssh","-F","/dev/null","-b","192.0.2.80","-p",str(port),
              "-o","BatchMode=yes","-o","ConnectTimeout=4","-o","IdentitiesOnly=yes",
              "-o","IdentityAgent=none","-o","StrictHostKeyChecking=yes",
              "-o","UserKnownHostsFile="+str(known),"-o","GlobalKnownHostsFile=/dev/null",
              "-o","ClearAllForwardings=yes","-i",str(key),"-l","ariana-monitor",host]
    if name == "linux1":
        return linux(prefix)
    result = {}
    for label,query in QUERIES.items():
        p = subprocess.run([*prefix,query],stdin=subprocess.DEVNULL,
                           capture_output=True,text=True,timeout=10,check=True)
        if any(s in p.stdout.lower() for s in ("syntax error","bad command","expected end","failure:")):
            raise RuntimeError(label)
        result[label] = p.stdout[:32768]
    return result
