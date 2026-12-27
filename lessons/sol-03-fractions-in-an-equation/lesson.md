---
id: sol-03
title: Fractions in an equation
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation equation undoing check-by-putting-back store-letter lcm multiply-fractions decimal-arithmetic divide-decimals multiply-sum undo-fraction letter-both-sides letter-and-numbers answer-below-zero open-brackets
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
---

# Fractions in an equation

An equation with fractions or decimals in it is not a new kind of equation. One step turns it into the kind you know, with whole numbers. The whole lesson is about that
step: what to multiply by, why you may, and the part that people forget. Here the letter is never at the bottom; prop-01 shows what to do when it is.

## From before

```item SL3F1
prompt: What is the least common multiple of 4 and 6?
operands: 4, 6
topics: lcm
answer: type
calculator: no
slip: SL3F1A | the two multiplied | 24 is a common multiple. But count up in 6s: 6, 12. Does 4 divide 12?
```

```item SL3F2
prompt: Work out $\frac{2}{3} × 12$.
operands: 2, 3, 12
topics: multiply-fractions
answer: type
calculator: no
slip: SL3F2A | the fraction turned over | A third of 12 is 4, and two thirds are twice that.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Clearing the fractions

$\frac{x}{3} + \frac{x}{4} = 14$

The bottoms are 3 and 4, and their least common multiple is 12. So multiply both sides by 12. You may do that, since two equal things stay equal when both are multiplied by the same number (inv-01). And
12 times a sum is 12 times every part of it (dist-01):

$12 × \frac{x}{3} + 12 × \frac{x}{4} = 12 × 14$

3 thirds of $x$ make one $x$, so 12 thirds make $4x$, since $12 ÷ 3 = 4$. In the same way 12 quarters make $3x$, since $12 ÷ 4 = 3$:

$4x + 3x = 168$

No fraction is left. $7x = 168$, so $x = 24$.

```keys A01
24 STO X
```

The screen shows <disp v="A01">24.0000</disp>. Carrying on, a third of it and a quarter of it:

```keys A02 entry=alg after=A01
RCL X ÷ 3 + RCL X ÷ 4 ENTER
```

```keys A02 entry=rpn after=A01
RCL X 3 ÷ RCL X 4 ÷ +
```

The screen shows <disp v="A02">14.0000</disp>.

```item SL3T1
prompt: Solve $\frac{x}{2} + \frac{x}{5} = 35$.
twin: A02
operands: 2, 5, 35
topics: clear-fractions
answer: type
calculator: no
slip: SL3T1A | the 35 not multiplied | 10 multiplies both sides: $5x + 2x = 350$.
slip: SL3T1B | the bottoms added | $\frac{x}{2} + \frac{x}{5}$ is not $\frac{x}{7}$. Multiply every part by 10.
slip: SL3T1C | the tops and the bottoms added | Halves and fifths are pieces of different sizes. Multiply every part by 10 first.
```

The part that people forget is the 14. It has no fraction, so it looks finished. But if only the left side is multiplied, the two sides are no longer equal:

$4x + 3x = 14$ is wrong.

It would give $x = 2$. Put that back:

```keys A03 entry=alg
2 ÷ 3 + 2 ÷ 4 ENTER
```

```keys A03 entry=rpn
2 ENTER 3 ÷ 2 ENTER 4 ÷ +
```

The screen shows <disp v="A03" e="alg">1.1667</disp><disp v="A03" e="rpn">≈1.1667</disp>, far from 14.

```why
ask: Why could you see without a calculator that 2 is wrong?
because: A third of 2 and a quarter of 2 are only small parts of 2. Together they can't come near 14.
```

## With the letter on both sides

$\frac{x}{2} − 6 = \frac{x}{5}$

The least common multiple of 2 and 5 is 10. Multiply every part on both sides, the 6 as well:

$5x − 60 = 2x$

Take $2x$ from both sides and add 60: $3x = 60$, so $x = 20$.

```keys B01
20 STO X
```

The screen shows <disp v="B01">20.0000</disp>. Carrying on, the left side:

```keys B02 entry=alg after=B01
RCL X ÷ 2 − 6 ENTER
```

```keys B02 entry=rpn after=B01
RCL X 2 ÷ 6 −
```

The screen shows <disp v="B02">4.0000</disp>. Carrying on, the right side:

```keys B03 entry=alg after=B02
RCL X ÷ 5 ENTER
```

```keys B03 entry=rpn after=B02
RCL X 5 ÷
```

The screen shows <disp v="B03">4.0000</disp>.

```item SL3T4
was: SL3T2
prompt: Solve $\frac{x}{4} − 12 = \frac{x}{10}$.
twin: B03
operands: 4, 12, 10
topics: fractions-both-sides
answer: type
calculator: no
slip: SL3T4A | the 12 not multiplied | 20 multiplies every part, the 12 as well: $5x − 240 = 2x$.
```

## Decimals

$0.5x + 1.2 = 3.7$

These are tenths, so multiply every part on both sides by 10:

$5x + 12 = 37$

Take 12 from both sides, $5x = 25$, and divide: $x = 5$.

```keys C01 entry=alg
0.5 × 5 + 1.2 ENTER
```

```keys C01 entry=rpn
0.5 ENTER 5 × 1.2 +
```

The screen shows <disp v="C01">3.7000</disp>.

You can also leave the decimals as they are: $0.5x = 2.5$, and $2.5 ÷ 0.5$ is 5. Both ways are right. If there are hundredths, multiply by 100.

```item SL3T3
prompt: Solve $0.3x + 0.8 = 2.9$.
twin: C01
topics: clear-decimals
answer: type
calculator: no
slip: SL3T3A | only the first part multiplied | 10 multiplies every part: $3x + 8 = 29$.
```

## Exercises

By hand first, then check.

1. Solve $\frac{x}{4} + \frac{x}{6} = 15$.
2. Solve $\frac{x}{3} + 2 = \frac{x}{2}$.
3. Solve $0.4x − 1.5 = 2.1$.
4. Solve $0.15x + 2 = 5$.

## Answers

1. Multiply every part by 12: $3x + 2x = 180$. So $5x = 180$, and $x = 36$.

   ```keys E01 entry=alg
   36 ÷ 4 + 36 ÷ 6 ENTER
   ```

   ```keys E01 entry=rpn
   36 ENTER 4 ÷ 36 ENTER 6 ÷ +
   ```

   The screen shows <disp v="E01">15.0000</disp>.

2. Multiply every part by 6: $2x + 12 = 3x$. Take $2x$ from both sides: $12 = x$. The left side, and then the right:

   ```keys E02 entry=alg
   12 ÷ 3 + 2 ENTER
   ```

   ```keys E02 entry=rpn
   12 ENTER 3 ÷ 2 +
   ```

   The screen shows <disp v="E02">6.0000</disp>.

   ```keys E02B entry=alg
   12 ÷ 2 ENTER
   ```

   ```keys E02B entry=rpn
   12 ENTER 2 ÷
   ```

   The screen shows <disp v="E02B">6.0000</disp>.

3. Multiply every part by 10: $4x − 15 = 21$. So $4x = 36$, and $x = 9$.

   ```keys E03 entry=alg
   0.4 × 9 − 1.5 ENTER
   ```

   ```keys E03 entry=rpn
   0.4 ENTER 9 × 1.5 −
   ```

   The screen shows <disp v="E03">2.1000</disp>.

4. 0.15 has hundredths, so multiply every part by 100: $15x + 200 = 500$. So $15x = 300$, and $x = 20$.

   ```keys E04 entry=alg
   0.15 × 20 + 2 ENTER
   ```

   ```keys E04 entry=rpn
   0.15 ENTER 20 × 2 +
   ```

   The screen shows <disp v="E04">5.0000</disp>.

## Mixed review

```item SL3M5
was: SL3M1
prompt: Solve $\frac{x}{2} + \frac{x}{8} = 20$.
operands: 2, 8, 20
topics: clear-fractions
answer: type
calculator: no
slip: SL3M5A | the 20 not multiplied | 8 multiplies both sides: $4x + x = 160$.
```

```item SL3M2
prompt: Solve $6x + 5 = 4x − 3$.
topics: answer-below-zero
answer: type
calculator: no
slip: SL3M2A | the sign lost | $−3 − 5$ is below zero: −8. Then divide by 2.
```

```item SL3M3
prompt: Solve $5(x − 2) = 3x$.
topics: open-brackets
answer: type
calculator: no
slip: SL3M3A | only the letter multiplied | The 5 multiplies the 2 as well: $5x − 10 = 3x$.
```

```item SL3M4
prompt: Solve $0.6x = 5.4$.
topics: clear-decimals
answer: type
calculator: no
slip: SL3M4A | only one side multiplied by 10 | 10 multiplies both sides: $6x = 54$.
```
