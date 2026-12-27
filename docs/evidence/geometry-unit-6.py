"""geometry-unit-6.py: the values of sim-01 to sim-04, worked out here from fractions and square roots, never from the keys. Every wrong answer comes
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
assert f"{11 / 8.5:.2f} {8.5 / 5.5:.2f}" == "1.29 1.55" and F(1, 2) ** 6 == F(1, 8) ** 2
# The ruler test in millimetres: the half turned by a quarter has its corner on the diagonal of A4 (within a millimetre), and far off it on letter paper.
assert abs(297 / 2 / 210 * 297 - 210) < 0.1 and 11 * (11 / 2) / 8.5 < 8.5 - 1.3

# sim-04: three similar triangles from their sides; both products; Pythagoras from them; exercise 1 by the area as well.
for p, q in ((9, 16), (1, 7), (F(36, 10), F(64, 10)), (4, 9), (18, 32), (5, 45), (4, 25)):
    hh, aa, bb, c = p * q, p * p + p * q, q * q + p * q, p + q
    assert F(aa) == c * p and F(bb) == c * q and aa + bb == c * c and F(hh, 1) / (p * p) == F(q * q, 1) / hh == F(bb, 1) / aa
assert F(4, 3) * 9 == 12 and F(4, 3) * 12 == 16 and 25 + 144 == 169 and 5 * 12 == 13 * F(60, 13) and 1 * 12 == 2 * 6 == 3 * 4 == 12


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
    "sim-04": {
        "A01": ("the hall: 9 and 16", root(144)), "B01": ("the slope: 25 and 9", root(225)), "C01": ("the root of 7", fix4(7 ** 0.5)), "E01": ("exercise 1: 60 over 13", fix4(60 / 13))},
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
        *item("SI3T4", "twin of D01: a sixty-fourth of the area, six folds", 6, "", "", ("A", "3 folds", 3), ("B", "64 sheets", 64), ("C", "8 folds", 8)),
        *item("SI3M1", "mixed review: 14 over 4 of 6", F(14, 4) * 6, "14 / 4 * 6", "14 ENTER 4 / 6 *", ("A", "6 + 10", 16), ("B", "6 + 21", 27)),
        *item("SI3M2", "mixed review: 8 km at 1 to 25,000", F(8 * 100000, 25000), "8 * 100000 / 25000", "8 ENTER 100000 * 25000 /", ("A", "8 * 25000 / 100000", 2), ("B", "8000 / 25000", F(32, 100))),
        *item("SI3M3", "mixed review: 9 and 15, 7 high", F((9 + 15) * 7, 2), "() 9 + 15 > * 7 / 2", "9 ENTER 15 + 7 * 2 /", ("A", "not halved", 168)),
        *item("SI3M4", "mixed review: 8x + 3 = 5x + 24", F(24 - 3, 8 - 5), "() 24 - 3 > / 3", "24 ENTER 3 - 3 /", ("A", "3x = 27", 9))],
    "sim-04": [
        *item("SI4F1", "from before: 4 to 10 as 10 to x", F(100, 4), "10 / 4 * 10", "10 ENTER 4 / 10 *", ("A", "10 + 6", 16)),
        *item("SI4F2", "from before: 90 less 34", 90 - 34, "180 - 90 - 34", "180 ENTER 90 - 34 -", ("A", "180 - 34", 146)),
        *item("SI4T1", "twin of A01: 5 and 45", root(225), "SQRT 5 * 45", "5 ENTER 45 * SQRT", ("A", "no root", 225), ("B", "halfway", 25)),
        *item("SI4T2", "twin of B01: 50 and 18", root(900), "SQRT 50 * 18", "50 ENTER 18 * SQRT", ("A", "no root", 900), ("B", "the height: 18 and 32", root(18 * 32))),
        *item("SI4T3", "twin of C01: 4 and 25", root(100), "SQRT 4 * 25", "4 ENTER 25 * SQRT", ("A", "no root", 100), ("B", "the radius", F(29, 2))),
        *item("SI4M1", "mixed review: 6.25 times 12", F(5, 2) ** 2 * 12, "12 * 2.5 * 2.5", "12 ENTER 2.5 * 2.5 *", ("A", "once", 30)),
        *item("SI4M2", "mixed review: 75 of 0.2 by 0.2", 75 * F(2, 10) ** 2, "75 * 0.2 * 0.2", "75 ENTER 0.2 * 0.2 *", ("A", "once", 15)),
        *item("SI4M3", "mixed review: 101 and 20", root(10201 - 400), "SQRT 101 * 101 - 20 * 20", "101 ENTER 101 * 20 ENTER 20 * - SQRT", ("A", "101 - 20", 81), ("B", "no root", 9801)),
        *item("SI4M4", "mixed review: 11x - 7 = 4x + 56", F(56 + 7, 11 - 4), "() 56 + 7 > / 7", "56 ENTER 7 + 7 /", ("A", "7x = 49", 7)),
        *item("CPG6A", "checkpoint: 2.5 times 18", F(30, 12) * 18, "30 / 12 * 18", "30 ENTER 12 / 18 *", ("1", "18 + 18", 36), ("2", "30 * 12 / 18", 20)),
        *item("CPG6B", "checkpoint: 7 at 1 to 20,000, in metres", F(7 * 20000, 100), "7 * 20000 / 100", "7 ENTER 20000 * 100 /", ("1", "centimetres", 140000), ("2", "over 10", 14000), ("3", "kilometres", F(14, 10))),
        *item("CPG6C", "checkpoint: 1.5 times 11", F(9, 6) * 11, "9 / 6 * 11", "9 ENTER 6 / 11 *", ("1", "11 + 3", 14), ("2", "1.5 * 8", 12)),
        *item("CPG6D", "checkpoint: three quarters of 14", F(12, 16) * 14, "1.2 / 1.6 * 14", "1.2 ENTER 1.6 / 14 *", ("1", "14 - 0.4", F(136, 10))),
        *item("CPG6E", "checkpoint: 1.5 times 5", F(6, 4) * 5, "6 / 4 * 5", "6 ENTER 4 / 5 *", ("1", "5 + 2", 7), ("2", "5 + 7.5", F(25, 2))),
        *item("CPG6F", "checkpoint: 9 times 7", 63, "7 * 3 * 3", "7 ENTER 3 * 3 *", ("1", "once", 21)),
        *item("CPG6G", "checkpoint: the root of 16", root(16), "SQRT 16", "16 ENTER SQRT", ("1", "the same", 16), ("2", "halved", 8)),
        *item("CPG6H", "checkpoint: 4 and 9", root(36), "SQRT 4 * 9", "4 ENTER 9 * SQRT", ("1", "no root", 36), ("2", "halfway", F(13, 2)))],
}
run("geometry unit 6", EXAMPLES, ITEMS)
