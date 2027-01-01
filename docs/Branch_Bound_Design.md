# Branch and Bound Design - Slant Puzzle

## Optimisation objective
The Slant rules define a feasibility puzzle. Classical Branch and Bound is an optimisation method, so this project transparently uses an auxiliary objective: minimise the number of `/` diagonals among all valid Slant completions. This is only an algorithm-demonstration objective, not an additional puzzle rule.

## State-space representation
A node stores a partial row-major assignment. The algorithm uses a priority queue ordered by an admissible lower bound on the number of `/` diagonals still required.

## Lower bound
The bound is:

`current number of '/' choices + number of empty cells where '\\' is already infeasible`.

If choosing `\\` in an empty cell already violates a clue feasibility condition or creates a cycle, every valid completion of that state must use `/` in that cell. Counting those forced slashes cannot overestimate the optimum.

## Branching and pruning
For the next cell, try `\\` and `/`. Reject a child immediately if shared partial-feasibility checks fail. Push feasible children into the priority queue. Once an incumbent valid solution exists, prune any state whose lower bound is greater than or equal to the incumbent objective value, because it cannot produce a strictly better solution.

## Complexity
The worst case remains exponential: up to `2^N` assignments for `N` cells. The priority queue can also hold exponentially many states in the worst case. The practical search depends on clue constraints, cycle pruning and the strength of the lower bound.
