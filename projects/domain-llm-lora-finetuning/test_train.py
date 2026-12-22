import unittest
from pathlib import Path
from train import load_examples,prompt
class TestData(unittest.TestCase):
    def test_split(self):
        tr,va=load_examples(Path(__file__).with_name("examples.jsonl"))
        self.assertTrue(tr and va)
        self.assertFalse({r["question"] for r in tr}&{r["question"] for r in va})
    def test_prompt(self): self.assertIn("Response:",prompt("Hello"))
if __name__=="__main__": unittest.main()
