"""geometry-unit-9.py: the values of proof-01, worked out here from fractions and square roots, never from the keys. Every wrong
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


EXAMPLES = {
    "proof-01": {
        "A01": ("the rule at 39, a prime", F(1601)), "A02": ("the rule at 40", F(1681)), "A03": ("its root", root(1681)), "B01": ("the next angle", F(115))},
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
}
run("geometry unit 9", EXAMPLES, ITEMS)
