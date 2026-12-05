import unittest
import math
from app import run

class TestPSI(unittest.TestCase):
    def test_same(self):
        self.assertAlmostEqual(run({'boundaries':[0,1],'baseline':[-1,0,1],'current':[-1,0,1]})['psi'],0)
    def test_boundaries(self):
        r=run({'boundaries':[0,1],'baseline':[-1,0,1],'current':[0]}); self.assertEqual([x['baseline_count'] for x in r['bins']],[1,1,1])
    def test_shift(self):
        self.assertGreater(run({'boundaries':[0],'baseline':[-1,-2],'current':[1,2]})['psi'],0)
    def test_empty_bin(self):
        self.assertTrue(math.isfinite(run({'boundaries':[0,1],'baseline':[-1],'current':[2]})['psi']))
    def test_invalid_bounds(self):
        with self.assertRaises(ValueError): run({'boundaries':[1,1],'baseline':[1],'current':[1]})
    def test_invalid_samples(self):
        with self.assertRaises(ValueError): run({'boundaries':[],'baseline':[],'current':[1]})

if __name__ == "__main__":
    unittest.main()
