def parse_input_file():
    with open("day4.txt") as f:
        return f.read().split()


def min_period(line):
    known = [(i, c) for i, c in enumerate(line) if c != "?"]
    p = max(1, len({c for _, c in known}))
    while True:
        seen = {}
        if all(seen.setdefault(i % p, c) == c for i, c in known):
            return p
        p += 1


def part1():
    return sum(min_period(l) for l in parse_input_file())


def part2():
    return min_period("".join(parse_input_file()))
