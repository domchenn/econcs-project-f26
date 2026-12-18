import unittest
import numpy as np
from scipy.optimize import isotonic_regression
from .valuation_robustness import pava
class ValuationTests(unittest.TestCase):
 def test_weighted_monotone_fit(self):
  rng=np.random.default_rng(3369)
  for _ in range(30):
   x=rng.normal(size=30);w=rng.integers(1,24,size=30)
   np.testing.assert_allclose(pava(x,w),isotonic_regression(x,weights=w,increasing=False).x,atol=1e-12)
if __name__=='__main__':unittest.main()
