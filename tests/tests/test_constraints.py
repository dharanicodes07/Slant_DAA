import unittest
from slant_model import Puzzle
from constraints import partial_feasible, is_complete_solution, degree_counts
from graph import has_cycle

class ConstraintTests(unittest.TestCase):
    def test_complete_one_cell_solution(self):
        p=Puzzle("one",((1,0),(0,1)))
        self.assertTrue(is_complete_solution(p,["\\"]))
        self.assertFalse(is_complete_solution(p,["/"]))
    def test_unreachable_clue_pruned(self):
        p=Puzzle("one",((1,0),(0,1)))
        ok, reason=partial_feasible(p,["/"])
        self.assertFalse(ok)
        self.assertTrue(reason)
    def test_cycle_detection(self):
        p=Puzzle("two",((None,None,None),(None,None,None),(None,None,None)))
        # Four diagonal edges form a diamond: top-left /, top-right \\,
        # bottom-left \\, bottom-right /.
        self.assertTrue(has_cycle(p,["/","\\","\\","/"]))
        self.assertFalse(has_cycle(p,["\\","/","/","\\"]))

if __name__ == "__main__": unittest.main()

