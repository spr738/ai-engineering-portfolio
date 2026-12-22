import unittest
from vision import detect
class TestVision(unittest.TestCase):
    def test_components(self):
        boxes=detect([[0,0,255,0,0],[0,0,255,0,0]],min_area=4)
        self.assertEqual(len(boxes),2)
        self.assertEqual(boxes[0]["area"],4)
    def test_clean(self): self.assertEqual(detect([[255]*3]*3),[])
if __name__=="__main__": unittest.main()
