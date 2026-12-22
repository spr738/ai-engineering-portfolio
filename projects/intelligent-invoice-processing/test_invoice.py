import unittest
from invoice import extract
class TestInvoice(unittest.TestCase):
    def test_reconcile(self):
        r=extract("Invoice: A1\nDate: 2026-01-01\nItem: Cable | 2 | 10.00\nTotal: 20.00")
        self.assertFalse(r["needs_review"])
        self.assertEqual(r["subtotal"],"20.00")
    def test_mismatch(self):
        self.assertTrue(extract("Item: Cable | 2 | 10\nTotal: 19")["needs_review"])
if __name__=="__main__": unittest.main()
