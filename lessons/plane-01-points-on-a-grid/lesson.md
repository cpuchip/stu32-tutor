---
id: plane-01
title: Points on a grid
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation negative-number add-negatives subtract-negatives letter-and-numbers
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Hesk, Tobin
voices: story plain
---

# Points on a grid

<voice v="story">Tobin has a new map of Thornwick. Lines run across it and up it, one for every hundred metres, and the market cross stands in the middle. "The mill is at 4 and 1," says Hesk. But 4 which way, and 1 which way?</voice><voice v="plain">A map of a town has lines that run across it and up it, one for every hundred metres. The market cross stands in the middle. Somebody says, "The mill is at 4 and 1." But 4 which way, and 1 which way?</voice>
This lesson names every place on such a map with two numbers, so that nobody has to ask.

## From before

```item PN1F1
prompt: Work out $5 − (−2)$.
topics: subtract-negatives
answer: type
calculator: no
slip: PN1F1A | took the 2 away | Taking away a negative is adding: $5 + 2$.
```

```item PN1F2
prompt: You stand at 1 on the number line and move 4 steps to the left. Where are you?
topics: add-negatives
answer: type
calculator: no
slip: PN1F2A | moved to the right | Moving left makes the number smaller: $1 − 4$.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Two number lines that cross

You know the number line: positive numbers to the right of 0, and negative numbers to the left (neg-01). Now draw a second number line, upright, through the 0 of the first. On the upright one, positive numbers go up and negative numbers go down.

The line that runs across is the **x axis**. The upright one is the **y axis**. The point where they cross is the **origin**. On the map, that is the market cross. Lines through the other whole numbers, across and up, make a **grid**, like the lines on the map.

Every place now has two numbers. The first says how far across, and the second says how far up. They are written in brackets: $(3, 2)$ is 3 to the right and 2 up. The two numbers are the **coordinates** of the point.

Move the point, and watch its two numbers. Which of them changes when you go across, and which when you go up?

```widget W01 grid
across: x
xlo: -6
xhi: 6
xstep: 1
up: y
ylo: -6
yhi: 6
ystep: 1
points: P 3 2
labels: pairs
drag: on
shows: point | (3, 2)
```

## The order matters

Move the point to $(2, 3)$. That is 2 to the right and 3 up, and it is not the same place as $(3, 2)$. So the order is fixed for everybody: across first, then up.

## To the left, and down

A negative first number means left, and a negative second number means down.

- $(−4, 1)$ is 4 to the left and 1 up. That is where the mill is, so "4 and 1" was not enough.
- $(−2, −5)$ is 2 to the left and 5 down.
- $(4, −3)$ is 4 to the right and 3 down.

The two axes cut the grid into four parts, and the signs tell you which part a point is in:

| Part | First number | Second number |
|---|---|---|
| right and up | positive | positive |
| left and up | negative | positive |
| left and down | negative | negative |
| right and down | positive | negative |

Many books call the four parts quadrants, and number them I to IV in the order of this table.

## Points on an axis

$(0, 4)$ is 0 across and 4 up. You don't leave the y axis at all, so the point lies on it. $(4, 0)$ is 4 across and 0 up, so it lies on the x axis. The origin is $(0, 0)$.

Here are the smithy S, the mill M and the well W:

```widget W02 grid
across: x
xlo: -6
xhi: 6
xstep: 1
up: y
ylo: -6
yhi: 6
ystep: 1
points: S 3 2, M -4 1, W 0 4
labels: pairs
drag: off
```

## How far apart?

Two points can lie on one grid line. $(−4, 3)$ and $(2, 3)$ are both 3 up, so the way from one to the other runs straight across. How long is it, counted in spaces of the grid?

Count along the line: 4 spaces from −4 to 0, and 2 more to 2. That makes 6. You can also take one first number from the other. A distance is never below zero, so take the smaller from the larger: $2 − (−4)$.

```keys A01 entry=alg
2 − 4 +/− ENTER
```

```keys A01 entry=rpn
2 ENTER 4 +/− −
```

The screen shows <disp v="A01">6.0000</disp>.

```item PN1T1
prompt: How far is it from $(−6, 2)$ to $(3, 2)$?
twin: A01
operands: 6, 2, 3, 2
topics: grid-distance
answer: type
calculator: no
slip: PN1T1A | the minus sign left out | −6 is on the other side of 0. Take the smaller number from the larger: $3 − (−6)$.
slip: PN1T1B | the larger taken from the smaller | A distance is never below zero. Take the smaller number from the larger: $3 − (−6)$.
```

It works the same way up and down. $(5, −3)$ and $(5, 4)$ are both 5 across, so now the second numbers count: $4 − (−3)$.

```keys A02 entry=alg
4 − 3 +/− ENTER
```

```keys A02 entry=rpn
4 ENTER 3 +/− −
```

The screen shows <disp v="A02">7.0000</disp>.

```why
ask: Why does taking away −3 make the distance longer than 4?
because: From the x axis up to 4 is only part of the way. The point at −3 lies below the axis, so 3 more spaces are added.
```

```item PN1T2
prompt: How far is it from $(1, −4)$ to $(1, 6)$?
twin: A02
operands: 1, 4, 1, 6
topics: grid-distance
answer: type
calculator: no
slip: PN1T2A | the minus sign left out | −4 is below 0 and 6 is above it. Take the smaller number from the larger: $6 − (−4)$.
slip: PN1T2B | the first numbers used | Both points are 1 across, so the way runs up and down. Use the second numbers.
```

If the first numbers differ and the second numbers differ too, no single grid line joins the two points, and this doesn't work.

## Exercises

By hand first, then check.

1. You start at the origin and go 5 to the left and 2 up. At which point are you?
2. On which axis is $(0, −6)$?
3. How far is it from $(−7, −1)$ to $(−2, −1)$?
4. Three corners of a rectangle are $(−3, −2)$, $(4, −2)$ and $(4, 3)$. Draw them first. Where is the fourth corner? How long are the sides?

## Answers

1. $(−5, 2)$: across first, and left is negative.

2. On the y axis, 6 below the origin. The first number is 0, so you don't go across.

3. Both points are 1 down. −7 is the smaller number, so take it from −2: $−2 − (−7)$ is 5.

   ```keys E03 entry=alg
   2 +/− − 7 +/− ENTER
   ```

   ```keys E03 entry=rpn
   2 +/− ENTER 7 +/− −
   ```

   The screen shows <disp v="E03">5.0000</disp>.

4. The fourth corner is above $(−3, −2)$ and as high as $(4, 3)$: $(−3, 3)$. The side that runs across is $4 − (−3)$, which is 7 long:

   ```keys E04 entry=alg
   4 − 3 +/− ENTER
   ```

   ```keys E04 entry=rpn
   4 ENTER 3 +/− −
   ```

   The screen shows <disp v="E04">7.0000</disp>.

   The side that runs up is $3 − (−2)$, which is 5 long:

   ```keys E04B entry=alg
   3 − 2 +/− ENTER
   ```

   ```keys E04B entry=rpn
   3 ENTER 2 +/− −
   ```

   The screen shows <disp v="E04B">5.0000</disp>.

## Mixed review

Two of the questions are about this grid.

```widget W03 grid
across: x
xlo: -6
xhi: 6
xstep: 1
up: y
ylo: -6
yhi: 6
ystep: 1
points: K -5 2, L 0 -3
labels: names
drag: off
```

```item PN1M1
prompt: What is the first number of the point K?
topics: four-parts
answer: type
calculator: no
working: none
slip: PN1M1A | the second number given | The first number says how far across, and the second how far up.
slip: PN1M1B | the minus sign left out | K is to the left of the origin, so its first number is negative.
```

```item PN1M2
prompt: Solve $4x + 3 = x + 21$.
topics: letter-and-numbers
answer: type
calculator: no
slip: PN1M2A | the $x$ added | Take $x$ from both sides. $4x − x$ is $3x$, not $5x$.
```

```item PN1M5
prompt: Work out $−9 + 4$.
topics: add-negatives
answer: type
calculator: no
slip: PN1M5A | moved to the left | Adding 4 moves 4 to the right from −9, back towards 0.
```

```item PN1M3
prompt: What is the first number of the point L?
topics: on-an-axis
answer: type
calculator: no
working: none
slip: PN1M3A | the second number given | L is on the y axis. How far across is that?
```

```item PN1M6
prompt: You start at the origin and go 4 up and 3 to the left. What is the first number of the point where you are?
topics: pair-order
answer: type
calculator: no
working: none
slip: PN1M6A | the way up given first | The first number says how far across, whichever way you went first.
slip: PN1M6B | the minus sign left out | You went to the left, so the first number is negative.
```

```item PN1M4
prompt: How far is it from $(4, −6)$ to $(4, −1)$?
operands: 4, 6, 4, 1
topics: grid-distance
answer: type
calculator: no
slip: PN1M4A | the two numbers added | Both points are below 0. Take the smaller number from the larger: $−1 − (−6)$.
```
