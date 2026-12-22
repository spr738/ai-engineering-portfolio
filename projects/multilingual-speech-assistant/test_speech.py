import unittest
from speech import wer,actions
class TestSpeech(unittest.TestCase):
    def test_wer(self):
        self.assertEqual(wer("one two three","one three"),1/3)
        self.assertEqual(wer("hello","hello"),0)
        with self.assertRaises(ValueError): wer("","hello")
    def test_actions(self): self.assertEqual(actions("Action: review. Hello."),["Action: review."])
if __name__=="__main__": unittest.main()
