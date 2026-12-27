---
id: circ-03
title: A part of a circle
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers degrees parallel alternate-angles triangle-sum hypotenuse triangle-area circle-parts circumference circle-area ring-area
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# A part of a circle

<voice v="story">The lamp of Gullhaven's lighthouse can be seen 9 kilometres out at sea. But rocks lie on one side of the bay, and there the lamp shines red. The red part takes up 40° of the circle. Corwen draws it on the map.</voice><voice v="plain">The lamp of a lighthouse can be seen 9 kilometres out at sea. But rocks lie on one side of the bay, and there the lamp shines red. The red part takes up 40° of the circle.</voice>
How much sea lies in the red light?

## From before

```item CI3F1
prompt: The radius of a circle is 7 centimetres. Its area is how many times π square centimetres?
topics: circle-area
answer: type
calculator: no
slip: CI3F1A | the circumference | That is the way round, 2 times 7. The area is π times the square on the radius.
slip: CI3F1B | the diameter for the radius | You squared the way across. The area is π times the square on the radius.
```

```item CI3F2
prompt: The radius of a circle is 14 centimetres. Its circumference is how many times π centimetres?
topics: circumference
answer: type
calculator: no
slip: CI3F2A | the radius for the diameter | 14 is only from the centre to the edge. How long is the way across?
slip: CI3F2B | the area | That is the radius times itself, for the area. The way round is π times the way across.
```

## Before you start

You need a pencil and paper for a sketch.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## A share of 360

Cut a circle from the centre to the edge, twice. The piece between the cuts is a slice. Mathematicians call it a sector. The part of the circle's edge that belongs to it is an arc.

A full turn is 360°. If a slice has 72° at the centre, 5 of them make the whole circle, because $5 × 72 = 360$. All five are congruent. So each has a fifth of the edge, and a fifth of the area.

It works for every angle. A slice of 1° is one of 360 equal ones, and a slice of 40° is 40 of those. For parts of a degree, take thinner slices. So the share is always the angle divided by 360, for the arc as for the area.

## The arc

An arc of 72° belongs to a circle with a radius of 10 centimetres. How long is it? Take the share of the way round, $2 × π × r$:

```keys A01 entry=alg
72 ÷ 360 × 2 × GOLD π × 10 ENTER
```

```keys A01 entry=rpn
72 ENTER 360 ÷ 2 × GOLD π × 10 ×
```

The screen shows <disp v="A01" e="alg">12.5664</disp><disp v="A01" e="rpn">≈12.5664</disp>, so about 12.57 centimetres. A full way round is 62.83, and that is five times as much.

```item CI3T1
prompt: A circle is 90 centimetres round. How many centimetres long is an arc of 60°?
operands: 90, 60
twin: A01
topics: arc-from-angle
answer: type
calculator: no
slip: CI3T1A | the angle's share upside down | Divide the angle by 360. That is the share. Then take that share of 90.
slip: CI3T1B | the rest of the circle | That is the arc on the other side. How many arcs of 60° make a full turn?
```

## The slice

Now the red light. The area of the whole circle is $π × r × r$, and the slice has 40 of 360 parts of it:

```keys B01 entry=alg
40 ÷ 360 × GOLD π × 9 × 9 ENTER
```

```keys B01 entry=rpn
40 ENTER 360 ÷ GOLD π × 9 × 9 ×
```

The screen shows <disp v="B01" e="alg">28.2743</disp><disp v="B01" e="rpn">≈28.2743</disp>. So about 28 square kilometres of sea lie in the red light.

```item CI3T2
prompt: A slice of a circle has a radius of 6 centimetres and an angle of 100°. Its area is how many times π square centimetres?
operands: 6, 100
twin: B01
topics: slice-area
answer: type
calculator: no
slip: CI3T2A | the whole circle | That is the circle. Which share of it does the slice have?
slip: CI3T2B | the rest of the circle | That is what is left when the slice is gone. Its angle is 260°.
```

There is a second way, and it needs no angle. A circle is as large as half of its way round, times the radius. A slice has the same share of the area as of the way round. So a slice is half of its arc, times the radius. It looks like the rule for a triangle, with the arc as the base. A slice with an arc of 5 centimetres and a radius of 8:

```keys B02 entry=alg
5 × 8 ÷ 2 ENTER
```

```keys B02 entry=rpn
5 ENTER 8 × 2 ÷
```

The screen shows <disp v="B02">20.0000</disp>, so 20 square centimetres.

```item CI3T3
prompt: A slice of a circle has a radius of 12 centimetres, and its arc is 7 centimetres long. How many square centimetres is its area?
operands: 12, 7
twin: B02
topics: slice-from-arc
answer: type
calculator: no
slip: CI3T3A | the half forgotten | A circle is half of its way round, times the radius. So is a slice, with its arc.
```

## Back to the angle

An arc is 5 centimetres long, on a circle with a radius of 10. How large is the angle? The arc's share of the way round is the angle's share of 360°. So divide the arc by the way round, and take that share of 360:

```keys C01 entry=alg
360 × 5 ÷ () 2 × GOLD π × 10 ▶ ENTER
```

```keys C01 entry=rpn
360 ENTER 5 × 2 GOLD π × 10 × ÷
```

The screen shows <disp v="C01" e="alg">28.6479</disp><disp v="C01" e="rpn">≈28.6479</disp>, so about 28.6°.

```item CI3T4
prompt: A circle is 48 centimetres round. An arc on it is 10 centimetres long. How many degrees is the angle at the centre?
operands: 48, 10
twin: C01
topics: angle-from-arc
answer: type
calculator: no
slip: CI3T4A | the rest of the turn | That is the angle of the other arc, the one of 38 centimetres.
slip: CI3T4B | the share upside down | Divide the arc by the way round. That is the share, and it is less than 1.
```

## How large is the Earth?

More than 2200 years ago Eratosthenes measured the whole Earth with a shadow. He knew that in Syene, on the longest day at noon, the sun stood straight above. Alexandria lies farther north, and he took it to be straight north. There, on the same day at noon, the upright pointer of a sundial did throw a shadow. At the pointer's top, between it and the ray of light that passes it, the angle was a fiftieth of a full turn. That is 7.2°.

Why does that help? Sketch the Earth as a circle with its centre O, with Syene at S and Alexandria at A. The pointer is a pole standing at A. In the picture the pole is far too long and the angle much larger than 7.2°, so that you can see it:

```widget W01 pole-shadow
angle: 30
marks: names
move: off
```

The sun is so far away that its light comes to both towns in parallel lines. In Syene the light points straight at O. In Alexandria the pole points straight at O as well, if you carry it on. So the line from the pole's top to O crosses two parallel lines. The angle at the top and the angle at O are alternate angles ([Parallel lines and a line across them](lesson:parallel-01)), and they are equal.

So the two towns are 7.2° apart, seen from the centre of the Earth. In today's measure Alexandria lies roughly 800 kilometres farther north. How often does 7.2° fit into the full circle, and how far is it round?

```keys D01 entry=alg
360 ÷ 7.2 × 800 ENTER
```

```keys D01 entry=rpn
360 ENTER 7.2 ÷ 800 ×
```

The screen shows <disp v="D01">40,000.0000</disp>. The Earth is about 40,000 kilometres round.

Our 800 is rounded, so the many zeros say nothing. Eratosthenes' own book is lost. Cleomedes, a later writer, tells that he found 50 times 5,000 stadia, which is 250,000. Others give 252,000. How long his stadion was, nobody knows for certain. So nobody can say how close he came. But the idea was right.

```item CI3T5
prompt: On a small planet the sun stands straight above one town. In another, 300 kilometres away, the angle at the top of an upright pole is 9°. How many kilometres is it round that planet?
operands: 300, 9
twin: D01
topics: size-of-the-earth
answer: type
calculator: no
slip: CI3T5A | the angle taken for the share | 9° is not a ninth of the turn. How often does 9° fit into 360°?
slip: CI3T5B | half of a turn | That is for 180°, from one side of the planet to the other. All the way round is 360°.
```

## Exercises

1. The minute hand of a clock is 12 centimetres long. How far does its tip move in 25 minutes?
2. A pizza is 30 centimetres across and cut into 8 equal slices. How large is one of them?
3. How far is it from one degree to the next, along a line round the whole Earth?

## Answers

1. In 60 minutes the hand turns 360°, so in 25 minutes it turns $25 × 6 = 150$ degrees:

   ```keys E01 entry=alg
   150 ÷ 360 × 2 × GOLD π × 12 ENTER
   ```

   ```keys E01 entry=rpn
   150 ENTER 360 ÷ 2 × GOLD π × 12 ×
   ```

   The screen shows <disp v="E01" e="alg">31.4159</disp><disp v="E01" e="rpn">≈31.4159</disp>, so about 31.4 centimetres. You know those digits: it is 10 times π.

2. The radius is 15 centimetres, and one slice is an eighth of the circle:

   ```keys E02 entry=alg
   GOLD π × 15 × 15 ÷ 8 ENTER
   ```

   ```keys E02 entry=rpn
   GOLD π 15 × 15 × 8 ÷
   ```

   The screen shows <disp v="E02" e="alg">88.3573</disp><disp v="E02" e="rpn">≈88.3573</disp>, so about 88 square centimetres.

3. It is one of 360 parts of the way round:

   ```keys E03 entry=alg
   40000 ÷ 360 ENTER
   ```

   ```keys E03 entry=rpn
   40000 ENTER 360 ÷
   ```

   The screen shows <disp v="E03" e="alg">111.1111</disp><disp v="E03" e="rpn">≈111.1111</disp>, so about 111 kilometres.

## Mixed review

```item CI3M1
prompt: A ring lies between two circles with the same centre. Their radii are 10 and 4 centimetres. The ring's area is how many times π square centimetres?
operands: 10, 4
topics: ring-area
answer: type
calculator: no
slip: CI3M1A | the radii subtracted first | That is a circle with a radius of 6. Work out both circles, and then take one from the other.
slip: CI3M1B | added | The ring is what is left of the large circle. Take the small one away.
```

```item CI3M2
prompt: The short sides of a right triangle are 21 and 28 centimetres long. How many centimetres long is the hypotenuse?
operands: 21, 28
topics: hypotenuse
answer: type
calculator: no
slip: CI3M2A | the sides added | That is the way along both short sides. The straight way across is shorter.
slip: CI3M2B | the root forgotten | That is the area of the square on the hypotenuse. Which number times itself is that?
```

```item CI3M3
prompt: Two angles of a triangle are 47° and 68°. How many degrees is the third?
operands: 47, 68
topics: triangle-sum
answer: type
calculator: no
slip: CI3M3A | the two added | Together they are that much. The third angle is what is missing to 180°.
```

```item CI3M4
prompt: Solve $8x − 9 = 5x + 24$.
topics: letter-and-numbers
answer: type
calculator: no
slip: CI3M4A | the 9 taken away on the right | Add 9 on both sides. Then $3x = 33$.
```
