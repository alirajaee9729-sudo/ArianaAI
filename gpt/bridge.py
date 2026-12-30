import asyncio,json,sys,secrets,subprocess
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
from pathlib import Path
targets=["aiagent","cis1","gateway","l2tp"]
def deliver(state):
    run=secrets.token_hex(10)
    js="""fetch('http://127.0.0.1:5678/webhook/ariana-phase6',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({run:process.argv[1],state:process.argv[2]})}).then(async r=>{if(!r.ok)throw Error(r.status);console.log(await r.text())})"""
    raw=subprocess.check_output(["docker","exec","ariana-core-n8n-1","node","-e",js,run,state],timeout=15)
    result=json.loads(raw)
    if result!={"state":state,"run":run}: raise ValueError("workflow mismatch")
    print("N8N_VERIFIED",state,run)

async def check(device,mode,live):
    name="run_diagnostic" if mode=="health" else "check_network"
    proc=None
    def write(data):
        proc.stdin.write((json.dumps(data)+"\n").encode())
    async def receive():
        try:
            line=await asyncio.wait_for(proc.stdout.readline(),40)
        except asyncio.TimeoutError:
            raise SystemExit("API_TIMEOUT")
        if line and json.loads(line)=={"error":"API_TIMEOUT"}:
            raise SystemExit("API_TIMEOUT")
        if not line: raise RuntimeError("API worker stopped")
        return json.loads(line)
    try:
        if live:
            if not Path("/etc/ariana-credentials/openai.cred").is_file(): raise RuntimeError("KEY_PENDING")
            subprocess.run(["systemctl","is-active","--quiet","ariana-gpt-route"],check=True)
            proc=await asyncio.create_subprocess_exec("systemd-run","--quiet","--pipe","--wait","--collect",
                "-p","User=ariana-gpt","-p","NoNewPrivileges=yes","-p","ProtectHome=yes",
                "-p","ProtectSystem=strict","-p","PrivateTmp=yes","-p","PrivateDevices=yes",
                "-p","RestrictAddressFamilies=AF_INET AF_UNIX","-p","RuntimeMaxSec=95",
                "-p","StateDirectory=ariana-gpt","-p","StateDirectoryMode=0700",
                "-p","LoadCredentialEncrypted=openai:/etc/ariana-credentials/openai.cred",
                "/usr/bin/python3","-I","/opt/ariana-gpt/api.py",
                stdin=asyncio.subprocess.PIPE,stdout=asyncio.subprocess.PIPE)
            write(dict(target="node"+str(targets.index(device)+1),mode=mode))
            if await receive()!={"tool":name}: raise ValueError("scope")
        async with stdio_client(StdioServerParameters(command="/opt/ariana-mcp/launch")) as pipes, ClientSession(*pipes) as session:
            await session.initialize()
            res=await asyncio.wait_for(session.call_tool(name,{"device":device}),8)
            if res.isError: raise RuntimeError("MCP error")
            obj=json.loads(res.content[0].text)
            if obj["device"]!=device: raise RuntimeError("wrong device")
        route=obj.get("default_present",obj.get("default_route",bool(obj.get("active_defaults"))))
        if type(route)!=bool: raise ValueError("invalid route")
        evidence=dict(route=route,failed_count=len(obj.get("failed_units") or []))
        state="ok" if route and not evidence["failed_count"] else "review"
        if live:
            write(evidence)
            if await receive()!={"state":state}: raise ValueError("analysis mismatch")
        print("GPT_VERIFIED" if live else "LOCAL_ONLY",name,device,evidence)
        deliver(state)
    finally:
        if proc:
            proc.stdin.close()
            try:
                await asyncio.wait_for(proc.wait(),5)
            except asyncio.TimeoutError:
                if proc.returncode is None:
                    proc.terminate()
                    await proc.wait()

if __name__=="__main__":
    if len(sys.argv)!=4 or sys.argv[1] not in targets or sys.argv[2] not in ("health","network") or sys.argv[3] not in ("local","live"):
        sys.exit("device health|network local|live")
    try:
        asyncio.run(check(sys.argv[1],sys.argv[2],sys.argv[3]=="live"))
    except Exception as exc:
        sys.exit("BRIDGE_STOPPED "+type(exc).__name__)
