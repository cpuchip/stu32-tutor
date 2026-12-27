"""geometry-unit-7.py: the values of vol-01 to vol-05, worked out here from fractions, square roots and Python's own pi, never from the keys. Every wrong
answer comes from what the slip does. unit_vectors.py writes the vectors (run it from the repository's root; `--check` compares and writes nothing)."""
import math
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


# vol-01: the litre, the cubic metre, a millimetre of rain, the pool as two solids, a box with sides that aren't whole by smaller cubes.
assert 10 ** 3 == 1000 and 100 ** 3 == 1000 * 1000 and F(1, 1000) * 1000 == 1 and 5 * 3 * 4 == 60
assert 24 * 15 * 12 == F(432, 100) * 1000 and 25 * 10 * 1 + F(25 * 1, 2) * 10 == 375 and 90 * 12 == 1080


# vol-02: lid and floor as a strip on top of the label; the tube from one sheet, both ways, from its radius.
r, h = 3.7, 10.8
assert abs(2 * math.pi * r * h + 2 * math.pi * r * r - 2 * math.pi * r * (h + r)) < 1e-9 and f"{2 * r:.1f}" == "7.4"
tube = lambda around, high: math.pi * (around / (2 * math.pi)) ** 2 * high
assert abs(tube(30, 20) - 15 * 15 / math.pi * 20) < 1e-9 and abs(tube(20, 30) - 10 * 10 / math.pi * 30) < 1e-9 and abs(tube(30, 20) / tube(20, 30) - 1.5) < 1e-12
assert 6 * 6 * 6 == 6 * 6 * 6 and 60 * 60 * 6 != 60 ** 3


# vol-03: the three pyramids of a cube, each by a determinant; a turn about the diagonal takes one to the next; a pyramid as a thousand slices; the slope; the paper cone.
det = lambda a, b, c: abs(a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]))
faces = [[(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)], [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]]
assert all(F(det(f[0], f[1], f[2]) + det(f[0], f[2], f[3]), 6) == F(1, 3) for f in faces)
turn = lambda p: (p[2], p[0], p[1])
assert [{turn(p) for p in f} for f in faces] == [set(faces[1]), set(faces[2]), set(faces[0])] and turn((1, 1, 1)) == (1, 1, 1)
assert abs(sum(F(2 * n + 1, 2000) ** 2 for n in range(1000)) / 1000 - F(1, 3)) < F(1, 10 ** 6)
assert f"{math.hypot(146.6, 115.15):.1f}" == "186.4" and 230.3 / 2 == 115.15 and abs(math.pi * 100 * (2 * math.pi * 6) / (2 * math.pi * 10) - math.pi * 60) < 1e-9


# every point of the cube lies in the pyramid of the far face it is seen through; no right answer of the unit is also reached by the side or the way round.
assert all(max(p) > 0 for p in [(x, y, z) for x in range(5) for y in range(5) for z in range(5)] if p != (0, 0, 0))
assert all(F(r * r * h, 3) not in (2 * r * h, r * h, r * h * h) for r, h in ((10, 12), (9, 4), (4, 15))) and all(F(s * s * h, 3) not in (4 * s * h, s * h, F(4 * s * h, 3)) for s, h in ((15, 6), (9, 10))) and F(6 * 4 * 5, 3) == 40

# vol-04: disc and ring at every tenth of the height; the half ball as a thousand slices; the skin from two balls a hair apart; Archimedes' two thirds, twice.
assert all(r * r - x * x == (r * r) - (x * x) and abs(math.sqrt(r * r - x * x) ** 2 - (r * r - x * x)) < 1e-9 for r in range(5, 14) for x in range(r + 1)) and 25 - 9 == 16
assert abs(sum(1 - F(2 * n + 1, 2000) ** 2 for n in range(1000)) / 1000 - F(2, 3)) < F(1, 10 ** 6)
ball, skin = (lambda r: 4 / 3 * math.pi * r ** 3), (lambda r: 4 * math.pi * r ** 2)
assert abs((ball(5 + 1e-6) - ball(5 - 1e-6)) / 2e-6 - skin(5)) < 1e-4 and abs(skin(5) * 5 / 3 - ball(5)) < 1e-9
assert F(4, 3) / 2 == F(2, 3) == F(4, 4 + 2) and abs(2 * math.pi * 11 * 22 - skin(11)) < 1e-9 and 5.5 < ball(11) / 1000 < 5.6 and 0.4 < skin(0.6) / 10 < 0.5


# vol-05: the tries for a cube that holds twice as much; the ice, once broken; the glass; the orange; the giant.
cube = lambda n: n * n * n
assert cube(F(12, 10)) == F(1728, 1000) < 2 < cube(F(13, 10)) == F(2197, 1000) and cube(F(126, 100)) == F(2000376, 10 ** 6) and abs(2 ** (1 / 3) - 1.26) < 1e-4
assert 6 * 8 * 8 == 384 and 8 * 6 * 4 * 4 == 2 * 384 and cube(F(8, 10)) == F(512, 1000) and F(1, 2) ** 2 == F(1, 4) and cube(F(1, 2)) == F(1, 8)
assert cube(F(10, 8)) > F(90, 50) == F(18, 10) and cube(10) / 10 ** 2 == 10 and cube(F(15, 10)) > 3


EXAMPLES = {
    "vol-01": {
        "A01": ("the cistern: 24 by 15 by 12 cubes of a tenth", F(24 * 15 * 12, 1000)), "B01": ("the aquarium: 6 by 3 by 3.5 litres", F(63)),
        "C01": ("the tent: 2.04 by 3.5", F(204, 100) * F(35, 10)), "D01": ("the tank: 0.5 over 0.8", F(5, 8)),
        "E02": ("exercise 2: a box and a wedge", F(250 + 125)), "E03": ("exercise 3: 1000 by 2.5", F(2500))},
    "vol-02": {
        "A01": ("the parcel: twice 1200, 1000 and 750", F(5900)), "B01": ("the label", fix4(2 * math.pi * 3.7 * 10.8)), "C01": ("the tin with lid and floor", fix4(2 * math.pi * 3.7 * 10.8 + 2 * math.pi * 3.7 ** 2)),
        "D01": ("the tin's volume", fix4(math.pi * 3.7 ** 2 * 10.8)), "E02": ("exercise 2: the hose", fix4(math.pi * 0.36 * 2000)), "E03": ("exercise 3: the wide tube", fix4(tube(30, 20))),
        "E04": ("exercise 3: the tall tube", fix4(tube(20, 30)))},
    "vol-03": {
        "A01": ("the heap of sand", fix4(math.pi * 3.2 ** 2 * 2.1 / 3)), "B01": ("the Great Pyramid", F(round(F(2303, 10) ** 2 * F(1466, 10) / 3 * 10 ** 4), 10 ** 4)),
        "C01": ("its height from the slope", fix4(math.sqrt(186.4 ** 2 - 115.15 ** 2))), "E03": ("exercise 3: the paper cone", fix4(math.pi * 60))},
    "vol-04": {
        "A01": ("the football", fix4(ball(11))), "B01": ("the buoy's skin", fix4(skin(0.6))), "C01": ("two thirds of the cylinder round the football", fix4(2 / 3 * math.pi * 121 * 22)),
        "E01": ("exercise 1: the bowl", fix4(ball(12) / 2)), "E03": ("exercise 3: the Earth", fix4(skin(6371)))},
    "vol-05": {
        "A01": ("the gull: 0.4 by 3.375", F(4, 10) * cube(F(15, 10))), "B01": ("1.26 three times", F(round(cube(F(126, 100)) * 10 ** 4), 10 ** 4)), "C01": ("an eighth of 120", F(120, 8)),
        "D01": ("the broken ice", F(768)), "E01": ("exercise 1: 160 over 8000", F(160, 8000)), "E02": ("exercise 2: the orange", F(round(cube(F(125, 100)) * 10 ** 4), 10 ** 4))},
}
ITEMS = {
    "vol-01": [
        *item("VO1F1", "from before: half of 7 by 6", 21, "7 * 6 / 2", "7 ENTER 6 * 2 /", ("A", "not halved", 42)),
        *item("VO1F2", "from before: 3 square metres", 30000, "3 * 100 * 100", "3 ENTER 100 * 100 *", ("A", "times 100", 300)),
        *item("VO1T1", "twin of A01: 4 by 0.3", F(12, 10), "2.5 * 1.6 * 0.3", "2.5 ENTER 1.6 * 0.3 *", ("A", "2.5 + 1.6 + 0.3", F(44, 10)), ("B", "2.5 * 1.6", 4)),
        *item("VO1T2", "twin of B01: 8 by 3.5 by 4 litres", 112, "80 * 35 * 40 / 1000", "80 ENTER 35 * 40 * 1000 /", ("A", "cubic centimetres", 112000), ("B", "over 100", 1120)),
        *item("VO1T3", "twin of C01: 18 by 11", 198, "4 * 9 / 2 * 11", "4 ENTER 9 * 2 / 11 *", ("A", "not halved", 396), ("B", "18 + 11", 29)),
        *item("VO1T4", "twin of D01: 360 over 1.2, in centimetres", 30, "360 / 1.2 / 10", "360 ENTER 1.2 / 10 /", ("A", "in metres", F(3, 10)), ("B", "in millimetres", 300)),
        *item("VO1M1", "mixed review: 6.25 times 8", 50, "8 * 2.5 * 2.5", "8 ENTER 2.5 * 2.5 *", ("A", "once", 20)),
        *item("VO1M2", "mixed review: 8 and 50", root(400), "SQRT 8 * 50", "8 ENTER 50 * SQRT", ("A", "no root", 400), ("B", "halfway", 29)),
        *item("VO1M3", "mixed review: 24 across", 144, "12 * 12", "12 ENTER 12 *", ("A", "24 * 24", 576), ("B", "the circumference", 24)),
        *item("VO1M4", "mixed review: 9x + 4 = 6x + 37", F(37 - 4, 9 - 6), "() 37 - 4 > / 3", "37 ENTER 4 - 3 /", ("A", "3x = 41, to one place", F(137, 10)))],
    "vol-02": [
        *item("VO2F1", "from before: twice 8", 16, "2 * 8", "2 ENTER 8 *", ("A", "the radius", 8), ("B", "8 * 8", 64)),
        *item("VO2F2", "from before: 9 by 9", 81, "9 * 9", "9 ENTER 9 *", ("A", "the circumference", 18)),
        *item("VO2T1", "twin of A01: twice 35, 14 and 10", 118, "2 * () 7 * 5 + 7 * 2 + 5 * 2", "7 ENTER 5 * 7 ENTER 2 * + 5 ENTER 2 * + 2 *", ("A", "once", 59), ("B", "the volume", 70)),
        *item("VO2T2", "twin of B01: 10 by 12", 120, "2 * 5 * 12", "2 ENTER 5 * 12 *", ("A", "5 * 12", 60), ("B", "the volume", 300)),
        *item("VO2T3", "twin of C01: 6 by 11", 66, "2 * 3 * () 8 + 3", "8 ENTER 3 + 2 * 3 *", ("A", "the side", 48), ("B", "one circle", 57), ("C", "6 by 14", 84)),
        *item("VO2T4", "twin of D01: 25 by 6", 150, "5 * 5 * 6", "5 ENTER 5 * 6 *", ("A", "5 * 6", 30), ("B", "the side", 60)),
        *item("VO2M1", "mixed review: 20 by 7", 140, "8 * 5 / 2 * 7", "8 ENTER 5 * 2 / 7 *", ("A", "not halved", 280)),
        *item("VO2M2", "mixed review: 240 over 0.6, in centimetres", 40, "240 / 0.6 / 10", "240 ENTER 0.6 / 10 /", ("A", "in metres", F(4, 10)), ("B", "in millimetres", 400)),
        *item("VO2M3", "mixed review: 1.5 over 2.4 of 16", F(15, 24) * 16, "1.5 / 2.4 * 16", "1.5 ENTER 2.4 / 16 *", ("A", "16 - 0.9", F(151, 10))),
        *item("VO2M4", "mixed review: 11x - 9 = 7x + 23", F(23 + 9, 11 - 7), "() 23 + 9 > / 4", "23 ENTER 9 + 4 /", ("A", "4x = 14", F(7, 2)))],
    "vol-03": [
        *item("VO3F1", "from before: a quarter of 20", 5, "20 / 4", "20 ENTER 4 /", ("A", "half", 10)),
        *item("VO3F2", "from before: 16 by 5", 80, "4 * 4 * 5", "4 ENTER 4 * 5 *", ("A", "4 * 5", 20), ("B", "the side", 40)),
        *item("VO3T1", "twin of A01: a third of 100 by 12", 400, "10 * 10 * 12 / 3", "10 ENTER 10 * 12 * 3 /", ("A", "the cylinder", 1200), ("B", "half", 600)),
        *item("VO3T2", "twin of B01: a third of 225 by 6", 450, "15 * 15 * 6 / 3", "15 ENTER 15 * 6 * 3 /", ("A", "the box", 1350), ("B", "half", 675)),
        *item("VO3T3", "twin of C01: 17 and 8", root(289 - 64), "SQRT 17 * 17 - 8 * 8", "17 ENTER 17 * 8 ENTER 8 * - SQRT", ("A", "17 - 8", 9), ("B", "no root", 225)),
        *item("VO3M1", "mixed review: 14 by 4", 56, "2 * 7 * 4", "2 ENTER 7 * 4 *", ("A", "7 * 4", 28), ("B", "the volume", 196)),
        *item("VO3M2", "mixed review: twice 24, 18 and 12", 108, "2 * () 6 * 4 + 6 * 3 + 4 * 3", "6 ENTER 4 * 6 ENTER 3 * + 4 ENTER 3 * + 2 *", ("A", "once", 54), ("B", "the volume", 72)),
        *item("VO3M3", "mixed review: 7 by 4 by 3 litres", 84, "70 * 40 * 30 / 1000", "70 ENTER 40 * 30 * 1000 /", ("A", "cubic centimetres", 84000), ("B", "over 100", 840)),
        *item("VO3M4", "mixed review: 8x - 7 = 3x + 48", F(48 + 7, 8 - 3), "() 48 + 7 > / 5", "48 ENTER 7 + 5 /", ("A", "5x = 41", F(41, 5)))],
    "vol-04": [
        *item("VO4F1", "from before: 100 less 36", 64, "10 * 10 - 6 * 6", "10 ENTER 10 * 6 ENTER 6 * -", ("A", "the length", 8), ("B", "4 by 4", 16)),
        *item("VO4F2", "from before: a third of 81 by 4", 108, "9 * 9 * 4 / 3", "9 ENTER 9 * 4 * 3 /", ("A", "the cylinder", 324), ("B", "half", 162)),
        *item("VO4T1", "twin of A01: 4 thirds of 27000", 36000, "30 * 30 * 30 / 3 * 4", "30 ENTER 30 * 30 * 3 / 4 *", ("A", "half a ball", 18000), ("B", "the radius twice", 1200), ("C", "60 for 30", 288000)),
        *item("VO4T2", "twin of B01: 4 by 49", 196, "4 * 7 * 7", "4 ENTER 7 * 7 *", ("A", "one circle", 49), ("B", "14 for 7", 784), ("C", "two circles", 98)),
        *item("VO4T3", "twin of C01: two thirds of 750", 500, "750 / 3 * 2", "750 ENTER 3 / 2 *", ("A", "a third", 250), ("B", "half", 375)),
        *item("VO4M1", "mixed review: 15 and 9", root(225 - 81), "SQRT 15 * 15 - 9 * 9", "15 ENTER 15 * 9 ENTER 9 * - SQRT", ("A", "15 - 9", 6), ("B", "no root", 144)),
        *item("VO4M2", "mixed review: 10 by 14", 140, "2 * 5 * () 9 + 5", "9 ENTER 5 + 2 * 5 *", ("A", "the side", 90), ("B", "one circle", 115)),
        *item("VO4M3", "mixed review: 180 over 0.4, in centimetres", 45, "180 / 0.4 / 10", "180 ENTER 0.4 / 10 /", ("A", "in metres", F(45, 100)), ("B", "in millimetres", 450)),
        *item("VO4M4", "mixed review: 8x - 9 = 3x + 56", F(56 + 9, 8 - 3), "() 56 + 9 > / 5", "56 ENTER 9 + 5 /", ("A", "5x = 47", F(47, 5)))],
    "vol-05": [
        *item("VO5F1", "from before: 25 by 3", 75, "3 * 5 * 5", "3 ENTER 5 * 5 *", ("A", "once", 15)),
        *item("VO5F2", "from before: 4 by 121", 484, "4 * 11 * 11", "4 ENTER 11 * 11 *", ("A", "one circle", 121), ("B", "22 for 11", 1936)),
        *item("VO5T1", "twin of A01: 8 by 3", 24, "3 * 2 * 2 * 2", "3 ENTER 2 * 2 * 2 *", ("A", "once", 6), ("B", "twice", 12), ("C", "3 by 6", 18)),
        *item("VO5T2", "twin of B01: 4 by 4 by 4 is 64", 4, "64 / 4 / 4", "64 ENTER 4 / 4 /", ("A", "8 by 8", 8), ("B", "half", 32)),
        *item("VO5T3", "twin of C01: 270 over 27", 10, "270 / 3 / 3 / 3", "270 ENTER 3 / 3 / 3 /", ("A", "a third", 90), ("B", "a ninth", 30)),
        *item("VO5T4", "twin of D01: 8 by 6 by 25", 1200, "8 * 6 * 5 * 5", "8 ENTER 6 * 5 * 5 *", ("A", "the whole cube", 600), ("B", "one of the 8", 150)),
        *item("VO5M1", "mixed review: two thirds of 420", 280, "420 / 3 * 2", "420 ENTER 3 / 2 *", ("A", "a third", 140), ("B", "half", 210)),
        *item("VO5M2", "mixed review: a third of 16 by 15", 80, "4 * 4 * 15 / 3", "4 ENTER 4 * 15 * 3 /", ("A", "the cylinder", 240), ("B", "half", 120)),
        *item("VO5M3", "mixed review: twice 36, 18 and 8", 124, "2 * () 9 * 4 + 9 * 2 + 4 * 2", "9 ENTER 4 * 9 ENTER 2 * + 4 ENTER 2 * + 2 *", ("A", "once", 62), ("B", "the volume", 72)),
        *item("VO5M4", "mixed review: 9x - 7 = 4x + 63", F(63 + 7, 9 - 4), "() 63 + 7 > / 5", "63 ENTER 7 + 5 /", ("A", "5x = 56", F(56, 5))),
        *item("CPG7A", "checkpoint: 20 by 3.5", 70, "5 * 4 * 3.5", "5 ENTER 4 * 3.5 *", ("1", "5 + 4 + 3.5", F(125, 10)), ("2", "the surface", 103)),
        *item("CPG7B", "checkpoint: 15 by 8", 120, "6 * 5 / 2 * 8", "6 ENTER 5 * 2 / 8 *", ("1", "not halved", 240)),
        *item("CPG7C", "checkpoint: 900 over 1.5, in centimetres", 60, "900 / 1.5 / 10", "900 ENTER 1.5 / 10 /", ("1", "in metres", F(6, 10)), ("2", "in millimetres", 600)),
        *item("CPG7D", "checkpoint: 9 by 7", 63, "3 * 3 * 7", "3 ENTER 3 * 7 *", ("1", "3 * 7", 21), ("2", "the side", 42)),
        *item("CPG7E", "checkpoint: 8 by 9", 72, "2 * 4 * 9", "2 ENTER 4 * 9 *", ("1", "4 * 9", 36), ("2", "the volume", 144)),
        *item("CPG7F", "checkpoint: a third of 81 by 10", 270, "9 * 9 * 10 / 3", "9 ENTER 9 * 10 * 3 /", ("1", "the box", 810), ("2", "half", 405)),
        *item("CPG7G", "checkpoint: 4 thirds of 729", 972, "9 * 9 * 9 / 3 * 4", "9 ENTER 9 * 9 * 3 / 4 *", ("1", "half a ball", 486), ("2", "9 * 9 * 9", 729), ("3", "the surface", 324)),
        *item("CPG7H", "checkpoint: 27 by 2", 54, "2 * 3 * 3 * 3", "2 ENTER 3 * 3 * 3 *", ("1", "once", 6), ("2", "twice", 18))],
}
run("geometry unit 7", EXAMPLES, ITEMS)
