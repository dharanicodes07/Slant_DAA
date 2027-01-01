# Contributing and Integration Guide

**Slant Puzzle Solver · Design and Analysis of Algorithms · Review 1**  
**B.Tech CSE · Amrita Vishwa Vidyapeetham, Coimbatore**

This guide records the team's planned file ownership, collaboration workflow, integration order and Review 1 checks. It should be kept in the repository root beside [`README.md`](README.md).

> **Authorship and academic integrity**  
> The starter package is a shared starting point; its presence does not establish who authored a particular change. Each team member must inspect, understand, modify and test their assigned work, be able to explain it during the review, and disclose tool assistance according to the course requirements. Use your own GitHub account. Commit only genuine work as it is completed. Do not backdate commits, impersonate another contributor, or create artificial commits for unchanged generated files. Keep pull requests, test output and review evidence.

## Team responsibilities and file ownership

The table below describes the agreed ownership areas. Ownership means the member is responsible for implementing, testing and explaining the listed files; it does not mean the work is complete until the changes have been reviewed and merged.

| Team member | Main responsibility | Implementation and documentation | Tests |
| --- | --- | --- | --- |
| **Dharani N** · `CB.SC.U4CSE25016` | Recursive Backtracking, reusable state-space trace and the common solver-result structure. | `backtracking.py`, `state_space_tree.py`, `solver_result.py`, `docs/Backtracking_Design.md` | `tests/test_backtracking.py`, `tests/test_state_space_tree.py` |
| **Nishanth SJ** · `CB.SC.U4CSE25041` | Slant board model, cell-to-vertex mapping, diagonal graph, clue feasibility and cycle checks shared by the solvers. | `slant_model.py`, `graph.py`, `constraints.py` | `tests/test_model.py`, `tests/test_constraints.py` |
| **Jayaprathanya RG** · `CB.SC.U4CSE25045` | Branch and Bound, admissible lower-bound calculation, best-first search and bound-based pruning. | `bounds.py`, `branch_bound.py`, `docs/Branch_Bound_Design.md` | `tests/test_bounds.py`, `tests/test_branch_bound.py` |
| **Tatsam Kumar** · `CB.SC.U4CSE25061` | JSON puzzle input, Tkinter application, manual Play Mode, Algorithm Lab integration, launcher, benchmark and setup documentation. | `puzzle_io.py`, `gui.py`, `main.py`, `benchmark.py`, `examples/slant_3x3.json`, `examples/README.txt`, `docs/GUI_Design.md`, `README.md`, `requirements.txt`, `.gitignore` | `tests/test_integration.py` plus manual GUI checks |

### Shared interfaces

- `slant_model.py`, `graph.py` and `constraints.py` form the common puzzle and validation foundation. Both exact solvers must use the same board and rule checks.
- `solver_result.py` defines the result information returned by a solver. Coordinate any interface change with both solver owners and the GUI owner before merging it.
- `state_space_tree.py` stores trace information such as node IDs, parent IDs, depth, decisions and statuses. Coordinate changes to the trace format with both solver owners and the GUI owner.
- `gui.py` consumes the shared model, solver results and search trace. The GUI should not implement a second, conflicting version of the puzzle rules.
- `README.md` is maintained by Tatsam as the application/setup guide. Changes that affect another member's technical area should be checked with that owner.

## Working in the team repository

The shared repository is:

[https://github.com/dharanicodes07/Slant_DAA](https://github.com/dharanicodes07/Slant_DAA)

All four members should accept their collaborator invitation and work from this repository using their own GitHub accounts. Do not create separate project repositories unless the course or repository owner specifically requires that arrangement.

### 1. Clone the repository once

```bash
git clone https://github.com/dharanicodes07/Slant_DAA.git
cd Slant_DAA
```

If you already have a local clone, do not clone it again. Open that folder and check for uncommitted work before syncing:

```bash
git status
git switch main
git pull --ff-only origin main
```

Resolve or safely save your own uncommitted changes before switching branches. Do not discard another person's work.

### 2. Create a branch for each real task

Create a new branch from the updated `main`. Use a clear name containing your first name and the task. For example:

```bash
git switch -c dharani/backtracking-trace
```

Other examples:

```text
nishanth/model-constraints
jayaprathanya/branch-and-bound
tatsam/gui-integration
```

For a later task, sync `main` again and create another task-specific branch. Avoid having two people edit the same owned file at the same time; coordinate interface changes before starting them.

### 3. Work only in the project checkout

Put assigned files at the matching paths in the repository root. For example, test files belong under `tests/`, design notes under `docs/` and puzzle examples under `examples/`.

Keep these items outside the source repository:

- the complete delivery ZIP and application-source ZIP;
- personal day-wise ZIP files and individual push-plan PDFs;
- `READ_THIS_FIRST.txt` instruction files;
- screenshots or temporary output that are not part of the agreed deliverables;
- `__pycache__/`, `.pyc` files, virtual environments and other generated files.

Do not copy an entire day-wise folder into the repository. Copy only the actual source, test, example or documentation files assigned for that task.

### 4. Review and test before committing

From the project root, inspect what changed:

```bash
git status
git diff --check
git diff
```

Run the focused test for the files you changed. Then stage only those files, inspect the staged change and commit:

```bash
git add -- path/to/your-file.py path/to/your-test.py
git diff --cached
git commit -m "Describe the actual change"
```

Do not use `git add .` automatically when the folder may contain files belonging to other members or temporary files.

### 5. Push and open a pull request

```bash
git push -u origin your-branch-name
```

On GitHub, create a pull request from your branch into `main`. In the pull request description, state:

1. what you changed and why;
2. which files you changed;
3. the exact test commands you ran and whether they passed;
4. any known limitation or follow-up needed.

Ask another member to review the code. Merge only after the review and required checks are complete. Do not push directly to `main`, force-push shared branches, or merge an untested change. If `main` changes while your pull request is open, sync your branch as needed and rerun affected tests.

## Recommended integration order

The files have dependencies, so integrate them in stages rather than asking everyone to merge everything at once.

| Stage | Work to integrate | Why this order matters |
| --- | --- | --- |
| **1. Board foundation** | Nishanth: `slant_model.py`, `graph.py`, `tests/test_model.py` | Both solvers and the GUI need a stable board representation and diagonal-to-edge mapping. |
| **2. Shared constraints** | Nishanth: `constraints.py`, `tests/test_constraints.py` | Backtracking and Branch and Bound must use the same clue-feasibility and no-cycle rules. |
| **3. Shared solver result and trace** | Dharani: `solver_result.py`, `state_space_tree.py`, their tests and `docs/Backtracking_Design.md` | Agree the result and trace interfaces before both algorithms and the GUI depend on them. |
| **4. Exact solvers** | Dharani: `backtracking.py` and tests; Jayaprathanya: `bounds.py`, `branch_bound.py` and tests | Each solver can now use the merged model, constraints and agreed result/trace interfaces. Coordinate shared-interface changes rather than duplicating them. |
| **5. Input and application integration** | Tatsam: `puzzle_io.py`, `examples/`, `gui.py`, `main.py`, `docs/GUI_Design.md` | The user interface can now call stable model and solver APIs. Play Mode remains manual; Algorithm Lab runs the solvers separately. |
| **6. Full verification and documentation** | Tatsam: `tests/test_integration.py`, `benchmark.py`, `README.md`, `requirements.txt`, `.gitignore`; all members review their own areas | Run cross-module tests and verify that the complete application, documentation and launch instructions agree. |

The exact merge timing may change if a real defect or interface dependency is found. When it does, agree on the change with the affected file owners and record the reason in the pull request.

## Day-wise Review 1 plan

The delivery pack's day-wise plans are a working schedule, not a requirement to manufacture a commit every day. A verification-only day should produce test/demo evidence, not an empty commit.

| Date | Dharani | Nishanth | Jayaprathanya | Tatsam |
| --- | --- | --- | --- | --- |
| **30 Dec 2026** | Backtracking and state-space design note | Board model, graph mapping and model tests | Branch and Bound design note | JSON input loader and 3×3 example |
| **31 Dec 2026** | Recursive Backtracking implementation | Shared clue-feasibility and no-loop checks | Admissible lower-bound function | GUI behaviour/design note |
| **1 Jan 2027** | Shared result structure, state-space tree and tests | Regression tests for graph and constraints | Best-first Branch and Bound implementation | Tkinter board and manual Play Mode |
| **2 Jan 2027** | Connect Backtracking decisions to trace statuses and tests | Recheck shared constraints after solver changes | Bound and Branch and Bound tests | Launcher and command-line benchmark |
| **3 Jan 2027** | Backtracking/state-tree regression checks and genuine fixes | Model/constraint regression checks and genuine fixes | Compare Branch and Bound validity and slash-count objective | Integration tests and README/setup documentation |
| **4 Jan 2027** | Run full tests and prepare Backtracking explanation | Run full tests and prepare model/graph explanation | Run full tests and prepare bound/pruning explanation | Launch GUI, verify a player-entered board and both solvers, capture demo evidence |

## Test commands

Run commands from the project root. On Windows, use `py`; on systems where the `python` launcher is configured, use `python` instead.

### Focused checks

| Owner | Suggested command |
| --- | --- |
| Dharani | `py -m unittest discover -s tests -p "test_backtracking.py" -v` and `py -m unittest discover -s tests -p "test_state_space_tree.py" -v` |
| Nishanth | `py -m unittest discover -s tests -p "test_model.py" -v` and `py -m unittest discover -s tests -p "test_constraints.py" -v` |
| Jayaprathanya | `py -m unittest discover -s tests -p "test_bounds.py" -v` and `py -m unittest discover -s tests -p "test_branch_bound.py" -v` |
| Tatsam | `py -m py_compile puzzle_io.py gui.py main.py benchmark.py` and `py -m unittest discover -s tests -p "test_integration.py" -v` |

### Complete Review 1 checks

```bash
py -m unittest discover -s tests -v
py main.py
py benchmark.py
```

The full test suite checks the shared model, constraints, both exact solvers, the state-space trace and integration. The desktop GUI must also be launched on a machine with Tkinter/display support; automated unit tests alone do not prove the GUI works interactively.

## Review evidence to retain

For each member and review checkpoint, keep evidence of the work actually completed:

- the feature branch and pull-request link;
- the commit(s) containing the real changes;
- a short explanation of the before/after behaviour;
- test commands and their actual output;
- relevant application screenshots or a short demo record;
- peer-review feedback and any resulting fixes;
- the member's own explanation of the algorithm, data structures, correctness reasoning and time/space complexity.

Do not claim a test passed unless it was run against the relevant integrated code. Do not claim a feature is integrated until its pull request has been merged and the application has been checked against that version.

## Review 1 completion checklist

- [ ] All four members have accepted repository access and use their own accounts.
- [ ] Board model, graph and shared constraints are merged and tested.
- [ ] Backtracking and Branch and Bound are merged and return valid results or correctly report no solution.
- [ ] The shared solver-result structure and state-space trace are connected to both algorithms where intended.
- [ ] Play Mode remains manual and validates the player's completed board.
- [ ] Algorithm Lab runs the two algorithms separately and displays their results/trace.
- [ ] The complete automated test suite passes on the final integrated branch.
- [ ] The GUI has been launched and manually exercised on a desktop.
- [ ] README instructions, project structure and actual merged files agree.
- [ ] Each member can explain their own code and the overall application.
