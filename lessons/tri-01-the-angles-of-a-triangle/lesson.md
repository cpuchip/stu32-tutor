---
id: tri-01
title: The angles of a triangle
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation angle degrees protractor angle-kinds straight-line-angles alternate-angles co-interior undoing like-terms letter-and-numbers percent-of
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# The angles of a triangle

<voice v="story">Gullhaven's lighthouse stands on a rock out in the bay. For her map, Corwen needs the angle there, between the line to the end of the harbour wall and the line to the church tower. The sea is too rough to land there.</voice><voice v="plain">A lighthouse stands on a rock out in a bay. A map needs the angle there, between the line to the end of the harbour wall and the line to the church tower, and nobody can land on the rock to measure it.</voice>
At the end of the wall, the angle between the lines to the tower and to the lighthouse is 62°. At the tower, the angle between the lines to the wall and to the lighthouse is 71°. Do those two give the third?

## From before

```item GT1F1
prompt: Two angles lie together on a straight line. One is 96°. What is the other, in degrees?
topics: straight-line-angles
answer: type
calculator: no
slip: GT1F1A | a full turn, not a straight line | A straight line is half a turn, 180°, not 360°.
```

```item GT1F2
prompt: A line crosses two parallel lines. One of the angles between the parallel lines is 53°. What is the angle alternate to it, in degrees?
topics: alternate-angles
answer: type
calculator: no
working: none
slip: GT1F2A | taken as co-interior | Co-interior angles add to 180°. Alternate angles are equal.
```

## Before you start

You need paper, a pencil, a ruler, a protractor and scissors.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Three corners

Three points that don't lie on one line, joined by three segments, make a triangle. The segments are its sides. Its angles are named by their corners: ∠A, ∠B and ∠C, or here $a$, $b$ and $c$ for short.

```widget W01 triangle
a: 62
b: 71
marks: names
with: nothing
move: off
```

**Draw it.** Draw a big triangle and cut it out. Tear off its three corners, and lay them side by side with their straight edges touching and all three points together. What do the two outer edges make? Try it again with a triangle of quite another shape.

Each time the three corners fit along a straight line. So the three angles seem to add to 180°.

A protractor says nearly the same. A triangle with sides of 6, 7 and 8 centimetres has angles that read 47°, 58° and 76° to the nearest degree:

```keys A01 entry=alg
47 + 58 + 76 ENTER
```

```keys A01 entry=rpn
47 ENTER 58 + 76 +
```

The screen shows <disp v="A01">181.0000</disp>, one degree too many. Nobody measured badly. To one decimal the angles are 46.6°, 57.9° and 75.5°. Each is a little less than its reading, and three small roundings made a whole degree. Measuring can suggest 180°, but it can't settle it. For that you need a reason.

## Why it is always 180°

Draw the line through C that is parallel to the side AB:

```widget W02 triangle
a: 62
b: 71
marks: names
with: parallel
move: off
```

- The side AC crosses both parallel lines. So the angle marked $a$ at C is alternate to the angle at A, and equal to it ([Parallel lines and a line across them](lesson:parallel-01)).
- The side BC crosses them too. The angle marked $b$ at C is alternate to the angle at B, and equal to it.
- Now $a$, $c$ and $b$ lie side by side at C, along a straight line. So $a + b + c = 180°$.

Nothing here depended on this one triangle. You can draw such a line at a corner of any triangle, even one with an angle of more than 90°. So the three angles of every triangle add to 180°. Euclid's reason is close to this one (his Book I, proposition 32). He carries one side on past a corner and draws the parallel line there.

## The third angle

So two angles give you the third. Put the harbour wall at A, the church tower at B and the lighthouse at C. The angle at the lighthouse is $180 − 62 − 71$:

```keys B01 entry=alg
180 − 62 − 71 ENTER
```

```keys B01 entry=rpn
180 ENTER 62 − 71 −
```

The screen shows <disp v="B01">47.0000</disp>. <voice v="story">Corwen writes 47° on her map, beside a rock she has never stood on.</voice><voice v="plain">The angle at the lighthouse is 47°, and nobody had to land there.</voice>

```item GT1T1
prompt: Two angles of a triangle are 48° and 77°. What is the third, in degrees?
twin: B01
topics: triangle-sum
answer: type
calculator: no
slip: GT1T1A | taken from a full turn | The three angles of a triangle add to 180°, not 360°.
slip: GT1T1B | added the two, and stopped | That is the two angles together. Take them from 180°.
```

Here you can move the lighthouse, C. The figure works out the angle there just as you did, as what the other two leave of 180°. Make one angle larger, and see what the other two lose together.

```widget W03 triangle
a: 62
b: 71
marks: numbers
with: nothing
move: on
shows: a | 62°
shows: b | 71°
shows: c | 47°
```

## The angle outside

Carry the side AC on past C. The angle between the longer line and the side CB lies outside the triangle. It is called an exterior angle:

```widget W04 triangle
a: 62
b: 71
marks: names
with: outside
move: off
```

It lies beside $c$ on a straight line, so it is $180° − c$. And $a + b$ is what $c$ leaves of 180° as well. So the exterior angle is equal to $a + b$, the two angles far from it, added together. At the lighthouse:

```keys C01 entry=alg
62 + 71 ENTER
```

```keys C01 entry=rpn
62 ENTER 71 +
```

The screen shows <disp v="C01">133.0000</disp>. The other way round, $180 − 47$ is 133 too.

```why
ask: Why is an exterior angle always larger than each of the two angles far from it?
because: It is both of them added together, so it is more than either one alone.
```

```item GT1T2
prompt: A triangle has 38° at A, 94° at B and 48° at C. The side AC is carried on past C. What is the exterior angle there, in degrees?
twin: C01
topics: exterior-angle
answer: type
calculator: no
slip: GT1T2A | the angle inside | That is the triangle's own angle at C. The exterior angle lies beside it.
slip: GT1T2B | the angle beside it added in | The 48° lies beside the exterior angle, not far from it. Which two angles are far from it?
slip: GT1T2C | the angle beside it added in | The 48° lies beside the exterior angle, not far from it. Which two angles are far from it?
```

## Angles with a letter

In one triangle the second angle is twice the first, and the third is three times the first. Call the first $x$:

$x + 2x + 3x = 180$

Put the like terms together: $6x = 180$, so $x = 30$. The angles are 30°, 60° and 90°. Check that they add up:

```keys D01 entry=alg
30 + 60 + 90 ENTER
```

```keys D01 entry=rpn
30 ENTER 60 + 90 +
```

The screen shows <disp v="D01">180.0000</disp>.

```item GT1T3
prompt: The angles of a triangle are $x$, $3x$ and $5x$ degrees. What is $x$?
operands: 3, 5
twin: D01
topics: triangle-equation
answer: type
calculator: no
slip: GT1T3A | the single $x$ left out | $x$ is $1x$, so $x + 3x + 5x$ is $9x$.
slip: GT1T3B | a full turn used | The three angles add to 180, not 360.
```

## Three kinds of triangle

A triangle takes its name from its largest angle:

- acute, if all three angles are less than 90°;
- right, if one angle is 90°;
- obtuse, if one angle is more than 90°.

A triangle can have only one angle that is right or obtuse. Two right angles would already add to 180° and leave nothing for the third. Two obtuse angles would be more than 180° without it.

In a right triangle, the right angle takes half of the 180°. So the other two add to 90°. If one of them is 34°, the other is $90 − 34$:

```keys F01 entry=alg
90 − 34 ENTER
```

```keys F01 entry=rpn
90 ENTER 34 −
```

The screen shows <disp v="F01">56.0000</disp>.

```why
ask: Why can't a right triangle have an obtuse angle as well?
because: Its other two angles share the 90° that the right angle leaves. So each of them is less than 90°.
```

```item GT1T4
prompt: A triangle has a right angle and an angle of 52°. What is its third angle, in degrees?
twin: F01
topics: triangle-kinds
answer: type
calculator: no
slip: GT1T4A | the right angle left out | Take the right angle away too: $180 − 90 − 52$.
```

## Exercises

Make a quick sketch, work it out by hand, and then check.

1. Two angles of a triangle are 55° and 80°. What is the third?
2. One side of a triangle is carried on past a corner. The two far angles are 29° and 110°. What is the exterior angle?
3. The angles of a triangle are $x$, $x$ and $4x$ degrees. What are they?
4. Two angles of a triangle are 25° and 40°. Is it acute, right or obtuse?

## Answers

1. $180 − 55 − 80 = 45°$.

   ```keys E01 entry=alg
   180 − 55 − 80 ENTER
   ```

   ```keys E01 entry=rpn
   180 ENTER 55 − 80 −
   ```

   The screen shows <disp v="E01">45.0000</disp>.

2. The two far angles together: $29 + 110 = 139°$.

   ```keys E02 entry=alg
   29 + 110 ENTER
   ```

   ```keys E02 entry=rpn
   29 ENTER 110 +
   ```

   The screen shows <disp v="E02">139.0000</disp>.

3. $x + x + 4x$ is $6x$, and $180 ÷ 6 = 30$. So the angles are 30°, 30° and $4 × 30 = 120°$. To check, add them:

   ```keys E03 entry=alg
   30 + 30 + 120 ENTER
   ```

   ```keys E03 entry=rpn
   30 ENTER 30 + 120 +
   ```

   The screen shows <disp v="E03">180.0000</disp>.

4. The third angle is $180 − 25 − 40$:

   ```keys E04 entry=alg
   180 − 25 − 40 ENTER
   ```

   ```keys E04 entry=rpn
   180 ENTER 25 − 40 −
   ```

   The screen shows <disp v="E04">115.0000</disp>. That is more than 90°, so the triangle is obtuse.

## Mixed review

```item GT1M1
prompt: The angles of a triangle are $x$, $x$ and $x + 30$ degrees. What is $x$?
topics: triangle-equation
answer: type
calculator: no
slip: GT1M1A | the 30 left out | Take the 30 from both sides first: $3x = 150$.
slip: GT1M1B | the 30 added | The 30 is added on the left, so take 30 from both sides: $3x = 150$.
```

```item GT1M2
prompt: A line crosses two parallel lines. One co-interior angle is 109°. What is the other, in degrees?
topics: co-interior
answer: type
calculator: no
slip: GT1M2A | taken as alternate | Alternate angles are equal, but co-interior angles add to 180°.
```

```item GT1M3
prompt: An exterior angle of a triangle is 120°. One of the two angles far from it is 45°. What is the other, in degrees?
topics: exterior-angle
answer: type
calculator: no
slip: GT1M3A | added | The 120° is already the two far angles together. Take the 45° from it.
slip: GT1M3B | the angle inside | That is the angle beside the 120°, at the same corner. The question asks for the other far one.
slip: GT1M3C | taken as an angle inside | The 120° lies outside the triangle. It is the two far angles together.
```

```item GT1M4
prompt: Work out 30% of 180.
topics: percent-of
answer: type
calculator: no
slip: GT1M4A | the point one place out | 30% is 0.3, not 0.03.
```

```item GT1M5
prompt: Two angles of a triangle are 17° and 101°. What is the third, in degrees?
topics: triangle-sum
answer: type
calculator: no
slip: GT1M5A | added the two, and stopped | That is the two angles together. Take them from 180°.
```
