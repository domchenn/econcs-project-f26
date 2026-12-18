import unittest
from .two_team import solve
class PreferenceTests(unittest.TestCase):
    def test_separate_weights_give_opposite_dominance(self):
        pay={p:[{'playoff_probability':.6 if a=='C' else 0,'draft_ws':0 if a=='C' else 2} for a in p] for p in ('CC','CT','TC','TT')}
        u,br,pure,mix=solve(pay,.1,eta_b=.5)
        self.assertEqual(pure,['CT']);self.assertIsNone(mix)
        self.assertEqual(solve(pay,.1),solve(pay,.1,eta_b=.1))
    def test_asymmetric_mixed_indifference(self):
        q={'CC':(1,0),'CT':(0,1),'TC':(0,1),'TT':(1,0)}
        pay={p:[{'playoff_probability':q[p][i],'draft_ws':1 if p[i]=='C' else 0} for i in range(2)] for p in q}
        _,_,pure,mix=solve(pay,.2,eta_b=.4)
        self.assertEqual(pure,[]);self.assertAlmostEqual(mix[0],.7);self.assertAlmostEqual(mix[1],.4)
if __name__=='__main__':unittest.main()
