"""pre-algebra-unit-9.py: the values of sol-01, sol-02, sol-03 and sol-04, worked out here in exact numbers, never from the keys. Every
solution, and every wrong answer a slip leads to, comes from its equation written as a x + b = c x + d. unit_vectors.py writes the
vectors (run it from the repository's root; `--check` compares and writes nothing)."""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_vectors import run  # noqa: E402


def lin(a, b, c, d):
    """The one x that makes a x + b = c x + d true, put back into both sides before it is given."""
    x = (F(d) - F(b)) / (F(a) - F(c))
    assert F(a) * x + F(b) == F(c) * x + F(d)
    return x


assert [lin(5, 0, 2, 9), lin(7, 4, 3, 20), lin(2, 15, 5, 0), lin(3, 8, 1, 2)] == [3, 4, 5, -3]                         # sol-01's examples
assert [lin(9, 0, 4, 30), lin(6, 1, 2, 29), lin(1, 18, 4, 0), lin(5, 9, 3, 1)] == [6, 7, 6, -4]                         # and exercises
assert [lin(7, -8, 0, 20), lin(5, 10, 3, 24), lin(3, 12, 0, 27), lin(-2, 16, 0, 4), lin(5, 0, 2, 0)] == [4, 7, 5, 6, 0]  # sol-02
assert lin(-2, 10 - 6, 0, 4) == 0 and [lin(3, 10, 0, 31), lin(7, -7, 4, 20), lin(-5, 18, 0, 3), lin(6, 0, 1, 0)] == [7, 9, 3, 0]
assert [lin(F(7, 12), 0, 0, 14), lin(7, 0, 0, 14), lin(F(1, 2), -6, F(1, 5), 0), lin(F(1, 2), F(12, 10), 0, F(37, 10))] == [24, 2, 20, 5]  # sol-03
assert [lin(F(5, 12), 0, 0, 15), lin(F(1, 3), 2, F(1, 2), 0), lin(F(4, 10), F(-15, 10), 0, F(21, 10)), lin(F(15, 100), 2, 0, 5)] == [36, 12, 9, 20]
assert [lin(4, 6, 2, 14), lin(3, 0, 5, -8), lin(1, 40, 3, 36)] == [4, 4, 2]                                               # sol-04
assert [lin(-4, 60, 4, 20), lin(6, -9, 3, 12), lin(4, 0, 0, 24), lin(1, 66, 5, 50)] == [5, 7, 6, 4]

EXAMPLES = {
    "sol-01": {
        "A01": ("5n at 3", F(15)), "A02": ("2n + 9 at 3", F(6 + 9)), "B01": ("4 stored under X", F(4)), "B02": ("7x + 4 at 4", F(28 + 4)),
        "B03": ("3x + 20 at 4", F(12 + 20)), "C01": ("2x + 15 at 5", F(10 + 15)), "C02": ("5x at 5", F(25)), "D01": ("-3 stored under X", F(-3)),
        "D02": ("3x + 8 at -3", F(-9 + 8)), "D03": ("x + 2 at -3", F(-3 + 2)), "E01": ("exercise 1: 9n at 6", F(54)), "E01B": ("4n + 30 at 6", F(24 + 30)),
        "E02": ("exercise 2: 6x + 1 at 7", F(42 + 1)), "E02B": ("2x + 29 at 7", F(14 + 29)), "E03": ("exercise 3: x + 18 at 6", F(24)),
        "E03B": ("4x at 6", F(24)), "E04": ("exercise 4: 5x + 9 at -4", F(-20 + 9)), "E04B": ("3x + 1 at -4", F(-12 + 1))},
    "sol-02": {
        "A01": ("4 stored under X", F(4)), "A02": ("4(x - 2) + 3x at 4", F(4 * 2 + 12)), "B01": ("7 stored under X", F(7)), "B02": ("5(x + 2) at 7", F(5 * 9)),
        "B03": ("3(x + 8) at 7", F(3 * 15)), "C01": ("3(x + 4) at 5", F(3 * 9)), "F01": ("6 stored under X", F(6)), "F02": ("10 - 2(x - 3) at 6", F(10 - 6)),
        "F03": ("the same at 0: 10 - (-6)", F(10 + 6)), "G01": ("10 stored under X", F(10)), "G02": ("2x + 3 at 10", F(23)), "G03": ("2x + 5 at 10", F(25)),
        "E01": ("exercise 1: 2(x + 5) + x at 7", F(24 + 7)), "E02": ("exercise 2: 7(x - 1) at 9", F(56)), "E02B": ("4(x + 5) at 9", F(4 * 14)),
        "E03": ("exercise 3: 8 - 5(x - 2) at 3", F(8 - 5))},
    "sol-03": {
        "A01": ("24 stored under X", F(24)), "A02": ("x/3 + x/4 at 24", F(8 + 6)), "A03": ("the same at 2", F(8 + 6, 12)), "B01": ("20 stored under X", F(20)),
        "B02": ("x/2 - 6 at 20", F(10 - 6)), "B03": ("x/5 at 20", F(4)), "C01": ("0.5x + 1.2 at 5", F(25 + 12, 10)), "E01": ("exercise 1: 9 + 6", F(15)),
        "E02": ("exercise 2: x/3 + 2 at 12", F(4 + 2)), "E02B": ("x/2 at 12", F(6)), "E03": ("exercise 3: 0.4x - 1.5 at 9", F(36 - 15, 10)),
        "E04": ("exercise 4: 0.15x + 2 at 20", F(3 + 2))},
    "sol-04": {
        "A01": ("6 coins and 4 for each of 4 km", F(6 + 16)), "A02": ("14 coins and 2 for each of 4 km", F(14 + 8)), "B01": ("three times 4", F(12)),
        "B02": ("8 less than five times 4", F(20 - 8)), "C01": ("three times 14, and 40 + 2", F(42)), "E01": ("exercise 1: 60 - 4h at 5", F(40)),
        "E01B": ("20 + 4h at 5", F(40)), "E02": ("exercise 2: 6n - 9 at 7", F(33)), "E02B": ("3n + 12 at 7", F(33)), "E03": ("exercise 3: 6 + 18 metres", F(24)),
        "E04": ("exercise 4: five times 14, and 66 + 4", F(70))},
}


def typed(v):
    v = F(v)
    return f"{float(abs(v)):.10g}" + (" CHS" if v < 0 else "")


def item(iid, what, value, alg, rpn, *slips):
    """An item's rows: the answer typed, its working (none if alg is ""), and each slip (letter, what, value), typed as the learner would."""
    v = F(value)
    rows = [(iid, what + ", typed", typed(v), typed(v), v)] + ([(iid + "W", "its working", alg, rpn, v)] if alg else [])
    return rows + [(iid + n, "slip: " + w, typed(x), typed(x), F(x)) for n, w, x in slips]


def two(p, q, op="-"):
    """The last two steps of a solution: (p op q) / r."""
    return lambda r: (f"() {p} {op} {q} > / {r}", f"{p} ENTER {q} {op} {r} /")


ITEMS = {
    "sol-01": [
        *item("SL1F1", "from before: 3n + 7 = 25", lin(3, 7, 0, 25), *two(25, 7)(3), ("A", "stopped after one step", 25 - 7)),
        *item("SL1F2", "from before: 2x + 6x", 8, "2 + 6", "2 ENTER 6 +", ("A", "multiplied", 2 * 6)),
        *item("SL1T1", "twin of A02: 6n = 2n + 20", lin(6, 0, 2, 20), "20 / 4", "20 ENTER 4 /", ("A", "8n = 20", lin(8, 0, 0, 20))),
        *item("SL1T2", "twin of B03: 8x + 3 = 5x + 24", lin(8, 3, 5, 24), *two(24, 3)(3), ("A", "3x = 27", lin(3, 0, 0, 27)), ("B", "stopped at 3x", 21)),
        *item("SL1T3", "twin of C02: 3x + 24 = 7x", lin(3, 24, 7, 0), "24 / 4", "24 ENTER 4 /", ("A", "24 = 10x", lin(10, 0, 0, 24))),
        *item("SL1T4", "twin of D03: 5x + 14 = 2x + 2", lin(5, 14, 2, 2), *two(2, 14)(3), ("A", "3x = 12", lin(3, 0, 0, 12))),
        *item("SL1M1", "mixed review: 10x + 2 = 4x + 20", lin(10, 2, 4, 20), *two(20, 2)(6), ("A", "stopped at 6x", 18)),
        *item("SL1M2", "mixed review: 3(x + 5) = 3x + 15", 15, "3 * 5", "3 ENTER 5 *", ("A", "the 5 left", 5), ("B", "3 + 5", 3 + 5)),
        *item("SL1M3", "mixed review: n + 12 = 5n", lin(1, 12, 5, 0), "12 / 4", "12 ENTER 4 /", ("A", "12 = 6n", lin(6, 0, 0, 12))),
        *item("SL1M4", "mixed review: 2/3 n = 12", lin(F(2, 3), 0, 0, 12), "12 * 3 / 2", "12 ENTER 3 * 2 /", ("A", "times 2/3", 12 * F(2, 3)))],
    "sol-02": [
        *item("SL2F1", "from before: 5(x + 4) = 5x + 20", 20, "5 * 4", "5 ENTER 4 *", ("A", "the 4 left", 4), ("B", "5 + 4", 9)),
        *item("SL2F2", "from before: -3 x (-7)", 21, "3 CHS * 7 CHS", "3 CHS ENTER 7 CHS *", ("A", "the sign kept", -21)),
        *item("SL2T1", "twin of A02: 3(x - 2) + 5x = 34", lin(8, -6, 0, 34), *two(34, 6, "+")(8), ("A", "3x - 2 + 5x = 34", lin(8, -2, 0, 34))),
        *item("SL2T4", "twin of B03: 6(x + 1) = 4(x + 6)", lin(6, 6, 4, 24), *two(24, 6)(2), ("A", "6x + 1 = 4x + 6", lin(6, 1, 4, 6))),
        *item("SL2T3", "twin of F03: 23 - 3(x - 2) = 8", lin(-3, 29, 0, 8), *two(29, 8)(3),
              ("A", "23 - 3x - 6 = 8", lin(-3, 17, 0, 8)), ("B", "20(x - 2) = 8", lin(20, -40, 0, 8))),
        *item("SL2M1", "mixed review: 2x + 21 = 5x", lin(2, 21, 5, 0), "21 / 3", "21 ENTER 3 /", ("A", "21 = 7x", lin(7, 0, 0, 21))),
        *item("SL2M2", "mixed review: 12 - 2(x + 1) = 6", lin(-2, 10, 0, 6), *two(10, 6)(2), ("A", "12 - 2x + 2 = 6", lin(-2, 14, 0, 6))),
        *item("SL2M3", "mixed review: 7x = 4x", lin(7, 0, 4, 0), "0 / 3", "0 ENTER 3 /", ("A", "3x = 0 read as x = 3", 3)),
        *item("SL2M4", "mixed review: 4 x 96", 400 - 16, "4 * 96", "4 ENTER 96 *", ("A", "the 4 taken away once", 400 - 4)),
        *item("SL2M5", "mixed review: 4x + 1 = 4x + ?, true for every x", 1, "", "", ("A", "a 0 there: 1 = 0", 0)),
        *item("SL2M7", "mixed review: 20 coins for 8 kg", F(20, 8), "20 / 8", "20 ENTER 8 /", ("A", "8 / 20", F(8, 20))),
        *item("SL2M6", "mixed review: 6(x + 2) = 48", lin(6, 12, 0, 48), "48 / 6 - 2", "48 ENTER 6 / 2 -", ("A", "x + 2 = 48", lin(1, 2, 0, 48)))],
    "sol-03": [
        *item("SL3F1", "from before: the least common multiple of 4 and 6", 12, "4 * 3", "4 ENTER 3 *", ("A", "4 x 6", 24)),
        *item("SL3F2", "from before: 2/3 x 12", 8, "2 * 12 / 3", "2 ENTER 12 * 3 /", ("A", "3/2 x 12", F(3, 2) * 12)),
        *item("SL3T1", "twin of A02: x/2 + x/5 = 35", lin(F(1, 2) + F(1, 5), 0, 0, 35), "350 / 7", "350 ENTER 7 /",
              ("A", "5x + 2x = 35", lin(7, 0, 0, 35)), ("B", "x/7 = 35", lin(F(1, 7), 0, 0, 35)), ("C", "2x/7 = 35", lin(F(2, 7), 0, 0, 35))),
        *item("SL3T4", "twin of B03: x/4 - 12 = x/10", lin(F(1, 4), -12, F(1, 10), 0), "240 / 3", "240 ENTER 3 /", ("A", "5x - 12 = 2x", lin(5, -12, 2, 0))),
        *item("SL3T3", "twin of C01: 0.3x + 0.8 = 2.9", lin(F(3, 10), F(8, 10), 0, F(29, 10)), *two(29, 8)(3),
              ("A", "3x + 0.8 = 2.9", lin(3, F(8, 10), 0, F(29, 10)))),
        *item("SL3M5", "mixed review: x/2 + x/8 = 20", lin(F(5, 8), 0, 0, 20), "160 / 5", "160 ENTER 5 /", ("A", "4x + x = 20", lin(5, 0, 0, 20))),
        *item("SL3M2", "mixed review: 6x + 5 = 4x - 3", lin(6, 5, 4, -3), "() 3 CHS - 5 > / 2", "3 CHS ENTER 5 - 2 /", ("A", "2x = 8", lin(2, 0, 0, 8))),
        *item("SL3M3", "mixed review: 5(x - 2) = 3x", lin(5, -10, 3, 0), "10 / 2", "10 ENTER 2 /", ("A", "5x - 2 = 3x", lin(5, -2, 3, 0))),
        *item("SL3M4", "mixed review: 0.6x = 5.4", lin(F(6, 10), 0, 0, F(54, 10)), "54 / 6", "54 ENTER 6 /", ("A", "6x = 5.4", lin(6, 0, 0, F(54, 10))))],
    "sol-04": [
        *item("SL4F1", "from before: 5n + 8 at 3", 23, "5 * 3 + 8", "5 ENTER 3 * 8 +", ("A", "added first", 5 * (3 + 8))),
        *item("SL4F2", "from before: 5x + 4 = 2x + 28", lin(5, 4, 2, 28), *two(28, 4)(3), ("A", "stopped at 3x", 24)),
        *item("SL4T1", "twin of A02: 5g + 30 = 2g + 54", lin(5, 30, 2, 54), *two(54, 30)(3),
              ("A", "what both cost then", 5 * 8 + 30), ("B", "7g = 84", lin(7, 0, 0, 54 + 30))),
        *item("SL4T2", "twin of B02: 2n = 5n - 21", lin(2, 0, 5, -21), "21 / 3", "21 ENTER 3 /", ("A", "2n - 21 = 5n", lin(2, -21, 5, 0)), ("B", "2n = 21 - 5n", lin(2, 0, -5, 21))),
        *item("SL4T3", "twin of C01: 50 + y = 3(14 + y)", lin(1, 50, 3, 42), *two(50, 42)(2),
              ("A", "50 + y = 3 x 14", lin(1, 50, 0, 42)), ("B", "the father's age then", 50 + 4)),
        *item("SL4M1", "mixed review: n + 18 = 4n", lin(1, 18, 4, 0), "18 / 3", "18 ENTER 3 /", ("A", "18 = 5n", lin(5, 0, 0, 18))),
        *item("SL4M2", "mixed review: x/3 + x/6 = 6", lin(F(1, 2), 0, 0, 6), "36 / 3", "36 ENTER 3 /", ("A", "2x + x = 6", lin(3, 0, 0, 6))),
        *item("SL4M5", "mixed review: 0.4x = 28", lin(F(4, 10), 0, 0, 28), "28 / 0.4", "28 ENTER 0.4 /", ("A", "40% of 28", F(4, 10) * 28)),
        *item("SL4M3", "mixed review: 8 - 2(x - 5) = 4", lin(-2, 18, 0, 4), *two(18, 4)(2), ("A", "8 - 2x - 10 = 4", lin(-2, -2, 0, 4))),
        *item("SL4M4", "mixed review: 3x + 2 = 5x - 8", lin(3, 2, 5, -8), *two(2, 8, "+")(2), ("A", "2 - 8 = 2x", lin(2, 0, 0, 2 - 8))),
        *item("CPP9A", "checkpoint: 9x - 5 = 4x + 20", lin(9, -5, 4, 20), *two(20, 5, "+")(5), ("1", "5x = 15", lin(5, 0, 0, 15))),
        *item("CPP9B", "checkpoint: 20 - 3(x + 2) = 5", lin(-3, 14, 0, 5), *two(14, 5)(3), ("1", "20 - 3x + 6 = 5", lin(-3, 26, 0, 5))),
        *item("CPP9C", "checkpoint: x/3 + x/5 = 16", lin(F(8, 15), 0, 0, 16), "240 / 8", "240 ENTER 8 /", ("1", "5x + 3x = 16", lin(8, 0, 0, 16))),
        *item("CPP9D", "checkpoint: 3n + 10 = 5n + 2", lin(3, 10, 5, 2), *two(10, 2)(2), ("1", "10 + 2 = 2n", lin(2, 0, 0, 12)))],
}
run("pre-algebra unit 9", EXAMPLES, ITEMS)
