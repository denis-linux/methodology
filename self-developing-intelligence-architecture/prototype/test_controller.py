import tempfile, unittest
from controller import run, route
class Tests(unittest.TestCase):
    def test_full(self):
        with tempfile.TemporaryDirectory() as d:
            s=run(d); self.assertEqual(s['status'],'stop'); self.assertEqual(s['spent'],10); self.assertEqual(s['artifacts']['evaluation.json']['correct'],4); self.assertEqual(s['artifacts']['evaluation.json']['baseline'],2)
    def test_resume(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(run(d,3)['next'],4); self.assertEqual(run(d,7)['status'],'stop'); self.assertEqual(run(d)['spent'],10)
    def test_negation(self): self.assertEqual(route('no memory',{'memory':'ram'}),'none')
    def test_unknown(self): self.assertEqual(route('weather',{'memory':'ram'}),'none')
    def test_zero_budget(self):
        with tempfile.TemporaryDirectory() as d: self.assertEqual(run(d,0)['spent'],0)
if __name__=='__main__': unittest.main()
