# mat-02 evidence

## Expected values (2026-12-16, core 5545ec7, VER 0.110)

The oracle is docs/evidence/mat-02.py, run as `python3 -I docs/evidence/mat-02.py`. It works determinants by cofactors,
inverses by turning the cofactors, and cross products from 2 by 2 determinants, in exact fractions, with no Casimir.
Each inverse is multiplied back to the identity. The area of 10 is also worked as the lesson does it, a box less its
corner pieces. Its 36 `ID | expectation` lines equal vectors.txt's.

| Vector | What | X |
|---|---|---|
| Q01 | the unit square's corners times A = [[4,1],[2,3]] | [[0,4,5,1],[0,2,5,3]] |
| D01, D02 | A's determinant, and with its rows swapped | 10, -10 |
| B01, B02 | [[1,2],[2,4]]: its determinant, and the corners on one line | 0, [[0,1,3,2],[0,2,6,4]] |
| I01, I03 | A's inverse, and the inverse times A | [[3,-1],[-2,4]]÷10, [[1,0],[0,1]] |
| U01, I02 | (5, 5) undone; the inverse's determinant | [[1],[1]], 1÷10 |
| S01, S02 | INV of [[1,2],[2,4]]: SINGULAR; C, and the matrix still there | [[1,2],[2,4]] |
| C01 to C03 | [1, 2, 2] cross [2, 1, −2]; its dot product with the second; its length | [[-6,6,-3]], 0, 9 |
| C04 | [4, 2, 0] cross [1, 3, 0]: A's columns, flat | [[0,0,10]] |
| E01 to E04 | the exercises | 14, 0, [[3,-1],[-5,2]], 9 |

## The calculator

- **STU mode only**, as mat-01.
- **No ≈ on DET's, DOT's and NORM's numbers**, since they are exact. VER 0.108 marked them ≈ all the same; 0.110 doesn't
  (abacus #24638).
- **C02 recalls its vector with RCL, not LASTx.** Up to VER 0.110, LASTx in STU mode brought a value back marked ≈ even
  when it was exact (a firmware fault, abacus #24720), so the dot product of 0 showed as ≈0.00. VER 0.113 has the fix.
- **A determinant of fractions stays a fraction:** X shows 1÷10, not 0.10 (I02).
- **SINGULAR stays until C is pressed** (S02). The first draft went straight on to the next example, and the keys failed.
- **The figure sets the lessons can draw have no parallelogram**, so the area is argued in words.
