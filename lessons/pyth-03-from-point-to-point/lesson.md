---
id: pyth-03
title: From point to point
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation squaring square-root-meaning root-between coordinates pair-order four-parts grid-distance letter-and-numbers triangle-equation isosceles-angles pythagoras-why long-side root-length short-side right-angle-test
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# From point to point

<voice v="story">Corwen's map of the bay has a grid, and one step of it is 100 metres. The harbour wall ends at the point A $(2, 1)$, and the lighthouse stands at B $(6, 4)$. A gull flies straight from one to the other.</voice><voice v="plain">A map of a bay has a grid, and one step of it is 100 metres. A harbour wall ends at the point A $(2, 1)$, and a lighthouse stands at B $(6, 4)$. A gull flies straight from one to the other.</voice>
How far does it fly?

## From before

```item PY3F1
prompt: The hypotenuse of a right triangle is 20 centimetres long, and one short side is 12. How many centimetres long is the other?
topics: short-side
answer: type
calculator: no
slip: PY3F1A | the sides subtracted | The rule is about the squares of the sides, $400 − 144$, and then asks for the root.
slip: PY3F1B | the root forgotten | That is the area of the square on the missing side. Which number times itself is that?
```

```item PY3F2
prompt: How many steps apart are the points $(−3, 2)$ and $(5, 2)$?
operands: 3, 2, 5, 2
topics: grid-distance
answer: type
calculator: no
slip: PY3F2A | the minus sign lost | From −3 to 0 it is 3 steps, and from there to 5 it is 5 more.
```

## Before you start

You need squared paper, a pencil and a ruler.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## The corner between

Two points on one grid line are easy: you count the steps. A and B don't lie on one line. So go there along the grid, first across and then up, and mark the corner C where you turn. Do it on your own squared paper too, and join the three points:

```widget W01 grid
across: x
xlo: 0
xhi: 8
xstep: 1
up: y
ylo: 0
yhi: 6
ystep: 1
points: A 2 1, B 6 4, C 6 1
labels: pairs
drag: off
```

From A to C it is $6 − 2 = 4$ steps across. From C to B it is $4 − 1 = 3$ steps up. The grid lines meet at a right angle, so A, B and C make a right triangle, and the straight way from A to B is its hypotenuse:

```keys A01 entry=alg
√x 4 × 4 + 3 × 3 ENTER
```

```keys A01 entry=rpn
4 ENTER 4 × 3 ENTER 3 × + √x
```

The screen shows <disp v="A01">5.0000</disp>. It is 5 steps, so the gull flies 500 metres.

```item PY3T1
prompt: How many steps is it straight from $(2, 3)$ to $(14, 19)$?
operands: 2, 3, 14, 19
twin: A01
topics: point-distance
answer: type
calculator: no
slip: PY3T1A | across and up added | That is the way along the grid. The straight way is the hypotenuse.
slip: PY3T1B | the root forgotten | That is the area of the square on the way. Which number times itself is that?
```

## Left of 0, and below it

Now from A $(−3, 5)$ to B $(2, −7)$:

```widget W02 grid
across: x
xlo: -5
xhi: 5
xstep: 1
up: y
ylo: -8
yhi: 7
ystep: 1
points: A -3 5, B 2 -7, C 2 5
labels: pairs
drag: off
```

Across, it is 3 steps from −3 to 0 and 2 more from there, so 5. As a calculation: $2 − (−3) = 5$. Down, it is 5 steps to 0 and 7 more, so 12:

```keys B01 entry=alg
√x 5 × 5 + 12 × 12 ENTER
```

```keys B01 entry=rpn
5 ENTER 5 × 12 ENTER 12 × + √x
```

The screen shows <disp v="B01">13.0000</disp>.

If you subtract for the way down too, you get $−7 − 5 = −12$, with a minus sign because it goes down. That does no harm, because $−12 × (−12)$ is 144 too. And from B back to A you get −5 across and 12 up, with the same two squares. So it doesn't matter which point you start from. The way there is as long as the way back.

```item PY3T2
prompt: How many steps is it straight from $(−2, 8)$ to $(8, −16)$?
operands: 2, 8, 8, 16
twin: B01
topics: point-distance distance-signs
answer: type
calculator: no
slip: PY3T2A | across and up added | That is the way along the grid. The straight way is the hypotenuse.
slip: PY3T2B | the minus sign lost | From −2 to 8 it is 10 steps: two to 0, and eight more.
```

## When it lies between two whole numbers

Two points on the grid are seldom a whole number of steps apart. From $(1, 2)$ to $(7, 4)$ it is 6 across and 2 up. So the square is $36 + 4 = 40$:

```keys C01 entry=alg
√x 6 × 6 + 2 × 2 ENTER
```

```keys C01 entry=rpn
6 ENTER 6 × 2 ENTER 2 × + √x
```

The screen shows <disp v="C01" e="alg">6.3246</disp><disp v="C01" e="rpn">≈6.3246</disp>. The exact distance is $\sqrt{40}$. You can check the size in your head. 40 lies between 36 and 49, so its root lies between 6 and 7.

```item PY3T3
prompt: The straight way from $(2, 3)$ to $(9, 12)$ lies between two whole numbers of steps. What is the smaller one?
operands: 2, 3, 9, 12
twin: C01
topics: point-distance root-between
answer: type
calculator: no
working: none
slip: PY3T3A | across and up added | That is the way along the grid. The straight way is the hypotenuse.
slip: PY3T3B | the larger one | That is the larger one. $12 × 12$ is already 144.
```

```why
ask: Why is the straight way never longer than the way across and up?
because: The way across and the way up are the two short sides. In Pythagoras' picture they make the side of the large square, end to end, and the square on the hypotenuse lies inside it. So the hypotenuse is shorter than both together. Only when both points lie on one grid line are the two ways the same.
```

## Exercises

Sketch the points first, then work it out and check.

1. How far is it from $(1, 1)$ to $(16, 21)$?
2. How far is it from $(−2, −3)$ to $(1, 1)$?
3. You stand at $(0, 0)$. Which of the points $(7, 1)$ and $(5, 5)$ is closer to you?

## Answers

1. 15 steps across and 20 up:

   ```keys E01 entry=alg
   √x 15 × 15 + 20 × 20 ENTER
   ```

   ```keys E01 entry=rpn
   15 ENTER 15 × 20 ENTER 20 × + √x
   ```

   The screen shows <disp v="E01">25.0000</disp>.

2. From −2 to 1 it is 3 steps, and from −3 to 1 it is 4:

   ```keys E02 entry=alg
   √x 3 × 3 + 4 × 4 ENTER
   ```

   ```keys E02 entry=rpn
   3 ENTER 3 × 4 ENTER 4 × + √x
   ```

   The screen shows <disp v="E02">5.0000</disp>.

3. To $(7, 1)$ the square is

   ```keys E03 entry=alg
   7 × 7 + 1 × 1 ENTER
   ```

   ```keys E03 entry=rpn
   7 ENTER 7 × 1 ENTER 1 × +
   ```

   The screen shows <disp v="E03">50.0000</disp>. To $(5, 5)$ it is $25 + 25 = 50$ as well. Neither is closer. Both are exactly $\sqrt{50}$ steps away, and you didn't even need the root.

## Mixed review

```item PY3M1
prompt: The hypotenuse of a right triangle is 50 centimetres long, and one short side is 14. How many centimetres long is the other?
topics: short-side
answer: type
calculator: no
slip: PY3M1A | the sides subtracted | The rule is about the squares of the sides, $2500 − 196$, and then asks for the root.
slip: PY3M1B | the root forgotten | That is the area of the square on the missing side. Which number times itself is that?
```

```item PY3M2
prompt: The top angle of an isosceles triangle is 82°. How many degrees is each base angle?
topics: isosceles-angles
answer: type
calculator: no
slip: PY3M2A | not halved | That is both base angles together. Each is half of it.
slip: PY3M2B | only the 82 halved | Take 82 from 180 first, and then halve what is left.
```

```item PY3M3
prompt: The angles of a triangle are $x$, $2x$ and $7x$ degrees. What is $x$?
operands: 2, 7
topics: triangle-equation
answer: type
calculator: no
slip: PY3M3A | the single $x$ left out | $x + 2x + 7x$ is $10x$.
```

```item PY3M4
prompt: Solve $4x − 5 = 2x + 9$.
topics: letter-and-numbers
answer: type
calculator: no
slip: PY3M4A | the 5 taken away again | Add 5 to both sides. Then $2x = 14$.
```

## Checkpoint

Questions on the whole unit.

```item CPG3A
prompt: The short sides of a right triangle are 8 and 15 centimetres. How many centimetres long is the hypotenuse?
topics: long-side
answer: type
calculator: no
slip: CPG3A1 | the sides added | The rule adds the squares of the sides, $64 + 225$.
slip: CPG3A2 | the root forgotten | That is the area of the square on the hypotenuse. Which number times itself is that?
```

```item CPG3B
prompt: The hypotenuse of a right triangle is 25 centimetres long, and one short side is 7. How many centimetres long is the other?
topics: short-side
answer: type
calculator: no
slip: CPG3B1 | the sides subtracted | The rule is about the squares of the sides, $625 − 49$, and then asks for the root.
slip: CPG3B2 | the root forgotten | That is the area of the square on the missing side. Which number times itself is that?
slip: CPG3B3 | the squares added | That would be longer than the hypotenuse, and no short side is. Take the square of 7 away from the square of 25.
```

```item CPG3C
prompt: Squares stand on the sides of a right triangle. The two on the short sides have areas of 20 and 16 square centimetres. What is the area of the one on the hypotenuse, in square centimetres?
topics: pythagoras-why
answer: type
calculator: no
slip: CPG3C1 | the side, not the area | That is the length of the hypotenuse. The question asks for the area of the square on it.
```

```item CPG3D
prompt: Three triangles have the sides 6, 7, 9 and 29, 20, 21 and 10, 10, 14. How many of them have a right angle?
operands: 6, 7, 9, 29, 20, 21, 10, 10, 14
topics: right-angle-test
answer: type
calculator: no
working: none
slip: CPG3D1 | one that only looks right | Work out all three. $10^{2} + 10^{2}$ is 200, and $14^{2}$ is 196.
slip: CPG3D2 | none found | Work out all three, each time with the longest side alone, wherever it stands. Try the squares of 20 and 21.
```

```item CPG3E
prompt: How many steps is it straight from $(1, 2)$ to $(9, 8)$?
operands: 1, 2, 9, 8
topics: point-distance
answer: type
calculator: no
slip: CPG3E1 | across and up added | That is the way along the grid. The straight way is the hypotenuse.
slip: CPG3E2 | the root forgotten | That is the area of the square on the way. Which number times itself is that?
```

```item CPG3F
prompt: How many steps is it straight from $(−4, 3)$ to $(5, −9)$?
operands: 4, 3, 5, 9
topics: point-distance distance-signs
answer: type
calculator: no
slip: CPG3F1 | the minus signs lost | From −4 to 5 it is 9 steps, and from 3 down to −9 it is 12.
slip: CPG3F2 | across and down added | That is the way along the grid. The straight way is the hypotenuse.
```

```item CPG3G
prompt: The short sides of a right triangle are 8 and 9 centimetres. The length of the hypotenuse lies between two whole numbers. What is the smaller one?
topics: root-length root-between
answer: type
calculator: no
working: none
slip: CPG3G1 | the larger one | That is the larger one. $13 × 13$ is already 169.
slip: CPG3G2 | the sides added | The rule adds the squares of the sides, $64 + 81$.
```
