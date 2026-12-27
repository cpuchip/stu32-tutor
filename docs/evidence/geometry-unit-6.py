"""geometry-unit-6.py: the values of sim-01 to sim-03, worked out here from fractions and square roots, never from the keys. Every wrong answer comes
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
assert F(300, 200) == F(3, 2) and 25000 / 100 * 4 == 1000 and F(13, 10) != F(18, 15) and F(1, 2) / F(25, 2) == F(4, 100) and 100 * 1000 == 100000


# sim-02: the parallel cut from coordinates, for any triangle: equal ratios, two equal areas, and the whole sides; the tower, the river, the thumb.
def area(a, b, c):
    return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / 2


for B, C in (((F(5), F(8)), (F(15), F(0))), ((F(-3), F(7)), (F(4), F(1)))):
    for t in (F(3, 8), F(2, 5), F(5, 12), F(9, 10)):
        A, D, E = (F(0), F(0)), (B[0] * t, B[1] * t), (C[0] * t, C[1] * t)
        assert area(D, B, E) == area(D, E, C) and area(A, D, E) / area(D, B, E) == t / (1 - t) == area(A, D, E) / area(D, E, C)
        assert 1 / t == (1 - t) / t + 1
assert F(4, 6) == F(6, 9) == F(2, 3) and F(15, 10) * 1 == F(3, 2) and F(3, 2) / 2 == F(3, 4) and F(3, 2) + 46 == F(95, 2) and F(60, 2) == 30


# sim-03: the rows of copies; an area under any scale factor; the map's square centimetre; the sheet whose half has its own shape; letter paper; the folds.
for k in range(1, 6):
    assert sum(2 * row - 1 for row in range(1, k + 1)) == k * k
for k in (F(5, 2), F(1, 4), F(3)):
    assert area((0, 0), (7 * k, 2 * k), (3 * k, 5 * k)) == k * k * area((0, 0), (7, 2), (3, 5))
assert F(50000, 100000) == F(1, 2) and 3 * 50000 / 10000 == 15 and F(40000, 100000) == F(4, 10) and 10000 / 100 == 100
x = 2 ** 0.5
assert abs(x / 1 - 1 / (x / 2)) < 1e-12 and round(210 * x) == 297 and f"{x:.4f} {29.7 / 21:.4f}" == "1.4142 1.4143"
assert f"{11 / 8.5:.2f} {8.5 / 5.5:.2f}" == "1.29 1.55" and F(1, 2) ** 4 == F(1, 4) ** 2


EXAMPLES = {
    "sim-01": {
        "A01": ("the wall: 4 times 15", F(60)), "B01": ("the model boat: 0.04 of 4", F(16, 100)), "C01": ("the path: 160,000 cm", F(16, 10)), "D01": ("the island: 300,000 cm over 25,000", F(12)),
        "E02": ("exercise 2: 2640 over 87", fix4(2640 / 87)), "E03": ("exercise 3: 1.5 times 5", F(15, 2)), "E04": ("exercise 3: 1.5 times 7", F(21, 2))},
    "sim-02": {
        "A01": ("EC: 7 over 5 of 4", F(28, 5)), "B01": ("the tower: three quarters of 48", F(36)), "C01": ("the water: 1.6 times 18", F(288, 10)),
        "E01": ("exercise 1: 0.4 of 20", F(8)), "E02": ("exercise 2: 0.64 of 20", F(128, 10)), "E03": ("exercise 3: 30 times 9", F(270))},
    "sim-03": {
        "A01": ("the flag: 6.25 times 0.6", F(375, 100)), "B01": ("the red patch: three quarters", F(3, 4)), "C01": ("the bed: 1.5 times 4", 4 * root(225) / 10),
        "D01": ("the sheet: 29.7 over 21", fix4(29.7 / 21)), "E02": ("exercise 2: 12 over 16", F(3, 4)), "E03": ("exercise 3: ten times the root of 2", fix4(10 * 2 ** 0.5))},
}
ITEMS = {
    "sim-01": [
        *item("SI1F1", "from before: 6 to 9 as 8 to x", F(9 * 8, 6), "9 * 8 / 6", "9 ENTER 8 * 6 /", ("A", "9 + 2", 11), ("B", "9 * 6 / 8", F(27, 4))),
        *item("SI1F2", "from before: 3 times 5", F(6, 2) * 5, "6 / 2 * 5", "6 ENTER 2 / 5 *", ("A", "5 + 4", 9), ("B", "6 * 5", 30)),
        *item("SI1T1", "twin of A01: 2.5 times 14", F(20, 8) * 14, "20 / 8 * 14", "20 ENTER 8 / 14 *", ("A", "14 + 12", 26), ("B", "8 / 20 * 14", F(8, 20) * 14)),
        *item("SI1T2", "twin of B01: 35 over 14, times 8", F(35, 14) * 8, "35 / 14 * 8", "35 ENTER 14 / 8 *", ("A", "35 - 6", 29), ("B", "in metres", F(2, 10))),
        *item("SI1T3", "twin of C01: 9 at 1 to 30,000", F(9 * 30000, 100000), "9 * 30000 / 100000", "9 ENTER 30000 * 100000 /", ("A", "metres", 2700), ("B", "centimetres", 270000)),
        *item("SI1T4", "twin of D01: 2 km at 1 to 40,000", F(2 * 100000, 40000), "2 * 100000 / 40000", "2 ENTER 100000 * 40000 /", ("A", "2 * 40000 / 100000", F(8, 10)), ("B", "2000 / 40000", F(5, 100))),
        *item("SI1M1", "mixed review: 41 and 9", root(1681 - 81), "SQRT 41 * 41 - 9 * 9", "41 ENTER 41 * 9 ENTER 9 * - SQRT", ("A", "41 - 9", 32), ("B", "no root", 1600)),
        *item("SI1M2", "mixed review: 45 of 360, of 104", F(45 * 104, 360), "45 / 360 * 104", "45 ENTER 360 / 104 *", ("A", "104 - 13", 91)),
        *item("SI1M3", "mixed review: top angle 46", F(180 - 46, 2), "() 180 - 46 > / 2", "180 ENTER 46 - 2 /", ("A", "not halved", 134), ("B", "the top angle", 46)),
        *item("SI1M4", "mixed review: 9x - 4 = 5x + 24", F(24 + 4, 9 - 5), "() 24 + 4 > / 4", "24 ENTER 4 + 4 /", ("A", "4x = 20", 5))],
    "sim-02": [
        *item("SI2F1", "from before: 2.5 times 6", F(10, 4) * 6, "10 / 4 * 6", "10 ENTER 4 / 6 *", ("A", "6 + 6", 12), ("B", "4 / 10 * 6", F(24, 10))),
        *item("SI2F2", "from before: half of 14 by 9", 63, "14 * 9 / 2", "14 ENTER 9 * 2 /", ("A", "not halved", 126)),
        *item("SI2T1", "twin of A01: 21 over 6 of 10", F(21, 6) * 10, "21 / 6 * 10", "21 ENTER 6 / 10 *", ("A", "10 + 15", 25), ("B", "10 + 35", 45)),
        *item("SI2T2", "twin of B01: 2 over 2.5 of 15", F(20, 25) * 15, "2 / 2.5 * 15", "2 ENTER 2.5 / 15 *", ("A", "15 - 0.5", F(29, 2)), ("B", "2.5 / 2 * 15", F(75, 4))),
        *item("SI2T3", "twin of C01: 1.5 times 16", F(21, 14) * 16, "21 / 14 * 16", "21 ENTER 14 / 16 *", ("A", "16 + 7", 23), ("B", "CD", 16)),
        *item("SI2M1", "mixed review: 5 at 1 to 60,000", F(5 * 60000, 100000), "5 * 60000 / 100000", "5 ENTER 60000 * 100000 /", ("A", "metres", 3000), ("B", "centimetres", 300000)),
        *item("SI2M2", "mixed review: half of 146", 73, "146 / 2", "146 ENTER 2 /", ("A", "doubled", 292), ("B", "the same", 146)),
        *item("SI2M3", "mixed review: 24 and 45", root(576 + 2025), "SQRT 24 * 24 + 45 * 45", "24 ENTER 24 * 45 ENTER 45 * + SQRT", ("A", "24 + 45", 69), ("B", "no root", 2601)),
        *item("SI2M4", "mixed review: squares and equilateral triangles", 2, "", "", ("A", "rectangles too", 3), ("B", "all", 4))],
    "sim-03": [
        *item("SI3F1", "from before: the root of 196", root(196), "SQRT 196", "196 ENTER SQRT", ("A", "halved", 98)),
        *item("SI3F2", "from before: half of 12 by 5", 30, "12 * 5 / 2", "12 ENTER 5 * 2 /", ("A", "not halved", 60)),
        *item("SI3T1", "twin of A01: 2.25 times 8", F(3, 2) ** 2 * 8, "8 * 1.5 * 1.5", "8 ENTER 1.5 * 1.5 *", ("A", "once", 12), ("B", "8 * 3", 24)),
        *item("SI3T2", "twin of B01: 50 of 0.4 by 0.4", 50 * F(4, 10) ** 2, "50 * 0.4 * 0.4", "50 ENTER 0.4 * 0.4 *", ("A", "once", 20), ("B", "50 * 4 * 4", 800)),
        *item("SI3T3", "twin of C01: the root of 6.25, times 6", F(5, 2) * 6, "6 * SQRT 75 / 12", "75 ENTER 12 / SQRT 6 *", ("A", "6.25 * 6", F(75, 2)), ("B", "3.125 * 6", F(75, 4))),
        *item("SI3T4", "twin of D01: a sixteenth of the area, four folds", 4, "", "", ("A", "2 folds", 2), ("B", "16 sheets", 16)),
        *item("SI3M1", "mixed review: 14 over 4 of 6", F(14, 4) * 6, "14 / 4 * 6", "14 ENTER 4 / 6 *", ("A", "6 + 10", 16), ("B", "6 + 21", 27)),
        *item("SI3M2", "mixed review: 8 km at 1 to 25,000", F(8 * 100000, 25000), "8 * 100000 / 25000", "8 ENTER 100000 * 25000 /", ("A", "8 * 25000 / 100000", 2), ("B", "8000 / 25000", F(32, 100))),
        *item("SI3M3", "mixed review: 9 and 15, 7 high", F((9 + 15) * 7, 2), "() 9 + 15 > * 7 / 2", "9 ENTER 15 + 7 * 2 /", ("A", "not halved", 168)),
        *item("SI3M4", "mixed review: 8x + 3 = 5x + 24", F(24 - 3, 8 - 5), "() 24 - 3 > / 3", "24 ENTER 3 - 3 /", ("A", "3x = 27", 9))],
}
run("geometry unit 6", EXAMPLES, ITEMS)
