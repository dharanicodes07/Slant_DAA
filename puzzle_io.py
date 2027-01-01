"""Load built-in or user-supplied Slant puzzles from JSON."""
import json
from pathlib import Path
from slant_model import Puzzle


def load_puzzle(path):
    with open(path, "r", encoding="utf-8") as handle:
        return Puzzle.from_dict(json.load(handle))


def save_puzzle(puzzle, path):
    Path(path).write_text(json.dumps(puzzle.to_dict(), indent=2), encoding="utf-8")
