import json, subprocess, sys, pathlib, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
class CliTest(unittest.TestCase):
    def run_cli(self,*args):
        return subprocess.run([sys.executable,'-m','mcp_transport_choice_cost_simulator_20260723',*args],cwd=ROOT,text=True,capture_output=True,check=True).stdout

    def test_best(self):
        data=json.loads(self.run_cli('examples/transports.csv','--calls','100')); self.assertEqual(data['best']['transport'],'stdio'); self.assertEqual(len(data['options']),3)
