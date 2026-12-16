# vec-02 evidence

## Expected values (2026-12-15, core c8ec2e9)

The oracle is docs/evidence/vec-02.py, run as `python3 -I docs/evidence/vec-02.py`. It models each key's result as the
core gives it: the exact result rounded once to 34 significant digits. Dot products of whole numbers are exact, and
ACOS in degrees is mpmath's acos at 60 digits, times 180/π, rounded once. Its 31 `ID | expectation` lines equal
vectors.txt's. The core's ACOS gave the oracle's value to the last digit in each of A01D, A02 and E02.

| Vector | What | FIX 2 |
|---|---|---|
| D01, D02 | [1, 2] · [3, 4]; [2, −1, 3] · [4, 5, 1] | 11.00, 6.00 |
| R01, R02 | [2, 3] · [3, −2] at right angles; [4, 1] · [−1, 2] more than a right angle apart | 0.00, -2.00 |
| A01 to A01D | [3, 4] and [5, 12]: the dot 63, ÷ 5, ÷ 13, ACOS | 63.00, 12.60, 0.97, 14.25 (STU ≈) |
| A02 | [3, 4] and [−5, −12], one block | 165.75 (STU ≈) |
| P01, P02 | [2, 5] along [3, 4]: 26 ÷ 5, then times [0.6, 0.8] | 5.20, [3.12,4.16] |
| E01 to E03 | [6, −4] · [2, 3]; the angle between [1, 2, 2] and [2, −1, 2] (cosine 4/9); [30, 40] · [5, 0] | 0.00, 63.61 (STU ≈), 150.00 |

## Sources and probes

- **× of two vectors is the dot product** in 35s and STU (firmware 010's M07; help: "Two vectors: dot."). ACOS is
  gold on COS (layout/stu32-v0.json).
- **The cross product.** At c8ec2e9 no key reached Casimir's CROSS( (T364's outline), and the lesson said the calculator
  had none. The matrix screen at 2454e31 (STU only) has the key, so the lesson was changed (2026-12-16). Pressed there:
  CROSS of [[1,2,3]] and [[4,5,6]] gives [[-3,6,-3]], and as columns [[-3],[6],[-3]]; of [1,2,3] and [4,5,6], typed
  with [, it gives NOT A NUMBER. × of two stack vectors is still the dot product.
- **The projection** is keyed as the length along (the dot over |v|) times the direction (v over |v|, vec-01's
  vector of length 1). The outline's claim 6, "dot ÷ ABS² × the vector", was flagged as unrun. It is the same
  vector, and these keys are the ones run.
