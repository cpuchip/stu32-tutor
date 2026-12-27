---
id: tri-02
title: Three facts fix a triangle
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation angle degrees protractor triangle-sum exterior-angle triangle-equation letter-and-numbers
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
tools: compass
---

# Three facts fix a triangle

<voice v="story">Corwen sits down to draw Gullhaven's bay. On her paper the end of the harbour wall and the church tower are 8 centimetres apart. She knows the angles there too, 62° at the wall and 71° at the tower.</voice><voice v="plain">On a map of a bay, the end of a harbour wall and a church tower are 8 centimetres apart. The angles there are known too, 62° at the wall and 71° at the tower.</voice>
Is there only one place on the paper where the lighthouse can go?

## From before

```item GT2F1
prompt: Two angles of a triangle are 64° and 39°. What is the third, in degrees?
topics: triangle-sum
answer: type
calculator: no
slip: GT2F1A | added the two, and stopped | That is the two angles together. Take them from 180°.
```

```item GT2F2
prompt: The angles of a triangle are $x$, $x$ and $2x$ degrees. What is $x$?
topics: triangle-equation
answer: type
calculator: no
slip: GT2F2A | $2x$ counted as one | $x + x + 2x$ is $4x$.
```

## Before you start

You need paper, a pencil, a ruler, a protractor and a compass, the kind that draws circles.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## The same triangle twice

A triangle has three sides and three angles, six measurements in all. If you want a friend to draw exactly your triangle, how many of the six must you pass on?

First, what does "exactly your triangle" mean? If you can lay one triangle on the other so that they match all the way round, the two are called congruent. You may slide it, turn it, and turn it over like a page. In congruent triangles each side and each angle is equal to its partner.

## Three sides

**Draw it.** Your friend is told: the sides are 8, 6 and 7 centimetres.

1. Draw the side AB, 8 centimetres long.
2. Open the compass to 6 centimetres, put its point on A, and draw a big arc that crosses AB. Let it run far up and far down. Every point on it is 6 centimetres from A.
3. Open it to 7 centimetres, put its point on B, and draw another in the same way. Every point on that one is 7 centimetres from B.
4. The third corner must lie on both arcs. So it is where they cross.

```widget W01 swing
from: arc
base: 8
left: 6
right: 7
shows: meets | 2
```

The arcs cross twice, once above AB and once below. Fold the paper along AB, and one crossing lands on the other. So the two triangles are congruent, and your friend can't go wrong.

## When three sides don't meet

Not every three lengths make a triangle. Try 9, 3 and 4 centimetres:

```widget W02 swing
from: arc
base: 9
left: 3
right: 4
shows: meets | 0
```

The two short sides can't reach each other. Together they are only

```keys A01 entry=alg
3 + 4 ENTER
```

```keys A01 entry=rpn
3 ENTER 4 +
```

The screen shows <disp v="A01">7.0000</disp>, and the third side is 9. With 4 and 5 they would just reach, but only flat along the line, and that isn't a triangle either. So any two sides of a triangle are together longer than the third (Euclid's Book I, proposition 20).

```item GT2T1
prompt: How many triangles have sides of 2, 5 and 8 centimetres?
twin: A01
topics: sides-must-reach
answer: type
calculator: no
working: none
slip: GT2T1A | drawn without a check | Add the two shorter sides, $2 + 5$. Do they reach along the side of 8?
```

This also tells you how long a third side can be. If two sides are 9 and 5 centimetres, the third is shorter than $9 + 5 = 14$. And the 5 together with the third side must be longer than 9. So the third side is longer than

```keys B01 entry=alg
9 − 5 ENTER
```

```keys B01 entry=rpn
9 ENTER 5 −
```

The screen shows <disp v="B01">4.0000</disp>. The third side lies between 4 and 14 centimetres.

```item GT2T2
prompt: Two sides of a triangle are 11 and 6 centimetres. The third side is longer than how many centimetres?
twin: B01
topics: third-side
answer: type
calculator: no
slip: GT2T2A | the other end | The third side is shorter than $11 + 6$. Longer than what? The 6 and the third side together must be longer than 11.
```

## Two sides and the angle between

**Draw it.** Now your friend is told: two sides are 6 and 8 centimetres, and the angle between them is 40°. Draw an angle of 40°. Mark 6 centimetres along one arm and 8 along the other. Then join the two marks.

There is only one line to draw, so again there is only one triangle it can be. If your friend swaps the two arms, it is the same triangle turned over.

## Two angles and a side

This is the map. The side is 8 centimetres long, with 62° at one end and 71° at the other. Draw the side, and at each end draw a ray at its angle, both above the side and leaning towards each other. The two rays meet in one point, and that is the lighthouse. So there is only one place where it can go. (Below the line there is another, and that is the map turned over. The sea is on one side only.)

Two angles and a side are always enough, as long as you say which side it is, because the third angle comes from the other two. Say AB is 10 centimetres, ∠A is 50° and ∠C is 60°. To draw it you need ∠B:

```keys C01 entry=alg
180 − 50 − 60 ENTER
```

```keys C01 entry=rpn
180 ENTER 50 − 60 −
```

The screen shows <disp v="C01">70.0000</disp>. Now you know the angles at both ends of AB, 50° and 70°.

```item GT2T3
prompt: In a triangle, AB is 9 centimetres, ∠A is 40° and ∠C is 85°. How many degrees is ∠B?
twin: C01
topics: angles-and-side
answer: type
calculator: no
slip: GT2T3A | added the two, and stopped | That is ∠A and ∠C together. Take them from 180°.
```

## What this stands on

Three sides, two sides and the angle between them, two angles and a side: each time we drew from the three facts, and there was only one triangle it could be. We take that from the drawing here. Euclid proves all three (his Book I, propositions 8, 4 and 26).

It is worth having. From now on, when two triangles agree in one of these three ways, they are congruent. Then all their other sides and angles agree too, and nobody has to measure them. With two angles and a side, the side must be in the same place in both: between the same two angles, or across from the same one. Angles of 50° and 70° with 10 centimetres between them make one triangle. With the 10 centimetres across from the 50°, they make a larger one.

## Three facts that are not enough

**Three angles.** Draw a triangle with angles of 62°, 71° and 47° on a side of 4 centimetres, and another on a side of 8. All three angles agree, and still one triangle is much larger than the other. Angles fix the shape, but not the size.

**Two sides and an angle that is not between them.** The angle at A is 30°, AB is 8 centimetres and BC is 5. Draw AB, and the ray from A at 30°. The corner C lies on that ray, 5 centimetres from B. So draw an arc of 5 centimetres round B:

```widget W03 swing
from: ray
base: 8
left: 30
right: 5
shows: meets | 2
```

The arc crosses the ray twice, and both crossings are on the same side of AB. One gives a long triangle, the other a short one. No folding lays one on the other. Your friend may draw the wrong one, and have followed every word you said.

Other lengths of BC do other things. With 3 centimetres the arc wouldn't reach the ray at all, and there would be no triangle. With 9, longer than AB, it would cross the ray only once. So with these three facts you have to draw and see.

## Exercises

Sketch it or use the compass, and then check.

1. Can a triangle have sides of 5, 6 and 12 centimetres?
2. Two sides of a triangle are 13 and 4 centimetres. Between which two lengths does the third side lie?
3. In a triangle, AB is 7 centimetres, ∠B is 25° and ∠C is 95°. Which angle do you draw at A?
4. Two triangles both have angles of 40°, 60° and 80°. Must they be congruent?

## Answers

1. The two shorter sides together:

   ```keys E01 entry=alg
   5 + 6 ENTER
   ```

   ```keys E01 entry=rpn
   5 ENTER 6 +
   ```

   The screen shows <disp v="E01">11.0000</disp>. That is less than 12, so there is no such triangle.

2. It is longer than $13 − 4$ and shorter than $13 + 4$:

   ```keys E02 entry=alg
   13 − 4 ENTER
   ```

   ```keys E02 entry=rpn
   13 ENTER 4 −
   ```

   The screen shows <disp v="E02">9.0000</disp>.

   ```keys E02B entry=alg
   13 + 4 ENTER
   ```

   ```keys E02B entry=rpn
   13 ENTER 4 +
   ```

   The screen shows <disp v="E02B">17.0000</disp>. The third side lies between 9 and 17 centimetres.

3. $180 − 25 − 95 = 60°$.

   ```keys E03 entry=alg
   180 − 25 − 95 ENTER
   ```

   ```keys E03 entry=rpn
   180 ENTER 25 − 95 −
   ```

   The screen shows <disp v="E03">60.0000</disp>.

4. No. They have the same shape, but one may be larger than the other.

## Mixed review

```item GT2M1
prompt: How many triangles have sides of 6, 8 and 13 centimetres? (One that is only turned over counts as the same.)
topics: sides-must-reach three-sides
answer: type
calculator: no
working: none
slip: GT2M1A | taken not to reach | Add the two shorter sides, $6 + 8$. Do they reach along the side of 13?
slip: GT2M1B | the one below counted too | The arcs cross twice, but the two triangles are mirror images. Fold along the side, and one lands on the other.
```

```item GT2M2
prompt: A triangle has 52° at A, 69° at B and 59° at C. The side AC is carried on past C. What is the exterior angle there, in degrees?
topics: exterior-angle
answer: type
calculator: no
slip: GT2M2A | the angle inside | That is the triangle's own angle at C. The exterior angle lies beside it.
slip: GT2M2B | the angle beside it added in | The 59° lies beside the exterior angle, not far from it. Which two angles are far from it?
slip: GT2M2C | the angle beside it added in | The 59° lies beside the exterior angle, not far from it. Which two angles are far from it?
```

```item GT2M3
prompt: Two sides of a triangle are 10 and 7 centimetres. The third side is shorter than how many centimetres?
topics: third-side
answer: type
calculator: no
slip: GT2M3A | the other end | The third side is longer than $10 − 7$. The question asks for the other end: it is shorter than 10 and 7 together.
```

```item GT2M4
prompt: Draw this one. The angle at A is 30°, AB is 10 centimetres and BC is 4. How many different triangles fit?
topics: not-enough
answer: type
calculator: no
working: none
slip: GT2M4A | the lesson's two | In the lesson BC was longer and AB was shorter. Draw the arc of 4 centimetres round B. Does it reach the ray from A?
slip: GT2M4B | taken to be enough | The angle isn't between the two sides, so draw it. Does the arc of 4 centimetres round B reach the ray from A?
```

```item GT2M5
prompt: Solve $4x + 3 = 2x + 15$.
topics: letter-and-numbers
answer: type
calculator: no
slip: GT2M5A | the $2x$ added | Take $2x$ from both sides. $4x − 2x$ is $2x$, not $6x$.
```
