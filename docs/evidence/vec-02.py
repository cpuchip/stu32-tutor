"""vec-02's expected values, worked out apart from the calculator (T364).

Each key's result is modelled as the core gives it: the exact result rounded once to 34 significant digits, half
even. Dot products of whole numbers are exact. ACOS in degrees is mpmath's acos at 60 digits, times 180/pi, rounded
once. Run: python3 -I docs/evidence/vec-02.py. It prints `ID | expectation` for every value vec-02's vectors.txt
asserts, which must match the file."""
from decimal import Decimal, ROUND_HALF_EVEN, getcontext
from fractions import Fraction as F
import mpmath

mpmath.mp.dps = 60
getcontext().prec = 80


def r34(x):
    """x (an mpf or a Fraction) rounded once to 34 significant digits, as text."""
    if isinstance(x, F):
        x = mpmath.mpf(x.numerator) / x.denominator
    if x == 0:
        return "0"
    d = Decimal(mpmath.nstr(x, 60, min_fixed=-80, max_fixed=80))
    d = d.quantize(Decimal(1).scaleb(d.adjusted() - 33), rounding=ROUND_HALF_EVEN).normalize()
    return format(d, "f")


def num(q):
    q = F(q)
    if q.denominator == 1:
        return str(q.numerator)
    return r34(q)


def dot(a, b):
    assert len(a) == len(b)
    return sum(F(x) * F(y) for x, y in zip(a, b))


def length(a):
    return mpmath.sqrt(sum(F(x) ** 2 for x in a))


def angle(a, b):
    """The keys' order: the dot, divided by ABS of the first (rounded), then by ABS of the second (rounded), then
    ACOS in degrees. Every length here is a whole number, so each division is one rounding of an exact quotient."""
    la, lb = length(a), length(b)
    assert la == int(la) and lb == int(lb), "only whole lengths here"
    c1 = mpmath.mpf(r34(dot(a, b) / F(int(la))))
    c2 = mpmath.mpf(r34(mpmath.mpf(c1) / int(lb)))
    return r34(mpmath.acos(c2) * 180 / mpmath.pi)


rows = []
rows.append(("D01", f"X={num(dot([1, 2], [3, 4]))}"))
rows.append(("D02", f"X={num(dot([2, -1, 3], [4, 5, 1]))}"))
rows.append(("R01", f"X={num(dot([2, 3], [3, -2]))}"))
rows.append(("R02", f"X={num(dot([4, 1], [-1, 2]))}"))
rows.append(("A01", f"X={num(dot([3, 4], [5, 12]))}"))           # the dot, then a step at a time
rows.append(("A01B", f"X={num(dot([3, 4], [5, 12]) / 5)}"))
rows.append(("A01C", f"X={r34(F(dot([3, 4], [5, 12]), 5 * 13))}"))
rows.append(("A01D", f"X={angle([3, 4], [5, 12])}"))
rows.append(("A02", f"X={angle([3, 4], [-5, -12])}"))
# Along another vector: [2, 5] on [3, 4]. The length along is the dot over |v|; the part is (dot over |v|^2) times v.
u, v = [2, 5], [3, 4]
rows.append(("P01", f"X={num(dot(u, v) / 5)}"))
# P02 carries on: v divided by its length is [0.6, 0.8], exact, and 5.2 times it is exact too.
rows.append(("P02", "X=[" + ",".join(num(dot(u, v) / 5 * F(x, 5)) for x in v) + "]"))
# Exercises
rows.append(("E01", f"X={num(dot([6, -4], [2, 3]))}"))
rows.append(("E02", f"X={angle([1, 2, 2], [2, -1, 2])}"))
rows.append(("E03", f"X={num(dot([30, 40], [5, 0]))}"))
# From before
rows.append(("VC2F1", "X=11"))
rows.append(("VC2F1W", f"X={r34(length([2, 6, 9]))}"))
rows.append(("VC2F1A", f"X={2 + 6 + 9}"))
rows.append(("VC2F2", "X=1"))
rows.append(("VC2F2W", f"X={num(F(6, 10) ** 2 + F(8, 10) ** 2)}"))
rows.append(("VC2F2A", f"X={num(F(6, 10) + F(8, 10))}"))
# Mixed review
rows.append(("VC2M1", f"X={num(dot([3, -2], [4, 5]))}"))
rows.append(("VC2M1W", f"X={num(dot([3, -2], [4, 5]))}"))
rows.append(("VC2M1A", f"X={num(dot([3, 2], [4, 5]))}"))       # slip: the minus dropped
rows.append(("VC2M2", "X=6"))
rows.append(("VC2M2W", f"X={6 * 1}"))                           # y = r sin 90°, and sin 90° is 1 exactly in degrees
rows.append(("VC2M2A", f"X={6 * 0}"))                           # slip: x, the cosine's: cos 90° is 0 exactly
rows.append(("VC2M3", "X=90"))                                    # recalled: cos 90° = 0
rows.append(("VC2M3A", "X=0"))
rows.append(("VC2M4", f"X={num(3 * -5)}"))
rows.append(("VC2M4W", f"X={num(3 * -5)}"))
rows.append(("VC2M4A", f"X={num(3 + -5)}"))                       # slip: added 3, not multiplied

for rid, exp in rows:
    print(f"{rid} | {exp}")
