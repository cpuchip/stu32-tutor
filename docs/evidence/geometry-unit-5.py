"""geometry-unit-5.py: the values of circ-01 to circ-05, worked out here from Python's own pi and square roots, never from the keys. The table of polygons
is worked out twice, by halving arcs and by sine and tangent. Every wrong answer comes from what the slip does. unit_vectors.py writes the
vectors (run it from the repository's root; `--check` compares and writes nothing)."""
import math
import os
import re
import sys
from fractions import Fraction as F
from math import isqrt, pi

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


# circ-01: the table, by halving arcs with Pythagoras and by sine and tangent; Archimedes' two numbers; the cup; the rope.
side, rows = 1.0, []
for n in (6, 12, 24, 48, 96):
    height = math.sqrt(1 - side * side / 4)
    rows.append((n, f"{n * side / 2:.4f}", f"{n * side / 2 / height:.4f}"))
    assert rows[-1][1:] == (f"{n * math.sin(pi / n):.4f}", f"{n * math.tan(pi / n):.4f}") and n * side / 2 < pi < n * side / 2 / height
    side = math.sqrt(side * side / 4 + (1 - height) ** 2)
text = open(os.path.join(HERE, "circ-01-round-and-across", "lesson.md"), encoding="utf-8").read()
assert re.findall(r"^\| (\d+) \| (\d\.\d{4}) \| (\d\.\d{4}) \|$", text, re.M) == [(str(n), a, b) for n, a, b in rows]
assert 3 + F(10, 71) < F(pi) < 3 + F(1, 7) == F(22, 7) and 6 * 60 == 360 and f"{25.1 / 8.1:.2f} {25.1 / 7.9:.2f}" == "3.10 3.18"
assert abs(2 * pi * 7 - 2 * pi * 6 - 2 * pi) < 1e-12 and str(pi)[:7] == "3.14159"
half = math.sqrt(1 - 0.25)
assert f"{3 / 0.8660:.2f}" == "3.46" == rows[0][2][:4]
assert f"{math.sqrt(10 * 10 - 5 * 5):.3f}" == "8.660" and f"{half:.4f}" == "0.8660"

def typed(v):
    v = F(v)
    return f"{float(abs(v)):.10g}" + (" CHS" if v < 0 else "")


def item(iid, what, value, alg, rpn, *slips):
    """An item's rows: the answer typed, its working (none if alg is ""), and each slip (letter, what, value), typed as the learner would."""
    v = F(value)
    rows = [(iid, what + ", typed", typed(v), typed(v), v)] + ([(iid + "W", "its working", alg, rpn, v)] if alg else [])
    return rows + [(iid + n, "slip: " + w, typed(x), typed(x), F(x)) for n, w, x in slips]


# circ-02: between 2 and 4 squares; the shut-in areas; the pizzas; the ring; the same rope round a square and a circle.
for n, a, b in rows:
    inner, outer = n * math.sin(pi / n) * math.cos(pi / n), n * math.tan(pi / n)
    assert inner < pi < outer and 2 < pi < 4
assert pi * 15 * 15 > 2 * pi * 10 * 10 and 25 - 9 == 16 and pi * 16 > 50 and (20 / 4) ** 2 == 25 and 6.5 < pi * (10 / pi) ** 2 - 25 < 7

# circ-03: shares; the arc and the slice agree; Eratosthenes.
assert 5 * 72 == 360 and f"{20 * pi:.2f}" == "62.83" and F(40, 360) == F(1, 9) and abs(9 * pi - 2 * pi * 9 / 9 * 9 / 2) < 1e-12
assert F(72, 10) * 50 == 360 and 50 * 5000 == 250000 and 25 * 6 == 150 and abs(20 * pi * 150 / 360 * 12 / 10 - 10 * pi) < 1e-12


# circ-04: the angle at the edge against the one at the centre, from coordinates: C all along the far side and on the short way, a ship inside
# the circle and outside; the bridge over the lake.
def seen(p, a, b):
    """The angle at p between the directions to a and b, in degrees."""
    u, v = math.atan2(a[1] - p[1], a[0] - p[0]), math.atan2(b[1] - p[1], b[0] - p[0])
    d = abs(math.degrees(u - v)) % 360
    return min(d, 360 - d)


def rim(t, r=1):
    """The point at t degrees clockwise from the top, r from the centre."""
    return r * math.sin(math.radians(t)), r * math.cos(math.radians(t))


for centre in (84, 100, 110, 134, 180):
    a, b = rim(180 + centre / 2), rim(180 - centre / 2)
    assert abs(seen((0, 0), a, b) - centre) < 1e-9
    for t in range(-int(180 - centre / 2) + 1, int(180 - centre / 2)):
        assert abs(seen(rim(t), a, b) - centre / 2) < 1e-9 and seen(rim(t, 0.98), a, b) > centre / 2 > seen(rim(t, 1.02), a, b), (centre, t)
    if centre < 180:
        assert abs(seen(rim(183), a, b) - (360 - centre) / 2) < 1e-9
assert abs(2 * 400 * math.sin(math.radians(30)) - 400) < 1e-9


# circ-05: the tangent from coordinates (it touches, and OT is the shortest way), two tangents, the horizon and the 8% for the air.
def tangent(r, d):
    """The length from a point d from the centre to where its tangent touches a circle of radius r: every other point of that line lies outside."""
    a = math.acos(r / d)
    t, p = (r * math.cos(a), r * math.sin(a)), (d, 0)
    for k in range(-40, 81):
        q = t[0] + (p[0] - t[0]) * k / 40, t[1] + (p[1] - t[1]) * k / 40
        assert (k == 0) or math.hypot(*q) > r
    assert abs(t[0] * (p[0] - t[0]) + t[1] * (p[1] - t[1])) < 1e-6 * r * d
    return math.dist(t, p)


def far(up, radius=6371):
    """To the horizon from up kilometres above a ball, exact under the root."""
    x = F(up)
    return math.sqrt(2 * radius * x + x * x)


assert [round(tangent(*v), 9) for v in ((5, 13), (20, 29), (8, 17), (60, 61))] == [12, 21, 15, 11] and 13 - 5 == 8
assert 14 < far(10) / far(F("0.05")) < 14.5 and 10 / 0.05 == 200


EXAMPLES = {
    "circ-01": {
        "A01": ("OM: a radius of 1 and half a side", fix4(half)), "A02": ("MP: what is left of the radius", fix4(1 - half)),
        "A03": ("a side of the 12", fix4(math.sqrt(0.25 + (1 - half) ** 2))), "A04": ("6 sides of the 12", fix4(6 * math.sqrt(0.25 + (1 - half) ** 2))),
        "B01": ("the rope: 8 across", fix4(8 * pi)), "C01": ("the tree: 44 round", fix4(44 / pi)), "D01": ("the wheel: 100 over 0.7 pi", fix4(100 / (0.7 * pi))),
        "E01": ("exercise 1: 1.2 across", fix4(1.2 * pi)), "E02": ("exercise 2: 22 over 7", fix4(22 / 7)), "E03": ("exercise 3: 2 pi", fix4(2 * pi))},
    "circ-02": {
        "A01": ("the grass: radius 5", fix4(25 * pi)), "B01": ("one pizza of 30", fix4(225 * pi)), "B02": ("two of 20", fix4(200 * pi)), "C01": ("the path: 16 pi", fix4(16 * pi)),
        "D01": ("the rope for 50", fix4(math.sqrt(50 / pi))), "E01": ("exercise 1: radius 0.6", fix4(0.36 * pi)), "E02": ("exercise 2: the radius", fix4(10 / pi)),
        "E03": ("exercise 2: the area", fix4(100 / pi)), "E04": ("exercise 3: half of 2.25 pi", fix4(2.25 * pi / 2))},
    "circ-03": {
        "A01": ("the arc: a fifth of 20 pi", fix4(4 * pi)), "B01": ("the red light: a ninth of 81 pi", fix4(9 * pi)), "B02": ("half of 5 by 8", F(20)),
        "C01": ("the angle: 5 of 20 pi", fix4(1800 / (20 * pi))), "D01": ("the Earth: 50 times 800", F(40000)), "E01": ("exercise 1: 10 pi", fix4(10 * pi)),
        "E02": ("exercise 2: an eighth of 225 pi", fix4(225 * pi / 8)), "E03": ("exercise 3: 40,000 over 360", fix4(40000 / 360))},
    "circ-04": {
        "A01": ("half of 110", F(55)), "B01": ("over a diameter: beside 28", F(62)), "C01": ("at the lights: 180 less 84, halved", F(48)),
        "E01": ("exercise 1: half of 250", F(125)), "E02": ("exercise 2: 6.76 less 1", F(12, 5)), "E03": ("exercise 3: 180 less 60, halved", F(60))},
    "circ-05": {
        "A01": ("the tangent: 169 less 25", F(12)), "B01": ("at the centre: 360 less 180 less 50", F(130)), "C01": ("the horizon from 50 m", fix4(far(F("0.05")))),
        "E01": ("exercise 1: from 1.7 m", fix4(far(F("0.0017")))), "E02": ("exercise 2: from 10 km", fix4(far(10))), "E03": ("exercise 3: 180 less 38, halved", F(71))},
}


ITEMS = {
    "circ-01": [
        *item("CI1F1", "from before: 9 and 40", root(81 + 1600), "SQRT 9 * 9 + 40 * 40", "9 ENTER 9 * 40 ENTER 40 * + SQRT", ("A", "9 + 40", 49), ("B", "no root", 1681)),
        *item("CI1F2", "from before: an equilateral triangle", F(180, 3), "180 / 3", "180 ENTER 3 /", ("A", "a right angle", 90)),
        *item("CI1T1", "twin of B01: radius 6, times pi", 12, "2 * 6", "2 ENTER 6 *", ("A", "the radius", 6), ("B", "6 * 6", 36)),
        *item("CI1T2", "twin of C01: 30 times pi round", F(30, 2), "30 / 2", "30 ENTER 2 /", ("A", "the diameter", 30), ("B", "2 * 30", 60)),
        *item("CI1T3", "twin of D01: 15 turns of 0.6", 15 * F(6, 10), "0.6 * 15", "0.6 ENTER 15 *", ("A", "15 / 0.6", 25), ("B", "2 * 0.6 * 15", 18)),
        *item("CI1M1", "mixed review: half of 13 by 8", F(13 * 8, 2), "13 * 8 / 2", "13 ENTER 8 * 2 /", ("A", "not halved", 104)),
        *item("CI1M2", "mixed review: 55 over 11, twice", F(2 * 55, 11), "2 * 55 / () 4 + 7 >", "2 ENTER 55 * 4 ENTER 7 + /", ("A", "55 / 11", 5)),
        *item("CI1M3", "mixed review: over 35 and 35", 180 - 70, "180 - 35 - 35", "180 ENTER 35 - 35 -", ("A", "180 - 35", 145)),
        *item("CI1M4", "mixed review: 6x - 5 = 2x + 27", F(27 + 5, 6 - 2), "() 27 + 5 > / 4", "27 ENTER 5 + 4 /", ("A", "4x = 22", F(22, 4)))],
    "circ-02": [
        *item("CI2F1", "from before: radius 11, times pi", 22, "2 * 11", "2 ENTER 11 *", ("A", "the radius", 11), ("B", "11 * 11", 121)),
        *item("CI2F2", "from before: half of 15 by 6", F(15 * 6, 2), "15 * 6 / 2", "15 ENTER 6 * 2 /", ("A", "not halved", 90)),
        *item("CI2T1", "twin of A01: radius 9, times pi", 81, "9 * 9", "9 ENTER 9 *", ("A", "2 * 9", 18), ("B", "18 * 18", 324)),
        *item("CI2T2", "twin of B01: 3 times the radius", 9, "3 * 3", "3 ENTER 3 *", ("A", "3 times", 3), ("B", "3 + 3", 6)),
        *item("CI2T3", "twin of C01: 8 and 5, times pi", 64 - 25, "8 * 8 - 5 * 5", "8 ENTER 8 * 5 ENTER 5 * -", ("A", "3 * 3", 9), ("B", "64 + 25", 89)),
        *item("CI2T4", "twin of D01: 144 times pi", 2 * root(144), "2 * SQRT 144", "144 ENTER SQRT 2 *", ("A", "the radius", 12), ("B", "144 / 2", 72)),
        *item("CI2M1", "mixed review: 26 times pi round", F(26, 2), "26 / 2", "26 ENTER 2 /", ("A", "the diameter", 26), ("B", "2 * 26", 52)),
        *item("CI2M2", "mixed review: 6 and 11, height 4", F(17 * 4, 2), "() 6 + 11 > * 4 / 2", "6 ENTER 11 + 4 * 2 /", ("A", "not halved", 68), ("B", "6 * 11 * 4", 264), ("C", "6 + 11 * 4 / 2", 28)),
        *item("CI2M3", "mixed review: 37 and 12", root(1369 - 144), "SQRT 37 * 37 - 12 * 12", "37 ENTER 37 * 12 ENTER 12 * - SQRT", ("A", "37 - 12", 25), ("B", "no root", 1225)),
        *item("CI2M4", "mixed review: beside 127", 180 - 127, "180 - 127", "180 ENTER 127 -", ("A", "taken as equal", 127))],
    "circ-03": [
        *item("CI3F1", "from before: radius 7, times pi", 49, "7 * 7", "7 ENTER 7 *", ("A", "2 * 7", 14), ("B", "14 * 14", 196)),
        *item("CI3F2", "from before: radius 14, times pi", 28, "2 * 14", "2 ENTER 14 *", ("A", "the radius", 14), ("B", "14 * 14", 196)),
        *item("CI3T1", "twin of A01: 60 of 360, of 90", F(60 * 90, 360), "60 / 360 * 90", "60 ENTER 360 / 90 *", ("A", "90 * 360 / 60", 540), ("B", "90 - 15", 75)),
        *item("CI3T2", "twin of B01: 100 of 360, of 36", F(100 * 36, 360), "100 / 360 * 6 * 6", "100 ENTER 360 / 6 * 6 *", ("A", "6 * 6", 36), ("B", "36 - 10", 26)),
        *item("CI3T3", "twin of B02: half of 7 by 12", F(7 * 12, 2), "7 * 12 / 2", "7 ENTER 12 * 2 /", ("A", "not halved", 84)),
        *item("CI3T4", "twin of C01: 10 of 48", F(360 * 10, 48), "360 * 10 / 48", "360 ENTER 10 * 48 /", ("A", "360 - 75", 285), ("B", "360 * 48 / 10", 1728)),
        *item("CI3T5", "twin of D01: 40 times 300", F(360, 9) * 300, "360 / 9 * 300", "360 ENTER 9 / 300 *", ("A", "9 * 300", 2700), ("B", "20 * 300", 6000)),
        *item("CI3M1", "mixed review: 10 and 4, times pi", 100 - 16, "10 * 10 - 4 * 4", "10 ENTER 10 * 4 ENTER 4 * -", ("A", "6 * 6", 36), ("B", "100 + 16", 116)),
        *item("CI3M2", "mixed review: 21 and 28", root(441 + 784), "SQRT 21 * 21 + 28 * 28", "21 ENTER 21 * 28 ENTER 28 * + SQRT", ("A", "21 + 28", 49), ("B", "no root", 1225)),
        *item("CI3M3", "mixed review: beside 47 and 68", 180 - 47 - 68, "180 - 47 - 68", "180 ENTER 47 - 68 -", ("A", "47 + 68", 115)),
        *item("CI3M4", "mixed review: 8x - 9 = 5x + 24", F(24 + 9, 8 - 5), "() 24 + 9 > / 3", "24 ENTER 9 + 3 /", ("A", "3x = 15", 5))],
    "circ-04": [
        *item("CI4F1", "from before: 34 and 34", 68, "2 * 34", "2 ENTER 34 *", ("A", "180 - 68", 112), ("B", "one of them", 34)),
        *item("CI4F2", "from before: top angle 52", F(180 - 52, 2), "() 180 - 52 > / 2", "180 ENTER 52 - 2 /", ("A", "not halved", 128), ("B", "the top angle", 52)),
        *item("CI4T1", "twin of A01: half of 134", F(134, 2), "134 / 2", "134 ENTER 2 /", ("A", "doubled", 268), ("B", "the same", 134), ("C", "180 - 134", 46)),
        *item("CI4T2", "twin of B01: beside 19", 90 - 19, "180 - 90 - 19", "180 ENTER 90 - 19 -", ("A", "180 - 19", 161), ("B", "90 + 19", 109)),
        *item("CI4T3", "twin of C01: danger angle 39", 2 * 39, "2 * 39", "2 ENTER 39 *", ("A", "the same", 39), ("B", "at a light: (180 - 78) / 2", 51), ("C", "39 / 2", F(39, 2))),
        *item("CI4M1", "mixed review: 30 of 360, of 84", F(30 * 84, 360), "30 / 360 * 84", "30 ENTER 360 / 84 *", ("A", "84 / 30", F(84, 30)), ("B", "84 - 7", 77)),
        *item("CI4M2", "mixed review: 121 times pi", 2 * root(121), "2 * SQRT 121", "121 ENTER SQRT 2 *", ("A", "the radius", 11), ("B", "121 / 2", F(121, 2))),
        *item("CI4M3", "mixed review: 117 less 48", 117 - 48, "117 - 48", "117 ENTER 48 -", ("A", "117 + 48", 165), ("B", "180 - 117", 63)),
        *item("CI4M4", "mixed review: 7x + 6 = 4x + 33", F(33 - 6, 7 - 4), "() 33 - 6 > / 3", "33 ENTER 6 - 3 /", ("A", "3x = 39", 13))],
    "circ-05": [
        *item("CI5F1", "from before: 20 and 12", root(400 - 144), "SQRT 20 * 20 - 12 * 12", "20 ENTER 20 * 12 ENTER 12 * - SQRT", ("A", "20 - 12", 8), ("B", "no root", 256)),
        *item("CI5F2", "from before: half of 96", 48, "96 / 2", "96 ENTER 2 /", ("A", "doubled", 192), ("B", "the same", 96)),
        *item("CI5T1", "twin of A01: 29 and 20", root(841 - 400), "SQRT 29 * 29 - 20 * 20", "29 ENTER 29 * 20 ENTER 20 * - SQRT", ("A", "29 - 20", 9), ("B", "no root", 441)),
        *item("CI5T2", "twin of B01: beside 72", 360 - 180 - 72, "360 - 2 * 90 - 72", "360 ENTER 2 ENTER 90 * - 72 -", ("A", "the same", 72), ("B", "360 - 72", 288)),
        *item("CI5T3", "twin of C01: 61 and 60", root(3721 - 3600), "SQRT 61 * 61 - 60 * 60", "61 ENTER 61 * 60 ENTER 60 * - SQRT", ("A", "61 - 60", 1), ("B", "no root", 121)),
        *item("CI5M1", "mixed review: 13 by 7", 91, "13 * 7", "13 ENTER 7 *", ("A", "13 * 9", 117), ("B", "halved", F(91, 2))),
        *item("CI5M2", "mixed review: 8 across, 6 up", root(64 + 36), "SQRT 8 * 8 + 6 * 6", "8 ENTER 8 * 6 ENTER 6 * + SQRT", ("A", "8 + 6", 14), ("B", "no root", 100)),
        *item("CI5M3", "mixed review: 5(x - 3) = 50", F(50, 5) + 3, "50 / 5 + 3", "50 ENTER 5 / 3 +", ("A", "10 - 3", 7), ("B", "5x = 53", F(53, 5))),
        *item("CI5M4", "mixed review: half of 17 by 8", F(17 * 8, 2), "17 * 8 / 2", "17 ENTER 8 * 2 /", ("A", "not halved", 136)),
        *item("CPG5A", "checkpoint: radius 7", 14, "2 * 7", "2 ENTER 7 *", ("1", "the radius", 7), ("2", "7 * 7", 49)),
        *item("CPG5B", "checkpoint: 12 across", 36, "6 * 6", "6 ENTER 6 *", ("1", "12 * 12", 144), ("2", "the circumference", 12)),
        *item("CPG5C", "checkpoint: 81 times pi", 2 * root(81), "2 * SQRT 81", "81 ENTER SQRT 2 *", ("1", "the radius", 9), ("2", "no root", 81)),
        *item("CPG5D", "checkpoint: 7 and 4", 49 - 16, "7 * 7 - 4 * 4", "7 ENTER 7 * 4 ENTER 4 * -", ("1", "3 * 3", 9), ("2", "49 + 16", 65)),
        *item("CPG5E", "checkpoint: 40 of 360, of 72", F(40 * 72, 360), "40 / 360 * 72", "40 ENTER 360 / 72 *", ("1", "72 / 40", F(72, 40)), ("2", "72 - 8", 64)),
        *item("CPG5F", "checkpoint: half of 118", 59, "118 / 2", "118 ENTER 2 /", ("1", "the same", 118), ("2", "doubled", 236)),
        *item("CPG5G", "checkpoint: beside 37", 90 - 37, "180 - 90 - 37", "180 ENTER 90 - 37 -", ("1", "180 - 37", 143)),
        *item("CPG5H", "checkpoint: 17 and 8", root(289 - 64), "SQRT 17 * 17 - 8 * 8", "17 ENTER 17 * 8 ENTER 8 * - SQRT", ("1", "17 - 8", 9), ("2", "no root", 225))],
}
run("geometry unit 5", EXAMPLES, ITEMS)
