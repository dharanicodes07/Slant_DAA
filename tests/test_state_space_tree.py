import unittest
from state_space_tree import StateSpaceTree

class StateSpaceTreeTests(unittest.TestCase):
    def test_parent_and_depth_are_recorded(self):
        tree = StateSpaceTree()
        child = tree.add(0, 1, 0, "\\", "expanded")
        self.assertEqual(child, 1)
        self.assertEqual(tree.nodes[1].parent_id, 0)
        self.assertEqual(tree.nodes[1].depth, 1)

    def test_trace_limit_is_safe(self):
        tree = StateSpaceTree(max_nodes=2)
        tree.add(0, 1, 0, "/", "pruned")
        missing_id = tree.add(1, 2, 1, "\\", "solution")
        self.assertTrue(tree.truncated)
        self.assertIsNone(missing_id)
        self.assertEqual(len(tree.nodes), 2)

if __name__ == "__main__":
    unittest.main()
