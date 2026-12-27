---
id: move-01
title: Halfway
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers coordinates grid-distance side-angle-side parallelogram triangle-area point-distance distance-signs volume-scale cylinder-volume
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Halfway

<voice v="story">Two posts stand on the shore of Gullhaven's bay, and a rope is stretched between them. Exactly in the middle Corwen wants to hang a lantern. On the map one post is at (120, 340), and the other at (480, 90), counted in metres.</voice><voice v="plain">Two posts stand on the shore of a bay, and a rope is stretched between them. Exactly in the middle you want to hang a lantern. On the map one post is at (120, 340), and the other at (480, 90), counted in metres.</voice>
Where on the map does the lantern go?

## From before

```item MV1F1
prompt: How many steps is it straight from $(1, 2)$ to $(7, 10)$?
operands: 1, 2, 7, 10
topics: point-distance
answer: type
calculator: no
slip: MV1F1A | across and up added | That is the way along the grid. The straight way is the hypotenuse.
slip: MV1F1B | the root forgotten | That is the area of the square on the way. Which number times itself is that?
```

```item MV1F2
prompt: How many steps is it from $(−6, 2)$ to $(3, 2)$?
operands: 6, 2, 3, 2
topics: grid-distance
answer: type
calculator: no
slip: MV1F2A | the minus sign lost | −6 is on the other side of 0. Go to 0 first, and then on.
```

## Before you start

You need squared paper, a pencil and a ruler.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Half across, half up

Begin with small numbers. Where is the middle M between A and B?

```widget W01 grid
across: x
xlo: 0
xhi: 10
xstep: 1
up: y
ylo: 0
yhi: 6
ystep: 1
points: A 2 1, M 5 3, B 8 5
labels: pairs
drag: off
```

From A (2, 1) to B (8, 5) it is 6 steps across and 4 up. Go only half of each, 3 across and 2 up, and you are at M (5, 3). From there the same 3 across and 2 up bring you to B. Each time the steps are the short sides of a right triangle, and the two triangles are equal, because two sides and the angle between them are the same. So M is as far from A as from B. And both triangles lie the same way on the grid, so the line leaves M at the same angle at which it came. The way doesn't bend there.

You can find 5 without counting steps. It is halfway between 2 and 8, so add them and take half: $(2 + 8) ÷ 2 = 5$. And 3 is halfway between 1 and 5.

Now the lantern. First across:

```keys A01 entry=alg
() 120 + 480 ▶ ÷ 2 ENTER
```

```keys A01 entry=rpn
120 ENTER 480 + 2 ÷
```

The screen shows <disp v="A01">300.0000</disp>. Then up:

```keys A02 entry=alg
() 340 + 90 ▶ ÷ 2 ENTER
```

```keys A02 entry=rpn
340 ENTER 90 + 2 ÷
```

The screen shows <disp v="A02">215.0000</disp>. So the lantern goes to (300, 215).

```why
ask: Why do you find the middle by adding the two numbers, and not by subtracting them?
because: If you subtract, you get how far apart they are, and half of that is only the step to the middle. You'd still have to add it to the smaller number. If you add the two and take half, you are there at once.
```

```item MV1T1
prompt: What is the second number of the point in the middle between $(8, 3)$ and $(2, 11)$?
operands: 8, 3, 2, 11
topics: midpoint
twin: A02
answer: type
calculator: no
slip: MV1T1A | half of the step | That is the step from 3 to the middle. Where do you end up if you go it?
slip: MV1T1B | not halved | Add the two second numbers, and then take half.
```

## Across 0

It works with minus signs too. The middle between −5 and 8:

```keys B01 entry=alg
() 5 +/− + 8 ▶ ÷ 2 ENTER
```

```keys B01 entry=rpn
5 +/− ENTER 8 + 2 ÷
```

The screen shows <disp v="B01">1.5000</disp>. Check it: from −5 to 1.5 it is 6.5 steps, and from 1.5 to 8 it's 6.5 too.

```item MV1T2
prompt: What is the first number of the point in the middle between $(−9, 4)$ and $(3, 7)$?
operands: 9, 4, 3, 7
topics: midpoint
twin: B01
answer: type
calculator: no
slip: MV1T2A | the minus sign lost | One point is left of 0. Take $−9 + 3$, and then half of it.
slip: MV1T2B | not halved | That is −9 and 3 together. Now take half.
```

## A third of the way

The middle is only one place on the way. Go from (−4, 1) to (5, 7), but only a third of it. Across it is 9 steps, and a third of that is 3. Up it is 6, and a third is 2. So you stop at $−4 + 3 = −1$ across:

```keys C01 entry=alg
4 +/− + 9 ÷ 3 ENTER
```

```keys C01 entry=rpn
4 +/− ENTER 9 ENTER 3 ÷ +
```

The screen shows <disp v="C01">-1.0000</disp>. Up it is $1 + 2 = 3$, so you are at (−1, 3).

```item MV1T3
prompt: You go from $(2, 3)$ straight to $(14, 15)$, but only a quarter of the way. What is the first number of the point where you stop?
operands: 2, 3, 14, 15
topics: part-of-the-way
twin: C01
answer: type
calculator: no
slip: MV1T3A | only the step | That is a quarter of the way across. You didn't start at 0.
slip: MV1T3B | from the other end | That is a quarter of the way back from (14, 15).
```

## The fourth corner

Of a parallelogram you know only the corners A (1, 1), B (6, 2) and C (8, 6). How do you find D?

```widget W02 grid
across: x
xlo: 0
xhi: 10
xstep: 1
up: y
ylo: 0
yhi: 8
ystep: 1
points: A 1 1, B 6 2, C 8 6, D 3 5
labels: pairs
join: on
drag: off
```

The side AD is as long as BC and parallel to it. So from A to D you take the same steps as from B to C: 2 across and 4 up. That brings you from (1, 1) to (3, 5).

In one line, for the first number: the step from B to C is $8 − 6$, and you take it from 1. That makes $1 + 8 − 6$, so A and C together less B:

```keys D01 entry=alg
1 + 8 − 6 ENTER
```

```keys D01 entry=rpn
1 ENTER 8 + 6 −
```

The screen shows <disp v="D01">3.0000</disp>. The second number goes the same way.

Now draw the two diagonals, AC and BD. The middle between A and C is (4.5, 3.5), and between B and D it is (4.5, 3.5) too. That is so in every parallelogram: its diagonals cut each other in half. For D is A and C together less B. So B and D together are as much as A and C together, and half of it is the same too.

```item MV1T4
prompt: $A (2, 1)$, $B (9, 3)$, $C (11, 8)$ and D are the corners of a parallelogram, in this order. What is the first number of D?
operands: 2, 1, 9, 3, 11, 8
topics: fourth-corner
twin: D01
answer: type
calculator: no
slip: MV1T4A | only the step | That is the step from B to C. Take it from A.
slip: MV1T4B | on the wrong side | You went from C the same way as from A to B. But D lies the other way.
```

## The middles of four sides

Draw a figure with any four corners, as crooked as you like, only its sides mustn't cross. Mark the middle of each side, and join the four middles in their order. Here is one to move:

```widget W03 middles
points: A 0 0, B 8 2, C 6 8, D 2 6
move: on
```

However you move the corner, the figure inside is a parallelogram. Why?

Go from the middle of AB to the middle of BC, by way of B. That is half of the steps from A to B, and then half of the steps from B to C. Together they make half of the steps from A to C.

Now go from the middle of AD to the middle of DC, by way of D. That is half of the steps from A to D, and then half of the steps from D to C. Together they make half of the steps from A to C again. So these two sides have the same steps, and they are parallel.

The other two sides are both half of the steps from B to D, in the same way. So they are parallel too, and the figure is a parallelogram, whatever the outer one looks like.

## Exercises

1. M (4, 3) is the middle between A (1, −2) and B. Where is B?
2. A triangle has the corners A (0, 0), B (8, 0) and C (2, 6). Join the middle of AC to the middle of BC. How long is that line, and how does it lie to AB?
3. A (−2, 1), B (4, 3), C (6, 9) and D (0, 7) are the corners of a figure, in this order. Is it a parallelogram? Find out without drawing it.

## Answers

1. From A to M it is 3 across and 5 up. Go the same steps once more, from (4, 3) to (7, 8). That is B.

2. The middles are (1, 3) and (5, 3). So the line is 4 steps long and level, like AB. It is parallel to AB and half as long. It's so in every triangle, because half of the way from A to C and half of the way from C to B make half of the way from A to B.

3. The middle between A and C is (2, 5), and the middle between B and D is (2, 5) too. The diagonals cut each other in half. From A to B it's 6 across and 2 up, and from D to C too. So yes, it's a parallelogram.

## Mixed review

```item MV1M1
prompt: Every length of a clay jug becomes 3 times as long. It held 4 litres. How many litres does it hold now?
operands: 3, 4
topics: volume-scale
answer: type
calculator: no
slip: MV1M1A | multiplied only once | It becomes 3 times as high, but also 3 times as long and 3 times as wide.
slip: MV1M1B | multiplied only twice | That is right for an area. A solid grows in three directions.
```

```item MV1M2
prompt: A cylinder has a radius of 6 centimetres and a height of 5. Its volume is how many times π cubic centimetres?
operands: 6, 5
topics: cylinder-volume
answer: type
calculator: no
slip: MV1M2A | the radius only once | The floor is a circle, and its area is π times the radius times the radius.
slip: MV1M2B | the side | That is the label. The volume is the floor times the height.
```

```item MV1M3
prompt: A triangle has a base of 14 centimetres and a height of 9. How many square centimetres is its area?
operands: 14, 9
topics: triangle-area
answer: type
calculator: no
slip: MV1M3A | not halved | That is the parallelogram. The triangle is half of it.
```

```item MV1M4
prompt: Solve $8x − 5 = 4x + 43$.
topics: letter-and-numbers
answer: type
calculator: no
slip: MV1M4A | the 5 taken away on the right | Add 5 on both sides. Then $4x = 48$.
```
