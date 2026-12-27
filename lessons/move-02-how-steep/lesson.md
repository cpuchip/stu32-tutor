---
id: move-02
title: How steep?
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers what-percent start-and-step triangle-sum corresponding-angles parallelogram two-angles hypotenuse distance-signs ball-volume midpoint
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# How steep?

<voice v="story">A road goes up from Gullhaven's harbour to the lighthouse. On Corwen's map it is 1200 metres long, and the lighthouse stands 84 metres higher than the harbour. She has to paint a warning sign for the carts.</voice><voice v="plain">A road goes up from a harbour to a lighthouse. On the map it is 1200 metres long, and the lighthouse stands 84 metres higher than the harbour. You have to paint a warning sign for the carts.</voice>
Which number belongs on the sign, so that everybody knows how steep the road is?

## From before

```item MV2F1
prompt: What percent of 50 is 6?
operands: 50, 6
topics: what-percent
answer: type
calculator: no
slip: MV2F1A | not yet in percent | That is the part as a decimal. How many hundredths is it?
```

```item MV2F2
prompt: A line starts at $(0, 4)$. When $x$ grows by 1, $y$ goes up by 3. What is $y$ when $x = 5$?
operands: 0, 4, 1, 3, 5
topics: start-and-step
answer: type
calculator: no
slip: MV2F2A | the start forgotten | That is five steps up. But the line doesn't start at 0.
slip: MV2F2B | the start added in every step | The 4 counts only once, at the start.
```

## Before you start

You need squared paper, a pencil and a ruler.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Up for each step across

A long road can be high at the end and still be flat all the way. So the 84 metres alone say nothing. What counts is how far it goes up for each metre across:

```keys A01 entry=alg
84 ÷ 1200 ENTER
```

```keys A01 entry=rpn
84 ENTER 1200 ÷
```

The screen shows <disp v="A01">0.0700</disp>, so 0.07 metres up for each metre across. That is 7 metres up for 100 metres across, and the sign says 7 percent.

"Across" is measured level, as on a map, and not along the road. For most roads that hardly makes a difference, as you'll see in the exercises.

```why
ask: Why isn't a road of 100 percent straight up?
because: 100 percent means that it goes up as far as it goes across. That is only halfway between level and straight up. A steeper road has more than 100 percent.
```

```item MV2T1
prompt: A path climbs 45 metres. On the map it is 300 metres long. How many percent is that?
operands: 45, 300
topics: steepness
twin: A01
answer: type
calculator: no
slip: MV2T1A | not yet in percent | That is how far it goes up for one metre across. How far is it for 100 metres?
```

## Any two points

On a grid you can find the same number for every straight line. Take two of its points, and divide the steps up by the steps across. But does it matter which two points you take?

```widget W01 grid
across: x
xlo: 0
xhi: 5
xstep: 1
up: y
ylo: -1
yhi: 9
ystep: 1
points: A 1 1, B 2 3, C 4 7
labels: pairs
lines: 2 -1
names: line
steps: on
drag: off
```

The dashed lines are the steps. From A (1, 1) to B (2, 3) it's 1 across and 2 up, and $2 ÷ 1 = 2$. From B to C (4, 7) it's 2 across and 4 up, and $4 ÷ 2 = 2$ again. From A to C it's 3 across and 6 up: once more 2.

It is always so. Under each piece of the line, the steps across and up make a right triangle. The steps across are parallel, so the line crosses them at equal angles. And each triangle has a right angle. So they have two equal angles, and then they are similar ([Two angles are enough](lesson:sim-02)). In similar triangles the ratio of two sides is the same, and here that ratio is up divided by across.

This number is called the line's slope. In [What a line tells you](lesson:plane-03) it was the step, how far $y$ goes up when $x$ grows by 1. Now you can find it from any two points. From (3, 2) to (9, 5):

```keys B01 entry=alg
() 5 − 2 ▶ ÷ () 9 − 3 ENTER
```

```keys B01 entry=rpn
5 ENTER 2 − 9 ENTER 3 − ÷
```

The screen shows <disp v="B01">0.5000</disp>.

```item MV2T2
prompt: What is the slope of the line through $(1, 3)$ and $(6, 7)$?
operands: 1, 3, 6, 7
topics: slope-any-points
twin: B01
answer: type
calculator: no
slip: MV2T2A | across divided by up | How far does the line go up for one step across? So divide the steps up by the steps across.
slip: MV2T2B | only the steps up | That is how far it goes up from one point to the other. How far is it across?
```

## Down, level and upright

A line can go down too. From (1, 7) to (9, 2):

```keys C01 entry=alg
() 2 − 7 ▶ ÷ () 9 − 1 ENTER
```

```keys C01 entry=rpn
2 ENTER 7 − 9 ENTER 1 − ÷
```

The screen shows <disp v="C01">-0.6250</disp>. The minus sign says that the line goes down when you go to the right.

For the steps up and for the steps across you must subtract in the same order, here the second point less the first. You may also begin with the other point. That gives $(7 − 2) ÷ (1 − 9)$, so $5 ÷ (−8)$, and it is the same number. Only if you mix the two orders is the sign wrong.

A level line goes 0 up, and so its slope is 0. A line straight up goes 0 across. You would have to divide by 0, and that has no answer. So a line straight up has no slope.

```item MV2T3
prompt: What is the slope of the line through $(2, 9)$ and $(12, 3)$?
operands: 2, 9, 12, 3
topics: slope-down
twin: C01
answer: type
calculator: no
slip: MV2T3A | the sign wrong | Go from left to right. Does the line go up or down?
slip: MV2T3B | only the steps down | That is how far it goes down from one point to the other. How far is it across?
```

## The same slope

Two lines with the same slope are parallel. For each step across, both go up equally far. So they are always the same distance apart, measured straight up, and they never meet. Here both have the slope 2, and they stay 4 apart:

```widget W02 grid
across: x
xlo: 0
xhi: 5
xstep: 1
up: y
ylo: -1
yhi: 13
ystep: 1
lines: 2 -1, 2 3
names: lower upper
meet: hidden
drag: off
```

It goes the other way round too. Parallel lines cross the steps across at equal angles. So the triangles under them are similar, and the slopes are the same. (Upright lines are parallel to each other too, but they have no slope.)

But if two lines with the same slope have a point in common, they are 0 apart there, and so everywhere. Then they aren't two lines but one. That helps with a question that the eye can't answer. Are A (−2, −3), B (2, 0) and C (10, 6) on one straight line? From A to B it is 4 across and 3 up, so the slope is $3 ÷ 4 = 0.75$. From B to C:

```keys D01 entry=alg
() 6 − 0 ▶ ÷ () 10 − 2 ENTER
```

```keys D01 entry=rpn
6 ENTER 0 − 10 ENTER 2 − ÷
```

The screen shows <disp v="D01">0.7500</disp>. The slopes are the same, and B is on both. So yes, all three are on one line.

```item MV2T4
prompt: $A (1, 2)$, $B (5, 4)$ and C are on one straight line. The first number of C is 15. What is the second one?
operands: 1, 2, 5, 4, 15
topics: same-slope
twin: D01
answer: type
calculator: no
slip: MV2T4A | the same steps up as before | From A to B it is only 4 across, and from B to C it's 10.
slip: MV2T4B | as far up as across | From A to B the line goes 4 across, but only 2 up.
```

## Exercises

1. A stair is 28 centimetres deep and 17.5 centimetres high. How many percent is that? And how long must a ramp of 6 percent be, if it goes up as far as one such stair?
2. A (0, 0), B (6, 3), C (8, 7) and D (2, 4) are the corners of a figure, in this order. Is it a parallelogram? Use only slopes.
3. The road to the lighthouse goes 1200 metres across and 84 metres up. If it is straight, how long is it on the ground?

## Answers

1. For the stair, divide up by across:

   ```keys E01 entry=alg
   17.5 ÷ 28 × 100 ENTER
   ```

   ```keys E01 entry=rpn
   17.5 ENTER 28 ÷ 100 ×
   ```

   The screen shows <disp v="E01">62.5000</disp>, so 62.5 percent. The ramp goes up 6 centimetres for 100 across. To go up 17.5 it needs $17.5 ÷ 0.06$ centimetres:

   ```keys E02 entry=alg
   17.5 ÷ 0.06 ENTER
   ```

   ```keys E02 entry=rpn
   17.5 ENTER 0.06 ÷
   ```

   The screen shows <disp v="E02" e="alg">291.6667</disp><disp v="E02" e="rpn">≈291.6667</disp>, so almost 3 metres.

2. AB goes 6 across and 3 up, slope 0.5. DC goes from (2, 4) to (8, 7), 6 across and 3 up, slope 0.5 too. BC goes 2 across and 4 up, slope 2, and AD as well. So the sides are parallel two and two, and it is a parallelogram.

3. Across and up are the short sides of a right triangle, and the road is its hypotenuse:

   ```keys E03 entry=alg
   √x 1200 × 1200 + 84 × 84 ENTER
   ```

   ```keys E03 entry=rpn
   1200 ENTER 1200 × 84 ENTER 84 × + √x
   ```

   The screen shows <disp v="E03" e="alg">1,202.9364</disp><disp v="E03" e="rpn">≈1,202.9364</disp>. That is not even 3 metres more than on the map. So for a road it hardly matters whether you measure level or along the ground.

## Mixed review

```item MV2M1
prompt: What is the second number of the point in the middle between $(3, −7)$ and $(9, 15)$?
operands: 3, 7, 9, 15
topics: midpoint
answer: type
calculator: no
slip: MV2M1A | the minus sign lost | −7 lies below 0. Take $−7 + 15$, and then half of it.
slip: MV2M1B | not halved | Add the two second numbers, and then take half.
```

```item MV2M2
prompt: A ball has a radius of 15 centimetres. Its volume is how many times π cubic centimetres?
operands: 15
topics: ball-volume
answer: type
calculator: no
slip: MV2M2A | only half of the ball | That is half a ball, two thirds of the cylinder. How much is the whole one?
slip: MV2M2B | the surface | That is the skin, as large as four circles. What does the ball hold?
```

```item MV2M3
prompt: Two angles of a triangle are 47 and 68 degrees. How many degrees is the third one?
operands: 47, 68
topics: triangle-sum
answer: type
calculator: no
slip: MV2M3A | only the two together | That is the first two together. What is missing to 180?
```

```item MV2M4
prompt: Solve $9x − 6 = 5x + 50$.
topics: letter-and-numbers
answer: type
calculator: no
slip: MV2M4A | the 6 taken away on the right | Add 6 on both sides. Then $4x = 56$.
```
