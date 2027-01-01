# GUI Design - Slant Puzzle

The application has two clearly separated tabs.

## Play Mode
- Shows a clue board.
- The player chooses each diagonal by clicking a cell; the cell cycles through blank, `\\`, `/`.
- Undo and Reset affect only the player's manual board.
- Check Solution verifies that every cell is filled, every numbered vertex has the required degree, and the selected diagonal graph has no cycle.
- Play Mode never runs a solver or auto-fills a player's moves.

## Algorithm Lab
- Select Backtracking or Branch and Bound.
- Run the selected solver on the currently loaded clue board.
- Display its completed board, elapsed time, explored/pruned counts and the state-space search trace.
- Branch and Bound reports the auxiliary minimum-slash objective.

Puzzle input is JSON. A board with R rows and C columns of cells has an (R+1) by (C+1) clue grid. A clue is an integer from 0 to 4; `null` represents an unnumbered intersection.
