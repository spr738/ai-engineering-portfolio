import unittest
from agent import run
class TestAgent(unittest.TestCase):
    def test_approval(self):
        rows=[{"id":"a","amount":1100}]
        self.assertEqual(run(rows)["status"],"awaiting_approval")
        self.assertEqual(run(rows,True)["report"]["over_limit"],["a"])
    def test_invalid(self):
        with self.assertRaises(ValueError): run([{"id":"a","amount":-1}])
if __name__=="__main__": unittest.main()
