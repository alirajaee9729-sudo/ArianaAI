import unittest, os
from types import SimpleNamespace as N
from unittest.mock import patch, MagicMock
import collector as c

class Checks(unittest.TestCase):
    def test_scope(self):
        for key in ["unknown","127.0.0.1","aiagent;id",""]:
            with self.assertRaises(PermissionError):
                c.collect(key)

    @patch.dict(os.environ, CREDENTIALS_DIRECTORY="/mock")
    @patch("collector.linux")
    def test_ssh(self, linux):
        for kind in ["gateway","linux"]:
            with patch.dict(c.DEVICES, lab=dict(kind=kind,ip="10.0.0.2",user="monitor")):
                c.collect("lab")
                args = linux.call_args.args[0]
                self.assertIn("StrictHostKeyChecking=yes",args)
                self.assertIn("BatchMode=yes",args)
                self.assertEqual(args[-1],"10.0.0.2")

    @patch("collector.HTTPSConnection")
    def test_router(self, factory):
        conn = factory.return_value
        conn.getresponse.return_value.status = 200
        conn.getresponse.return_value.read.return_value = b'[{"name":"lab","password":"ignored"}]'
        result = c.router("lab","test","mock",c.ssl.create_default_context())
        self.assertEqual(len(result),7)
        self.assertTrue(all(v==[{"name":"lab"}] for v in result.values()))
        self.assertTrue(all(x.args[0]=="GET" for x in conn.request.call_args_list))
        conn.getresponse.return_value.status = 403
        with self.assertRaises(RuntimeError):
            c.router("lab","test","mock",c.ssl.create_default_context())

    def test_vmware(self):
        class VM: pass
        class Host: pass
        class Store: pass
        vm,host,ds = VM(),Host(),Store()
        vm.snapshot=N(rootSnapshotList=[N(childSnapshotList=[N(childSnapshotList=[])])])
        for obj in [vm,host,ds]:
            obj.name="lab"
            obj.summary=N(runtime=N(powerState="poweredOn"),quickStats=N(
                overallCpuUsage=42,guestMemoryUsage=11,overallMemoryUsage=12),
                freeSpace=100,capacity=120,accessible=True)
        content=MagicMock()
        view=content.viewManager.CreateContainerView.return_value
        view.view=[vm,host,ds]
        rows=c.inventory(content,N(VirtualMachine=VM,HostSystem=Host,Datastore=Store))
        self.assertEqual([x["kind"] for x in rows],["vm","host","storage"])
        self.assertEqual(rows[0]["snapshots"],2)
        view.Destroy.assert_called_once()

if __name__=="__main__":
    unittest.main()
