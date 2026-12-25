---
id: sol-01
title: The letter on both sides
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation equation undoing check-by-putting-back store-letter add-negatives sign-rules like-terms expand-letter zero-and-one undo-fraction
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Hesk
voices: story plain
---

# The letter on both sides

<voice v="story">Hesk has a balance scale at the mill in Thornwick. Five equal bags of flour lie on the left pan. On the right lie two of the same bags and a weight of 9 kilograms, and the scale is level.</voice><voice v="plain">On the left pan of a balance scale lie five equal bags of flour. On the right lie two of the same bags and a weight of 9 kilograms, and the scale is level.</voice>
What does one bag weigh? With $n$ for the kilograms in a bag, the scale says

$5n = 2n + 9$

The letter stands on both sides, so there is no single part to cover and nothing to undo yet (expr-02). This lesson shows what to do first.

## From before

```item SL1F1
prompt: Solve $3n + 7 = 25$ by undoing.
topics: undoing
answer: type
calculator: no
slip: SL1F1A | stopped after one step | $25 − 7$ undoes the + 7. The × 3 still has to be undone.
```

```item SL1F2
prompt: Put $2x + 6x$ together. Which number stands before the $x$?
operands: 2, 6
topics: like-terms
answer: type
calculator: no
slip: SL1F2A | multiplied | Two of something and six more of it: add, $2 + 6$.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Take the same from both pans

Take two bags off each pan. The scale stays level, because the same was taken from both. On the left, five bags less two bags are three bags. On the right, only the 9 kilograms are left:

$3n = 9$

Now the letter is on one side alone. Divide both sides by 3: $n = 3$. A bag weighs 3 kilograms.

In symbols, you took $2n$ from both sides. $5n − 2n$ is $3n$, and $2n − 2n$ is 0.

Check in the equation you started with, one side at a time. The left side, $5n$:

```keys A01 entry=alg
5 × 3 ENTER
```

```keys A01 entry=rpn
5 ENTER 3 ×
```

The screen shows <disp v="A01">15.0000</disp>. The right side, $2n + 9$:

```keys A02 entry=alg
2 × 3 + 9 ENTER
```

```keys A02 entry=rpn
2 ENTER 3 × 9 +
```

The screen shows <disp v="A02">15.0000</disp>. Both sides give the same, so 3 is right.

```item SL1T1
prompt: Solve $6n = 2n + 20$.
twin: A02
topics: letter-both-sides
answer: type
calculator: no
slip: SL1T1A | the $2n$ added | Take $2n$ from both sides. $6n − 2n$ is $4n$, not $8n$.
```

## Letters and numbers on both sides

$7x + 4 = 3x + 20$

First take the letter off one side. Take $3x$ from both sides:

$4x + 4 = 20$

This is the kind you know. Take 4 from both sides, $4x = 16$, and divide both sides by 4: $x = 4$.

To check, store the 4 under X, and let the calculator put it in for the letter.<entry e="rpn"> (This X is the letter you store under, not the level X of the stack.)</entry>

```keys B01
4 STO X
```

The screen shows <disp v="B01">4.0000</disp>. Carrying on, the left side:

```keys B02 entry=alg after=B01
7 × RCL X + 4 ENTER
```

```keys B02 entry=rpn after=B01
7 ENTER RCL X × 4 +
```

The screen shows <disp v="B02">32.0000</disp>. Carrying on, the right side:

```keys B03 entry=alg after=B02
3 × RCL X + 20 ENTER
```

```keys B03 entry=rpn after=B02
3 ENTER RCL X × 20 +
```

The screen shows <disp v="B03">32.0000</disp>. Both sides are 32, so $x = 4$ is right.<entry e="rpn"> In RPN the left side's 32 now stands just above it, on level Y. You can compare the two at a glance.</entry>

```why
ask: Why check both sides, and not just one?
because: One side alone gives 32 and nothing to compare it with. The equation says that the two sides are equal, so both must come to 32.
```

```item SL1T2
prompt: Solve $8x + 3 = 5x + 24$.
twin: B03
topics: letter-and-numbers
answer: type
calculator: no
slip: SL1T2A | the 3 added | The 3 is added on the left. Take 3 from both sides: $24 − 3$.
slip: SL1T2B | stopped one step early | $3x$ is 21. Divide both sides by 3.
```

## Which side to clear

You may take the letter off either side. In $2x + 15 = 5x$ the left side has fewer $x$s, so clear the left. Take $2x$ from both sides:

$15 = 3x$

Divide both sides by 3: $5 = x$. That says the same as $x = 5$, since equal is equal in either direction. (Taking $5x$ away instead would also work, but it leaves $−3x + 15 = 0$, with a minus sign to look after.)

Check the left side:

```keys C01 entry=alg
2 × 5 + 15 ENTER
```

```keys C01 entry=rpn
2 ENTER 5 × 15 +
```

The screen shows <disp v="C01">25.0000</disp>. And the right:

```keys C02 entry=alg
5 × 5 ENTER
```

```keys C02 entry=rpn
5 ENTER 5 ×
```

The screen shows <disp v="C02">25.0000</disp>.

```item SL1T3
prompt: Solve $3x + 24 = 7x$.
twin: C02
topics: which-side
answer: type
calculator: no
slip: SL1T3A | the $3x$ added | Take $3x$ from both sides. On the right, $7x − 3x$ is $4x$, not $10x$.
```

## An answer below zero

$3x + 8 = x + 2$

Take $x$ from both sides. $x$ is $1x$, so $3x − x$ is $2x$: $2x + 8 = 2$. Take 8 from both sides: $2x = −6$, because $2 − 8$ is −6. Divide by 2: $x = −3$.

An answer below zero is an answer like any other. Check it the same way:

```keys D01
3 +/− STO X
```

The screen shows <disp v="D01">-3.0000</disp>. Carrying on, the left side:

```keys D02 entry=alg after=D01
3 × RCL X + 8 ENTER
```

```keys D02 entry=rpn after=D01
3 ENTER RCL X × 8 +
```

The screen shows <disp v="D02">-1.0000</disp>. Carrying on, the right side:

```keys D03 entry=alg after=D02
RCL X + 2 ENTER
```

```keys D03 entry=rpn after=D02
RCL X 2 +
```

The screen shows <disp v="D03">-1.0000</disp>. Both sides are −1.

```item SL1T4
prompt: Solve $5x + 14 = 2x + 2$.
twin: D03
topics: answer-below-zero
answer: type
calculator: no
slip: SL1T4A | the sign lost | $2 − 14$ is below zero: −12. Then divide by 3.
```

## Exercises

By hand first, then check.

1. Solve $9n = 4n + 30$.
2. Solve $6x + 1 = 2x + 29$.
3. Solve $x + 18 = 4x$.
4. Solve $5x + 9 = 3x + 1$.

## Answers

1. Take $4n$ from both sides: $5n = 30$, so $n = 6$. The left side, and then the right:

   ```keys E01 entry=alg
   9 × 6 ENTER
   ```

   ```keys E01 entry=rpn
   9 ENTER 6 ×
   ```

   The screen shows <disp v="E01">54.0000</disp>.

   ```keys E01B entry=alg
   4 × 6 + 30 ENTER
   ```

   ```keys E01B entry=rpn
   4 ENTER 6 × 30 +
   ```

   The screen shows <disp v="E01B">54.0000</disp>.

2. Take $2x$ from both sides: $4x + 1 = 29$. Then $4x = 28$, so $x = 7$.

   ```keys E02 entry=alg
   6 × 7 + 1 ENTER
   ```

   ```keys E02 entry=rpn
   6 ENTER 7 × 1 +
   ```

   The screen shows <disp v="E02">43.0000</disp>.

   ```keys E02B entry=alg
   2 × 7 + 29 ENTER
   ```

   ```keys E02B entry=rpn
   2 ENTER 7 × 29 +
   ```

   The screen shows <disp v="E02B">43.0000</disp>.

3. Take $x$ from both sides: $18 = 3x$, so $x = 6$.

   ```keys E03 entry=alg
   6 + 18 ENTER
   ```

   ```keys E03 entry=rpn
   6 ENTER 18 +
   ```

   The screen shows <disp v="E03">24.0000</disp>.

   ```keys E03B entry=alg
   4 × 6 ENTER
   ```

   ```keys E03B entry=rpn
   4 ENTER 6 ×
   ```

   The screen shows <disp v="E03B">24.0000</disp>.

4. Take $3x$ from both sides: $2x + 9 = 1$. Then $2x = −8$, so $x = −4$.

   ```keys E04 entry=alg
   5 × 4 +/− + 9 ENTER
   ```

   ```keys E04 entry=rpn
   5 ENTER 4 +/− × 9 +
   ```

   The screen shows <disp v="E04">-11.0000</disp>.

   ```keys E04B entry=alg
   3 × 4 +/− + 1 ENTER
   ```

   ```keys E04B entry=rpn
   3 ENTER 4 +/− × 1 +
   ```

   The screen shows <disp v="E04B">-11.0000</disp>.

## Mixed review

```item SL1M1
prompt: Solve $10x + 2 = 4x + 20$.
topics: letter-and-numbers
answer: type
calculator: no
slip: SL1M1A | stopped one step early | $6x$ is 18. Divide both sides by 6.
```

```item SL1M2
prompt: $3(x + 5)$ is the same as $3x$ plus which number?
operands: 3, 5
topics: expand-letter
answer: type
calculator: no
slip: SL1M2A | only the letter multiplied | The 3 multiplies every part, the 5 as well.
slip: SL1M2B | added instead | The 3 multiplies the 5. It isn't added to it.
```

```item SL1M3
prompt: Solve $n + 12 = 5n$.
topics: which-side
answer: type
calculator: no
slip: SL1M3A | the $n$ added | Take $n$ from both sides. On the right, $5n − n$ is $4n$, not $6n$.
```

```item SL1M4
prompt: Solve $\frac{2}{3} × n = 12$.
operands: 2, 3, 12
topics: undo-fraction
answer: type
calculator: no
slip: SL1M4A | multiplied by the same fraction | Multiply both sides by the reciprocal, $\frac{3}{2}$, so that $1n$ is left.
```
