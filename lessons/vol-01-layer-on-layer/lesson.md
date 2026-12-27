---
id: vol-01
title: Layer on layer
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers area-squares area-units triangle-area trapezoid-area circle-area area-scale height-from-parts
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Layer on layer

<voice v="story">Under the market place in Gullhaven lies an old cistern, a small room full of rainwater. Corwen has measured it with a pole: 2.4 metres long, 1.5 metres wide, and the water is 1.2 metres deep.</voice><voice v="plain">A cistern is a room full of rainwater. This one is 2.4 metres long and 1.5 metres wide, and the water is 1.2 metres deep.</voice>
How many litres is that? Guess first, and write your guess down.

## From before

```item VO1F1
prompt: How many square metres is the area of a triangle with a base of 7 metres and a height of 6?
operands: 7, 6
topics: triangle-area
answer: type
calculator: no
slip: VO1F1A | the half forgotten | That is the rectangle around it. The triangle is half of that.
```

```item VO1F2
prompt: How many square centimetres are 3 square metres?
operands: 3
topics: area-units
answer: type
calculator: no
slip: VO1F2A | one side only | A metre has 100 centimetres. A square metre is 100 centimetres long and 100 wide.
```

## Before you start

Put a milk carton of 1 litre on the table, so that you can see how large a litre is.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Cubes in a box

You measured areas with squares. For the inside of a box you need cubes. Put them into this one, layer by layer:

```widget W01 layers
long: 5
wide: 3
high: 4
up: 1
move: on
```

On the floor there is room for 5 times 3 cubes. That makes one layer of 15. The box is 4 cubes high, so 4 layers go into it, and that is 60 cubes.

So a box holds its length times its width times its height. That is its volume. If you measure in centimetres, the cubes have sides of 1 centimetre, and you count cubic centimetres. If you measure in metres, you count cubic metres.

And if the sides aren't whole numbers? Then take smaller cubes, as you took smaller squares for the areas. The rule stays the same. Here is the water in the cistern:

```keys A01 entry=alg
2.4 × 1.5 × 1.2 ENTER
```

```keys A01 entry=rpn
2.4 ENTER 1.5 × 1.2 ×
```

The screen shows <disp v="A01">4.3200</disp>, so 4.32 cubic metres.

```item VO1T1
prompt: A sandpit is 2.5 metres long and 1.6 metres wide. The sand in it is 0.3 metres deep. How many cubic metres of sand is that?
operands: 2.5, 1.6, 0.3
topics: box-volume
twin: A01
answer: type
calculator: no
slip: VO1T1A | added | Count layers: the floor has 4 square metres. How many cubic metres would a whole metre of sand be?
slip: VO1T1B | only the floor | That is the floor, in square metres. How deep is the sand?
```

## A litre

A litre is as much as fits into a cube 10 centimetres long, 10 wide and 10 high. So it is 1000 cubic centimetres.

How many of those cubes fit into a cubic metre? A metre is 10 of them long, 10 wide and 10 high. So that is 1000 litres too. A cubic metre holds 1000 litres, and a litre holds 1000 cubic centimetres. The cistern holds 4.32 times 1000, and that is 4320 litres. You can count them too: the water is 24 of these cubes long, 15 wide and 12 deep, and 24 times 15 times 12 is 4320. A litre of water weighs about a kilogram, so the water weighs more than 4 tonnes. Was your guess near it?

For smaller things measure in centimetres, and divide by 1000 at the end. An aquarium is 60 centimetres long and 30 wide, and the water in it is 35 centimetres deep:

```keys B01 entry=alg
60 × 30 × 35 ÷ 1000 ENTER
```

```keys B01 entry=rpn
60 ENTER 30 × 35 × 1000 ÷
```

The screen shows <disp v="B01">63.0000</disp>, so 63 litres. The 1000 are the cubes in one litre, 10 by 10 by 10.

```why
ask: The litre cube is only 10 centimetres long. Why do you divide by 1000, and not by 10?
because: The 10 centimetres are only one edge. The litre cube is also 10 wide and 10 high, so it holds 10 times 10 times 10 of the small cubes.
```

```item VO1T2
prompt: Another aquarium is 80 centimetres long and 35 wide, and the water in it is 40 centimetres deep. How many litres of water is that?
operands: 80, 35, 40
topics: litre
twin: B01
answer: type
calculator: no
slip: VO1T2A | cubic centimetres and not litres | Those are cubic centimetres. A litre has 1000 of them.
slip: VO1T2B | divided by 100 | A litre fits into a cube with sides of 10 centimetres. How many cubic centimetres is that?
```

## Any floor will do

A tent is 3.5 metres long. In front it's a triangle, 2.4 metres wide and 1.7 high. There is no box in sight. But tip the tent up in your mind, so that it stands on its triangle. Now its floor is the triangle, and it goes straight up for 3.5 metres.

Fill it with layers, each 1 metre high. Over every square on the floor stands one cube, and over a piece of a square stands the same piece of a cube. So a layer holds as many cubic metres as the floor has square metres. And the number of layers is the height. Here those are three layers and a half one, and half a layer holds half as much. So it's the floor times the height again, for any floor. If the floor has straight edges, such a solid is called a prism.

The triangle is half of 2.4 times 1.7:

```keys C01 entry=alg
2.4 × 1.7 ÷ 2 × 3.5 ENTER
```

```keys C01 entry=rpn
2.4 ENTER 1.7 × 2 ÷ 3.5 ×
```

The screen shows <disp v="C01">7.1400</disp>, so there are about 7 cubic metres of air in the tent.

```item VO1T3
prompt: A piece of cheese is 11 centimetres high. Its floor is a triangle, 4 centimetres wide and 9 long, measured at a right angle to each other. How many cubic centimetres of cheese is that?
operands: 11, 4, 9
topics: prism-volume
twin: C01
answer: type
calculator: no
slip: VO1T3A | the half of the triangle forgotten | That is a box. The floor is a triangle, so it's half as large.
slip: VO1T3B | the height added | Each layer of 1 centimetre holds 18 cubic centimetres. How many layers are there?
```

## How high does it stand?

It rains, and 500 litres run into an empty tank. Its floor is 0.8 square metres large. How high does the water stand?

500 litres are half a cubic metre. The floor times the height is the volume, so the volume divided by the floor is the height:

```keys D01 entry=alg
500 ÷ 1000 ÷ 0.8 ENTER
```

```keys D01 entry=rpn
500 ENTER 1000 ÷ 0.8 ÷
```

The screen shows <disp v="D01">0.6250</disp>, so 0.625 metres. That is 62.5 centimetres.

```item VO1T4
prompt: Into another tank run 360 litres. Its floor is 1.2 square metres large. How many centimetres high does the water stand?
operands: 360, 1.2
topics: height-from-volume
twin: D01
answer: type
calculator: no
slip: VO1T4A | metres and not centimetres | That is the height in metres. A metre has 100 centimetres.
slip: VO1T4B | litres divided by the floor | A litre isn't a cubic metre. Turn the litres into cubic metres first.
```

Weather reports use that. One litre is a thousandth of a cubic metre. On a floor of one square metre it stands a thousandth of a metre high, and that is 1 millimetre. So 20 millimetres of rain are 20 litres on every square metre.

## Exercises

1. The roof of a house covers 90 square metres of ground. It rains 12 millimetres. How many litres of water run off the roof?
2. A swimming pool is 25 metres long and 10 wide. It is 1 metre deep at one end and 2 metres at the other, and its floor slopes evenly. How much water does it hold?
3. An aquarium is 40 centimetres long and 25 wide. You put a stone in, and it is quite under water. The water rises by 2.5 centimetres. How large is the stone?

## Answers

1. 12 millimetres are 12 litres on every square metre. So 90 times 12, and that is 1080 litres, more than a cubic metre.

2. Tip the pool on its long side. Then its floor is a trapezoid, with parallel sides of 1 and 2 metres, 25 metres apart. And it is 10 metres high:

   ```keys E02 entry=alg
   () 1 + 2 ▶ × 25 ÷ 2 × 10 ENTER
   ```

   ```keys E02 entry=rpn
   1 ENTER 2 + 25 × 2 ÷ 10 ×
   ```

   The screen shows <disp v="E02">375.0000</disp>, so 375 cubic metres.

3. The stone pushes away as much water as it is large. That water is a layer, 2.5 centimetres high:

   ```keys E03 entry=alg
   40 × 25 × 2.5 ENTER
   ```

   ```keys E03 entry=rpn
   40 ENTER 25 × 2.5 ×
   ```

   The screen shows <disp v="E03">2,500.0000</disp>, so 2500 cubic centimetres, or two and a half litres. In this way you can measure things that no rule fits.

## Mixed review

```item VO1M1
prompt: The area of a figure is 8 square centimetres. All its lengths become 2.5 times as long. How many square centimetres is its area then?
operands: 8, 2.5
topics: area-scale
answer: type
calculator: no
slip: VO1M1A | multiplied only once | The figure is 2.5 times as long, and 2.5 times as wide too.
```

```item VO1M2
prompt: The height on the hypotenuse of a right triangle cuts it into parts of 8 and 50 centimetres. How many centimetres long is the height?
operands: 8, 50
topics: height-from-parts
answer: type
calculator: no
slip: VO1M2A | the root forgotten | That is the height times itself. Which number times itself is it?
slip: VO1M2B | halfway between the parts | That is half of 8 and 50 together. But the ratios are equal, and not the differences.
```

```item VO1M3
prompt: A circle is 24 centimetres across. Its area is how many times π square centimetres?
operands: 24
topics: circle-area
answer: type
calculator: no
slip: VO1M3A | the diameter for the radius | 24 is the way across. How long is the radius?
slip: VO1M3B | the circumference | That is the way round. The area is the radius times itself, times π.
```

```item VO1M4
prompt: Solve $9x + 4 = 6x + 37$.
topics: letter-and-numbers
answer: type
calculator: no
slip: VO1M4A | the 4 given to the wrong side | Take away 4 on both sides. Then $3x = 33$.
```
