import unittest
from forecast import backtest,fit
class TestForecast(unittest.TestCase):
    def test_constant(self):
        r=backtest([10]*15,3)
        self.assertLess(r["mae"],.01)
        self.assertEqual(r["seasonal_naive_mae"],0)
    def test_short(self):
        with self.assertRaises(ValueError): fit([1,2],4)
if __name__=="__main__": unittest.main()
