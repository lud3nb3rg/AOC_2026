from collections import Counter


def parse_input_file():
    with open("day1.txt") as f:
        return [int(line.strip()) for line in f.readlines()]


def part1(input: list[int]):
    counter = Counter(input)
    three_most_common = [elem for elem, _ in counter.most_common(3)]
    return three_most_common[0] * three_most_common[1] * three_most_common[2]


def part2(input: list[int]):
    counter = Counter(input)
    three_least_common = [elem for elem, _ in counter.most_common()[:-4:-1]]
    return three_least_common[0] * three_least_common[1] * three_least_common[2]
