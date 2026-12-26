---
id: plane-02
title: From a rule to a picture
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation variable evaluating store-letter sign-rules squaring open-brackets percent-of coordinates four-parts on-an-axis grid-distance
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
---

# From a rule to a picture

The rule $y = 2x + 1$ gives you a $y$ for every $x$ you can think of. Nobody can write all of those pairs down. But one picture can show how they all lie, and this lesson draws it.

## From before

```item PN2F1
prompt: Evaluate $3n − 7$ when $n = −2$.
operands: 3, 7, 2
topics: evaluating
answer: type
calculator: no
slip: PN2F1A | the minus sign lost | $3 × (−2)$ is −6. Then take away 7 more.
```

```item PN2F2
prompt: Work out $−4 × (−6)$.
topics: sign-rules
answer: type
calculator: no
slip: PN2F2A | the sign kept | A negative times a negative is positive.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## A table

The rule says: take $x$, double it, and add 1. Try it for the integers from −2 to 2. For −2, $2 × (−2)$ is −4, and −4 + 1 is −3.

On the calculator, store the −2 under X first:<entry e="rpn"> (This X is the letter you store under, not the level X of the stack.)</entry>

```keys A01
2 +/− STO X
```

The screen shows <disp v="A01">-2.0000</disp>. Carrying on, the rule:

```keys A02 entry=alg after=A01
2 × RCL X + 1 ENTER
```

```keys A02 entry=rpn after=A01
2 ENTER RCL X × 1 +
```

The screen shows <disp v="A02">-3.0000</disp>. Now another number, 2:

```keys A03 after=A02
2 STO X
```

The screen shows <disp v="A03">2.0000</disp>.

<entry e="alg">You don't have to type the rule again. At the bottom of the screen is ▲. Each press goes back one line: the first to the 2 you just stored, the second to the rule. ENTER takes the rule, and ENTER again works it out with the new X:</entry><entry e="rpn">Now the rule again, with the new X:</entry>

```keys A04 entry=alg after=A03
▲ ▲ ENTER ENTER
```

```keys A04 entry=rpn after=A03
2 ENTER RCL X × 1 +
```

The screen shows <disp v="A04">5.0000</disp>.

Go on in the same way with −1, 0 and 1, and you have a table:

| x | −2 | −1 | 0 | 1 | 2 |
|---|---|---|---|---|---|
| y | −3 | −1 | 1 | 3 | 5 |

```item PN2T1
prompt: A rule is $y = 4x + 7$. What is $y$ when $x = −2$?
twin: A04
operands: 4, 7, 2
topics: rule-table
answer: type
calculator: no
slip: PN2T1A | the minus sign lost | $4 × (−2)$ is −8. Then add 7.
```

## Every pair is a point

Read the table downwards. Each $x$ and its $y$ make a pair, and a pair is a point. $x$ is the first number, how far across, and $y$ is the second, how far up: $(−2, −3)$, $(−1, −1)$, $(0, 1)$, $(1, 3)$ and $(2, 5)$.

```widget W01 grid
across: x
xlo: -4
xhi: 4
xstep: 1
up: y
ylo: -4
yhi: 6
ystep: 1
points: . -2 -3, . -1 -1, . 0 1, . 1 3, . 2 5
labels: dots
drag: off
```

The five points lie on a straight line. That is no accident: each move of 1 to the right takes you 2 up, every time.

What is between the points? The rule works there too. At $x = 0.5$:

```keys B01 entry=alg
2 × 0.5 + 1 ENTER
```

```keys B01 entry=rpn
2 ENTER 0.5 × 1 +
```

The screen shows <disp v="B01">2.0000</disp>. So $(0.5, 2)$ belongs to the picture, and it lies on the same line. Draw the whole line, and you have a point for every $x$:

```widget W02 grid
across: x
xlo: -4
xhi: 4
xstep: 1
up: y
ylo: -4
yhi: 6
ystep: 1
points: . -2 -3, . -1 -1, . 0 1, . 1 3, . 2 5
labels: dots
lines: 2 1
names: rule
drag: off
```

The line does not stop at the edge of the grid. The picture shows only a part of it.

## Is a point on the line?

Is $(10, 21)$ on the line? The grid doesn't reach so far, but the rule does: $2 × 10 + 1$ is 21, so it is.

Is $(−4, −9)$ on it? Put −4 in the rule:

```keys C01 entry=alg
2 × 4 +/− + 1 ENTER
```

```keys C01 entry=rpn
2 ENTER 4 +/− × 1 +
```

The screen shows <disp v="C01">-7.0000</disp>. At −4 the line is at −7, not at −9. So $(−4, −9)$ is not on it.

```why
ask: Why use the rule, when you could look at the picture?
because: A point can be close to the line and still miss it. The rule gives one exact $y$ for each $x$, so it decides.
```

```item PN2T2
prompt: A point on the line $y = 5x + 2$ has $x = −3$. What is its $y$?
twin: C01
operands: 5, 2, 3
topics: on-the-line
answer: type
calculator: no
slip: PN2T2A | the minus sign lost | $5 × (−3)$ is −15. Then add 2.
```

## A rule that gives no straight line

Not every rule gives a straight line. Take $y = x × x$, which you can also write $y = x^{2}$ (root-01), for $x$ from −3 to 3. Start with −3, and store it:

```keys D01
3 +/− STO X
```

The screen shows <disp v="D01">-3.0000</disp>. Carrying on, −3 times −3. A negative times a negative is positive:

```keys D02 entry=alg after=D01
RCL X × RCL X ENTER
```

```keys D02 entry=rpn after=D01
RCL X RCL X ×
```

The screen shows <disp v="D02">9.0000</disp>.

| x | −3 | −2 | −1 | 0 | 1 | 2 | 3 |
|---|---|---|---|---|---|---|---|
| y | 9 | 4 | 1 | 0 | 1 | 4 | 9 |

```widget W03 grid
across: x
xlo: -4
xhi: 4
xstep: 1
up: y
ylo: 0
yhi: 10
ystep: 1
points: . -3 9, . -2 4, . -1 1, . 0 0, . 1 1, . 2 4, . 3 9
labels: dots
drag: off
```

From 0 to 1 the points go up by 1, from 1 to 2 by 3, and from 2 to 3 by 5. To the left of 0, they come down in the same way. So the points don't lie on a straight line, but on a line that bends, a **curve**. Don't join them with a ruler. Halfway between 2 and 3, a ruler would give 6.5, halfway between 4 and 9. The rule gives:

```keys D03 entry=alg
2.5 × 2.5 ENTER
```

```keys D03 entry=rpn
2.5 ENTER 2.5 ×
```

The screen shows <disp v="D03">6.2500</disp>.

```item PN2T3
prompt: A rule is $y = x × x$. What is $y$ when $x = 1.5$?
twin: D03
operands: 1.5
topics: not-straight
answer: type
calculator: no
slip: PN2T3A | doubled | $x × x$ is 1.5 times itself, not 1.5 times 2.
```

The calculator can also make such a table and draw such a picture, with TABLE and GRAPH. Both need an equation, and you can type one only with RPN on. Without one, they answer NO EQUATION. fn-02, in the algebra course, shows how.

## Exercises

By hand first, then check.

1. Make a table for $y = 3x − 4$, with $x$ from −1 to 3. Then draw a grid and mark the five points on it. Going up, it needs −8 to 6.
2. Is $(7, 17)$ on the line of exercise 1? Is $(−2, −2)$ on it?
3. Make a table for $y = 10 − 2x$, with $x$ from 0 to 3. Going to the right, does this line go up or down?
4. A rule is $y = x × x − 1$. Find $y$ when $x$ is −2, 0 and 2. Could these three points lie on a straight line?

## Answers

1. The $y$s are −7, −4, −1, 2 and 5, and the five points lie on a straight line. The first one:

   ```keys E01 entry=alg
   3 × 1 +/− − 4 ENTER
   ```

   ```keys E01 entry=rpn
   3 ENTER 1 +/− × 4 −
   ```

   The screen shows <disp v="E01">-7.0000</disp>.

2. $(7, 17)$ is on it, because the rule gives 17 at 7:

   ```keys E02 entry=alg
   3 × 7 − 4 ENTER
   ```

   ```keys E02 entry=rpn
   3 ENTER 7 × 4 −
   ```

   The screen shows <disp v="E02">17.0000</disp>.

   At −2 it gives −10, so $(−2, −2)$ is not:

   ```keys E02B entry=alg
   3 × 2 +/− − 4 ENTER
   ```

   ```keys E02B entry=rpn
   3 ENTER 2 +/− × 4 −
   ```

   The screen shows <disp v="E02B">-10.0000</disp>.

3. The $y$s are 10, 8, 6 and 4. Each move of 1 to the right takes you 2 down, so the line goes down. The last one:

   ```keys E03 entry=alg
   10 − 2 × 3 ENTER
   ```

   ```keys E03 entry=rpn
   10 ENTER 2 ENTER 3 × −
   ```

   The screen shows <disp v="E03">4.0000</disp>.

4. They are 3, −1 and 3. No: from −2 to 0 the points go down, and from 0 to 2 they go up again. The first one:

   ```keys E04 entry=alg
   2 +/− × 2 +/− − 1 ENTER
   ```

   ```keys E04 entry=rpn
   2 +/− ENTER 2 +/− × 1 −
   ```

   The screen shows <disp v="E04">3.0000</disp>.

## Mixed review

```item PN2M1
prompt: A rule is $y = x × x$. What is $y$ when $x = −6$?
operands: 6
topics: not-straight
answer: type
calculator: no
slip: PN2M1A | the minus sign kept | $−6 × (−6)$ is a negative times a negative, so it is positive.
```

```item PN2M2
prompt: How far is it from $(−2, 5)$ to $(−2, −4)$?
operands: 2, 5, 2, 4
topics: grid-distance
answer: type
calculator: no
slip: PN2M2A | the minus sign left out | 5 is above 0 and −4 is below it. Take the smaller number from the larger: $5 − (−4)$.
```

```item PN2M5
prompt: Work out 35% of 80.
topics: percent-of
answer: type
calculator: no
slip: PN2M5A | 35% written as 3.5 | 35% is 35 hundredths: 0.35. A part under 100% is less than the 80 itself.
```

```item PN2M3
prompt: A rule is $y = 7x − 5$. What is $y$ when $x = −1$?
operands: 7, 5, 1
topics: rule-table
answer: type
calculator: no
slip: PN2M3A | the minus sign lost | $7 × (−1)$ is −7. Then take away 5 more.
```

```item PN2M4
prompt: Solve $2(x + 3) = 16$.
topics: open-brackets
answer: type
calculator: no
slip: PN2M4A | only the letter multiplied | The 2 multiplies the 3 as well: $2x + 6 = 16$.
```
