import sys

class Maze():
    def __init__(self, grid, starts, ends):
        self.grid = grid
        self.starts = starts
        self.ends = ends
    def at(self, x, y, char = None):
        if char:
            return self.grid[y][x] == char
        else:
            return self.grid[y][x]
    def dim(self):
        return len(self.grid[0]), len(self.grid)
    def start(self, i):
        return self.starts[i]
    def within(self, x, y):
        maxx, maxy = self.dim()
        return 0 <= x < maxx and 0 <= y < maxy

class MazeLoader():
    def __init__(self):
        pass
    def from_file(self, fn):
        grid = []
        starts = []
        ends = []
        y = 0
        with open(fn, 'r') as fh:
            for line in fh:
                row = list(line.strip())
                if len(row) == 0:
                    yield Maze(grid, starts, ends)
                    grid = []
                    starts = []
                    ends = []
                    y = 0
                    continue
                grid.append(row)
                for i in range(len(row)):
                    if row[i] == '@':
                        starts.append((i, y))
                    if row[i] == 'S':
                        ends.append((i, y))
                y += 1
            yield Maze(grid, starts, ends)

class MazeSolver():
    def __init__(self, maze, start):
        self.maze = maze
        self.start = start
        self.path = []
    def solve(self):
        size_x, size_y = self.maze.dim()
        visited = {}
        parent = {}
        queue = []
        start = self.maze.start(i)
        (x, y) = start
        queue.append((x, y))
        visited[(x, y)] = 1

        def visit(x, y, old_x, old_y):
            visited[(x, y)] = 1
            parent[(x, y)] = old_x, old_y
            queue.append([x, y])

        while len(queue) > 0:
            (x, y) = queue.pop(0)
            if (x, y) in self.maze.ends:
                break
            if self.maze.within(x - 1, y) and not self.maze.at(x - 1, y, '#') and (x - 1, y) not in visited:
               visit(x - 1, y, x, y)
            if self.maze.within(x, y - 1) and not self.maze.at(x, y - 1, '#') and (x, y - 1) not in visited:
               visit(x, y - 1, x, y)
            if self.maze.within(x + 1, y) and not self.maze.at(x + 1, y, '#') and (x + 1, y) not in visited:
               visit(x + 1, y, x, y)
            if self.maze.within(x, y + 1) and not self.maze.at(x, y + 1, '#') and (x, y + 1) not in visited:
               visit(x, y + 1, x, y)

        while (x, y) != start:
            self.path.append((x, y))
            (x, y) = parent[(x, y)]


if len(sys.argv) < 2:
    sys.exit(1)

loader = MazeLoader()
mazes = loader.from_file(sys.argv[1])
sol_total = 1
for maze in mazes:
    sol_maze = 0
    for i in range(len(maze.starts)):
        solver = MazeSolver(maze, i)
        solver.solve()
        solution = solver.path
        sol_maze += len(solution)
    sol_total *= sol_maze

print(sol_total)
