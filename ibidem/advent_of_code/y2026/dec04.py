#!/usr/bin/env python
import itertools
from functools import cache

from ibidem.advent_of_code.util import get_input_name


def load(fobj):
    return fobj.read().splitlines(keepends=False)


@cache
def is_valid(barcode: str, instruction: str) -> bool:
    for b, i in zip(barcode, itertools.cycle(instruction)):
        if b == i or b == "?":
            continue
        return False
    return True


def make_instruction(barcode: str) -> str:
    for length in range(1, len(barcode)):
        candidate = ["?"] * length
        for part in itertools.batched(barcode, length):
            if "?" in candidate:
                for i, c in enumerate(part):
                    if c != "?" and candidate[i] == "?":
                        candidate[i] = c
            if not is_valid("".join(part), "".join(candidate)):
                break
        else:
            result = "".join(candidate)
            if "?" in candidate:
                return result.replace("?", "r")
            return result
    return barcode


def part1(input: list[str]):
    result = 0
    for barcode in input:
        instruction = make_instruction(barcode)
        result += len(instruction)
    return result


def part2(input):
    barcode = "".join(input)
    instruction = make_instruction(barcode)
    return len(instruction)


if __name__ == "__main__":
    with open(get_input_name(4, 2026)) as fobj:
        p1_result = part1(load(fobj))
        print(f"Part 1: {p1_result}")
    with open(get_input_name(4, 2026)) as fobj:
        p2_result = part2(load(fobj))
        print(f"Part 2: {p2_result}")
