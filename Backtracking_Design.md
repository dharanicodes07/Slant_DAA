# Backtracking Design - Slant Puzzle

## State-space representation
A search state is a partial assignment of diagonals to the cells in row-major order. Each cell has two possible branches: `\\` or `/`. The root state has no assigned cells. A node at depth `d` represents decisions for the first `d` cells.

## Search procedure
1. If every cell is assigned, validate all numbered vertex degrees and the no-loop rule.
2. Select the next cell in row-major order.
3. Tentatively assign `\\`, then test partial feasibility.
4. Recurse only if the assignment does not exceed a clue, make a clue unreachable, or create a cycle.
5. Undo the assignment and try `/`.
6. Return the first complete valid board; otherwise report no solution.

## Pruning conditions
For a numbered vertex with target `k`, current selected degree `d`, and `p` still-unassigned adjacent cells, prune when `d > k` or `d + p < k`. Also prune if the selected graph contains a cycle.

## Complexity
For `N = rows * columns`, the worst-case number of complete assignments is `2^N`. The worst-case running time is exponential, with polynomial work per state for the degree and graph checks. The recursion stack is `O(N)`; the optional recorded state-space trace uses space proportional to the number of recorded search states.
