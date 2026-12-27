"""geometry-unit-8.py: the values of move-01 to move-05, worked out here from fractions and square roots, never from the keys. Every wrong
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


# move-02: the slope from any two of a line's points, three on one line, the figure with four slopes, the ramp.
slope = lambda p, q: F(q[1] - p[1], q[0] - p[0])
assert {slope((x, 2 * x - 1), (z, 2 * z - 1)) for x in range(9) for z in range(9) if x != z} == {F(2)} and slope((9, 2), (1, 7)) == slope((1, 7), (9, 2)) == F(5, -8)
assert slope((-2, -3), (2, 0)) == slope((2, 0), (10, 6)) == F(3, 4) and [slope(*s) for s in (((0, 0), (6, 3)), ((2, 4), (8, 7)), ((6, 3), (8, 7)), ((0, 0), (2, 4)))] == [F(1, 2)] * 2 + [F(2)] * 2
assert 2.9 < (1200 ** 2 + 84 ** 2) ** 0.5 - 1200 < 3 and 290 < 17.5 / 0.06 < 300
fix4 = lambda x: F(round(x * 10 ** 4), 10 ** 4)


# move-03: a slide, three folds (each keeps every length), the square on the diagonal, the way by the shore by trying every hundredth of a step, the exercises.
slide = lambda p, a, b: (p[0] + a, p[1] + b)
upright = lambda p, k: (2 * k - p[0], p[1])
level = lambda p, k: (p[0], 2 * k - p[1])
swap = lambda p: (p[1], p[0])
square = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
T, S = [(-5, 1), (-1, 2), (-3, 6)], [(2, 6), (-4, 3), (-1, 7)]
assert [slide(p, 7, -8) for p in T] == [(2, -7), (6, -6), (4, -2)] and [upright(p, 1) for p in T] == [(7, 1), (3, 2), (5, 6)] and upright((-5, 1), 0) == (5, 1) and level((-5, 1), 0) == (-5, -1)
assert [swap(p) for p in S] == [(6, 2), (3, -4), (7, -1)] and square((2, 6), (-4, 3)) == square((6, 2), (3, -4)) == 45 and slide((-135, 260), 480, -375) == (345, -115)
assert {square((2, 6), (2, 2)), square((2, 2), (6, 2)), square((6, 2), (6, 6)), square((6, 6), (2, 6))} == {16}
for move in (lambda p: slide(p, 7, -8), lambda p: upright(p, 1), lambda p: level(p, 0), swap):
    assert all(square(move(p), move(q)) == square(p, q) for p in T + S for q in T + S)
way = lambda a, x, b, t: (t * t + a * a) ** 0.5 + ((x - t) ** 2 + b * b) ** 0.5
for a, x, b, at, length in ((3, 12, 6, 4, 15), (9, 16, 3, 12, 20)):
    assert min((way(a, x, b, t / 100), t) for t in range(100 * x + 1))[1] == 100 * at and abs(way(a, x, b, at) - length) < 1e-9 and F(a, at) == F(b, x - at)
turned = lambda a, b, c: (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
E1 = [(1, 1), (4, 2), (2, 5)]
assert [level(p, 0) for p in E1] == [(1, -1), (4, -2), (2, -5)] and turned(*E1) > 0 > turned(*[level(p, 0) for p in E1]) and all(upright((x, 0), 3)[0] == 6 - x for x in range(-9, 9))


# move-04: quarter turns about any point (each keeps every length and makes a right angle), the squares from one side, slopes at a right angle.
left = lambda p, c=(0, 0): (c[0] - (p[1] - c[1]), c[1] + (p[0] - c[0]))
right = lambda p, c=(0, 0): (c[0] + (p[1] - c[1]), c[1] - (p[0] - c[0]))
assert left((5, 2)) == (-2, 5) and left((-4, 3)) == (-3, -4) and left((4, -3)) == (3, 4) and right((5, 2)) == (2, -5) and left(left((5, 2))) == right(right((5, 2))) == (-5, -2) and right((-4, 3)) == (3, 4) and left((3, 4)) == (-4, 3)
assert left((7, 3), (2, 1)) == (0, 6) and left((120, 45), (80, 30)) == (65, 70) and square((5, 2), (-2, 5)) == 58 == 2 * 29
for p in T + S:
    assert left(right(p, (2, 1)), (2, 1)) == p and square(p, left(p, (2, 1))) == 2 * square(p, (2, 1)) and all(square(left(p), left(q)) == square(p, q) for q in T + S)
for a, b, c, d in (((1, 2), (5, 4), (3, 8), (-1, 6)), ((35, 20), (95, 45), (70, 105), (10, 80)), ((1, 2), (9, 5), (6, 13), (-2, 10))):
    assert right(a, b) == c and left(b, a) == d and square(a, b) == square(b, c) == square(c, d) == square(d, a) and square(a, c) == square(b, d) and slope(a, b) * slope(b, c) == -1
assert slope((-2, -1), (6, 3)) == F(1, 2) and slope((6, 3), (3, 9)) == -2


# move-05: two folds make a slide or a half turn, the order, the twofold triangle, the exercises (the one point that stays, among all on the grid).
for p in T + S:
    assert upright(upright(p, -3), 1) == slide(p, 8, 0) and level(upright(p, 0), 0) == left(left(p)) and upright(swap(p), 0) == left(p) and swap(upright(p, 0)) == right(p)
    assert all(upright(upright(p, a), b)[0] == p[0] + 2 * b - 2 * a for a in range(-9, 9) for b in range(-9, 9))
assert [upright(p, -3) for p in ((-6, 1), (-4, 2), (-5, 5))] == [(0, 1), (-2, 2), (-1, 5)] and upright((40, 0), 100)[0] == 160 and upright((160, 0), 250)[0] == 340
assert left(slide((3, 1), 4, 0)) == (-1, 7) and slide(left((3, 1)), 4, 0) == (3, 3) and slide(left((6, 2)), 9, 3) == (7, 9) and left(slide((6, 2), 9, 3)) == (-5, 15) and square((1, 2), (5, 5)) == 25 and square((2, 4), (10, 10)) == 100
assert [(x, y) for x in range(-9, 10) for y in range(-9, 10) if slide(left((x, y)), 6, 0) == (x, y)] == [(3, 3)] and (12 - 3) * (9 - 3) == 54 == 9 * (4 - 1) * (3 - 1)


EXAMPLES = {
    "move-01": {
        "A01": ("the lantern, across", F(300)), "A02": ("the lantern, up", F(215)), "B01": ("the middle of -5 and 8", F(3, 2)), "C01": ("a third of the way, across", F(-1)), "D01": ("the fourth corner, across", F(3))},
    "move-02": {
        "A01": ("the road, up for each metre across", F(84, 1200)), "B01": ("from (3, 2) to (9, 5)", slope((3, 2), (9, 5))), "C01": ("from (1, 7) to (9, 2)", slope((1, 7), (9, 2))),
        "D01": ("from B to C", F(3, 4)), "E01": ("exercise 1: the stair", F(625, 10)), "E02": ("exercise 1: the ramp", fix4(F(1750, 6))), "E03": ("exercise 3: the road on the ground", fix4((1200 ** 2 + 84 ** 2) ** 0.5))},
    "move-03": {
        "A01": ("the buoy, across", F(345)), "A02": ("the buoy, up", F(-115)), "B01": ("-5 folded over 1", F(7)), "C01": ("from A to B", fix4(45 ** 0.5)), "D01": ("the shortest way", root(225)), "E01": ("exercise 3", root(400))},
    "move-04": {
        "A01": ("the square on the third side", F(58)), "B01": ("the gate's end, across", F(65)), "B02": ("the gate's end, up", F(70)), "C01": ("the post, across", F(70)), "C02": ("the post, up", F(105)),
        "D01": ("at a right angle to 0.8", F(-5, 4)), "E01": ("exercise 3: the side", root(4225))},
    "move-05": {
        "A01": ("the boat after the first fold", F(160)), "A02": ("the boat after the second", F(340)), "B01": ("turned, then slid", F(3)), "C01": ("the side, twice as long", root(100))},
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
    "move-02": [
        *item("MV2F1", "from before: 6 over 50", 12, "6 / 50 * 100", "6 ENTER 50 / 100 *", ("A", "as a decimal", F(12, 100))),
        *item("MV2F2", "from before: 4 and 5 by 3", 19, "4 + 5 * 3", "4 ENTER 5 ENTER 3 * +", ("A", "5 * 3", 15), ("B", "7 * 5", 35)),
        *item("MV2T1", "twin of A01: 45 over 300", 15, "45 / 300 * 100", "45 ENTER 300 / 100 *", ("A", "as a decimal", F(15, 100))),
        *item("MV2T2", "twin of B01: 4 over 5", F(4, 5), "() 7 - 3 > / () 6 - 1", "7 ENTER 3 - 6 ENTER 1 - /", ("A", "5 over 4", F(5, 4)), ("B", "only up", 4)),
        *item("MV2T3", "twin of C01: -6 over 10", F(-6, 10), "() 3 - 9 > / () 12 - 2", "3 ENTER 9 - 12 ENTER 2 - /", ("A", "the sign", F(6, 10)), ("B", "only down", -6)),
        *item("MV2T4", "twin of D01: 4 and 10 by a half", 9, "4 + 10 * 0.5", "4 ENTER 10 ENTER 0.5 * +", ("A", "4 + 2", 6), ("B", "4 + 10", 14)),
        *item("MV2M1", "mixed review: half of 8", 4, "() 7 CHS + 15 > / 2", "7 CHS ENTER 15 + 2 /", ("A", "half of 22", 11), ("B", "not halved", 8)),
        *item("MV2M2", "mixed review: 4 thirds of 3375", 4500, "15 * 15 * 15 / 3 * 4", "15 ENTER 15 * 15 * 3 / 4 *", ("A", "half a ball", 2250), ("B", "the surface", 900)),
        *item("MV2M3", "mixed review: 180 less 115", 65, "180 - 47 - 68", "180 ENTER 47 - 68 -", ("A", "47 + 68", 115)),
        *item("MV2M4", "mixed review: 9x - 6 = 5x + 50", F(50 + 6, 9 - 5), "() 50 + 6 > / 4", "50 ENTER 6 + 4 /", ("A", "4x = 44", 11))],
    "move-03": [
        *item("MV3F1", "from before: 9 and 40", root(1681), "SQRT 9 * 9 + 40 * 40", "9 ENTER 9 * 40 ENTER 40 * + SQRT", ("A", "9 + 40", 49), ("B", "no root", 1681)),
        *item("MV3F2", "from before: 8 to 0, and 4 more", 12, "8 + 4", "8 ENTER 4 +", ("A", "4 for -4", 4)),
        *item("MV3T1", "twin of A02: 9 - 15", -6, "9 - 15", "9 ENTER 15 -", ("A", "up", 24), ("B", "-4 + 11", 7)),
        *item("MV3T2", "twin of B01: -4 over 3", 10, "3 + () 3 - 4 CHS", "3 ENTER 3 ENTER 4 CHS - +", ("A", "over 0", 4), ("B", "only the distance", 7)),
        *item("MV3T3", "twin of C01: (7, -2) swapped", -2, "", "", ("A", "the sign", 2), ("B", "over the y axis", -7)),
        *item("MV3T4", "twin of D01: 24 across and 7 down", root(625), "SQRT 24 * 24 + 7 * 7", "24 ENTER 24 * 7 ENTER 7 * + SQRT", ("A", "24 + 7", 31), ("B", "no root", 625)),
        *item("MV3M1", "mixed review: -6 over 4", F(-3, 2), "() 3 - 9 > / () 5 - 1", "3 ENTER 9 - 5 ENTER 1 - /", ("A", "the sign", F(3, 2)), ("B", "only down", -6)),
        *item("MV3M2", "mixed review: a third of 81 by 4", 108, "9 * 9 * 4 / 3", "9 ENTER 9 * 4 * 3 /", ("A", "the cylinder", 324), ("B", "half", 162)),
        *item("MV3M3", "mixed review: half of 146", 73, "() 180 - 34 > / 2", "180 ENTER 34 - 2 /", ("A", "both", 146)),
        *item("MV3M4", "mixed review: 7x + 4 = 3x + 48", F(48 - 4, 7 - 3), "() 48 - 4 > / 4", "48 ENTER 4 - 4 /", ("A", "4x = 52", 13))],
    "move-04": [
        *item("MV4F1", "from before: 7 below", -7, "", "", ("A", "over the y axis", 7)),
        *item("MV4F2", "from before: 8 over 5", F(8, 5), "() 10 - 2 > / () 6 - 1", "10 ENTER 2 - 6 ENTER 1 - /", ("A", "5 over 8", F(5, 8)), ("B", "only up", 8)),
        *item("MV4T1", "twin of A01: (8, 3) to (-3, 8)", -3, "", "", ("A", "to the right", 3), ("B", "a half turn", -8)),
        *item("MV4T2", "twin of B02: 6 up from 2", 8, "2 + () 10 - 4", "2 ENTER 10 ENTER 4 - +", ("A", "to the right", -4), ("B", "only the steps", 6)),
        *item("MV4T3", "twin of C02: 3 to the left of 9", 6, "9 - () 5 - 2", "9 ENTER 5 ENTER 2 - -", ("A", "the right side", 12), ("B", "from A", -2)),
        *item("MV4T4", "twin of D01: at a right angle to 5", F(-1, 5), "1 CHS / 5", "1 CHS ENTER 5 /", ("A", "only turned over", F(1, 5)), ("B", "only the sign", -5)),
        *item("MV4M1", "mixed review: 21 across and 20 down", root(841), "SQRT 21 * 21 + 20 * 20", "21 ENTER 21 * 20 ENTER 20 * + SQRT", ("A", "21 + 20", 41), ("B", "no root", 841)),
        *item("MV4M2", "mixed review: the root of 144", root(144), "SQRT 144", "144 SQRT", ("A", "half", 72), ("B", "across", 24)),
        *item("MV4M3", "mixed review: 2 + 11 - 5", 8, "2 + 11 - 5", "2 ENTER 11 + 5 -", ("A", "B to C", 6), ("B", "11 + 3", 14)),
        *item("MV4M4", "mixed review: 6x - 8 = 2x + 52", F(52 + 8, 6 - 2), "() 52 + 8 > / 4", "52 ENTER 8 + 4 /", ("A", "4x = 44", 11))],
    "move-05": [
        *item("MV5F1", "from before: 2 over 6", 10, "6 + () 6 - 2", "6 ENTER 6 ENTER 2 - +", ("A", "over 0", -2), ("B", "only the distance", 4)),
        *item("MV5F2", "from before: (7, 4) to (-4, 7)", -4, "", "", ("A", "to the right", 4), ("B", "a half turn", -7)),
        *item("MV5T1", "twin of A02: 3 and twice 6", 15, "3 + 2 * () 10 - 4", "3 ENTER 2 ENTER 10 ENTER 4 - * +", ("A", "the first fold", 5), ("B", "the other order", -9)),
        *item("MV5T2", "twin of B01: -2 and 9", 7, "2 CHS + 9", "2 CHS ENTER 9 +", ("A", "slid first", -5), ("B", "to the right", 11), ("C", "no slide", -2)),
        *item("MV5T3", "twin of C01: 7 by 4", 28, "7 * 4", "7 ENTER 4 *", ("A", "7 + 4", 11), ("B", "by 16", 112)),
        *item("MV5M1", "mixed review: 8 by 2.5", 20, "15 / 6 * 8", "15 ENTER 6 / 8 *", ("A", "8 + 9", 17)),
        *item("MV5M2", "mixed review: half of 20 by 6", 60, "() 7 + 13 > * 6 / 2", "7 ENTER 13 + 6 * 2 /", ("A", "not halved", 120), ("B", "7 * 6", 42)),
        *item("MV5M3", "mixed review: half of 128", 64, "128 / 2", "128 ENTER 2 /", ("A", "twice", 256), ("B", "the same", 128)),
        *item("MV5M4", "mixed review: 10x - 9 = 4x + 57", F(57 + 9, 10 - 4), "() 57 + 9 > / 6", "57 ENTER 9 + 6 /", ("A", "6x = 48", 8)),
        *item("CPG8A", "checkpoint: half of -8", -4, "() 13 CHS + 5 > / 2", "13 CHS ENTER 5 + 2 /", ("1", "half of 18", 9), ("2", "not halved", -8)),
        *item("CPG8B", "checkpoint: 1 + 12 - 4", 9, "1 + 12 - 4", "1 ENTER 12 + 4 -", ("1", "B to C", 8), ("2", "12 + 3", 15)),
        *item("CPG8C", "checkpoint: 10 over 4", F(5, 2), "() 13 - 3 > / () 6 - 2", "13 ENTER 3 - 6 ENTER 2 - /", ("1", "4 over 10", F(2, 5)), ("2", "only up", 10)),
        *item("CPG8D", "checkpoint: 1 and 4 by 3", 13, "1 + 4 * 3", "1 ENTER 4 ENTER 3 * +", ("1", "4 * 3", 12), ("2", "3 * 6", 18)),
        *item("CPG8E", "checkpoint: 2 over 5", 8, "5 + () 5 - 2", "5 ENTER 5 ENTER 2 - +", ("1", "over 0", -2), ("2", "only the distance", 3)),
        *item("CPG8F", "checkpoint: 15 across and 8 down", root(289), "SQRT 15 * 15 + 8 * 8", "15 ENTER 15 * 8 ENTER 8 * + SQRT", ("1", "15 + 8", 23), ("2", "no root", 289)),
        *item("CPG8G", "checkpoint: (9, 6) to (-6, 9)", -6, "", "", ("1", "to the right", 6), ("2", "a half turn", -9)),
        *item("CPG8H", "checkpoint: at a right angle to 4", F(-1, 4), "1 CHS / 4", "1 CHS ENTER 4 /", ("1", "only turned over", F(1, 4)), ("2", "only the sign", -4))],
}
run("geometry unit 8", EXAMPLES, ITEMS)
