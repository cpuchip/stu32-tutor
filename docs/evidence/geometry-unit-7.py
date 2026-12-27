"""geometry-unit-7.py: the values of vol-01, worked out here from fractions, square roots and Python's own pi, never from the keys. Every wrong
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
assert 10 ** 3 == 1000 and 100 ** 3 == 1000 * 1000 and F(1000, 100 * 100) == F(1, 10) and 5 * 3 * 4 == 60
assert 24 * 15 * 12 == F(432, 100) * 1000 and 25 * 10 * 1 + F(25 * 1, 2) * 10 == 375 and 90 * 12 == 1080


EXAMPLES = {
    "vol-01": {
        "A01": ("the cistern: 24 by 15 by 12 cubes of a tenth", F(24 * 15 * 12, 1000)), "B01": ("the aquarium: 6 by 3 by 3.5 litres", F(63)),
        "C01": ("the tent: 2.04 by 3.5", F(204, 100) * F(35, 10)), "D01": ("the tank: 0.5 over 0.8", F(5, 8)),
        "E02": ("exercise 2: a box and a wedge", F(250 + 125)), "E03": ("exercise 3: 1000 by 2.5", F(2500))},
}
ITEMS = {
    "vol-01": [
        *item("VO1F1", "from before: half of 7 by 6", 21, "7 * 6 / 2", "7 ENTER 6 * 2 /", ("A", "not halved", 42)),
        *item("VO1F2", "from before: 3 square metres", 30000, "3 * 100 * 100", "3 ENTER 100 * 100 *", ("A", "times 100", 300)),
        *item("VO1T1", "twin of A01: 4 by 0.7", F(28, 10), "2.5 * 1.6 * 0.7", "2.5 ENTER 1.6 * 0.7 *", ("A", "2.5 + 1.6 + 0.7", F(48, 10)), ("B", "2.5 * 1.6", 4)),
        *item("VO1T2", "twin of B01: 8 by 3.5 by 4 litres", 112, "80 * 35 * 40 / 1000", "80 ENTER 35 * 40 * 1000 /", ("A", "cubic centimetres", 112000), ("B", "over 100", 1120)),
        *item("VO1T3", "twin of C01: 18 by 11", 198, "4 * 9 / 2 * 11", "4 ENTER 9 * 2 / 11 *", ("A", "not halved", 396), ("B", "18 + 11", 29)),
        *item("VO1T4", "twin of D01: 360 over 1.2, in centimetres", 30, "360 / 1.2 / 10", "360 ENTER 1.2 / 10 /", ("A", "in metres", F(3, 10)), ("B", "in millimetres", 300)),
        *item("VO1M1", "mixed review: 6.25 times 8", 50, "8 * 2.5 * 2.5", "8 ENTER 2.5 * 2.5 *", ("A", "once", 20)),
        *item("VO1M2", "mixed review: 8 and 50", root(400), "SQRT 8 * 50", "8 ENTER 50 * SQRT", ("A", "no root", 400), ("B", "halfway", 29)),
        *item("VO1M3", "mixed review: 24 across", 144, "12 * 12", "12 ENTER 12 *", ("A", "24 * 24", 576), ("B", "the circumference", 24)),
        *item("VO1M4", "mixed review: 9x + 4 = 6x + 37", F(37 - 4, 9 - 6), "() 37 - 4 > / 3", "37 ENTER 4 - 3 /", ("A", "3x = 41, to one place", F(137, 10)))],
}
run("geometry unit 7", EXAMPLES, ITEMS)
