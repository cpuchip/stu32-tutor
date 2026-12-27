"""geometry-unit-6.py: the values of sim-01, worked out here from fractions and square roots, never from the keys. Every wrong answer comes
from what the slip does. unit_vectors.py writes the vectors (run it from the repository's root; `--check` compares and writes nothing)."""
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


def fix4(x):
    """A number as the screen shows it at FIX 4."""
    return F(round(x * 10 ** 4), 10 ** 4)


def typed(v):
    v = F(v)
    return f"{float(abs(v)):.10g}" + (" CHS" if v < 0 else "")


def item(iid, what, value, alg, rpn, *slips):
    """An item's rows: the answer typed, its working (none if alg is ""), and each slip (letter, what, value), typed as the learner would."""
    v = F(value)
    rows = [(iid, what + ", typed", typed(v), typed(v), v)] + ([(iid + "W", "its working", alg, rpn, v)] if alg else [])
    return rows + [(iid + n, "slip: " + w, typed(x), typed(x), F(x)) for n, w, x in slips]


# sim-01: the diagonal grows with the sides, for every scale factor in the figure; adding keeps no shape but a square's; the frame.
for k in (F(1), F(3, 2), F(2), F(5, 2), F(3), F(4)):
    assert (3 * k) ** 2 + (4 * k) ** 2 == (5 * k) ** 2 and F(3 * k, 2 * k) == F(3, 2) and (F(3 + k, 2 + k) != F(3, 2))
assert F(13, 10) != F(18, 15) and F(1, 2) / F(25, 2) == F(4, 100) and 100 * 1000 == 100000


EXAMPLES = {
    "sim-01": {
        "A01": ("the wall: 4 times 15", F(60)), "B01": ("the model boat: 0.04 of 4", F(16, 100)), "C01": ("the path: 160,000 cm", F(16, 10)), "D01": ("the island: 300,000 cm over 25,000", F(12)),
        "E02": ("exercise 2: 2640 over 87", fix4(2640 / 87)), "E03": ("exercise 3: 1.5 times 5", F(15, 2)), "E04": ("exercise 3: 1.5 times 7", F(21, 2))},
}
ITEMS = {
    "sim-01": [
        *item("SI1F1", "from before: 6 to 9 as 8 to x", F(9 * 8, 6), "9 * 8 / 6", "9 ENTER 8 * 6 /", ("A", "9 + 2", 11), ("B", "9 * 6 / 8", F(27, 4))),
        *item("SI1F2", "from before: 3 times 5", F(6, 2) * 5, "6 / 2 * 5", "6 ENTER 2 / 5 *", ("A", "5 + 4", 9), ("B", "6 * 5", 30)),
        *item("SI1T1", "twin of A01: 2.5 times 14", F(20, 8) * 14, "20 / 8 * 14", "20 ENTER 8 / 14 *", ("A", "14 + 12", 26), ("B", "8 / 20 * 14", F(8, 20) * 14)),
        *item("SI1T2", "twin of B01: 35 over 14, times 8", F(35, 14) * 8, "35 / 14 * 8", "35 ENTER 14 / 8 *", ("A", "35 - 6", 29)),
        *item("SI1T3", "twin of C01: 9 at 1 to 30,000", F(9 * 30000, 100000), "9 * 30000 / 100000", "9 ENTER 30000 * 100000 /", ("A", "metres", 2700), ("B", "centimetres", 270000)),
        *item("SI1T4", "twin of D01: 2 km at 1 to 40,000", F(2 * 100000, 40000), "2 * 100000 / 40000", "2 ENTER 100000 * 40000 /", ("A", "2 * 40000 / 100000", F(8, 10))),
        *item("SI1M1", "mixed review: 41 and 9", root(1681 - 81), "SQRT 41 * 41 - 9 * 9", "41 ENTER 41 * 9 ENTER 9 * - SQRT", ("A", "41 - 9", 32), ("B", "no root", 1600)),
        *item("SI1M2", "mixed review: 45 of 360, of 104", F(45 * 104, 360), "45 / 360 * 104", "45 ENTER 360 / 104 *", ("A", "104 - 13", 91)),
        *item("SI1M3", "mixed review: top angle 46", F(180 - 46, 2), "() 180 - 46 > / 2", "180 ENTER 46 - 2 /", ("A", "not halved", 134), ("B", "the top angle", 46)),
        *item("SI1M4", "mixed review: 9x - 4 = 5x + 24", F(24 + 4, 9 - 5), "() 24 + 4 > / 4", "24 ENTER 4 + 4 /", ("A", "4x = 20", 5))],
}
run("geometry unit 6", EXAMPLES, ITEMS)
