#!/usr/bin/env python
from collections import Counter
import heapq

from ibidem.advent_of_code.util import get_input_name


def load(fobj):
    for line in fobj:
        yield int(line.strip())


def part1(input):
    counter = Counter(input)
    one, two, three = counter.most_common(3)
    return one[0] * two[0] * three[0]


def part2(input):
    counter = Counter(input)
    one, two, three = heapq.nsmallest(3, counter.items(), key=lambda i: i[1])
    return one[0] * two[0] * three[0]


if __name__ == "__main__":
    with open(get_input_name(1, 2026)) as fobj:
        p1_result = part1(load(fobj))
        print(f"Part 1: {p1_result}")
    with open(get_input_name(1, 2026)) as fobj:
        p2_result = part2(load(fobj))
        print(f"Part 2: {p2_result}")
