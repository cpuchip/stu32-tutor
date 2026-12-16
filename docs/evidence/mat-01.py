"""mat-01's expected values, worked out apart from the calculator (T375).

Matrices are lists of rows of exact fractions; +, −, a number times a matrix, the transpose and the product (each entry
a row times a column) are written out here from their definitions. A matrix is printed as STU's text: [[1,2],[3÷2,-4]].
Run: python3 -I docs/evidence/mat-01.py. It prints `ID | expectation` for every value mat-01's vectors.txt asserts,
which must match the file."""
import sys
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")


def num(q, frac="÷"):
    q = F(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}{frac}{q.denominator}"


def text(m):
    return "[" + ",".join("[" + ",".join(num(e) for e in row) + "]" for row in m) + "]"


def add(a, b, sign=1):
    assert [len(r) for r in a] == [len(r) for r in b]
    return [[F(x) + sign * F(y) for x, y in zip(r, s)] for r, s in zip(a, b)]


def scale(k, a):
    return [[F(k) * e for e in r] for r in a]


def turn(a):
    return [list(c) for c in zip(*a)]


def times(a, b):
    assert len(a[0]) == len(b)
    return [[sum(F(x) * F(y) for x, y in zip(row, col)) for col in zip(*b)] for row in a]


SAT, SUN = [[12, 5], [8, 9]], [[10, 4], [6, 7]]
PRICE, EACH = [[3], [7]], [[3, 1], [7, 2]]          # dollars; dollars and kilos
rows = []


def x(vid, m, y=None):
    rows.append((vid, f"%XEXPR={text(m)} %XDRAWN={text(m)}" + (f" %YEXPR={text(y)}" if y else "")))


x("T01", [[12, 5], [8, 6]])
x("T02", SAT)
x("A01", SUN, SAT)
x("A02", add(SAT, SUN))
x("A03", add(add(SAT, SUN), SUN, -1))
x("S01", scale(3, SUN))
x("S02", scale(F(1, 2), scale(3, SUN)))
x("M01", times(SAT, PRICE))
x("M02", times(SAT, EACH))
x("R01", turn([[1, 2, 3], [4, 5, 6]]))
rows.append(("Z01", f"ERR %ERRMSG=SIZE_MISMATCH %XEXPR={text([[3, 7]])} %YEXPR={text(SAT)}"))     # 2×2 by 1×2: 2 is not 1
m = text(times(SAT, turn([[3, 7]])))
rows.append(("Z02", f"ERR %XEXPR={m} %XDRAWN={m}"))      # ERR: Z01's message came on the way
x("O01", times(SAT, EACH))
x("O02", times(EACH, SAT))
x("E01", add([[4, -1], [2, 5]], [[3, 6], [-2, 1]]))
x("E02", times([[2, 1], [0, 3]], [[4, 5], [1, 2]]))
x("E03", times([[1, 2, 3], [4, 5, 6]], [[1], [0], [2]]))
rows.append(("E04", f"ERR %ERRMSG=SIZE_MISMATCH %XEXPR={text([[1, 2], [3, 4], [5, 6]])} %YEXPR={text([[1, 2, 3], [4, 5, 6]])}"))
# The items, each answer with its working's value, then the slips'.
for vid, v in (("MA1F1", 2 * 4 + 5 * 3), ("MA1F1W", 2 * 4 + 5 * 3), ("MA1F1A", 2 * 3 + 5 * 4),
               ("MA1F2", 4 * 3 + 5 * 2), ("MA1F2W", 4 * 3 + 5 * 2), ("MA1F2A", 4 * 2 + 5 * 3),
               ("MA1M1", times([[2, 3], [1, 4]], [[5, 1], [2, 6]])[0][0]), ("MA1M1W", 2 * 5 + 3 * 2), ("MA1M1A", 2 * 5),
               ("MA1M2", F(11 + 5, 2)), ("MA1M2W", F(11 + 5, 2)), ("MA1M2A", F(11 - 5, 2)),
               ("MA1M3", len(turn([[0] * 3] * 2))), ("MA1M3A", 2),
               ("MA1M4", 15), ("MA1M4W", 15), ("MA1M4A", 9 + 12)):
    rows.append((vid, f"X={num(v)}"))
assert 9 ** 2 + 12 ** 2 == 15 ** 2
for vid, want in rows:
    print(f"{vid} | {want}")
