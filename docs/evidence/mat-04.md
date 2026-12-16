# mat-04 evidence

## Expected values (2026-12-16, core 2454e31, VER 0.108)

The oracle is docs/evidence/mat-04.py, run as `python3 -I docs/evidence/mat-04.py`. It solves each 2×2's quadratic in
exact fractions, with no Casimir, and checks that each eigenvalue λ makes det(A − λI) zero. Each eigenvector is proved by
multiplying it out: the matrix times it is λ times it, exactly. The 3×3 has all three pairs proved the same way. Its 40
`ID | expectation` lines equal vectors.txt's.

| Vector | What | Shown |
|---|---|---|
| V01, V02 | A = [[4,1],[2,3]] times (1, 0), then (1, 1) | [[4],[2]], [[5],[5]] |
| G01 to G04 | EIGEN's report, down to the second, and ENTER | SOLVED, X=2, X=5, 5 |
| P01 to P04 | EIGVC's first page; 2's vector, and A times it; 5's vector | SOLVED: X=2; X=5, [[1],[-2]], [[2],[-4]], [[1],[1]] |
| R01 to R04 | a quarter turn: no real one, the pair with CPLX on, and CPLX off again | NO REAL ROOTS. MATRIX3 CPLX ON, X=-0i1, X=0i1 |
| L01, L02 | the bakeries: 300 at North, after one week and two | [[270],[30]], [[249],[51]] |
| L03, L04 | their eigenvalues, and 1's vector | SOLVED: X=7÷10; X=1, [[1],[1÷2]] |
| E01 to E04 | the exercises | 1 and 3 with [[1],[-1]]; [[5],[10]]; no real one; 1, 3 and 5 |

**The long run** is checked for 29 weeks: after t weeks the customers are exactly [200, 100] + 100 × 0.7^t × [1, −1].

## The calculator

- **STU mode only**, as mat-01.
- **No ≈ on the eigenvalue ENTER copies** (G04), as firmware 0.110 will show it (abacus #24638). On 2454e31 that mark is the
  only failure. With it put back in a copy, the check passes and its 5 planted mistakes are red.
- **Decimals typed come back as fractions:** 0.9, 0.2, 0.1 and 0.8 give X=7÷10 and [[1],[1÷2]]. The lesson uses the second
  to say that any length of an eigenvector will do.
- **CPLX is a switch that stays on**, so the lesson turns it off and presses EIGEN again to show it (R04).
- **An eigenvector's own page** isn't quoted: the key runner prints no text for it. The lesson quotes the first page, and
  the vector after ENTER copies it to X.
- The row ENTER leaves on the worksheet isn't mentioned.
