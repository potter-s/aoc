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

class MazeSolver():
    def __init__(self, maze, start):
        self.maze = maze
        self.start = start
        self.seen = {}
        self.path = []
    def visited(self, x, y):
        return (x, y) in self.seen
    def solve(self):
        size_x, size_y = maze.dim()
        visited = {}
        parent = {}
        queue = []
        start = self.maze.start(i)
        (x, y) = start
        queue.append((x, y))
        visited[(x, y)] = 1

        while len(queue) > 0:
            (x, y) = queue.pop(0)
            if (x, y) in self.maze.ends:
                break
            if x > 0 and not self.maze.at(x - 1, y, '#') and (x - 1, y) not in visited:
                visited[(x - 1, y)] = 1
                parent[(x - 1, y)] = x, y
                queue.append([x - 1, y])
            if y > 0 and not self.maze.at(x, y - 1, '#') and (x, y - 1) not in visited:
                visited[(x, y - 1)] = 1
                parent[(x, y - 1)] = x, y
                queue.append([x, y - 1])
            if x + 1 < size_x and not self.maze.at(x + 1, y, '#') and (x + 1, y) not in visited:
                visited[(x + 1, y)] = 1
                parent[(x + 1, y)] = x, y
                queue.append([x + 1, y])
            if y + 1 < size_y and not self.maze.at(x, y + 1, '#') and (x, y + 1) not in visited:
                visited[(x, y + 1)] = 1
                parent[(x, y + 1)] = x, y
                queue.append([x, y + 1])

        while (x, y) != start:
            self.path.append((x, y))
            (x, y) = parent[(x, y)]


# FIXME - maybe this ought to go in the Maze class too
def get_maze(fn):
    grid = []
    starts = []
    ends = []
    y = 0

    with open(sys.argv[1], 'r') as fh:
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


if len(sys.argv) < 2:
    sys.exit(1)

mazes = get_maze(sys.argv[1])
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

