import unittest
from slant_model import Puzzle
from bounds import slash_lower_bound

class BoundTests(unittest.TestCase):
    def test_bound_never_below_current_slash_count(self):
        p = Puzzle("one", ((1,0),(0,1)))
        self.assertGreaterEqual(slash_lower_bound(p, ["/", None]), 1)

    def test_empty_board_bound_is_nonnegative(self):
        p = Puzzle("one", ((1,0),(0,1)))
        self.assertGreaterEqual(slash_lower_bound(p, [None]), 0)

if __name__ == "__main__":
    unittest.main()
