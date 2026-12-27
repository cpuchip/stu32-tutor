---
id: vol-05
title: Eight times as heavy
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers scale-factor map-scale area-scale scale-from-area box-volume litre prism-volume height-from-volume box-surface cylinder-side cylinder-volume cone-volume pyramid-volume ball-volume ball-surface ball-in-cylinder
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Eight times as heavy

<voice v="story">Corwen has made a gull out of clay, solid all through. It weighs 0.4 kilograms. Now Gullhaven's harbour office wants one just like it, but 1.5 times as high.</voice><voice v="plain">You have made a gull out of clay, solid all through. It weighs 0.4 kilograms. Now a friend wants one just like it, but 1.5 times as high.</voice>
How much clay does the new gull need? Guess first, and write your guess down.

## From before

```item VO5F1
prompt: Every length of a figure becomes 5 times as long. Its area was 3 square centimetres. How many square centimetres is it now?
operands: 5, 3
topics: area-scale
answer: type
calculator: no
slip: VO5F1A | multiplied only once | The figure is 5 times as long, and 5 times as wide too.
```

```item VO5F2
prompt: A ball has a radius of 11 centimetres. Its surface is how many times π square centimetres?
operands: 11
topics: ball-surface
answer: type
calculator: no
slip: VO5F2A | only one circle | That is a cut through the middle. The skin is as large as four of those circles.
slip: VO5F2B | the diameter for the radius | The radius goes only from the middle to the skin.
```

## Before you start

If you have small cubes, for example dice or lumps of sugar, take 27 of them.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Longer, wider and higher

Make the cube's sides twice as long, and then 3 times:

```widget W01 cubes
times: 1
move: on
```

With sides twice as long it is made of 8 small cubes, and with sides 3 times as long of 27. It gets longer, wider and higher, and each of the three counts.

It isn't only so with cubes. Think of the gull as made of tiny cubes. If every length becomes 1.5 times as long, every tiny cube becomes 1.5 times as long, 1.5 times as wide and 1.5 times as high. So every one of them, and with them the whole gull, becomes $1.5 × 1.5 × 1.5$ times as large. It's the same clay and solid again, so it also weighs that many times as much:

```keys A01 entry=alg
0.4 × 1.5 × 1.5 × 1.5 ENTER
```

```keys A01 entry=rpn
0.4 ENTER 1.5 × 1.5 × 1.5 ×
```

The screen shows <disp v="A01">1.3500</disp>, so 1.35 kilograms. That is more than 3 times as much clay for a gull that is only half as high again. How near was your guess?

```why
ask: The new gull is 1.5 times as high. Why isn't it enough to take 1.5 times as much clay?
because: Then only the height could grow, and you'd get a thin, stretched gull. To keep its shape, it must also become 1.5 times as long and 1.5 times as wide.
```

```item VO5T1
prompt: A clay horse weighs 3 kilograms. You make another one from the same clay, solid all through like the first. It has the same shape, and every length is twice as long. How many kilograms does it weigh?
operands: 3
topics: volume-scale
twin: A01
answer: type
calculator: no
slip: VO5T1A | multiplied only once | It becomes twice as long, but also twice as wide and twice as high.
slip: VO5T1B | multiplied only twice | That is right for an area. A solid grows in three directions.
slip: VO5T1C | 3 times the factor | Twice as long, twice as wide and twice as high: that is 2 times 2 times 2, and not 2 and 2 and 2.
```

## And back

A cube holds one litre. How long must the sides of a cube be that holds two? You need a number n with $n × n × n = 2$.

You can find it by trying. With 1.2 you get 1.728, and that is too small. With 1.3 you get 2.197, and that is too large. It's somewhere between, and a little nearer to 1.3:

```keys B01 entry=alg
1.26 × 1.26 × 1.26 ENTER
```

```keys B01 entry=rpn
1.26 ENTER 1.26 × 1.26 ×
```

The screen shows <disp v="B01" e="alg">2.0004</disp><disp v="B01" e="rpn">≈2.0004</disp>. So the sides must be about 1.26 times as long: 12.6 centimetres, where the litre has 10. A cube that holds twice as much looks only a little larger. (The calculator also has a key for this, see [Powers and roots](lesson:num-03).)

```item VO5T2
prompt: Two boxes have the same shape. One holds 64 times as much as the other. How many times as long are its sides?
topics: scale-from-volume
twin: B01
answer: type
calculator: no
slip: VO5T2A | a number that gives 64 when multiplied by itself only twice over | $8 × 8 = 64$ is right for areas. Here you need a number that you take three times.
slip: VO5T2B | half of it | With sides 32 times as long, the box would hold 32 times 32 times 32 times as much.
```

## The glass that is nearly empty

A glass has the shape of a cone, with its tip at the bottom. Full, it holds 120 millilitres. You fill it to half of its height. How much is in it?

The juice is a cone too, and it has the same shape as the whole glass, but every length is half as long:

```keys C01 entry=alg
120 × 0.5 × 0.5 × 0.5 ENTER
```

```keys C01 entry=rpn
120 ENTER 0.5 × 0.5 × 0.5 ×
```

The screen shows <disp v="C01">15.0000</disp>, so 15 millilitres. That is only an eighth of the glass. If you'd like half of the juice, the glass must be filled to about four fifths of its height, because $0.8 × 0.8 × 0.8 = 0.512$.

```item VO5T3
prompt: A cup has the shape of a cone, with its tip at the bottom. Full, it holds 270 millilitres. You fill it to a third of its height. How many millilitres are in it?
operands: 270
topics: part-of-a-cone
twin: C01
answer: type
calculator: no
slip: VO5T3A | a third of the cup | The water is a third as high, but it's also narrower than the cup, in both directions.
slip: VO5T3B | a third only twice | That is right for an area. The water is a third as long, as wide and as high.
```

## More skin for less inside

A block of ice is a cube with edges of 8 centimetres. Its surface is 6 times 64, and that is 384 square centimetres. You break it into 8 equal cubes, with edges of 4 centimetres. It's still the same ice, but how much surface does it have now?

```keys D01 entry=alg
8 × 6 × 4 × 4 ENTER
```

```keys D01 entry=rpn
8 ENTER 6 × 4 × 4 ×
```

The screen shows <disp v="D01">768.0000</disp>, twice as many square centimetres as before. Ice melts from outside, and so the small pieces melt faster.

It's the same with every shape. If the lengths become half as long, the surface becomes a quarter, but the volume an eighth. So a small thing has much skin for the little that is in it. That is why a mouse cools down faster than a horse, and why potatoes cut into small pieces are cooked sooner.

```item VO5T4
prompt: A cube of cheese has edges of 10 centimetres. You cut it into 8 equal cubes. How many square centimetres is the surface of all 8 together?
operands: 10, 8
topics: surface-and-volume
twin: D01
answer: type
calculator: no
slip: VO5T4A | the surface of the whole cube | Every cut makes two new faces. How large is the surface of one small cube?
slip: VO5T4B | only one of the 8 | That is the surface of one small cube. There are 8 of them.
```

You have worked out all these volumes step by step. If you'd like to type a formula once and use it again, see [Solving a formula for any letter](lesson:eq-02) and [Functions as programs](lesson:fn-01).

## Exercises

1. A model of a ship is built to the scale 1 : 20. The hold of the real ship has room for 160 cubic metres. How many litres go into the model's hold?
2. One orange is 10 centimetres across and costs 90 cents. Another one is 8 centimetres across and costs 50 cents. Which one gives you more orange for your money?
3. In a story there is a giant. He is built just like a man, but he is 10 times as high. Why would his bones break?

## Answers

1. Every length in the model is a twentieth, so you divide by 20 three times:

   ```keys E01 entry=alg
   160 ÷ 20 ÷ 20 ÷ 20 ENTER
   ```

   ```keys E01 entry=rpn
   160 ENTER 20 ÷ 20 ÷ 20 ÷
   ```

   The screen shows <disp v="E01">0.0200</disp>, so 0.02 cubic metres. A cubic metre has 1000 litres, so that is 20 litres.

2. The large one is $10 ÷ 8 = 1.25$ times as wide:

   ```keys E02 entry=alg
   1.25 × 1.25 × 1.25 ENTER
   ```

   ```keys E02 entry=rpn
   1.25 ENTER 1.25 × 1.25 ×
   ```

   The screen shows <disp v="E02" e="alg">1.9531</disp><disp v="E02" e="rpn">≈1.9531</disp>, so there is almost twice as much in it. But it costs only $90 ÷ 50 = 1.8$ times as much. So the large one gives you a little more for your money.

3. He is 10 times as high, as wide and as thick, so he weighs 1000 times as much as the man. But how much a bone can carry depends on how large a cut straight across it is. That cut is an area, and it's only 100 times as large. So every square centimetre of bone has to carry 10 times as much. That's why an elephant isn't built like a large mouse: its legs are much thicker for its height.

## Mixed review

```item VO5M1
prompt: A ball just fits into a cylinder, and touches it at the top, at the bottom and all round. The cylinder holds 420 cubic centimetres. How many cubic centimetres is the ball?
operands: 420
topics: ball-in-cylinder
answer: type
calculator: no
slip: VO5M1A | the part that stays empty | That is the space round the ball. The ball fills the rest.
slip: VO5M1B | half of it | The ball fills more than half of the cylinder.
```

```item VO5M2
prompt: A cone has a radius of 4 centimetres and a height of 15. Its volume is how many times π cubic centimetres?
operands: 4, 15
topics: cone-volume
answer: type
calculator: no
slip: VO5M2A | the third forgotten | That is the whole cylinder. The cone is a third of it.
slip: VO5M2B | a half in place of a third | Three such cones fill the cylinder, and not two.
```

```item VO5M3
prompt: A box is 9 centimetres long, 4 wide and 2 high. How many square centimetres is its whole surface?
operands: 9, 4, 2
topics: box-surface
answer: type
calculator: no
slip: VO5M3A | only three of the six | That is one of each kind. Every rectangle has a twin on the other side.
slip: VO5M3B | the volume | That is what the box holds, in cubic centimetres. The surface is made of six rectangles.
```

```item VO5M4
prompt: Solve $9x − 7 = 4x + 63$.
topics: letter-and-numbers
answer: type
calculator: no
slip: VO5M4A | the 7 taken away on the right | Add 7 on both sides. Then $5x = 70$.
```

## Checkpoint

Questions on the whole unit.

```item CPG7A
prompt: A box is 5 metres long, 4 wide and 3.5 high. How many cubic metres is its volume?
operands: 5, 4, 3.5
topics: box-volume
answer: type
calculator: no
slip: CPG7A1 | the lengths added | How many cubes of 1 metre lie in one layer, and how many layers are there?
slip: CPG7A2 | the surface | That is the surface, in square metres. The volume counts the cubes inside.
```

```item CPG7B
prompt: A prism is 8 centimetres high. Its floor is a triangle with a base of 6 centimetres and a height of 5. How many cubic centimetres is its volume?
operands: 8, 6, 5
topics: prism-volume
answer: type
calculator: no
slip: CPG7B1 | the half of the triangle forgotten | That is a box. The floor is a triangle, so it's half as large.
```

```item CPG7C
prompt: Into a tank run 900 litres. Its floor is 1.5 square metres large. How many centimetres high does the water stand?
operands: 900, 1.5
topics: height-from-volume
answer: type
calculator: no
slip: CPG7C1 | metres and not centimetres | That is the height in metres. A metre has 100 centimetres.
slip: CPG7C2 | litres divided by the floor | Those are millimetres, because a litre on a square metre stands 1 millimetre high.
```

```item CPG7D
prompt: A cylinder has a radius of 3 centimetres and a height of 7. Its volume is how many times π cubic centimetres?
operands: 3, 7
topics: cylinder-volume
answer: type
calculator: no
slip: CPG7D1 | the radius only once | The floor is a circle, and its area is π times the radius times the radius.
slip: CPG7D2 | the side | That is the label. The volume is the floor times the height.
```

```item CPG7E
prompt: A cylinder has a radius of 4 centimetres and a height of 9. Its side, without lid and floor, is how many times π square centimetres?
operands: 4, 9
topics: cylinder-side
answer: type
calculator: no
slip: CPG7E1 | the radius for the diameter | The way round is π times the way across. How long is the way across?
slip: CPG7E2 | the volume | That is what the cylinder holds. The side is a rectangle: the way round times the height.
```

```item CPG7F
prompt: A pyramid has a square floor with sides of 9 metres, and it is 10 metres high. How many cubic metres is its volume?
operands: 9, 10
topics: pyramid-volume
answer: type
calculator: no
slip: CPG7F1 | the third forgotten | That is the box around it. The pyramid is a third of the box.
slip: CPG7F2 | a half in place of a third | Three such pyramids are as large as the box, and not two.
```

```item CPG7G
prompt: A ball has a radius of 9 centimetres. Its volume is how many times π cubic centimetres?
operands: 9
topics: ball-volume
answer: type
calculator: no
slip: CPG7G1 | only half of the ball | That is half a ball, two thirds of the cylinder. How much is the whole one?
slip: CPG7G2 | four thirds forgotten | That is $r × r × r$. The ball is four thirds of it, times π.
slip: CPG7G3 | the surface | That is the skin, as large as four circles. What does the ball hold?
```

```item CPG7H
prompt: A clay figure weighs 2 kilograms. Another one is made of the same clay, and both are solid all through. It has the same shape, but it is 3 times as high. How many kilograms does it weigh?
operands: 2, 3
topics: volume-scale
answer: type
calculator: no
slip: CPG7H1 | multiplied only once | It becomes 3 times as high, but also 3 times as long and 3 times as wide.
slip: CPG7H2 | multiplied only twice | That is right for an area. A solid grows in three directions.
```
