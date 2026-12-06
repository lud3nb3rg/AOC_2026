from collections import Counter


def parse_input_file():
    with open("day2.txt") as f:
        return list(f.read().strip())


def part1(input: list[str]):
    path = "roygbv"
    distance = 0
    for i in input:
        distance += 1
        while path[distance % 6] != i:
            distance += 1

    return distance


def part2(input: list[str]):
    path = "roygbv"
    optimized_sequence = "rvbgyo"
    letter_counts = Counter(input)
    optim_program = ""
    for i in optimized_sequence:
        optim_program += i * letter_counts[i]
    distance = 0
    for i in optim_program:
        distance += 1
        while path[distance % 6] != i:
            distance += 1
    return distance
