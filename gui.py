"""Tkinter GUI with separate Play Mode and Algorithm Lab tabs."""
import json
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from slant_model import Puzzle, blank_assignments, to_grid
from puzzle_io import load_puzzle
from constraints import is_complete_solution, degree_counts
from backtracking import solve_backtracking
from branch_bound import solve_branch_bound

DEFAULT_PUZZLE = Puzzle.from_dict({
    "name": "Slant 3x3 - Review Demo",
    "clues": [[1,1,1,0],[0,3,1,2],[2,1,2,1],[0,1,2,0]]
})


class BoardCanvas(tk.Canvas):
    def __init__(self, master, puzzle, assignments, editable=False, **kwargs):
        super().__init__(master, highlightthickness=0, bg="#ffffff", **kwargs)
        self.puzzle = puzzle
        self.assignments = assignments
        self.editable = editable
        self.before_change = None
        self.cell_size = 78
        self.margin = 32
        self.bind("<Button-1>", self._click)
        self.draw()

    def set_board(self, puzzle, assignments):
        self.puzzle, self.assignments = puzzle, assignments
        self.draw()

    def _click(self, event):
        if not self.editable:
            return
        c = round((event.x - self.margin - self.cell_size / 2) / self.cell_size)
        r = round((event.y - self.margin - self.cell_size / 2) / self.cell_size)
        if 0 <= r < self.puzzle.rows and 0 <= c < self.puzzle.cols:
            if self.before_change is not None:
                self.before_change()
            idx = r * self.puzzle.cols + c
            cycle = [None, "\\", "/"]
            self.assignments[idx] = cycle[(cycle.index(self.assignments[idx]) + 1) % len(cycle)]
            self.draw()

    def draw(self):
        self.delete("all")
        w = self.margin * 2 + self.puzzle.cols * self.cell_size
        h = self.margin * 2 + self.puzzle.rows * self.cell_size
        self.config(width=w, height=h, scrollregion=(0, 0, w, h))
        x0, y0 = self.margin, self.margin
        for r in range(self.puzzle.rows + 1):
            y = y0 + r * self.cell_size
            self.create_line(x0, y, x0 + self.puzzle.cols*self.cell_size, y, fill="#9aa7b5", width=2)
        for c in range(self.puzzle.cols + 1):
            x = x0 + c * self.cell_size
            self.create_line(x, y0, x, y0 + self.puzzle.rows*self.cell_size, fill="#9aa7b5", width=2)
        for r in range(self.puzzle.rows):
            for c in range(self.puzzle.cols):
                idx = r*self.puzzle.cols+c
                orientation = self.assignments[idx]
                left, top = x0+c*self.cell_size, y0+r*self.cell_size
                right, bottom = left+self.cell_size, top+self.cell_size
                if orientation == "\\":
                    self.create_line(left+8, top+8, right-8, bottom-8, fill="#245b91", width=4)
                elif orientation == "/":
                    self.create_line(right-8, top+8, left+8, bottom-8, fill="#245b91", width=4)
                if self.editable:
                    self.create_text((left+right)/2, (top+bottom)/2, text="" if orientation else "·",
                                     fill="#c6ccd3", font=("Segoe UI", 18))
        for r in range(self.puzzle.rows + 1):
            for c in range(self.puzzle.cols + 1):
                clue = self.puzzle.clues[r][c]
                if clue is not None:
                    x = x0+c*self.cell_size
                    y = y0+r*self.cell_size
                    self.create_oval(x-11, y-11, x+11, y+11, fill="#f7f9fb", outline="#65758b", width=1)
                    self.create_text(x, y, text=str(clue), fill="#172b4d", font=("Segoe UI", 10, "bold"))


class SlantApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Slant Puzzle Solver | DAA Review 1")
        self.configure(bg="#eef2f6")
        self.geometry("1120x790")
        self.minsize(900, 650)
        self.puzzle = DEFAULT_PUZZLE
        self.player_assignments = blank_assignments(self.puzzle)
        self._build_ui()

    def _build_ui(self):
        header = tk.Frame(self, bg="#172b4d", height=68)
        header.pack(fill="x")
        tk.Label(header, text="SLANT PUZZLE", bg="#172b4d", fg="white",
                 font=("Segoe UI", 18, "bold")).pack(side="left", padx=22, pady=17)
        tk.Label(header, text="DAA Case Study  |  Backtracking + Branch and Bound",
                 bg="#172b4d", fg="#d9e7f5", font=("Segoe UI", 10)).pack(side="right", padx=22)
        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill="both", expand=True, padx=14, pady=14)
        self.play_tab = ttk.Frame(self.tabs, padding=12)
        self.lab_tab = ttk.Frame(self.tabs, padding=12)
        self.tabs.add(self.play_tab, text="Play Mode")
        self.tabs.add(self.lab_tab, text="Algorithm Lab")
        self._build_play_tab()
        self._build_lab_tab()

    def _load_file(self):
        path = filedialog.askopenfilename(filetypes=[("Slant puzzle JSON", "*.json"), ("All files", "*.*")])
        if not path:
            return
        try:
            self.puzzle = load_puzzle(path)
            self.player_assignments = blank_assignments(self.puzzle)
            self.play_board.set_board(self.puzzle, self.player_assignments)
            self.lab_info.config(text=f"Loaded: {self.puzzle.name}")
            self.lab_solution.set_board(self.puzzle, blank_assignments(self.puzzle))
        except Exception as exc:
            messagebox.showerror("Could not load puzzle", str(exc))

    def _build_play_tab(self):
        left = ttk.Frame(self.play_tab)
        left.pack(side="left", fill="both", expand=True)
        right = ttk.Frame(self.play_tab, width=250)
        right.pack(side="right", fill="y", padx=(12,0))
        ttk.Label(left, text="Play the puzzle yourself", font=("Segoe UI", 16, "bold")).pack(anchor="w")
        ttk.Label(left, text="Click a cell to cycle: empty → backslash (\\) → slash (/). Fill every cell.").pack(anchor="w", pady=(4,12))
        holder = ttk.Frame(left)
        holder.pack(fill="both", expand=True)
        self.play_board = BoardCanvas(holder, self.puzzle, self.player_assignments, editable=True)
        self.play_board.pack(anchor="center", pady=12)
        ttk.Button(right, text="Load clue board (JSON)", command=self._load_file).pack(fill="x", pady=5)
        ttk.Button(right, text="Undo last move", command=self._undo_move).pack(fill="x", pady=5)
        ttk.Button(right, text="Reset board", command=self._reset_play).pack(fill="x", pady=5)
        ttk.Button(right, text="Check my solution", command=self._check_play).pack(fill="x", pady=5)
        ttk.Separator(right).pack(fill="x", pady=12)
        ttk.Label(right, text="How to play", font=("Segoe UI", 12, "bold")).pack(anchor="w")
        ttk.Label(right, text=("1. Read the clue at each numbered vertex.\n\n"
                              "2. Click each cell to choose its diagonal.\n\n"
                              "3. A clue k needs exactly k diagonals touching it.\n\n"
                              "4. Diagonals must not form a loop."), wraplength=220, justify="left").pack(anchor="w", pady=8)
        ttk.Label(right, text="Your Play Mode moves are manual. The solver does not fill this board.",
                  wraplength=220, foreground="#245b91").pack(anchor="w", pady=10)
        self._undo_stack = []
        self.play_board.before_change = self._record_before_click

    def _record_before_click(self):
        self._undo_stack.append(list(self.player_assignments))

    def _undo_move(self):
        if not self._undo_stack:
            return
        self.player_assignments[:] = self._undo_stack.pop()
        self.play_board.draw()

    def _reset_play(self):
        self.player_assignments[:] = [None] * self.puzzle.cell_count
        self._undo_stack.clear()
        self.play_board.draw()

    def _check_play(self):
        if any(x is None for x in self.player_assignments):
            messagebox.showinfo("Not finished", "Fill every cell before checking the puzzle.")
            return
        if is_complete_solution(self.puzzle, self.player_assignments):
            messagebox.showinfo("Solved!", "Excellent! Your board satisfies every clue and contains no loop.")
        else:
            degrees = degree_counts(self.puzzle, self.player_assignments)
            wrong = []
            for r in range(self.puzzle.rows+1):
                for c in range(self.puzzle.cols+1):
                    target = self.puzzle.clues[r][c]
                    if target is not None and degrees[r][c] != target:
                        wrong.append(f"({r},{c}): expected {target}, got {degrees[r][c]}")
            from graph import has_cycle
            if has_cycle(self.puzzle, self.player_assignments):
                wrong.append("Selected diagonals form a loop.")
            messagebox.showwarning("Not solved yet", "Check these issues:\n" + "\n".join(wrong[:12]))

    def _build_lab_tab(self):
        top = ttk.Frame(self.lab_tab)
        top.pack(fill="x")
        ttk.Label(top, text="Algorithm demonstration", font=("Segoe UI", 16, "bold")).pack(side="left")
        self.algorithm = tk.StringVar(value="Backtracking")
        ttk.Combobox(top, textvariable=self.algorithm, state="readonly",
                     values=["Backtracking", "Branch and Bound"], width=20).pack(side="left", padx=12)
        ttk.Button(top, text="Run algorithm", command=self._run_algorithm).pack(side="left")
        ttk.Button(top, text="Load clue board (JSON)", command=self._load_file).pack(side="left", padx=8)
        body = ttk.Frame(self.lab_tab)
        body.pack(fill="both", expand=True, pady=12)
        left = ttk.Frame(body)
        left.pack(side="left", fill="y")
        ttk.Label(left, text="Algorithm result", font=("Segoe UI", 12, "bold")).pack(anchor="w")
        self.lab_solution = BoardCanvas(left, self.puzzle, blank_assignments(self.puzzle), editable=False)
        self.lab_solution.pack(anchor="center", pady=8)
        self.lab_info = ttk.Label(left, text="Choose an algorithm and run it.", wraplength=330, justify="left")
        self.lab_info.pack(anchor="w", pady=5)
        right = ttk.Frame(body)
        right.pack(side="left", fill="both", expand=True, padx=(18,0))
        ttk.Label(right, text="State-space tree / search trace", font=("Segoe UI", 12, "bold")).pack(anchor="w")
        columns = ("id", "parent", "depth", "choice", "status")
        self.tree_view = ttk.Treeview(right, columns=columns, show="headings", height=22)
        for col, title, width in [("id","Node",55),("parent","Parent",60),("depth","Depth",55),("choice","Decision",100),("status","Status / reason",340)]:
            self.tree_view.heading(col, text=title)
            self.tree_view.column(col, width=width, anchor="w")
        self.tree_view.pack(fill="both", expand=True)
        ttk.Label(right, text="The trace is a compact view of explored, queued, pruned and solution states.",
                  foreground="#536273").pack(anchor="w", pady=5)

    def _run_algorithm(self):
        fn = solve_backtracking if self.algorithm.get() == "Backtracking" else solve_branch_bound
        result = fn(self.puzzle)
        if result.solution is None:
            self.lab_solution.set_board(self.puzzle, blank_assignments(self.puzzle))
        else:
            self.lab_solution.set_board(self.puzzle, result.solution)
        objective = f"\nMinimum slash count: {result.objective_value}" if result.objective_value is not None else ""
        self.lab_info.config(text=(f"{result.algorithm}\n{result.message}\n"
                                  f"Explored states: {result.explored_nodes}\nPruned states: {result.pruned_nodes}\n"
                                  f"Elapsed: {result.elapsed_seconds:.6f} s{objective}"))
        for item in self.tree_view.get_children():
            self.tree_view.delete(item)
        for node in result.tree.nodes:
            choice = "start" if node.cell_index is None else f"cell {node.cell_index}: {node.orientation}"
            reason = node.status + (f" | {node.reason}" if node.reason else "")
            self.tree_view.insert("", "end", values=(node.node_id, node.parent_id, node.depth, choice, reason))


if __name__ == "__main__":
    SlantApp().mainloop()
