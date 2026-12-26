"""pre-algebra-unit-8.py: the values of order-01, dist-01, inv-01 and root-01, worked out here in exact numbers by the hand method each
lesson teaches, never from the keys. A square root that never ends is worked out from whole numbers: isqrt gives its digits.
unit_vectors.py writes the vectors (run it from the repository's root; `--check` compares and writes nothing)."""
import os
import sys
from fractions import Fraction as F
from math import isqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_vectors import run  # noqa: E402


def root(n):
    """The square root of n to 34 digits, rounded half up at the last (n under 100, not a square): from the whole number isqrt."""
    twice = isqrt(4 * n * 10 ** 66)       # twice the root in units of the 33rd place, cut off
    return F((twice + 1) // 2, 10 ** 33)


EXAMPLES = {
    "order-01": {
        "A01": ("38 and 62 first: 100 + 75", F(175)), "A02": ("the same in the order given", F(175)), "B01": ("25 x 4 is 100, times 17", F(1700)),
        "C01": ("7 - 12: five below zero", F(-5)), "D01": ("12 - 7 - 2 from left to right", F(5 - 2)), "D02": ("12 - (7 - 2)", F(12 - 5)),
        "D03": ("24 / 6 / 2 from left to right", F(4, 2)), "F01": ("15 - 9 + 6: 21 - 9", F(21 - 9)), "E01": ("exercise 1: 100 + 68", F(168)),
        "E02": ("exercise 2: 100 x 19", F(1900)), "E03": ("exercise 3: 25 - 5", F(20)), "E04": ("exercise 4: 20 - 11", F(9))},
    "dist-01": {
        "A01": ("6 x 98: 600 less 12", F(600 - 12)), "A02": ("part by part", F(600 - 12)), "A03": ("the 2 taken away once", F(600 - 2)), "B01": ("20 eights", F(8 * 20)),
        "C01": ("5 stored under X", F(5)), "C02": ("4(x + 3) at 5: 4 eights", F(4 * 8)), "C03": ("4x + 12 at 5", F(20 + 12)), "C04": ("4x + 3 at 5", F(20 + 3)),
        "D01": ("4 stored under X", F(4)), "D02": ("3x + 5x at 4: eight 4s", F(8 * 4)), "D03": ("3x + 5 at 4", F(12 + 5)), "E01": ("exercise 1: 900 - 9", F(891)),
        "E02": ("exercise 2: 12 x 50", F(600)), "E03": ("exercise 3: 5 nines", F(45)), "E04": ("exercise 4: 8 x 10 + 2", F(82))},
    "inv-01": {
        "A01": ("7 and its opposite", F(0)), "B01": ("the reciprocal of 8", F(1, 8)), "B02": ("times 8 again", F(1)), "C01": ("10 x 3/2", F(30, 2)),
        "D01": ("5 / 0: no number times 0 is 5", "DIVIDE BY 0"), "D02": ("0 / 5", F(0)), "E01": ("exercise 2: the reciprocal of 4", F(1, 4)),
        "E02": ("exercise 2: 2/5", F(4, 10)), "E03": ("exercise 3: 60 / 3", F(20))},
    "root-01": {
        "S01": ("15 fifteens", F(150 + 75)), "A01": ("3 x 3 is 9", F(3)), "B01": ("the root of 20, by isqrt", root(20)), "C01": ("the root of 2, by isqrt", root(2)),
        "C02": ("14142 x 14142 is 199996164", F(199996164, 10 ** 8)), "C03": ("the same, every digit", F(199996164, 10 ** 8)),
        "C04": ("four places again", F(199996164, 10 ** 8)), "E01": ("exercise 1: 12 twelves", F(120 + 24)), "E02": ("exercise 2: 9 x 9 is 81", F(9)),
        "E03": ("exercise 3: the root of 70, by isqrt", root(70))},
}


def item(iid, what, value, alg, rpn, *slips):
    """An item's rows: the answer typed, its working (none if alg is ""), and each slip (letter, what, ALG, RPN, value)."""
    v = F(value)
    typed = f"{float(abs(v)):.10g}" + (" CHS" if v < 0 else "")
    rows = [(iid, what + ", typed", typed, typed, v)] + ([(iid + "W", "its working", alg, rpn, v)] if alg else [])
    return rows + [(iid + n, "slip: " + w, a, r, F(x)) for n, w, a, r, x in slips]


ITEMS = {
    "order-01": [
        *item("OR1F1", "from before: 4 + (-9)", -5, "4 + 9 CHS", "4 ENTER 9 CHS +", ("A", "the sign lost", "9 - 4", "9 ENTER 4 -", 5)),
        *item("OR1F2", "from before: 2 + 3 x 4", 2 + 12, "2 + 3 * 4", "2 ENTER 3 ENTER 4 * +", ("A", "added first", "() 2 + 3 > * 4", "2 ENTER 3 + 4 *", 20)),
        *item("OR1T1", "twin of A02: 46 + 89 + 54", 100 + 89, "46 + 89 + 54", "46 ENTER 89 + 54 +",
              ("A", "a carry lost", "90 + 89", "90 ENTER 89 +", 179), ("B", "stopped at the pair", "46 + 54", "46 ENTER 54 +", 100)),
        *item("OR1T2", "twin of B01: 5 x 13 x 20", 100 * 13, "5 * 13 * 20", "5 ENTER 13 * 20 *",
              ("A", "a 0 lost", "10 * 13", "10 ENTER 13 *", 130), ("B", "the 13 added", "100 + 13", "100 ENTER 13 +", 113)),
        *item("OR1T3", "twin of D01: 30 - 12 - 6", 18 - 6, "30 - 12 - 6", "30 ENTER 12 - 6 -", ("A", "12 - 6 first", "30 - () 12 - 6 >", "30 ENTER 12 ENTER 6 - -", 24)),
        *item("OR1T4", "twin of F01: 23 - 8 + 7", 30 - 8, "23 - 8 + 7", "23 ENTER 8 - 7 +", ("A", "8 + 7 first", "23 - () 8 + 7 >", "23 ENTER 8 ENTER 7 + -", 8)),
        *item("OR1M1", "mixed review: 2 x 37 x 5", 370, "2 * 37 * 5", "2 ENTER 37 * 5 *", ("A", "the 37 added", "10 + 37", "10 ENTER 37 +", 47)),
        *item("OR1M2", "mixed review: -3 - (-10)", 7, "3 CHS - 10 CHS", "3 CHS ENTER 10 CHS -", ("A", "the wrong way", "3 CHS - 10", "3 CHS ENTER 10 -", -13)),
        *item("OR1M3", "mixed review: 48 / 8 / 2", 3, "48 / 8 / 2", "48 ENTER 8 / 2 /", ("A", "8 / 2 first", "48 / () 8 / 2 >", "48 ENTER 8 ENTER 2 / /", 12)),
        *item("OR1M4", "mixed review: 20 - 2 x 6", 8, "20 - 2 * 6", "20 ENTER 2 ENTER 6 * -", ("A", "20 - 2 first", "() 20 - 2 > * 6", "20 ENTER 2 - 6 *", 108))],
    "dist-01": [
        *item("DS1F1", "from before: 7 x 14", 70 + 28, "7 * 14", "7 ENTER 14 *", ("A", "only the 10 multiplied", "7 * 10 + 4", "7 ENTER 10 * 4 +", 74)),
        *item("DS1F2", "from before: 3n + 5 at 7", 26, "3 * 7 + 5", "3 ENTER 7 * 5 +", ("A", "added first", "3 * () 7 + 5 >", "3 ENTER 7 ENTER 5 + *", 36)),
        *item("DS1T1", "twin of A02: 4 x 97", 400 - 12, "4 * 97", "4 ENTER 97 *", ("A", "the 3 taken once", "4 * 100 - 3", "4 ENTER 100 * 3 -", 397)),
        *item("DS1T2", "twin of B01: 40 sevens", 280, "7 * 36 + 7 * 4", "7 ENTER 36 * 7 ENTER 4 * +", ("A", "40 fourteens", "14 * 40", "14 ENTER 40 *", 560)),
        *item("DS1T3", "twin of C03: 6(x + 2) = 6x + 12", 12, "6 * 2", "6 ENTER 2 *", ("A", "the 2 left", "2", "2", 2), ("B", "6 + 2", "6 + 2", "6 ENTER 2 +", 8)),
        *item("DS1T4", "twin of D02: 2x + 7x at 3", 9 * 3, "2 * 3 + 7 * 3", "2 ENTER 3 * 7 ENTER 3 * +",
              ("A", "2 x 7 x 3 x 3", "2 * 7 * 3 * 3", "2 ENTER 7 * 3 * 3 *", 126), ("B", "2x + 7", "2 * 3 + 7", "2 ENTER 3 * 7 +", 13)),
        *item("DS1M5", "mixed review: 6x + x", 7, "6 + 1", "6 ENTER 1 +", ("A", "the single x not counted", "6", "6", 6)),
        *item("DS1M1", "mixed review: 3 x 205", 615, "3 * 205", "3 ENTER 205 *", ("A", "only the 200", "3 * 200 + 5", "3 ENTER 200 * 5 +", 605)),
        *item("DS1M2", "mixed review: 62 + 19 + 38", 119, "62 + 19 + 38", "62 ENTER 19 + 38 +", ("A", "a carry lost", "90 + 19", "90 ENTER 19 +", 109)),
        *item("DS1M6", "mixed review: 12 as a percent of 48", 25, "12 / 48 * 100", "12 ENTER 48 / 100 *", ("A", "48 / 12", "48 / 12 * 100", "48 ENTER 12 / 100 *", 400)),
        *item("DS1M3", "mixed review: 4x + 9x at 2", 26, "4 * 2 + 9 * 2", "4 ENTER 2 * 9 ENTER 2 * +", ("A", "4x + 9", "4 * 2 + 9", "4 ENTER 2 * 9 +", 17)),
        *item("DS1M4", "mixed review: 5n - 4 = 26", 6, "() 26 + 4 > / 5", "26 ENTER 4 + 5 /", ("A", "took away 4", "() 26 - 4 > / 5", "26 ENTER 4 - 5 /", F(44, 10)))],
    "inv-01": [
        *item("IV1F1", "from before: n - 8 = 15", 23, "15 + 8", "15 ENTER 8 +", ("A", "took away 8", "15 - 8", "15 ENTER 8 -", 7)),
        *item("IV1F2", "from before: 2/3 x 3/5", F(4, 10), "2 * 3 / 15", "2 ENTER 3 * 15 /", ("A", "tops and bottoms added", "5 / 8", "5 ENTER 8 /", F(5, 8))),
        *item("IV1T1", "twin of A01: the opposite of -12", 12, "", "", ("A", "the same number", "12 CHS", "12 CHS", -12)),
        *item("IV1T2", "twin of B01: the reciprocal of 5", F(1, 5), "1 / 5", "1 ENTER 5 /", ("A", "the opposite", "5 CHS", "5 CHS", -5), ("B", "the same number", "5", "5", 5)),
        *item("IV1M3", "mixed review: 5/8 times what is 1", F(8, 5), "8 / 5", "8 ENTER 5 /",
              ("A", "the opposite", "0.625 CHS", "0.625 CHS", F(-5, 8)), ("B", "not turned over", "5 / 8", "5 ENTER 8 /", F(5, 8))),
        *item("IV1T4", "twin of C01: 3/4 n = 6", 8, "6 * 4 / 3", "6 ENTER 4 * 3 /", ("A", "times 3/4", "6 * 3 / 4", "6 ENTER 3 * 4 /", F(9, 2))),
        *item("IV1T5", "twin of D02: 0 / 8", 0, "0 / 8", "0 ENTER 8 /", ("A", "the 0 taken as changing nothing", "8", "8", 8)),
        *item("IV1M1", "mixed review: -9 and what make 0", 9, "", "", ("A", "the same number", "9 CHS", "9 CHS", -9)),
        *item("IV1M2", "mixed review: 7 x 103", 721, "7 * 103", "7 ENTER 103 *", ("A", "only the 100", "7 * 100 + 3", "7 ENTER 100 * 3 +", 703)),
        *item("IV1M5", "mixed review: 7.0349 to two places", F(703, 100), "", "", ("A", "rounded twice", "7.04", "7.04", F(704, 100))),
        *item("IV1M4", "mixed review: 2n + 7 = 31", 12, "() 31 - 7 > / 2", "31 ENTER 7 - 2 /", ("A", "added the 7", "() 31 + 7 > / 2", "31 ENTER 7 + 2 /", 19))],
    "root-01": [
        *item("RO1F1", "from before: 1.3 x 1.3", F(169, 100), "1.3 * 1.3", "1.3 ENTER 1.3 *", ("A", "169 tenths", "169 / 10", "169 ENTER 10 /", F(169, 10))),
        *item("RO1F2", "from before: -6 x (-6)", 36, "6 CHS * 6 CHS", "6 CHS ENTER 6 CHS *", ("A", "the sign kept", "36 CHS", "36 CHS", -36)),
        *item("RO1F3", "from before: the 2s in 24 = 2 x 2 x 2 x 3", 3, "", "", ("A", "4 x 6, the 4 left", "2", "2", 2)),
        *item("RO1T1", "twin of S01: 7 squared", 49, "7 * 7", "7 ENTER 7 *", ("A", "7 x 2", "7 * 2", "7 ENTER 2 *", 14)),
        *item("RO1T2", "twin of A01: the root of 36", 6, "SQRT 36", "36 SQRT", ("A", "halved", "36 / 2", "36 ENTER 2 /", 18)),
        *item("RO1T3", "twin of B01: the root of 30, 25 below and 36 above, 5.5 x 5.5 = 30.25", 5, "", "", ("A", "halved", "30 / 2", "30 ENTER 2 /", 15)),
        *item("RO1M5", "mixed review: how many irrational: the root of 5 alone", 1, "", "", ("A", "0.3333... too", "2", "2", 2), ("B", "and the root of 4", "3", "3", 3)),
        *item("RO1M1", "mixed review: 9 squared", 81, "9 * 9", "9 ENTER 9 *", ("A", "9 x 2", "9 * 2", "9 ENTER 2 *", 18)),
        *item("RO1M2", "mixed review: 0 / 6", 0, "0 / 6", "0 ENTER 6 /", ("A", "the 0 taken as changing nothing", "6", "6", 6)),
        *item("RO1M3", "mixed review: the root of 64", 8, "SQRT 64", "64 SQRT", ("A", "halved", "64 / 2", "64 ENTER 2 /", 32)),
        *item("RO1M4", "mixed review: 5 x 104", 520, "5 * 104", "5 ENTER 104 *", ("A", "only the 100", "5 * 100 + 4", "5 ENTER 100 * 4 +", 504)),
        *item("CPP8A", "checkpoint: 20 - 8 - 5", 7, "20 - 8 - 5", "20 ENTER 8 - 5 -", ("1", "8 - 5 first", "20 - () 8 - 5 >", "20 ENTER 8 ENTER 5 - -", 17)),
        *item("CPP8B", "checkpoint: 2/5 times what is 1", F(5, 2), "5 / 2", "5 ENTER 2 /",
              ("1", "the opposite", "0.4 CHS", "0.4 CHS", F(-2, 5)), ("2", "not turned over", "2 / 5", "2 ENTER 5 /", F(2, 5))),
        *item("CPP8C", "checkpoint: 5(x - 3) at 20", 85, "5 * () 20 - 3 >", "5 ENTER 20 ENTER 3 - *", ("1", "5x - 3", "5 * 20 - 3", "5 ENTER 20 * 3 -", 97)),
        *item("CPP8D", "checkpoint: the root of 50, 49 below and 64 above", 7, "", "", ("1", "halved", "50 / 2", "50 ENTER 2 /", 25))],
}
run("pre-algebra unit 8", EXAMPLES, ITEMS)
