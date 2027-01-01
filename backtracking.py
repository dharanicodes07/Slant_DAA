"""Depth-first recursive Backtracking solver for Slant."""
from time import perf_counter
from constraints import partial_feasible, is_complete_solution
from state_space_tree import StateSpaceTree
from solver_result import SolverResult


def solve_backtracking(puzzle, max_trace_nodes=5000):
    start = perf_counter()
    assignments = [None] * puzzle.cell_count
    tree = StateSpaceTree(max_trace_nodes)
    explored = 0
    pruned = 0
    solution = None

    def search(index, parent_id):
        nonlocal explored, pruned, solution
        explored += 1
        if index == puzzle.cell_count:
            if is_complete_solution(puzzle, assignments):
                tree.add(parent_id, index, None, None, "solution", "All cells assigned; all clues match; no loop")
                solution = list(assignments)
                return True
            pruned += 1
            tree.add(parent_id, index, None, None, "pruned", "Complete board failed final validation")
            return False

        # Deterministic ordering makes the state-space tree easy to explain.
        for orientation in ("\\", "/"):
            assignments[index] = orientation
            ok, reason = partial_feasible(puzzle, assignments)
            status = "expanded" if ok else "pruned"
            child_id = tree.add(parent_id, index + 1, index, orientation, status, reason)
            if not ok:
                pruned += 1
                continue
            if search(index + 1, child_id):
                return True
            assignments[index] = None
        assignments[index] = None
        return False

    found = search(0, 0)
    elapsed = perf_counter() - start
    return SolverResult("Backtracking", solution, explored, pruned, elapsed, tree,
                        None, "A valid solution was found." if found else "No solution exists for this puzzle.")
