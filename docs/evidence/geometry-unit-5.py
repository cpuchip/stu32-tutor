"""geometry-unit-5.py: the values of circ-01 and circ-02, worked out here from Python's own pi and square roots, never from the keys. The table of polygons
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
assert f"{3 / 0.8660:.2f}" == "3.46" == rows[0][2][:4]
assert f"{math.sqrt(10 * 10 - 5 * 5):.3f}" == "8.660" and f"{half:.4f}" == "0.8660"

def typed(v):
    v = F(v)
    return f"{float(abs(v)):.10g}" + (" CHS" if v < 0 else "")


def item(iid, what, value, alg, rpn, *slips):
    """An item's rows: the answer typed, its working (none if alg is ""), and each slip (letter, what, value), typed as the learner would."""
    v = F(value)
    rows = [(iid, what + ", typed", typed(v), typed(v), v)] + ([(iid + "W", "its working", alg, rpn, v)] if alg else [])
    return rows + [(iid + n, "slip: " + w, typed(x), typed(x), F(x)) for n, w, x in slips]


# circ-02: between 2 and 4 squares; the shut-in areas; the pizzas; the ring; the same rope round a square and a circle.
for n, a, b in rows:
    inner, outer = n * math.sin(pi / n) * math.cos(pi / n), n * math.tan(pi / n)
    assert inner < pi < outer and 2 < pi < 4
assert pi * 15 * 15 > 2 * pi * 10 * 10 and 25 - 9 == 16 and pi * 16 > 50 and (20 / 4) ** 2 == 25 and 6.5 < pi * (10 / pi) ** 2 - 25 < 7


EXAMPLES = {
    "circ-01": {
        "A01": ("OM: a radius of 1 and half a side", fix4(half)), "A02": ("MP: what is left of the radius", fix4(1 - half)),
        "A03": ("a side of the 12", fix4(math.sqrt(0.25 + (1 - half) ** 2))), "A04": ("6 sides of the 12", fix4(6 * math.sqrt(0.25 + (1 - half) ** 2))),
        "B01": ("the rope: 8 across", fix4(8 * pi)), "C01": ("the tree: 44 round", fix4(44 / pi)), "D01": ("the wheel: 100 over 0.7 pi", fix4(100 / (0.7 * pi))),
        "E01": ("exercise 1: 1.2 across", fix4(1.2 * pi)), "E02": ("exercise 2: 22 over 7", fix4(22 / 7)), "E03": ("exercise 3: 2 pi", fix4(2 * pi))},
    "circ-02": {
        "A01": ("the grass: radius 5", fix4(25 * pi)), "B01": ("one pizza of 30", fix4(225 * pi)), "B02": ("two of 20", fix4(200 * pi)), "C01": ("the path: 16 pi", fix4(16 * pi)),
        "D01": ("the rope for 50", fix4(math.sqrt(50 / pi))), "E01": ("exercise 1: radius 0.6", fix4(0.36 * pi)), "E02": ("exercise 2: the radius", fix4(10 / pi)),
        "E03": ("exercise 2: the area", fix4(100 / pi)), "E04": ("exercise 3: half of pi", fix4(pi / 2))},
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
    "circ-02": [
        *item("CI2F1", "from before: radius 11, times pi", 22, "2 * 11", "2 ENTER 11 *", ("A", "the radius", 11), ("B", "11 * 11", 121)),
        *item("CI2F2", "from before: half of 15 by 6", F(15 * 6, 2), "15 * 6 / 2", "15 ENTER 6 * 2 /", ("A", "not halved", 90)),
        *item("CI2T1", "twin of A01: radius 9, times pi", 81, "9 * 9", "9 ENTER 9 *", ("A", "2 * 9", 18), ("B", "18 * 18", 324)),
        *item("CI2T2", "twin of B01: 3 times the radius", 9, "3 * 3", "3 ENTER 3 *", ("A", "3 times", 3), ("B", "3 + 3", 6)),
        *item("CI2T3", "twin of C01: 8 and 5, times pi", 64 - 25, "8 * 8 - 5 * 5", "8 ENTER 8 * 5 ENTER 5 * -", ("A", "3 * 3", 9), ("B", "64 + 25", 89)),
        *item("CI2T4", "twin of D01: 144 times pi", 2 * root(144), "2 * SQRT 144", "144 ENTER SQRT 2 *", ("A", "the radius", 12), ("B", "144 / 2", 72)),
        *item("CI2M1", "mixed review: 26 times pi round", F(26, 2), "26 / 2", "26 ENTER 2 /", ("A", "the diameter", 26), ("B", "2 * 26", 52)),
        *item("CI2M2", "mixed review: 6 and 11, height 4", F(17 * 4, 2), "() 6 + 11 > * 4 / 2", "6 ENTER 11 + 4 * 2 /", ("A", "not halved", 68), ("B", "6 * 11 * 4", 264), ("C", "6 + 11 * 4 / 2", 28)),
        *item("CI2M3", "mixed review: 37 and 12", root(1369 - 144), "SQRT 37 * 37 - 12 * 12", "37 ENTER 37 * 12 ENTER 12 * - SQRT", ("A", "37 - 12", 25), ("B", "no root", 1225)),
        *item("CI2M4", "mixed review: beside 127", 180 - 127, "180 - 127", "180 ENTER 127 -", ("A", "taken as equal", 127))],
}
run("geometry unit 5", EXAMPLES, ITEMS)
