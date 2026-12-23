import math
import sys


class Grid():
    def __init__(self, side):
        self.grid = []
        self.side = side
        for i in range(side):
            self.grid.append([])
            for j in range(side):
                self.grid[i].append(None)
    def at(self, x, y):
        return self.grid[y][x]
    def set(self, x, y, n):
        self.grid[y][x] = n
    def print(self):
        for i in range(self.side):
            self.grid.append([])
            for j in range(self.side):
                print(f" [ {self.grid[i][j]} ] ", end="")
            print("")
    def neighbours(self, x, y):
        nb = [(x + v[0], y + v[1]) for v in [[1, 0], [0, 1], [-1, 0], [0, -1]]]
        nb = [c for c in nb if 0 <= c[0] < self.side and 0 <= c[1] < self.side]
        return nb
    def is_corner(self, x, y):
        return x == y or (self.side - 1 - x) == y
    def iterate_spiral(self):
        x, y = 0, 0
        vec = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        dir = 0
        i = 0
        while (x, y) != (int(self.side / 2), int(self.side / 2)):
            yield x, y
            x, y = x + vec[dir % 4][0], y + vec[dir % 4][1]
            if self.is_corner(x, y):
                dir += 1
            if x == y and dir % 4 == 0:
               x = x + 1
               y = y + 1
        yield x, y


class Solver():
    def __init__(self, grid, connexions):
        self.grid = grid
        self.connexions = connexions
    def solve(self):
        coordinates = self.grid.iterate_spiral()
        for x, y in coordinates:
            if (x, y) == (0, 0):
                cons = connexions.filter(n_connexions=2)
                self.grid.set(0, 0, cons[0])
                self.connexions.remove(cons[0])
                continue
            nb_coords = self.grid.neighbours(x, y)
            node_list = []
            for nb in nb_coords:
                if self.grid.at(nb[0], nb[1]) != None:
                    node_list.append(self.grid.at(nb[0], nb[1]))
            cons = connexions.filter(n_connexions=len(nb_coords), to_any=','.join(node_list))
           #print(len(cons), len(nb_coords))
            try:
                self.grid.set(x, y, cons[0])
            except IndexError as e:
                print(x, y)
            self.connexions.remove(cons[0])


class Connexions():
    def __init__(self):
        self.connexions = {}
    def _add(self, node_from, node_to):
        if not node_from in self.connexions:
            self.connexions[node_from] = []
        if not node_to in self.connexions:
            self.connexions[node_to] = []
        self.connexions[node_to].append(node_from)
        self.connexions[node_from].append(node_to)
    def add(self, node_from, node_to):
        for node in node_to:
            self._add(node_from, node)
    def nodes(self):
        return self.connexions.keys()
    def filter(self, **kwargs):
        res = []
        for node in self.nodes():
            if 'n_connexions' in kwargs and kwargs['n_connexions'] != len(self.connexions[node]):
                continue
            if 'to_all' in kwargs and sorted(kwargs['to_all'].split(',')) != sorted(self.connexions[node]):
                continue
            if 'to_any' in kwargs and not set(kwargs['to_any'].split(',')) & set(self.connexions[node]):
                continue
            res.append(node)
        return res
    def remove(self, n):
        del self.connexions[n]
    def to_all(self, *args):
        for node in self.connexions:
            if len(args) != len(self.connexions[node]):
                continue
            if sorted(list(args)) == sorted(self.connexions[node]):
                return node
    def to_any(self, *args):
        res = []
        for node in self.connexions:
            if set(args) & set(self.connexions[node]):
                res.append(node)
        return res


if len(sys.argv) < 2:
    sys.exit(1)

connexions = Connexions()

with open(sys.argv[1]) as fh:
    for line in fh:
        f, t = line.strip().split('-')
        t = t.split(',')
        connexions.add(f, t)

grid = Grid(int(math.sqrt(len(connexions.nodes()))))
solver = Solver(grid, connexions)
solver.solve()
#grid.print()
print(grid.at(int(grid.side / 2), int(grid.side / 2)))
