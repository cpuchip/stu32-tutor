# vec-01 evidence

## Expected values (2026-12-15, core c8ec2e9)

The oracle is docs/evidence/vec-01.py, run as `python3 -I docs/evidence/vec-01.py`. Vectors are lists of exact
fractions, sums and multiples are exact, and a length is the square root of the exact sum of squares at 60 digits,
rounded once to the core's 34. Its `ID | expectation` lines equal vectors.txt's, all 35 of them.

| Vector | What | FIX 2 |
|---|---|---|
| V01 | [3, 4] typed, ENTER copies it into Y | [3.00,4.00] |
| V02 | [2, −3, 6], +/− after the 3 | [2.00,-3.00,6.00] |
| V03 | a fourth number: its digits join the third (firmware 010's M15) | [1.00,2.00,34.00] |
| A01, A02 | [3, 1] + [1, 4]; [6, 2] − [1, 5] | [4.00,5.00], [5.00,-3.00] |
| A03, A04 | lengths 2 and 3: INVALID DATA, both left; C clears | (message) |
| S01 to S03 | × 2, × −1, ÷ 2 | [6.00,8.00], [-3.00,-4.00], [3.00,4.00] |
| L01, L02 | the lengths of [3, 4] and [2, 3, 6] | 5.00, 7.00 |
| L03 | [3, 4] divided by its length | [0.60,0.80] |
| E01, E01B | [5, −2] + [−1, 6], then its length √32 | [4.00,4.00], 5.66 (STU ≈5.66) |
| E02, E03 | the length of [1, 2, 2]; [6, −8] divided by 10 | 3.00, [0.60,-0.80] |

## Sources and probes

- **The keys** are from the firmware at c8ec2e9: the CMPLX menu's fourth soft key is [ (work/019-menus.md), and the
  comma is gold on the point key (layout/stu32-v0.json). ABS is gold on +/−. The help text says "Starts a vector: [
  then up to 3 numbers, with , between them." and, for ×, "Two vectors: dot."
- **Vectors in 35s and STU only:** 33s mode hides them (unit 041, A3), so the lesson offers those two modes.
- **A fourth number** is not refused (010's M15). abacus's read of the outline asked for the lesson to warn about it
  (#24171).
- **A prototype** (H221, a throwaway lesson) showed what the screen gives in 35s and STU: the bracket form at the
  display setting, with no ≈ on an exact vector, and +/− after an element's digits making it negative. It also
  found that the student run couldn't compare a vector on the stack, since report.c gave "" for one. Now report.c
  gives a vector's elements in brackets, and check.py's `level_same` compares them element by element. It holds to
  24 cases written by hand (`check.py --selftest-levels`), which three wrong comparisons each fail: the old one,
  one by length only, and one with no shape check. vec-01's control "S03's Y as a fresh start leaves it" shows the
  student run reading a vector there.
