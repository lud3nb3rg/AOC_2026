import tqdm


def part1():
    with open("day3.txt") as f:
        input = f.read().strip().splitlines()
        grid = [list(line) for line in input]
        point_has_tree = {}
        line_trees = [[] for _ in range(len(grid))]
        column_trees = [[] for _ in range(len(grid[0]))]
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == "#":
                    point_has_tree[(i, j)] = True
                    line_trees[i].append((i, j))
                    column_trees[j].append((i, j))
                else:
                    point_has_tree[(i, j)] = False
        # Finding all square with trees in the corners
        num_squares = 0
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if point_has_tree[(i, j)]:
                    for k in range(1, min(len(grid) - i, len(grid[0]) - j)):
                        if (
                            point_has_tree[(i + k, j + k)]
                            and point_has_tree[(i, j + k)]
                            and point_has_tree[(i + k, j)]
                        ):
                            num_squares += 1
        return num_squares


def part2():
    with open("day3.txt") as f:
        grid = f.read().strip().splitlines()
    trees = [
        (i, j) for i, row in enumerate(grid) for j, c in enumerate(row) if c == "#"
    ]
    S = set(trees)
    n = 0
    for a in range(len(trees)):
        x1, y1 = trees[a]
        for b in range(a + 1, len(trees)):
            x2, y2 = trees[b]
            dx, dy = x2 - x1, y2 - y1
            if (x1 - dy, y1 + dx) in S and (x2 - dy, y2 + dx) in S:
                n += 1
            if (x1 + dy, y1 - dx) in S and (x2 + dy, y2 - dx) in S:
                n += 1
    return n // 4
