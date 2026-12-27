---
id: area-03
title: Cut it up
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation parallel corresponding-angles co-interior straight-line-angles base-angles isosceles-angles short-side letter-and-numbers area-squares area-part-squares area-pieces area-units parallelogram parallelogram-area triangle-area height-from-area
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Cut it up

<voice v="story">The sail on Corwen's boat has four edges. The top edge and the bottom edge are parallel, 4 metres and 10 metres long, and the sail is 6 metres high.</voice><voice v="plain">A sail has four edges. The top edge and the bottom edge are parallel, 4 metres and 10 metres long, and the sail is 6 metres high.</voice>
How much cloth is in it?

## From before

```item AR3F1
prompt: The base of a triangle is 16 centimetres, and its height is 5. How many square centimetres is its area?
topics: triangle-area
answer: type
calculator: no
slip: AR3F1A | the half forgotten | That is the parallelogram made of two such triangles.
```

```item AR3F2
prompt: The hypotenuse of a right triangle is 29 centimetres long, and one short side is 21. How many centimetres long is the other?
topics: short-side
answer: type
calculator: no
slip: AR3F2A | the sides subtracted | The rule is about the squares of the sides, $841 − 441$, and then asks for the root.
slip: AR3F2B | the root forgotten | That is the area of the square on the missing side. Which number times itself is that?
```

## Before you start

You need squared paper, a pencil, a ruler and scissors.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Two parallel sides

A figure with four sides, two of them parallel, is called a trapezoid. In Britain it is called a trapezium. Here is the sail:

```widget W01 grid
across: metres
xlo: 0
xhi: 16
xstep: 1
up: metres
ylo: 0
yhi: 8
ystep: 1
points: . 0 0, . 10 0, . 6 6, . 2 6
labels: dots
join: on
drag: off
```

**Make it.** Cut out two copies. Turn one of them half round, without flipping it over, and put them together along the same slanted side:

```widget W02 grid
across: metres
xlo: 0
xhi: 16
xstep: 1
up: metres
ylo: 0
yhi: 8
ystep: 1
points: . 0 0, . 14 0, . 16 6, . 2 6
labels: dots
join: on
cuts: 10 0 6 6
drag: off
```

It is a parallelogram again, as with two triangles. The half turn has swapped the ends of the slanted side where they meet. So at each end the 10 of one copy meets the 4 of the other. The two angles there are co-interior angles in the sail, so together they are 180°. That is why the 10 and the 4 make one straight line, without a bend.

Are the two slanted ends parallel as well? At the left end of the base stands an angle of the sail. The copy has the same angle at its top right corner. Below that, at the right end of the base, the angle is what is missing to 180°, because the two are co-interior. So beside it, outside, where the base is carried on, the first angle stands once more. That one and the angle at the left end are corresponding angles, and they are equal. So the ends are parallel.

So the base is $4 + 10 = 14$, and the height is 6. The sail is half of that parallelogram:

```keys A01 entry=alg
() 4 + 10 ▶ × 6 ÷ 2 ENTER
```

```keys A01 entry=rpn
4 ENTER 10 + 6 × 2 ÷
```

The screen shows <disp v="A01">42.0000</disp>. The sail has 42 square metres of cloth. For every trapezoid: add the parallel sides, multiply by the height, and take half.

```item AR3T1
prompt: The parallel sides of a trapezoid are 3 and 8 centimetres, and it is 4 centimetres high. How many square centimetres is its area?
operands: 3, 8, 4
twin: A01
topics: trapezoid-area
answer: type
calculator: no
slip: AR3T1A | the half forgotten | That is the parallelogram made of two such trapezoids.
slip: AR3T1B | the parallel sides multiplied | The two parallel sides lie end to end, so add them. Then multiply by the height, and take half.
slip: AR3T1C | the brackets forgotten | Add the two parallel sides first. The height goes with both of them.
```

## A length is missing

A field is a trapezoid of 80 square metres. Its parallel sides are 7 and 13 metres long. How far apart are they? That is the height. Call it $h$. Half of $20 × h$ is 80, so $20 × h$ is twice 80:

```keys B01 entry=alg
2 × 80 ÷ () 7 + 13 ▶ ENTER
```

```keys B01 entry=rpn
2 ENTER 80 × 7 ENTER 13 + ÷
```

The screen shows <disp v="B01">8.0000</disp>. The two sides are 8 metres apart. Check it forwards: 20 times 8 is 160, and half of that is 80.

```item AR3T2
prompt: A trapezoid has an area of 63 square centimetres. Its parallel sides are 5 and 13 centimetres. How many centimetres high is it?
operands: 63, 5, 13
twin: B01
topics: trapezoid-height
answer: type
calculator: no
slip: AR3T2A | the half forgotten | The area is half of 18 times the height. So 18 times the height is twice 63.
```

If you'd like the calculator to find a missing letter in such a formula by itself, see [Solving a formula for any letter](lesson:eq-02).

## A height that nobody gave

A pennant has two sides of 13 centimetres and one of 10. No height is given, but you can find it. Halve the angle between the two equal sides. That line meets the third side at a right angle, in its middle ([Two equal sides](lesson:tri-03)). So it is the height, and it makes a right triangle with a hypotenuse of 13 and a short side of 5:

```keys C01 entry=alg
√x 13 × 13 − 5 × 5 ENTER
```

```keys C01 entry=rpn
13 ENTER 13 × 5 ENTER 5 × − √x
```

The screen shows <disp v="C01">12.0000</disp>. Now you have a base and its height:

```keys C02 entry=alg
10 × 12 ÷ 2 ENTER
```

```keys C02 entry=rpn
10 ENTER 12 × 2 ÷
```

The screen shows <disp v="C02">60.0000</disp>, so 60 square centimetres.

```item AR3T3
prompt: Two sides of a triangle are 10 centimetres long, and the third is 12. How many square centimetres is its area?
operands: 10, 12
twin: C02
topics: height-by-pythagoras
answer: type
calculator: no
slip: AR3T3A | a side for the height | The 10 lies on a slant. Find the height first, from a right triangle with 10 and half of 12.
slip: AR3T3B | the half forgotten | The height is right. A triangle is half of its base times its height.
slip: AR3T3C | only one half of the triangle | That is the right triangle on one side of the height. There are two of them.
```

## Every figure with straight sides

This is the end wall of a boathouse, 8 metres wide. The walls are 5 metres high, and the roof goes up 4 metres more:

```widget W03 grid
across: metres
xlo: 0
xhi: 10
xstep: 1
up: metres
ylo: 0
yhi: 10
ystep: 1
points: . 0 0, . 8 0, . 8 5, . 4 9, . 0 5
labels: dots
join: on
cuts: 0 5 8 5
drag: off
```

Cut it into a rectangle and a triangle, and add their areas:

```keys D01 entry=alg
8 × 5 + 8 × 4 ÷ 2 ENTER
```

```keys D01 entry=rpn
8 ENTER 5 × 8 ENTER 4 × 2 ÷ +
```

The screen shows <disp v="D01">56.0000</disp>. The wall has 56 square metres.

```item AR3T4
prompt: The end wall of a barn is 6 metres wide. The walls are 4 metres high, and the roof goes up 3 metres more in the middle. How many square metres is the end wall?
operands: 6, 4, 3
twin: D01
topics: cut-into-triangles
answer: type
calculator: no
slip: AR3T4A | the roof taken as a rectangle | The part under the roof is a triangle. It is half of 6 times 3.
slip: AR3T4B | the roof left out | That is the rectangle below. The triangle under the roof comes on top.
```

In the same way you can cut every figure with straight sides into triangles. Here is one with five sides, and it takes three:

```widget W04 grid
across: metres
xlo: 0
xhi: 10
xstep: 1
up: metres
ylo: 0
yhi: 10
ystep: 1
points: . 0 0, . 8 0, . 10 5, . 5 9, . 0 6
labels: dots
join: on
cuts: 0 0 10 5, 0 0 5 9
drag: off
```

One picture is no proof. But it can be proved that it always works, also for figures with dents. So you can find the area of any field with straight edges: in triangles, one after another.

## Exercises

Make a quick sketch, work it out, and then check.

1. A trapezoid has parallel sides of 2.4 and 3.6 metres, and it is 5 metres high. What is its area?
2. A trapezoid has an area of 44 square centimetres. It is 8 centimetres high, and one of its parallel sides is 3 centimetres long. How long is the other?
3. All three sides of a triangle are 10 centimetres long. What is its area?

## Answers

1. The parallel sides make 6 metres together:

   ```keys E01 entry=alg
   () 2.4 + 3.6 ▶ × 5 ÷ 2 ENTER
   ```

   ```keys E01 entry=rpn
   2.4 ENTER 3.6 + 5 × 2 ÷
   ```

   The screen shows <disp v="E01">15.0000</disp>, so 15 square metres.

2. Twice 44 is 8 times both sides together. So divide by 8, and take the 3 away:

   ```keys E02 entry=alg
   2 × 44 ÷ 8 − 3 ENTER
   ```

   ```keys E02 entry=rpn
   2 ENTER 44 × 8 ÷ 3 −
   ```

   The screen shows <disp v="E02">8.0000</disp>. The other side is 8 centimetres long.

3. The height stands on the middle of a side, so it makes a right triangle with 10 and 5. Half of the base is 5, and 5 times the height is the area:

   ```keys E03 entry=alg
   5 × √x 10 × 10 − 5 × 5 ENTER
   ```

   ```keys E03 entry=rpn
   10 ENTER 10 × 5 ENTER 5 × − √x 5 ×
   ```

   The screen shows <disp v="E03" e="alg">43.3013</disp><disp v="E03" e="rpn">≈43.3013</disp>, so about 43.3 square centimetres.

## Mixed review

```item AR3M1
prompt: The top angle of an isosceles triangle is 88°. How many degrees is each base angle?
topics: isosceles-angles
answer: type
calculator: no
slip: AR3M1A | not halved | That is both base angles together. Each is half of it.
```

```item AR3M2
prompt: Two sides of a parallelogram are 7 centimetres long, and the other two are 11. The height on a side of 11 is 5 centimetres. How many square centimetres is the area?
operands: 7, 11, 5
topics: parallelogram-area
answer: type
calculator: no
slip: AR3M2A | the slanted side for the height | The 7 lies on a slant. The height is measured at a right angle to the base.
slip: AR3M2B | halved | A triangle is half of base times height. A parallelogram is all of it.
```

```item AR3M3
prompt: How many square metres are 90,000 square centimetres?
topics: area-units
answer: type
calculator: no
slip: AR3M3A | 100 for one square metre | One square metre holds 100 rows of 100 square centimetres.
```

```item AR3M4
prompt: Solve $5x + 4 = 3x + 26$.
topics: letter-and-numbers
answer: type
calculator: no
slip: AR3M4A | the 4 added to the right | Take 4 away from both sides. Then $2x = 22$.
```

## Checkpoint

Questions on the whole unit.

```item CPG4A
prompt: A rectangle is 2.5 metres long and 1.8 metres wide. How many square metres is its area?
topics: area-part-squares
answer: type
calculator: no
slip: CPG4A1 | the perimeter | That is the way round the edge. The area is the length times the width.
```

```item CPG4B
prompt: How many square centimetres are 3 square metres?
topics: area-units
answer: type
calculator: no
slip: CPG4B1 | 100 for one square metre | One square metre holds 100 rows of 100 square centimetres.
```

```item CPG4C
prompt: A card is 11 centimetres long and 8 wide. A piece of 4 by 3 centimetres is cut out of one corner. How many square centimetres are left?
operands: 11, 8, 4, 3
topics: area-pieces
answer: type
calculator: no
slip: CPG4C1 | the corner added | The corner is cut out, so the card gets smaller. Take its area away.
slip: CPG4C2 | the corner not taken away | That is the whole card. The piece of 4 by 3 is gone.
slip: CPG4C3 | a whole strip cut off each side | You took 4 from the length and 3 from the width. That cuts off two strips. Only the corner is gone.
```

```item CPG4D
prompt: Two sides of a parallelogram are 9 centimetres long, and the other two are 14. The height on a side of 14 is 8 centimetres. How many square centimetres is the area?
operands: 9, 14, 8
topics: parallelogram-area
answer: type
calculator: no
slip: CPG4D1 | the slanted side for the height | The 9 lies on a slant. The height is measured at a right angle to the base.
slip: CPG4D2 | halved | A triangle is half of base times height. A parallelogram is all of it.
```

```item CPG4E
prompt: The short sides of a right triangle are 12 and 16 centimetres, and its hypotenuse is 20. How many centimetres long is the height on the hypotenuse?
operands: 12, 16, 20
topics: height-from-area
answer: type
calculator: no
slip: CPG4E1 | the half forgotten once | The area is half of $12 × 16$. Half of 20 times the height is the same number.
slip: CPG4E2 | the area itself | That is the area. Which height, times 20 and halved, gives it?
```

```item CPG4F
prompt: The parallel sides of a trapezoid are 5 and 12 centimetres, and it is 8 centimetres high. How many square centimetres is its area?
operands: 5, 12, 8
topics: trapezoid-area
answer: type
calculator: no
slip: CPG4F1 | the half forgotten | That is the parallelogram made of two such trapezoids.
slip: CPG4F2 | the parallel sides multiplied | The two parallel sides lie end to end, so add them. Then multiply by the height, and take half.
slip: CPG4F3 | the brackets forgotten | Add the two parallel sides first. The height goes with both of them.
```

```item CPG4G
prompt: Two sides of a triangle are 17 centimetres long, and the third is 16. How many square centimetres is its area?
operands: 17, 16
topics: height-by-pythagoras
answer: type
calculator: no
slip: CPG4G1 | a side for the height | The 17 lies on a slant. Find the height first, from a right triangle with 17 and half of 16.
slip: CPG4G2 | the half forgotten | The height is right. A triangle is half of its base times its height.
slip: CPG4G3 | only one half of the triangle | That is the right triangle on one side of the height. There are two of them.
```
