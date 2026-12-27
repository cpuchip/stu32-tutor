# frac-02 evidence: adding and subtracting fractions (pre-algebra unit 5)

## Expected values

Oracle: build/proto/frac02.py, in exact fractions, each value also asserted exact at 34 digits (no
accuracy arrow): 1/4 + 3/8 by LCM 8; the tops-and-bottoms slip, 4/12 = 1/3, below 3/8; 2/5 + 1/2 by
LCM 10; 7/8 − 1/4; 3/4 + 1/2 = 1 1/4; exercises 1/2 + 1/8, 3/5 − 1/10 (simplified to 1/2), 3/8 + 3/4 =
1 1/8. The hand-only 1/4 + 1/6 = 5/12 by LCM 12, and over 24 to the same 5/12, asserted. 7 examples
in both entries, displays at FRAC 4095 P.

## Non-author read (2026-10-09)

All values correct. Taken: why a common bottom is a common multiple (cutting pieces multiplies the
bottom), that any works and why the smallest; the examples never needed the LCM (each pair had one
bottom dividing the other), so 1/4 + 1/6 added, by hand since twelfths do not end; ÷ before + on the
line said, so frac-03's left to right is not misapplied; the multipliers shown; "simplify at the end"
in the method; "4 pieces of what size?"; four quarters make a whole.

## Checks

make check at be3617e, both entries, the student run in order. Controls (4): the slip quoted as the
answer; + typed for ÷; RPN taking away in the wrong order; the mixed number misquoted. All red.

## No decimals by hand before unit 6 (2026-12-26)

Found by a read of units 6 to 10 in one go: decimals are taught in unit 6. FR2M1 and FR2M3 asked for a sum and a difference as decimals; they are FR2M5 and FR2M6 now and ask for the top in simplest form. New IDs,
because a question that changes takes a new one.
A learner who had finished the lesson keeps it: each new question names the old one in a `was:` line, and a right answer to the old one
still counts. The new question shows no tick until it is answered. An old question left open or wrong leaves the lesson open.

## Notes from a blind read (2026-12-27)

F2T1 asked for the sum that the lesson works out a few lines later, and FR2M6 for its worked difference. They are F2T2 (1/3 + 1/5, the top over 15: 8) and FR2M7 (5/6 - 1/4 = 7/12) now, with `was:` lines.
