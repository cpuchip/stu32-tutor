"""mat-02's expected values, worked out apart from the calculator (T375).

A determinant is worked by cofactors along the first row, an inverse as the cofactors turned and divided by the
determinant, a cross product from its three 2 by 2 determinants, all in exact fractions. An inverse whose determinant is
not 1 or -1 is printed as the screen does: whole numbers, then ÷ the determinant. Each inverse is proved here by
multiplying back, and each area by taking the corner pieces from a box. Run: python3 -I docs/evidence/mat-02.py. It
prints `ID | expectation` for every value mat-02's vectors.txt asserts, which must match the file."""
import sys
from fractions import Fraction as F
from math import isqrt

sys.stdout.reconfigure(encoding="utf-8")


def num(q):
    q = F(q)
    if q.denominator == 1:
        return str(q.numerator)
    d = q.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    assert d == 1, "only decimals that end"
    return format(float(q), ".12g")


def text(m, over=1):
    assert all(F(e).denominator == 1 for r in m for e in r)
    body = "[" + ",".join("[" + ",".join(str(int(e)) for e in row) + "]" for row in m) + "]"
    return body if over == 1 else f"{body}÷{over}"


def times(a, b):
    assert len(a[0]) == len(b)
    return [[sum(F(x) * F(y) for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def det(m):
    if len(m) == 1:
        return F(m[0][0])
    return sum((-1) ** j * F(m[0][j]) * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


def inverse2(m):
    """The whole-number matrix and the number under it."""
    (a, b), (c, d) = m
    k = det(m)
    top = [[d, -b], [-c, a]]
    assert times([[F(e) / k for e in r] for r in top], m) == [[1, 0], [0, 1]]
    if k < 0:
        top, k = [[-e for e in r] for r in top], -k
    return top, int(k)


def cross(u, v):
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def box(m):
    """The parallelogram on a positive 2 by 2's columns: the box round it, less its corner pieces."""
    (a, b), (c, d) = m
    return (a + b) * (c + d) - a * c - b * d - 2 * b * c


A, B = [[4, 1], [2, 3]], [[1, 2], [2, 4]]
SQUARE = [[0, 1, 1, 0], [0, 0, 1, 1]]
U, V = [1, 2, 2], [2, 1, -2]
rows = []


def x(vid, m, over=1, err=False, y=None):
    t = text(m, over)
    rows.append((vid, ("ERR " if err else "") + f"%XEXPR={t} %XDRAWN={t}" + (f" %YEXPR={y}" if y else "")))


def n(vid, v):
    rows.append((vid, f"X={num(v)}"))


x("Q01", times(A, SQUARE))
assert det(A) == box(A) == 10
n("D01", det(A))
n("D02", det([A[1], A[0]]))
n("B01", det(B))
x("B02", times(B, SQUARE))
assert all(2 * p == q for p, q in zip(*times(B, SQUARE)))             # every corner on the line y = 2x
x("I01", *inverse2(A))
assert det([[F(e, 10) for e in r] for r in inverse2(A)[0]]) == F(1, 10)
rows.append(("I02", "%XEXPR=1÷10 %XDRAWN=1÷10"))         # fractions in, so the screen keeps a fraction
x("U01", times(*[[[F(e) / inverse2(A)[1] for e in r] for r in inverse2(A)[0]], [[5], [5]]]))
x("I03", [[1, 0], [0, 1]])
rows.append(("S01", f"ERR %ERRMSG=SINGULAR %XEXPR={text(B)}"))
x("S02", B, err=True)
w = cross(U, V)
x("C01", [w])
assert dot(w, U) == dot(w, V) == 0 and dot(U, V) == 0
n("C02", dot(w, V))
assert isqrt(dot(w, w)) ** 2 == dot(w, w) and dot(U, U) == dot(V, V) == 9
n("C03", isqrt(dot(w, w)))
x("C04", [cross([4, 2, 0], [1, 3, 0])])
n("E01", det([[4, 3], [2, 5]]))
n("E02", det([[2, 3], [4, 6]]))
x("E03", *inverse2([[2, 1], [5, 3]]))
assert box([[5, 2], [1, 4]]) == 18
n("E04", F(det([[5, 2], [1, 4]]), 2))
for vid, v in (("MA2F1", 3 * 1 + 1 * 2), ("MA2F1W", 3 * 1 + 1 * 2), ("MA2F1A", 3 * 1 + 4 * 2),
               ("MA2F2", F(-1, 2)), ("MA2F2W", F(-1, 2)), ("MA2F2A", F(1, 2)),
               ("MA2M1", det([[5, 2], [3, 4]])), ("MA2M1W", 5 * 4 - 2 * 3), ("MA2M1A", 5 * 4 + 2 * 3),
               ("MA2M2", len(times([[0, 0]] * 3, [[0] * 4] * 2)[0])), ("MA2M2A", 3),
               ("MA2M3", 4 * 3), ("MA2M3W", 4 * 3), ("MA2M3A", 4 + 3),
               ("MA2M4", F(2 * 6, 4)), ("MA2M4W", F(2 * 6, 4)), ("MA2M4A", -3)):
    n(vid, v)
assert dot([2, 3], [6, -4]) == 0
for vid, want in rows:
    print(f"{vid} | {want}")
