"""Compact state-space search trace shared by both algorithms."""
from dataclasses import dataclass, asdict

@dataclass
class TraceNode:
    node_id: int
    parent_id: int | None
    depth: int
    cell_index: int | None
    orientation: str | None
    status: str
    reason: str = ""

class StateSpaceTree:
    def __init__(self, max_nodes=5000):
        self.max_nodes = max_nodes
        self.nodes = []
        self.truncated = False
        self.add(None, 0, None, None, "root", "Start")

    def add(self, parent_id, depth, cell_index, orientation, status, reason=""):
        if len(self.nodes) >= self.max_nodes:
            self.truncated = True
            return None
        node = TraceNode(len(self.nodes), parent_id, depth, cell_index,
                         orientation, status, reason)
        self.nodes.append(node)
        return node.node_id

    def as_rows(self):
        return [asdict(n) for n in self.nodes]

    def to_text(self, limit=120):
        lines = []
        for n in self.nodes[:limit]:
            if n.cell_index is None:
                action = "start"
            else:
                action = f"cell {n.cell_index}: {n.orientation}"
            extra = f" - {n.reason}" if n.reason else ""
            lines.append(f"{'  ' * min(n.depth, 12)}#{n.node_id} {action} [{n.status}]{extra}")
        if len(self.nodes) > limit or self.truncated:
            lines.append(f"... trace limited to {len(self.nodes)} recorded nodes")
        return "\n".join(lines)
