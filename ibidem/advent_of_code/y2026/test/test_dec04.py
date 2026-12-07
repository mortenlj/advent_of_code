import io
import textwrap
from collections import namedtuple

import pytest

from ibidem.advent_of_code.y2026.dec04 import load, part1, part2, make_instruction, is_valid

Case = namedtuple('Case', 'part1 part2 input')

TEST_INPUTS = [
    Case(16, 16, io.StringIO(textwrap.dedent("""\
        rgbrgbrgbr
        ?rv
        o??v???y
        ??bg?v??
        ??b?????
        ???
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

    def test_load(self, loaded):
        assert isinstance(loaded, list)
        assert loaded[0] == "rgbrgbrgbr"
        assert loaded[-1] == "???"

    @pytest.mark.parametrize("barcode,wanted", [
        ("rgbrgbrgbr", "rgb"),
        ("?rv", "vr"),
        ("o??v???y", "ooyvo"),
        ("??bg?v??", "bvbg"),
        ("??b?????", "b"),
        ("???", "r"),
        ("?bca?cab?", "abc"),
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
        result = part1(loaded)
        assert result == case.part1

    @pytest.mark.skip(reason="Not working")
    def test_part2(self, loaded, case):
        result = part2(loaded)
        assert result == case.part2
