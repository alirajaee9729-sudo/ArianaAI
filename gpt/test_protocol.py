"""Protocol tests with synthetic HTTP responses. Never contact OpenAI."""
import io,json,os,runpy,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from contextlib import redirect_stdout

class Protocol(unittest.TestCase):
    def exercise(self,mode,tool,target="node1",status=200):
        with tempfile.TemporaryDirectory() as d,patch.dict(os.environ,STATE_DIRECTORY=d,CREDENTIALS_DIRECTORY=d),patch("http.client.HTTPSConnection") as http:
            Path(d,"openai").write_text("dummy")
            r=http.return_value.getresponse.return_value
            r.status=status
            call=dict(type="function_call",name=tool,arguments=json.dumps({"device":target}),call_id="test")
            msg=dict(type="message",content=[dict(text="review")])
            r.read.side_effect=[json.dumps(dict(status="completed",output=[x],error=dict(code="credit_balance_exhausted",message="test"))).encode() for x in (call,msg)]
            stream=io.StringIO(json.dumps(dict(target="node1",mode=mode))+"\n"+json.dumps(dict(route=False,failed_count=1))+"\n")
            with patch("sys.stdin",stream),redirect_stdout(io.StringIO()) as out:
                runpy.run_path("api.py")
            self.assertEqual(json.loads(out.getvalue().splitlines()[-1]),dict(state="review"))
            body=json.loads(http.return_value.request.call_args.args[2])
            self.assertEqual(body["input"][-1]["call_id"],"test")
            self.assertFalse(body["store"])
    def test_allowed(self):
        self.exercise("health","run_diagnostic")
        self.exercise("network","check_network")
    def test_scope(self):
        with self.assertRaisesRegex(SystemExit,"SCOPE_ERROR"):
            self.exercise("health","run_diagnostic","node4")
    def test_change_denied(self):
        with self.assertRaisesRegex(SystemExit,"TOOL_MISMATCH"):
            self.exercise("health","restart_allowed_service")
    def test_quota(self):
        with self.assertRaisesRegex(SystemExit,"credit_balance_exhausted"):
            self.exercise("network","check_network",status=429)
unittest.main()
