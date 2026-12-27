"""geometry-unit-8.py: the values of move-01, worked out here from fractions and square roots, never from the keys. Every wrong
answer comes from what the slip does. unit_vectors.py writes the vectors (run it from the repository's root; `--check` compares and writes nothing)."""
import os
import sys
from fractions import Fraction as F
from math import isqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_vectors import run  # noqa: E402

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lessons")


def root(n):
    """The square root of a whole number that has a whole one."""
    assert isqrt(n) ** 2 == n
    return F(isqrt(n))


def typed(v):
    v = F(v)
    return f"{float(abs(v)):.10g}" + (" CHS" if v < 0 else "")


def item(iid, what, value, alg, rpn, *slips):
    """An item's rows: the answer typed, its working (none if alg is ""), and each slip (letter, what, value), typed as the learner would."""
    v = F(value)
    rows = [(iid, what + ", typed", typed(v), typed(v), v)] + ([(iid + "W", "its working", alg, rpn, v)] if alg else [])
    return rows + [(iid + n, "slip: " + w, typed(x), typed(x), F(x)) for n, w, x in slips]


middle = lambda p, q: (F(p[0] + q[0], 2), F(p[1] + q[1], 2))
step = lambda p, q: (q[0] - p[0], q[1] - p[1])
corner = lambda a, b, c: (a[0] + c[0] - b[0], a[1] + c[1] - b[1])

# move-01: the middle by steps and by halves; the parallelogram and its diagonals; the four middles, for this figure and 500 others; the exercises.
assert middle((2, 1), (8, 5)) == (5, 3) and step((2, 1), (5, 3)) == step((5, 3), (8, 5)) == (3, 2) and middle((120, 340), (480, 90)) == (300, 215)
assert F(15, 10) + 5 == 8 - F(15, 10) == F(65, 10) and (-4 + F(9, 3), 1 + F(6, 3)) == (-1, 3)
A, B, C = (1, 1), (6, 2), (8, 6)
D = corner(A, B, C)
assert D == (3, 5) and step(A, D) == step(B, C) == (2, 4) and middle(A, C) == middle(B, D) == (F(9, 2), F(7, 2))
for n in range(500):
    q = [((n * 7 + 3 * i) % 11, (n * 5 + i * i) % 11) for i in range(4)]
    m = [middle(q[i], q[(i + 1) % 4]) for i in range(4)]
    assert step(m[0], m[1]) == step(m[3], m[2]) == tuple(F(d, 2) for d in step(q[0], q[2]))
assert middle((1, -2), (7, 8)) == (4, 3) and middle((0, 0), (2, 6)) == (1, 3) and middle((8, 0), (2, 6)) == (5, 3)
assert middle((-2, 1), (6, 9)) == middle((4, 3), (0, 7)) == (2, 5) and step((-2, 1), (4, 3)) == step((0, 7), (6, 9)) == (6, 2)


EXAMPLES = {
    "move-01": {
        "A01": ("the lantern, across", F(300)), "A02": ("the lantern, up", F(215)), "B01": ("the middle of -5 and 8", F(3, 2)), "C01": ("a third of the way, across", F(-1)), "D01": ("the fourth corner, across", F(3))},
}

ITEMS = {
    "move-01": [
        *item("MV1F1", "from before: 6 and 8", root(100), "SQRT 6 * 6 + 8 * 8", "6 ENTER 6 * 8 ENTER 8 * + SQRT", ("A", "6 + 8", 14), ("B", "no root", 100)),
        *item("MV1F2", "from before: 6 to 0, and 3 more", 9, "6 + 3", "6 ENTER 3 +", ("A", "3 for -3", 3)),
        *item("MV1T1", "twin of A02: half of 14", 7, "() 3 + 11 > / 2", "3 ENTER 11 + 2 /", ("A", "half of 8", 4), ("B", "not halved", 14)),
        *item("MV1T2", "twin of B01: half of -6", -3, "() 9 CHS + 3 > / 2", "9 CHS ENTER 3 + 2 /", ("A", "half of 12", 6), ("B", "not halved", -6)),
        *item("MV1T3", "twin of C01: 2 and a quarter of 12", 5, "2 + 12 / 4", "2 ENTER 12 ENTER 4 / +", ("A", "the step", 3), ("B", "14 - 3", 11)),
        *item("MV1T4", "twin of D01: 2 + 11 - 9", 4, "2 + 11 - 9", "2 ENTER 11 + 9 -", ("A", "B to C", 2), ("B", "11 + 7", 18)),
        *item("MV1M1", "mixed review: 27 by 4", 108, "4 * 3 * 3 * 3", "4 ENTER 3 * 3 * 3 *", ("A", "once", 12), ("B", "twice", 36)),
        *item("MV1M2", "mixed review: 36 by 5", 180, "6 * 6 * 5", "6 ENTER 6 * 5 *", ("A", "6 * 5", 30), ("B", "the side", 60)),
        *item("MV1M3", "mixed review: half of 14 by 9", 63, "14 * 9 / 2", "14 ENTER 9 * 2 /", ("A", "not halved", 126)),
        *item("MV1M4", "mixed review: 8x - 5 = 4x + 43", F(43 + 5, 8 - 4), "() 43 + 5 > / 4", "43 ENTER 5 + 4 /", ("A", "4x = 38", F(38, 4)))],
}
run("geometry unit 8", EXAMPLES, ITEMS)
