"""pre-algebra-unit-10.py: the values of plane-01, plane-02 and plane-03, worked out here in exact numbers, never from the keys. A line is
its rule y = a x + b; every wrong answer comes from what the slip does. unit_vectors.py writes the vectors (run it from the
repository's root; `--check` compares and writes nothing)."""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_vectors import run  # noqa: E402


def at(a, b, x):
    """y = a x + b at x."""
    return F(a) * F(x) + F(b)


def meet(a, b, c, d):
    """The x where y = a x + b and y = c x + d meet, put back into both rules."""
    x = (F(d) - F(b)) / (F(a) - F(c))
    assert at(a, b, x) == at(c, d, x)
    return x


def apart(p, q):
    """How far apart two points on one grid line are."""
    assert (p[0] == q[0]) != (p[1] == q[1]), (p, q)
    return F(abs(p[0] - q[0]) + abs(p[1] - q[1]))


# The tables and the figures' numbers, as printed.
assert [at(2, 1, x) for x in range(-2, 3)] == [-3, -1, 1, 3, 5] and at(2, 1, F(1, 2)) == 2 and at(2, 1, 10) == 21 and at(2, 1, -4) == -7
assert [x * x for x in range(-3, 4)] == [9, 4, 1, 0, 1, 4, 9] and F(5, 2) ** 2 == F(25, 4) and F(4 + 9, 2) == F(13, 2)
assert [at(3, -4, x) for x in range(-1, 4)] == [-7, -4, -1, 2, 5] and at(3, -4, 7) == 17 and at(3, -4, -2) == -10
assert [at(-2, 10, x) for x in range(4)] == [10, 8, 6, 4] and [x * x - 1 for x in (-2, 0, 2)] == [3, -1, 3]
assert at(4, 6, 3) == 6 + 4 + 4 + 4 and meet(4, 6, 2, 14) == 4 and at(4, 6, 4) == 22 and meet(2, 1, 0, 6) == F(5, 2)
assert meet(-4, 60, 0, 0) == 15 and meet(-5, 45, 0, 0) == 9 and meet(3, 4, 1, 10) == 3 and at(3, 4, 3) == 13
assert all(at(2, 5, x) - at(2, 3, x) == 2 for x in range(-50, 51))

EXAMPLES = {
    "plane-01": {
        "A01": ("from (-4, 3) to (2, 3)", apart((-4, 3), (2, 3))), "A02": ("from (5, -3) to (5, 4)", apart((5, -3), (5, 4))),
        "E03": ("exercise 3: from (-7, -1) to (-2, -1)", apart((-7, -1), (-2, -1))), "E04": ("exercise 4: the side across", apart((-3, -2), (4, -2))),
        "E04B": ("exercise 4: the side up", apart((4, -2), (4, 3)))},
    "plane-02": {
        "A01": ("-2 stored under X", F(-2)), "A02": ("2x + 1 at -2", at(2, 1, -2)), "A03": ("2 stored under X", F(2)), "A04": ("2x + 1 at 2", at(2, 1, 2)),
        "B01": ("2x + 1 at 0.5", at(2, 1, F(1, 2))), "C01": ("2x + 1 at -4", at(2, 1, -4)), "D01": ("-3 stored under X", F(-3)), "D02": ("x times x at -3", F(9)),
        "D03": ("2.5 times 2.5", F(25, 4)), "E01": ("exercise 1: 3x - 4 at -1", at(3, -4, -1)), "E02": ("exercise 2: at 7", at(3, -4, 7)),
        "E02B": ("exercise 2: at -2", at(3, -4, -2)), "E03": ("exercise 3: 10 - 2x at 3", at(-2, 10, 3)), "E04": ("exercise 4: x times x - 1 at -2", F(4 - 1))},
    "plane-03": {
        "A01": ("4x + 6 at 3", at(4, 6, 3)), "B01": ("3x + 5 at 2", at(3, 5, 2)), "C01": ("60 - 4x at 15", at(-4, 60, 15)), "D01": ("4x + 6 at 4", at(4, 6, 4)),
        "D02": ("2x + 14 at 4", at(2, 14, 4)), "F01": ("2x + 1 at 2.5", at(2, 1, F(5, 2))), "E01": ("exercise 1: 6x + 2 at 4", at(6, 2, 4)),
        "E02": ("exercise 2: 4x + 7 at 3", at(4, 7, 3)), "E03": ("exercise 3: 45 - 5x at 9", at(-5, 45, 9)), "E04": ("exercise 4: 3x + 4 at 3", at(3, 4, 3)),
        "E04B": ("exercise 4: x + 10 at 3", at(1, 10, 3))},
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
    "plane-01": [
        *item("PN1F1", "from before: 5 - (-2)", 7, "5 - 2 CHS", "5 ENTER 2 CHS -", ("A", "5 - 2", 3)),
        *item("PN1F2", "from before: 4 to the left of 1", -3, "1 - 4", "1 ENTER 4 -", ("A", "to the right", 5)),
        *item("PN1T1", "twin of A01: from (-6, 2) to (3, 2)", apart((-6, 2), (3, 2)), "3 - 6 CHS", "3 ENTER 6 CHS -", ("A", "6 - 3", 3), ("B", "-6 - 3", -9)),
        *item("PN1T2", "twin of A02: from (1, -4) to (1, 6)", apart((1, -4), (1, 6)), "6 - 4 CHS", "6 ENTER 4 CHS -", ("A", "6 - 4", 2), ("B", "1 - 1", 0)),
        *item("PN1M1", "mixed review: K is (-5, 2)", -5, "", "", ("A", "the second number", 2), ("B", "the sign lost", 5)),
        *item("PN1M2", "mixed review: 4x + 3 = x + 21", meet(4, 3, 1, 21), "() 21 - 3 > / 3", "21 ENTER 3 - 3 /", ("A", "5x = 18", F(18, 5))),
        *item("PN1M5", "mixed review: -9 + 4", -5, "9 CHS + 4", "9 CHS ENTER 4 +", ("A", "to the left", -13)),
        *item("PN1M3", "mixed review: L is (0, -3)", 0, "", "", ("A", "the second number", -3)),
        *item("PN1M6", "mixed review: 4 up and 3 to the left", -3, "", "", ("A", "the way up", 4), ("B", "the sign lost", 3)),
        *item("PN1M4", "mixed review: from (4, -6) to (4, -1)", apart((4, -6), (4, -1)), "1 CHS - 6 CHS", "1 CHS ENTER 6 CHS -", ("A", "6 + 1", 7))],
    "plane-02": [
        *item("PN2F1", "from before: 3n - 7 at -2", at(3, -7, -2), "3 * 2 CHS - 7", "3 ENTER 2 CHS * 7 -", ("A", "6 - 7", -1)),
        *item("PN2F2", "from before: -4 x (-6)", 24, "4 CHS * 6 CHS", "4 CHS ENTER 6 CHS *", ("A", "the sign kept", -24)),
        *item("PN2T1", "twin of A04: 4x + 7 at -2", at(4, 7, -2), "4 * 2 CHS + 7", "4 ENTER 2 CHS * 7 +", ("A", "8 + 7", 15)),
        *item("PN2T2", "twin of C01: 5x + 2 at -3", at(5, 2, -3), "5 * 3 CHS + 2", "5 ENTER 3 CHS * 2 +", ("A", "15 + 2", 17)),
        *item("PN2T3", "twin of D03: x times x at 1.5", F(9, 4), "1.5 * 1.5", "1.5 ENTER 1.5 *", ("A", "doubled", 3)),
        *item("PN2M1", "mixed review: x times x at -6", 36, "6 CHS * 6 CHS", "6 CHS ENTER 6 CHS *", ("A", "the sign kept", -36)),
        *item("PN2M2", "mixed review: from (-2, 5) to (-2, -4)", apart((-2, 5), (-2, -4)), "5 - 4 CHS", "5 ENTER 4 CHS -", ("A", "5 - 4", 1)),
        *item("PN2M5", "mixed review: 35% of 80", F(35, 100) * 80, "0.35 * 80", "0.35 ENTER 80 *", ("A", "3.5 x 80", F(35, 10) * 80)),
        *item("PN2M3", "mixed review: 7x - 5 at -1", at(7, -5, -1), "7 * 1 CHS - 5", "7 ENTER 1 CHS * 5 -", ("A", "7 - 5", 2)),
        *item("PN2M4", "mixed review: 2(x + 3) = 16", meet(2, 6, 0, 16), "() 16 - 6 > / 2", "16 ENTER 6 - 2 /", ("A", "2x + 3 = 16", meet(2, 3, 0, 16)))],
    "plane-03": [
        *item("PN3F1", "from before: 3x + 5 at 4", at(3, 5, 4), "3 * 4 + 5", "3 ENTER 4 * 5 +", ("A", "3 x (4 + 5)", 3 * (4 + 5))),
        *item("PN3F2", "from before: 6x + 1 = 2x + 13", meet(6, 1, 2, 13), "() 13 - 1 > / 4", "13 ENTER 1 - 4 /", ("A", "8x = 12", F(12, 8))),
        *item("PN3T1", "twin of A01: 5x + 9 at 6", at(5, 9, 6), "9 + 5 * 6", "9 ENTER 5 ENTER 6 * +", ("A", "9x + 5", at(9, 5, 6)), ("B", "5x", at(5, 0, 6))),
        *item("PN3T2", "twin of B01: 7x + 2 at 5", at(9 - 2, 2, 5), "7 * 5 + 2", "7 ENTER 5 * 2 +", ("A", "9x + 2", at(9, 2, 5))),
        *item("PN3T3", "twin of C01: 24 - 3x = 0", meet(-3, 24, 0, 0), "24 / 3", "24 ENTER 3 /", ("A", "after one hour", at(-3, 24, 1))),
        *item("PN3T4", "twin of D02: 5x + 3 and 2x + 21", meet(5, 3, 2, 21), "() 21 - 3 > / 3", "21 ENTER 3 - 3 /",
              ("A", "the y there", at(5, 3, 6)), ("B", "3x = 24", F(21 + 3, 3))),
        *item("PN3T5", "twin of F01: 4x + 3 and 17", meet(4, 3, 0, 17), "() 17 - 3 > / 4", "17 ENTER 3 - 4 /", ("A", "4x = 20", F(20, 4))),
        *item("PN3M1", "mixed review: 12 - 3x at 2", at(9 - 12, 12, 2), "12 - 3 * 2", "12 ENTER 3 ENTER 2 * -", ("A", "12 + 3x", at(3, 12, 2))),
        *item("PN3M2", "mixed review: x times x at -7", 49, "7 CHS * 7 CHS", "7 CHS ENTER 7 CHS *", ("A", "the sign kept", -49)),
        *item("PN3M6", "mixed review: the mean of 8, 7, 0 and 9", F(8 + 7 + 0 + 9, 4), "() 8 + 7 + 0 + 9 > / 4", "8 ENTER 7 + 0 + 9 + 4 /", ("A", "divided by 3", F(24, 3))),
        *item("PN3M3", "mixed review: 6x + 2 and 2x + 14", meet(6, 2, 2, 14), "() 14 - 2 > / 4", "14 ENTER 2 - 4 /", ("A", "the y there", at(6, 2, 3))),
        *item("PN3M5", "mixed review: from (-8, 3) to (-1, 3)", apart((-8, 3), (-1, 3)), "1 CHS - 8 CHS", "1 CHS ENTER 8 CHS -", ("A", "8 + 1", 9)),
        *item("PN3M4", "mixed review: the step of 7x + 3", at(7, 3, 1) - at(7, 3, 0), "", "", ("A", "the start", at(7, 3, 0)), ("B", "the y at 1", at(7, 3, 1))),
        *item("CPP10A", "checkpoint: from (-3, 4) to (5, 4)", apart((-3, 4), (5, 4)), "5 - 3 CHS", "5 ENTER 3 CHS -", ("1", "5 - 3", 2)),
        *item("CPP10B", "checkpoint: 3x - 2 at -4", at(3, -2, -4), "3 * 4 CHS - 2", "3 ENTER 4 CHS * 2 -", ("1", "12 - 2", 10)),
        *item("CPP10C", "checkpoint: 7 - 2x at 3", at(5 - 7, 7, 3), "7 - 2 * 3", "7 ENTER 2 ENTER 3 * -", ("1", "7 + 2x", at(2, 7, 3))),
        *item("CPP10D", "checkpoint: 5x + 2 and 3x + 16", meet(5, 2, 3, 16), "() 16 - 2 > / 2", "16 ENTER 2 - 2 /", ("1", "the y there", at(5, 2, 7))),
        *item("CPP10E", "checkpoint: 2 down and 6 to the right", -2, "", "", ("1", "the way across", 6), ("2", "the sign lost", 2))],
}
run("pre-algebra unit 10", EXAMPLES, ITEMS)
