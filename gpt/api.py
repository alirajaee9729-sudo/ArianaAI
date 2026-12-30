import json, os, sys, http.client, time, fcntl
from pathlib import Path
from datetime import datetime, timezone
from ssl import create_default_context

def budget():
    file=Path(os.environ["STATE_DIRECTORY"])/"usage"
    with file.open("a+") as f:
        fcntl.flock(f,fcntl.LOCK_EX)
        f.seek(0)
        now=time.time()
        ticks=[float(x) for x in f if now-float(x)<86400]
        if len(ticks)>=20 or sum(now-x<60 for x in ticks)>=4:
            sys.exit("RATE_LIMIT")
        f.write(str(now)+"\n")
        f.flush()

def send(data):
    try:
        return request_once(data)
    except TimeoutError:
        print(json.dumps({"error":"API_TIMEOUT"}),flush=True)
        sys.exit("API_TIMEOUT")
def request_once(data):
    key=(Path(os.environ["CREDENTIALS_DIRECTORY"])/"openai").read_text().strip()
    budget()
    c=http.client.HTTPSConnection("api.openai.com",timeout=30,context=create_default_context())
    c.request("POST","/v1/responses",json.dumps(data),{"Content-Type":"application/json","Authorization":"Bearer "+key})
    r=c.getresponse()
    if r.status!=200:
        import re
        try:
            err=json.loads(r.read(16384))["error"]
            code=err.get("code") or err.get("type")
            msg=str(err.get("message","")).lower()
        except (ValueError,TypeError,KeyError,AttributeError):
            code,msg=None,""
        if not re.fullmatch("[a-z_]{3,60}",str(code)):
            code="unspecified"
        hints=[s for s in ("quota","billing","rate limit","tokens per min","requests per min","credits","spend limit","budget","capacity") if s in msg]
        sys.exit("OPENAI_HTTP_"+str(r.status)+" "+code+" "+str(hints))
    j=json.loads(r.read(256000))
    if j.get("status")!="completed":
        sys.exit("INCOMPLETE")
    return j["output"]

devices=["node1","node2","node3","node4"]
tools=[dict(type="function",name=name,description=desc,strict=True,
    parameters={"type":"object","properties":{"device":{"type":"string","enum":devices}},
    "required":["device"],"additionalProperties":False}) for name,desc in [
    ("run_diagnostic","Check default route and failed units"),
    ("check_network","Check default route only")]]
req=json.loads(sys.stdin.readline())
target=req["target"]
if target not in devices or req["mode"] not in ("health","network"):
    sys.exit("INVALID")
task="Check default route and failed units" if req["mode"]=="health" else "Check default route only"
base=dict(model="gpt-4.1-mini",store=False,max_output_tokens=180,
    instructions="Limited operations. Select the matching read-only tool for the requested node. Never initiate changes. After evidence reply with exactly ok or review. Missing route or any failed units means review.")
inputs=[{"role":"user","content":task+" for "+target}]
out=send(dict(base,input=inputs,tools=tools,tool_choice="required",parallel_tool_calls=False))
calls=[i for i in out if i["type"]=="function_call"]
if len(calls)!=1 or json.loads(calls[0]["arguments"])!={"device":target}:
    sys.exit("SCOPE_ERROR")
call=calls[0]
if call["name"]!=("run_diagnostic" if req["mode"]=="health" else "check_network"):
    sys.exit("TOOL_MISMATCH")
print(json.dumps({"tool":call["name"]}),flush=True)
evidence=json.loads(sys.stdin.readline())
inputs+=out+[dict(type="function_call_output",call_id=call["call_id"],output=json.dumps(evidence))]
reply=send(dict(base,input=inputs,tools=tools,tool_choice="none"))
state=next(i["content"][0]["text"] for i in reply if i["type"]=="message").strip().lower()
if state not in ("ok","review"):
    sys.exit("INVALID_REPLY")
print(json.dumps({"state":state}),flush=True)
