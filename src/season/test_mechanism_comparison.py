"""Independent path-level tests for overlapping 2027 playoff/lottery membership."""
import itertools
import unittest
from .mechanism_comparison import playin_paths,eligibility

class EligibilityTests(unittest.TestCase):
    def setUp(self):
        self.east=tuple(f'E{i}' for i in range(1,16));self.west=tuple(f'W{i}' for i in range(1,16))
        self.order=tuple(t for i in range(15,0,-1) for t in (f'E{i}',f'W{i}'))
        self.conf={t:('East' if t[0]=='E' else 'West') for t in self.order}
        self.ep=list(playin_paths(self.east));self.wp=list(playin_paths(self.west))

    def test_seven_eight_outcomes(self):
        # Product ordering is first-game result, 9/10 result, then final result.
        for index,lottery,playoff in [(0,False,True),(4,True,True),(5,True,False)]:
            cats,q=eligibility(self.order,self.conf,self.ep[index],self.wp[0])
            self.assertEqual(cats['E7']==3,lottery)
            self.assertEqual('E7' in q,playoff)

    def test_nine_ten_category_independent_of_later_result(self):
        for e in self.ep:
            cats,_=eligibility(self.order,self.conf,e,self.wp[0])
            self.assertEqual(cats['E9'],2);self.assertEqual(cats['E10'],2)
        self.assertTrue(any('E9' in e[0] for e in self.ep))
        self.assertTrue(any('E10' in e[0] for e in self.ep))

    def test_identical_qualifiers_can_have_different_categories(self):
        self.assertEqual(self.ep[0][0],self.ep[4][0])
        c0,_=eligibility(self.order,self.conf,self.ep[0],self.wp[0])
        c1,_=eligibility(self.order,self.conf,self.ep[4],self.wp[0])
        self.assertEqual((c0['E7'],c0['E8']),(4,3))
        self.assertEqual((c1['E7'],c1['E8']),(3,4))

    def test_all_paths_counts_and_worst_three(self):
        for east,west in itertools.product(self.ep,self.wp):
            cats,q=eligibility(self.order,self.conf,east,west)
            self.assertEqual([sum(v==i for v in cats.values()) for i in range(5)],[3,7,4,2,14])
            self.assertEqual({t for t,c in cats.items() if c==0},set(self.order[:3]))
            self.assertEqual(sum(t in q and c<4 for t,c in cats.items()),2)
            self.assertTrue(all(t in q for t,c in cats.items() if c==4))

if __name__=='__main__':unittest.main()
