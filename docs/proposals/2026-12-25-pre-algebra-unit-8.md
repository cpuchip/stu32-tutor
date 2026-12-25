# Pre-algebra unit 8, the properties of numbers: the plan

For abacus. Nothing here is lesson text yet. The key lists below (in code marks, with ENTER) were pressed on the pinned core
(bd64ad8) on 2026-12-25, in STU ALG and STU RPN; a sum written without keys was only worked by hand.

## What it is for

The course has used these rules without naming them. Unit 9 (equations with the letter on both sides) needs two of them by hand: the
distributive rule, and adding like terms. So the unit teaches each rule as something that saves work or stops a mistake, with its name
second, and it is honest about where each rule ends.

## What the calculator showed

- With FIX 4, `1.4142 × 1.4142 ENTER` shows **2.0000**, and it isn't 2: it is 1.99996164. `√x 2 ▶ × √x 2 ENTER` shows 2.0000 too. So no screen can
  tell a learner that a number squared is exactly 2, and root-01 is built on that: the hand shows what the screen can't.
- In ALG √x comes before its number: `√x 2 ENTER` gives 1.4142, the line SQRT(2). `2 √x ENTER` ends in SYNTAX ERROR. The same holds for 1/x (INV(8)).
- `1 ÷ 0 ENTER` and `0 ÷ 0 ENTER` both say DIVIDE BY 0. The message is the same, but the reasons differ: no number works, or every number does.
- DISP ALL shows √2 as 1.4142135623730950488: 20 digits, where the calculator keeps 34. The syllabus line "√2 to 34 digits" is more than the
  screen gives. The lesson says that the screen's digits are some of the number's, and doesn't count them.
- In RPN, `7 ENTER 12 x↔y −` gives 5, where `7 ENTER 12 −` gives −5: the swap key matters for − and ÷ alone.

## The lessons

Four, FIX 4.

| Lesson | Topics | Examples (ALG keys) | Wrong answers expected |
|---|---|---|---|
| **order-01** Any order, any grouping | + and × in any order (commutative), in any groups (associative); − and ÷ in neither; a − made into adding a negative, which may move | 38 + 75 + 62: 38 and 62 first, 175. `25 × 17 × 4 ENTER` 1,700, by 25 × 4. `7 − 12 ENTER` −5, not 5. `12 − 7 − 2 ENTER` 3, but `12 − () 7 − 2 ▶ ENTER` 7. `24 ÷ 6 ÷ 2 ENTER` 2, `24 ÷ () 6 ÷ 2 ▶ ENTER` 8. 15 − 9 + 6 is 12 | 15 − 9 + 6 as 0 (9 + 6 first); 20 − 8 − 5 as 17; 6 ÷ 24 as 4 |
| **dist-01** Multiplying a sum | 6 × (100 − 2); each part gets multiplied (distributive); backwards, a shared factor taken out; with a letter: 4(x + 3) = 4x + 12; like terms: 3x + 5x = 8x | `6 × () 100 − 2 ▶ ENTER` 588, `6 × 100 − 6 × 2 ENTER` 588, `6 × 100 − 2 ENTER` 598. 8 × 17 + 8 × 3 = 8 × 20 = 160. 4(x + 3) with 5 in X: 32, 4x + 12: 32, 4x + 3: 23 | 6 × 98 as 598; 4(x + 3) as 4x + 3; 3x + 5x as 8x²; 3x + 5 as 8x |
| **inv-01** 0, 1 and undoing | adding 0 and multiplying by 1 change nothing; opposites add to 0; reciprocals multiply to 1; so each undoing step of expr-02 is one of these; dividing by 0 | `1/x 8 ENTER` 0.1250, then × 8 is 1. The reciprocal of 2/3 is 3/2. `1 ÷ 0 ENTER` DIVIDE BY 0, `0 ÷ 5 ENTER` 0 | the reciprocal of 8 as −8; 0 ÷ 5 and 5 ÷ 0 mixed up; the opposite of −3 as −3 |
| **root-01** Numbers that are not fractions | squares and square roots by hand; a root between two whole numbers; rational: a fraction, whose decimal ends or repeats; √2 is not one, with the reason; which roots are whole | `√x 9 ENTER` 3. A square of area 2: 1.41² is 1.9881, 1.42² is 2.0164. `1.4142 × 1.4142 ENTER` 2.0000, but by hand its last digit is 2 × 2 = 4, eight places down. √50 is just over 7 | √16 as 8 (halved); √50 as 25; "0.3333… is irrational, since it never ends"; 3.14 as irrational |

**Why √2 is not a fraction**, in factor-01's terms: if a/b squared were 2, then a × a = 2 × b × b. In a × a every prime comes an even number of times, and so it does
in b × b. The extra 2 on the right makes the 2s odd on one side and even on the other. A number has only one prime factorization, so that can't be. Six
lines, for a learner who wants them, after the statement and not in its way.

**Where each rule is said to end.** "Any order" is for + alone or × alone, never for a mix: 2 + 3 × 4 stays 14 (expr-01). An unending decimal isn't
enough for irrational: 0.3333… repeats and is 1/3 (dec-02). A negative number has no square root "among the numbers of this course".

**Story.** Thornwick: Hesk stacks sacks at the mill (order-01), Maren packs 98 loaves as 100 less 2 (dist-01), and a square yard of area 2 is staked out
(root-01). inv-01 has none.

**Unit 9 after it** needs dist-01 (both its rules) and inv-01.

## The checkpoint (in root-01)

| Question | Answer | Slips |
|---|---|---|
| 20 − 8 − 5 | 7 | 17: 8 − 5 done first |
| 7 × 103 without a calculator | 721 | 703: only the 100 multiplied |
| 5(x − 3), worked out for x = 20 | 85 | 97: 5 × 20 − 3 |
| Which whole number is √50 closest to? | 7 | 25: halved |

## To rule on

1. Four lessons in this order: yes?
2. The names (commutative, associative, distributive, reciprocal, rational, irrational) each said once in bold and then used little: right for this course?
3. Like terms in dist-01, as the distributive rule read backwards, and not in unit 9: yes?
4. The reason √2 is no fraction, in the text of root-01: keep, or leave it for the Algebra course?
