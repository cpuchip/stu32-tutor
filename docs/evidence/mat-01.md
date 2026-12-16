# mat-01 evidence

## Expected values (2026-12-16, core 2454e31, VER 0.108)

The oracle is docs/evidence/mat-01.py, run as `python3 -I docs/evidence/mat-01.py`. It works sums, multiples, transposes
and products (each entry a row times a column) from their definitions in exact fractions, with no Casimir. Its 35
`ID | expectation` lines equal vectors.txt's.

| Vector | What | X |
|---|---|---|
| T01, T02 | Saturday typed with 6 for 9, then put right with EDIT | [[12,5],[8,6]], [[12,5],[8,9]] |
| A01 to A03 | Saturday and Sunday: the sum, then Sunday taken back off | [[22,9],[14,16]], [[12,5],[8,9]] |
| S01, S02 | 3 times Sunday, then half of that | [[30,12],[18,21]], [[15,6],[9,21÷2]] |
| M01, M02 | Saturday times the prices; times prices and weights | [[71],[87]], [[71,22],[87,26]] |
| R01 | the transpose of [[1,2,3],[4,5,6]] | [[1,4],[2,5],[3,6]] |
| Z01, Z02 | the prices as a row: SIZE MISMATCH; TRN, then × | [[71],[87]] |
| O01, O02 | A times B, then B times A | [[71,22],[87,26]], [[44,24],[100,53]] |
| E01 to E04 | the exercises; E04 is SIZE MISMATCH | [[7,5],[0,6]], [[9,12],[3,6]], [[7],[16]] |

## The calculator

- **STU mode only** (firmware T371, unit 107: tests/matrix-screen-soroban.txt H15, H16, P34: STU ONLY in 35s and 33s).
- **Where the keys are:** CAS3's ▸ goes on to MATRIX (scripts/gen_keymap.py), so MATRIX is three ▸ past CAS. While X holds
  a matrix its soft keys are MATRIX's. The lesson's keys are pressed by name on the firmware's own key layer.
- **Y's line** for a matrix is its size and first row, with … when there are more rows (work/matrix-screen-build.md, step 3).
- **EDIT, ENTER on an entry not typed keeps it** (P19).
- **STO and RCL keep a matrix** (N13, and O01 and O02 here).
