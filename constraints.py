"""Shared partial and complete Slant validity checks for both solvers."""
from graph import has_cycle


def degree_counts(puzzle, assignments):
    degrees = [[0] * (puzzle.cols + 1) for _ in range(puzzle.rows + 1)]
    for index, orientation in enumerate(assignments):
        if orientation is None:
            continue
        for r, c in puzzle.vertex_of_cell(index, orientation):
            degrees[r][c] += 1
    return degrees


def partial_feasible(puzzle, assignments):
    """A partial board is feasible only if no clue is exceeded or made unreachable."""
    if len(assignments) != puzzle.cell_count:
        return False, "Assignment count does not match the board."
    if any(x not in (None, "/", "\\") for x in assignments):
        return False, "An unknown diagonal orientation was supplied."
    if has_cycle(puzzle, assignments):
        return False, "A selected diagonal would create a loop."

    degrees = degree_counts(puzzle, assignments)
    for r in range(puzzle.rows + 1):
        for c in range(puzzle.cols + 1):
            target = puzzle.clues[r][c]
            if target is None:
                continue
            current = degrees[r][c]
            possible = sum(assignments[i] is None
                           for i in puzzle.cells_touching_vertex(r, c))
            if current > target:
                return False, f"Clue ({r},{c}) is already exceeded: {current}>{target}."
            if current + possible < target:
                return False, f"Clue ({r},{c}) can no longer reach {target}."
    return True, ""


def is_complete_solution(puzzle, assignments):
    if len(assignments) != puzzle.cell_count or any(x is None for x in assignments):
        return False
    feasible, _ = partial_feasible(puzzle, assignments)
    if not feasible:
        return False
    degrees = degree_counts(puzzle, assignments)
    for r in range(puzzle.rows + 1):
        for c in range(puzzle.cols + 1):
            target = puzzle.clues[r][c]
            if target is not None and degrees[r][c] != target:
                return False
    return True
