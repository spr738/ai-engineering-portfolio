import unittest
from recommend import Recommender,split,evaluate
class TestRecommend(unittest.TestCase):
    def test_no_seen(self):
        m=Recommender([("a","x"),("b","x"),("b","y")])
        self.assertEqual(m.recommend("a"),["y"])
    def test_split(self):
        tr,te=split([["a","x",1],["a","y",2]])
        self.assertEqual(tr,[("a","x")]);self.assertEqual(te,{"a":"y"})
if __name__=="__main__": unittest.main()
