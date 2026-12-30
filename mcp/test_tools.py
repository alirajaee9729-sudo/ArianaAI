import asyncio, os, sys, json
from pathlib import Path
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
async def check():
    params=StdioServerParameters(command=sys.executable,args=["-B","server.py"],env={k:os.environ[k] for k in ("CREDENTIALS_DIRECTORY","STATE_DIRECTORY")})
    async with stdio_client(params) as pipes, ClientSession(*pipes) as session:
        await session.initialize()
        tools={t.name for t in (await session.list_tools()).tools}
        seen=set()
        async def call(name,bad=False,**args):
            res=await asyncio.wait_for(session.call_tool(name,args),7)
            assert res.isError==bad,(name,res.content[0].text[:180])
            if not bad: seen.add(name)
            if bad or name=="readiness": return
            return json.loads(res.content[0].text)
        await call("readiness")
        for d in ("aiagent","cis1","gateway","l2tp"):
            for name in ("get_cpu_usage","get_memory_usage","check_network","run_diagnostic"):
                r=await call(name,device=d)
                assert r["device"]==d
            print(d,r,flush=True)
            if d in ("gateway","l2tp"):
                assert (await call("get_mikrotik_status",device=d))["active_defaults"]>0
            else:
                for name in ("get_disk_usage","get_server_status","check_tunnel"):
                    await call(name,device=d)
        for d,s in [("aiagent","nginx"),("cis1","ocserv")]:
            print(await call("get_service_status",device=d,service=s))
        await call("get_service_logs",device="aiagent",service="ariana-core-check")
        for n in ("get_vmware_status","get_vm_status"):
            assert (await call(n))["status"]=="not_enrolled"
        for n,params in [("restart_allowed_service",dict(service="ariana-netops")),("request_config_change",dict(device="cis1",category="monitoring"))]:
            assert (await call(n,**params))["status"]=="preview"
            r=await call(n,preview=False,**params)
            f=Path(os.environ["STATE_DIRECTORY"])/(r["id"]+".json")
            assert json.loads(f.read_text())==r and not r["executed"]
            f.unlink()
        await call("run_diagnostic",True,device="unregistered")
        await call("restart_allowed_service",True,service="sshd")
        await call("get_service_logs",True,device="cis1",service="ariana-core-check")
        assert tools==seen
        print("PASS",len(seen),"tools, 3 denials, uid",os.getuid())
asyncio.run(check())
