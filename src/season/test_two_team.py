"""Independent checks for conservation, dependence and finite-game solution."""
import unittest
from .two_team import joint_records,matchup,binomial,solve
from .run_warriors import postseason_options
from .dominant_strategies import classify

class TwoTeamTests(unittest.TestCase):
    def test_strict_weak_and_opponent_dependent_dominance(self):
        for gaps,label in [((-1,-2),'strict_C'),((1,2),'strict_T'),
                           ((-1,1),'opponent_dependent'),((1,-1),'opponent_dependent'),
                           ((0,-1),'weak_C'),((-1,0),'weak_C'),
                           ((0,1),'weak_T'),((1,0),'weak_T'),((0,0),'indifferent')]:
            self.assertEqual(classify(*gaps),label)

    def test_shared_complements(self):
        for pa in (.2,25/82,43/82,50/82):
            for pb in (.2,25/82,43/82,50/82):
                self.assertAlmostEqual(matchup(pa,pb)+matchup(pb,pa),1)
        self.assertAlmostEqual(matchup(43/82,.2),172/211)

    def test_no_shared_games_independent(self):
        joint,_=joint_records(.4,.2,0)
        x,y=binomial(82,.4),binomial(82,.2)
        for a in range(83):
            for b in range(83): self.assertAlmostEqual(joint[a][b],x[a]*y[b],places=14)

    def test_full_shared_season_conserves_wins(self):
        joint,_=joint_records(.4,.2,82)
        for a,row in enumerate(joint):
            for b,p in enumerate(row):
                if a+b!=82: self.assertEqual(p,0)

    def test_playin_not_independent_qualification(self):
        paths=postseason_options(tuple(range(1,16)))
        self.assertTrue(all(len(p)==8 for p in paths))
        self.assertFalse(any(9 in p and 10 in p for p in paths))
        self.assertEqual(sum(7 in p for p in paths),6)
        self.assertEqual(sum(9 in p for p in paths),2)

    def test_solver_on_known_games(self):
        def wrap(matrix):
            return {p:[{'playoff_probability':v,'draft_ws':0} for v in pair] for p,pair in matrix.items()}
        matching=wrap({'CC':(1,0),'CT':(0,1),'TC':(0,1),'TT':(1,0)})
        _,_,pure,mix=solve(matching,0)
        self.assertEqual(pure,[]);self.assertEqual(mix,(.5,.5))
        coordination=wrap({'CC':(1,1),'CT':(0,0),'TC':(0,0),'TT':(1,1)})
        self.assertEqual(solve(coordination,0)[2],['CC','TT'])
        indifferent=wrap({p:(.5,.5) for p in ('CC','CT','TC','TT')})
        self.assertEqual(len(solve(indifferent,0)[2]),4)

if __name__=='__main__': unittest.main()
