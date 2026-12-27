"""geometry-unit-3.py: the values of pyth-01 and pyth-02, worked out here in exact numbers, never from the keys. A root that never ends is worked out from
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
assert F(13, 2) ** 2 - F(5, 2) ** 2 == 36 and fits(3, 4, 5) and fits(9, 40, 41) and fits(11, 60, 61) and not fits(12, 12, 17)
assert round(math.degrees(math.acos(F(144 + 144 - 289, 2 * 144))), 1) == 90.2 and 61 * 61 == 3721 and 17 * 17 == 289

EXAMPLES = {
    "pyth-01": {
        "A01": ("the squares of 5 and 12 together", F(25 + 144)), "A02": ("the number whose square is 169", root(169)), "A03": ("the same in one line", root(5 * 5 + 12 * 12)),
        "B01": ("the root of 13, by isqrt", root(2 * 2 + 3 * 3)), "E01": ("exercise 1: 9 and 12", root(81 + 144)), "E02": ("exercise 2: the root of 2, by isqrt", root(2)),
        "E03": ("exercise 3: 7 and 24", root(49 + 576))},
    "pyth-02": {
        "A01": ("the square on the wall's side", F(13, 2) ** 2 - F(5, 2) ** 2), "A02": ("its root", root(36)), "B01": ("9 and 40, squared, together", F(81 + 1600)), "B02": ("41 squared", F(1681)),
        "C01": ("12 and 12, squared, together", F(144 + 144)), "E01": ("exercise 1: 15 and 9", root(225 - 81)), "E02": ("exercise 2: 11 and 60", F(121 + 3600)), "E03": ("exercise 3: 6 and 8", root(36 + 64))},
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
        *item("PY1T2", "twin of B01: closest to the root of 4 + 25", nearest(4 + 25), "", "", ("A", "2 + 5", 2 + 5), ("B", "no root", 4 + 25)),
        *item("PY1M1", "mixed review: the square over 5 and 5", 25 + 25, "5 * 5 + 5 * 5", "5 ENTER 5 * 5 ENTER 5 * +", ("A", "10 squared", (5 + 5) ** 2)),
        *item("PY1M2", "mixed review: base angles under 90", F(180 - 90, 2), "() 180 - 90 > / 2", "180 ENTER 90 - 2 /", ("A", "not halved", 180 - 90)),
        *item("PY1M3", "mixed review: up to (6, 2)", 2, "", "", ("A", "the first number", 6)),
        *item("PY1M4", "mixed review: from 33 and 57", 180 - 33 - 57, "180 - 33 - 57", "180 ENTER 33 - 57 -", ("A", "from 360", 360 - 33 - 57))],
    "pyth-02": [
        *item("PY2F1", "from before: 15 and 20", root(225 + 400), "SQRT 15 * 15 + 20 * 20", "15 ENTER 15 * 20 ENTER 20 * + SQRT", ("A", "15 + 20", 15 + 20), ("B", "no root", 225 + 400)),
        *item("PY2F2", "from before: sides 4, 5 and 10", 1 if 4 + 5 > 10 else 0, "", "", ("A", "one", 1)),
        *item("PY2T1", "twin of A02: 17 and 8", root(289 - 64), "SQRT 17 * 17 - 8 * 8", "17 ENTER 17 * 8 ENTER 8 * - SQRT", ("A", "17 - 8", 17 - 8), ("B", "no root", 289 - 64), ("C", "the root of 289 + 64, as shown", read_off(289 + 64))),
        *item("PY2T2", "twin of B02: how many of the three", sum(fits(*t) for t in ((8, 15, 17), (7, 8, 11), (12, 16, 20))), "", "", ("A", "all three", 3), ("B", "one", 1)),
        *item("PY2M1", "mixed review: 13 and 12", root(169 - 144), "SQRT 13 * 13 - 12 * 12", "13 ENTER 13 * 12 ENTER 12 * - SQRT", ("A", "13 - 12", 13 - 12), ("B", "no root", 169 - 144)),
        *item("PY2M2", "mixed review: 81 against 25 + 49", 81 - 25 - 49, "9 * 9 - 5 * 5 - 7 * 7", "9 ENTER 9 * 5 ENTER 5 * - 7 ENTER 7 * -", ("A", "5 + 7 - 9", 5 + 7 - 9)),
        *item("PY2M3", "mixed review: over 74 and 74", 180 - 74 - 74, "180 - 74 - 74", "180 ENTER 74 - 74 -", ("A", "one taken away", 180 - 74)),
        *item("PY2M4", "mixed review: outside, far angles 41 and 73", 41 + 73, "41 + 73", "41 ENTER 73 +", ("A", "the angle inside", 66), ("B", "73 + 66", 73 + 66))],
}
run("geometry unit 3", EXAMPLES, ITEMS)
