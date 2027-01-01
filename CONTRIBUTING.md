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

Use `python` instead of `py` if that is the Python launcher configured on your computer.
