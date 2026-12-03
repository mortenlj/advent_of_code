import io
from collections import namedtuple

import pytest

from ibidem.advent_of_code.y2026.dec02 import load, part1, part2

Case = namedtuple('Case', 'part1 part2 input')

TEST_INPUTS = [
    Case(16, NotImplemented, io.StringIO("obbvb")),
    Case(11, NotImplemented, io.StringIO("roygbv")),
    Case(30, NotImplemented, io.StringIO("vbgyor")),
    Case(35, NotImplemented, io.StringIO("vvvvvv")),

    Case(NotImplemented, 32, io.StringIO("rybryb")),
    Case(NotImplemented, 33, io.StringIO("vrvbvg")),
    Case(NotImplemented, 55, io.StringIO("groovyyoyo")),
    Case(NotImplemented, 103, io.StringIO("roygbvroygbvroygbv")),
]


class TestDec02():
    @pytest.fixture(params=TEST_INPUTS)
    def case(self, request):
        request.param.input.seek(0)
        return request.param

    @pytest.fixture
    def loaded(self, case):
        return load(case.input)

    def test_load(self, loaded):
        assert loaded

    def test_part1(self, loaded, case):
        result = part1(loaded)
        if case.part1 == NotImplemented:
            return
        assert result == case.part1

    def test_part2(self, loaded, case):
        result = part2(loaded)
        if case.part2 == NotImplemented:
            return
        assert result == case.part2
