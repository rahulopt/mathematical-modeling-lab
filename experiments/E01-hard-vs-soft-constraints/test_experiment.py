import unittest
from experiment import expected,validate

class TestAnalytical(unittest.TestCase):
    def test_low(self):
        self.assertEqual(expected(800,5),(5000,0,0))
    def test_tie(self):
        self.assertEqual(expected(800,8),(8000,0,800))
    def test_high(self):
        self.assertEqual(expected(800,10),(8400,800,800))
    def test_full(self):
        self.assertEqual(expected(1000,50),(8000,1000,1000))
    def test_hard_infeasible(self):
        validate({"status":"INFEASIBLE"},800)
    def test_valid_shortage(self):
        validate(dict(status="OPTIMAL",objective=8400,allocation=[200,200,200,200,0],shortage=[0,0,0,0,200]),800,10)

if __name__=="__main__":
    unittest.main()
