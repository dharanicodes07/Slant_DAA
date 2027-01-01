# Contributing

**Slant Puzzle Solver · Design and Analysis of Algorithms · B.Tech CSE · Amrita Vishwa Vidyapeetham, Coimbatore**

This guide describes the team's file ownership and the workflow for contributing to the shared repository.

## Team responsibilities

| Team member | Responsibility | Files owned | Tests and documentation |
| --- | --- | --- | --- |
| **Dharani N** · `CB.SC.U4CSE25016` | Recursive Backtracking, state-space tree and common solver-result structure. | `backtracking.py`, `state_space_tree.py`, `solver_result.py` | `tests/test_backtracking.py`, `tests/test_state_space_tree.py`, `docs/Backtracking_Design.md` |
| **Nishanth SJ** · `CB.SC.U4CSE25041` | Slant board model, graph representation, cycle detection and clue constraints. | `slant_model.py`, `graph.py`, `constraints.py` | `tests/test_model.py`, `tests/test_constraints.py` |
| **Jayaprathanya RG** · `CB.SC.U4CSE25045` | Branch and Bound, lower-bound calculation and pruning. | `bounds.py`, `branch_bound.py` | `tests/test_bounds.py`, `tests/test_branch_bound.py`, `docs/Branch_Bound_Design.md` |
| **Tatsam Kumar** · `CB.SC.U4CSE25061` | Puzzle input, Tkinter GUI, application integration and benchmarking. | `puzzle_io.py`, `gui.py`, `main.py`, `benchmark.py`, `examples/` | `tests/test_integration.py`, `README.md`, `requirements.txt`, `.gitignore`, `docs/GUI_Design.md` |

## File dependencies

- `slant_model.py` and `graph.py` provide the board and graph representation used by the other modules.
- `constraints.py` provides the shared clue-feasibility and cycle checks used by both exact solvers.
- `solver_result.py` defines the common result structure returned by the solvers.
- `state_space_tree.py` stores the search decisions and trace information displayed by the GUI.
- `backtracking.py` and `branch_bound.py` use the shared model, constraints and result structure.
- `gui.py` and `main.py` connect the model, puzzle input and solver modules into the application.

## Working in the shared repository

Repository: [Slant_DAA](https://github.com/dharanicodes07/Slant_DAA)

### 1. Clone or update the repository

```bash
git clone https://github.com/dharanicodes07/Slant_DAA.git
cd Slant_DAA
```

For an existing local copy:

```bash
git switch main
git pull --ff-only origin main
```

### 2. Create a branch for your work

Create a separate branch for each task. Suggested branch names:

```text
dharani/backtracking
nishanth/model-constraints
jayaprathanya/branch-and-bound
tatsam/gui-integration
```

Example:

```bash
git switch -c dharani/backtracking
```

### 3. Add and test your assigned files

Place files in their assigned locations in the repository. Before committing, review your changes and run the relevant tests.

```bash
git status
git diff --check
git diff
```

Stage only the files you changed:

```bash
git add path/to/your-file.py path/to/your-test.py
git diff --cached
git commit -m "Describe the change"
```

### 4. Push and open a pull request

```bash
git push -u origin your-branch-name
```

On GitHub, open a pull request from your branch into `main`. Include a short description of the changes and the test command you ran. Ask a teammate to review the pull request before merging.

## Recommended integration order

| Order | Contribution | Reason |
| --- | --- | --- |
| 1 | Nishanth: `slant_model.py`, `graph.py` and their tests | Establishes the common board and graph representation. |
| 2 | Nishanth: `constraints.py` and its tests | Provides the shared clue and cycle validation used by both solvers. |
| 3 | Dharani: `solver_result.py`, `state_space_tree.py` and their tests | Establishes the common solver output and search-trace interfaces. |
| 4 | Dharani: `backtracking.py`; Jayaprathanya: `bounds.py` and `branch_bound.py` with tests | Adds the two Review 1 algorithms on top of the shared foundation. |
| 5 | Tatsam: `puzzle_io.py`, `examples/`, `gui.py` and `main.py` | Integrates the input handling and user interface with the completed solver modules. |
| 6 | Tatsam: integration tests, `benchmark.py` and final README updates; all members verify their own modules | Checks that the complete application works as one project. |

## Test commands

Run commands from the project root.

```bash
py -m unittest discover -s tests -v
py main.py
py benchmark.py
```

Use `python` instead of `py` if that is the Python launcher configured on your computer.\

## Ordered follow-up work

The tasks below are review and improvement suggestions for the Slant Puzzle Review 1 implementation. Work in the order shown because the solvers, GUI and tests depend on the shared model and constraints. Use the suggested commit subjects only after making and testing the corresponding change. Do not create commits for unchanged files or verification-only work.

### Nishanth SJ

1. **R1 / board model and graph**. Review `Puzzle` dimensions, clue validation, cell-to-vertex mapping and the graph's disjoint-set/cycle operations. Add regression cases for both diagonal orientations, invalid cell indices and graph connectivity. Run `py -m unittest discover -s tests -p "test_model.py" -v`. Suggested subject: “Strengthen Slant board and graph tests”.
2. **R1 / clue and cycle constraints**. Extend `test_constraints.py` to cover clue-degree overflow, clues that can no longer be reached by any remaining cell, and assignments that create a closed loop. Check that valid partial boards are not rejected. Run `py -m unittest discover -s tests -p "test_constraints.py" -v`. Suggested subject: “Test partial clue bounds and cycle detection”.
3. **R1 / shared-solver verification**. After Backtracking and Branch and Bound are integrated, run both solvers against the same valid and unsatisfiable fixtures. Confirm that both use the shared validation functions and that a returned solution satisfies every clue without a loop. Run `py -m unittest discover -s tests -v`. Suggested subject: “Verify shared constraints across both Slant solvers”.

### Dharani N

1. **R1 / solver result and state-space tree**. Review the common `SolverResult` fields and the state-space node information. Add tests for parent IDs, depth, decision index, orientation, node status and safe trace truncation. Run `py -m unittest discover -s tests -p "test_state_space_tree.py" -v`. Suggested subject: “Test state-space parent, depth and trace limits”.
2. **R1 / Backtracking trace**. Make sure each recursive decision is represented with the correct `expanded`, `pruned` or `solution` status and a useful reason when a branch is rejected. Verify that failed branches restore the assignment before the next choice. Run `py -m unittest discover -s tests -p "test_backtracking.py" -v`. Suggested subject: “Connect Backtracking decisions to the search trace”.
3. **R1 / solution and failure regressions**. Test a solvable puzzle and an unsatisfiable puzzle. For every returned solution, check it with `is_complete_solution`; also check that explored/pruned counts and the trace are consistent with the result. Run `py -m unittest discover -s tests -p "test_backtracking.py" -v` and `py -m unittest discover -s tests -p "test_state_space_tree.py" -v`. Suggested subject: “Verify Backtracking success and failure cases”.

### Jayaprathanya RG

1. **R1 / admissible lower bound**. Review `slash_lower_bound` and add small-board tests showing that the bound never exceeds the minimum slash count of any valid completion, while also including slashes already forced by the current assignments. Run `py -m unittest discover -s tests -p "test_bounds.py" -v`. Suggested subject: “Verify the admissible slash-count lower bound”.
2. **R1 / Branch and Bound search**. Check best-first queue ordering, incumbent updates and bound-based pruning. Add regressions for a valid optimal result, an unsatisfiable puzzle and a branch whose lower bound cannot improve the incumbent. Run `py -m unittest discover -s tests -p "test_branch_bound.py" -v`. Suggested subject: “Test Branch and Bound incumbent and pruning”.
3. **R1 / optimality cross-check**. On small fixtures, compare the returned objective with an independent exhaustive check, and verify that the reported objective equals the number of `/` diagonals in the returned solution. Keep the distinction clear: minimising `/` diagonals is the Branch and Bound demonstration objective, not an additional Slant puzzle rule. Run `py -m unittest discover -s tests -v`. Suggested subject: “Cross-check Branch and Bound objective values”.

### Tatsam Kumar

1. **R1 / puzzle input and examples**. Review JSON loading and saving, and check that the supplied example loads into the expected clue grid. Add focused checks for malformed or invalid puzzle input where appropriate. Run `py -m py_compile puzzle_io.py` and load `examples/slant_3x3.json` from the project root. Suggested subject: “Verify Slant JSON input and sample puzzle”.
2. **R1 / Play Mode and Algorithm Lab**. Check that Play Mode remains manual: a cell cycles through blank, `\\` and `/`, Undo and Reset affect the player's board, and Check Solution validates the completed board. Separately check that Algorithm Lab can run both solvers and display their results and search traces. Launch with `py main.py`. Suggested subject: “Verify manual Play Mode and solver lab integration”.
3. **R1 / launcher, benchmark and final integration**. Check the launcher and benchmark against the integrated modules. Confirm that both solvers return valid solutions for the sample puzzle and that the benchmark reports explored/pruned counts and elapsed time. Run `py -m unittest discover -s tests -v` and `py benchmark.py`; launch `py main.py` for a manual GUI check. Suggested subject: “Verify the integrated Slant application and benchmark”.

For every contribution, keep the actual branch or pull-request link, the files changed, the test command and its result, peer-review feedback, and a brief explanation of the implementation. Each member should be able to explain their own code and how it connects to the rest of the project. The supplied package covers Review 1; add later-review algorithm plans only when those requirements and module assignments are confirmed.
