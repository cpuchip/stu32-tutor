"""geometry-unit-5.py: the values of circ-01, worked out here from Python's own pi and square roots, never from the keys. The table of polygons
is worked out twice, by halving arcs and by sine and tangent. Every wrong answer comes from what the slip does. unit_vectors.py writes the
vectors (run it from the repository's root; `--check` compares and writes nothing)."""
import math
import os
import re
import sys
from fractions import Fraction as F
from math import isqrt, pi

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_vectors import run  # noqa: E402

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lessons")


def root(n):
    """The square root of a whole number that has a whole one."""
    assert isqrt(n) ** 2 == n
    return F(isqrt(n))


def fix4(x):
    """A number as the screen shows it at FIX 4."""
    return F(round(x * 10 ** 4), 10 ** 4)


# circ-01: the table, by halving arcs with Pythagoras and by sine and tangent; Archimedes' two numbers; the cup; the rope.
side, rows = 1.0, []
for n in (6, 12, 24, 48, 96):
    height = math.sqrt(1 - side * side / 4)
    rows.append((n, f"{n * side / 2:.4f}", f"{n * side / 2 / height:.4f}"))
    assert rows[-1][1:] == (f"{n * math.sin(pi / n):.4f}", f"{n * math.tan(pi / n):.4f}") and n * side / 2 < pi < n * side / 2 / height
    side = math.sqrt(side * side / 4 + (1 - height) ** 2)
text = open(os.path.join(HERE, "circ-01-round-and-across", "lesson.md"), encoding="utf-8").read()
assert re.findall(r"^\| (\d+) \| (\d\.\d{4}) \| (\d\.\d{4}) \|$", text, re.M) == [(str(n), a, b) for n, a, b in rows]
assert 3 + F(10, 71) < F(pi) < 3 + F(1, 7) == F(22, 7) and 6 * 60 == 360 and f"{25.1 / 8.1:.2f} {25.1 / 7.9:.2f}" == "3.10 3.18"
assert abs(2 * pi * 7 - 2 * pi * 6 - 2 * pi) < 1e-12 and str(pi)[:7] == "3.14159"
half = math.sqrt(1 - 0.25)
assert f"{math.sqrt(10 * 10 - 5 * 5):.3f}" == "8.660" and f"{half:.4f}" == "0.8660"

def typed(v):
    v = F(v)
    return f"{float(abs(v)):.10g}" + (" CHS" if v < 0 else "")


def item(iid, what, value, alg, rpn, *slips):
    """An item's rows: the answer typed, its working (none if alg is ""), and each slip (letter, what, value), typed as the learner would."""
    v = F(value)
    rows = [(iid, what + ", typed", typed(v), typed(v), v)] + ([(iid + "W", "its working", alg, rpn, v)] if alg else [])
    return rows + [(iid + n, "slip: " + w, typed(x), typed(x), F(x)) for n, w, x in slips]


EXAMPLES = {
    "circ-01": {
        "A01": ("OM: a radius of 1 and half a side", fix4(half)), "A02": ("MP: what is left of the radius", fix4(1 - half)),
        "A03": ("a side of the 12", fix4(math.sqrt(0.25 + (1 - half) ** 2))), "A04": ("6 sides of the 12", fix4(6 * math.sqrt(0.25 + (1 - half) ** 2))),
        "B01": ("the rope: 8 across", fix4(8 * pi)), "C01": ("the tree: 44 round", fix4(44 / pi)), "D01": ("the wheel: 100 over 0.7 pi", fix4(100 / (0.7 * pi))),
        "E01": ("exercise 1: 1.2 across", fix4(1.2 * pi)), "E02": ("exercise 2: 22 over 7", fix4(22 / 7)), "E03": ("exercise 3: 2 pi", fix4(2 * pi))},
}


ITEMS = {
    "circ-01": [
        *item("CI1F1", "from before: 9 and 40", root(81 + 1600), "SQRT 9 * 9 + 40 * 40", "9 ENTER 9 * 40 ENTER 40 * + SQRT", ("A", "9 + 40", 49), ("B", "no root", 1681)),
        *item("CI1F2", "from before: an equilateral triangle", F(180, 3), "180 / 3", "180 ENTER 3 /", ("A", "a right angle", 90)),
        *item("CI1T1", "twin of B01: radius 6, times pi", 12, "2 * 6", "2 ENTER 6 *", ("A", "the radius", 6), ("B", "6 * 6", 36)),
        *item("CI1T2", "twin of C01: 30 times pi round", F(30, 2), "30 / 2", "30 ENTER 2 /", ("A", "the diameter", 30), ("B", "2 * 30", 60)),
        *item("CI1T3", "twin of D01: 15 turns of 0.6", 15 * F(6, 10), "0.6 * 15", "0.6 ENTER 15 *", ("A", "15 / 0.6", 25), ("B", "2 * 0.6 * 15", 18)),
        *item("CI1M1", "mixed review: half of 13 by 8", F(13 * 8, 2), "13 * 8 / 2", "13 ENTER 8 * 2 /", ("A", "not halved", 104)),
        *item("CI1M2", "mixed review: 55 over 11, twice", F(2 * 55, 11), "2 * 55 / () 4 + 7 >", "2 ENTER 55 * 4 ENTER 7 + /", ("A", "55 / 11", 5)),
        *item("CI1M3", "mixed review: over 35 and 35", 180 - 70, "180 - 35 - 35", "180 ENTER 35 - 35 -", ("A", "180 - 35", 145)),
        *item("CI1M4", "mixed review: 6x - 5 = 2x + 27", F(27 + 5, 6 - 2), "() 27 + 5 > / 4", "27 ENTER 5 + 4 /", ("A", "4x = 22", F(22, 4)))],
}
run("geometry unit 5", EXAMPLES, ITEMS)
