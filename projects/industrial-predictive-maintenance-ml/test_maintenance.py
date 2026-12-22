import unittest
from maintenance import dataset,train,evaluate,demo
class TestMaintenance(unittest.TestCase):
    def test_metrics(self):
        r=demo()["holdout"]
        self.assertEqual(sum(r[k] for k in ("tp","fp","tn","fn")),240)
        self.assertTrue(0<=r["recall"]<=1)
    def test_repeatable(self):
        self.assertEqual(dataset(machines=2),dataset(machines=2))
if __name__=="__main__": unittest.main()
