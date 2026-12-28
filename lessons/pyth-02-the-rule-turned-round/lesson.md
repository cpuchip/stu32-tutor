---
id: pyth-02
title: The rule turned round
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation degrees squaring square-root-meaning undoing hypotenuse pythagoras-why long-side congruent three-sides sides-must-reach isosceles-angles exterior-angle
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# The rule turned round

<voice v="story">The window of Gullhaven's sail loft is 6 metres above the quay. Corwen's ladder is 6.25 metres long, and its foot stands 1.75 metres from the wall.</voice><voice v="plain">A window is 6 metres above the ground. A ladder is 6.25 metres long, and its foot stands 1.75 metres from the wall.</voice>
Does the ladder reach the window?

## From before

```item PY2F1
prompt: The short sides of a right triangle are 15 and 20 centimetres. How many centimetres long is the hypotenuse?
topics: long-side
answer: type
calculator: no
slip: PY2F1A | the sides added | The rule adds the squares of the sides, $225 + 400$.
slip: PY2F1B | the root forgotten | That is the area of the square on the hypotenuse. Which number times itself is that?
```

```item PY2F2
prompt: How many triangles have sides of 4, 5 and 10 centimetres?
topics: sides-must-reach
answer: type
calculator: no
working: none
slip: PY2F2A | drawn without a check | Add the two shorter sides, $4 + 5$. Do they reach along the side of 10?
```

## Before you start

You need paper, a pencil, a ruler, a protractor, a compass and about a metre of string.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## A short side

The wall, the ground and the ladder make a right triangle. This time you know the hypotenuse, because the ladder lies opposite the right angle. A short side is missing.

```widget W01 right-squares
a: 5
b: 12
marks: names
```

The rule still says $a^{2} + b^{2} = c^{2}$. The large square is the two small ones together. So take the small square that you know away from the large one, and the other small square is left:

$b^{2} = c^{2} − a^{2}$

For the ladder that is

```keys A01 entry=alg
6.25 × 6.25 − 1.75 × 1.75 ENTER
```

```keys A01 entry=rpn
6.25 ENTER 6.25 × 1.75 ENTER 1.75 × −
```

The screen shows <disp v="A01">36.0000</disp>. The root of 36 is 6, so the ladder reaches 6 metres up the wall. It just reaches the window.

In one go:

```keys A02 entry=alg
√x 6.25 × 6.25 − 1.75 × 1.75 ENTER
```

```keys A02 entry=rpn
6.25 ENTER 6.25 × 1.75 ENTER 1.75 × − √x
```

The screen shows <disp v="A02">6.0000</disp>.

```item PY2T1
prompt: The hypotenuse of a right triangle is 37 centimetres long, and one short side is 12. How many centimetres long is the other?
twin: A02
topics: short-side
answer: type
calculator: no
slip: PY2T1A | the sides subtracted | The rule is about the squares of the sides, $1369 − 144$, and then asks for the root.
slip: PY2T1B | the root forgotten | That is the area of the square on the missing side. Which number times itself is that?
slip: PY2T1C | the squares added | That would be longer than the hypotenuse, and no short side is. Take the square of 12 away from the square of 37.
```

```why
ask: Why is the hypotenuse always the longest side of a right triangle?
because: Its square is the two other squares together. So it is larger than each of them, and its side is longer.
```

## A corner from a rope

**Make it.** Long ago, people are said to have marked out right angles with a knotted rope. Mark 12 equal steps on a string, one after another, and tie the last mark to the beginning, so that it makes a loop. Pull it tight into a triangle with sides of 3, 4 and 5 steps. Or draw one with the compass:

```widget W02 swing
from: arc
base: 5
left: 3
right: 4
shows: meets | 2
```

Measure the angle opposite the 5. It looks like 90°. The numbers fit too: $3^{2} + 4^{2} = 9 + 16 = 25 = 5^{2}$.

But be careful. The rule says: if there is a right angle, then the squares fit. Here we want it the other way round: if the squares fit, is there a right angle? That is a different question, and it needs a reason of its own.

## Why the way back holds

Say a triangle has the sides $a$, $b$ and $c$, and $a^{2} + b^{2} = c^{2}$. Is the angle opposite $c$ a right angle?

- Draw a second triangle beside it. Give it the short sides $a$ and $b$, with a right angle between them.
- By the rule, the square on its hypotenuse is $a^{2} + b^{2}$, and that is $c^{2}$. A length is never negative, so its hypotenuse is $c$.
- Now both triangles have the sides $a$, $b$ and $c$. Three equal sides make them congruent ([Three facts fix a triangle](lesson:tri-02)).
- The second has a right angle opposite $c$. So the first has one too.

That three sides fix a triangle, we took from a drawing, and Euclid proves it. This reason stands on that, and it is Euclid's own (his Book I, proposition 48).

## Is it a right angle?

So three lengths are enough to tell. Only the angle opposite the longest side can be a right angle, because the hypotenuse is the longest side. So the longest side always stands alone. If the squares don't fit there, the triangle has no right angle at all. Take 9, 40 and 41. The two short ones first:

```keys B01 entry=alg
9 × 9 + 40 × 40 ENTER
```

```keys B01 entry=rpn
9 ENTER 9 × 40 ENTER 40 × +
```

The screen shows <disp v="B01">1,681.0000</disp>. And the longest one alone:

```keys B02 entry=alg
41 × 41 ENTER
```

```keys B02 entry=rpn
41 ENTER 41 ×
```

The screen shows <disp v="B02">1,681.0000</disp> again. The squares fit, so the angle opposite the 41 is a right angle. It is the largest angle of the triangle, since the other two make 90° together.

```item PY2T2
prompt: Three triangles have the sides 8, 15, 17 and 11, 7, 8 and 20, 12, 16. How many of them have a right angle?
operands: 8, 15, 17, 11, 7, 8, 20, 12, 16
twin: B02
topics: right-angle-test
answer: type
calculator: no
working: none
slip: PY2T2A | one that looks right | Work out all three. $7^{2} + 8^{2}$ is 113, and $11^{2}$ is 121.
slip: PY2T2B | one missed | Work out all three, each time with the longest side alone. It doesn't have to be the last one named.
```

## What the eye can't see

A wooden triangle has sides of 12, 12 and 17 centimetres. Hold a school protractor to its largest angle, and it reads 90°. Now the sum:

```keys C01 entry=alg
12 × 12 + 12 × 12 ENTER
```

```keys C01 entry=rpn
12 ENTER 12 × 12 ENTER 12 × +
```

The screen shows <disp v="C01">288.0000</disp>, but $17 × 17$ is 289. The squares don't fit, so it is not a right angle. The angle is about 90.2°, and no eye sees that. A sum does.

You can even tell which way it is out. Think of the two short sides as a hinge. Open it wider, and its ends move apart. Here the long side is a little longer than a right angle would make it, so the angle is a little more than 90°.

## Exercises

Make a quick sketch, work it out, and then check.

1. The hypotenuse of a right triangle is 15 centimetres long, and one short side is 9. How long is the other?
2. A triangle has sides of 61, 11 and 60 centimetres. Does it have a right angle?
3. A picture frame should be a rectangle, 60 centimetres high and 80 wide. From corner to opposite corner you measure 101 centimetres. Are its corners right angles?

## Answers

1. Take the square you know away from the large one:

   ```keys E01 entry=alg
   √x 15 × 15 − 9 × 9 ENTER
   ```

   ```keys E01 entry=rpn
   15 ENTER 15 × 9 ENTER 9 × − √x
   ```

   The screen shows <disp v="E01">12.0000</disp>. The other short side is 12 centimetres long.

2. The two shorter sides:

   ```keys E02 entry=alg
   11 × 11 + 60 × 60 ENTER
   ```

   ```keys E02 entry=rpn
   11 ENTER 11 × 60 ENTER 60 × +
   ```

   The screen shows <disp v="E02">3,721.0000</disp>, and $61 × 61$ is 3721 as well. Yes, opposite the 61.

3. With a right angle, the line across would be

   ```keys E03 entry=alg
   √x 60 × 60 + 80 × 80 ENTER
   ```

   ```keys E03 entry=rpn
   60 ENTER 60 × 80 ENTER 80 × + √x
   ```

   The screen shows <disp v="E03">100.0000</disp>. You measured 101, so that corner isn't a right angle. It is a little wider.

## Mixed review

```item PY2M1
prompt: The hypotenuse of a right triangle is 13 centimetres long, and one short side is 12. How many centimetres long is the other?
topics: short-side
answer: type
calculator: no
slip: PY2M1A | the sides subtracted | The rule is about the squares of the sides, $169 − 144$, and then asks for the root.
slip: PY2M1B | the root forgotten | That is the area of the square on the missing side. Which number times itself is that?
```

```item PY2M2
prompt: A triangle has sides of 5, 6 and 9 centimetres. By how much is $9^{2}$ more than $5^{2} + 6^{2}$?
operands: 5, 6, 9
topics: right-angle-test
answer: type
calculator: no
slip: PY2M2A | the sides, not their squares | Square each side first: 25, 36 and 81.
```

```item PY2M3
prompt: Each base angle of an isosceles triangle is 74°. How many degrees is the top angle?
topics: isosceles-angles
answer: type
calculator: no
slip: PY2M3A | one base angle taken away | There are two base angles, and both are 74°. Take both from 180°.
```

```item PY2M4
prompt: A triangle has 41° at A, 73° at B and 66° at C. The side AC is carried on past C. What is the exterior angle there, in degrees?
topics: exterior-angle
answer: type
calculator: no
slip: PY2M4A | the angle inside | That is the triangle's own angle at C. The exterior angle lies beside it.
slip: PY2M4B | the angle beside it added in | The 66° lies beside the exterior angle, not far from it. Which two angles are far from it?
```
