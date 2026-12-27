"""geometry-unit-2.py: the values of tri-01, worked out here in exact numbers, never from the keys. Angles are whole degrees; every wrong
answer comes from what the slip does. unit_vectors.py writes the vectors (run it from the repository's root; `--check`
compares and writes nothing)."""
import math
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_vectors import run  # noqa: E402


def third(a, b):
    """The angle two angles leave of a triangle's 180."""
    c = 180 - a - b
    assert min(a, b, c) > 0, (a, b)
    return F(c)


def outside(a, b):
    """The exterior angle at the corner far from a and b: beside the third angle on a straight line, and the two together."""
    e = 180 - third(a, b)
    assert e == a + b
    return e


def share(times, plus=0, total=180):
    """x, when the parts 1x, 2x, ... and a number make a total."""
    return F(total - plus, sum(times))


# tri-01: the triangle with sides 6, 7 and 8, whose three angles read to whole degrees make 181.
sides = {"6": (49 + 64 - 36, 2 * 7 * 8), "7": (36 + 64 - 49, 2 * 6 * 8), "8": (36 + 49 - 64, 2 * 6 * 7)}
exact = [math.degrees(math.acos(p / q)) for p, q in sides.values()]
assert [round(v) for v in exact] == [47, 58, 76] and all(0 < r - v < 0.5 for r, v in zip((47, 58, 76), exact)) and abs(sum(exact) - 180) < 1e-9
assert [share((1, 2, 3)) * k for k in (1, 2, 3)] == [30, 60, 90] and [share((1, 1, 4)) * k for k in (1, 1, 4)] == [30, 30, 120]

EXAMPLES = {
    "tri-01": {
        "A01": ("the three readings of the 6, 7, 8 triangle", F(47 + 58 + 76)), "B01": ("the third angle, from 62 and 71", third(62, 71)),
        "C01": ("the exterior angle at the lighthouse", outside(62, 71)), "D01": ("30, 60 and 90 together", F(180)),
        "F01": ("beside 34 in a right triangle", third(90, 34)), "E01": ("exercise 1: from 55 and 80", third(55, 80)),
        "E02": ("exercise 2: outside, far angles 29 and 110", outside(29, 110)), "E03": ("exercise 3: 30, 30 and 120 together", F(180)),
        "E04": ("exercise 4: from 25 and 40", third(25, 40))},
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
    "tri-01": [
        *item("GT1F1", "from before: beside 96 on a line", 180 - 96, "180 - 96", "180 ENTER 96 -", ("A", "360 - 96", 360 - 96)),
        *item("GT1F2", "from before: alternate to 53", 53, "", "", ("A", "co-interior", 180 - 53)),
        *item("GT1T1", "twin of B01: from 48 and 77", third(48, 77), "180 - 48 - 77", "180 ENTER 48 - 77 -", ("A", "from 360", 360 - 48 - 77), ("B", "added", 48 + 77)),
        *item("GT1T2", "twin of C01: outside, far angles 38 and 94", outside(38, 94), "38 + 94", "38 ENTER 94 +", ("A", "the angle inside", third(38, 94))),
        *item("GT1T3", "twin of D01: x, 3x and 5x", share((1, 3, 5)), "180 / 9", "180 ENTER 9 /", ("A", "8x = 180", share((3, 5))), ("B", "9x = 360", share((1, 3, 5), 0, 360))),
        *item("GT1T4", "twin of F01: a right triangle with 52", third(90, 52), "90 - 52", "90 ENTER 52 -", ("A", "180 - 52", 180 - 52)),
        *item("GT1M1", "mixed review: x, x and x + 30", share((1, 1, 1), 30), "() 180 - 30 > / 3", "180 ENTER 30 - 3 /",
              ("A", "3x = 180", share((1, 1, 1))), ("B", "3x = 210", share((1, 1, 1), -30))),
        *item("GT1M2", "mixed review: co-interior to 109", 180 - 109, "180 - 109", "180 ENTER 109 -", ("A", "alternate", 109)),
        *item("GT1M3", "mixed review: outside 120, far angle 45", 120 - 45, "120 - 45", "120 ENTER 45 -", ("A", "added", 120 + 45), ("B", "beside the 120", 180 - 120)),
        *item("GT1M4", "mixed review: 30% of 180", F(30, 100) * 180, "0.3 * 180", "0.3 ENTER 180 *", ("A", "0.03 x 180", F(3, 100) * 180)),
        *item("GT1M5", "mixed review: from 17 and 101", third(17, 101), "180 - 17 - 101", "180 ENTER 17 - 101 -", ("A", "added", 17 + 101))],
}
run("geometry unit 2", EXAMPLES, ITEMS)
