---
id: vol-03
title: A third of it
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers short-side circumference slice-area area-scale box-volume litre prism-volume box-surface cylinder-side cylinder-volume
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# A third of it

<voice v="story">A ship has unloaded sand on Gullhaven's quay. The heap is a cone, 6.4 metres across and 2.1 metres high. Corwen is asked how many cubic metres it is.</voice><voice v="plain">A ship has unloaded sand on a quay. The heap is a cone, 6.4 metres across and 2.1 metres high. How many cubic metres is it?</voice>
If the heap went straight up, it would be a cylinder, and you could work it out. But it runs to a point. Is it half of the cylinder? Write down what you think.

## From before

```item VO3F1
prompt: The area of a figure is 20 square centimetres. All its lengths become half as long. How many square centimetres is its area then?
operands: 20
topics: area-scale
answer: type
calculator: no
slip: VO3F1A | halved only once | The figure is half as long, and half as wide too.
```

```item VO3F2
prompt: A cylinder has a radius of 4 centimetres and a height of 5. Its volume is how many times π cubic centimetres?
operands: 4, 5
topics: cylinder-volume
answer: type
calculator: no
slip: VO3F2A | the radius only once | The floor is a circle, and its area is π times the radius times the radius.
slip: VO3F2B | the side | That is the label. The volume is the floor times the height.
```

## Before you start

You can check this lesson with rice. Roll a cone from stiff paper, and a tube that is as wide and as high as the cone. Fill the cone, and pour it into the tube. How often?

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Three from one cube

Here is a cube. Take it apart:

```widget W01 three-pyramids
apart: no
move: on
```

Choose one corner of the cube. Three faces meet there, and three don't. Join the corner to each of the three faces that don't. That makes three pyramids, and together they fill the whole cube.

All three are equal. Each has a whole face of the cube for its floor, and its tip is the chosen corner. Turn the cube about the line from that corner to the opposite one, and each pyramid moves to the place of the next.

So one of them is a third of the cube. Its floor is a face of the cube, and it is as high as the cube. So its volume is a third of its floor times its height.

## Slice by slice

That was one special pyramid. For all the others we need a new idea.

Pile up some coins, and then push the pile so that it leans. It looks different, but it's still the same coins. Now make two piles of thin slices. In one pile the slices are round, and in the other they are square. But each round slice is as large as the square one beside it, and as thick. Then the two piles hold equally much, although they look quite different.

If two solids are equally high, and at every height their slices are equally large, then their volumes are equal. We take that as given here. It is called Cavalieri's principle, after an Italian mathematician.

## Every pyramid and every cone

Cut a pyramid halfway between tip and floor. The slice has the shape of the floor, but it is only half as long and half as wide. So its area is a quarter of the floor ([Twice as long, four times as large](lesson:sim-03)). At a third of the way down from the tip, it's a ninth of the floor. The shape of the floor doesn't count, and neither does the place above which the tip stands.

- So take any pyramid, and beside it one from a cube whose face is as large as its floor. If they are equally high, all their slices are equally large. So the volumes are equal: a third of the floor times the height.
- If your pyramid is twice as high as that one, every slice is twice as thick. Then the volume is twice as large, and so is the height. It's the same with every other height, so the rule stays: a third of the floor times the height.
- A cone is a pyramid with a round floor. Its slices are circles, and they shrink in the same way.

Back to the heap of sand. It is 6.4 metres across, so its radius is 3.2 metres:

```keys A01 entry=alg
GOLD π × 3.2 × 3.2 × 2.1 ÷ 3 ENTER
```

```keys A01 entry=rpn
GOLD π 3.2 × 3.2 × 2.1 × 3 ÷
```

The screen shows <disp v="A01" e="alg">22.5189</disp><disp v="A01" e="rpn">≈22.5189</disp>, so about 22.5 cubic metres.

```why
ask: From the side a cone looks like a triangle, and a triangle is half of its rectangle. Why isn't a cone half of its cylinder?
because: A triangle gets narrower in one direction only. A cone gets narrower to the left and right, and to the front and back as well. So less of it is left near the tip.
```

```item VO3T1
prompt: A cone has a radius of 6 centimetres and a height of 8. Its volume is how many times π cubic centimetres?
operands: 6, 8
topics: cone-volume
twin: A01
answer: type
calculator: no
slip: VO3T1A | the third forgotten | That is the whole cylinder. The cone is a third of it.
slip: VO3T1B | a half in place of a third | Three such cones fill the cylinder, and not two.
```

## The Great Pyramid

The largest pyramid in Egypt has a square floor. When it was built, it was 230.3 metres wide and 146.6 metres high. (The outer stones are gone, and today it's lower.) How much stone is that?

```keys B01 entry=alg
230.3 × 230.3 × 146.6 ÷ 3 ENTER
```

```keys B01 entry=rpn
230.3 ENTER 230.3 × 146.6 × 3 ÷
```

The screen shows <disp v="B01" e="alg">2,591,794.6647</disp><disp v="B01" e="rpn">≈2,591,794.6647</disp>, so about 2.6 million cubic metres.

```item VO3T2
prompt: A pyramid has a square floor with sides of 12 metres, and it is 5 metres high. How many cubic metres is its volume?
operands: 12, 5
topics: pyramid-volume
twin: B01
answer: type
calculator: no
slip: VO3T2A | the third forgotten | That is the box around it. The pyramid is a third of the box.
slip: VO3T2B | a half in place of a third | Three such pyramids are as large as the box, and not two.
```

But how do you measure the height of a pyramid? You can't put a tape through the stone. You can measure up the slope, from the middle of one side to the tip. For the Great Pyramid that was 186.4 metres. The height, half of the width and the slope make a right triangle, and the slope is its hypotenuse. Half of the width is 115.15 metres:

```keys C01 entry=alg
√x 186.4 × 186.4 − 115.15 × 115.15 ENTER
```

```keys C01 entry=rpn
186.4 ENTER 186.4 × 115.15 ENTER 115.15 × − √x
```

The screen shows <disp v="C01" e="alg">146.5791</disp><disp v="C01" e="rpn">≈146.5791</disp>, so about 146.6 metres.

```item VO3T3
prompt: A pyramid has a square floor with sides of 16 metres. From the middle of a side up the slope to the tip it is 17 metres. How many metres high is the pyramid?
operands: 16, 17
topics: pyramid-height
twin: C01
answer: type
calculator: no
slip: VO3T3A | the lengths subtracted | Half of the width, the height and the slope make a right triangle. Work with the squares on its sides.
slip: VO3T3B | the root forgotten | That is the height times itself. Which number times itself is it?
```

## Exercises

1. A cone is cut out of a wooden cylinder. It has the same floor and the same height. Which part of the wood is left?
2. A pyramid has a rectangular floor, 3 metres long and 4 wide. It is 5 metres high, and its tip stands straight above one corner of the floor. How large is it?
3. A paper cone has a radius of 6 centimetres, and from the edge up the slope to the tip it is 10 centimetres. Cut it open along the slope and lay it flat. What shape is it, and how large is it?

## Answers

1. The cone is a third of the cylinder, so two thirds are left.

2. The floor is 12 square metres. A third of 12 times 5 is 20, so 20 cubic metres. Where the tip stands doesn't count.

3. It is a slice of a circle. The radius of that circle is the slope, 10 centimetres, and the slice's arc is the way round the cone, 2 times π times 6. A slice is half of its arc times the radius, just as the whole circle is half of the way round times the radius. Half of the arc is π times 6:

   ```keys E03 entry=alg
   GOLD π × 6 × 10 ENTER
   ```

   ```keys E03 entry=rpn
   GOLD π 6 × 10 ×
   ```

   The screen shows <disp v="E03" e="alg">188.4956</disp><disp v="E03" e="rpn">≈188.4956</disp>, so about 188 square centimetres of paper.

## Mixed review

```item VO3M1
prompt: A cylinder has a radius of 7 centimetres and a height of 4. Its side, without lid and floor, is how many times π square centimetres?
operands: 7, 4
topics: cylinder-side
answer: type
calculator: no
slip: VO3M1A | the radius for the diameter | The way round is π times the way across. How long is the way across?
slip: VO3M1B | the volume | That is what the cylinder holds. The side is a rectangle: the way round times the height.
```

```item VO3M2
prompt: A box is 6 centimetres long, 4 wide and 3 high. How many square centimetres is its whole surface?
operands: 6, 4, 3
topics: box-surface
answer: type
calculator: no
slip: VO3M2A | only three of the six | That is one of each kind. Every rectangle has a twin on the other side.
slip: VO3M2B | the volume | That is what the box holds, in cubic centimetres. The surface is made of six rectangles.
```

```item VO3M3
prompt: A crate is 70 centimetres long, 40 wide and 30 high inside. How many litres does it hold?
operands: 70, 40, 30
topics: litre
answer: type
calculator: no
slip: VO3M3A | cubic centimetres and not litres | Those are cubic centimetres. A litre has 1000 of them.
slip: VO3M3B | divided by 100 | A litre fits into a cube with sides of 10 centimetres. How many cubic centimetres is that?
```

```item VO3M4
prompt: Solve $8x − 7 = 3x + 48$.
topics: letter-and-numbers
answer: type
calculator: no
slip: VO3M4A | the 7 taken away on the right | Add 7 on both sides. Then $5x = 55$.
```
