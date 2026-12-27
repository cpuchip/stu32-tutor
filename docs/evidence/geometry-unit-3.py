"""geometry-unit-3.py: the values of pyth-01, pyth-02 and pyth-03, worked out here in exact numbers, never from the keys. A root that never ends is worked out from
whole numbers: isqrt gives its digits. Every wrong answer comes from what the slip does. unit_vectors.py writes the vectors (run it
from the repository's root; `--check` compares and writes nothing)."""
import math
import os
import sys
from fractions import Fraction as F
from math import isqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_vectors import run  # noqa: E402


def root(n):
    """The square root of a whole number: exact if it has one, else to 34 digits, rounded half up at the last (n under 100)."""
    if isqrt(n) ** 2 == n:
        return F(isqrt(n))
    assert n < 100
    return F((isqrt(4 * n * 10 ** 66) + 1) // 2, 10 ** 33)


def nearest(n):
    """The whole number closest to the square root of n."""
    k = isqrt(n)
    return F(k + 1 if 4 * n > (2 * k + 1) ** 2 else k)


# The reason: a square of side a + b less four triangles leaves a² + b², for every a and b tried; and the prose's other numbers.
assert all((a + b) ** 2 - 4 * F(a * b, 2) == a * a + b * b for a in range(1, 30) for b in range(1, 30))
assert (2 + 3) ** 2 == 25 and 2 * 2 + 3 * 3 == 13 and 7 + 24 - 25 == 6


def read_off(n):
    """A root as the screen shows it at FIX 4, which is what a learner types: a slip has to be a number that can be typed whole."""
    v = F(round(math.sqrt(n) * 10 ** 4), 10 ** 4)
    assert (2 * v * 10 ** 4 - 1) ** 2 < 4 * n * 10 ** 8 < (2 * v * 10 ** 4 + 1) ** 2
    return v


def fits(p, q, r):
    """Whether the squares fit, the longest side alone."""
    p, q, r = sorted((p, q, r))
    return p * p + q * q == r * r


# pyth-02: the ladder; the triangles named in the prose and the exercises; the one that only looks right.
assert F(25, 4) ** 2 - F(7, 4) ** 2 == 36 and 73 < math.degrees(math.atan(6 / 1.75)) < 75 and fits(3, 4, 5) and fits(9, 40, 41) and fits(11, 60, 61) and not fits(12, 12, 17)
assert round(math.degrees(math.acos(F(144 + 144 - 289, 2 * 144))), 1) == 90.2 and 61 * 61 == 3721 and 17 * 17 == 289

# Whoever puts the last side named alone, and not the longest, finds one of pyth-02's three and none of the checkpoint's.
last_alone = lambda p, q, r: p * p + q * q == r * r
assert sum(last_alone(*t) for t in ((8, 15, 17), (11, 7, 8), (20, 12, 16))) == 1 and not any(last_alone(*t) for t in ((6, 7, 9), (29, 20, 21), (10, 10, 14)))


def way(p, q):
    """The straight way between two points."""
    return root((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)


def along(p, q):
    """The way across and up."""
    return F(abs(q[0] - p[0]) + abs(q[1] - p[1]))


# pyth-03: the prose's points, both ways round; and the two that are equally far.
assert way((2, 1), (6, 4)) == 5 and way((-3, 5), (2, -7)) == way((2, -7), (-3, 5)) == 13 and way((0, 0), (7, 1)) == way((0, 0), (5, 5)) and 36 < 40 < 49
assert way((-2, -3), (1, 1)) == 5 and way((1, 1), (16, 21)) == 25 and -7 - 5 == -12 and 5 - -7 == 12 and -3 - 2 == -5

EXAMPLES = {
    "pyth-01": {
        "A01": ("the squares of 5 and 12 together", F(25 + 144)), "A02": ("the number whose square is 169", root(169)), "A03": ("the same in one line", root(5 * 5 + 12 * 12)),
        "B01": ("the root of 13, by isqrt", root(2 * 2 + 3 * 3)), "E01": ("exercise 1: 9 and 12", root(81 + 144)), "E02": ("exercise 2: the root of 2, by isqrt", root(2)),
        "E03": ("exercise 3: 7 and 24", root(49 + 576))},
    "pyth-02": {
        "A01": ("the square on the wall's side", F(25, 4) ** 2 - F(7, 4) ** 2), "A02": ("its root", root(36)), "B01": ("9 and 40, squared, together", F(81 + 1600)), "B02": ("41 squared", F(1681)),
        "C01": ("12 and 12, squared, together", F(144 + 144)), "E01": ("exercise 1: 15 and 9", root(225 - 81)), "E02": ("exercise 2: 11 and 60", F(121 + 3600)), "E03": ("exercise 3: 60 and 80", root(3600 + 6400))},
    "pyth-03": {
        "A01": ("from (2, 1) to (6, 4)", way((2, 1), (6, 4))), "B01": ("from (-3, 5) to (2, -7)", way((-3, 5), (2, -7))), "C01": ("from (1, 2) to (7, 4), by isqrt", way((1, 2), (7, 4))),
        "E01": ("exercise 1: 15 and 20", way((1, 1), (16, 21))), "E02": ("exercise 2: 3 and 4", way((-2, -3), (1, 1))), "E03": ("exercise 3: the square to (7, 1)", F(49 + 1))},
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
    "pyth-01": [
        *item("PY1F1", "from before: 4 squared and 7 squared", 16 + 49, "4 * 4 + 7 * 7", "4 ENTER 4 * 7 ENTER 7 * +", ("A", "11 squared", (4 + 7) ** 2)),
        *item("PY1F2", "from before: beside 90 and 37", 180 - 90 - 37, "180 - 90 - 37", "180 ENTER 90 - 37 -", ("A", "180 - 37", 180 - 37)),
        *item("PY1T1", "twin of A02: 6 and 8", root(36 + 64), "SQRT 6 * 6 + 8 * 8", "6 ENTER 6 * 8 ENTER 8 * + SQRT", ("A", "6 + 8", 6 + 8), ("B", "no root", 36 + 64)),
        *item("PY1T2", "twin of B01: closest to the root of 25 + 49", nearest(25 + 49), "", "", ("A", "5 + 7", 5 + 7), ("B", "no root", 25 + 49)),
        *item("PY1M1", "mixed review: the square over 5 and 5", 25 + 25, "5 * 5 + 5 * 5", "5 ENTER 5 * 5 ENTER 5 * +", ("A", "10 squared", (5 + 5) ** 2)),
        *item("PY1M2", "mixed review: base angles under 68", F(180 - 68, 2), "() 180 - 68 > / 2", "180 ENTER 68 - 2 /", ("A", "not halved", 180 - 68)),
        *item("PY1M3", "mixed review: up to (6, 2)", 2, "", "", ("A", "the first number", 6)),
        *item("PY1M4", "mixed review: from 33 and 52", 180 - 33 - 52, "180 - 33 - 52", "180 ENTER 33 - 52 -", ("A", "from 360", 360 - 33 - 52))],
    "pyth-02": [
        *item("PY2F1", "from before: 15 and 20", root(225 + 400), "SQRT 15 * 15 + 20 * 20", "15 ENTER 15 * 20 ENTER 20 * + SQRT", ("A", "15 + 20", 15 + 20), ("B", "no root", 225 + 400)),
        *item("PY2F2", "from before: sides 4, 5 and 10", 1 if 4 + 5 > 10 else 0, "", "", ("A", "one", 1)),
        *item("PY2T1", "twin of A02: 37 and 12", root(1369 - 144), "SQRT 37 * 37 - 12 * 12", "37 ENTER 37 * 12 ENTER 12 * - SQRT", ("A", "37 - 12", 37 - 12), ("B", "no root", 1369 - 144), ("C", "the root of 1369 + 144, as shown", read_off(1369 + 144))),
        *item("PY2T2", "twin of B02: how many of the three", sum(fits(*t) for t in ((8, 15, 17), (11, 7, 8), (20, 12, 16))), "", "", ("A", "all three", 3), ("B", "one", 1)),
        *item("PY2M1", "mixed review: 13 and 12", root(169 - 144), "SQRT 13 * 13 - 12 * 12", "13 ENTER 13 * 12 ENTER 12 * - SQRT", ("A", "13 - 12", 13 - 12), ("B", "no root", 169 - 144)),
        *item("PY2M2", "mixed review: 81 against 25 + 36", 81 - 25 - 36, "9 * 9 - 5 * 5 - 6 * 6", "9 ENTER 9 * 5 ENTER 5 * - 6 ENTER 6 * -", ("A", "5 + 6 - 9", 5 + 6 - 9)),
        *item("PY2M3", "mixed review: over 74 and 74", 180 - 74 - 74, "180 - 74 - 74", "180 ENTER 74 - 74 -", ("A", "one taken away", 180 - 74)),
        *item("PY2M4", "mixed review: outside, far angles 41 and 73", 41 + 73, "41 + 73", "41 ENTER 73 +", ("A", "the angle inside", 66), ("B", "73 + 66", 73 + 66))],
    "pyth-03": [
        *item("PY3F1", "from before: 20 and 12", root(400 - 144), "SQRT 20 * 20 - 12 * 12", "20 ENTER 20 * 12 ENTER 12 * - SQRT", ("A", "20 - 12", 20 - 12), ("B", "no root", 400 - 144)),
        *item("PY3F2", "from before: -3 to 5", 5 + 3, "5 + 3", "5 ENTER 3 +", ("A", "5 - 3", 5 - 3)),
        *item("PY3T1", "twin of A01: (2, 3) to (14, 19)", way((2, 3), (14, 19)), "SQRT 12 * 12 + 16 * 16", "12 ENTER 12 * 16 ENTER 16 * + SQRT", ("A", "12 + 16", along((2, 3), (14, 19))), ("B", "no root", 144 + 256)),
        *item("PY3T2", "twin of B01: (-2, 8) to (8, -16)", way((-2, 8), (8, -16)), "SQRT 10 * 10 + 24 * 24", "10 ENTER 10 * 24 ENTER 24 * + SQRT", ("A", "10 + 24", along((-2, 8), (8, -16))), ("B", "the minus signs lost: 6 and 8", way((2, 8), (8, 16)))),
        *item("PY3T3", "twin of C01: below the root of 130", isqrt(49 + 81), "", "", ("A", "7 + 9", 7 + 9), ("B", "the larger one", isqrt(130) + 1)),
        *item("PY3M1", "mixed review: 50 and 14", root(2500 - 196), "SQRT 50 * 50 - 14 * 14", "50 ENTER 50 * 14 ENTER 14 * - SQRT", ("A", "50 - 14", 50 - 14), ("B", "no root", 2500 - 196)),
        *item("PY3M2", "mixed review: base angles under 82", F(180 - 82, 2), "() 180 - 82 > / 2", "180 ENTER 82 - 2 /", ("A", "not halved", 180 - 82), ("B", "180 - 82/2", 180 - F(82, 2))),
        *item("PY3M3", "mixed review: x, 2x and 7x", F(180, 1 + 2 + 7), "180 / 10", "180 ENTER 10 /", ("A", "9x = 180", F(180, 9))),
        *item("PY3M4", "mixed review: 4x - 5 = 2x + 9", F(9 + 5, 4 - 2), "() 9 + 5 > / 2", "9 ENTER 5 + 2 /", ("A", "2x = 4", F(9 - 5, 2))),
        *item("CPG3A", "checkpoint: 8 and 15", root(64 + 225), "SQRT 8 * 8 + 15 * 15", "8 ENTER 8 * 15 ENTER 15 * + SQRT", ("1", "8 + 15", 8 + 15), ("2", "no root", 64 + 225)),
        *item("CPG3B", "checkpoint: 25 and 7", root(625 - 49), "SQRT 25 * 25 - 7 * 7", "25 ENTER 25 * 7 ENTER 7 * - SQRT", ("1", "25 - 7", 25 - 7), ("2", "no root", 625 - 49), ("3", "the root of 625 + 49, as shown", read_off(625 + 49))),
        *item("CPG3C", "checkpoint: squares of 20 and 16", 20 + 16, "20 + 16", "20 ENTER 16 +", ("1", "its root", root(36))),
        *item("CPG3D", "checkpoint: how many of the three", sum(fits(*t) for t in ((6, 7, 9), (29, 20, 21), (10, 10, 14))), "", "", ("1", "two", 2), ("2", "none", 0)),
        *item("CPG3E", "checkpoint: (1, 2) to (9, 8)", way((1, 2), (9, 8)), "SQRT 8 * 8 + 6 * 6", "8 ENTER 8 * 6 ENTER 6 * + SQRT", ("1", "8 + 6", along((1, 2), (9, 8))), ("2", "no root", 64 + 36)),
        *item("CPG3F", "checkpoint: (-4, 3) to (5, -9)", way((-4, 3), (5, -9)), "SQRT 9 * 9 + 12 * 12", "9 ENTER 9 * 12 ENTER 12 * + SQRT", ("1", "1 across and 6 down, as shown", read_off(1 + 36)), ("2", "9 + 12", along((-4, 3), (5, -9)))),
        *item("CPG3G", "checkpoint: below the root of 145", isqrt(64 + 81), "", "", ("1", "the larger one", isqrt(145) + 1), ("2", "8 + 9", 8 + 9))],
}
run("geometry unit 3", EXAMPLES, ITEMS)
