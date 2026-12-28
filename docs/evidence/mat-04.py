"""mat-04's expected values, worked out apart from the calculator (T375).

A 2 by 2's eigenvalues are the roots of its quadratic, by the quadratic formula on exact fractions; each must also make
det(A − λI) zero. A vector is solved from a row of A − λI and then proved: A times it is λ times it, exactly. The 3 by 3's
values are proved the same way, each with a vector. The customers are multiplied out week by week. Run:
python3 -I docs/evidence/mat-04.py. It prints `ID | expectation` for every value mat-04's vectors.txt asserts, which
must match the file."""
import sys
from fractions import Fraction as F
from math import isqrt

sys.stdout.reconfigure(encoding="utf-8")


def num(q):
    q = F(q)
    return str(q.numerator) if q.denominator == 1 else format(float(q), ".12g")


def text(m, frac=False):
    """Decimals as typed, or every entry as a whole number or a fraction, as EIGVC writes them."""
    def cell(e):
        e = F(e)
        return f"{e.numerator}÷{e.denominator}" if frac and e.denominator > 1 else num(e)
    return "[" + ",".join("[" + ",".join(cell(e) for e in r) + "]" for r in m) + "]"


def times(a, b):
    assert len(a[0]) == len(b)
    return [[sum(F(x) * F(y) for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def det(m):
    if len(m) == 1:
        return F(m[0][0])
    return sum((-1) ** j * F(m[0][j]) * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


def less(m, k):
    return [[F(e) - (k if i == j else 0) for j, e in enumerate(r)] for i, r in enumerate(m)]


def disc(m):
    (a, b), (c, d) = m
    return (F(a) + F(d)) ** 2 - 4 * det(m)


def values(m):
    """Both eigenvalues, smaller first; the discriminant must be the square of a fraction."""
    s, q = F(m[0][0]) + F(m[1][1]), disc(m)
    r = F(isqrt(q.numerator), isqrt(q.denominator))
    assert r * r == q
    out = [(s - r) / 2, (s + r) / 2]
    assert all(det(less(m, k)) == 0 for k in out)
    return out


def eigen(m, k, v):
    """v proved an eigenvector of m for k, as a column."""
    col = [[e] for e in v]
    assert any(v) and times(m, col) == [[F(k) * e] for e in v]
    return col


A, TURN = [[4, 1], [2, 3]], [[0, -1], [1, 0]]
SHOPS = [[F(9, 10), F(2, 10)], [F(1, 10), F(8, 10)]]
rows = []


def x(vid, m, err=False, y=None, frac=False):
    t = text(m, frac)
    rows.append((vid, ("ERR " if err else "") + f"%XEXPR={t} %XDRAWN={t}" + (f" %YEXPR={text(y)}" if y else "")))


def row(vid, t, err=False):
    rows.append((vid, ("ERR " if err else "") + "%CASROW=" + t.replace(" ", "_")))


def page(vid, ks):
    rows.append((vid, "%STEPK=1 %STEP=SOLVED:_" + ";_".join("X=" + text([[k]], True)[2:-2] for k in ks)))


assert values(A) == [2, 5]
x("V01", times(A, [[1], [0]]))
x("V02", times(A, [[1], [1]]))
row("G01", "SOLVED")
row("G02", f"X={values(A)[0]}")
row("G03", f"X={values(A)[1]}")
rows.append(("G04", f"X={values(A)[1]} %YEXPR={text(A)}"))
page("P01", values(A))
x("P02", eigen(A, 2, [1, -2]), y=A)
x("P03", times(A, [[1], [-2]]))
x("P04", eigen(A, 5, [1, 1]), y=A)
assert disc(TURN) == -4                                              # λ² + 1: no real root, and i and −i
rows.append(("R01", "%CASREP=NO_REAL_ROOTS._MATRIX3_CPLX_ON"))
row("R02", "X=-0i1")
row("R03", "X=0i1")
rows.append(("R04", "%CASREP=NO_REAL_ROOTS._MATRIX3_CPLX_ON"))      # CPLX off again
assert values(SHOPS) == [F(7, 10), 1] and SHOPS[0][0] + SHOPS[1][0] == SHOPS[0][1] + SHOPS[1][1] == 1
week = [[300], [0]]
for vid in ("L01", "L02"):
    week = times(SHOPS, week)
    x(vid, week)
page("L03", values(SHOPS))
x("L04", eigen(SHOPS, 1, [1, F(1, 2)]), y=SHOPS, frac=True)
eigen(SHOPS, 1, [2, 1])
assert times(SHOPS, [[200], [100]]) == [[200], [100]]
for t in range(1, 30):                                              # 100 of [2, 1], and 100 × 0.7^t of [1, −1]
    w = [[300], [0]]
    for _ in range(t):
        w = times(SHOPS, w)
    assert w == [[200 + 100 * F(7, 10) ** t], [100 - 100 * F(7, 10) ** t]]
S = [[2, 1], [1, 2]]
page("E01", values(S))
x("E01B", eigen(S, 1, [1, -1]), y=S)
eigen(S, 3, [1, 1])
x("E02", times([[1, 2], [4, 3]], eigen([[1, 2], [4, 3]], 5, [1, 2])))
assert disc([[1, -2], [2, 1]]) == -16                                # 1 ± 2i
rows.append(("E03", "%CASREP=NO_REAL_ROOTS._MATRIX3_CPLX_ON"))
THREE = [[2, 1, 0], [1, 2, 0], [0, 0, 5]]
for k, v in ((1, [1, -1, 0]), (3, [1, 1, 0]), (5, [0, 0, 1])):
    eigen(THREE, k, v)
    assert det(less(THREE, k)) == 0
page("E04", [1, 3, 5])
for vid, v in (("MA4F1", 3), ("MA4F1W", F(5 + 1, 2)), ("MA4F1A", 2),
               ("MA4F2", 2 * 1 + 1 * 1), ("MA4F2W", 2 * 1 + 1 * 1), ("MA4F2A", 2 * 1),
               ("MA4M1", F(10, 2)), ("MA4M1W", F(10, 2)), ("MA4M1A", 10),
               ("MA4M2", 6 + 1 - 5), ("MA4M2W", 6 + 1 - 5), ("MA4M2A", F(6, 5)),
               ("MA4M3", -1), ("MA4M3A", 1),
               ("MA4M5", F(3 + 13, 2)), ("MA4M5W", F(3 + 13, 2)), ("MA4M5A", 3 + 13)):
    rows.append((vid, f"X={num(v)}"))
for vid, want in rows:
    print(f"{vid} | {want}")
