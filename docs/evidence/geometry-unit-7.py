"""geometry-unit-7.py: the values of vol-01 and vol-02, worked out here from fractions, square roots and Python's own pi, never from the keys. Every wrong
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


EXAMPLES = {
    "vol-01": {
        "A01": ("the cistern: 24 by 15 by 12 cubes of a tenth", F(24 * 15 * 12, 1000)), "B01": ("the aquarium: 6 by 3 by 3.5 litres", F(63)),
        "C01": ("the tent: 2.04 by 3.5", F(204, 100) * F(35, 10)), "D01": ("the tank: 0.5 over 0.8", F(5, 8)),
        "E02": ("exercise 2: a box and a wedge", F(250 + 125)), "E03": ("exercise 3: 1000 by 2.5", F(2500))},
    "vol-02": {
        "A01": ("the parcel: twice 1200, 1000 and 750", F(5900)), "B01": ("the label", fix4(2 * math.pi * 3.7 * 10.8)), "C01": ("the tin with lid and floor", fix4(2 * math.pi * 3.7 * 10.8 + 2 * math.pi * 3.7 ** 2)),
        "D01": ("the tin's volume", fix4(math.pi * 3.7 ** 2 * 10.8)), "E02": ("exercise 2: the hose", fix4(math.pi * 0.36 * 2000)), "E03": ("exercise 3: the wide tube", fix4(tube(30, 20))),
        "E04": ("exercise 3: the tall tube", fix4(tube(20, 30)))},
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
        *item("VO2T3", "twin of C01: 6 by 11", 66, "2 * 3 * () 8 + 3", "8 ENTER 3 + 2 * 3 *", ("A", "the side", 48), ("B", "one circle", 57)),
        *item("VO2T4", "twin of D01: 25 by 6", 150, "5 * 5 * 6", "5 ENTER 5 * 6 *", ("A", "5 * 6", 30), ("B", "the side", 60)),
        *item("VO2M1", "mixed review: 20 by 7", 140, "8 * 5 / 2 * 7", "8 ENTER 5 * 2 / 7 *", ("A", "not halved", 280)),
        *item("VO2M2", "mixed review: 240 over 0.6, in centimetres", 40, "240 / 0.6 / 10", "240 ENTER 0.6 / 10 /", ("A", "in metres", F(4, 10)), ("B", "in millimetres", 400)),
        *item("VO2M3", "mixed review: 1.5 over 2.4 of 16", F(15, 24) * 16, "1.5 / 2.4 * 16", "1.5 ENTER 2.4 / 16 *", ("A", "16 - 0.9", F(151, 10))),
        *item("VO2M4", "mixed review: 11x - 9 = 7x + 23", F(23 + 9, 11 - 7), "() 23 + 9 > / 4", "23 ENTER 9 + 4 /", ("A", "4x = 14", F(7, 2)))],
}
run("geometry unit 7", EXAMPLES, ITEMS)
