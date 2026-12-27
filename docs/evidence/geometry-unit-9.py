"""geometry-unit-9.py: the values of proof-01 and proof-02, worked out here from fractions and square roots, never from the keys. Every wrong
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


EXAMPLES = {
    "proof-01": {
        "A01": ("the rule at 39, a prime", F(1601)), "A02": ("the rule at 40", F(1681)), "A03": ("its root", root(1681)), "B01": ("the next angle", F(115))},
    "proof-02": {
        "A01": ("the third angle", F(47)), "B01": ("a third of 180", F(60)), "C01": ("three right angles", F(270))},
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
        *item("PF2T1", "twin of A01: the first step that needs the parallel", 2, "", "", ("A", "the straight line", 4), ("B", "the last", 5)),
        *item("PF2T2", "twin of B01: two angles of 60", 120, "2 * 60", "2 ENTER 60 *", ("A", "one triangle", 60), ("B", "a straight line", 180)),
        *item("PF2T3", "the step that uses the last one", 3, "", "", ("A", "the fourth", 4), ("B", "the second", 2), ("C", "the last", 5)),
        *item("PF2T4", "twin of C01: 40 and two right angles", 220, "40 + 90 + 90", "40 ENTER 90 + 90 +", ("A", "180", 180), ("B", "one right angle", 130)),
        *item("PF2M1", "mixed review: 12 and 35", root(1369), "SQRT 12 * 12 + 35 * 35", "12 ENTER 12 * 35 ENTER 35 * + SQRT", ("A", "12 + 35", 47), ("B", "no root", 1369)),
        *item("PF2M2", "mixed review: -10 over 5", -2, "() 2 CHS - 8 > / () 7 - 2", "2 CHS ENTER 8 - 7 ENTER 2 - /", ("A", "the sign", 2), ("B", "only down", -10)),
        *item("PF2M3", "mixed review: 12 by 7", 84, "12 * 7", "12 ENTER 7 *", ("A", "halved", 42), ("B", "the way round", 38)),
        *item("PF2M4", "mixed review: 8x - 3 = 5x + 33", F(33 + 3, 8 - 5), "() 33 + 3 > / 3", "33 ENTER 3 + 3 /", ("A", "3x = 30", 10))],
}
run("geometry unit 9", EXAMPLES, ITEMS)
