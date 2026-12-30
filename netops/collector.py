"""Ariana read-only inventory. The deployed registry permits only aiagent."""
import base64, datetime, ipaddress, json, os, re, shlex, ssl, subprocess, sys
from pathlib import Path
from http.client import HTTPSConnection

ROOT = Path(__file__).resolve().parent
DEVICES = {"aiagent": {"kind": "local"}}
CHECKS = {
    "system": "uname -srmo", "cpu": "cat /proc/loadavg",
    "memory": "free -m", "disk": "df -Pk /",
    "interfaces": "ip -o addr show", "routes": "ip route show",
    "neighbors": "ip neigh show", "default": "ip route show default",
    "tunnels": "ip -o link show", "vpn": "systemctl is-active openvpn-client@ai-mgmt",
    "failed": "systemctl --failed --no-legend --no-pager",
    "services": "systemctl list-units --type=service --state=running --no-legend --no-pager",
    "events": "journalctl -q -u ariana-core-check.service -n 10 -o json --no-pager",
}
REST = {"interfaces":"interface", "addresses":"ip/address", "routes":"ip/route",
        "firewall":"ip/firewall/filter", "nat":"ip/firewall/nat",
        "resources":"system/resource", "neighbors":"ip/arp"}
FIELDS = {"name","address","interface","running","disabled","active","gateway",
          "dst-address","chain","action","cpu-load","free-memory","uptime","status"}

def linux(prefix=()):
    result = {}
    for key, command in CHECKS.items():
        args = [*prefix, command] if prefix else shlex.split(command)
        try:
            p = subprocess.run(args, capture_output=True, timeout=6, text=True,
                               errors="replace", stdin=subprocess.DEVNULL)
            data = p.stdout[:32768].strip()
            if key == "events":
                data = [{k: row.get(k) for k in ("__REALTIME_TIMESTAMP","PRIORITY","_SYSTEMD_UNIT")}
                        for row in map(json.loads, data.splitlines())]
            result[key] = {"rc":p.returncode, "data":data}
        except (OSError,ValueError,subprocess.TimeoutExpired) as exc:
            result[key] = {"error":type(exc).__name__}
    return result

def router(host, user, password, context):
    conn = HTTPSConnection(host, timeout=6, context=context)
    auth = base64.b64encode(f"{user}:{password}".encode()).decode()
    data = {}
    try:
        for name, path in REST.items():
            conn.request("GET", "/rest/"+path, headers={"Authorization":"Basic "+auth})
            response = conn.getresponse()
            if response.status != 200:
                raise RuntimeError("REST request failed")
            rows = json.loads(response.read(2**20))
            data[name] = [{k:v for k,v in row.items() if k in FIELDS}
                          for row in (rows if isinstance(rows,list) else [rows])]
        return data
    finally:
        conn.close()

def snapshots(nodes):
    return sum(1+snapshots(n.childSnapshotList) for n in nodes)

def inventory(content, vim):
    view = content.viewManager.CreateContainerView(content.rootFolder,
            [vim.VirtualMachine,vim.HostSystem,vim.Datastore],True)
    rows = []
    try:
        for obj in view.view:
            s = obj.summary
            row = {"name":obj.name}
            if isinstance(obj, vim.Datastore):
                row.update(kind="storage", free=s.freeSpace, capacity=s.capacity, accessible=s.accessible)
            else:
                vm = isinstance(obj, vim.VirtualMachine)
                row.update(kind="vm" if vm else "host", power=str(s.runtime.powerState),
                           cpuMHz=s.quickStats.overallCpuUsage,
                           memoryMB=s.quickStats.guestMemoryUsage if vm else s.quickStats.overallMemoryUsage)
                if vm:
                    row["snapshots"] = snapshots(obj.snapshot.rootSnapshotList) if obj.snapshot else 0
            rows.append(row)
        return rows
    finally:
        view.Destroy()

def collect(name):
    if name not in DEVICES:
        raise PermissionError("not enrolled")
    device = DEVICES[name]
    kind = device["kind"]
    if kind == "local" and name == "aiagent":
        return linux()
    if kind not in ("linux","gateway","routeros","vmware"):
        raise PermissionError("unsupported")
    addr = ipaddress.IPv4Address(device["ip"])
    if not any(addr in ipaddress.ip_network(net) for net in ("10.0.0.0/8","172.16.0.0/12","192.168.0.0/16")):
        raise PermissionError("private inventory only")
    host = str(addr)
    user = device["user"]
    if not re.fullmatch(r"[a-zA-Z0-9_][a-zA-Z0-9_.@-]{0,80}",user):
        raise ValueError("invalid account")
    creds = Path(os.environ["CREDENTIALS_DIRECTORY"])
    if kind in ("linux","gateway"):
        return linux(["ssh","-F","/dev/null","-o","BatchMode=yes","-o","ConnectTimeout=4",
                      "-o","StrictHostKeyChecking=yes","-o","UserKnownHostsFile="+str(ROOT/"known_hosts"),
                      "-o","IdentitiesOnly=yes","-i",str(creds/name),"-l",user,host])
    context = ssl.create_default_context(cafile=str(ROOT/"ca.pem"))
    password = (creds/name).read_text().rstrip("\n")
    if kind == "routeros":
        return router(host,user,password,context)
    from pyVim.connect import SmartConnect, Disconnect
    from pyVmomi import vim
    session = SmartConnect(host=host,user=user,pwd=password,sslContext=context,
                           httpConnectionTimeout=8)
    try:
        return inventory(session.RetrieveContent(),vim)
    finally:
        Disconnect(session)

if __name__ == "__main__":
    if len(sys.argv)!=2 or sys.argv[1] not in DEVICES:
        sys.exit("unknown device")
    name = sys.argv[1]
    result = collect(name)
    print(json.dumps({"device":name,"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
                      "checks":result}))
    if name=="aiagent" and any(v.get("rc")!=0 for v in result.values()):
        sys.exit(1)
