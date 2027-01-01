"""Best-first Branch and Bound solver for Slant.

The puzzle itself is a feasibility problem. To make this a classical optimisation
Branch-and-Bound demonstration, this solver minimises the auxiliary objective
'number of / diagonals' among all valid Slant completions. This is NOT an extra
Slant rule; it is only a transparent algorithm-comparison objective.
"""
import heapq
from itertools import count
from time import perf_counter
from constraints import partial_feasible, is_complete_solution
from bounds import slash_lower_bound
from state_space_tree import StateSpaceTree
from solver_result import SolverResult


def solve_branch_bound(puzzle, max_trace_nodes=5000):
    start = perf_counter()
    tree = StateSpaceTree(max_trace_nodes)
    explored = 0
    pruned = 0
    best_solution = None
    best_value = None
    sequence = count()
    initial = tuple([None] * puzzle.cell_count)
    heap = [(slash_lower_bound(puzzle, initial), 0, next(sequence), initial, 0)]

    while heap:
        lower_bound, depth, _, state, parent_id = heapq.heappop(heap)
        if best_value is not None and lower_bound >= best_value:
            pruned += 1
            tree.add(parent_id, depth, None, None, "pruned", f"Bound {lower_bound} cannot beat incumbent {best_value}")
            continue
        explored += 1
        if depth == puzzle.cell_count:
            if is_complete_solution(puzzle, state):
                value = sum(x == "/" for x in state)
                if best_value is None or value < best_value:
                    best_value, best_solution = value, list(state)
                    tree.add(parent_id, depth, None, None, "solution", f"Valid completion; objective = {value} slashes")
            else:
                pruned += 1
            continue

        # Backslash is considered first because the objective penalises slashes.
        for orientation in ("\\", "/"):
            child = list(state)
            child[depth] = orientation
            child = tuple(child)
            ok, reason = partial_feasible(puzzle, child)
            if not ok:
                pruned += 1
                tree.add(parent_id, depth + 1, depth, orientation, "pruned", reason)
                continue
            child_bound = slash_lower_bound(puzzle, child)
            child_id = tree.add(parent_id, depth + 1, depth, orientation, "queued",
                                f"Admissible lower bound = {child_bound}")
            if best_value is not None and child_bound >= best_value:
                pruned += 1
                if child_id is not None:
                    tree.nodes[child_id].status = "pruned"
                    tree.nodes[child_id].reason = f"Bound {child_bound} cannot beat incumbent {best_value}"
                continue
            heapq.heappush(heap, (child_bound, depth + 1, next(sequence), child, child_id))

    elapsed = perf_counter() - start
    message = (f"Optimal valid completion found with {best_value} '/' diagonals."
               if best_solution is not None else "No valid completion exists for this puzzle.")
    return SolverResult("Branch and Bound", best_solution, explored, pruned,
                        elapsed, tree, best_value, message)
