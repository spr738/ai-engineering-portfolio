import unittest
from model import fit,predict,mae,drift
class TestModel(unittest.TestCase):
    def test_fit(self):
        m=fit([(0,1),(1,3),(2,5)])
        self.assertAlmostEqual(predict(m,3),7)
        self.assertAlmostEqual(mae(m,[(3,7)]),0)
        self.assertEqual(drift(m,[1]),0)
    def test_constant(self):
        with self.assertRaises(ValueError): fit([(1,2),(1,4)])
if __name__=="__main__": unittest.main()
