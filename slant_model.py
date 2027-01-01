"""Core data model for the Slant ( diagonals ) puzzle."""
from dataclasses import dataclass
from typing import Optional

Orientation = Optional[str]  # None, "/", or "\\"

@dataclass(frozen=True)
class Puzzle:
    name: str
    clues: tuple[tuple[Optional[int], ...], ...]

    def __post_init__(self):
        if not self.clues or not self.clues[0]:
            raise ValueError("The clue grid cannot be empty.")
        width = len(self.clues[0])
        if any(len(row) != width for row in self.clues):
            raise ValueError("Every clue row must have the same number of columns.")
        rows, cols = len(self.clues) - 1, width - 1
        if rows < 1 or cols < 1:
            raise ValueError("A puzzle must contain at least one cell.")
        for r, row in enumerate(self.clues):
            for c, clue in enumerate(row):
                if clue is not None and (not isinstance(clue, int) or clue < 0 or clue > 4):
                    raise ValueError(f"Clue at vertex ({r}, {c}) must be 0..4 or None.")

    @property
    def rows(self) -> int:
        return len(self.clues) - 1

    @property
    def cols(self) -> int:
        return len(self.clues[0]) - 1

    @property
    def cell_count(self) -> int:
        return self.rows * self.cols

    def vertex_of_cell(self, index: int, orientation: str):
        """Return the two endpoint vertices for one cell's diagonal."""
        if not 0 <= index < self.cell_count:
            raise IndexError("Cell index is outside the puzzle.")
        if orientation not in ("/", "\\"):
            raise ValueError("Orientation must be '/' or '\\'.")
        r, c = divmod(index, self.cols)
        if orientation == "\\":
            return (r, c), (r + 1, c + 1)
        return (r, c + 1), (r + 1, c)

    def cells_touching_vertex(self, r: int, c: int):
        """Return row-major cell indices that can touch vertex (r,c)."""
        result = []
        for cr in (r - 1, r):
            for cc in (c - 1, c):
                if 0 <= cr < self.rows and 0 <= cc < self.cols:
                    result.append(cr * self.cols + cc)
        return result

    @classmethod
    def from_dict(cls, data: dict):
        clues = tuple(tuple(None if x in (None, "", "?") else int(x) for x in row)
                      for row in data["clues"])
        return cls(data.get("name", "Custom Slant Puzzle"), clues)

    def to_dict(self):
        return {"name": self.name, "clues": [list(row) for row in self.clues]}


def blank_assignments(puzzle: Puzzle):
    return [None] * puzzle.cell_count


def to_grid(puzzle: Puzzle, assignments):
    if len(assignments) != puzzle.cell_count:
        raise ValueError("Assignment count does not match the puzzle size.")
    return [list(assignments[r * puzzle.cols:(r + 1) * puzzle.cols])
            for r in range(puzzle.rows)]
