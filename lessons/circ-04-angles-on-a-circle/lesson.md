---
id: circ-04
title: Angles on a circle
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers straight-line-angles triangle-sum exterior-angle base-angles isosceles-angles equilateral short-side circle-parts arc-from-angle radius-from-area
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Angles on a circle

<voice v="story">The floor of Gullhaven's lamp room is a round plate of iron, and a hole is to be drilled in its centre. The centre isn't marked. Corwen has a pencil, a straight board and a sheet of paper.</voice><voice v="plain">A hole is to be drilled in the centre of a round plate of iron. The centre isn't marked. All you have is a pencil, a straight board and a sheet of paper.</voice>
That is enough. The sheet has a corner, and the corner finds the centre. But how?

## From before

```item CI4F1
prompt: An isosceles triangle has two base angles of 34° each. How many degrees is the exterior angle at its top?
topics: exterior-angle base-angles
answer: type
calculator: no
slip: CI4F1A | the angle inside | That is the top angle. The exterior angle lies beside it, on a straight line.
slip: CI4F1B | one far angle only | The exterior angle is the two far angles together, and there are two of 34°.
```

```item CI4F2
prompt: The top angle of an isosceles triangle is 52°. How many degrees is each of its base angles?
topics: isosceles-angles
answer: type
calculator: no
slip: CI4F2A | the half forgotten | That is both base angles together. They are equal.
slip: CI4F2B | the top angle itself | That is the angle at the top. What is left for the other two, and how much is it for each?
```

## Before you start

You need paper, a compass, a ruler and a protractor.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## A corner that moves

**Make it.** Draw a circle and mark its centre O. Mark two points A and B on its edge, not too close together. Pick a point C on the far side, which is the longer way round from A to B. Join C to A and to B, and measure the angle at C. Then pick another point for C, and another.

```widget W01 circle-angle
centre: 100
at: 20
with: nothing
marks: numbers
move: on
```

C comes closer to one of the two points and farther from the other, and yet the angle stays the same. Now join O to A and to B, and measure the angle there. It is twice as large.

## Why it is twice as large

Draw the line from C through O, and carry it on:

```widget W02 circle-angle
centre: 100
at: -20
with: split
marks: names
move: off
```

OA, OB and OC are radii, so they are all equal. The triangle with the corners O, A and C is isosceles. So its angles at A and at C are equal, and the picture calls both of them $a$. The exterior angle at O is the two far angles together, $a + a = 2a$.

On the other side it's the same: two angles $b$, and an exterior angle of $2b$ at O.

At C the whole angle is $a + b$. At O it is $2a + 2b$, exactly twice as much.

If C stands far to one side, the line from C through O no longer runs between A and B. Then you take one part from the other. It is $b − a$ at C and $2b − 2a$ at O, or the other way round, so it is still twice as much.

Seen from the centre, two points stand at 110° to each other. That is the angle between the lines to them. Seen from the edge, on the far side, it is half:

```keys A01 entry=alg
110 ÷ 2 ENTER
```

```keys A01 entry=rpn
110 ENTER 2 ÷
```

The screen shows <disp v="A01">55.0000</disp>, so 55°.

```why
ask: C moves along the far side. Why does the angle at C stay the same?
because: A, B and O don't move, so the angle at O stays as it is. And the angle at C is always half of that one.
```

```item CI4T1
prompt: Seen from the centre of a circle, two points on its edge stand at 134° to each other. At how many degrees do they stand, seen from a point of the edge on the far side?
topics: angle-at-the-edge
twin: A01
answer: type
calculator: no
slip: CI4T1A | doubled | The angle at the centre is the larger one. It is twice the one at the edge. Which of the two do you know?
slip: CI4T1B | the same angle | That is the angle at the centre. From the edge it is smaller.
slip: CI4T1C | what is missing to 180° | Those two don't make a straight line. The angle at the edge is half of the one at the centre.
```

## Over a diameter

Move A and B apart until the line between them goes through the centre. Then AB is a diameter, and the angle at O is 180°. So the angle at C is half of that, 90°, wherever C stands:

```widget W03 circle-angle
centre: 180
at: 40
with: nothing
marks: numbers
move: on
```

It works the other way round too. If the angle at C is a right angle, the one at O is twice 90°, and that is a straight line. So AB goes through the centre.

That is what the sheet of paper is for. Lay its corner on the edge of the plate. Its two sides cross the edge at two more points. Draw the line between them with the board, and it's a diameter. Do the same again from another place. Where the two lines cross, there is the centre.

A triangle over a diameter has a right angle on the edge. Its angle at one end of the diameter is 28°. So for the other end this much is left:

```keys B01 entry=alg
180 − 90 − 28 ENTER
```

```keys B01 entry=rpn
180 ENTER 90 − 28 −
```

The screen shows <disp v="B01">62.0000</disp>, so 62°.

```item CI4T2
prompt: One side of a triangle is the diameter of a circle, and the third corner lies on the circle. The angle at one end of the diameter is 19°. How many degrees is the one at its other end?
topics: angle-over-diameter
twin: B01
answer: type
calculator: no
slip: CI4T2A | the right angle left out | That is the other two angles together. One of them is a right angle. Which one?
slip: CI4T2B | added to the right angle | Those are two of the angles together. The third is what is missing to 180°.
```

## Keeping clear of a rock

Two lights stand on the shore, A and B. Out in the water before them lies a rock, with shallow water all round it. In the dark a ship can't see the rock. But it can measure the angle between the two lights.

Draw a circle on the map that goes through both lights, and make it so large that the rock and everything shallow lies inside. Say the lights stand at 42° to each other, seen from the edge of that circle. Then they stand at 42° from everywhere on its edge, out at sea.

Inside the circle the angle is larger. In the picture the shore is at the bottom, and a ship is at P, inside:

```widget W04 circle-angle
centre: 84
at: 0
with: inside
marks: names
move: off
```

The line from A through P goes on to the circle, and meets it at C. The angle at C is 42°. The one at P is an exterior angle of the triangle with the corners P, C and B. So it is as large as the angles at C and at B in that triangle together, and that is more than 42°. If the ship is outside, the two change places: the line to it crosses the circle first, at C, and the angle at the ship is smaller. (If the line from A misses the circle, the one from B crosses it.)

So as long as the angle is less than 42°, the ship is outside the circle. Navigators call it a danger angle. It is one part of navigating and not the whole, and a real ship has more to watch than two lights.

How do you draw the circle, if somebody gives you only the lights and the 42°? You need its centre O. There the lights stand at 2 times 42° to each other. The triangle with the corners A, B and O is isosceles, so what is left of 180° is shared by two equal angles, at A and at B:

```keys C01 entry=alg
() 180 − 2 × 42 ▶ ÷ 2 ENTER
```

```keys C01 entry=rpn
180 ENTER 2 ENTER 42 × − 2 ÷
```

The screen shows <disp v="C01">48.0000</disp>. Draw a line at 48° to AB from each of the lights, on the side of the sea. They cross at O.

```item CI4T3
prompt: The danger angle for another rock is 39°. Its circle goes through both lights. At how many degrees do the lights stand to each other, seen from the circle's centre?
topics: danger-angle
twin: C01
answer: type
calculator: no
slip: CI4T3A | the same angle | 39° is the angle at the circle's edge. At the centre it is larger.
slip: CI4T3B | the angle at a light | That is the angle at each of the lights. The question is about the one at the centre.
slip: CI4T3C | halved | The angle at the centre is the larger one. It is twice the one at the edge. Which of the two do you know?
```

## Exercises

1. Two points stand at 110° to each other, seen from the centre. Now C lies on the short way between them, and not on the far side. How large is the angle there?
2. A round table is 2.6 metres across. From one end of a diameter it is 1 metre straight to a point C on the edge. How far is it from C to the other end?
3. A straight bridge crosses a round lake, and it is 400 metres long. From a place on the shore, on the far side, its two ends stand at 30° to each other. How long is the radius of the lake?

## Answers

1. Seen from there, the centre lies on the other side. The angle at O is now the one over 180°, the rest of the full turn. Again take half:

   ```keys E01 entry=alg
   () 360 − 110 ▶ ÷ 2 ENTER
   ```

   ```keys E01 entry=rpn
   360 ENTER 110 − 2 ÷
   ```

   The screen shows <disp v="E01">125.0000</disp>, so 125°.

2. At C there is a right angle, and the diameter is the hypotenuse:

   ```keys E02 entry=alg
   √x 2.6 × 2.6 − 1 × 1 ENTER
   ```

   ```keys E02 entry=rpn
   2.6 ENTER 2.6 × 1 ENTER 1 × − √x
   ```

   The screen shows <disp v="E02">2.4000</disp>, so 2.4 metres.

3. Seen from the centre, the ends stand at twice 30°. That is 60°. The two radii to the ends are equal, so each of the angles there has half of what is left:

   ```keys E03 entry=alg
   () 180 − 60 ▶ ÷ 2 ENTER
   ```

   ```keys E03 entry=rpn
   180 ENTER 60 − 2 ÷
   ```

   The screen shows <disp v="E03">60.0000</disp>. All three angles are 60°, so the triangle is equilateral. The radius is as long as the bridge, 400 metres.

## Mixed review

```item CI4M1
prompt: A circle is 84 centimetres round. How many centimetres long is an arc of 30°?
operands: 84, 30
topics: arc-from-angle
answer: type
calculator: no
slip: CI4M1A | divided by the angle | Divide the angle by 360. That is the share. Then take that share of 84.
slip: CI4M1B | the rest of the circle | That is the arc on the other side. How many arcs of 30° make a full turn?
```

```item CI4M2
prompt: The area of a circle is 121 times π square centimetres. How many centimetres long is its diameter?
topics: radius-from-area
answer: type
calculator: no
slip: CI4M2A | the radius for the diameter | That is from the centre to the edge. How long is the way across?
slip: CI4M2B | halved, and no root | 121 is the radius times itself. Which number times itself is 121?
```

```item CI4M3
prompt: An exterior angle of a triangle is 117°. One of the two far angles is 48°. How many degrees is the other?
operands: 117, 48
topics: exterior-angle
answer: type
calculator: no
slip: CI4M3A | added | The exterior angle is the two far angles together. So take away the one you know.
slip: CI4M3B | the angle beside it | That is the angle inside, at the same corner. The question is about a far one.
```

```item CI4M4
prompt: Solve $7x + 6 = 4x + 33$.
topics: letter-and-numbers
answer: type
calculator: no
slip: CI4M4A | the 6 added on the right | Take away 6 on both sides. Then $3x = 27$.
```
