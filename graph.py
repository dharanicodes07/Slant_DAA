"""Graph helpers: every selected diagonal is an undirected edge."""
class DisjointSet:
    def __init__(self):
        self.parent = {}
        self.rank = {}

    def find(self, item):
        if item not in self.parent:
            self.parent[item] = item
            self.rank[item] = 0
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def has_cycle(puzzle, assignments):
    dsu = DisjointSet()
    for index, orientation in enumerate(assignments):
        if orientation is None:
            continue
        u, v = puzzle.vertex_of_cell(index, orientation)
        if not dsu.union(u, v):
            return True
    return False


def would_create_cycle(puzzle, assignments, index, orientation):
    trial = list(assignments)
    trial[index] = orientation
    return has_cycle(puzzle, trial)
