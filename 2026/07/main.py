"""Advent of Code 2026 - Day 7"""

import re
from fractions import Fraction
from pathlib import Path

# Each instruction is a linear equation. Each coordinate (x and y) is solved as its own
# linear system over the locations:
#   "P is at x,y"            ->  P = x
#   "P is dx,dy from Q"      ->  P - Q = dx
#   "P is between A and B"   ->  2P - A - B = 0   (P is the midpoint of A and B)


class ParseError(Exception):
    pass


def parse_instruction(instruction: str) -> list[tuple[dict[str, Fraction], Fraction, dict[str, Fraction], Fraction]]:
    """Return the equation(s) for one instruction as (x_coeffs, x_const, y_coeffs, y_const)."""
    if m := re.fullmatch(r"([A-Z]+) is at (-?\d+),(-?\d+)", instruction):
        p, x, y = m.group(1), int(m.group(2)), int(m.group(3))
        return [({p: Fraction(1)}, Fraction(x), {p: Fraction(1)}, Fraction(y))]
    if m := re.fullmatch(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)", instruction):
        p, dx, dy, q = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
        coeffs = {p: Fraction(1), q: Fraction(-1)}
        return [(dict(coeffs), Fraction(dx), dict(coeffs), Fraction(dy))]
    if m := re.fullmatch(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", instruction):
        p, a, b = m.group(1), m.group(2), m.group(3)
        coeffs: dict[str, Fraction] = {}
        coeffs[p] = coeffs.get(p, Fraction(0)) + Fraction(2)
        coeffs[a] = coeffs.get(a, Fraction(0)) - Fraction(1)
        coeffs[b] = coeffs.get(b, Fraction(0)) - Fraction(1)
        return [(dict(coeffs), Fraction(0), dict(coeffs), Fraction(0))]
    raise ParseError(f"Could not parse instruction: {instruction}")


def solve_axis(rows: list[tuple[dict[str, Fraction], Fraction]], names: list[str]) -> dict[str, Fraction]:
    """Gauss-Jordan elimination over the rationals. Returns the locations whose value is fully determined."""
    idx = {n: i for i, n in enumerate(names)}
    n_vars = len(names)
    M = []
    for coeffs, const in rows:
        vec = [Fraction(0)] * n_vars
        for name, c in coeffs.items():
            vec[idx[name]] += c
        M.append((vec, const))

    pivots: list[int] = []
    r = 0
    for c in range(n_vars):
        pr = next((i for i in range(r, len(M)) if M[i][0][c] != 0), None)
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        pv = M[r][0][c]
        M[r] = ([v / pv for v in M[r][0]], M[r][1] / pv)
        for i in range(len(M)):
            if i != r and M[i][0][c] != 0:
                f = M[i][0][c]
                M[i] = ([a - f * b for a, b in zip(M[i][0], M[r][0])], M[i][1] - f * M[r][1])
        pivots.append(c)
        r += 1

    if any(const != 0 for _, const in M[r:]):
        raise ParseError("Instructions are inconsistent")

    pivot_set = set(pivots)
    solved: dict[str, Fraction] = {}
    for i, c in enumerate(pivots):
        row = M[i][0]
        # Determined only if no free variable appears in this row.
        if all(row[j] == 0 for j in range(n_vars) if j != c and j not in pivot_set):
            solved[names[c]] = M[i][1]
    return solved


def solve(instructions: list[str]) -> dict[str, tuple[Fraction, Fraction]]:
    equations = [eq for ins in instructions if ins for eq in parse_instruction(ins)]
    names = sorted({n for xc, _, yc, _ in equations for n in (*xc, *yc)})
    xs = solve_axis([(xc, xc_const) for xc, xc_const, _, _ in equations], names)
    ys = solve_axis([(yc, yc_const) for _, _, yc, yc_const in equations], names)
    return {n: (xs[n], ys[n]) for n in names if n in xs and n in ys}


if __name__ == "__main__":
    path = Path(__file__).resolve().parent / "input.txt"
    instructions = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()]
    locations = solve(instructions)
    print(f"Solution to Part A: {locations['SHOVEL'][0]},{locations['SHOVEL'][1]}")  # 11165,19104
    print("*" * 20)
    print(f"Solution to Part B: {locations['X'][0]},{locations['X'][1]}")  # 11999,14259
