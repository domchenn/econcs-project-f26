import unittest
from .league_normalization import crossing,ranking
class NormalizationTests(unittest.TestCase):
 def test_analytic_root(self):
  self.assertAlmostEqual(crossing(1,-.5),1/3)
  self.assertIsNone(crossing(1,1))
  self.assertIsNone(crossing(1,2))
  self.assertEqual(crossing(1,0),0)
  self.assertEqual(crossing(0,-1),1)
 def test_bounds_preserve_selection(self):
  def r(c,d):return dict(expected_competing_teams=c,weak_target_mean_draft_ws=d)
  years={'2019':[r(0,10)],'2027':[r(0,8),r(2,8)]}
  self.assertEqual(ranking(years,10,0)[0],'2019 robustly higher')
  self.assertEqual(ranking(years,10,1)[0],'selection dependent or tied')
 def test_scale_changes_weight_not_raw_tradeoff(self):
  a=crossing(1,-6/15);b=crossing(1,-6/22)
  self.assertGreater(a,b)
  self.assertAlmostEqual(15*a/(1-a),6)
  self.assertAlmostEqual(22*b/(1-b),6)
if __name__=='__main__':unittest.main()
