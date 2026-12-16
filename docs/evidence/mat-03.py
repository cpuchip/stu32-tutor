"""mat-03's expected values, worked out apart from the calculator (T375).

Every system is row-reduced here by Gauss and Jordan's steps in exact fractions; its solution is read off, and then
proved by putting it back into every equation. The rank is the number of rows left that aren't all 0. A solution whose
fractions share a bottom number is printed as the screen does: whole numbers, then ÷ that number. Run:
python3 -I docs/evidence/mat-03.py. It prints `ID | expectation` for every value mat-03's vectors.txt asserts, which
must match the file."""
import sys
from fractions import Fraction as F
from math import lcm

sys.stdout.reconfigure(encoding="utf-8")


def fr(v):
    return [[F(str(e)) for e in r] for r in v]


def reduce(m):
    m, top = fr(m), 0
    for c in range(len(m[0])):
        p = next((r for r in range(top, len(m)) if m[r][c] != 0), None)
        if p is None:
            continue
        m[top], m[p] = m[p], m[top]
        m[top] = [e / m[top][c] for e in m[top]]
        for r in range(len(m)):
            if r != top:
                m[r] = [e - m[r][c] * f for e, f in zip(m[r], m[top])]
        top += 1
        if top == len(m):
            break
    return m


def rank(m):
    return sum(any(r) for r in reduce(m))


def solve(a, b):
    """The one solution, 'NO_SOLUTION' or 'MULT_SOLUTION'."""
    ab = [list(r) + list(s) for r, s in zip(a, b)]
    if rank(a) < rank(ab):
        return "NO_SOLUTION"
    if rank(a) < len(a[0]):
        return "MULT_SOLUTION"
    s = [[r[-1]] for r in reduce(ab)][:len(a[0])]
    for row, want in zip(fr(a), fr(b)):
        assert sum(p * q[0] for p, q in zip(row, s)) == want[0]
    return s


def text(m, decimals=False):
    m = fr(m)
    if decimals:
        return "[" + ",".join("[" + ",".join(f"{float(e):g}" for e in r) + "]" for r in m) + "]"
    k = lcm(*[e.denominator for r in m for e in r])
    body = "[" + ",".join("[" + ",".join(str(int(e * k)) for e in r) + "]" for r in m) + "]"
    return body if k == 1 else f"{body}÷{k}"


rows = []


def x(vid, m, err=False, decimals=False):
    t = text(m, decimals)
    rows.append((vid, ("ERR " if err else "") + f"%XEXPR={t} %XDRAWN={t}"))


def n(vid, v, err=False):
    q = F(v)
    assert q.denominator == 1
    rows.append((vid, ("ERR " if err else "") + f"X={q}"))


TICKETS, PAID = [[2, 3], [1, 1]], [[37], [15]]
x("T01", solve(TICKETS, PAID))
x("L01", solve(TICKETS, PAID))
MARKET, COST = [[2, 1, 1], [1, 2, 1], [1, 1, 2]], [["9.5"], [10], ["12.5"]]
x("L02", solve(MARKET, COST), decimals=True)
x("R01", reduce([[2, 3, 37], [1, 1, 15]]))
# The lesson's hand steps, each from the one before.
s1 = fr([[1, 1, 15], [2, 3, 37]])
s2 = [s1[0], [e - 2 * f for e, f in zip(s1[1], s1[0])]]
s3 = [[e - f for e, f in zip(s2[0], s2[1])], s2[1]]
assert s2 == [[1, 1, 15], [0, 1, 7]] and s3 == reduce([[2, 3, 37], [1, 1, 15]])
x("R02", reduce([[1, 1, 1, 6], [2, -1, 1, 3], [1, 2, -1, 2]]))
NONE, EVERY = [[1, 1, 3], [1, 1, 5]], [[1, 1, 3], [2, 2, 6]]
x("N01", reduce(NONE))
x("N02", reduce(EVERY))
rows.append(("N03", f"ERR %ERRMSG={solve([[1, 1], [1, 1]], [[3], [5]])}"))
rows.append(("N04", f"ERR %ERRMSG={solve([[1, 1], [2, 2]], [[3], [6]])}"))
n("K01", rank([[1, 1], [1, 1]]), err=True)
n("K02", rank(NONE))
n("K03", rank(EVERY))
x("E01", solve([[4, 3], [2, 5]], [[2], [8]]))
x("E02", reduce([[1, 2, 8], [3, 1, 9]]))
x("E03", reduce([[1, 2, 1, 4], [2, 1, -1, 2], [3, 3, 0, 6]]))
x("E04", solve([[2, 1], [1, 3]], [[3], [5]]))
assert solve([[2, 1], [1, 1]], [[7], [4]])[0][0] == 3
for vid, v in (("MA3F1", 3), ("MA3F1W", 7 - 4), ("MA3F1A", 7 + 4),
               ("MA3F2", 2 * 1 - 3 * 1), ("MA3F2W", 2 * 1 - 3 * 1), ("MA3F2A", 2 * 1 + 3 * 1),
               ("MA3M1", F(2 * 6, 3)), ("MA3M1W", F(2 * 6, 3)), ("MA3M1A", 2 * 6),
               ("MA3M2", rank([[1, 0, 4], [0, 1, 2], [0, 0, 0]])), ("MA3M2A", 3),
               ("MA3M3", F(12, 3)), ("MA3M3W", F(12, 3)), ("MA3M3A", F(12, 2)),
               ("MA3M4", 3 * 2 - 1 * 5), ("MA3M4W", 3 * 2 - 1 * 5), ("MA3M4A", 3 * 2 + 1 * 5)):
    n(vid, v)
for vid, want in rows:
    print(f"{vid} | {want}")
