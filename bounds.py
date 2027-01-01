"""Admissible lower bound for the Branch and Bound objective."""
from constraints import partial_feasible


def slash_lower_bound(puzzle, assignments):
    """Lower bound = existing '/' count + cells whose '\\' choice is already impossible.

    If choosing backslash in a still-empty cell violates a current constraint,
    every valid completion of this state must choose slash in that cell. Counting
    these forced slashes cannot overestimate the minimum possible slash count.
    """
    bound = sum(x == "/" for x in assignments)
    for index, current in enumerate(assignments):
        if current is not None:
            continue
        trial = list(assignments)
        trial[index] = "\\"
        feasible, _ = partial_feasible(puzzle, trial)
        if not feasible:
            bound += 1
    return bound
