---
id: vol-04
title: The ball
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers short-side circle-area litre height-from-volume cylinder-surface cylinder-volume equal-slices cone-volume pyramid-volume pyramid-height
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# The ball

<voice v="story">The buoy in Gullhaven's harbour is a hollow iron ball, 1.2 metres across. It needs new paint, and Corwen is asked how much.</voice><voice v="plain">A harbour's buoy is a hollow iron ball, 1.2 metres across. It needs new paint. How much?</voice>
You could peel the label off a tin and lay it flat. But try that with an orange: the peel tears. So how do you find out how large the skin of a ball is?

## From before

```item VO4F1
prompt: In a right triangle the hypotenuse is 10 centimetres long, and one short side 6. How many square centimetres is the square on the other short side?
operands: 10, 6
topics: short-side
answer: type
calculator: no
slip: VO4F1A | the length and not the square | That is the length of the side. How large is the square on it?
slip: VO4F1B | the lengths subtracted | Work with the squares on the sides, and subtract those.
```

```item VO4F2
prompt: A cone has a radius of 9 centimetres and a height of 4. Its volume is how many times π cubic centimetres?
operands: 9, 4
topics: cone-volume
answer: type
calculator: no
slip: VO4F2A | the third forgotten | That is the whole cylinder. The cone is a third of it.
slip: VO4F2B | a half in place of a third | Three such cones fill the cylinder, and not two.
```

## Before you start

Find an orange that you may peel.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Half a ball and a cylinder

First the volume. Lay half a ball on a table, its flat side down. Beside it stands a cylinder, as wide as the half ball and as high. From the cylinder a cone is cut out, with its tip in the middle of the floor. At the top the cone is as wide as the cylinder.

Now cut through both at the same height. In the figure the radius is called r, and the height of the cut x:

```widget W01 half-ball
radius: 5
at: 3
marks: names
move: off
```

Say r is 5 centimetres and x is 3.

- The half ball: the slice is a disc. The height 3 and the disc's radius are the short sides of a right triangle, and its hypotenuse goes from the centre of the ball, in the middle of the flat side, to the skin. So it is a radius, 5. The square on the disc's radius is $5 × 5 − 3 × 3 = 16$. So the disc is 16 times π square centimetres.
- The cylinder: the slice is a ring. The whole circle is 25 times π. At the height 5 the cone has a radius of 5, so at the height 3 the hole has a radius of 3. It is 9 times π. That leaves 16 times π.

The disc and the ring are equally large. Was that luck? Move the cut:

```widget W02 half-ball
radius: 5
at: 3
marks: numbers
move: on
```

They are equally large at every height. Both are π times $(r × r − x × x)$. For the disc you subtract before you make a circle of it, and for the ring afterwards.

So all the slices are equally large, and then the volumes are equal too ([A third of it](lesson:vol-03)). Half a ball is as large as the cylinder without the cone. The cone is a third of the cylinder, so two thirds are left.

## A whole ball

The cylinder's floor is π times the radius times the radius, and its height is the radius once more. Half a ball is two thirds of that. So a whole ball is four thirds of it: $4/3$ times π times $r × r × r$.

A football has a radius of about 11 centimetres:

```keys A01 entry=alg
4 ÷ 3 × GOLD π × 11 × 11 × 11 ENTER
```

```keys A01 entry=rpn
4 ENTER 3 ÷ GOLD π × 11 × 11 × 11 ×
```

The screen shows <disp v="A01" e="alg">5,575.2798</disp><disp v="A01" e="rpn">≈5,575.2798</disp>, so about 5575 cubic centimetres. That is a little more than 5 and a half litres.

```item VO4T1
prompt: A ball has a radius of 30 centimetres. Its volume is how many times π cubic centimetres?
operands: 30
topics: ball-volume
twin: A01
answer: type
calculator: no
slip: VO4T1A | only half of the ball | That is half a ball, two thirds of the cylinder. How much is the whole one?
slip: VO4T1B | the radius only twice | A volume needs three lengths. Take the radius three times.
slip: VO4T1C | the diameter for the radius | The radius goes only from the middle to the skin.
```

## The skin

Now the paint. Think of the ball as made of very many thin pyramids. All their tips are in the middle of the ball, and their floors lie side by side and make the skin. Each one is as high as the radius.

Each pyramid is a third of its floor times its height. So all of them together are a third of the whole skin times the radius. And together they are the ball, $4/3$ times π times $r × r × r$. With s for the skin:

$s × r ÷ 3 = 4 × π × r × r × r ÷ 3$

Leave out the third and one r on both sides, and the skin is left: 4 times π times $r × r$. That is as large as four circles as wide as the ball.

This is a reason, and not yet a proof, because the little floors aren't quite flat. The smaller they are, the less that matters.

The buoy is 1.2 metres across, so its radius is 0.6 metres:

```keys B01 entry=alg
4 × GOLD π × 0.6 × 0.6 ENTER
```

```keys B01 entry=rpn
4 GOLD π × 0.6 × 0.6 ×
```

The screen shows <disp v="B01" e="alg">4.5239</disp><disp v="B01" e="rpn">≈4.5239</disp>, so about 4.5 square metres. If a litre of paint is enough for 10 square metres, one coat needs a little less than half a litre.

```why
ask: From every side the buoy looks like one circle. Why isn't its skin just one circle for the front and one for the back?
because: The front isn't flat. It bulges towards you, so there is more of it than you see. The front alone is twice as large as the circle you see, and so is the back. That makes 4 circles.
```

Test it with your orange. Put it on paper, draw round its widest part, and make four such circles. Then peel it, and lay the pieces of peel into the circles, close together. They fill about four.

```item VO4T2
prompt: A ball has a radius of 7 centimetres. Its surface is how many times π square centimetres?
operands: 7
topics: ball-surface
twin: B01
answer: type
calculator: no
slip: VO4T2A | only one circle | That is a cut through the middle. The skin is as large as four of those circles.
slip: VO4T2B | the diameter for the radius | The radius goes only from the middle to the skin.
slip: VO4T2C | two circles | That is the front only. The back is just as large.
```

## Archimedes' tomb

Put the football into a cylinder that it just fits into. The cylinder is 22 centimetres high, because the ball is 22 centimetres across. Which part of it does the ball fill? Cut both in the middle. Each half of the ball fills two thirds of its half of the cylinder, as you saw above. So the whole ball fills two thirds of the whole cylinder:

```keys C01 entry=alg
2 ÷ 3 × GOLD π × 11 × 11 × 22 ENTER
```

```keys C01 entry=rpn
2 ENTER 3 ÷ GOLD π × 11 × 11 × 22 ×
```

The screen shows <disp v="C01" e="alg">5,575.2798</disp><disp v="C01" e="rpn">≈5,575.2798</disp>, the football's volume once more.

It's the same with the surface, if you count the cylinder's lid and floor too. Its side is as long as the way round, 2 times π times r, and $2 × r$ high. That is 4 times π times $r × r$, as large as four circles, and lid and floor are two more. The ball has four of these six, and that is two thirds again.

Archimedes found this out more than 2200 years ago, in Syracuse. Plutarch tells that he asked his friends to put the two solids on his tomb. More than a hundred years later the Roman Cicero looked for the tomb. Nobody in the town knew where it was. Among the thorns he saw a small column "with the figure of a sphere and a cylinder upon it". (Cicero, Tusculan Disputations, book 5, in C. D. Yonge's translation. A sphere is a ball.)

```item VO4T3
prompt: A ball just fits into a cylinder, and touches it at the top, at the bottom and all round. The cylinder holds 750 cubic centimetres. How many cubic centimetres is the ball?
operands: 750
topics: ball-in-cylinder
twin: C01
answer: type
calculator: no
slip: VO4T3A | the part that stays empty | That is the space round the ball. The ball fills the rest.
slip: VO4T3B | half of it | The ball fills more than half of the cylinder.
```

## Exercises

1. A bowl is half a ball, and inside it has a radius of 12 centimetres. How many litres does it hold?
2. Three tennis balls just fit into a tube, one on top of the other. Which part of the tube is air?
3. The Earth is nearly a ball, with a radius of about 6371 kilometres. How large is its surface?

## Answers

1. Half a ball is two thirds of π times $r × r × r$:

   ```keys E01 entry=alg
   2 ÷ 3 × GOLD π × 12 × 12 × 12 ENTER
   ```

   ```keys E01 entry=rpn
   2 ENTER 3 ÷ GOLD π × 12 × 12 × 12 ×
   ```

   The screen shows <disp v="E01" e="alg">3,619.1147</disp><disp v="E01" e="rpn">≈3,619.1147</disp>, so about 3.6 litres.

2. Cut the tube, in your mind, into three equal pieces, with one ball in each. A ball fills two thirds of its piece. So a third of each piece is air, and that is a third of the whole tube. You didn't need the size of the balls.

3. The skin is 4 times π times $r × r$:

   ```keys E03 entry=alg
   4 × GOLD π × 6371 × 6371 ENTER
   ```

   ```keys E03 entry=rpn
   4 GOLD π × 6371 × 6371 ×
   ```

   The screen shows <disp v="E03" e="alg">510,064,471.9098</disp><disp v="E03" e="rpn">≈510,064,471.9098</disp>, so about 510 million square kilometres. The radius is a rounded number, so the last figures mean nothing.

## Mixed review

```item VO4M1
prompt: A pyramid has a square floor with sides of 18 metres, and its tip is above the middle of the floor. From the middle of a side up the slope to the tip it is 15 metres. How many metres high is the pyramid?
operands: 18, 15
topics: pyramid-height
answer: type
calculator: no
slip: VO4M1A | the lengths subtracted | Half of the width, the height and the slope make a right triangle. Work with the squares on its sides.
slip: VO4M1B | the root forgotten | That is the height times itself. Which number times itself is it?
```

```item VO4M2
prompt: A cylinder has a radius of 5 centimetres and a height of 9. Its whole surface, with lid and floor, is how many times π square centimetres?
operands: 5, 9
topics: cylinder-surface
answer: type
calculator: no
slip: VO4M2A | lid and floor forgotten | That is only the side. A circle at the top and one at the bottom belong to it as well.
slip: VO4M2B | only one circle | The lid is there. What about the floor?
```

```item VO4M3
prompt: Into a tank run 180 litres. Its floor is 0.4 square metres large. How many centimetres high does the water stand?
operands: 180, 0.4
topics: height-from-volume
answer: type
calculator: no
slip: VO4M3A | metres and not centimetres | That is the height in metres. A metre has 100 centimetres.
slip: VO4M3B | litres divided by the floor | Those are millimetres, because a litre on a square metre stands 1 millimetre high.
```

```item VO4M4
prompt: Solve $8x − 9 = 3x + 56$.
topics: letter-and-numbers
answer: type
calculator: no
slip: VO4M4A | the 9 taken away on the right | Add 9 on both sides. Then $5x = 65$.
```
