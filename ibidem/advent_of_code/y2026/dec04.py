#!/usr/bin/env python
import itertools
import re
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
    must_have = set(barcode)
    if "?" in must_have:
        must_have.remove("?")
    if len(must_have) == 0:
        return "r"
    if len(must_have) == 1:
        return must_have.pop()
    must_have = frozenset(must_have)
    for candidate in make_candidates(barcode, must_have):
        if is_valid(barcode, candidate):
            return candidate
    return barcode.replace("?", "r")


def make_candidates(barcode: str, must_have: frozenset[str]):
    for length in range(len(must_have), len(barcode)):
        for start in range(len(barcode)):
            candidate = barcode[start:start+length]
            if len(candidate) < length:
                continue
            yield from one_questionmark(candidate, must_have)


@cache
def one_questionmark(candidate: str, must_have: frozenset[str]) -> list[str]:
    if not "?" in candidate:
        return [candidate]
    result = []
    for color in sorted(must_have):
        next = candidate.replace("?", color, count=1)
        if "?" in next:
            result.extend(one_questionmark(next, must_have))
        else:
            result.append(next)
    return result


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
