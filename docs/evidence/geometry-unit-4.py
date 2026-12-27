"""geometry-unit-4.py: the values of area-01, area-02 and area-03, worked out here in exact numbers, never from the keys. Areas of joined figures are
worked out from their corners, a second way beside length times width. Every wrong answer comes from what the slip does. unit_vectors.py
writes the vectors (run it from the repository's root; `--check` compares and writes nothing)."""
import math
import os
import re
import sys
from fractions import Fraction as F
from math import isqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_vectors import run  # noqa: E402

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lessons")


def corners(pts):
    """The area inside a figure from its corners, going round (exact)."""
    return abs(sum(F(a[0]) * b[1] - F(b[0]) * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2


def drawn(folder):
    """The areas of the joined grids in a lesson, by the ID of the figure."""
    text = open(os.path.join(HERE, folder, "lesson.md"), encoding="utf-8").read()
    out = {}
    for wid, body in re.findall(r"```widget (\w+) grid\n(.*?)```", text, re.S):
        if "join: on" in body:
            out[wid] = corners([(int(x), int(y)) for x, y in re.findall(r"[.A-Z] (-?\d+) (-?\d+)", re.search(r"points: (.*)", body)[1])])
    return out


def root(n):
    """The square root of a whole number that has a whole one."""
    assert isqrt(n) ** 2 == n
    return F(isqrt(n))


def read_off(n):
    """A root as the screen shows it at FIX 4, which is what a learner types."""
    return F(round(math.sqrt(n) * 10 ** 4), 10 ** 4)


# area-01: what the figures hold; the flag's pieces; the same way round with two areas; the tiles.
assert drawn("area-01-how-many-squares") == {"W01": 24, "W02": 875, "W03": 88, "W04": 88}
assert drawn("area-03-cut-it-up") == {"W01": 42, "W02": 84, "W03": 56, "W04": F(135, 2)} and 20 + F(65, 2) + 15 == F(135, 2)
assert 6 + 3 * F(1, 2) + 2 * F(1, 2) + F(1, 4) == F(7, 2) * F(5, 2) == F(35, 4) and F(35, 4) * 100 == 35 * 25 == 875
assert 2 * (9 + 1) == 2 * (5 + 5) == 2 * (6 + 4) == 20 and 12 * 9 - 5 * 4 == 7 * 9 + 5 * 5 and 15 * 10 * 20 * 20 == 300 * 200

# area-02: the cloth, the one that leans too far, both sides of exercise 1 as the base; heights are never longer than the sides beside them.
assert corners([(0, 0), (9, 0), (12, 5), (3, 5)]) == 45 and corners([(0, 0), (4, 0), (13, 6), (9, 6)]) == 24 and 9 > 5 and 34 > 25
assert corners([(0, 0), (9, 0), (2, 5)]) == corners([(0, 0), (9, 0), (-5, 5)]) == F(45, 2) and 10 * F(48, 10) == 6 * 8 == 48 and 6 > F(48, 10) and 10 > 8
assert 9 * 9 + 12 * 12 == 15 * 15 and 3 * 3 + 4 * 4 == 5 * 5 and 7 < 8 and 9 < 11

# area-03: the sail, its two copies as one parallelogram, the end wall, and every example forwards again.
assert corners([(0, 0), (10, 0), (6, 6), (2, 6)]) == 42 and corners([(0, 0), (14, 0), (16, 6), (2, 6)]) == 84
assert corners([(10, 0), (14, 0), (16, 6), (6, 6)]) == 42 and (16 - 14, 6 - 0) == (2 - 0, 6 - 0) and corners([(0, 0), (8, 0), (8, 5), (4, 9), (0, 5)]) == 56
assert corners([(0, 0), (8, 0), (10, 5)]) + corners([(0, 0), (10, 5), (5, 9)]) + corners([(0, 0), (5, 9), (0, 6)]) == corners([(0, 0), (8, 0), (10, 5), (5, 9), (0, 6)])
assert F(20 * 8, 2) == 80 and F(18 * 7, 2) == 63 and F((3 + 8) * 8, 2) == 44 and 12 * 12 + 5 * 5 == 13 * 13 and 8 * 8 + 6 * 6 == 100 and 15 * 15 + 8 * 8 == 17 * 17

EXAMPLES = {
    "area-01": {
        "R01": ("4 rows of 6", F(24)), "P01": ("the way round 6 by 4", F(2 * (6 + 4))), "A01": ("3.5 by 2.5", F(7, 2) * F(5, 2)), "B01": ("the deck less the hatch", F(108 - 20)), "B02": ("the deck in two pieces", F(63 + 25)), "C01": ("100 rows of 100", F(10000)),
        "E01": ("exercise 1: 8 by 4", F(8 * (12 - 8))), "E02": ("exercise 2: the room less the stove", F(9, 2) * F(16, 5) - F(3, 2) * F(3, 5)), "E03": ("exercise 3: 15 by 10 tiles", F(300, 20) * F(200, 20))},
    "area-02": {
        "A01": ("the cloth: 9 by 5", F(45)), "B01": ("base 4, height 6", F(24)), "C01": ("half of 9 by 5", F(45, 2)), "D01": ("the height on the 5", F(3 * 4, 5)),
        "E01": ("exercise 1: 48 over 6", F(48, 6)), "E02": ("exercise 2: half of 7 by 4", F(14)), "E03": ("exercise 3: half of 2.6 by 5", F(26, 10) * 5 / 2)},
    "area-03": {
        "A01": ("the sail: 4 and 10, height 6", F(42)), "B01": ("the field's height: twice 80 over 20", F(8)), "C01": ("the pennant's height: 13 and 5", root(169 - 25)),
        "C02": ("half of 10 by 12", F(60)), "D01": ("the end wall: 8 by 5 and half of 8 by 4", F(56)), "E01": ("exercise 1: half of 6 by 5", F(15)),
        "E02": ("exercise 2: twice 44 over 8, less 3", F(8)), "E03": ("exercise 3: 5 times the root of 75, which is the root of 1875", read_off(1875))},
}


def typed(v):
    v = F(v)
    return f"{float(abs(v)):.10g}" + (" CHS" if v < 0 else "")


def item(iid, what, value, alg, rpn, *slips):
    """An item's rows: the answer typed, its working (none if alg is ""), and each slip (letter, what, value), typed as the learner would."""
    v = F(value)
    rows = [(iid, what + ", typed", typed(v), typed(v), v)] + ([(iid + "W", "its working", alg, rpn, v)] if alg else [])
    return rows + [(iid + n, "slip: " + w, typed(x), typed(x), F(x)) for n, w, x in slips]


ITEMS = {
    "area-01": [
        *item("AR1F1", "from before: 1.4 times 0.3", F(14, 10) * F(3, 10), "1.4 * 0.3", "1.4 ENTER 0.3 *", ("A", "tenths", F(14 * 3, 10))),
        *item("AR1F2", "from before: 50 - 6 * 7", 50 - 42, "50 - 6 * 7", "50 ENTER 6 ENTER 7 * -", ("A", "left to right", (50 - 6) * 7)),
        *item("AR1T1", "twin of R01: 8 by 7", 8 * 7, "8 * 7", "8 ENTER 7 *", ("A", "the perimeter", 2 * (8 + 7)), ("B", "8 + 7", 8 + 7)),
        *item("AR1T2", "twin of A01: 4.5 by 1.5", F(9, 2) * F(3, 2), "4.5 * 1.5", "4.5 ENTER 1.5 *", ("A", "4 * 1 + 0.5 * 0.5", 4 + F(1, 4)), ("B", "4.5 + 1.5", F(6))),
        *item("AR1T3", "twin of B02: 10 by 6 less 3 by 2", 60 - 6, "10 * 6 - 3 * 2", "10 ENTER 6 * 3 ENTER 2 * -", ("A", "added", 60 + 6), ("B", "the whole card", 60), ("C", "7 * 4", 28)),
        *item("AR1T4", "twin of C01: a square of 2 metres", 200 * 200, "200 * 200", "200 ENTER 200 *", ("A", "2 * 10,000", 20000), ("B", "4 * 100", 400)),
        *item("AR1M1", "mixed review: 15 and 20", root(225 + 400), "SQRT 15 * 15 + 20 * 20", "15 ENTER 15 * 20 ENTER 20 * + SQRT", ("A", "15 + 20", 15 + 20), ("B", "no root", 225 + 400)),
        *item("AR1M2", "mixed review: 41 and 9", root(1681 - 81), "SQRT 41 * 41 - 9 * 9", "41 ENTER 41 * 9 ENTER 9 * - SQRT", ("A", "41 - 9", 41 - 9), ("B", "no root", 1681 - 81)),
        *item("AR1M3", "mixed review: (-1, 7) to (4, -5)", root(25 + 144), "SQRT 5 * 5 + 12 * 12", "5 ENTER 5 * 12 ENTER 12 * + SQRT", ("A", "5 + 12", 5 + 12), ("B", "3 across and 2 down, as shown", read_off(9 + 4))),
        *item("AR1M4", "mixed review: beside 48 and 71", 180 - 48 - 71, "180 - 48 - 71", "180 ENTER 48 - 71 -", ("A", "48 + 71", 48 + 71))],
    "area-02": [
        *item("AR2F1", "from before: beside 90 and 58", 180 - 90 - 58, "180 - 90 - 58", "180 ENTER 90 - 58 -", ("A", "180 - 58", 180 - 58)),
        *item("AR2F2", "from before: 6.5 by 4", F(65, 10) * 4, "6.5 * 4", "6.5 ENTER 4 *", ("A", "the perimeter", 2 * (F(65, 10) + 4))),
        *item("AR2T1", "twin of A01: base 12, height 7", 12 * 7, "12 * 7", "12 ENTER 7 *", ("A", "12 * 8", 12 * 8), ("B", "the perimeter", 2 * (12 + 8))),
        *item("AR2T2", "twin of C01: base 14, height 9", F(14 * 9, 2), "14 * 9 / 2", "14 ENTER 9 * 2 /", ("A", "not halved", 14 * 9), ("B", "14 * 11 / 2", F(14 * 11, 2))),
        *item("AR2T3", "twin of D01: 9, 12 and 15", F(9 * 12, 15), "9 * 12 / 15", "9 ENTER 12 * 15 /", ("A", "54 / 15", F(54, 15)), ("B", "the area", F(9 * 12, 2))),
        *item("AR2M1", "mixed review: 11 by 7 less 5 by 3", 77 - 15, "11 * 7 - 5 * 3", "11 ENTER 7 * 5 ENTER 3 * -", ("A", "added", 77 + 15), ("B", "the whole board", 77), ("C", "6 * 4", 24)),
        *item("AR2M2", "mixed review: 5 square metres", 5 * 100 * 100, "5 * 100 * 100", "5 ENTER 100 * 100 *", ("A", "5 * 100", 500)),
        *item("AR2M3", "mixed review: 34 and 16", root(1156 - 256), "SQRT 34 * 34 - 16 * 16", "34 ENTER 34 * 16 ENTER 16 * - SQRT", ("A", "34 - 16", 34 - 16), ("B", "no root", 1156 - 256)),
        *item("AR2M4", "mixed review: beside 124", 180 - 124, "180 - 124", "180 ENTER 124 -", ("A", "taken as equal", 124))],
    "area-03": [
        *item("AR3F1", "from before: half of 16 by 5", F(16 * 5, 2), "16 * 5 / 2", "16 ENTER 5 * 2 /", ("A", "not halved", 80)),
        *item("AR3F2", "from before: 29 and 21", root(841 - 441), "SQRT 29 * 29 - 21 * 21", "29 ENTER 29 * 21 ENTER 21 * - SQRT", ("A", "29 - 21", 8), ("B", "no root", 400)),
        *item("AR3T1", "twin of A01: 3 and 8, height 4", F(11 * 4, 2), "() 3 + 8 > * 4 / 2", "3 ENTER 8 + 4 * 2 /", ("A", "not halved", 44), ("B", "3 * 8 * 4", 96), ("C", "3 + 8 * 4 / 2", 3 + 16)),
        *item("AR3T2", "twin of B01: 63 over 18, twice", F(2 * 63, 18), "2 * 63 / () 5 + 13 >", "2 ENTER 63 * 5 ENTER 13 + /", ("A", "63 / 18", F(63, 18))),
        *item("AR3T3", "twin of C02: 10, 10 and 12", 12 * root(100 - 36) / 2, "6 * SQRT 10 * 10 - 6 * 6", "10 ENTER 10 * 6 ENTER 6 * - SQRT 6 *", ("A", "12 * 10 / 2", 60), ("B", "12 * 8", 96), ("C", "one half", 24)),
        *item("AR3T4", "twin of D01: 6 by 4 and half of 6 by 3", 24 + 9, "6 * 4 + 6 * 3 / 2", "6 ENTER 4 * 6 ENTER 3 * 2 / +", ("A", "24 + 18", 42), ("B", "6 * 4", 24)),
        *item("AR3M1", "mixed review: under 88", F(180 - 88, 2), "() 180 - 88 > / 2", "180 ENTER 88 - 2 /", ("A", "not halved", 92)),
        *item("AR3M2", "mixed review: 11 by 5", 55, "11 * 5", "11 ENTER 5 *", ("A", "11 * 7", 77), ("B", "halved", F(55, 2))),
        *item("AR3M3", "mixed review: 90,000 square centimetres", F(90000, 100 * 100), "90000 / 100 / 100", "90000 ENTER 100 / 100 /", ("A", "90000 / 100", 900)),
        *item("AR3M4", "mixed review: 5x + 4 = 3x + 26", F(26 - 4, 5 - 3), "() 26 - 4 > / 2", "26 ENTER 4 - 2 /", ("A", "2x = 30", 15)),
        *item("CPG4A", "checkpoint: 2.5 by 1.8", F(25, 10) * F(18, 10), "2.5 * 1.8", "2.5 ENTER 1.8 *", ("1", "the perimeter", 2 * (F(25, 10) + F(18, 10)))),
        *item("CPG4B", "checkpoint: 3 square metres", 30000, "3 * 100 * 100", "3 ENTER 100 * 100 *", ("1", "3 * 100", 300)),
        *item("CPG4C", "checkpoint: 11 by 8 less 4 by 3", 88 - 12, "11 * 8 - 4 * 3", "11 ENTER 8 * 4 ENTER 3 * -", ("1", "added", 100), ("2", "the whole card", 88), ("3", "7 * 5", 35)),
        *item("CPG4D", "checkpoint: base 14, height 8", 112, "14 * 8", "14 ENTER 8 *", ("1", "14 * 9", 126), ("2", "halved", 56)),
        *item("CPG4E", "checkpoint: 12, 16 and 20", F(12 * 16, 20), "12 * 16 / 20", "12 ENTER 16 * 20 /", ("1", "96 / 20", F(96, 20)), ("2", "the area", 96)),
        *item("CPG4F", "checkpoint: 5 and 12, height 8", F(17 * 8, 2), "() 5 + 12 > * 8 / 2", "5 ENTER 12 + 8 * 2 /", ("1", "not halved", 136), ("2", "5 * 12 * 8", 480), ("3", "5 + 12 * 8 / 2", 5 + 48)),
        *item("CPG4G", "checkpoint: 17, 17 and 16", 16 * root(289 - 64) / 2, "8 * SQRT 17 * 17 - 8 * 8", "17 ENTER 17 * 8 ENTER 8 * - SQRT 8 *", ("1", "16 * 17 / 2", 136), ("2", "16 * 15", 240), ("3", "one half", 60))],
}
run("geometry unit 4", EXAMPLES, ITEMS)
