"""Check planner benchmarks against an independent linear program."""
import unittest
import numpy as np
from scipy.optimize import linprog
from .equilibrium_efficiency import lottery_improvement,dominates
class EfficiencyTests(unittest.TestCase):
 def test_lottery_frontier_against_lp(self):
  rng=np.random.default_rng(3369)
  for _ in range(100):
   a=rng.normal(size=(4,2));weights=rng.dirichlet(np.ones(4));point=weights@a
   res=linprog(-a.sum(axis=1),A_ub=-a.T,b_ub=-point,A_eq=np.ones((1,4)),b_eq=[1],bounds=(0,None),method='highs')
   self.assertTrue(res.success)
   self.assertAlmostEqual(lottery_improvement(dict(enumerate(a)),point),-res.fun-sum(point),places=7)
 def test_coordination_trap(self):
  u={'CC':[3,3],'CT':[0,2],'TC':[2,0],'TT':[1,1]}
  self.assertTrue(dominates(u['CC'],u['TT']))
  self.assertAlmostEqual(lottery_improvement(u,u['TT']),4)
 def test_randomization_can_help_without_pure_dominator(self):
  u={'CC':[4,0],'CT':[0,4],'TC':[1,1],'TT':[0,0]}
  self.assertFalse(any(dominates(v,[1,1]) for v in (u['CC'],u['CT'])))
  self.assertAlmostEqual(lottery_improvement(u,[1,1]),2)
if __name__=='__main__':unittest.main()
