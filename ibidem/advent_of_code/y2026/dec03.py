#!/usr/bin/env python

from ibidem.advent_of_code.board import Board
from ibidem.advent_of_code.util import get_input_name


def load(fobj):
    return Board.from_string(fobj.read())


def has_square(start_x: int, start_y: int, size: int, map: Board) -> bool:
    for x in (start_x, start_x+size):
        for y in (start_y, start_y+size):
            if map.get(x, y) != "#":
                return False
    return True


def part1(map: Board):
    squares = 0
    for x in range(0, map.size_x):
        for y in range(0, map.size_y):
            for size in range(1, map.size_x-x):
                if y+size >= map.size_y:
                    continue
                if has_square(x, y, size, map):
                    squares += 1
    return squares


def has_rotated_square(start_x, start_y, variant: tuple[int, int], map: Board) -> bool:
    """Variant is a manhattan distance between each corner

    has_square above is essentially the same as calling has_rotated_square(x, y, (size, 0), map)
    """
    size_x, size_y = variant
    for x in (start_x, start_x+size_x):
        for y in (start_y, start_y+size_y):
            if map.get(x, y) != "#":
                return False
    return True


def rotated_squares(start_x, start_y, size: int, map: Board) -> int:
    variants = []
    for x in range(0, size):
        y = size - x
        if y == 0:
            continue
        variants.append((x, y))
    squares = 0
    for variant in variants:
        if has_rotated_square(start_x, start_y, variant, map):
            squares += 1
    return squares


def part2(map: Board):
    squares = 0
    for x in range(0, map.size_x):
        for y in range(0, map.size_y):
            for size in range(1, map.size_x-x):
                if y+size >= map.size_y:
                    continue
                squares += rotated_squares(x, y, size, map)
    return squares


if __name__ == "__main__":
    with open(get_input_name(3, 2026)) as fobj:
        p1_result = part1(load(fobj))
        print(f"Part 1: {p1_result}")
    with open(get_input_name(3, 2026)) as fobj:
        p2_result = part2(load(fobj))
        print(f"Part 2: {p2_result}")
