"""geometry-unit-9.py: the values of proof-01 to proof-05, worked out here from fractions and square roots, never from the keys. Every wrong
answer comes from what the slip does. unit_vectors.py writes the vectors (run it from the repository's root; `--check` compares and writes nothing)."""
import os
import sys
from fractions import Fraction as F
from math import isqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unit_vectors import run  # noqa: E402

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lessons")


def root(n):
    """The square root of a whole number: exact if it has a whole one, else to 33 decimals."""
    if isqrt(n) ** 2 == n:
        return F(isqrt(n))
    return F((isqrt(4 * n * 10 ** 66) + 1) // 2, 10 ** 33)


def typed(v):
    v = F(v)
    return f"{float(abs(v)):.10g}" + (" CHS" if v < 0 else "")


def item(iid, what, value, alg, rpn, *slips):
    """An item's rows: the answer typed, its working (none if alg is ""), and each slip (letter, what, value), typed as the learner would."""
    v = F(value)
    rows = [(iid, what + ", typed", typed(v), typed(v), v)] + ([(iid + "W", "its working", alg, rpn, v)] if alg else [])
    return rows + [(iid + n, "slip: " + w, typed(x), typed(x), F(x)) for n, w, x in slips]


fix4 = lambda x: F(round(x * 10 ** 4), 10 ** 4)
prime = lambda n: n > 1 and all(n % d for d in range(2, isqrt(n) + 1))

# proof-01: the primes that end at 40 and at 16, the smallest divisor of 91, the exercises (the last one for a thousand n).
assert [n for n in range(41) if not prime(n * n + n + 41)] == [40] and [n for n in range(17) if not prime(n * n + n + 17)] == [16] and [n * n + n + 41 for n in range(4)] == [41, 43, 47, 53]
assert 40 * 40 + 40 == 41 * 40 and 40 * 41 + 41 == 41 * 41 == 1681 and 91 == 7 * 13 and 2 * (9 + 1) == 20 > 2 * (5 + 4) == 18 and 9 * 1 < 5 * 4
assert not prime(9) and all((n * n + n) % 2 == 0 and n * n + n == n * (n + 1) for n in range(1000)) and [n * n + n for n in (1, 2, 3, 4)] == [2, 6, 12, 20]


# proof-02: the third angle, Euclid's triangle and its twin below AB (each point from the two circles), the triangles on a ball (from the corners' own directions).
import math  # noqa: E402
C, D = (F(1, 2), F(3, 4)), (F(1, 2), F(3, 4))          # the first number, and the square of the second (above AB, and below it), with A (0, 0) and B (1, 0)
assert C[0] ** 2 + C[1] == (1 - C[0]) ** 2 + C[1] == 1 and abs(2 * math.degrees(math.acos(0.5)) - 120) < 1e-9
def ball(turn):
    """The three angles, in degrees, of the triangle from the Pole to two places on the equator."""
    pts = [(0, 0, 1), (1, 0, 0), (math.cos(math.radians(turn)), math.sin(math.radians(turn)), 0)]
    dot = lambda u, v: sum(a * b for a, b in zip(u, v))
    def angle(p, q, r):
        u, v = [[b - dot(p, w) * a for a, b in zip(p, w)] for w in (q, r)]
        return math.degrees(math.acos(dot(u, v) / math.sqrt(dot(u, u) * dot(v, v))))
    return [angle(pts[i], pts[(i + 1) % 3], pts[(i + 2) % 3]) for i in range(3)]
assert abs(sum(ball(90)) - 270) < 1e-9 and abs(sum(ball(40)) - 220) < 1e-9


# proof-03: the places on the middle line, the well and its two twins (from the houses alone), and the areas of exercise 1.
def well(a, b, c):
    """The point equally far from three points, from the two equations of their middle lines."""
    (p, q, r), (s, t, u) = [(2 * (v[0] - a[0]), 2 * (v[1] - a[1]), v[0] ** 2 + v[1] ** 2 - a[0] ** 2 - a[1] ** 2) for v in (b, c)]
    d = p * t - q * s
    return F(r * t - q * u, d), F(p * u - r * s, d)
far = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
assert far((3, 7), (1, 1)) == far((3, 7), (9, 5)) == 40 and [p for p in ((x, y) for x in range(11) for y in range(11)) if far(p, (1, 1)) == far(p, (9, 5))] == [(2, 9), (3, 7), (4, 5), (5, 3), (6, 1)]
assert well((0, 0), (8, 0), (2, 6)) == (4, 2) and well((0, 0), (16, 0), (2, 14)) == (8, 6) and well((0, 0), (6, 0), (0, 8)) == (3, 4)
assert 3 * 4 == 2 * 6 and 3 * 3 + 4 * 4 == 25 and 2 * 2 + 6 * 6 == 40 and all(far((4, 2), h) == 20 for h in ((0, 0), (8, 0), (2, 6))) and all(far((8, 6), h) == 100 for h in ((0, 0), (16, 0), (2, 14)))


# proof-04: the primes counted, 30,031 taken apart, and the exercises for many cases (three angles below 60, odd squares, 24 people without three in one month).
LIST = 2 * 3 * 5 * 7 * 11 * 13
assert sum(map(prime, range(1, 101))) == 25 and sum(map(prime, range(1001, 1101))) == 16 and all((LIST + 1) % p == 1 for p in (2, 3, 5, 7, 11, 13))
assert min(d for d in range(2, LIST + 2) if (LIST + 1) % d == 0) == 59 and LIST + 1 == 59 * 509 and prime(59) and prime(509)
assert max(a + b + c for a in range(1, 60) for b in range(1, 60) for c in range(1, 60)) == 177 and all(n * n % 2 == n % 2 for n in range(1000)) and 12 * 2 == 24 < 25


# proof-05: the pieces' areas, both tricks (one square too many, one too few) with their slopes, Pythagoras for 5, 12 and 6, 8, the checkpoint's primes and well.
trap = lambda a, b, h: F((a + b) * h, 2)
assert F(8 * 3, 2) == 12 and trap(5, 3, 5) == 20 and 2 * 12 + 2 * 20 == 64 == 5 * 13 - 1 and F(3, 8) < F(2, 5)
assert F(13 * 5, 2) * 2 + trap(8, 5, 8) * 2 == 169 == 8 * 21 + 1 and F(5, 13) > F(3, 8) and fix4(5 / 13) == F(3846, 10000)
assert all((a + b) ** 2 - 4 * F(a * b, 2) == a * a + b * b for a in range(1, 40) for b in range(1, 40))
assert [n for n in range(1, 11) if not prime(n * n + n + 11)] == [10] and not prime(11 * 11 + 11 + 11) and well((0, 0), (10, 0), (4, 8)) == (5, F(5, 2)) and 2 * 3 * 5 * 7 + 13 == 223


EXAMPLES = {
    "proof-01": {
        "A01": ("the rule at 39, a prime", F(1601)), "A02": ("the rule at 40", F(1681)), "A03": ("its root", root(1681)), "B01": ("the next angle", F(115))},
    "proof-02": {
        "A01": ("the third angle", F(47)), "B01": ("a third of 180", F(60)), "C01": ("three right angles", F(270))},
    "proof-03": {
        "A01": ("from (3, 7) to A", root(40)), "B01": ("the well to A", root(20))},
    "proof-04": {
        "A01": ("nothing left for the third angle", F(0)), "A02": ("two lines that lean by 3", F(3)), "B01": ("the six primes multiplied, and 1", F(30031)), "C01": ("its two primes", F(30031))},
    "proof-05": {
        "A01": ("the square", F(64)), "A02": ("the rectangle", F(65)), "B01": ("the long triangle's slope", F(3, 8)), "B02": ("the other piece's", F(2, 5)),
        "C01": ("the free space for 5 and 12", F(5 * 5 + 12 * 12))},
}

ITEMS = {
    "proof-01": [
        *item("PF1F1", "from before: 91 over 13", 7, "91 / 13", "91 ENTER 13 /", ("A", "the larger one", 13), ("B", "3 tried", 3)),
        *item("PF1F2", "from before: 180 less 132", 48, "180 - 47 - 85", "180 ENTER 47 - 85 -", ("A", "47 + 85", 132)),
        *item("PF1T1", "twin of A03: 16 gives 17 by 17", 16, "SQRT 16 * 16 + 16 + 17 > - 1", "16 ENTER 16 * 16 + 17 + SQRT 1 -", ("A", "17 fails too", 17), ("B", "the number", 289)),
        *item("PF1T2", "twin of B01: 180 less 128", 52, "180 - 128", "180 ENTER 128 -", ("A", "half", 64), ("B", "a square", 90)),
        *item("PF1M1", "mixed review: (5, 8) to (-8, 5)", -8, "", "", ("A", "to the right", 8), ("B", "a half turn", -5)),
        *item("PF1M2", "mixed review: at a right angle to -2", F(1, 2), "1 / 2", "1 ENTER 2 /", ("A", "only turned over", F(-1, 2)), ("B", "only the sign", 2)),
        *item("PF1M3", "mixed review: half of -8", -4, "() 11 CHS + 3 > / 2", "11 CHS ENTER 3 + 2 /", ("A", "half of 14", 7), ("B", "not halved", -8)),
        *item("PF1M4", "mixed review: 9x + 7 = 4x + 52", F(52 - 7, 9 - 4), "() 52 - 7 > / 5", "52 ENTER 7 - 5 /", ("A", "5x = 59", F(59, 5)))],
    "proof-02": [
        *item("PF2F1", "from before: 180 less 71", 109, "180 - 71", "180 ENTER 71 -", ("A", "the same", 71), ("B", "to 90", 19)),
        *item("PF2F2", "from before: 180 less 76", 104, "180 - 38 - 38", "180 ENTER 38 - 38 -", ("A", "only one", 142), ("B", "half of 142", 71)),
        *item("PF2T1", "twin of A01: the first step that needs the parallel", 2, "", "", ("A", "the straight line", 4), ("B", "the last", 5), ("C", "the wrong line itself", 1)),
        *item("PF2T2", "twin of B01: two angles of 60", 120, "2 * 60", "2 ENTER 60 *", ("A", "one triangle", 60), ("B", "a straight line", 180)),
        *item("PF2T4", "the step that uses the last one", 3, "", "", ("A", "the fourth", 4), ("B", "the second", 2), ("C", "the last", 5)),
        *item("PF2T3", "twin of C01: 40 and two right angles", 220, "40 + 90 + 90", "40 ENTER 90 + 90 +", ("A", "180", 180), ("B", "one right angle", 130)),
        *item("PF2M1", "mixed review: 12 and 35", root(1369), "SQRT 12 * 12 + 35 * 35", "12 ENTER 12 * 35 ENTER 35 * + SQRT", ("A", "12 + 35", 47), ("B", "no root", 1369)),
        *item("PF2M2", "mixed review: -10 over 5", -2, "() 2 CHS - 8 > / () 7 - 2", "2 CHS ENTER 8 - 7 ENTER 2 - /", ("A", "the sign", 2), ("B", "only down", -10)),
        *item("PF2M3", "mixed review: 12 by 7", 84, "12 * 7", "12 ENTER 7 *", ("A", "halved", 42), ("B", "the way round", 38)),
        *item("PF2M4", "mixed review: 8x - 3 = 5x + 33", F(33 + 3, 8 - 5), "() 33 + 3 > / 3", "33 ENTER 3 + 3 /", ("A", "3x = 30", 10))],
    "proof-03": [
        *item("PF3F1", "from before: 4 across, 3 up", 5, "SQRT 4 * 4 + 3 * 3", "4 ENTER 4 * 3 ENTER 3 * + SQRT", ("A", "4 + 3", 7), ("B", "no root", 25)),
        *item("PF3F2", "from before: half of 180", 90, "180 / 2", "180 ENTER 2 /", ("A", "both", 180), ("B", "a quarter", 45)),
        *item("PF3T1", "twin of A01: 12 across, 9 up", 15, "SQRT 12 * 12 + 9 * 9", "12 ENTER 12 * 9 ENTER 9 * + SQRT", ("A", "12 + 9", 21), ("B", "no root", 225)),
        *item("PF3T2", "twin of B01: 8 across, 6 up", 10, "SQRT 8 * 8 + 6 * 6", "8 ENTER 8 * 6 ENTER 6 * + SQRT", ("A", "8 + 6", 14), ("B", "no root", 100)),
        *item("PF3T3", "one of three sentences stays right", 1, "", "", ("A", "two", 2), ("B", "all", 3), ("C", "none", 0)),
        *item("PF3M1", "mixed review: half of 146", 73, "146 / 2", "146 ENTER 2 /", ("A", "the same", 146), ("B", "doubled", 292)),
        *item("PF3M2", "mixed review: 5 by 9", 45, "5 * 3 * 3", "5 ENTER 3 * 3 *", ("A", "once", 15), ("B", "three times", 135)),
        *item("PF3M3", "mixed review: half of 14 by 9", 63, "14 * 9 / 2", "14 ENTER 9 * 2 /", ("A", "not halved", 126), ("B", "added", 23)),
        *item("PF3M4", "mixed review: 7x + 5 = 3x + 49", F(49 - 5, 7 - 3), "() 49 - 5 > / 4", "49 ENTER 5 - 4 /", ("A", "4x = 54", F(54, 4)))],
    "proof-04": [
        *item("PF4F1", "from before: 47 less 45", 2, "47 - 9 * 5", "47 ENTER 9 ENTER 5 * -", ("A", "how often", 9), ("B", "50 less 47", 3)),
        *item("PF4F2", "from before: 90 less 34", 56, "180 - 90 - 34", "180 ENTER 90 - 34 -", ("A", "180 less 34", 146), ("B", "90 and 34", 124)),
        *item("PF4T1", "twin of A01: three times 59", 177, "3 * 59", "3 ENTER 59 *", ("A", "three times 60", 180), ("B", "one", 59), ("C", "180 less 1", 179)),
        *item("PF4T2", "twin of A02: 180 less 65 and 108", 7, "180 - 65 - 108", "180 ENTER 65 - 108 -", ("A", "added", 137), ("B", "180 less both", 43)),
        *item("PF4T3", "twin of B01: 2,325 divided by 11", F((2 * 3 * 5 * 7 * 11 + 15) % 11), "", "", ("A", "nothing", 0), ("B", "as in the example", 1), ("C", "all of it", 15)),
        *item("PF4T4", "one is enough", 1, "", "", ("A", "none is red", 12), ("B", "nothing", 0)),
        *item("PF4T5", "one more than the days", 8, "7 + 1", "7 ENTER 1 +", ("A", "one a day", 7), ("B", "two a day", 14)),
        *item("PF4M1", "mixed review: a third of 240", 80, "30 * 8 / 3", "30 ENTER 8 * 3 /", ("A", "the box", 240), ("B", "half", 120)),
        *item("PF4M2", "mixed review: 6 by 250", 1500, "6 * 25000 / 100", "6 ENTER 25000 * 100 /", ("A", "in centimetres", 150000), ("B", "by 1000", 150)),
        *item("PF4M3", "mixed review: 17 and 8", 15, "SQRT 17 * 17 - 8 * 8", "17 ENTER 17 * 8 ENTER 8 * - SQRT", ("A", "17 less 8", 9), ("B", "no root", 225)),
        *item("PF4M4", "mixed review: 6x + 11 = 2x + 59", F(59 - 11, 6 - 2), "() 59 - 11 > / 4", "59 ENTER 11 - 4 /", ("A", "4x = 70", F(70, 4)))],
    "proof-05": [
        *item("PF5F1", "from before: 4 up, 8 across", F(4, 8), "() 7 - 3 > / () 9 - 1", "7 ENTER 3 - 9 ENTER 1 - /", ("A", "across by up", 2), ("B", "only up", 4)),
        *item("PF5F2", "from before: 90 less 27", 63, "180 - 90 - 27", "180 ENTER 90 - 27 -", ("A", "180 less 27", 153), ("B", "90 and 27", 117)),
        *item("PF5T1", "twin of A02: 8 by 21", 168, "8 * 21", "8 ENTER 21 *", ("A", "13 by 13", 169), ("B", "the way round", 58)),
        *item("PF5T2", "twin of B02: 2 up, 8 across", F(2, 8), "() 4 - 2 > / () 18 - 10", "4 ENTER 2 - 18 ENTER 10 - /", ("A", "the first piece", F(2, 10)), ("B", "across by up", 4)),
        *item("PF5T3", "twin of C01: 196 less 96", 6 * 6 + 8 * 8, "14 * 14 - 4 * 24", "14 ENTER 14 * 4 ENTER 24 * -", ("A", "the large square", 196), ("B", "one triangle", 172)),
        *item("PF5T4", "the first step with the angle sum", 4, "", "", ("A", "congruent", 2), ("B", "the square", 5), ("C", "the pairs", 6)),
        *item("PF5M1", "mixed review: 4 by 8", 32, "4 * 2 * 2 * 2", "4 ENTER 2 * 2 * 2 *", ("A", "twice", 8), ("B", "four times", 16)),
        *item("PF5M2", "mixed review: 2 by 12", 24, "36 / 3 * 2", "36 ENTER 3 / 2 *", ("A", "36 by 3 / 2", 54), ("B", "36 less 1", 35)),
        *item("PF5M3", "mixed review: 41 and 9", 40, "SQRT 41 * 41 - 9 * 9", "41 ENTER 41 * 9 ENTER 9 * - SQRT", ("A", "41 less 9", 32), ("B", "no root", 1600)),
        *item("PF5M4", "mixed review: 9x - 4 = 5x + 32", F(32 + 4, 9 - 5), "() 32 + 4 > / 4", "32 ENTER 4 + 4 /", ("A", "4x = 28", 7)),
        *item("CPG9A", "checkpoint: 121 is 11 by 11", 10, "", "", ("1", "11 fails too", 11), ("2", "the number", 121)),
        *item("CPG9B", "checkpoint: 180 less 110", 70, "180 - 110", "180 ENTER 110 -", ("1", "a square", 90), ("2", "half", 55)),
        *item("CPG9C", "checkpoint: the step that uses the end", 2, "", "", ("1", "alternate angles", 3), ("2", "the last", 5)),
        *item("CPG9D", "checkpoint: 5 and 12", 13, "SQRT 5 * 5 + 12 * 12", "5 ENTER 5 * 12 ENTER 12 * + SQRT", ("1", "5 + 12", 17), ("2", "10 + 12", 22), ("3", "no root", 169)),
        *item("CPG9E", "checkpoint: the well's first number", 5, "10 / 2", "10 ENTER 2 /", ("1", "the third house", 4), ("2", "the second", 10)),
        *item("CPG9F", "checkpoint: 83 less 74", 9, "180 - 74 - 97", "180 ENTER 74 - 97 -", ("1", "added", 157), ("2", "180 less both", 23)),
        *item("CPG9G", "checkpoint: 223 divided by 7", F(223 % 7), "", "", ("1", "nothing", 0), ("2", "all of it", 13)),
        *item("CPG9H", "checkpoint: 3 up, 10 across", F(3, 10), "() 4 - 1 > / () 15 - 5", "4 ENTER 1 - 15 ENTER 5 - /", ("1", "the first piece", F(1, 5)), ("2", "only up", 3))],
}
run("geometry unit 9", EXAMPLES, ITEMS)
