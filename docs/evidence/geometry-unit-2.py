"""geometry-unit-2.py: the values of tri-01, tri-02 and tri-03, worked out here in exact numbers, never from the keys. Angles are whole degrees; every wrong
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
assert [round(v, 1) for v in exact] == [46.6, 57.9, 75.5]
assert [share((1, 2, 3)) * k for k in (1, 2, 3)] == [30, 60, 90] and [share((1, 1, 4)) * k for k in (1, 1, 4)] == [30, 30, 120]

def triangles(p, q, r):
    """How many triangles, mirror images apart, have these sides."""
    p, q, r = sorted((p, q, r))
    return F(1 if p + q > r else 0)


def swings(angle_sin, base, side):
    """How many triangles have this angle at A (its sine, exact), AB = base and BC = side: the angle is acute."""
    near = angle_sin * base
    if side > base:
        return F(1)                               # one crossing on the ray, the other behind A
    assert side < base
    return F(2 if side > near else 1 if side == near else 0)


# tri-02: the figures and the prose.
assert triangles(8, 6, 7) == 1 and triangles(9, 3, 4) == 0 and triangles(9, 4, 5) == 0 and swings(F(1, 2), 8, 5) == 2 and swings(F(1, 2), 8, 3) == 0
at = sorted(8 * math.cos(math.radians(30)) + s * 3 for s in (-1, 1))        # C's two places on the ray, 3 each side of B's foot
assert all(abs(math.dist((x * math.cos(math.radians(30)), x * math.sin(math.radians(30))), (8, 0)) - 5) < 1e-9 and x > 0 for x in at)

def base(top):
    """Each base angle under this top angle: half of what it leaves of 180."""
    b = F(180 - top, 2)
    assert top + 2 * b == 180 and b > 0
    return b


# tri-02: 50 and 70 with a side of 10: between them it lies across from 60, and across from 50 the triangle is larger.
assert third(50, 70) == 60 and math.sin(math.radians(50)) < math.sin(math.radians(60))

# tri-03: the boat, whose two legs are equal at 45 degrees, and the letter's three angles.
assert round(math.degrees(math.atan(F(35, 20)))) == 60 and swings(F(1, 2), 8, 9) == 1
assert abs(math.tan(math.radians(45)) - 1) < 1e-12 and [share((1, 2, 2)) * k for k in (1, 2, 2)] == [36, 72, 72]

EXAMPLES = {
    "tri-01": {
        "A01": ("the three readings of the 6, 7, 8 triangle", F(47 + 58 + 76)), "B01": ("the third angle, from 62 and 71", third(62, 71)),
        "C01": ("the exterior angle at the lighthouse", outside(62, 71)), "D01": ("30, 60 and 90 together", F(180)),
        "F01": ("beside 34 in a right triangle", third(90, 34)), "E01": ("exercise 1: from 55 and 80", third(55, 80)),
        "E02": ("exercise 2: outside, far angles 29 and 110", outside(29, 110)), "E03": ("exercise 3: 30, 30 and 120 together", F(180)),
        "E04": ("exercise 4: from 25 and 40", third(25, 40))},
    "tri-02": {
        "A01": ("the two short sides, 3 and 4", F(3 + 4)), "B01": ("the least third side of 9 and 5", F(9 - 5)), "C01": ("the angle at B, from 50 and 60", third(50, 60)),
        "E01": ("exercise 1: 5 and 6 together", F(5 + 6)), "E02": ("exercise 2: 13 less 4", F(13 - 4)), "E02B": ("exercise 2: 13 and 4", F(13 + 4)),
        "E03": ("exercise 3: from 25 and 95", third(25, 95))},
    "tri-03": {
        "A01": ("both base angles under 40", 2 * base(40)), "A02": ("each base angle under 40", base(40)), "A03": ("the slip: only the 40 halved", F(180) - F(40, 2)),
        "B01": ("the top angle over 52 and 52", third(52, 52)), "C01": ("at the boat, beside 90 and 45", third(90, 45)), "D01": ("each angle of three equal ones", share((1, 1, 1))),
        "F01": ("x, 2x and 2x", share((1, 2, 2))), "E01": ("exercise 1: under 110", base(110)), "E02": ("exercise 2: over 38 and 38", third(38, 38)),
        "E03": ("exercise 3: under 100", base(100)), "E04": ("exercise 4: under 50", base(50)), "E05": ("exercise 4: over 50 and 50", third(50, 50))},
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
        *item("GT1T2", "twin of C01: outside, far angles 38 and 94", outside(38, 94), "38 + 94", "38 ENTER 94 +", ("A", "the angle inside", third(38, 94)), ("B", "94 + 48", 94 + 48), ("C", "38 + 48", 38 + 48)),
        *item("GT1T3", "twin of D01: x, 3x and 5x", share((1, 3, 5)), "180 / 9", "180 ENTER 9 /", ("A", "8x = 180", share((3, 5))), ("B", "9x = 360", share((1, 3, 5), 0, 360))),
        *item("GT1T4", "twin of F01: a right triangle with 52", third(90, 52), "90 - 52", "90 ENTER 52 -", ("A", "180 - 52", 180 - 52)),
        *item("GT1M1", "mixed review: x, x and x + 30", share((1, 1, 1), 30), "() 180 - 30 > / 3", "180 ENTER 30 - 3 /",
              ("A", "3x = 180", share((1, 1, 1))), ("B", "3x = 210", share((1, 1, 1), -30))),
        *item("GT1M2", "mixed review: co-interior to 109", 180 - 109, "180 - 109", "180 ENTER 109 -", ("A", "alternate", 109)),
        *item("GT1M3", "mixed review: outside 120, far angle 45", 120 - 45, "120 - 45", "120 ENTER 45 -", ("A", "added", 120 + 45), ("B", "beside the 120", 180 - 120), ("C", "180 - 120 - 45", third(120, 45))),
        *item("GT1M4", "mixed review: 30% of 180", F(30, 100) * 180, "0.3 * 180", "0.3 ENTER 180 *", ("A", "0.03 x 180", F(3, 100) * 180)),
        *item("GT1M5", "mixed review: from 17 and 101", third(17, 101), "180 - 17 - 101", "180 ENTER 17 - 101 -", ("A", "added", 17 + 101))],
    "tri-02": [
        *item("GT2F1", "from before: from 64 and 39", third(64, 39), "180 - 64 - 39", "180 ENTER 64 - 39 -", ("A", "added", 64 + 39)),
        *item("GT2F2", "from before: x, x and 2x", share((1, 1, 2)), "180 / 4", "180 ENTER 4 /", ("A", "3x = 180", share((1, 1, 1)))),
        *item("GT2T1", "twin of A01: sides 2, 5 and 8", triangles(2, 5, 8), "", "", ("A", "one", 1)),
        *item("GT2T2", "twin of B01: the least third side of 11 and 6", 11 - 6, "11 - 6", "11 ENTER 6 -", ("A", "11 + 6", 11 + 6)),
        *item("GT2T3", "twin of C01: from 40 and 85", third(40, 85), "180 - 40 - 85", "180 ENTER 40 - 85 -", ("A", "added", 40 + 85)),
        *item("GT2M1", "mixed review: sides 6, 8 and 13", triangles(6, 8, 13), "", "", ("A", "none", 0), ("B", "both crossings", 2)),
        *item("GT2M2", "mixed review: outside, far angles 52 and 69", outside(52, 69), "52 + 69", "52 ENTER 69 +", ("A", "the angle inside", third(52, 69)), ("B", "69 + 59", 69 + 59), ("C", "52 + 59", 52 + 59)),
        *item("GT2M3", "mixed review: the most for 10 and 7", 10 + 7, "10 + 7", "10 ENTER 7 +", ("A", "10 - 7", 10 - 7)),
        *item("GT2M4", "mixed review: 30 degrees, 10 and 4", swings(F(1, 2), 10, 4), "", "", ("A", "two", 2), ("B", "one", 1)),
        *item("GT2M5", "mixed review: 4x + 3 = 2x + 15", F(15 - 3, 4 - 2), "() 15 - 3 > / 2", "15 ENTER 3 - 2 /", ("A", "6x = 12", F(15 - 3, 4 + 2)))],
    "tri-03": [
        *item("GT3F1", "from before: from 28 and 83", third(28, 83), "180 - 28 - 83", "180 ENTER 28 - 83 -", ("A", "added", 28 + 83)),
        *item("GT3F2", "from before: two equal ones on a line", share((1, 1)), "180 / 2", "180 ENTER 2 /", ("A", "both", 180)),
        *item("GT3T1", "twin of A02: under 56", base(56), "() 180 - 56 > / 2", "180 ENTER 56 - 2 /", ("A", "not halved", 180 - 56), ("B", "180 - 56/2", 180 - F(56, 2))),
        *item("GT3T2", "twin of B01: over 47 and 47", third(47, 47), "180 - 47 - 47", "180 ENTER 47 - 47 -", ("A", "one taken away", 180 - 47)),
        *item("GT3T3", "twin of C01: both walks", 20 + 15, "20 + 15", "20 ENTER 15 +", ("A", "the first only", 20), ("B", "the second only", 15)),
        *item("GT3T4", "twin of D01: outside, far angles 60 and 60", outside(60, 60), "180 - 180 / 3", "180 ENTER 180 ENTER 3 / -", ("A", "inside", share((1, 1, 1)))),
        *item("GT3T5", "twin of F01: x, 7x and 7x", share((1, 7, 7)), "180 / 15", "180 ENTER 15 /", ("A", "8x = 180", share((1, 7)))),
        *item("GT3M1", "mixed review: the least third side of 9 and 3", 9 - 3, "9 - 3", "9 ENTER 3 -", ("A", "9 + 3", 9 + 3)),
        *item("GT3M2", "mixed review: over 57 and 57", third(57, 57), "180 - 57 - 57", "180 ENTER 57 - 57 -", ("A", "one taken away", 180 - 57)),
        *item("GT3M3", "mixed review: outside 134, far angle 71", 134 - 71, "134 - 71", "134 ENTER 71 -", ("A", "added", 134 + 71), ("B", "beside the 134", 180 - 134)),
        *item("GT3M4", "mixed review: 15% of 60", F(15, 100) * 60, "0.15 * 60", "0.15 ENTER 60 *", ("A", "0.015 x 60", F(15, 1000) * 60)),
        *item("CPG2A", "checkpoint: from 35 and 84", third(35, 84), "180 - 35 - 84", "180 ENTER 35 - 84 -", ("1", "from 360", 360 - 35 - 84), ("2", "added", 35 + 84)),
        *item("CPG2B", "checkpoint: outside, far angles 48 and 65", outside(48, 65), "48 + 65", "48 ENTER 65 +", ("1", "the angle inside", third(48, 65)), ("2", "65 + 67", 65 + 67), ("3", "48 + 67", 48 + 67)),
        *item("CPG2C", "checkpoint: x, x + 12 and x + 15", share((1, 1, 1), 27), "() 180 - 27 > / 3", "180 ENTER 27 - 3 /", ("1", "3x = 180", share((1, 1, 1)))),
        *item("CPG2D", "checkpoint: the least third side of 14 and 6", 14 - 6, "14 - 6", "14 ENTER 6 -", ("1", "14 + 6", 14 + 6)),
        *item("CPG2E", "checkpoint: under 52", base(52), "() 180 - 52 > / 2", "180 ENTER 52 - 2 /", ("1", "not halved", 180 - 52), ("2", "180 - 52/2", 180 - F(52, 2))),
        *item("CPG2F", "checkpoint: over 65 and 65", third(65, 65), "180 - 65 - 65", "180 ENTER 65 - 65 -", ("1", "one taken away", 180 - 65)),
        *item("CPG2G", "checkpoint: 30 degrees, 12 and 13", swings(F(1, 2), 12, 13), "", "", ("1", "two", 2), ("2", "none", 0))],
}
run("geometry unit 2", EXAMPLES, ITEMS)
