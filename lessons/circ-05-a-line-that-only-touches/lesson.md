---
id: circ-05
title: A line that only touches
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation triangle-sum isosceles-angles hypotenuse short-side triangle-area circle-parts circumference circle-area ring-area radius-from-area arc-from-angle size-of-the-earth angle-at-the-edge angle-over-diameter expand-letter point-distance parallelogram-area
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# A line that only touches

<voice v="story">Corwen stands in Gullhaven's lamp room, 50 metres above the water. It is a clear day. Far out there is a line where the sea ends and the sky begins.</voice><voice v="plain">Somebody stands at the top of a lighthouse, 50 metres above the water. It is a clear day. Far out there is a line where the sea ends and the sky begins.</voice>
How far away is that line? You can't row out and measure, because the line moves away from you as you go. But you can work it out.

## From before

```item CI5F1
prompt: The hypotenuse of a right triangle is 20 centimetres long, and one short side is 12. How many centimetres long is the other?
operands: 20, 12
topics: short-side
answer: type
calculator: no
slip: CI5F1A | the sides subtracted | The rule is about the squares of the sides, $400 − 144$, and then asks for the root.
slip: CI5F1B | the root forgotten | That is the area of the square on the missing side. Which number times itself is that?
```

```item CI5F2
prompt: Seen from the centre of a circle, two points on its edge stand at 96° to each other. At how many degrees do they stand, seen from a point of the edge on the far side?
topics: angle-at-the-edge
answer: type
calculator: no
slip: CI5F2A | doubled | The angle at the centre is the larger one. It is twice the one at the edge. Which of the two do you know?
slip: CI5F2B | the same angle | That is the angle at the centre. From the edge it is half of that.
```

## Before you start

You need paper, a compass and a ruler.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Touching

**Make it.** Draw a circle, and lay the ruler across it. The ruler's edge crosses the circle at two points. Now push the ruler slowly outwards. The two points move closer together, until there is only one. Draw the line there.

It touches the circle at one point, and all the rest of it lies outside. Such a line is a tangent. The word comes from the Latin for "to touch".

Draw the radius to the point where it touches, and look at the angle:

```widget W01 tangent
radius: 5
distance: 8
with: why
marks: names
```

It is a right angle. Why must it be one?

## Why there is a right angle

From O, go to the line by the way that meets it at a right angle. Is there a shorter way to the line? Take any other point Q of the line. The way there is the hypotenuse of a right triangle, and the first way is a short side of it. A hypotenuse is longer than a short side. So the way at a right angle is the shortest of all, and only one point of the line is that close.

Which point is it? T lies on the circle, so it's one radius away. All the others lie outside, so they are farther away. So T is the closest point, and the radius to T is the way at a right angle.

It works the other way round too. Draw a line at a right angle to a radius, through its end on the circle. Every other point of it is farther from O than that end, so it lies outside. So the line is a tangent, and that is how you can draw one exactly.

## How long is it?

From a point P outside, draw a tangent to the circle:

```widget W02 tangent
radius: 5
distance: 13
with: one
marks: numbers
```

The radius is 5 centimetres, and P is 13 centimetres from the centre. The right angle is at T, so OP is the hypotenuse. The way from P to T is a short side:

```keys A01 entry=alg
√x 13 × 13 − 5 × 5 ENTER
```

```keys A01 entry=rpn
13 ENTER 13 × 5 ENTER 5 × − √x
```

The screen shows <disp v="A01">12.0000</disp>, so 12 centimetres. The straight way from P to the circle is only $13 − 5 = 8$.

```why
ask: P is 13 centimetres from the centre and the radius is 5. The edge of the circle is only 8 centimetres from P. Why is the tangent longer than that?
because: The 8 centimetres lead straight towards the centre, and that is the shortest way to the circle. The tangent goes past the centre at one side, to a point farther round.
```

```item CI5T1
prompt: The radius of a circle is 20 centimetres. A point is 29 centimetres from its centre. How many centimetres long is a tangent from that point to the circle?
operands: 20, 29
topics: tangent-length
twin: A01
answer: type
calculator: no
slip: CI5T1A | the lengths subtracted | That is the straight way to the edge, towards the centre. The tangent is a short side of a right triangle.
slip: CI5T1B | the root forgotten | That is the area of the square on the tangent. Which number times itself is that?
```

## Two from one point

From P you can draw a tangent on each side. One touches the circle at T, the other at S:

```widget W03 tangent
radius: 5
distance: 11
with: both
marks: names
```

Both are equally long. Each is a short side of a right triangle, and the two triangles have the same hypotenuse OP and a radius for the other side.

The figure with the corners P, S, O and T has four sides. The line OP cuts it into two triangles, so its angles are $2 × 180 = 360$ degrees together. Two of them are right angles. If the tangents meet at 50° at P, this much is left for the angle at O:

```keys B01 entry=alg
360 − 2 × 90 − 50 ENTER
```

```keys B01 entry=rpn
360 ENTER 2 ENTER 90 × − 50 −
```

The screen shows <disp v="B01">130.0000</disp>, so 130°.

```item CI5T2
prompt: Two tangents from one point meet at 72° there. How many degrees is the angle at the centre between the radii to the points where they touch?
topics: two-tangents
twin: B01
answer: type
calculator: no
slip: CI5T2A | the same angle | The two angles are 180° together, because each tangent makes a right angle with its radius.
slip: CI5T2B | the right angles left out | The four angles are 360° together, and two of them are right angles.
```

## How far to the horizon?

Now the line between sea and sky. It is called the horizon. Think of the Earth as a circle again, with its centre O. Your eye is at P, in the lamp room. Where your line of sight only just touches the water, there is the horizon. So the line of sight is a tangent.

The radius of the Earth is about 6371 kilometres. Your eye is 50 metres higher, and that is 0.05 kilometres. So OP is 6371.05, and it is the hypotenuse, because the right angle is at the horizon:

```keys C01 entry=alg
√x 6371.05 × 6371.05 − 6371 × 6371 ENTER
```

```keys C01 entry=rpn
6371.05 ENTER 6371.05 × 6371 ENTER 6371 × − √x
```

The screen shows <disp v="C01" e="alg">25.2409</disp><disp v="C01" e="rpn">≈25.2409</disp>, so about 25 kilometres.

That is what geometry says. The air bends the light a little, down along the Earth. So on a usual day you can see about 8% farther than that. (Seeing a lamp from there is another matter. At night a weak light is lost long before the horizon.)

```item CI5T3
prompt: A small planet has a radius of 60 kilometres. Your eye is 1 kilometre above its ground. How many kilometres is it to the horizon?
operands: 60, 1
topics: horizon
twin: C01
answer: type
calculator: no
slip: CI5T3A | the lengths subtracted | That is how high you are. The way to the horizon is a short side of a right triangle.
slip: CI5T3B | the root forgotten | That is the area of the square on the way to the horizon. Which number times itself is that?
```

## Exercises

1. You stand on the beach, and your eyes are 1.7 metres above the water. How far is it to the horizon?
2. A plane flies at 10 kilometres. How far is it to the horizon from there?
3. Two tangents from a point P meet at 38°, and each touches the circle at a point. At what angle do these two points stand to each other, seen from the edge of the circle on the far side?

## Answers

1. It is 0.0017 kilometres:

   ```keys E01 entry=alg
   √x 6371.0017 × 6371.0017 − 6371 × 6371 ENTER
   ```

   ```keys E01 entry=rpn
   6371.0017 ENTER 6371.0017 × 6371 ENTER 6371 × − √x
   ```

   The screen shows <disp v="E01" e="alg">4.6542</disp><disp v="E01" e="rpn">≈4.6542</disp>. So it is not even 5 kilometres.

2. The plane is 6381 kilometres from the Earth's centre:

   ```keys E02 entry=alg
   √x 6381 × 6381 − 6371 × 6371 ENTER
   ```

   ```keys E02 entry=rpn
   6381 ENTER 6381 × 6371 ENTER 6371 × − √x
   ```

   The screen shows <disp v="E02" e="alg">357.0994</disp><disp v="E02" e="rpn">≈357.0994</disp>, so about 357 kilometres. You are 200 times as high as in the lamp room, and you see only about 14 times as far.

3. The angle at the centre and the one at P are 180° together, because the other two are right angles. From the edge it is half of the one at the centre:

   ```keys E03 entry=alg
   () 180 − 38 ▶ ÷ 2 ENTER
   ```

   ```keys E03 entry=rpn
   180 ENTER 38 − 2 ÷
   ```

   The screen shows <disp v="E03">71.0000</disp>, so 71°.

## Mixed review

```item CI5M1
prompt: The base of a parallelogram is 13 centimetres long, its slanted sides are 9, and its height is 7. How many square centimetres is its area?
operands: 13, 9, 7
topics: parallelogram-area
answer: type
calculator: no
slip: CI5M1A | the slanted side for the height | The 9 lies on a slant. The height is measured at a right angle to the base.
slip: CI5M1B | halved | A triangle is half of base times height. A parallelogram is all of it.
```

```item CI5M2
prompt: How far apart are the points $(1, 2)$ and $(9, 8)$ on a grid?
operands: 1, 2, 9, 8
topics: point-distance
answer: type
calculator: no
slip: CI5M2A | the two ways added | That is the way along the grid, 8 across and 6 up. The straight way is the hypotenuse.
slip: CI5M2B | the root forgotten | That is the area of the square on the straight way. Which number times itself is that?
```

```item CI5M3
prompt: Solve $5(x − 3) = 50$.
topics: expand-letter
answer: type
calculator: no
slip: CI5M3A | the 3 taken away once more | Divide by 5, and $x − 3 = 10$. To undo "minus 3", add 3.
slip: CI5M3B | only the first part multiplied | The 5 goes with both parts, so it is $5x − 15$, and not $5x − 3$.
```

```item CI5M4
prompt: The base of a triangle is 17 centimetres long, and its height is 8. How many square centimetres is its area?
operands: 17, 8
topics: triangle-area
answer: type
calculator: no
slip: CI5M4A | the half forgotten | That is the parallelogram made of two such triangles.
```

## Checkpoint

Questions on the whole unit.

```item CPG5A
prompt: The radius of a circle is 7 centimetres. Its circumference is how many times π centimetres?
topics: circumference
answer: type
calculator: no
slip: CPG5A1 | the radius for the diameter | 7 is only from the centre to the edge. How long is the way across?
slip: CPG5A2 | the area | That is the radius times itself, for the area. The way round is π times the way across.
```

```item CPG5B
prompt: A plate is 12 centimetres across. Its area is how many times π square centimetres?
topics: circle-area
answer: type
calculator: no
slip: CPG5B1 | the diameter for the radius | You squared the way across. The area is π times the square on the radius.
slip: CPG5B2 | the circumference | That is the way round. The area is π times the square on the radius.
```

```item CPG5C
prompt: The area of a circle is 81 times π square centimetres. How many centimetres long is its diameter?
topics: radius-from-area
answer: type
calculator: no
slip: CPG5C1 | the radius for the diameter | That is from the centre to the edge. How long is the way across?
slip: CPG5C2 | the root forgotten | 81 is the radius times itself. Which number times itself is 81?
```

```item CPG5D
prompt: A ring lies between two circles with the same centre. Their radii are 7 and 4 centimetres. The ring's area is how many times π square centimetres?
operands: 7, 4
topics: ring-area
answer: type
calculator: no
slip: CPG5D1 | the radii subtracted first | That is a circle with a radius of 3. Work out both circles, and then take one from the other.
slip: CPG5D2 | added | The ring is what is left of the large circle. Take the small one away.
```

```item CPG5E
prompt: A circle is 72 centimetres round. How many centimetres long is an arc of 40°?
operands: 72, 40
topics: arc-from-angle
answer: type
calculator: no
slip: CPG5E1 | divided by the angle | Divide the angle by 360. That is the share. Then take that share of 72.
slip: CPG5E2 | the rest of the circle | That is the arc on the other side. How many arcs of 40° make a full turn?
```

```item CPG5F
prompt: Seen from the centre of a circle, two points on its edge stand at 118° to each other. At how many degrees do they stand, seen from a point of the edge on the far side?
topics: angle-at-the-edge
answer: type
calculator: no
slip: CPG5F1 | the same angle | That is the angle at the centre. From the edge it is smaller.
slip: CPG5F2 | doubled | The angle at the centre is the larger one. It is twice the one at the edge. Which of the two do you know?
```

```item CPG5G
prompt: One side of a triangle is the diameter of a circle, and the third corner lies on the circle. The angle at one end of the diameter is 37°. How many degrees is the one at its other end?
topics: angle-over-diameter
answer: type
calculator: no
slip: CPG5G1 | the right angle left out | That is the other two angles together. One of them is a right angle. Which one?
```

```item CPG5H
prompt: The radius of a circle is 8 centimetres. A point is 17 centimetres from its centre. How many centimetres long is a tangent from that point to the circle?
operands: 8, 17
topics: tangent-length
answer: type
calculator: no
slip: CPG5H1 | the lengths subtracted | That is the straight way to the edge, towards the centre. The tangent is a short side of a right triangle.
slip: CPG5H2 | the root forgotten | That is the area of the square on the tangent. Which number times itself is that?
```
