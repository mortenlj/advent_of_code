#!/usr/bin/env python

from ibidem.advent_of_code.util import get_input_name
from itertools import cycle

WAYPOINTS = list("roygbv")


def load(fobj):
    return list(fobj.read().strip())


def part1(program):
    position = 0
    waypoints = cycle(WAYPOINTS)
    next(waypoints)
    current = None
    for next_waypoint in program:
        steps = 0
        while current != next_waypoint:
            current = next(waypoints)
            position += 1
            steps += 1
        print(f"Reached waypoint {next_waypoint} after {steps} steps (current position {position}")
        current = None
    return position


def distance_to(t, map):
    for i, w in enumerate(map):
        if i == 0:
            continue
        if w == t:
            return i
    return 0


def part2(program):
    distance_map = {}
    map = WAYPOINTS + WAYPOINTS
    for i, w in enumerate(WAYPOINTS):
        distance_map[w] = {}
        for t in WAYPOINTS:
            distance_map[w][t] = distance_to(t, map[i:])
    distance = 0
    current_waypoint = "r"
    while program:
        candidates = set(program)
        next_moves = list(sorted((distance_map[current_waypoint][t], t) for t in candidates))
        next_move = next_moves[-1]
        distance += next_move[0]
        program.remove(next_move[1])
        current_waypoint = next_move[1]
    return distance

if __name__ == "__main__":
    with open(get_input_name(2, 2026)) as fobj:
        p1_result = part1(load(fobj))
        print(f"Part 1: {p1_result}")
    with open(get_input_name(2, 2026)) as fobj:
        p2_result = part2(load(fobj))
        print(f"Part 2: {p2_result}")
