from fractions import Fraction

import pytest

from main import ParseError, parse_instruction, solve, solve_axis

SAMPLE = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
""".splitlines()


@pytest.mark.parametrize(
    "instruction, expected",
    [
        ("A is at 10606,13707", [({"A": 1}, 10606, {"A": 1}, 13707)]),
        ("A is at -5,-7", [({"A": 1}, -5, {"A": 1}, -7)]),
        ("B is +17,-161 from A", [({"B": 1, "A": -1}, 17, {"B": 1, "A": -1}, -161)]),
        ("G is +0,-0 from H", [({"G": 1, "H": -1}, 0, {"G": 1, "H": -1}, 0)]),
        (
            "SHOVEL is between F and C",
            [({"SHOVEL": 2, "F": -1, "C": -1}, 0, {"SHOVEL": 2, "F": -1, "C": -1}, 0)],
        ),
        # Repeated names must accumulate rather than overwrite each other.
        ("P is between Q and Q", [({"P": 2, "Q": -2}, 0, {"P": 2, "Q": -2}, 0)]),
        ("P is between P and Q", [({"P": 1, "Q": -1}, 0, {"P": 1, "Q": -1}, 0)]),
    ],
)
def test_parse_instruction(instruction, expected):
    assert parse_instruction(instruction) == expected


@pytest.mark.parametrize(
    "instruction",
    [
        "",
        "A is near B",
        "a is at 1,2",
        "A is at 1.5,2",
        "A is at 1,2 from B",
        "A is between B",
        "A is at 1,2 please",
    ],
)
def test_parse_instruction_rejects_malformed_input(instruction):
    with pytest.raises(ParseError, match="Could not parse"):
        parse_instruction(instruction)


def test_solve_axis_solves_coupled_equations():
    rows = [
        ({"A": Fraction(1), "B": Fraction(1)}, Fraction(10)),
        ({"A": Fraction(1), "B": Fraction(-1)}, Fraction(4)),
    ]
    assert solve_axis(rows, ["A", "B"]) == {"A": 7, "B": 3}


def test_solve_axis_is_exact_for_non_integer_results():
    rows = [({"A": Fraction(3)}, Fraction(1))]
    assert solve_axis(rows, ["A"]) == {"A": Fraction(1, 3)}


def test_solve_axis_omits_undetermined_variables():
    rows = [
        ({"A": Fraction(1)}, Fraction(5)),
        ({"B": Fraction(1), "C": Fraction(-1)}, Fraction(2)),
    ]
    assert solve_axis(rows, ["A", "B", "C"]) == {"A": 5}


def test_solve_axis_accepts_redundant_equations():
    rows = [
        ({"A": Fraction(1)}, Fraction(5)),
        ({"A": Fraction(2)}, Fraction(10)),
    ]
    assert solve_axis(rows, ["A"]) == {"A": 5}


def test_solve_axis_rejects_inconsistent_equations():
    rows = [
        ({"A": Fraction(1)}, Fraction(5)),
        ({"A": Fraction(1)}, Fraction(6)),
    ]
    with pytest.raises(ParseError, match="inconsistent"):
        solve_axis(rows, ["A"])


def test_solve_sample():
    # G and H are only known relative to each other, so neither is returned.
    assert solve(SAMPLE) == {
        "A": (10606, 13707),
        "B": (10623, 13546),
        "C": (10410, 13777),
        "D": (10501, 13717),
        "E": (10379, 13888),
        "F": (9960, 13817),
        "SHOVEL": (10185, 13797),
    }


def test_solve_does_not_depend_on_instruction_order():
    assert solve(SAMPLE[::-1]) == solve(SAMPLE)


def test_solve_ignores_blank_lines():
    assert solve(["", "A is at 1,2", ""]) == {"A": (1, 2)}


def test_solve_works_backwards_from_a_midpoint():
    instructions = ["M is between A and B", "A is at 0,0", "M is at 3,4"]
    assert solve(instructions)["B"] == (6, 8)


def test_solve_requires_both_axes_to_be_consistent():
    with pytest.raises(ParseError, match="inconsistent"):
        solve(["A is at 1,2", "A is at 1,3"])
