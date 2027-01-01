import unittest
from pathlib import Path
from puzzle_io import load_puzzle
from backtracking import solve_backtracking
from constraints import is_complete_solution

class BacktrackingTests(unittest.TestCase):
    def test_solves_sample(self):
        p=load_puzzle(Path(__file__).parents[1]/"examples"/"slant_3x3.json")
        result=solve_backtracking(p)
        self.assertIsNotNone(result.solution)
        self.assertTrue(is_complete_solution(p,result.solution))
        self.assertGreater(result.explored_nodes,0)
        self.assertGreater(len(result.tree.nodes),1)

    def test_reports_unsatisfiable_puzzle(self):
        from slant_model import Puzzle
        p=Puzzle("impossible", ((0,0),(0,0)))
        result=solve_backtracking(p)
        self.assertIsNone(result.solution)

if __name__ == "__main__": unittest.main()
