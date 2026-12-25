# Pre-algebra unit 7, percent and proportion: the plan

For abacus. Nothing here is lesson text yet. Every key list below was pressed on the pinned core (bd64ad8) on 2026-12-25, in STU
ALG and STU RPN.

## What the calculator does

**The % key is not for this unit's main path.** In ALG, this course's default, `%` is a function of two numbers:
`GOLD % 80 GOLD , 15 ENTER` is 15% of 80 (the line reads %(80,15)). `200 GOLD %` and `200 × 15 GOLD %`, which a
learner may well try, end in SYNTAX ERROR. `%CHG` is the same: `BLUE %CHG 50 GOLD , 65 ENTER` is 30. In RPN they are `80 ENTER 15 GOLD %` and
`50 ENTER 65 BLUE %CHG`. So the lessons work with the decimal, 0.15 × 80, which is also what the hand does, and one short part of
pct-02 shows the two keys as a check, with the SYNTAX ERROR named, since a learner may try it.

## The lessons

Four, FIX 2 for the percents (they are prices), FIX 4 for the other two. The story: a market day in Thornwick.

| Lesson | Topics | Examples (ALG keys) | Wrong answers expected |
|---|---|---|---|
| **dec-03** Multiplying and dividing decimals | tenths times tenths are hundredths; the size checked first; dividing by a decimal: both numbers times 10 or 100 | `0.3 × 0.2 ENTER` 0.0600. 2.5 kg at 1.4 coins: 25 × 14 = 350 hundredths, 3.5. `1.2 × 0.35 ENTER` 0.4200. `4.5 ÷ 0.5 ENTER` 9: how many halves. `3.6 ÷ 0.24 ENTER` 15 (360 ÷ 24). Twin: 0.4 × 0.7 | 0.6 for 0.3 × 0.2; a product always larger; 0.9 for 4.5 ÷ 0.5; only one number multiplied by 10 |
| **pct-01** Percent | per hundred; percent, decimal and fraction; a percent of a number; one number as a percent of another | 35% is 0.35, `35 ÷ 100 ENTER` with `BLUE →FRAC` 0 7/20. `0.15 × 80 ENTER` 12. `0.08 × 250 ENTER` 20. 18 of 24: `18 ÷ 24 × 100 ENTER` 75. By hand: 10%, then half of it | 8% as 0.8 (200); the percent of the wrong number (24 ÷ 18); 15 taken as coins |
| **pct-02** Up and down by a percent | up and down in one step; the percent of a change; back to the price before; the two keys | `80 × 1.15 ENTER` 92. `60 × 0.75 ENTER` 45. 50 to 65: `() 65 − 50 ▶ ÷ 50 × 100 ENTER` 30. 80 to 60 is −25, but 60 to 80 is 33.33. 200 up 10%, then down 10%: 198. 48 after 20% off: `48 ÷ 0.8 ENTER` 60 | 60 × 0.25; divided by the new number; up and down cancel (200); 48 × 1.2 (57.60) |
| **prop-01** Proportion | two equal ratios with one number missing; solving by undoing; which things are in proportion, and which are not | $\frac{x}{12} = \frac{5}{8}$: `5 ÷ 8 × 12 ENTER` 7.5. A map, 2 cm for 5 km: 7 cm is `5 ÷ 2 × 7 ENTER` 17.5. $\frac{12}{x} = \frac{3}{5}$: 20. Three loaves bake in 40 minutes; six in the same oven take 40, not 80 | the same amount added to both; the ratio turned round; proportion used where there is none |

**Solving by undoing, not by "cross-multiplying".** expr-02 taught undoing, and multiplying both sides by 12 is one more use of
it. Where the unknown is the bottom, the lesson turns both fractions over first. The words "cross-multiply" appear once, for a
learner who hears them elsewhere, with why it is the same two steps.

**Names.** num-04 already has the topics `percent` and `percent-change`, for the keys. The new ones are percent-hundredths,
percent-of, what-percent, percent-step, percent-from-change, percent-before.

## The checkpoint (in prop-01)

| Question | Answer | Slips |
|---|---|---|
| 0.6 × 0.05 | 0.03 | 0.3: tenths times hundredths are thousandths |
| 6% of 150 | 9 | 90: 6% is 0.06, not 0.6 |
| A price goes from 40 to 34: by what percent does it fall? | 15 | 17.65: divided by the new price. 6: the coins, not the percent |
| 3 kg cost 7.5 coins; 8 kg at the same price | 20 | 12.5: 5 added to both |

## To rule on

1. Four lessons, with dec-03 first in unit 7: yes?
2. The % keys as one short part of pct-02, not the main path: yes?
3. No simple interest: exp-01 has compound growth, and this course doesn't lead there. Leave it out?
