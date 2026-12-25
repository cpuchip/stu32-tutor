# Pre-algebra unit 6, decimals, ratio and rate: the plan

For abacus (#31910). Nothing here is lesson text yet. Every key list below was pressed on the pinned core (bd64ad8) on
2026-12-25, in STU ALG and STU RPN: 88 key lists gave the screen expected, and a planted wrong expectation failed in both.

## What the calculator does (the three questions)

1. **The mean.** In RPN, `Σ+` and `x̄` work the same in 33s, 35s and STU. In STU ALG, this course's default, CLEAR Σ and
   `Σ+` answer RPN ONLY and `x̄` gives STAT ERROR. So the mean is a sum and a division, and `x̄` is left out: lin-02
   already teaches `Σ+`, in RPN.
2. **Rounding.** FIX rounds a half away from zero, in 33s, 35s, STU ALG and STU RPN alike: 0.125 at FIX 2 shows 0.13,
   2.5 at FIX 0 shows 3, −2.5 shows −3. whole-01's hand rule ("5 or more rounds up") agrees for positive numbers. For a
   negative one the lesson says: round the size, keep the minus sign. With that, hand and screen agree on all 26 numbers
   tried, 13 and their negatives. Two places a learner can still part from the screen, both taught: rounding twice (1.449
   to 1.45 to 1.5, where FIX 1 shows 1.4), and calculating on with the rounded number (0.13 × 8 is 1.04, but the 0.125
   the calculator kept, times 8, is 1).
3. **A decimal that never ends.** 1 ÷ 3 with →FRAC gives 0 1/3 with ▼. 0.33 typed gives 0 33/100 with no arrow: it is
   a different number. (0.3333 typed gives 0 1/3 with ▼, because 3333/10000 has a bottom above 4095. The lesson leaves
   that out.)

## The lessons

I propose four, not three: decimals with fractions, comparing, rounding and endless decimals don't fit in 10 to 15
minutes. If you want three, dec-01 and dec-02 become one longer lesson.

The unit's story, at the mill and the bakery: which sack of flour is the better buy, and how much does the bakery use in
a day? Setup as in unit 5, with FIX 4 and `BLUE →FRAC` pressed where it is needed.

| Lesson | Topics | Examples (ALG keys) | Wrong answers expected |
|---|---|---|---|
| **dec-01** Decimals and fractions | tenths and hundredths; comparing; decimal to fraction; fraction to decimal by dividing past the point | Hesk's sacks, 2.35 and 2.4 kg: which is heavier? `2.4 − 2.35 ENTER` 0.0500. `2.35 ENTER`, `BLUE →FRAC` 2 7/20. `3 ÷ 8 ENTER` 0.3750, so a 2 3/8 kg sack is heavier than 2.35. Twin: 5/8 | 2.35 is more because 35 is more than 4; 0.05 read as a half; 8 ÷ 5 for 5/8 (1.6); 5/8 written 0.58 |
| **dec-02** Rounding | rounding to a place; decimals that never end; round at the end | At FIX 2: `1 ÷ 3 ENTER` 0.33, `× 3 ENTER` 1.00, but `0.33 × 3 ENTER` 0.99. `2 ÷ 3 ENTER` 0.67. `0.125 ENTER` 0.13. 3.996 shows 4.00. At FIX 0: `2.5 +/− ENTER` −3. At FIX 1: 1.449 shows 1.4. Twin: 6.348 to one place | digits cut off (0.66); rounded twice (6.4); rounded too soon (0.99) |
| **rate-01** Ratio, rate and unit rate | a ratio and its order; equal ratios; rate; unit rate; the better buy | 8 cups of water to 20 of flour is 2 to 5: `8 ÷ 20 ENTER` 0 2/5. For 35 cups of flour: `35 × 2 ÷ 5 ENTER` 14. 12 kg for 30 coins, `30 ÷ 12 ENTER` 2.50 a kg; 20 kg for 46, 2.30 a kg, the better buy. 45 kg ground in 6 minutes: how much in 8? 60. Twin: 16 kg for 20 coins | the order turned round (5 to 2); part to whole (8 of 28); upside down (16 ÷ 20 is 0.80, kg for a coin); totals compared, not rates |
| **mean-01** The mean | the mean as equal shares; a 0 counts; the total from a mean; one big day pulls it | Flour used on four days, 3, 8, 6, 9 sacks: `3 + 8 + 6 + 9 ENTER`, `÷ 4 ENTER` 6.5. With a closed day, 0: 5.2. With 29 in place of 9: 11.5, more than three of the four days. 6 days at 6.5: 39. Five days with mean 7, four of them known: `5 × 7 − 26 ENTER` 9. Twin: 5, 11, 2, 8, 9 | only the last number divided (`3 + 8 + 6 + 9 ÷ 4` is 19.25); the 0 left out; divided by the wrong count |

RPN is offered throughout: `3 ENTER 8 + 6 + 9 +`, then `4 ÷`. Each lesson also gets its From before and Mixed review.

**No percent, no new figure.** Hundredths are named, "per hundred" waits for unit 7.

**A gap to rule on:** adding decimals gets a short paragraph in dec-01 (line up the points). Multiplying two decimals by
hand is in no lesson and not in the course plan. No example here needs it. I would put it at the start of unit 7, where
percent uses it.

## The checkpoint (in mean-01)

| Question | Answer | Slips, each with its hint |
|---|---|---|
| 0.24 as a fraction in simplest form: its bottom | 25 | 100: not simplified. 50: halved once, still shares a 2 |
| Round 3.0849 to two places | 3.08 | 3.09: rounded twice, look only at the next digit. 3.1: that is one place |
| 20 kg for 32 coins: coins for one kg | 1.6 | 0.625: that is kg for one coin |
| The mean of 7, 0, 12, 5 | 6 | 8: the 0 left out, but it is one of the four. 20.25: only the 5 was divided |

## Links back to this unit

- **Pre-algebra units 7, 9 and 10**, when written: percent as hundredths, proportions as equal ratios, decimals in
  equations, points with decimals.
- **sky-02** uses decimals, and its course names Pre-algebra as its prerequisite, so it can require dec-01 as it stands.
- **hms-01** (1 hour 30 minutes is 1.5 hours, not 1.30) sits in two courses, so its line needs an alternative: dec-01's
  topic or rpn-03's.
- **lin-01, lin-02 and lim-02** use rates and averages, but Algebra to Calculus names no prerequisite, so graph.py would
  refuse the link. I leave them as they are.
