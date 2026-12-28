---
id: move-05
title: One after the other
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers coordinates congruent three-sides long-side point-distance similar scale-factor area-squares trapezoid-area angle-at-the-edge slide fold fold-swap quarter-turn half-turn midpoint fourth-corner slope-any-points same-slope shortest-way right-angle-slopes
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# One after the other

<voice v="story">Corwen's map of Gullhaven's bay is finished. She has drawn a boat on it, and she wants the same boat once more further to the right. She can't slide the paper, but she can fold it twice.</voice><voice v="plain">Your map of a bay is finished. You have drawn a boat on it, and you want the same boat once more further to the right. You can't slide the paper, but you can fold it twice.</voice>
Can two folds do the work of a slide?

## From before

```item MV5F1
prompt: The point $(2, 5)$ is folded over the upright line at $x = 6$. What is the first number of its new place?
operands: 2, 5, 6
topics: fold
answer: type
calculator: no
slip: MV5F1A | folded over 0 | That is the fold over the y axis. How far is 2 from the line at 6?
slip: MV5F1B | only the distance | That is how far the point is from the line. Go equally far on the other side, starting at 6.
```

```item MV5F2
prompt: The point $(7, 4)$ is turned a quarter turn to the left about $(0, 0)$. What is the first number of its new place?
operands: 7, 4, 0, 0
topics: quarter-turn
answer: type
calculator: no
working: none
slip: MV5F2A | turned to the right | Up becomes left, if you turn to the left.
slip: MV5F2B | a half turn | That is two quarter turns. After one, the two numbers have changed places.
```

## Before you start

You need squared paper, tracing paper, a pencil and a ruler.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Two folds over upright lines

First fold a triangle over the upright line at $x = −3$:

```widget W01 fold
points: A -6 1, B -4 2, C -5 5
line: upright
at: -3
move: off
```

Then fold the new triangle over the line at $x = 1$:

```widget W02 fold
points: A 0 1, B -2 2, C -1 5
line: upright
at: 1
move: off
```

A started at (−6, 1) and ended at (2, 1). B went from (−4, 2) to (4, 2). Every corner has moved 8 to the right, and the triangle isn't turned over any more. That is a slide. And the two lines are 4 apart, so the slide is twice as far.

Try it with larger numbers. The first line is at 100, the second at 250, and a boat lies at 40. After the first fold it is here:

```keys A01 entry=alg
100 + () 100 − 40 ENTER
```

```keys A01 entry=rpn
100 ENTER 100 ENTER 40 − +
```

The screen shows <disp v="A01">160.0000</disp>. Now over the line at 250:

```keys A02 entry=alg
250 + () 250 − 160 ENTER
```

```keys A02 entry=rpn
250 ENTER 250 ENTER 160 − +
```

The screen shows <disp v="A02">340.0000</disp>. The boat has moved from 40 to 340, so 300 to the right, and the lines are 150 apart.

Why is it always twice as far? The boat was 60 left of the first line, so it lands 60 right of it. From there it is 90 to the second line, and it lands 90 behind that. So it has gone 60 twice and 90 twice, and 60 and 90 together are the way from one line to the other.

With letters it's right for every point, wherever it lies. From $x$ to the line at $a$ it is $a − x$, and you go the same steps on from $a$. So a fold over it takes $x$ to $2a − x$. The fold over the line at $b$ takes that to $2b − (2a − x)$, and this is $x + 2b − 2a$, or $x + 2(b − a)$. So every $x$ grows by twice the distance from $a$ to $b$. If $b$ lies left of $a$, it goes to the left.

```item MV5T1
prompt: The point $(3, 6)$ is folded over the upright line at $x = 4$, and then over the one at $x = 10$. What is its first number at the end?
operands: 3, 6, 4, 10
topics: two-folds
twin: A02
answer: type
calculator: no
slip: MV5T1A | only the first fold | That is where the point lies after the first fold. Now fold it over the line at 10.
slip: MV5T1B | the other order | First over the line at 4, and then over the one at 10.
```

## Two folds over the axes

What if the two lines cross at a right angle? Fold (5, 2) over the y axis, and it lands on (−5, 2). Fold that over the x axis, and it lands on (−5, −2). Both numbers have the other sign now. You know that from the last lesson: it is a half turn about (0, 0).

```widget W03 turn
points: A 1 1, B 5 2, C 2 6
x: 0
y: 0
quarters: 2
move: on
```

## Does the order matter?

Take the point (3, 1). Slide it 4 to the right, and then turn it a quarter turn to the left about (0, 0). It goes to (7, 1), and then to (−1, 7).

Now the other way round. First turn it, and it lands on (−1, 3). Then slide it 4 to the right:

```keys B01 entry=alg
1 +/− + 4 ENTER
```

```keys B01 entry=rpn
1 +/− ENTER 4 +
```

The screen shows <disp v="B01">3.0000</disp>. So now it ends at (3, 3), and not at (−1, 7). The order matters. It's like putting on socks and shoes.

Sometimes it doesn't matter, though. Two slides come out the same in either order, because it doesn't matter in which order you add.

```item MV5T2
prompt: The point $(6, 2)$ is first turned a quarter turn to the left about $(0, 0)$, and then slid 9 to the right and 3 up. What is its first number at the end?
operands: 6, 2, 0, 0, 9, 3
topics: order-matters
twin: B01
answer: type
calculator: no
slip: MV5T2A | first slid, then turned | Do it in the order that is asked for. First the turn.
slip: MV5T2B | turned to the right | Up becomes left, if you turn to the left.
slip: MV5T2C | the slide forgotten | That is where the point lies after the turn. Now slide it.
```

## What "the same" means

Slides, folds and turns keep all lengths and angles. You have seen the reason for slides, for quarter turns, and for folds over upright and level lines and over $y = x$. For every other turn and fold we take it from the paper: it doesn't stretch. So whatever you do with them, and in whatever order, the figure at the end is congruent to the first one.

And the other way round? Say two triangles have the same three sides. Slide the first one until one corner lies on the corner where it belongs. Then turn it about this corner until one side lies on its partner. Now two corners fit. The third corner is now either in its place or on the wrong side of that line. If it's on the wrong side, fold once over the side that fits. It fits, because three sides fix a triangle. So "congruent" means exactly this: you can get from one to the other by sliding, turning and folding.

## Every number times 2

What if you multiply both numbers of every point by 2? The side from (1, 2) to (5, 5) goes 4 across and 3 up, so it is 5 long. Now it runs from (2, 4) to (10, 10), 8 across and 6 up:

```keys C01 entry=alg
√x 8 × 8 + 6 × 6 ENTER
```

```keys C01 entry=rpn
8 ENTER 8 × 6 ENTER 6 × + √x
```

The screen shows <disp v="C01">10.0000</disp>. It has become twice as long. That is so with every side, because the steps across and the steps up become twice as many. So the new triangle has the same shape and is twice as large, as in [The same shape](lesson:sim-01). The slopes stay too, because up and across grow alike.

But you must multiply both numbers. If you multiply only the first ones, a square with level sides becomes a long rectangle.

```item MV5T3
prompt: One side of a triangle is 7 steps long. You multiply both numbers of every corner by 4. How many steps long is the side now?
operands: 7, 4
topics: all-times
twin: C01
answer: type
calculator: no
slip: MV5T3A | 4 added | Every step across and every step up becomes 4 steps.
slip: MV5T3B | multiplied twice | That would be right for an area. A length grows 4 times.
```

## Exercises

1. Fold (5, 2) over the line $y = x$, and then the new point over the y axis. Which single movement does the same? And what happens if you begin with the y axis?
2. A rectangle has the corners (1, 1), (4, 1), (4, 3) and (1, 3). Multiply every number by 3. How large was its area, and how large is it now?
3. Turn a point a quarter turn to the left about (0, 0), and then slide it 6 to the right. One point ends where it began. Which one?

## Answers

1. It lands on (2, 5), and then on (−2, 5). That's a quarter turn to the left about (0, 0). It is so for every point: $(x, y)$ goes to $(y, x)$ and then to $(−y, x)$. If you begin with the y axis, you get to (−5, 2) and then to (2, −5), so a quarter turn to the right.

2. It was 3 long and 2 wide, so its area was 6. Now it goes from (3, 3) to (12, 9), 9 long and 6 wide, and its area is 54. That's 9 times as much, because it has become 3 times as long and 3 times as wide.

3. The turn takes $(x, y)$ to $(−y, x)$, and after the slide the point is at $(6 − y, x)$. If that is $(x, y)$ again, then $y = x$ and $x = 6 − y$. Put $x$ in place of $y$, and $x = 6 − x$. So $2x = 6$, and the point is (3, 3). Try it: (3, 3) goes to (−3, 3), and then to (3, 3).

## Mixed review

```item MV5M1
prompt: Two triangles are similar. A side of 6 centimetres in the first is 15 long in the second. How long is a side in the second that is 8 long in the first?
operands: 6, 15, 8
topics: scale-factor
answer: type
calculator: no
slip: MV5M1A | 9 added | Similar means times, not plus. How many times 6 is 15?
```

```item MV5M2
prompt: The parallel sides of a trapezoid are 7 and 13 centimetres long, and its height is 6. How many square centimetres is its area?
operands: 7, 13, 6
topics: trapezoid-area
answer: type
calculator: no
slip: MV5M2A | not halved | Two of these trapezoids make a parallelogram. That is its area.
slip: MV5M2B | only one of the sides | Both parallel sides count.
```

```item MV5M3
prompt: A, B and C lie on a circle. The angle at the centre between A and B is 128 degrees, and C lies on the far side. How many degrees is the angle at C?
operands: 128
topics: angle-at-the-edge
answer: type
calculator: no
slip: MV5M3A | twice as large | The angle at the edge is the smaller one.
slip: MV5M3B | the same angle | From further away, the two points seem closer together.
```

```item MV5M4
prompt: Solve $10x − 9 = 4x + 57$.
topics: letter-and-numbers
answer: type
calculator: no
slip: MV5M4A | the 9 taken away on the right | Add 9 on both sides. Then $6x = 66$.
```

## Checkpoint

Questions on the whole unit.

```item CPG8A
prompt: What is the first number of the point in the middle between $(−13, 2)$ and $(5, 7)$?
operands: 13, 2, 5, 7
topics: midpoint
answer: type
calculator: no
slip: CPG8A1 | the minus sign lost, or half of the way | One point is left of 0. Take $−13 + 5$, and then half of it.
slip: CPG8A2 | not halved | Add the two first numbers, and then take half.
```

```item CPG8B
prompt: $A (2, 1)$, $B (7, 4)$, $C (10, 12)$ and D are the corners of a parallelogram, in this order. What is the second number of D?
operands: 2, 1, 7, 4, 10, 12
topics: fourth-corner
answer: type
calculator: no
slip: CPG8B1 | only the step | That is the step from B to C. Take it from A.
slip: CPG8B2 | on the wrong side | You went from C the same way as from A to B. But D lies the other way.
```

```item CPG8C
prompt: What is the slope of the line through $(2, 3)$ and $(6, 13)$?
operands: 2, 3, 6, 13
topics: slope-any-points
answer: type
calculator: no
slip: CPG8C1 | across divided by up | How far does the line go up for one step across? So divide the steps up by the steps across.
slip: CPG8C2 | only the steps up | That is how far it goes up from one point to the other. How far is it across?
```

```item CPG8D
prompt: A line goes through $(2, 1)$ and is parallel to a line with the slope 3. What is $y$ on it when $x = 6$?
operands: 2, 1, 3, 6
topics: same-slope
answer: type
calculator: no
slip: CPG8D1 | only the steps up | You begin at the height 1, and not at 0.
slip: CPG8D2 | 3 times 6 | From 2 to 6 it is only 4 steps across, and you begin at the height 1.
```

```item CPG8E
prompt: The point $(2, 7)$ is folded over the upright line at $x = 5$. What is the first number of its new place?
operands: 2, 7, 5
topics: fold
answer: type
calculator: no
slip: CPG8E1 | folded over 0 | That is the fold over the y axis. How far is 2 from the line at 5?
slip: CPG8E2 | only the distance | That is how far the point is from the line. Go equally far on the other side, starting at 5.
```

```item CPG8F
prompt: The shore is the x axis. How long is the shortest way from $(0, 3)$ to the shore and on to $(15, 5)$?
operands: 0, 3, 15, 5
topics: shortest-way
answer: type
calculator: no
slip: CPG8F1 | across and down added | Fold one place over the shore. The straight way is the hypotenuse.
slip: CPG8F2 | the root forgotten | That is the area of the square on the way. Which number times itself is that?
```

```item CPG8G
prompt: The point $(9, 6)$ is turned a quarter turn to the left about $(0, 0)$. What is the first number of its new place?
operands: 9, 6, 0, 0
topics: quarter-turn
answer: type
calculator: no
working: none
slip: CPG8G1 | turned to the right | Up becomes left, if you turn to the left.
slip: CPG8G2 | a half turn | That is two quarter turns. After one, the two numbers have changed places.
```

```item CPG8H
prompt: A line has the slope 4. What is the slope of a line at a right angle to it?
operands: 4
topics: right-angle-slopes
answer: type
calculator: no
slip: CPG8H1 | only turned over | One line goes up to the right. Which way does the other one go?
slip: CPG8H2 | only the sign | With 1 across it goes 4 up. After the turn it's 4 across.
```
