import re
from collections import defaultdict
import z3

LINE_PATTERNS = [
    # NAME is at X,Y
    ("at", re.compile(r"^(\w+) is at (-?\d+),(-?\d+)$")),
    # NAME is +DX,+DY from OTHER
    ("offset", re.compile(r"^(\w+) is ([+-]\d+),([+-]\d+) from (\w+)$")),
    # NAME is between A and B
    ("between", re.compile(r"^(\w+) is between (\w+) and (\w+)$")),
]


def parse_line(line):
    """Decode one line into (name, kind, data).

    kind == "at":      data = (x, y)                absolute position
    kind == "offset":  data = (dx, dy, ref)         position = ref + (dx, dy)
    kind == "between": data = (a, b)                position relates to a and b
    """
    line = line.strip()
    for kind, pattern in LINE_PATTERNS:
        m = pattern.match(line)
        if not m:
            continue
        name, *rest = m.groups()
        if kind == "at":
            return name, kind, (int(rest[0]), int(rest[1]))
        if kind == "offset":
            return name, kind, (int(rest[0]), int(rest[1]), rest[2])
        return name, kind, (rest[0], rest[1])
    raise ValueError(f"Unrecognised line: {line!r}")


def parse_input(path="day7.txt"):
    """Return {name: [(kind, data), ...]}.

    A name can appear on several lines (e.g. both an offset and a "between"),
    so every line for it is kept.
    """
    nodes = defaultdict(list)
    with open(path) as f:
        for line in filter(str.strip, f):
            name, kind, data = parse_line(line)
            nodes[name].append((kind, data))
    return nodes


def part1():
    nodes = parse_input()
    solver = z3.Solver()
    for name in nodes:
        x = z3.Real(f"{name}_x")
        y = z3.Real(f"{name}_y")
    for name, constraints in nodes.items():
        x = z3.Real(f"{name}_x")
        y = z3.Real(f"{name}_y")
        for kind, data in constraints:
            if kind == "at":
                solver.add(x == data[0])
                solver.add(y == data[1])
            elif kind == "offset":
                dx, dy, ref = data
                solver.add(x == z3.Real(f"{ref}_x") + dx)
                solver.add(y == z3.Real(f"{ref}_y") + dy)
            elif kind == "between":
                a, b = data
                ax = z3.Real(f"{a}_x")
                ay = z3.Real(f"{a}_y")
                bx = z3.Real(f"{b}_x")
                by = z3.Real(f"{b}_y")
                # "between" means the exact midpoint of a and b.
                solver.add(2 * x == ax + bx)
                solver.add(2 * y == ay + by)
    if solver.check() == z3.sat:
        model = solver.model()
        return (
            model.eval(z3.Real("SHOVEL_x")).as_long(),
            model.eval(z3.Real("SHOVEL_y")).as_long(),
        )


def part2():
    # Same as part 1 but we look for X instead of SHOVEL
    nodes = parse_input()
    solver = z3.Solver()
    for name in nodes:
        x = z3.Real(f"{name}_x")
        y = z3.Real(f"{name}_y")
    for name, constraints in nodes.items():
        x = z3.Real(f"{name}_x")
        y = z3.Real(f"{name}_y")
        for kind, data in constraints:
            if kind == "at":
                solver.add(x == data[0])
                solver.add(y == data[1])
            elif kind == "offset":
                dx, dy, ref = data
                solver.add(x == z3.Real(f"{ref}_x") + dx)
                solver.add(y == z3.Real(f"{ref}_y") + dy)
            elif kind == "between":
                a, b = data
                ax = z3.Real(f"{a}_x")
                ay = z3.Real(f"{a}_y")
                bx = z3.Real(f"{b}_x")
                by = z3.Real(f"{b}_y")
                # "between" means the exact midpoint of a and b.
                solver.add(2 * x == ax + bx)
                solver.add(2 * y == ay + by)
    if solver.check() == z3.sat:
        model = solver.model()
        return (
            model.eval(z3.Real("X_x")).as_long(),
            model.eval(z3.Real("X_y")).as_long(),
        )
