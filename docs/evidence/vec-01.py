"""vec-01's expected values, worked out apart from the calculator (T364).

Vectors are lists of exact fractions; a length is the square root of the exact sum of squares, taken with Python's
decimal module at 60 digits and rounded once to the core's 34 (half even). Run: python3 -I docs/evidence/vec-01.py.
It prints `ID | expectation` for every value vec-01's vectors.txt asserts, which must match the file."""
from decimal import Decimal, getcontext, ROUND_HALF_EVEN
from fractions import Fraction as F
import math

getcontext().prec = 60


def r34(d):
    """d rounded once to 34 significant digits, as the core holds it."""
    if d == 0:
        return Decimal(0)
    e = d.adjusted() - 33
    return d.quantize(Decimal(1).scaleb(e), rounding=ROUND_HALF_EVEN).normalize()


def num(q):
    """An exact fraction as the vectors write it: an integer, a terminating decimal, or 34 digits."""
    q = F(q)
    if q.denominator == 1:
        return str(q.numerator)
    return format(r34(Decimal(q.numerator) / Decimal(q.denominator)), "f")


def atan_inv(n):
    """arctan(1/n) by its series, at the context's precision."""
    x, x2, total, k, sign = Decimal(1) / n, Decimal(n) * n, Decimal(0), 0, 1
    term = x
    while term != 0:
        total += sign * term / (2 * k + 1)
        term /= x2
        k += 1
        sign = -sign
    return total


PI = 4 * (4 * atan_inv(5) - atan_inv(239))   # Machin's formula


def asin_deg(s):
    """The angle in degrees from 0 to 90 whose sine is s, for the one exact case used: sin 30° = 1/2 (the 30-60-90
    triangle, half of an equilateral one)."""
    assert s == F(1, 2)
    return 30


def acos_deg(c):
    """The angle in degrees from 0 to 90 whose cosine is c: cos 60° = 1/2, the same triangle's other angle."""
    assert c == F(1, 2)
    return 60


def vec(v):
    return "[" + ",".join(num(x) for x in v) + "]"


def add(a, b):
    assert len(a) == len(b)
    return [x + y for x, y in zip(a, b)]


def sub(a, b):
    assert len(a) == len(b)
    return [x - y for x, y in zip(a, b)]


def scale(k, a):
    return [F(k) * x for x in a]


def length(a):
    s = sum(F(x) ** 2 for x in a)
    assert s.denominator == 1
    r = math.isqrt(s.numerator)
    if r * r == s.numerator:
        return str(r)
    return format(r34(Decimal(s.numerator).sqrt()), "f")


def unit(a):
    s = sum(F(x) ** 2 for x in a)
    r = math.isqrt(s.numerator)
    assert s.denominator == 1 and r * r == s.numerator, "only exact lengths here"
    return [F(x) / r for x in a]


rows = []
# Typing a vector
rows.append(("V01", f"X={vec([3, 4])} Y={vec([3, 4])}"))
rows.append(("V02", f"X={vec([2, -3, 6])}"))
rows.append(("V03", f"X={vec([1, 2, 34])}"))          # the fourth number's digits join the third (firmware M15)
# Adding and subtracting
rows.append(("A01", f"X={vec(add([3, 1], [1, 4]))}"))
rows.append(("A02", f"X={vec(sub([6, 2], [1, 5]))}"))
rows.append(("A03", f"ERR X={vec([1, 2, 3])} Y={vec([1, 2])}"))   # lengths differ: INVALID DATA, nothing changed
rows.append(("A04", f"ERR X={vec([1, 2, 3])} Y={vec([1, 2])}"))   # C clears the message only
# A number times a vector
rows.append(("S01", f"X={vec(scale(2, [3, 4]))}"))
rows.append(("S02", f"X={vec(scale(-1, [3, 4]))}"))
rows.append(("S03", f"X={vec(scale(F(1, 2), [6, 8]))}"))
# How long a vector is
rows.append(("L01", f"X={length([3, 4])}"))
rows.append(("L02", f"X={length([2, 3, 6])}"))
rows.append(("L03", f"X={vec(unit([3, 4]))}"))
# Exercises
rows.append(("E01", f"X={vec(add([5, -2], [-1, 6]))}"))
rows.append(("E01B", f"X={length(add([5, -2], [-1, 6]))}"))
rows.append(("E02", f"X={length([1, 2, 2])}"))
rows.append(("E03", f"X={vec(unit([6, -8]))}"))
# From before: a hypotenuse, and a point's distance from O
rows.append(("VC1F1", f"X={(-5) ** 2 + 2 ** 2}"))
rows.append(("VC1F1W", f"X={(-5) ** 2 + 2 ** 2}"))
rows.append(("VC1F1A", f"X={-(5 ** 2) + 2 ** 2}"))   # slip: the minus left outside the square
rows.append(("VC1F2", f"X={length([-6, 8])}"))
rows.append(("VC1F2W", f"X={length([-6, 8])}"))
rows.append(("VC1F2A", f"X={-6 + 8}"))
# Mixed review
rows.append(("VC1M1", f"X={length([7, 24])}"))
rows.append(("VC1M1W", f"X={length([7, 24])}"))
rows.append(("VC1M1A", f"X={7 + 24}"))
rows.append(("VC1M2", f"X={asin_deg(F(1, 2))}"))
rows.append(("VC1M2W", f"X={asin_deg(F(1, 2))}"))
rows.append(("VC1M2A", f"X={acos_deg(F(1, 2))}"))       # slip: the angle whose cosine is 0.5
rows.append(("VC1M3", f"X={add([4, -1], [-7, 3])[0]}"))
rows.append(("VC1M3W", f"X={add([4, -1], [-7, 3])[0]}"))
rows.append(("VC1M3A", f"X={4 - (-7)}"))
rows.append(("VC1M4", f"X={length([20, -21])}"))
rows.append(("VC1M4W", f"X={length([20, -21])}"))
rows.append(("VC1M4A", f"X={20 + (-21)}"))

for rid, exp in rows:
    print(f"{rid} | {exp}")
