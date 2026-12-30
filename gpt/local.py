#!/opt/ariana-mcp/venv/bin/python -I
"""Fixed Persian and English diagnostics. No API client or credentials."""
import asyncio,json,re,sys,subprocess,secrets
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client

devices={"aiagent":"aiagent","آریانا":"aiagent","cis1":"cis1","سیس۱":"cis1",
         "gateway":"gateway","گیت وی":"gateway","گیتوی":"gateway","l2tp":"l2tp"}
actions={"وضعیت":"run_diagnostic","سلامت":"run_diagnostic","شبکه":"check_network",
         "وضعیت شبکه":"check_network","تونل":"check_tunnel","پردازنده":"get_cpu_usage",
         "حافظه":"get_memory_usage","رم":"get_memory_usage","دیسک":"get_disk_usage",
         "روتر":"get_mikrotik_status","health":"run_diagnostic","network":"check_network"}
def parse(q):
    q=" ".join(q.lower().replace("ي","ی").replace("ك","ک").replace("\u200c"," ").split())
    for alias,d in devices.items():
        for term,tool in actions.items():
            if q in (term+" "+alias,alias+" "+term):
                router=d in ("gateway","l2tp")
                if router and tool in ("check_tunnel","get_disk_usage"): break
                if not router and tool=="get_mikrotik_status": break
                return d,tool
    raise ValueError("درخواست ناشناخته یا خارج از محدوده")
def deliver(state):
    run=secrets.token_hex(10)
    js="""fetch('http://127.0.0.1:5678/webhook/ariana-phase6',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({run:process.argv[1],state:process.argv[2]})}).then(async r=>{if(!r.ok)throw Error(r.status);console.log(await r.text())})"""
    raw=subprocess.check_output(["docker","exec","ariana-core-n8n-1","node","-e",js,run,state],timeout=15)
    if json.loads(raw)!={"state":state,"run":run}: raise RuntimeError("workflow mismatch")
    print("N8N_VERIFIED",state,run)
async def run(queries):
    tasks=[parse(q) for q in queries]
    async with stdio_client(StdioServerParameters(command="/opt/ariana-mcp/launch")) as pipes,ClientSession(*pipes) as session:
        await session.initialize()
        for d,tool in tasks:
            async def get(t):
                res=await asyncio.wait_for(session.call_tool(t,{"device":d}),8)
                if res.isError: raise RuntimeError("MCP unavailable or snapshot expired")
                data=json.loads(res.content[0].text)
                if data["device"]!=d or data["age_seconds"]>600: raise RuntimeError("invalid result")
                return data
            diag=await get("run_diagnostic")
            data=diag if tool=="run_diagnostic" else await get(tool)
            if data["utc"]!=diag["utc"]: raise RuntimeError("snapshot mismatch")
            findings=[]
            if not diag["default_present"]: findings.append("مسیر پیش‌فرض موجود نیست")
            if diag["failed_units"]: findings.append("سرویس ناموفق "+", ".join(diag["failed_units"]))
            print(d,tool,json.dumps(data,ensure_ascii=False))
            print("؛ ".join(findings) or "در بررسی مسیر و سرویس‌های قابل مشاهده خطایی دیده نشد")
            deliver("review" if findings else "ok")
if __name__=="__main__":
    try:
        queries=sys.argv[1:] or [input("درخواست: ")]
        if len(queries)>8: raise ValueError("حداکثر ۸ درخواست")
        asyncio.run(run(queries))
    except (ValueError,RuntimeError) as e:
        sys.exit(str(e))
