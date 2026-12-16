# mat-03 evidence

## Expected values (2026-12-16, core 2454e31, VER 0.108)

The oracle is docs/evidence/mat-03.py, run as `python3 -I docs/evidence/mat-03.py`. It row-reduces each system in exact
fractions, with no Casimir, and puts each solution back into every equation. The lesson's three steps by hand are
worked there too, each from the one before. Its 33 `ID | expectation` lines equal vectors.txt's.

| Vector | What | X |
|---|---|---|
| T01, L01 | the tickets from sys-01, by the inverse and by LSOLV | [[8],[7]] |
| L02 | the market, three unknowns | [[1.5],[2],[4.5]] |
| R01, R02 | the tickets, and sys-02's exercise 2, row-reduced | [[1,0,8],[0,1,7]], [[1,0,0,1],[0,1,0,2],[0,0,1,3]] |
| N01, N02 | x + y = 3 with x + y = 5, then with 2x + 2y = 6, row-reduced | [[1,1,0],[0,0,1]], [[1,1,3],[0,0,0]] |
| N03, N04 | the same pairs by LSOLV | NO SOLUTION, MULT SOLUTION |
| K01 to K03 | the rank of the first pair's matrix, then each pair with its totals | 1, 2, 1 |
| E01 to E04 | the exercises | [[-1],[2]], [[1,0,2],[0,1,3]], [[1,0,-1,0],[0,1,1,2],[0,0,0,0]], [[4],[7]]÷5 |

## The calculator

- **STU mode only**, as mat-01.
- **No ≈ on RANK's numbers**, as firmware 0.110 will show them (abacus #24638). On 2454e31 the only failures are the ≈ on
  K01, K02 and K03. With the marks put back in a copy, the check passes and its 5 planted mistakes are red.
- **LSOLV takes four unknowns:** pressed on 2454e31 with a 4×4 matrix and a 4×1 column, it gives [[1],[2],[3],[4]]. Not
  in vectors.txt, since the lesson has no example of it.
- **RREF's matrix has at most four columns** (NEW asks for 1 to 4), so with its totals it takes three unknowns at most.
