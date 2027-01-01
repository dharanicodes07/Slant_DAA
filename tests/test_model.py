import unittest
from slant_model import Puzzle

class ModelTests(unittest.TestCase):
    def test_dimensions_and_edges(self):
        p = Puzzle("one", ((1,0),(0,1)))
        self.assertEqual((p.rows,p.cols,p.cell_count),(1,1,1))
        self.assertEqual(p.vertex_of_cell(0,"\\"),((0,0),(1,1)))
        self.assertEqual(p.vertex_of_cell(0,"/"),((0,1),(1,0)))
    def test_rejects_ragged_grid(self):
        with self.assertRaises(ValueError): Puzzle("bad",((1,0),(1,)))

if __name__ == "__main__": unittest.main()
