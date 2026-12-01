import unittest
from benchmark import MODES,VERTICES,big_m,instance,validate

class TestFormulations(unittest.TestCase):
    def test_m_values(self):
        self.assertEqual([big_m(0,r) for r in MODES[0]],[0,5,0])
        self.assertEqual([big_m(1,r) for r in MODES[1]],[5,0,1])
    def test_bounds(self):
        for k in (0,1):
            for a,b,r in MODES[k]:
                M=big_m(k,(a,b,r))
                for x,y in VERTICES[1-k]:
                    self.assertLessEqual(a*x+b*y,r+M)
    def test_integer_equivalence_grid(self):
        for z in (0,1):
            for x in range(9):
                for y in range(8):
                    original=all(a*x+b*y<=r for a,b,r in MODES[z])
                    reformulated=all(a*x+b*y<=r+big_m(k,(a,b,r))*(z if k==0 else 1-z)
                                     for k in (0,1) for a,b,r in MODES[k])
                    self.assertEqual(original,reformulated)
    def test_reproducible(self):
        self.assertEqual(instance(10,42),instance(10,42))
    def test_validator(self):
        d=[(1,1,1,1,1)]
        self.assertTrue(validate(d,9,[(8,1,0)]))
        self.assertFalse(validate(d,9,[(8,1,1)]))
        self.assertFalse(validate(d,8,[(8,1,0)]))
        self.assertFalse(validate(d,9,[(3,2,0.5)]))

if __name__=="__main__":
    unittest.main()
