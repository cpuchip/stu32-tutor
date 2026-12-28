---
id: move-04
title: A quarter turn
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers coordinates degrees long-side pythagoras-back area-squares radius-from-area fourth-corner slope-any-points slope-down fold shortest-way
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# A quarter turn

<voice v="story">Behind Gullhaven lies a square field, but only two of its four posts still stand. On Corwen's map, counted in metres, they are at (35, 20) and (95, 45), at the two ends of one side. She has to put up the other two.</voice><voice v="plain">You have a square field, but only two of its four posts still stand. On the map, counted in metres, they are at (35, 20) and (95, 45), at the two ends of one side. You have to put up the other two.</voice>
Where do the two missing posts go?

## From before

```item MV4F1
prompt: The point $(−3, 7)$ is folded over the x axis. What is the second number of its new place?
operands: 3, 7
topics: fold
answer: type
calculator: no
working: none
slip: MV4F1A | folded over the y axis | That fold changes the first number. The x axis runs level, so up becomes down.
```

```item MV4F2
prompt: What is the slope of the line through $(1, 2)$ and $(6, 10)$?
operands: 1, 2, 6, 10
topics: slope-any-points
answer: type
calculator: no
slip: MV4F2A | across divided by up | How far does the line go up for one step across? So divide the steps up by the steps across.
slip: MV4F2B | only the steps up | That is how far it goes up from one point to the other. How far is it across?
```

## Before you start

You need squared paper, tracing paper, a pencil and a pin.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Right becomes up

Draw a triangle with the corners A (1, 1), B (5, 2) and C (2, 6), and copy it onto tracing paper, together with the two axes. Hold the copy with the pin at (0, 0), and turn it a quarter turn to the left, so 90 degrees.

```widget W01 turn
points: A 1 1, B 5 2, C 2 6
x: 0
y: 0
quarters: 1
move: on
```

Where does B (5, 2) land? You get to B by going 5 steps to the right and 2 up. Now turn this way along with the paper. Right becomes up, and up becomes left. So you go 5 steps up and 2 to the left, and you are at (−2, 5).

It works for every point. Take (−4, 3), left of the y axis. You go 4 to the left and 3 up. After the turn, left has become down, and up has become left. So you go 4 down and 3 to the left, to (−3, −4).

Look at the numbers. The two change places, and the new first number gets the other sign. So (4, −3), below the x axis, lands on (3, 4), without a minus sign. With letters, a quarter turn to the left takes $(x, y)$ to $(−y, x)$.

Is it really a right angle between the way to (5, 2) and the way to (−2, 5)? The square on each of the two ways is $5 × 5 + 2 × 2 = 29$, together 58. From (5, 2) to (−2, 5) it's 7 across and 3 up:

```keys A01 entry=alg
7 × 7 + 3 × 3 ENTER
```

```keys A01 entry=rpn
7 ENTER 7 × 3 ENTER 3 × +
```

The screen shows <disp v="A01">58.0000</disp>. The squares fit, so there is a right angle ([The rule turned round](lesson:pyth-02)).

```why
ask: Where does the minus sign come from?
because: Up becomes left. So a point that was above the x axis lands left of the y axis, and there the first numbers have a minus sign. If the point was below the x axis, then down becomes right, and the first number has none.
```

```item MV4T1
prompt: The point $(8, 3)$ is turned a quarter turn to the left about $(0, 0)$. What is the first number of its new place?
operands: 8, 3, 0, 0
topics: quarter-turn
twin: A01
answer: type
calculator: no
working: none
slip: MV4T1A | turned to the right | Up becomes left, if you turn to the left.
slip: MV4T1B | a half turn | That is two quarter turns. After one, the two numbers have changed places.
```

## To the right, and half round

To the right it's the other way round. Right becomes down, and up becomes right. So (5, 2) lands on (2, −5).

And a half turn is two quarter turns. To the left, the first takes (5, 2) to (−2, 5), and the second takes that to (−5, −2). Both numbers get the other sign, and to the right you'd land on the same point.

What if you want to turn by 30 degrees? Then you need sine and cosine. [Polar and rectangular](lesson:trig-04) shows how.

## About another point

The pin needn't be at (0, 0). Then you count the steps from the pin.

```widget W02 turn
points: A 3 2, B 7 3, C 4 5
x: 2
y: 1
quarters: 1
move: on
```

From the pin at (2, 1) to B (7, 3) it is 5 to the right and 2 up. After the turn it's 5 up and 2 to the left, so from (2, 1) you get to (0, 6).

Now with larger numbers. A gate is hung on a post at (80, 30), and its other end is at (120, 45), counted in centimetres and seen from above. It swings a quarter turn to the left. The end was 40 to the right of the post and 15 up. Now it's 15 to the left:

```keys B01 entry=alg
80 − () 45 − 30 ENTER
```

```keys B01 entry=rpn
80 ENTER 45 ENTER 30 − −
```

The screen shows <disp v="B01">65.0000</disp>. And it's 40 up:

```keys B02 entry=alg
30 + () 120 − 80 ENTER
```

```keys B02 entry=rpn
30 ENTER 120 ENTER 80 − +
```

The screen shows <disp v="B02">70.0000</disp>. So the end of the gate is at (65, 70).

```item MV4T2
prompt: The point $(10, 7)$ is turned a quarter turn to the left about $(4, 2)$. What is the second number of its new place?
operands: 10, 7, 4, 2
topics: turn-about-point
twin: B02
answer: type
calculator: no
slip: MV4T2A | turned to the right | Right becomes up, if you turn to the left. So go up from 2.
slip: MV4T2B | only the steps | That is the step from the point it turns about. Take it from there.
```

## A square from one side

Two corners next to each other are enough for a square, if you know on which side it lies.

```widget W03 grid
across: x
xlo: -2
xhi: 6
xstep: 1
up: y
ylo: 0
yhi: 9
ystep: 1
points: A 1 2, B 5 4, C 3 8, D -1 6
labels: pairs
join: on
drag: off
```

From A (1, 2) to B (5, 4) it is 4 to the right and 2 up. The next side is as long and stands at a right angle to it. So turn the steps to the left: 4 up and 2 to the left. From B they bring you to C (3, 8), and from A to D (−1, 6).

Now the field. From (35, 20) to (95, 45) it is 60 to the right and 25 up. Turned to the left, that's 60 up and 25 to the left. From (95, 45) you get across to:

```keys C01 entry=alg
95 − () 45 − 20 ENTER
```

```keys C01 entry=rpn
95 ENTER 45 ENTER 20 − −
```

The screen shows <disp v="C01">70.0000</disp>. And up to:

```keys C02 entry=alg
45 + () 95 − 35 ENTER
```

```keys C02 entry=rpn
45 ENTER 95 ENTER 35 − +
```

The screen shows <disp v="C02">105.0000</disp>. So one post goes to (70, 105). From (35, 20) the same steps lead to (10, 80), and there stands the other. But a second square is possible, on the other side of the two old posts. Only somebody who knows the field can say which one it is.

```item MV4T3
prompt: $A (1, 2)$ and $B (9, 5)$ are corners of a square ABCD. It lies to your left if you walk from A to B. What is the first number of C?
operands: 1, 2, 9, 5
topics: square-from-side
twin: C02
answer: type
calculator: no
slip: MV4T3A | on the right side | That is the square to your right. Turn the steps to the left.
slip: MV4T3B | from A | That is the corner next to A, so D. C is next to B.
```

## Slopes at a right angle

In the small square, AB goes 4 across and 2 up, so its slope is $2 ÷ 4 = 0.5$. BC goes 2 to the left and 4 up, so its slope is $4 ÷ (−2) = −2$. That's no accident. In a quarter turn up and across change places, and one of them gets the other sign. So the slope is turned over, and it gets the other sign too. A number times itself turned over makes 1. So if you multiply the two slopes, you always get −1.

It goes the other way round too. Only one slope gives −1 with 0.5, and that is −2. So every line with the slope −2 is parallel to BC. And BC stands at a right angle to AB, so the line does too.

For a line with the slope 0.8, the slope at a right angle to it is:

```keys D01 entry=alg
1 +/− ÷ 0.8 ENTER
```

```keys D01 entry=rpn
1 +/− ENTER 0.8 ÷
```

The screen shows <disp v="D01">-1.2500</disp>. Only a level line and an upright one don't fit. They are at a right angle, but the upright one has no slope.

```item MV4T4
prompt: A line has the slope 5. What is the slope of a line at a right angle to it?
operands: 5
topics: right-angle-slopes
twin: D01
answer: type
calculator: no
slip: MV4T4A | only turned over | One line goes up to the right. Which way does the other one go?
slip: MV4T4B | only the sign | With 1 across it goes 5 up. After the turn it's 5 across.
```

## Exercises

1. Turn (−4, 3) a quarter turn to the right about (0, 0). Then turn the new point to the left, and see whether you are back.
2. A triangle has the corners A (−2, −1), B (6, 3) and C (3, 9). Does it have a right angle? Use only slopes.
3. How long is a side of the field with the posts at (35, 20) and (95, 45), and how many square metres is the whole field?

## Answers

1. From (0, 0) it is 4 to the left and 3 up. To the right, left becomes up and up becomes right. So you land on (3, 4). To the left, 3 right becomes 3 up, and 4 up becomes 4 left. That's (−4, 3) again.

2. AB goes 8 across and 4 up, slope 0.5. BC goes 3 to the left and 6 up, slope −2. Multiplied they give −1, so there is a right angle at B.

3. A side is the hypotenuse of a right triangle with the short sides 60 and 25:

   ```keys E01 entry=alg
   √x 60 × 60 + 25 × 25 ENTER
   ```

   ```keys E01 entry=rpn
   60 ENTER 60 × 25 ENTER 25 × + √x
   ```

   The screen shows <disp v="E01">65.0000</disp>, so 65 metres. The field is $65 × 65 = 4225$ square metres. You had that number already, just before you took the root.

## Mixed review

```item MV4M1
prompt: The shore is the x axis. How long is the shortest way from $(0, 8)$ to the shore and on to $(21, 12)$?
operands: 0, 8, 21, 12
topics: shortest-way
answer: type
calculator: no
slip: MV4M1A | across and down added | Fold one place over the shore. The straight way is the hypotenuse.
slip: MV4M1B | the root forgotten | That is the area of the square on the way. Which number times itself is that?
```

```item MV4M2
prompt: The area of a circle is 144 times π square centimetres. How many centimetres is its radius?
operands: 144
topics: radius-from-area
answer: type
calculator: no
slip: MV4M2A | half of it | The area is π times the radius times the radius. Which number times itself is 144?
slip: MV4M2B | the way across | That is the whole way across. The radius is half of it.
```

```item MV4M3
prompt: $A (4, 2)$, $B (10, 5)$, $C (13, 11)$ and D are the corners of a parallelogram, in this order. What is the second number of D?
operands: 4, 2, 10, 5, 13, 11
topics: fourth-corner
answer: type
calculator: no
slip: MV4M3A | only the step | That is the step from B to C. Take it from A.
slip: MV4M3B | on the wrong side | You went from C the same way as from A to B. But D lies the other way.
```

```item MV4M4
prompt: Solve $6x − 8 = 2x + 52$.
topics: letter-and-numbers
answer: type
calculator: no
slip: MV4M4A | the 8 taken away on the right | Add 8 on both sides. Then $4x = 60$.
```
