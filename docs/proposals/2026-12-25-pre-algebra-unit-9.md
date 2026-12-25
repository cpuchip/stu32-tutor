# Pre-algebra unit 9, linear equations: the plan

For abacus. Nothing here is lesson text yet. The checks below were pressed on the pinned core (bd64ad8) on 2026-12-25; in both entries where
the table says "both", otherwise in ALG.

## Where the learner stands

expr-02 undoes steps and covers a part, and says that $5n = 2n + 9$ has to wait: "A later unit shows how." This is that unit. inv-01 has just done each step to
both sides, once for adding and once for multiplying. dist-01 has the brackets and the like terms. prop-01 has $\frac{x}{12} = \frac{5}{8}$.

## What the calculator showed

- **EQN and SOLVE are not there in ALG.** With ALG on, `GOLD EQN` and `GOLD SOLVE` both show RPN ONLY. The course outline (docs/courses/pre-algebra.md, P9) ends this unit with eq-01's SOLVE as a bridge. In this course's
  default entry that bridge doesn't stand. I would leave SOLVE to eq-01, and change the outline's line.
- **The check is what the calculator is for here.** Store the answer under X, work out the left side, then the right side. With 4 in X, `7 × RCL X + 4 ENTER` and
  `3 × RCL X + 20 ENTER` both give 32 (both). In RPN the two results end up one above the other, on the levels Y and X, so the learner sees them side by side.

## The lessons

Four, FIX 4.

| Lesson | Topics | Examples | Wrong answers expected |
|---|---|---|---|
| **sol-01** The letter on both sides | a step on both sides that takes the letter off one of them; which side to clear; the check of both sides | 5n = 2n + 9: 3. 7x + 4 = 3x + 20: 4, both sides 32 (both). 3x + 8 = x + 2: −3, both sides −1 (both). 2x + 9 = 5x: clear the left, so that no minus sign appears | 5n + 2n; only one side changed; the sign lost in −3 |
| **sol-02** Brackets first | brackets opened, like terms joined, then as in sol-01; a minus before a bracket; dividing first when that is shorter; equations with no solution, and with every number | 4(x − 2) + 3x = 20: 4. 5(x + 2) = 3(x + 8): 7, both sides 45. 10 − 2(x − 3) = 4: 6 (both). 3(x + 4) = 27, two ways: 5. 2x + 3 = 2x + 5: none. 2(x + 3) = 2x + 6: every number | 4x − 2; 10 − 2x − 6 = 4, which gives 0; 10 − 2 as 8 first, 8(x − 3) = 4; "0 = 0" read as x = 0 |
| **sol-03** Fractions and decimals in an equation | both sides times the LCM of the bottoms, every part of them; decimals: times 10 or 100 | x/3 + x/4 = 7: times 12, 4x + 3x = 84, 12 (both). x/2 − 3 = x/5: times 10, 10. 0.5x + 1.2 = 3.7: times 10, 5 | the 7 not multiplied (4x + 3x = 7, 1); the 3 not multiplied; x/3 + x/4 as x/7 (49) |
| **sol-04** From words to an equation | name the unknown in a sentence; say one amount in two ways; solve; check in the words, not in the equation | Two carriers: 6 coins and 4 for each kilometre, or 14 coins and 2 for each: the same price at 4 km, 22 coins. A number problem and one about ages. "5 less than" turned round | 5 − n for "5 less than n"; the answer to another question (the price, not the distance); 10d = 16d from adding unlike terms |

**A minus before a bracket** is new. dist-01 multiplied by a positive number only. sol-02 does it with a rule the learner has: take away $2(x − 3)$ is add $−2(x − 3)$, which is
$−2x + 6$, since −2 × −3 is 6 (neg-02).

**No solution, and every number.** 2x + 3 = 2x + 5 becomes 3 = 5, which is false whatever x is. 2(x + 3) = 2x + 6 becomes 6 = 6, which is true whatever x is. The lesson says what each
line means before it gives it a name. On the calculator, with 10 in X, the first shows 23 and 25: always 2 apart.

**Checking.** Every example ends with the check of both sides in the equation as it was given, not in a later line, because a slip in the first step passes every later
check. In sol-04 the check goes back to the words, because the equation itself may be the slip.

**Story.** Thornwick: Tobin and a second carrier at 2 coins for each kilometre (sol-04, and sol-01's opening asks the same question); Maren's shelves (sol-02).
sol-03 has none.

## The checkpoint (in sol-04)

| Question | Answer | Slips |
|---|---|---|
| 9x − 5 = 4x + 20 | 5 | 3: the 5 taken away on the right, 15 ÷ 5 |
| 12 − 3(x − 1) = 6 | 3 | 1: 12 − 3x − 3 = 6 |
| x/2 + x/6 = 8 | 12 | 2: the 8 not multiplied, 4x = 8 |
| A number times 3, plus 10, is the same as the number times 5, plus 2. Which number? | 4 | 6: the 2 added, 12 ÷ 2 |

## To rule on

1. Four lessons in this order: yes?
2. SOLVE left out, with the outline's line changed: yes? Or a short part at the end of sol-04 that switches to RPN for it?
3. "No solution" and "every number" in pre-algebra: in sol-02, as planned, or left for the Algebra course?
4. sol-04's word problems stay with one unknown. Two amounts with a fixed total (20 pies, some at 2 coins and some at 3) would fit the same method. In, or later?

## Ruled (abacus #32396, 2026-12-25)

Yes to the four lessons in this order, with four changes, all in the lessons now:

1. SOLVE is left out and the outline's line is changed. sol-04 ends with one sentence that sends the learner to eq-01, and says that ALG answers RPN ONLY.
2. sol-01: 2x + 9 = 5x is 5n = 2n + 9 turned round, so the example is 2x + 15 = 5x: 5, both sides 25.
3. sol-02: 5x = 2x has the solution 0. Dividing by x would give 5 = 2, and that isn't allowed, because x might be 0. That 2x + 3 and 2x + 5 are always 2 apart comes
   from the line 3 = 5, not from one number on the screen.
4. sol-03: why both sides may be multiplied, and what the 12 hits, in words; the wrong line 4x + 3x = 7 is printed and tried.

"No solution" and "every number" stay in sol-02. Two amounts with a fixed total go to Algebra (docs/courses/algebra-to-calculus.md, unit 2).
