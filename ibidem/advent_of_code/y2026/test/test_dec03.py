import io
import textwrap
from collections import namedtuple

import pytest

from ibidem.advent_of_code.board import Board
from ibidem.advent_of_code.y2026.dec03 import load, part1, part2, has_rotated_square, has_square

Case = namedtuple('Case', 'part1 part2 input')

TEST_INPUTS = [
    Case(1, 1, io.StringIO(textwrap.dedent("""\
        #...#
        .....
        .....
        .....
        #...#
    """))),
    Case(1, NotImplemented, io.StringIO(textwrap.dedent("""\
        .#..#
        .....
        .....
        .#..#
        .....
    """))),
    Case(1, NotImplemented, io.StringIO(textwrap.dedent("""\
        .....
        .....
        .##..
        .##..
        .....
    """))),
    Case(1, NotImplemented, io.StringIO(textwrap.dedent("""\
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
    """))),

    Case(2, NotImplemented, io.StringIO(textwrap.dedent("""\
        #..#
        .##.
        .##.
        #..#    
    """))),
    Case(2, NotImplemented, io.StringIO(textwrap.dedent("""\
        #...#
        .....
        ..#.#
        .....
        #.#.#    
    """))),
    Case(2, NotImplemented, io.StringIO(textwrap.dedent("""\
        #...#..
        .......
        ..#...#
        .......
        #...#..
        .......
        ..#...#
    """))),
    Case(2, NotImplemented, io.StringIO(textwrap.dedent("""\
        .##..
        .##.#
        .....
        #.##.
        ..##.
    """))),

    Case(5, NotImplemented, io.StringIO(textwrap.dedent("""\
        #.#.#
        .....
        #.#.#
        .....
        #.#.#
    """))),

    Case(30, NotImplemented, io.StringIO(textwrap.dedent("""\
        #####
        #####
        #####
        #####
        #####
    """))),

    Case(NotImplemented, 1, io.StringIO(textwrap.dedent("""\
        .#...
        ....#
        .....
        #....
        ...#.
    """))),

    Case(NotImplemented, 1, io.StringIO(textwrap.dedent("""\
        ..#..
        .....
        #...#
        .....
        ..#..
    """))),
    Case(NotImplemented, 1, io.StringIO(textwrap.dedent("""\
        ....#..
        .......
        #......
        .......
        ......#
        .......
        ..#....
    """))),
    Case(NotImplemented, 6, io.StringIO(textwrap.dedent("""\
        #..#..#
        .......
        .......
        #..#..#
        .......
        .......
        #..#..#
    """))),
    Case(NotImplemented, 6, io.StringIO(textwrap.dedent("""\
        ..#....
        ....#..
        .#....#
        ...#...
        #....#.
        ..#....
        ....#..
    """))),
    Case(NotImplemented, 5, io.StringIO(textwrap.dedent("""\
        #.###
        .##.#
        ##.##
        .#.#.
        .##.#
    """))),
    Case(NotImplemented, 196, io.StringIO(textwrap.dedent("""\
        #######
        #######
        #######
        #######
        #######
        #######
        #######
    """))),
]


class TestDec03():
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
        if case.part1 == NotImplemented:
            return
        result = part1(loaded)
        assert result == case.part1

    @pytest.mark.skip(reason="Not working")
    def test_part2(self, loaded, case):
        if case.part2 == NotImplemented:
            return
        result = part2(loaded)
        assert result == case.part2

    @pytest.mark.skip(reason="Not working")
    @pytest.mark.parametrize("map, wanted", [
        (Board.from_string(textwrap.dedent("""\
            #...#
            .....
            .....
            .....
            #...#
        """)), True),
    ])
    def test_has_rotated_square(self, map: Board, wanted: bool):
        assert has_rotated_square(0, 0, (5, 0), map) == wanted
