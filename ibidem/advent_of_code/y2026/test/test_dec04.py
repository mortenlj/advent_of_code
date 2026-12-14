import io
import textwrap
from collections import namedtuple

import pytest

from ibidem.advent_of_code.y2026.dec04 import load, part1, part2, make_instruction, is_valid

Case = namedtuple('Case', 'part1 part2 input')

TEST_INPUTS = [
    Case(16, NotImplemented, io.StringIO(textwrap.dedent("""\
        rgbrgbrgbr
        ?rv
        o??v???y
        ??bg?v??
        ??b?????
        ???
    """))),
    Case(NotImplemented, 16, io.StringIO(textwrap.dedent("""\
        rro??
        ?g
        ?g???
        ??r?????
        ??g?
        ??
        yy?v?o
        ???v
        b?g??
        ?y??v?or
        ????r?o
        ??
        ?????
        ?r??v?r
    """))),
]


class TestDec04():
    @pytest.fixture(params=TEST_INPUTS)
    def case(self, request):
        request.param.input.seek(0)
        return request.param

    @pytest.fixture
    def loaded(self, case):
        return load(case.input)

    @pytest.mark.parametrize("barcode,wanted", [
        ("rgbrgbrgbr", "rgb"),
        ("?rv", "vr"),
        ("o??v???y", "oryvr"),
        ("??bg?v??", "rvbg"),
        ("??b?????", "b"),
        ("???", "r"),
        ("?bca?cab?", "abc"),
        ("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", "rrovbrgogryyrvro")
    ])
    def test_make_instruction(self, barcode, wanted):
        actual = make_instruction(barcode)
        assert actual == wanted

    @pytest.mark.parametrize("barcode, instruction, wanted", [
        ("rgbrgbrgbr", "rgb", True),
        ("rgbrgbrgbr", "rg", False),
        ("?rv", "vr", True),
        ("?rv", "rv", False),
        ("o??v???y", "ovyvo", True),
        ("o??v???y", "ooyvo", True),
        ("o??v???y", "voovy", False),
        ("??bg?v??", "bvbg", True),
        ("??bg?v??", "bgbv", False),
        ("??b?????", "b", True),
        ("???", "r", True),
        ("?bca?cab?", "abc", True),
    ])
    def test_is_valid(self, barcode, instruction, wanted):
        actual = is_valid(barcode, instruction)
        assert actual == wanted

    def test_part1(self, loaded, case):
        if case.part1 is NotImplemented:
            return
        result = part1(loaded)
        assert result == case.part1

    def test_part2(self, loaded, case):
        if case.part2 is NotImplemented:
            return
        result = part2(loaded)
        assert result == case.part2
