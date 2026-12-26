---
id: plane-03
title: What a line tells you
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation evaluating unit-rate mean-zero letter-both-sides letter-and-numbers no-solution words-to-equation coordinates on-an-axis grid-distance rule-table points-make-line on-the-line not-straight
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Maren, Tobin
voices: story plain
---

# What a line tells you

<voice v="story">Every week Maren asks whether Tobin or the other carrier is cheaper, and every week it is for another distance. Tobin is tired of working it out. He draws one picture and hangs it beside the bakery door. Now she can see the answer for every distance.</voice><voice v="plain">Two carriers ask different prices, and which of them is cheaper depends on the distance. You could work it out for each distance. Or you can draw one picture, and see the answer for all of them.</voice>
This lesson reads such pictures: where a line starts, how fast it goes up, and where two lines meet.

## From before

```item PN3F1
prompt: A rule is $y = 3x + 5$. What is $y$ when $x = 4$?
operands: 3, 5, 4
topics: rule-table
answer: type
calculator: no
slip: PN3F1A | added first | Multiplying comes before adding: $3 × 4$, then 5 more.
```

```item PN3F2
prompt: Solve $6x + 1 = 2x + 13$.
topics: letter-and-numbers
answer: type
calculator: no
slip: PN3F2A | the $2x$ added | Take $2x$ from both sides. $6x − 2x$ is $4x$, not $8x$.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## The start and the step

The first carrier takes 6 coins, and 4 coins more for each kilometre. With $x$ kilometres and $y$ coins, the rule is $y = 4x + 6$. The x axis shows the kilometres, and the y axis the coins.

```widget W01 grid
across: kilometres
xlo: 0
xhi: 6
xstep: 1
up: coins
ylo: 0
yhi: 30
ystep: 2
lines: 4 6
names: price
drag: off
```

Two things in the picture come straight from the rule.

- **The start.** A line goes on both ways, so it has no real beginning. By its start we mean its place at $x = 0$, on the y axis. Here that is 6, the + 6 in the rule: the price before the first kilometre.
- **The step.** When $x$ grows by 1, $y$ goes up by 4. That is the 4 in $4x$: the price of one more kilometre.

So you can find a place on the line without the rule. For 3 kilometres, begin at 6 and take three steps of 4: 10, 14, 18. The rule agrees:

```keys A01 entry=alg
4 × 3 + 6 ENTER
```

```keys A01 entry=rpn
4 ENTER 3 × 6 +
```

The screen shows <disp v="A01">18.0000</disp>.

```item PN3T1
prompt: A line starts at $(0, 9)$. When $x$ grows by 1, $y$ goes up by 5. What is $y$ when $x = 6$?
twin: A01
operands: 0, 9, 1, 5, 6
topics: start-and-step
answer: type
calculator: no
slip: PN3T1A | the start and the step changed round | 9 is the start, and it comes in once. 5 is the step, and it comes in 6 times.
slip: PN3T1B | the start left out | 6 steps of 5 are 30. The line began at 9, not at 0.
```

## The rule from the picture

It works the other way too. This line goes through $(0, 5)$ and $(1, 8)$:

```widget W02 grid
across: x
xlo: -2
xhi: 4
xstep: 1
up: y
ylo: -2
yhi: 18
ystep: 2
points: A 0 5, B 1 8
labels: pairs
lines: 3 5
names: rule
drag: off
```

The start is 5. From A to B, $x$ grows by 1 and $y$ goes from 5 to 8, so the step is 3. The rule is $y = 3x + 5$. At $x = 2$ it should be one more step up, at 11:

```keys B01 entry=alg
3 × 2 + 5 ENTER
```

```keys B01 entry=rpn
3 ENTER 2 × 5 +
```

The screen shows <disp v="B01">11.0000</disp>.

```why
ask: Why is the step 3, and not 8?
because: 8 is where the line is at $x = 1$. The step is how far it came from 5 to get there.
```

```item PN3T2
prompt: A straight line goes through $(0, 2)$ and $(1, 9)$. What is $y$ when $x = 5$?
twin: B01
operands: 0, 2, 1, 9, 5
topics: rule-from-line
answer: type
calculator: no
slip: PN3T2A | 9 taken as the step | From $x = 0$ to $x = 1$ the line goes from 2 to 9. The step is $9 − 2$.
```

## A line that goes down

A barrel holds 60 litres, and 4 litres run out each hour. After $x$ hours it holds $y = 60 − 4x$ litres. The start is 60. Here $y$ goes down when $x$ grows by 1, so each step is 4 down.

```widget W03 grid
across: hours
xlo: 0
xhi: 20
xstep: 2
up: litres
ylo: -20
yhi: 60
ystep: 10
lines: -4 60
names: barrel
drag: off
```

When is the barrel empty? That is where the line reaches the x axis, the one with the hours, at $y = 0$. Solve $60 − 4x = 0$: add $4x$ to both sides, $60 = 4x$, so $x = 15$.

```keys C01 entry=alg
60 − 4 × 15 ENTER
```

```keys C01 entry=rpn
60 ENTER 4 ENTER 15 × −
```

The screen shows <disp v="C01">0.0000</disp>. The line goes on below 0, but the barrel doesn't: it can't hold less than nothing. After 15 hours the rule says nothing about the barrel any more.

```item PN3T3
prompt: A candle is 24 centimetres long, and burns down 3 centimetres each hour. After how many hours is it gone?
twin: C01
operands: 24, 3
topics: line-down
answer: type
calculator: no
slip: PN3T3A | the length after one hour | After one hour 21 centimetres are left. The question asks when none is left: $24 − 3x = 0$.
```

## Where two lines meet

Now both carriers in one picture. The second takes 14 coins, and 2 more for each kilometre: $y = 2x + 14$.

```widget W04 grid
across: kilometres
xlo: 0
xhi: 6
xstep: 1
up: coins
ylo: 0
yhi: 30
ystep: 2
lines: 4 6, 2 14
names: first second
meet: shown
drag: off
shows: meet | (4, 22)
```

The first line starts lower, but it takes bigger steps. They meet at <disp v="W04" kind="widget" k="meet">(4, 22)</disp>: at 4 kilometres both ask 22 coins. To the left of that place the first line is lower, so the first carrier is cheaper. To the right, the second is.

You have met these numbers before. In sol-04 you solved $4x + 6 = 2x + 14$, with $d$ in place of $x$, and found 4. The solution of $4x + 6 = 2x + 14$ is the $x$ of the place where the two lines meet. The $y$ there, 22, is what both sides come to. Check both, as always:

```keys D01 entry=alg
4 × 4 + 6 ENTER
```

```keys D01 entry=rpn
4 ENTER 4 × 6 +
```

The screen shows <disp v="D01">22.0000</disp>. And the second:

```keys D02 entry=alg
2 × 4 + 14 ENTER
```

```keys D02 entry=rpn
2 ENTER 4 × 14 +
```

The screen shows <disp v="D02">22.0000</disp>.

```item PN3T4
prompt: The lines $y = 5x + 3$ and $y = 2x + 21$ meet. At which $x$?
twin: D02
operands: 5, 3, 2, 21
topics: lines-meet
answer: type
calculator: no
slip: PN3T4A | the $y$ given | 33 is how high up they meet. The question asks for the $x$.
slip: PN3T4B | the 3 added | $5x + 3 = 2x + 21$. Take $2x$ and 3 from both sides.
```

## About where, and exactly where

Here are $y = 2x + 1$ and $y = 6$. The second has no $x$ in it: its step is 0, so it runs level.

```widget W05 grid
across: x
xlo: -4
xhi: 4
xstep: 1
up: y
ylo: -4
yhi: 8
ystep: 1
lines: 2 1, 0 6
names: rising level
meet: hidden
drag: off
```

Where do they meet? The picture says: somewhere between 2 and 3. The equation says exactly where. $2x + 1 = 6$, so $2x = 5$, and $x = 2.5$.

```keys F01 entry=alg
2 × 2.5 + 1 ENTER
```

```keys F01 entry=rpn
2 ENTER 2.5 × 1 +
```

The screen shows <disp v="F01">6.0000</disp>. So use the picture to see about where, and the equation to know.

```item PN3T5
prompt: The lines $y = 4x + 3$ and $y = 17$ meet. At which $x$?
twin: F01
operands: 4, 3, 17
topics: about-and-exact
answer: type
calculator: no
slip: PN3T5A | the 3 added | $4x + 3 = 17$. Take 3 from both sides: $4x = 14$.
```

## Lines that never meet

$y = 2x + 3$ and $y = 2x + 5$ have the same step and different starts. The second is always 2 higher, so they never meet:

```widget W06 grid
across: x
xlo: -4
xhi: 4
xstep: 1
up: y
ylo: -4
yhi: 10
ystep: 1
lines: 2 3, 2 5
names: lower upper
meet: hidden
drag: off
```

That is what "no solution" looks like (sol-02). And two rules with the same start and the same step draw one line twice. Every point of it is on both. Set two such rules equal, and every number is a solution.

The algebra course goes on from here: lin-01 gives the step and the start their usual names.

## Exercises

By hand first, then check.

1. A line has the rule $y = 6x + 2$. Where does it start, and what is its step? What is $y$ at $x = 4$?
2. A straight line goes through $(0, 7)$ and $(1, 11)$. What is its rule? What is $y$ at $x = 3$?
3. A tank holds 45 litres, and 5 litres run out each hour. Write the rule for the litres $y$ after $x$ hours. When is the tank empty?
4. Where do the lines $y = 3x + 4$ and $y = x + 10$ meet? Give both numbers.

## Answers

1. It starts at 2, at the point $(0, 2)$, and its step is 6. At $x = 4$, $y$ is 26.

   ```keys E01 entry=alg
   6 × 4 + 2 ENTER
   ```

   ```keys E01 entry=rpn
   6 ENTER 4 × 2 +
   ```

   The screen shows <disp v="E01">26.0000</disp>.

2. The start is 7 and the step is $11 − 7$, which is 4: $y = 4x + 7$. At $x = 3$, $y$ is 19.

   ```keys E02 entry=alg
   4 × 3 + 7 ENTER
   ```

   ```keys E02 entry=rpn
   4 ENTER 3 × 7 +
   ```

   The screen shows <disp v="E02">19.0000</disp>.

3. $y = 45 − 5x$. Empty means $45 − 5x = 0$, so $5x = 45$, and $x = 9$ hours.

   ```keys E03 entry=alg
   45 − 5 × 9 ENTER
   ```

   ```keys E03 entry=rpn
   45 ENTER 5 ENTER 9 × −
   ```

   The screen shows <disp v="E03">0.0000</disp>.

4. $3x + 4 = x + 10$, so $2x = 6$ and $x = 3$. The $y$ is the same on both lines: they meet at $(3, 13)$.

   ```keys E04 entry=alg
   3 × 3 + 4 ENTER
   ```

   ```keys E04 entry=rpn
   3 ENTER 3 × 4 +
   ```

   The screen shows <disp v="E04">13.0000</disp>.

   ```keys E04B entry=alg
   3 + 10 ENTER
   ```

   ```keys E04B entry=rpn
   3 ENTER 10 +
   ```

   The screen shows <disp v="E04B">13.0000</disp>.

## Mixed review

```item PN3M1
prompt: A straight line goes through $(0, 12)$ and $(1, 9)$. What is $y$ when $x = 2$?
operands: 0, 12, 1, 9, 2
topics: line-down
answer: type
calculator: no
slip: PN3M1A | went up | From 12 to 9 is 3 down, and the next step is 3 down again.
```

```item PN3M2
prompt: A rule is $y = x × x$. What is $y$ when $x = −7$?
operands: 7
topics: not-straight
answer: type
calculator: no
slip: PN3M2A | the minus sign kept | $−7 × (−7)$ is a negative times a negative, so it is positive.
```

```item PN3M6
prompt: A bakery sells 8, 7, 0 and 9 cakes on four days. What is the mean?
topics: mean-zero
answer: type
calculator: no
slip: PN3M6A | the 0 left out | The day with 0 is one of the four days. Divide the sum by 4.
```

```item PN3M3
prompt: The lines $y = 6x + 2$ and $y = 2x + 14$ meet. At which $x$?
operands: 6, 2, 2, 14
topics: lines-meet
answer: type
calculator: no
slip: PN3M3A | the $y$ given | 20 is how high up they meet. The question asks for the $x$.
```

```item PN3M5
prompt: How far is it from $(−8, 3)$ to $(−1, 3)$?
operands: 8, 3, 1, 3
topics: grid-distance
answer: type
calculator: no
slip: PN3M5A | the two numbers added | Both points are to the left of 0. Take the smaller number from the larger: $−1 − (−8)$.
```

```item PN3M4
prompt: A line has the rule $y = 7x + 3$. By how much does $y$ go up when $x$ grows by 1?
operands: 7, 3, 1
topics: start-and-step
answer: type
calculator: no
working: none
slip: PN3M4A | the start given | 3 is where the line starts, at $x = 0$. The step is how much $y$ grows when $x$ grows by 1.
slip: PN3M4B | the $y$ at 1 given | 10 is where the line is at $x = 1$. How far did it come from 3?
```

## Checkpoint

Questions on the whole unit.

```item CPP10A
prompt: How far is it from $(−3, 4)$ to $(5, 4)$?
operands: 3, 4, 5, 4
topics: grid-distance
answer: type
calculator: no
slip: CPP10A1 | the minus sign left out | −3 is on the other side of 0. Take the smaller number from the larger: $5 − (−3)$.
```

```item CPP10B
prompt: A rule is $y = 3x − 2$. What is $y$ when $x = −4$?
operands: 3, 2, 4
topics: rule-table
answer: type
calculator: no
slip: CPP10B1 | the minus sign lost | $3 × (−4)$ is −12. Then take away 2 more.
```

```item CPP10C
prompt: A straight line goes through $(0, 7)$ and $(1, 5)$. What is $y$ when $x = 3$?
operands: 0, 7, 1, 5, 3
topics: line-down
answer: type
calculator: no
slip: CPP10C1 | went up | From 7 to 5 is 2 down. Take three steps of 2 down from 7.
```

```item CPP10D
prompt: The lines $y = 5x + 2$ and $y = 3x + 16$ meet. At which $x$?
operands: 5, 2, 3, 16
topics: lines-meet
answer: type
calculator: no
slip: CPP10D1 | the $y$ given | 37 is how high up they meet. The question asks for the $x$.
```

```item CPP10E
prompt: You start at the origin and go 2 down and 6 to the right. What is the second number of the point where you are?
topics: pair-order
answer: type
calculator: no
working: none
slip: CPP10E1 | the way across given | The second number says how far up or down, whichever way you went first.
slip: CPP10E2 | the minus sign left out | You went down, so the second number is negative.
```
