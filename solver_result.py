from dataclasses import dataclass
from typing import Optional
from state_space_tree import StateSpaceTree

@dataclass
class SolverResult:
    algorithm: str
    solution: Optional[list]
    explored_nodes: int
    pruned_nodes: int
    elapsed_seconds: float
    tree: StateSpaceTree
    objective_value: Optional[int] = None
    message: str = ""
