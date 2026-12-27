---
id: sol-02
title: Brackets in an equation
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation equation undoing check-by-putting-back store-letter sign-rules multiply-sum expand-letter like-terms zero-below letter-both-sides letter-and-numbers which-side unit-rate
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Maren
voices: story plain
---

# Brackets in an equation

<voice v="story">Maren has seven trays of rolls, with the same number on each. She takes 2 rolls off each of four trays, and leaves the other three full. Now there are 20 rolls in all.</voice><voice v="plain">Seven trays of rolls have the same number on each. From each of four trays 2 rolls are taken off, and the other three stay full. Now there are 20 rolls in all.</voice>
How many were on a tray at first? With $x$ for that number, four trays hold $x − 2$ each and three hold $x$:

$4(x − 2) + 3x = 20$

There are brackets in the way. This lesson opens them, also when a minus sign stands before them. Then it shows three kinds of equation that end in a surprise.

## From before

```item SL2F1
prompt: $5(x + 4)$ is the same as $5x$ plus which number?
operands: 5, 4
topics: expand-letter
answer: type
calculator: no
slip: SL2F1A | only the letter multiplied | The 5 multiplies every part, the 4 as well.
slip: SL2F1B | added instead | The 5 multiplies the 4. It isn't added to it.
```

```item SL2F2
prompt: Work out $−3 × (−7)$.
topics: sign-rules
answer: type
calculator: no
slip: SL2F2A | the sign kept | A negative times a negative is positive.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Open the brackets

Multiply every part in the brackets (dist-01): $4(x − 2)$ is $4x − 8$. So

$4x − 8 + 3x = 20$

Put the like terms together: $4x + 3x$ is $7x$.

$7x − 8 = 20$

Add 8 to both sides, $7x = 28$, and divide by 7: $x = 4$. There were 4 rolls on a tray.

Check in the first equation, with the brackets:<entry e="rpn"> (X is the letter to store under here, not the level X.)</entry>

```keys A01
4 STO X
```

The screen shows <disp v="A01">4.0000</disp>. Carrying on:

```keys A02 entry=alg after=A01
4 × () RCL X − 2 ▶ + 3 × RCL X ENTER
```

```keys A02 entry=rpn after=A01
4 ENTER RCL X 2 − × 3 ENTER RCL X × +
```

The screen shows <disp v="A02">20.0000</disp>.

```item SL2T1
prompt: Solve $3(x − 2) + 5x = 34$.
twin: A02
topics: open-brackets
answer: type
calculator: no
slip: SL2T1A | only the letter multiplied | The 3 multiplies the 2 as well: $3x − 6 + 5x = 34$.
```

With brackets on both sides, open both, and then go on as in sol-01:

$5(x + 2) = 3(x + 8)$

$5x + 10 = 3x + 24$

Take $3x$ and then 10 from both sides: $2x = 14$, so $x = 7$.

```keys B01
7 STO X
```

The screen shows <disp v="B01">7.0000</disp>. Carrying on, the left side:

```keys B02 entry=alg after=B01
5 × () RCL X + 2 ▶ ENTER
```

```keys B02 entry=rpn after=B01
5 ENTER RCL X 2 + ×
```

The screen shows <disp v="B02">45.0000</disp>. Carrying on, the right side:

```keys B03 entry=alg after=B02
3 × () RCL X + 8 ▶ ENTER
```

```keys B03 entry=rpn after=B02
3 ENTER RCL X 8 + ×
```

The screen shows <disp v="B03">45.0000</disp>.

```item SL2T4
was: SL2T2
prompt: Solve $6(x + 1) = 4(x + 6)$.
twin: B03
topics: open-brackets
answer: type
calculator: no
slip: SL2T4A | only the letters multiplied | Every part is multiplied: $6x + 6 = 4x + 24$.
```

## Sometimes, divide first

$3(x + 4) = 27$

You can open the brackets: $3x + 12 = 27$, then $3x = 15$, so $x = 5$. But here the whole left side is 3 times something, and 3 divides 27. Divide both sides by 3 first:

$x + 4 = 9$

So $x = 5$, in one step less. Both ways are right.

```keys C01 entry=alg
3 × () 5 + 4 ▶ ENTER
```

```keys C01 entry=rpn
3 ENTER 5 ENTER 4 + ×
```

The screen shows <disp v="C01">27.0000</disp>.

## A minus sign before the brackets

$10 − 2(x − 3) = 4$

Taking away $2(x − 3)$ is the same as adding $−2(x − 3)$. Now −2 multiplies every part: $−2 × x$ is $−2x$, and $−2 × (−3)$ is 6, because a negative times a negative is positive (neg-02). So the 6 is added:

$10 − 2x + 6 = 4$

The 10 and the 6 are plain numbers, so put them together. The $−2x$ keeps its minus sign (order-01):

$16 − 2x = 4$

Here $2x$ is taken away, so add $2x$ to both sides: $−2x + 2x$ is 0. That leaves $16 = 4 + 2x$. Take 4 from both sides, $12 = 2x$, so $x = 6$.

```keys F01
6 STO X
```

The screen shows <disp v="F01">6.0000</disp>. Carrying on:

```keys F02 entry=alg after=F01
10 − 2 × () RCL X − 3 ▶ ENTER
```

```keys F02 entry=rpn after=F01
10 ENTER 2 ENTER RCL X 3 − × −
```

The screen shows <disp v="F02">4.0000</disp>.

The usual slip is to write $10 − 2x − 6 = 4$. That leads to $x = 0$, and the check finds it out:

```keys F03 entry=alg
10 − 2 × () 0 − 3 ▶ ENTER
```

```keys F03 entry=rpn
10 ENTER 2 ENTER 0 ENTER 3 − × −
```

The screen shows <disp v="F03">16.0000</disp>, not 4.

```why
ask: Why is the 6 added, when the brackets say $x − 3$ and a minus stands before the 2?
because: $x − 3$ is 3 smaller than $x$, so twice it is 6 smaller than $2x$. If you take away all of $2x$, you take away 6 too many. So 6 has to be added back.
```

The sign depends on what stands inside. With a plus there, $−2 × 3$ is −6, so $10 − 2(x + 3)$ is $10 − 2x − 6$. Now you take away $2x$ and 6 more.

```item SL2T3
prompt: Solve $23 − 3(x − 2) = 8$.
twin: F03
topics: minus-bracket
answer: type
calculator: no
slip: SL2T3A | the sign not changed | $−3 × (−2)$ is 6, and it is added: $23 − 3x + 6 = 8$.
slip: SL2T3B | $23 − 3$ done first | Multiplying comes before taking away. The 3 belongs to the brackets.
```

## No number, or every number

$2x + 3 = 2x + 5$

Take $2x$ from both sides. The letter is gone, and what is left says $3 = 5$. That is false, whatever $x$ is. A number that makes an equation true is called a **solution**. This equation has **no solution**.

Try 10, to see what that looks like:

```keys G01
10 STO X
```

The screen shows <disp v="G01">10.0000</disp>. Carrying on, the left side:

```keys G02 entry=alg after=G01
2 × RCL X + 3 ENTER
```

```keys G02 entry=rpn after=G01
2 ENTER RCL X × 3 +
```

The screen shows <disp v="G02">23.0000</disp>. Carrying on, the right side:

```keys G03 entry=alg after=G02
2 × RCL X + 5 ENTER
```

```keys G03 entry=rpn after=G02
2 ENTER RCL X × 5 +
```

The screen shows <disp v="G03">25.0000</disp>.

The screen tells you only that 10 is not an answer. The line $3 = 5$ tells you that no other number is an answer either.

Now this one:

$2(x + 3) = 2x + 6$

Open the brackets: $2x + 6 = 2x + 6$. Take $2x$ from both sides, and $6 = 6$ is left. That is true, whatever $x$ is. So **every number** is a solution. One number that fits would not prove this. The line $6 = 6$ does.

## When the answer is 0

$5x = 2x$

Take $2x$ from both sides: $3x = 0$. Divide by 3: $x = 0$. The letter did not disappear, so this is not one of the two kinds above. 0 is the solution, a number like any other: $5 × 0$ and $2 × 0$ are both 0.

It is tempting to divide both sides by $x$, which leaves $5 = 2$, and to say "no solution". But you may divide only by a number that isn't 0 (inv-01). You don't know $x$ yet, so it might be 0, and here it is.

## Exercises

By hand first, then check.

1. Solve $2(x + 5) + x = 31$.
2. Solve $7(x − 1) = 4(x + 5)$.
3. Solve $8 − 5(x − 2) = 3$.
4. One of these has no solution, one is true for every number, and one has the solution 0. Which is which? $4x + 1 = 4x$, $3(x + 2) = 3x + 6$, $6x = x$.

## Answers

1. $2x + 10 + x = 31$, so $3x + 10 = 31$. Then $3x = 21$, so $x = 7$.

   ```keys E01 entry=alg
   2 × () 7 + 5 ▶ + 7 ENTER
   ```

   ```keys E01 entry=rpn
   2 ENTER 7 ENTER 5 + × 7 +
   ```

   The screen shows <disp v="E01">31.0000</disp>.

2. $7x − 7 = 4x + 20$. Then $3x = 27$, so $x = 9$. The left side, and then the right:

   ```keys E02 entry=alg
   7 × () 9 − 1 ▶ ENTER
   ```

   ```keys E02 entry=rpn
   7 ENTER 9 ENTER 1 − ×
   ```

   The screen shows <disp v="E02">56.0000</disp>.

   ```keys E02B entry=alg
   4 × () 9 + 5 ▶ ENTER
   ```

   ```keys E02B entry=rpn
   4 ENTER 9 ENTER 5 + ×
   ```

   The screen shows <disp v="E02B">56.0000</disp>.

3. $8 − 5x + 10 = 3$, so $18 − 5x = 3$. Add $5x$ to both sides and take 3 away: $15 = 5x$, so $x = 3$.

   ```keys E03 entry=alg
   8 − 5 × () 3 − 2 ▶ ENTER
   ```

   ```keys E03 entry=rpn
   8 ENTER 5 ENTER 3 ENTER 2 − × −
   ```

   The screen shows <disp v="E03">3.0000</disp>.

4. $4x + 1 = 4x$ leaves $1 = 0$, so it has no solution. $3(x + 2)$ is $3x + 6$, so the second is true for every number. $6x = x$ leaves $5x = 0$, so its solution is 0.

## Mixed review

```item SL2M1
prompt: Solve $2x + 21 = 5x$.
topics: which-side
answer: type
calculator: no
slip: SL2M1A | the $2x$ added | Take $2x$ from both sides. On the right, $5x − 2x$ is $3x$, not $7x$.
```

```item SL2M2
prompt: Solve $12 − 2(x + 1) = 6$.
topics: minus-bracket
answer: type
calculator: no
slip: SL2M2A | the 2 added | $−2 × 1$ is −2, so the 2 is taken away: $12 − 2x − 2 = 6$.
```

```item SL2M3
prompt: Solve $7x = 4x$.
topics: answer-zero
answer: type
calculator: no
slip: SL2M3A | the 0 on the right forgotten | Taking $4x$ from both sides leaves $3x = 0$, not $x = 3$. Which number times 3 is 0?
```

```item SL2M7
prompt: 20 coins buy 8 kilograms of plums. How many coins is that per kilogram?
operands: 20, 8
topics: unit-rate
answer: type
calculator: no
slip: SL2M7A | kilograms per coin | That is how many kilograms one coin buys. Coins per kilogram is the coins divided by the kilograms: $20 ÷ 8$.
```

```item SL2M6
prompt: Solve $6(x + 2) = 48$.
topics: divide-first
answer: type
calculator: no
slip: SL2M6A | only the left side divided | Divide both sides by 6: $x + 2 = 48 ÷ 6$.
```

```item SL2M4
prompt: Work out $4 × 96$, using 100.
operands: 4, 96
topics: multiply-sum
answer: type
calculator: no
slip: SL2M4A | the 4 taken away once | 96 is $100 − 4$, and there are 4 of them. Take away $4 × 4$.
```

```item SL2M5
prompt: In $4x + 1 = 4x + 7$, which number must stand in place of the 7, so that every number is a solution?
operands: 4, 1, 7
topics: no-solution
answer: type
calculator: no
working: none
slip: SL2M5A | a 0 on the right | Take $4x$ from both sides. With a 0 there, $1 = 0$ is left, and that is false. What is left must be true.
```
