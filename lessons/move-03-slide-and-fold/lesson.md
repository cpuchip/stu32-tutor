---
id: move-03
title: Slide and fold
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers coordinates grid-distance point-distance long-side congruent three-sides vertical-angles isosceles-angles cone-volume slope-down
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Slide and fold

<voice v="story">Corwen stands at the lighthouse, 300 metres from the straight shore of Gullhaven's bay. She wants to fill a bucket at the water and carry it to the village. The village lies 1200 metres further along the shore, and 600 metres from it.</voice><voice v="plain">You stand at a lighthouse, 300 metres from the straight shore of a bay. You want to fill a bucket at the water and carry it to the village. The village lies 1200 metres further along the shore, and 600 metres from it.</voice>
Where at the shore do you fill the bucket, so that the whole way is as short as possible?

## From before

```item MV3F1
prompt: The short sides of a right triangle are 9 and 40 centimetres long. How long is the hypotenuse?
operands: 9, 40
topics: long-side
answer: type
calculator: no
slip: MV3F1A | the two added | The hypotenuse is shorter than the way along the two short sides.
slip: MV3F1B | the root forgotten | That is the area of its square. Which number times itself is that?
```

```item MV3F2
prompt: How many steps is it from $(−8, 1)$ to $(4, 1)$?
operands: 8, 1, 4, 1
topics: grid-distance
answer: type
calculator: no
slip: MV3F2A | the minus sign lost | −8 is on the other side of 0. Go to 0 first, and then on.
```

## Before you start

You need squared paper, tracing paper, a pencil and a ruler.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

Draw a triangle with the corners A (−5, 1), B (−1, 2) and C (−3, 6) on the squared paper, copy it onto the tracing paper, and move the copy.

## Slide

Slide the copy 7 steps to the right and 8 down, without turning it.

```widget W01 slide
points: A -5 1, B -1 2, C -3 6
across: 7
up: -8
move: on
```

Every corner moves by the same steps. So you add 7 to each first number and take 8 from each second one. A (−5, 1) goes to (2, −7).

The size and the shape stay. From A to B it was 4 across and 1 up, and it still is, because both corners have moved by the same steps.

On a map with larger numbers it's no different. A buoy lies at (−135, 260), and a storm carries it 480 metres to the right and 375 down. Now it is here across:

```keys A01 entry=alg
135 +/− + 480 ENTER
```

```keys A01 entry=rpn
135 +/− ENTER 480 +
```

The screen shows <disp v="A01">345.0000</disp>. And up:

```keys A02 entry=alg
260 − 375 ENTER
```

```keys A02 entry=rpn
260 ENTER 375 −
```

The screen shows <disp v="A02">-115.0000</disp>. So the buoy lies at (345, −115).

```item MV3T1
prompt: The point $(−4, 9)$ is slid 11 to the right and 15 down. What is the second number of its new place?
operands: 4, 9, 11, 15
topics: slide
twin: A02
answer: type
calculator: no
slip: MV3T1A | slid up | Down makes the second number smaller.
slip: MV3T1B | the first number | That is how far it is across. How far is it up or down?
```

## Fold over a line

Now draw an upright line, fold the paper along it, and look where the triangle lands.

```widget W02 fold
points: A -5 1, B -1 2, C -3 6
line: upright
at: 1
move: on
```

Each corner lands on the other side of the line, equally far from it and at the same height. A (−5, 1) is 6 steps left of the line at $x = 1$, so it lands 6 steps right of it:

```keys B01 entry=alg
1 + () 1 − 5 +/− ENTER
```

```keys B01 entry=rpn
1 ENTER 1 ENTER 5 +/− − +
```

The screen shows <disp v="B01">7.0000</disp>. So A lands on (7, 1).

If the fold line is the y axis, it is very simple. Then (−5, 1) lands on (5, 1), and only the sign of the first number changes. And if you fold over the x axis, only the sign of the second one changes.

```why
ask: Why do the lengths and the angles stay the same when you fold?
because: If the fold line is upright, the steps across between two corners turn round, but there are as many of them as before. The steps up stay. If the line is level, it's the other way round. So the side is still the hypotenuse of a right triangle with the same short sides. If all three sides of a triangle keep their lengths, then its angles stay too, because three sides fix a triangle.
```

```item MV3T2
prompt: The point $(−4, 2)$ is folded over the upright line at $x = 3$. What is the first number of its new place?
operands: 4, 2, 3
topics: fold
twin: B01
answer: type
calculator: no
slip: MV3T2A | folded over 0 | That is the fold over the y axis. How far is −4 from the line at 3?
slip: MV3T2B | only the distance | That is how far the point is from the line. Go equally far on the other side, starting at 3.
```

## Fold over the slanting line

The line $y = x$ goes through (0, 0), (1, 1), (2, 2) and so on. What does a fold over it do?

```widget W03 fold
points: A 2 6, B -4 3, C -1 7
line: diagonal
at: 0
move: off
```

A (2, 6) lands on (6, 2), and B (−4, 3) lands on (3, −4). The two numbers change places. Why? Look at (2, 6), (2, 2), (6, 2) and (6, 6). They are the corners of a square, and each side is 4 long. Two of them, (2, 2) and (6, 6), lie on the fold line. So the line is the square's diagonal. If you fold a square over its diagonal, the other two corners land on each other. Every point that isn't on the line has such a square, and the points on the line stay where they are.

Did the lengths stay here too? From A to B it was 6 across and 3 down:

```keys C01 entry=alg
√x 6 × 6 + 3 × 3 ENTER
```

```keys C01 entry=rpn
6 ENTER 6 × 3 ENTER 3 × + √x
```

The screen shows <disp v="C01" e="alg">6.7082</disp><disp v="C01" e="rpn">≈6.7082</disp>. From (6, 2) to (3, −4) it is 3 across and 6 down. That gives the same sum, and so the same length. It's so for every side, because the steps across and the steps up only change places.

```item MV3T3
prompt: The point $(7, −2)$ is folded over the line $y = x$. What is the first number of its new place?
operands: 7, 2
topics: fold-swap
twin: C01
answer: type
calculator: no
working: none
slip: MV3T3A | the minus sign lost | The two numbers change places, and each keeps its sign.
slip: MV3T3B | folded over the y axis | That fold only changes a sign. Here the two numbers change places.
```

## The shortest way

Now to the bucket. Let one step be 100 metres. The shore is the x axis, the lighthouse is A (0, 3), and the village is B (12, 6). Move the place at the shore and watch the way.

```widget W04 shore
a: 3
across: 12
b: 6
at: 8
folded: no
move: on
```

You could try every place. But a fold is quicker. Fold B over the shore, and it lands on (12, −6).

```widget W05 shore
a: 3
across: 12
b: 6
at: 4
folded: yes
move: on
```

A place at the shore lies on the fold line, so it stays where it is, and a fold keeps the lengths. So it's as far from there to the folded B as to B itself. And every way from A to the shore and on to B is as long as the way from A to the same place and on to the folded B. The shortest of those is the straight one. It goes 12 across and 9 down:

```keys D01 entry=alg
√x 12 × 12 + 9 × 9 ENTER
```

```keys D01 entry=rpn
12 ENTER 12 × 9 ENTER 9 × + √x
```

The screen shows <disp v="D01">15.0000</disp>, so 1500 metres. And where does it cross the shore? A is 3 above it, and the whole way goes 9 down. So a third of the way is done there, and a third of 12 is 4. You fill the bucket at (4, 0), that is 400 metres along the shore.

At this place the way comes to the shore and leaves it at equal angles. For the straight way crosses the shore, and the two angles opposite each other are equal. The fold brings one of them up to the village's side, and a fold keeps the angles. A ball that bounces off a wall without spinning, and light on a mirror, leave at the same angle too. The fold helps here because both places lie on the same side of the shore. If they lay on two sides, you'd just walk straight.

```item MV3T4
prompt: The shore is the x axis. How long is the shortest way from $(0, 2)$ to the shore and on to $(24, 5)$?
operands: 0, 2, 24, 5
topics: shortest-way
twin: D01
answer: type
calculator: no
slip: MV3T4A | across and down added | You can go slantwise. The straight way is the hypotenuse.
slip: MV3T4B | the root forgotten | That is the area of the square on the way. Which number times itself is that?
```

## Exercises

1. A triangle has the corners A (1, 1), B (4, 2) and C (2, 5). Fold it over the x axis. Where do the corners land? Can you slide the new triangle back onto the old one?
2. A point has the first number $x$, and it's folded over the upright line at 3. Write its new first number with $x$.
3. The shore is the x axis. A stands at (0, 9), and B at (16, 3). How long is the shortest way from A to the shore and on to B, and where does it touch the shore?

## Answers

1. The corners land on (1, −1), (4, −2) and (2, −5). You can't slide it back. If you go from A to B and on to C in the old triangle, you turn to the left. In the new one you turn to the right. A slide never changes that. You must turn the paper over once more.

2. From $x$ to the line it is $3 − x$. Go the same steps on from 3, and you are at $3 + 3 − x$, so at $6 − x$. Try it with −2: $6 + 2 = 8$. It is right for points on the other side of the line too.

3. Folded over, B lands on (16, −3). So the straight way goes 16 across and 12 down:

   ```keys E01 entry=alg
   √x 16 × 16 + 12 × 12 ENTER
   ```

   ```keys E01 entry=rpn
   16 ENTER 16 × 12 ENTER 12 × + √x
   ```

   The screen shows <disp v="E01">20.0000</disp>. At the shore 9 of the 12 steps down are done, three quarters. Three quarters of 16 is 12, so it touches the shore at (12, 0).

## Mixed review

```item MV3M1
prompt: What is the slope of the line through $(1, 9)$ and $(5, 3)$?
operands: 1, 9, 5, 3
topics: slope-down
answer: type
calculator: no
slip: MV3M1A | the sign wrong | Go from left to right. Does the line go up or down?
slip: MV3M1B | only the steps down | That is how far it goes down from one point to the other. How far is it across?
```

```item MV3M2
prompt: A cone has a radius of 9 centimetres and a height of 4. Its volume is how many times π cubic centimetres?
operands: 9, 4
topics: cone-volume
answer: type
calculator: no
slip: MV3M2A | the whole cylinder | A cone is a third of the cylinder round it.
slip: MV3M2B | half of the cylinder | A flat triangle is half of its rectangle. But a cone is a third of its cylinder.
```

```item MV3M3
prompt: The two equal sides of a triangle meet at an angle of 34 degrees. How many degrees is each of the other two angles?
operands: 34
topics: isosceles-angles
answer: type
calculator: no
slip: MV3M3A | both together | That is the other two together. They are equal.
```

```item MV3M4
prompt: Solve $7x + 4 = 3x + 48$.
topics: letter-and-numbers
answer: type
calculator: no
slip: MV3M4A | the 4 added on the right | Take 4 away on both sides. Then $4x = 44$.
```
