"""geometry-unit-4.py: the values of area-01, worked out here in exact numbers, never from the keys. Areas of joined figures are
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
assert drawn("area-01-how-many-squares") == {"W01": 24, "W02": 875, "W03": 88}
assert 6 + 3 * F(1, 2) + 2 * F(1, 2) + F(1, 4) == F(7, 2) * F(5, 2) == F(35, 4) and F(35, 4) * 100 == 35 * 25 == 875
assert 2 * (9 + 1) == 2 * (5 + 5) == 2 * (6 + 4) == 20 and 12 * 9 - 5 * 4 == 7 * 9 + 5 * 5 and 15 * 10 * 20 * 20 == 300 * 200

EXAMPLES = {
    "area-01": {
        "R01": ("4 rows of 6", F(24)), "P01": ("the way round 6 by 4", F(2 * (6 + 4))), "A01": ("3.5 by 2.5", F(7, 2) * F(5, 2)), "B01": ("the deck less the hatch", F(108 - 20)), "B02": ("the deck in two pieces", F(63 + 25)), "C01": ("100 rows of 100", F(10000)),
        "E01": ("exercise 1: 8 by 4", F(8 * (12 - 8))), "E02": ("exercise 2: the room less the stove", F(9, 2) * F(16, 5) - F(3, 2) * F(3, 5)), "E03": ("exercise 3: 15 by 10 tiles", F(300, 20) * F(200, 20))},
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
        *item("AR1T3", "twin of B02: 10 by 6 less 3 by 2", 60 - 6, "10 * 6 - 3 * 2", "10 ENTER 6 * 3 ENTER 2 * -", ("A", "added", 60 + 6), ("B", "the whole card", 60)),
        *item("AR1T4", "twin of C01: 2 square metres", 2 * 100 * 100, "2 * 100 * 100", "2 ENTER 100 * 100 *", ("A", "2 * 100", 200)),
        *item("AR1M1", "mixed review: 15 and 20", root(225 + 400), "SQRT 15 * 15 + 20 * 20", "15 ENTER 15 * 20 ENTER 20 * + SQRT", ("A", "15 + 20", 15 + 20), ("B", "no root", 225 + 400)),
        *item("AR1M2", "mixed review: 41 and 9", root(1681 - 81), "SQRT 41 * 41 - 9 * 9", "41 ENTER 41 * 9 ENTER 9 * - SQRT", ("A", "41 - 9", 41 - 9), ("B", "no root", 1681 - 81)),
        *item("AR1M3", "mixed review: (-1, 7) to (4, -5)", root(25 + 144), "SQRT 5 * 5 + 12 * 12", "5 ENTER 5 * 12 ENTER 12 * + SQRT", ("A", "5 + 12", 5 + 12), ("B", "3 across and 2 down, as shown", read_off(9 + 4))),
        *item("AR1M4", "mixed review: beside 48 and 71", 180 - 48 - 71, "180 - 48 - 71", "180 ENTER 48 - 71 -", ("A", "48 + 71", 48 + 71))],
}
run("geometry unit 4", EXAMPLES, ITEMS)
