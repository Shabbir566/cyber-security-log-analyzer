import unittest
from analyzer import analyze
class Tests(unittest.TestCase):
    def test_empty(self): self.assertEqual(analyze([])['alerts'],[])
    def test_threshold(self): self.assertEqual(len(analyze([{'ip':'192.0.2.1','event':'FAILED'}]*3)['alerts']),1)
    def test_below_threshold(self): self.assertEqual(analyze([{'ip':'192.0.2.1','event':'FAILED'}]*2)['alerts'],[])
    def test_success(self): self.assertEqual(analyze([{'ip':'192.0.2.1','event':'SUCCESS'}]*5)['failed_logins'],0)
if __name__=='__main__': unittest.main()
