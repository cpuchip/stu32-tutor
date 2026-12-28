---
id: circ-01
title: Round and across
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation calc-ans letter-and-numbers triangle-kinds isosceles-angles equilateral base-angles hypotenuse short-side triangle-area trapezoid-height
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Round and across

<voice v="story">Gullhaven's lighthouse is 8 metres across, and it needs new paint. Corwen wants to tie a rope round it first, to hang the ladders on.</voice><voice v="plain">A lighthouse is 8 metres across. Somebody wants to tie a rope round it.</voice>
You can't put a ruler through a lighthouse, and you can't bend one round it. How long must the rope be?

## From before

```item CI1F1
prompt: The short sides of a right triangle are 9 and 40 centimetres long. How many centimetres long is the hypotenuse?
operands: 9, 40
topics: hypotenuse
answer: type
calculator: no
slip: CI1F1A | the sides added | That is the way along both short sides. The straight way across is shorter.
slip: CI1F1B | the root forgotten | That is the area of the square on the hypotenuse, $81 + 1600$. Which number times itself is that?
```

```item CI1F2
prompt: All three sides of a triangle are 5 centimetres long. How many degrees is each of its angles?
topics: equilateral
answer: type
calculator: no
slip: CI1F2A | a right angle in every corner | Three of those would make 270°. The three angles together are 180°.
```

## Before you start

You need a string, a ruler, and three round things of different sizes, like a cup, a plate and a coin.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Measure it

The way across a circle, through its centre, is its diameter. Half of that, from the centre to the edge, is the radius. The way round is the circumference.

**Measure it.** For each round thing, measure the way across. Then lay the string round it, and measure the string. Divide the way round by the way across.

You'll get a number a little above 3 each time, for the coin as for the plate. But the three will hardly be the same. A ruler can't tell you more. Say a cup is 8 centimetres across and 25.1 round. If the 8 is wrong by only one millimetre, 25.1 divided by it can be anything from 3.10 to 3.18.

So is it one number or three? To find out you have to think instead of measuring.

## Between 3 and 4

Draw a circle, and lay six equilateral triangles round its centre. They fit, because six angles of 60° make 360°. Their outer sides make a hexagon, a figure with six sides:

```widget W01 polygon-circle
sides: 6
with: spokes
marks: names
move: off
```

Each side of the hexagon is as long as the radius. So it is 6 radii round, and that is 3 diameters. The circle is longer, because between two corners the straight way is the shortest.

Now think of a square with the circle just inside it. Each of its sides is as long as the diameter, so it is 4 diameters round. The circle is shorter than that. (That the way round the outside is longer sounds clear, but it needs a rule of its own. It holds because the circle has no dents: a zigzag inside the square could be longer than the square. Archimedes, the first we know of who did what follows, took the rule as given, and so do we.)

So the way round a circle is more than 3 and less than 4 times the way across.

## Closer, with Pythagoras

A polygon is a figure with straight sides, like the hexagon. With more sides it lies closer to the circle. So halve every arc of the hexagon, and you get a polygon with 12 sides. How long is one of them?

Take a circle with the radius 1. Its diameter is 2, so half of the way round is the number you're looking for.

```widget W02 polygon-circle
sides: 6
with: step
marks: names
move: off
```

O is the centre, and AB is a side of the hexagon. P is the middle of the arc from A to B, so AP is one of the 12 sides. That is what you want. The radius OP halves the angle at O, and OA and OB are equal. So it cuts AB at M, in its middle and at a right angle ([Two equal sides](lesson:tri-03)). So AMP is a small right triangle, and AP is its hypotenuse. AM is half of a side, 0.5. Only MP is missing. It is what the radius has left beyond M, so find OM first.

OA is a radius, 1 long, and it is the hypotenuse of the triangle OMA:

```keys A01 entry=alg
√x 1 − 0.5 × 0.5 ENTER
```

```keys A01 entry=rpn
1 ENTER 0.5 ENTER 0.5 × − √x
```

The screen shows <disp v="A01" e="alg">0.8660</disp><disp v="A01" e="rpn">≈0.8660</disp>. The whole radius OP is 1, so MP is what is left. <entry e="alg">ANS is GOLD LASTx:</entry><entry e="rpn">The answer is still on the stack:</entry>

```keys A02 entry=alg after=A01
1 − GOLD LASTx ENTER
```

```keys A02 entry=rpn after=A01
1 − +/−
```

The screen shows <disp v="A02" e="alg">0.1340</disp><disp v="A02" e="rpn">≈0.1340</disp>. Now you have both short sides of the small triangle, AM and MP:

```keys A03 entry=alg after=A02
√x 0.5 × 0.5 + GOLD LASTx × GOLD LASTx ENTER
```

```keys A03 entry=rpn after=A02
ENTER × 0.5 ENTER 0.5 × + √x
```

The screen shows <disp v="A03" e="alg">0.5176</disp><disp v="A03" e="rpn">≈0.5176</disp>. That is one of 12 sides. Half of the way round has 6 of them:

```keys A04 entry=alg after=A03
× 6 ENTER
```

```keys A04 entry=rpn after=A03
6 ×
```

The screen shows <disp v="A04" e="alg">3.1058</disp><disp v="A04" e="rpn">≈3.1058</disp>. The hexagon gave 3, and this is closer already. You can do the same with the 12 sides and get 24, and so on. Nothing new is needed.

From outside it works too. Enlarge the inner polygon until its sides touch the circle. The sides of the hexagon are OM away from the centre, 0.8660. They have to be 1 away. So divide by OM: $3 ÷ 0.8660$ is about 3.46. (Everything grows by the same factor. The next section says why.) Now the circle is shut in between the two:

```widget W03 polygon-circle
sides: 12
with: both
marks: numbers
move: on
shows: inside | 3.1058
shows: outside | 3.2154
```

Half of the way round, for the radius 1:

| Sides | Inside | Outside |
|---|---|---|
| 6 | 3.0000 | 3.4641 |
| 12 | 3.1058 | 3.2154 |
| 24 | 3.1326 | 3.1597 |
| 48 | 3.1394 | 3.1461 |
| 96 | 3.1410 | 3.1427 |

With more sides, their distance from the centre comes closer and closer to 1. So inside and outside come as close together as you like.

```why
ask: The inner polygons come closer and closer. Why do you need the outer ones as well?
because: Every inner polygon is shorter than the circle. So the inner ones only say what the number is larger than. Only the outer ones say what it is smaller than.
```

## One number for every circle

All that was for a circle with the radius 1. What about a plate, or the lighthouse? Go through the steps again with the radius 10. AM is 5, and OM is the root of $10 × 10 − 5 × 5$, which is 8.660. That was 0.8660 before. It is no accident: if a side is ten times as long, its square is 100 times as large, and the root of 100 times as much is ten times as much. So every length is ten times as long, the diameter as well. When you divide, you get the same numbers. And it works like that for every radius, not only for ten.

That holds for every polygon in the table, inside and outside. So for any two circles the number you're looking for lies between the same pairs, and the pairs come as close together as you like. There is no room for a difference. It is one number for every circle.

It is called π, a Greek letter, and you say "pie". With 96 sides Archimedes found, more than 2200 years ago, that it lies between $3 \frac{10}{71}$ and $3 \frac{1}{7}$. It begins with 3.14159. Like $\sqrt{2}$, it is no fraction ([Numbers that are not fractions](lesson:root-01)). For π Johann Lambert proved that in the 1760s, and his proof is too hard for this course.

## The rope

π times the way across is the way round. π is GOLD π:

```keys B01 entry=alg
GOLD π × 8 ENTER
```

```keys B01 entry=rpn
GOLD π 8 ×
```

The screen shows <disp v="B01" e="alg">25.1327</disp><disp v="B01" e="rpn">≈25.1327</disp>. The rope must be a little more than 25.13 metres long, and longer for the knot.

If you know the radius $r$, the diameter is $2 × r$, and the circumference is $2 × π × r$.

Often the calculation is easier if you leave the π standing. The way round the lighthouse is 8 times π metres, and nothing has been rounded.

```item CI1T1
prompt: The radius of a circle is 6 centimetres. Its circumference is how many times π centimetres?
twin: B01
topics: circumference
answer: type
calculator: no
slip: CI1T1A | the radius for the diameter | 6 is only from the centre to the edge. How long is the way across?
slip: CI1T1B | the radius times itself | The way round is π times the way across, and across is twice the radius.
```

## Back from the way round

Nobody can measure through a tree. But you can lay a string round it. If the way round is 44 centimetres, divide by π:

```keys C01 entry=alg
44 ÷ GOLD π ENTER
```

```keys C01 entry=rpn
44 GOLD π ÷
```

The screen shows <disp v="C01" e="alg">14.0056</disp><disp v="C01" e="rpn">≈14.0056</disp>. The tree is about 14 centimetres thick.

```item CI1T2
prompt: The circumference of a circle is 30 times π centimetres. How many centimetres long is its radius?
twin: C01
topics: diameter-from-circumference
answer: type
calculator: no
slip: CI1T2A | the diameter for the radius | That is the way across. The radius is half of it.
slip: CI1T2B | doubled | The way round is π times the way across. So across is less than the way round, and the radius is less again.
```

A wheel that rolls once round moves on by its circumference. A wheel is 0.7 metres across. How often does it turn on 100 metres of road?

```keys D01 entry=alg
100 ÷ () GOLD π × 0.7 ▶ ENTER
```

```keys D01 entry=rpn
100 GOLD π 0.7 × ÷
```

The screen shows <disp v="D01" e="alg">45.4728</disp><disp v="D01" e="rpn">≈45.4728</disp>, so about 45 and a half times.

```item CI1T3
prompt: A wheel is 0.6 metres across. It turns 15 times. The distance it has rolled is how many times π metres?
operands: 0.6, 15
twin: D01
topics: rolling-wheel
answer: type
calculator: no
slip: CI1T3A | divided | One turn is 0.6 times π metres. How far are 15 of them?
slip: CI1T3B | the way across doubled | 0.6 is the whole way across already. Don't double it.
```

## Exercises

1. A round table is 1.2 metres across. How long is the edge round it?
2. People often take $\frac{22}{7}$ for π. In which decimal place is it wrong?
3. A rope lies tight round the lighthouse. Now it must run 1 metre away from the wall, all the way round. How much longer must it be? And what if the rope lay round the whole Earth?

## Answers

1. Multiply by π:

   ```keys E01 entry=alg
   GOLD π × 1.2 ENTER
   ```

   ```keys E01 entry=rpn
   GOLD π 1.2 ×
   ```

   The screen shows <disp v="E01" e="alg">3.7699</disp><disp v="E01" e="rpn">≈3.7699</disp>, so about 3.77 metres.

2. Divide and compare:

   ```keys E02 entry=alg
   22 ÷ 7 ENTER
   ```

   ```keys E02 entry=rpn
   22 ENTER 7 ÷
   ```

   The screen shows <disp v="E02" e="alg">3.1429</disp><disp v="E02" e="rpn">≈3.1429</disp>. Rounded to four decimals, π is 3.1416. The first two decimals on the screen are right, and the third is wrong. It is the $3 \frac{1}{7}$ of Archimedes, and he knew that it is a little too large.

3. The radius grows by 1 metre, so the diameter grows by 2, and the way round by 2 times π:

   ```keys E03 entry=alg
   2 × GOLD π ENTER
   ```

   ```keys E03 entry=rpn
   2 GOLD π ×
   ```

   The screen shows <disp v="E03" e="alg">6.2832</disp><disp v="E03" e="rpn">≈6.2832</disp>, so about 6.28 metres. How long the radius was before doesn't matter: $2 × π × (r + 1)$ is $2 × π × r + 2 × π$. So it is the same 6.28 metres for the whole Earth.

## Mixed review

```item CI1M1
prompt: The base of a triangle is 13 centimetres long, and its height is 8. How many square centimetres is its area?
operands: 13, 8
topics: triangle-area
answer: type
calculator: no
slip: CI1M1A | the half forgotten | That is the parallelogram made of two such triangles.
```

```item CI1M2
prompt: A trapezoid has an area of 55 square centimetres. Its parallel sides are 4 and 7 centimetres. How many centimetres high is it?
operands: 55, 4, 7
topics: trapezoid-height
answer: type
calculator: no
slip: CI1M2A | the half forgotten | The area is half of 11 times the height. So 11 times the height is twice 55.
```

```item CI1M3
prompt: Each base angle of an isosceles triangle is 35°. How many degrees is its top angle?
topics: isosceles-angles
answer: type
calculator: no
slip: CI1M3A | one base angle left out | There are two base angles, and both are 35°. Take both from 180°.
```

```item CI1M4
prompt: Solve $6x − 5 = 2x + 27$.
topics: letter-and-numbers
answer: type
calculator: no
slip: CI1M4A | the 5 taken away on the right | Add 5 on both sides. Then $4x = 32$.
```
