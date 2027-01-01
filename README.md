# Slant Puzzle Solver

**Design and Analysis of Algorithms · B.Tech CSE · Amrita Vishwa Vidyapeetham, Coimbatore**

Can a diagonal that looks correct at one intersection create a loop somewhere else? **Slant Puzzle Solver** is a Python desktop application that lets you play the Slant logic puzzle manually and explore how Backtracking and Branch and Bound search for valid solutions. The Algorithm Lab displays the resulting board, search statistics and a state-space trace so that the decisions and pruning steps can be studied.

> **Project status**  
> The team is adding the project source files to the shared GitHub repository in stages. The run commands below require the complete project folder. The included example puzzle and automated tests are part of the supplied project package.

**[Repository](https://github.com/dharanicodes07/Slant_DAA)** · **[Team contributions](#team-contributions)** · **[How to play](#how-to-play)** · **[Run on Windows](#run-on-windows)** · **[Algorithms](#algorithms)** · **[Tests](#tests)**

## Team contributions

The table shows each member's **assigned responsibilities**. Individual contributions should be visible through each member's commits and pull requests in the [team repository](https://github.com/dharanicodes07/Slant_DAA/commits/main/).

| **Team member** | **Responsibility** | **Implementation** | **Tests and documentation** |
| --- | --- | --- | --- |
| **Dharani N**<br>CB.SC.U4CSE25016 | Implement recursive Backtracking, maintain the state-space search trace and provide a common result structure for solver output. | `backtracking.py`, `state_space_tree.py`, `solver_result.py` | `test_backtracking.py`, `test_state_space_tree.py`, `docs/Backtracking_Design.md` |
| **Nishanth SJ**<br>CB.SC.U4CSE25041 | Build the Slant puzzle data model, represent selected diagonals as graph edges, detect cycles and implement shared clue-feasibility checks. | `slant_model.py`, `graph.py`, `constraints.py` | `test_model.py`, `test_constraints.py` |
| **Jayaprathanya RG**<br>CB.SC.U4CSE25045 | Implement Branch and Bound, calculate the lower bound and prune states that cannot improve the best solution. | `bounds.py`, `branch_bound.py` | `test_bounds.py`, `test_branch_bound.py`, `docs/Branch_Bound_Design.md` |
| **Tatsam Kumar**<br>CB.SC.U4CSE25061 | Build the Tkinter interface, connect the application components, load puzzle files and provide a command-line benchmark. | `gui.py`, `main.py`, `puzzle_io.py`, `benchmark.py` | `test_integration.py`, `README.md`, `requirements.txt`, `examples/`, `docs/GUI_Design.md` |

## How to play

The objective is to place one diagonal in every cell while satisfying all numbered intersections and avoiding closed loops.

- **Each cell gets one diagonal.** Choose either `\` or `/` in every square.
- **Follow the clues.** A number at a grid intersection tells you exactly how many diagonals must meet at that point. An unnumbered intersection has no specified degree.
- **Avoid loops.** The selected diagonals must not form a closed cycle.

The application has two separate tabs:

### Play Mode

1. Open **Play Mode**. The included 3×3 example puzzle is loaded by default.
2. Click a cell to cycle through **empty → `\` → `/`**.
3. Use **Undo last move** to reverse the previous click or **Reset board** to clear the current board.
4. Select **Load clue board (JSON)** to open another puzzle.
5. Fill every cell and select **Check my solution**. The application checks the numbered intersection counts and whether the diagonals form a loop.

Play Mode is entirely manual. It checks the board but does not automatically fill cells with a solver's answer.

### Algorithm Lab

1. Open **Algorithm Lab**.
2. Choose **Backtracking** or **Branch and Bound** from the algorithm selector.
3. Select **Run algorithm**.
4. Inspect the solution board, explored-state count, pruned-state count and elapsed time.
5. Read the **State-space tree / search trace** table to see the decisions, parent nodes, depths, statuses and pruning reasons recorded by the selected algorithm.

Trace storage is capped at 5,000 nodes by default. If the limit is reached, `StateSpaceTree` sets its `truncated` flag.

## Run on Windows

Use **Python 3.10 or newer** with Tcl/Tk enabled. The application uses the Python standard library; no third-party packages are required.

Open Command Prompt or PowerShell in the folder containing `main.py`.

Check that Tkinter is available:

```powershell
py -m tkinter
```

Close the small Tk test window, then launch the application:

```powershell
py main.py
```

You can use `python` instead of `py` if that is the launcher configured on your computer:

```powershell
python main.py
```

To run the command-line comparison on the included example puzzle:

```powershell
py benchmark.py
```

If the Tkinter check fails, modify or reinstall Python and enable the **Tcl/Tk** component.

## Puzzle input

A puzzle with `R` rows and `C` columns of cells uses a clue grid with `(R + 1)` rows and `(C + 1)` columns. Each clue is an integer from `0` to `4`; use `null` for an unnumbered intersection.

Example format:

```json
{
  "name": "My Slant Puzzle",
  "clues": [
    [1, 1, 1, 0],
    [0, 3, 1, 2],
    [2, 1, 2, 1],
    [0, 1, 2, 0]
  ]
}
```

See [`examples/slant_3x3.json`](examples/slant_3x3.json) for the complete supplied example. The loader also accepts `null`, an empty string or `?` for an unnumbered clue.

## Algorithms

The project represents each grid intersection as a graph vertex and each selected diagonal as an undirected edge. For a cell at row `r` and column `c`:

- `\` connects intersection `(r, c)` to `(r + 1, c + 1)`.
- `/` connects intersection `(r, c + 1)` to `(r + 1, c)`.

A **Disjoint Set Union (DSU)** structure detects whether adding a diagonal connects two vertices that are already in the same connected component. If so, the new edge would create a cycle.

### Review 1 algorithms

| **Algorithm** | **Decision rule** | **Pruning / guarantee** |
| --- | --- | --- |
| **Backtracking** | Uses recursive depth-first search. It assigns cells in row-major order and tries `\` before `/`. | Rejects a partial assignment if a clue is exceeded, a clue can no longer be reached, or a cycle is formed. Returns the first valid completion, or reports that no completion exists. |
| **Branch and Bound** | Uses a priority queue to expand partial assignments in order of an admissible lower bound. It tries `\` before `/`. | Rejects infeasible partial states and prunes states whose lower bound cannot improve the best complete solution already found. Finds a minimum for its stated objective, or reports that no valid completion exists. |

### Important note about Branch and Bound

The Slant puzzle is naturally a **feasibility problem**: find any complete board that satisfies the clues and contains no loop. Classical Branch and Bound is an optimisation technique. To demonstrate it meaningfully in this project, the implementation uses an additional, clearly separated objective: **minimise the number of `/` diagonals among valid Slant completions**.

This slash-count objective is used only for the algorithm demonstration. It is **not an additional rule of the Slant puzzle**. The lower bound counts the `/` diagonals already selected plus each unassigned cell where choosing `\` is already infeasible. Such a cell must use `/` in any valid completion, so the bound does not overestimate the minimum possible slash count.

### State-space tree

The root represents the empty board. Each level assigns one more cell, and each decision branches into the two possible diagonal orientations. Recorded nodes include:

- node ID and parent ID;
- search depth and cell index;
- the selected orientation;
- status such as root, expanded, queued, pruned or solution;
- an explanation for a pruning decision when available.

The GUI presents a compact table of this trace. The `StateSpaceTree` class also supports converting recorded nodes to rows or readable text.

### Complexity discussion

Let `N = rows × columns` be the number of cells. Every cell has two possible diagonal orientations, so there can be up to `2^N` complete assignments. Both exact search algorithms therefore have **exponential worst-case time complexity**. Each state also performs polynomial-time clue and graph checks; pruning can reduce the search in practice but does not remove the exponential worst-case bound.

| **Method** | **Worst-case time** | **Auxiliary space** |
| --- | --- | --- |
| Backtracking | `O(2^N × poly(N))` | `O(N)` recursion stack, plus recorded trace nodes |
| Branch and Bound | `O(2^N × poly(N))` | Priority queue can hold exponentially many states, plus recorded trace nodes |
| Cycle detection for a selected set of diagonals | Near-linear in the number of selected edges with DSU path compression and union by rank | `O(V)` DSU storage, where `V = (rows + 1) × (columns + 1)` |

The trace is separately limited to 5,000 nodes by default. Consequently, the displayed trace may be truncated even when the solver continues searching.

## Tests

Run the automated tests from the complete project folder:

```powershell
py -m unittest discover -s tests -v
```

Or use:

```powershell
python -m unittest discover -s tests -v
```

The supplied project package currently contains **14 unit tests** covering the following areas:

| **Test area** | **What is checked** |
| --- | --- |
| Puzzle model | Board dimensions, diagonal endpoints and rejection of invalid clue-grid shapes |
| Constraints and graph | Complete-solution validation, unreachable clues and cycle detection |
| Backtracking | Solving the example puzzle and rejecting an unsatisfiable puzzle |
| Branch and Bound | Valid completion, slash-count objective and unsatisfiable puzzle handling |
| Lower bound | Basic lower-bound properties |
| State-space tree | Parent IDs, depths and safe handling of the trace-node limit |
| Integration | Both solvers return valid completions for the supplied example |

The supplied test suite was run against the included source package: **14 tests passed**. The automated suite tests the solver and model logic; launch the Tkinter application separately to check the desktop interface on your machine.

## Project structure

The following is the intended source layout once all assigned files have been merged into the shared repository:

```text
Slant_DAA/
├── main.py
├── gui.py
├── slant_model.py
├── graph.py
├── constraints.py
├── backtracking.py
├── branch_bound.py
├── bounds.py
├── state_space_tree.py
├── solver_result.py
├── puzzle_io.py
├── benchmark.py
├── requirements.txt
├── README.md
├── examples/
│   └── slant_3x3.json
├── docs/
│   ├── Backtracking_Design.md
│   ├── Branch_Bound_Design.md
│   └── GUI_Design.md
└── tests/
    ├── test_model.py
    ├── test_constraints.py
    ├── test_backtracking.py
    ├── test_branch_bound.py
    ├── test_bounds.py
    ├── test_state_space_tree.py
    └── test_integration.py
```

## References

- [Slant – Simon Tatham's Portable Puzzle Collection](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/java/slant.html) — reference for the original puzzle rules.
- [Slant_DAA GitHub repository](https://github.com/dharanicodes07/Slant_DAA) — source code and team commit history.
