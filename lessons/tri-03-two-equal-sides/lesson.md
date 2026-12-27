---
id: tri-03
title: Two equal sides
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation degrees straight-line-angles triangle-sum exterior-angle triangle-equation congruent three-sides side-angle-side angles-and-side third-side not-enough percent-of
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Two equal sides

<voice v="story">A mast stands on Gullhaven's quay, held by two ropes. They are equally long, and run from its top to the ground, one to the left and one to the right. Corwen can see that they make an angle of 40° at the top.</voice><voice v="plain">A mast is held by two ropes. They are equally long, and run from its top to the ground, one to the left and one to the right. At the top they make an angle of 40°.</voice>
What angle does each rope make with the ground?

## From before

```item GT3F1
prompt: Two angles of a triangle are 28° and 83°. What is the third, in degrees?
topics: triangle-sum
answer: type
calculator: no
slip: GT3F1A | added the two, and stopped | That is the two angles together. Take them from 180°.
```

```item GT3F2
prompt: Two angles lie together on a straight line, and they are equal. How many degrees is each?
topics: straight-line-angles
answer: type
calculator: no
slip: GT3F2A | the two together | That is both of them. Each is half of it.
```

## Before you start

You need paper, a pencil, scissors, a ruler, a protractor and a compass.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Fold and cut

A triangle with two equal sides is called isosceles. The two equal sides meet at the top angle. The third side is the base, and the angles at its two ends are the base angles.

**Make one.** Fold a sheet of paper in half, so that the two halves of its top edge lie exactly on each other. Cut one straight, slanted line from the fold to the top edge, and open out the corner you cut off. You have a triangle. Two of its sides were cut together, so they are equal.

```widget W01 triangle
a: 70
b: 70
marks: names
with: nothing
move: off
```

The small strokes mark the equal sides. Fold your triangle again, and look at the two base angles. One lies exactly on the other. Is that so in every isosceles triangle?

## Why the base angles are equal

Draw the line that cuts the top angle into two equal halves. It meets the base at M:

```widget W02 triangle
a: 70
b: 70
marks: names
with: halved
move: off
```

Now there are two triangles, one on each side of the line. Compare them:

- AC and BC are equal. That is how we started.
- The angles at C are equal, because the line halves the top angle.
- The side CM belongs to both.

Two sides and the angle between them agree. So the two triangles are congruent ([Three facts fix a triangle](lesson:tri-02)), and all their other parts agree too. The angle at A is equal to the angle at B.

The two angles at M are equal as well. They lie on a straight line, so each is 90°. So if the mast halves the angle between its two ropes, and the ground is level, it leans neither to the left nor to the right.

## From the top angle to the base

The top angle is 40°. What is left of 180° belongs to the two base angles together:

```keys A01 entry=alg
180 − 40 ENTER
```

```keys A01 entry=rpn
180 ENTER 40 −
```

The screen shows <disp v="A01">140.0000</disp>. They share it equally, so halve it:

```keys A02 entry=alg after=A01
÷ 2 ENTER
```

```keys A02 entry=rpn after=A01
2 ÷
```

The screen shows <disp v="A02">70.0000</disp>. Each rope makes an angle of 70° with the ground.

```item GT3T1
prompt: The top angle of an isosceles triangle is 56°. How many degrees is each base angle?
twin: A02
topics: isosceles-angles
answer: type
calculator: no
slip: GT3T1A | not halved | That is both base angles together. Each is half of it.
slip: GT3T1B | only the 56 halved | Take 56 from 180 first, and then halve what is left.
```

Subtract first, and then halve. <entry e="alg">Typed as one line without ENTER in the middle, only the 40 is halved, because a line divides before it subtracts:</entry><entry e="rpn">Press ENTER after the 40 and leave the − until the end, and only the 40 is halved:</entry>

```keys A03 entry=alg
180 − 40 ÷ 2 ENTER
```

```keys A03 entry=rpn
180 ENTER 40 ENTER 2 ÷ −
```

The screen shows <disp v="A03">160.0000</disp>. No triangle has two angles as large as that.

## From the base to the top angle

If one base angle is 52°, the other is 52° too. Take both from 180°:

```keys B01 entry=alg
180 − 52 − 52 ENTER
```

```keys B01 entry=rpn
180 ENTER 52 − 52 −
```

The screen shows <disp v="B01">76.0000</disp>. The top angle is 76°.

```item GT3T2
prompt: Each base angle of an isosceles triangle is 47°. How many degrees is the top angle?
twin: B01
topics: isosceles-angles
answer: type
calculator: no
slip: GT3T2A | one base angle taken away | There are two base angles, and both are 47°. Take both from 180°.
```

## The way back

Equal sides give equal angles. Does it work the other way round? Say the angles at A and B are equal. Draw the line that halves the angle at C once more:

- The angles at A and B are equal. That is how we started this time.
- The angles at C are equal, because the line halves the angle there.
- The side CM belongs to both triangles, and in both it lies across from the angle at the base.

Two angles and a side in the same place agree, so the two triangles are congruent. Then AC and BC are equal. So if two angles of a triangle are equal, the sides opposite them are equal too.

With that you can measure a distance over water. A boat lies at anchor off a straight quay. Start where it is straight out, so that the line to the boat makes a right angle with the quay. Walk along the quay until the line to the boat makes 45° with it. The third angle, at the boat, is

```keys C01 entry=alg
180 − 90 − 45 ENTER
```

```keys C01 entry=rpn
180 ENTER 90 − 45 −
```

The screen shows <disp v="C01">45.0000</disp>. Two angles are 45°, so the two sides opposite them are equal. One is the way you walked. The other is the distance from your starting point to the boat. In this figure you started at C and stopped at B, and the boat lies at A. The quay is the slanted side from C to B:

```widget W03 triangle
a: 45
b: 45
marks: numbers
with: nothing
move: off
shows: a | 45°
shows: b | 45°
shows: c | 90°
```

```item GT3T3
prompt: A buoy lies straight out from where you stand on a straight quay. You walk 20 metres along the quay, and the line to the buoy makes about 60° with it. You walk 15 metres more, and now it makes 45°. How many metres was the buoy from your starting point?
operands: 20, 60, 15, 45
twin: C01
topics: equal-angles-equal-sides
answer: type
calculator: no
slip: GT3T3A | the first walk only | At 60° the triangle doesn't have two equal angles yet. Where is the angle 45°?
slip: GT3T3B | the second walk only | Count the way from your starting point, not from the first stop.
```

## Three equal sides

A triangle with three equal sides is called equilateral. Draw one on a base of 6 centimetres: open the compass to 6, and draw an arc round each end. This is the very first drawing in Euclid's book.

```widget W04 swing
from: arc
base: 6
left: 6
right: 6
shows: meets | 2
```

Any two of its sides are equal, so any two of its angles are equal. All three are the same, and they share 180°:

```keys D01 entry=alg
180 ÷ 3 ENTER
```

```keys D01 entry=rpn
180 ENTER 3 ÷
```

The screen shows <disp v="D01">60.0000</disp>. Every equilateral triangle has three angles of 60°, whatever its size. You can now draw an angle of 60° without a protractor.

```item GT3T4
prompt: One side of an equilateral triangle is carried on past a corner. What is the exterior angle, in degrees?
twin: D01
topics: equilateral exterior-angle
answer: type
calculator: no
slip: GT3T4A | the angle inside | That is the triangle's own angle. The exterior angle lies beside it on a straight line.
```

## Base angles with a letter

In one isosceles triangle each base angle is twice the top angle. Call the top angle $x$. There are two base angles, and each is $2x$:

$x + 2x + 2x = 180$

Together that is $5x = 180$:

```keys F01 entry=alg
180 ÷ 5 ENTER
```

```keys F01 entry=rpn
180 ENTER 5 ÷
```

The screen shows <disp v="F01">36.0000</disp>. The angles are 36°, 72° and 72°.

```item GT3T5
prompt: In an isosceles triangle each base angle is 7 times the top angle. How many degrees is the top angle?
operands: 7
twin: F01
topics: isosceles-equation
answer: type
calculator: no
slip: GT3T5A | one base angle counted | There are two base angles, so it is $x + 7x + 7x$.
```

## Exercises

Make a quick sketch, work it out by hand, and then check.

1. The top angle of an isosceles triangle is 110°. How big is each base angle?
2. Each base angle of an isosceles triangle is 38°. How big is the top angle?
3. An isosceles triangle has an angle of 100°. What are the other two?
4. An isosceles triangle has an angle of 50°. What can the other two be? There are two answers.

## Answers

1. First $180 − 110 = 70$. Then halve it:

   ```keys E01 entry=alg
   180 − 110 ENTER ÷ 2 ENTER
   ```

   ```keys E01 entry=rpn
   180 ENTER 110 − 2 ÷
   ```

   The screen shows <disp v="E01">35.0000</disp>. Each base angle is 35°.

2. Take both base angles away:

   ```keys E02 entry=alg
   180 − 38 − 38 ENTER
   ```

   ```keys E02 entry=rpn
   180 ENTER 38 − 38 −
   ```

   The screen shows <disp v="E02">104.0000</disp>. The top angle is 104°.

3. It must be the top angle, because two angles of 100° are already more than 180°. The other two share what is left:

   ```keys E03 entry=alg
   180 − 100 ENTER ÷ 2 ENTER
   ```

   ```keys E03 entry=rpn
   180 ENTER 100 − 2 ÷
   ```

   The screen shows <disp v="E03">40.0000</disp>. Both are 40°.

4. If 50° is the top angle, the base angles share $180 − 50 = 130$:

   ```keys E04 entry=alg
   180 − 50 ENTER ÷ 2 ENTER
   ```

   ```keys E04 entry=rpn
   180 ENTER 50 − 2 ÷
   ```

   The screen shows <disp v="E04">65.0000</disp>, so the other two are 65° and 65°. If 50° is a base angle, the other base angle is 50° too, and the top angle is

   ```keys E05 entry=alg
   180 − 50 − 50 ENTER
   ```

   ```keys E05 entry=rpn
   180 ENTER 50 − 50 −
   ```

   The screen shows <disp v="E05">80.0000</disp>. Then the other two are 50° and 80°.

## Mixed review

```item GT3M1
prompt: Two sides of a triangle are 9 and 3 centimetres. The third side is longer than how many centimetres?
topics: third-side
answer: type
calculator: no
slip: GT3M1A | the other end | The third side is shorter than $9 + 3$. Longer than what? The 3 and the third side together must be longer than 9.
```

```item GT3M2
prompt: Each base angle of an isosceles triangle is 57°. How many degrees is the top angle?
topics: isosceles-angles
answer: type
calculator: no
slip: GT3M2A | one base angle taken away | There are two base angles, and both are 57°. Take both from 180°.
```

```item GT3M3
prompt: An exterior angle of a triangle is 134°. One of the two angles far from it is 71°. What is the other, in degrees?
topics: exterior-angle
answer: type
calculator: no
slip: GT3M3A | added | The exterior angle is the two far angles together, so it is larger than each. Take 71 from it.
slip: GT3M3B | the angle beside it | That is the angle beside the exterior angle, not one far from it.
```

```item GT3M4
prompt: Work out 15% of 60.
topics: percent-of
answer: type
calculator: no
slip: GT3M4A | 15% written as 0.015 | 15% is 15 hundredths, 0.15.
```

## Checkpoint

Questions on the whole unit.

```item CPG2A
prompt: Two angles of a triangle are 35° and 84°. What is the third, in degrees?
topics: triangle-sum
answer: type
calculator: no
slip: CPG2A1 | from a full turn | The angles of a triangle add to 180°, not 360°.
slip: CPG2A2 | added the two, and stopped | That is the two angles together. Take them from 180°.
```

```item CPG2B
prompt: A triangle has 48° at A, 65° at B and 67° at C. The side AC is carried on past C. What is the exterior angle there, in degrees?
topics: exterior-angle
answer: type
calculator: no
slip: CPG2B1 | the angle inside | That is the triangle's own angle at C. The exterior angle lies beside it.
slip: CPG2B2 | the angle beside it added in | The 67° lies beside the exterior angle, not far from it. Which two angles are far from it?
slip: CPG2B3 | the angle beside it added in | The 67° lies beside the exterior angle, not far from it. Which two angles are far from it?
```

```item CPG2C
prompt: The angles of a triangle are $x$, $x + 12$ and $x + 15$ degrees. What is $x$?
operands: 12, 15
topics: triangle-equation
answer: type
calculator: no
slip: CPG2C1 | the 12 and 15 left out | The three angles are $3x + 27$ together. Take the 27 from 180 before you divide.
```

```item CPG2D
prompt: Two sides of a triangle are 14 and 6 centimetres. The third side is longer than how many centimetres?
topics: third-side
answer: type
calculator: no
slip: CPG2D1 | the other end | The third side is shorter than $14 + 6$. Longer than what? The 6 and the third side together must be longer than 14.
```

```item CPG2E
prompt: The top angle of an isosceles triangle is 52°. How many degrees is each base angle?
topics: isosceles-angles
answer: type
calculator: no
slip: CPG2E1 | not halved | That is both base angles together. Each is half of it.
slip: CPG2E2 | only the 52 halved | Take 52 from 180 first, and then halve what is left.
```

```item CPG2F
prompt: Two sides of a triangle are equal, and the angle opposite one of them is 65°. How many degrees is the angle between the two equal sides?
topics: isosceles base-angles isosceles-angles
answer: type
calculator: no
slip: CPG2F1 | one base angle taken away | The angle opposite the other equal side is 65° too. Take both from 180°.
```

```item CPG2G
prompt: Draw this one. The angle at A is 30°, AB is 12 centimetres and BC is 13. How many different triangles fit?
topics: not-enough
answer: type
calculator: no
working: none
slip: CPG2G1 | two, as in the lesson | In the lesson BC was shorter than AB. Draw the arc of 13 centimetres round B, and count only where it crosses the ray from A.
slip: CPG2G2 | none | Draw the arc of 13 centimetres round B and follow it all the way. Does it cross the ray from A?
```
