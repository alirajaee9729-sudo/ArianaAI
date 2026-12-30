import asyncio, datetime as dt, json, os, re, secrets, time
from pathlib import Path
from typing import Literal
from mcp.server.fastmcp import FastMCP

server = FastMCP("Ariana")
Device = Literal["aiagent","cis1","gateway","l2tp"]
Linux = Literal["aiagent","cis1"]
Router = Literal["gateway","l2tp"]
allowed = {"aiagent","cis1","gateway","l2tp"}
clock = lambda: dt.datetime.now(dt.timezone.utc)
def read(d):
    if d not in allowed:
        raise ValueError("device denied")
    obj=json.loads((Path(os.environ["CREDENTIALS_DIRECTORY"])/d).read_bytes())
    stamp=obj["utc"]
    age=(clock()-dt.datetime.fromisoformat(stamp)).total_seconds()
    if not -10 <= age <= 600:
        raise ValueError("stale snapshot: reconnect and check collector")
    if d=="aiagent":
        c=obj["checks"]
        def field(k):
            if c[k].get("rc")!=0:
                raise ValueError("collector failure: "+k)
            return c[k]["data"]
        obj=dict(system=field("system"),load=field("cpu").split()[:3],
            memory=field("memory"),disk=field("disk"),default_route=bool(field("default")),
            tunnels=re.findall(r"^\d+: ((?:tun|gre|wg)\d+):",field("tunnels"),re.M),
            vpn=field("vpn"),services=field("services"),failed=field("failed"),events=field("events"))
    return obj,dict(device=d,utc=stamp,age_seconds=int(age))

def show(d,*keys):
    obj,out=read(d)
    return dict(out,**{k:obj[k] for k in keys})

def tool(fn):
    import functools
    @functools.wraps(fn)
    async def bounded(*args,**kwargs):
        print("tool="+fn.__name__,file=__import__("sys").stderr)
        return await asyncio.wait_for(asyncio.to_thread(fn,*args,**kwargs),4)
    return server.tool()(bounded)

@tool
def readiness()->str:
    """Check stdio process."""
    return "ready"

@tool
def get_server_status(device:Linux)->dict:
    """Linux kernel, load averages and failed unit count."""
    o,r=read(device)
    return dict(r,system=o["system"],load=o["load"],failed_units=len(o["failed"].strip().splitlines()))

@tool
def get_cpu_usage(device:Device)->dict:
    """Router CPU percent or Linux 1/5/15 minute load averages, not percentages."""
    return show(device,"cpu" if device in ("gateway","l2tp") else "load")

@tool
def get_memory_usage(device:Device)->dict:
    """Free router RAM or Linux memory and swap in MiB."""
    return show(device,"free_memory" if device in ("gateway","l2tp") else "memory")

@tool
def get_disk_usage(device:Linux)->dict:
    """Root filesystem in KiB."""
    return show(device,"disk")

@tool
def get_service_status(device:Linux,service:Literal["nginx","docker","ocserv","openvpn-server@server","kdump"])->dict:
    """Status only for observed units. Absence means unknown."""
    o,r=read(device)
    unit=service+".service"
    running=o.get("vpn_services",[]) if device=="cis1" else [s.split()[0] for s in o["services"].splitlines() if s.strip()]
    return dict(r,service=unit,status="failed" if unit in o["failed"].split() else "running" if unit in running else "unknown")

@tool
def get_service_logs(device:Literal["aiagent"],service:Literal["ariana-core-check"])->dict:
    """Last ten local check events, metadata only."""
    o,r=read(device)
    return dict(r,events=[{k:e.get(k) for k in ("PRIORITY","__REALTIME_TIMESTAMP","_SYSTEMD_UNIT")} for e in o["events"][-10:]])

@tool
def check_network(device:Device)->dict:
    """Passive routing evidence only."""
    if device in ("gateway","l2tp"):
        return show(device,"interfaces","running","active_defaults","arp","rx_tx")
    return show(device,"default_route")

@tool
def check_tunnel(device:Linux)->dict:
    """Observed interface names and local VPN service evidence."""
    return show(device,"tunnels","vpn" if device=="aiagent" else "vpn_services",*(["tunnel_status"] if device=="cis1" else []))

@tool
def get_mikrotik_status(device:Router)->dict:
    """Router health and rule counts."""
    return show(device,"version","uptime","cpu","free_memory","nat","filters","active_defaults")

@tool
def run_diagnostic(device:Device)->dict:
    """Report routing and failed unit findings without shell input."""
    o,r=read(device)
    return dict(r,default_present=bool(o.get("active_defaults",o.get("default_route"))),
        failed_units=re.findall(r"[A-Za-z0-9@_.-]+\.service",o.get("failed","")) if device in ("aiagent","cis1") else None)

@tool
def get_vmware_status()->dict:
    """ESXi deferred."""
    return {"status":"not_enrolled"}

@tool
def get_vm_status()->dict:
    """VM inventory deferred."""
    return {"status":"not_enrolled"}

def request(action,target,preview):
    record=dict(action=action,target=target,executed=False,status="preview" if preview else "pending_admin")
    if not preview:
        folder=Path(os.environ["STATE_DIRECTORY"])
        if len(list(folder.glob("*.json")))>=100:
            raise ValueError("queue full")
        record.update(id=secrets.token_hex(16),utc=clock().isoformat())
        with (folder/(record["id"]+".json")).open("x") as f:
            json.dump(record,f)
    return record

@tool
def restart_allowed_service(service:Literal["ariana-netops","ariana-cis1"],preview:bool=True)->dict:
    """Submit for administrator review only. No restart authority."""
    return request("restart",service,preview)

@tool
def request_config_change(device:Device,category:Literal["monitoring","routing","backup"],preview:bool=True)->dict:
    """Record a category for administrator review. No automatic changes."""
    return request(category,device,preview)

if __name__=="__main__":
    if os.getuid()==0:
        raise SystemExit("unprivileged execution required")
    server.run(transport="stdio")
