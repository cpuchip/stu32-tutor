---
id: vol-02
title: Unrolled
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers circumference circle-area shadow-height box-volume litre prism-volume height-from-volume
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Unrolled

<voice v="story">Corwen keeps her tea in a tin, and its paper label has come off. She wants to cut a new one that goes round exactly once.</voice><voice v="plain">The paper label has come off a tin, and you want to cut a new one that goes round exactly once.</voice>
A tin is round. But what shape is the paper before you put it on, and how long is it?

## From before

```item VO2F1
prompt: The radius of a circle is 8 centimetres. Its circumference is how many times π centimetres?
operands: 8
topics: circumference
answer: type
calculator: no
slip: VO2F1A | the radius for the diameter | 8 is only from the centre to the edge. How long is the way across?
slip: VO2F1B | the area | That is the radius times itself, for the area. The way round is π times the way across.
```

```item VO2F2
prompt: The radius of a circle is 9 centimetres. Its area is how many times π square centimetres?
operands: 9
topics: circle-area
answer: type
calculator: no
slip: VO2F2A | the circumference | That is the way round. The area is the radius times itself, times π.
```

## Before you start

Find a tin with a paper label that you may peel off, or roll a sheet of paper into a tube.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## A box laid flat

Start with something that has no curve. Cut a cardboard box open along some of its edges, and lay it flat:

```widget W01 unrolled
solid: box
long: 5
wide: 4
high: 3
open: no
marks: numbers
move: on
```

It is made of six rectangles, and there are two of each kind: floor and lid, front and back, left and right. All six together are the box's surface.

How much paper covers a parcel that is 40 centimetres long, 30 wide and 25 high? One floor, one front and one side, and all of it twice:

```keys A01 entry=alg
2 × () 40 × 30 + 40 × 25 + 30 × 25 ENTER
```

```keys A01 entry=rpn
40 ENTER 30 × 40 ENTER 25 × + 30 ENTER 25 × + 2 ×
```

The screen shows <disp v="A01">5,900.0000</disp>, so 5900 square centimetres. That is only the parcel itself. In real life the paper has to overlap, so take more.

```item VO2T1
prompt: A small box is 7 centimetres long, 5 wide and 2 high. How many square centimetres is its whole surface?
operands: 7, 5, 2
topics: box-surface
twin: A01
answer: type
calculator: no
slip: VO2T1A | only three of the six | That is one of each kind. Every rectangle has a twin on the other side.
slip: VO2T1B | the volume | That is what the box holds, in cubic centimetres. The surface is made of six rectangles.
```

## Peel the label off

Now the tin. Cut its label straight down and lay it flat. Then open the tin in the figure too:

```widget W02 unrolled
solid: tin
radius: 3.7
high: 10.8
open: no
marks: numbers
move: on
```

The label is a rectangle. It is as high as the tin, 10.8 centimetres. And it goes round exactly once, so it's as long as the way round the tin. That is 2 times π times the radius, 3.7 centimetres:

```keys B01 entry=alg
2 × GOLD π × 3.7 × 10.8 ENTER
```

```keys B01 entry=rpn
2 GOLD π × 3.7 × 10.8 ×
```

The screen shows <disp v="B01" e="alg">251.0761</disp><disp v="B01" e="rpn">≈251.0761</disp>, so about 251 square centimetres. The tin itself is only 7.4 centimetres across.

```why
ask: The tin is 7.4 centimetres across. Why isn't a label 7.4 centimetres long enough?
because: It has to go round, and not straight across. The way round is π times as long as the way across.
```

A solid like a tin, with a circle for its floor that goes straight up, is called a cylinder.

```item VO2T2
prompt: A cylinder has a radius of 5 centimetres and a height of 12. Its side, without lid and floor, is how many times π square centimetres?
operands: 5, 12
topics: cylinder-side
twin: B01
answer: type
calculator: no
slip: VO2T2A | the radius for the diameter | The way round is π times the way across. How long is the way across?
slip: VO2T2B | the volume | That is what the cylinder holds. The side is a rectangle: the way round times the height.
```

## With lid and floor

How much metal does the whole tin need? The side, and two circles. You could work out three areas and add them. But there is a shorter way.

You have cut a circle into thin slices and laid them side by side ([How large is a circle?](lesson:circ-02)). They made a strip half as long as the way round, and as high as the radius. Two circles make a strip as long as the whole way round. So lid and floor together are as large as a strip that is as long as the label and 3.7 centimetres high. Put it on top of the label, and you have one rectangle, 10.8 and 3.7 centimetres high:

```keys C01 entry=alg
2 × GOLD π × 3.7 × () 10.8 + 3.7 ENTER
```

```keys C01 entry=rpn
10.8 ENTER 3.7 + 2 × GOLD π × 3.7 ×
```

The screen shows <disp v="C01" e="alg">337.0929</disp><disp v="C01" e="rpn">≈337.0929</disp>, so about 337 square centimetres. Check it with three pieces: the side is about 251, and the two circles are about 86 together.

```item VO2T3
prompt: A cylinder has a radius of 3 centimetres and a height of 8. Its whole surface, with lid and floor, is how many times π square centimetres?
operands: 3, 8
topics: cylinder-surface
twin: C01
answer: type
calculator: no
slip: VO2T3A | lid and floor forgotten | That is only the side. A circle at the top and one at the bottom belong to it as well.
slip: VO2T3B | only one circle | The lid is there. What about the floor?
slip: VO2T3C | the strip twice as high | The strip is as long as the whole way round. So both circles together give it the height of one radius.
```

## How much is in it?

The inside goes as in the last lesson. The floor is a circle, and the tin goes straight up. So it's the circle's area times the height:

```keys D01 entry=alg
GOLD π × 3.7 × 3.7 × 10.8 ENTER
```

```keys D01 entry=rpn
GOLD π 3.7 × 3.7 × 10.8 ×
```

The screen shows <disp v="D01" e="alg">464.4908</disp><disp v="D01" e="rpn">≈464.4908</disp>, so about 464 cubic centimetres. That is a little less than half a litre.

```item VO2T4
prompt: A cylinder has a radius of 5 centimetres and a height of 6. Its volume is how many times π cubic centimetres?
operands: 5, 6
topics: cylinder-volume
twin: D01
answer: type
calculator: no
slip: VO2T4A | the radius only once | The floor is a circle, and its area is π times the radius times the radius.
slip: VO2T4B | the side | That is the label. The volume is the floor times the height.
```

## Exercises

1. A cube has edges of 6 centimetres. How large is its surface, and how large is its volume? What do you notice, and does it mean anything?
2. A garden hose is 20 metres long, and 1.2 centimetres wide inside. How much water is in it when it's full?
3. A sheet of paper is 30 centimetres long and 20 wide. You can roll it into a tube in two ways, a tall narrow one and a short wide one. Do both hold equally much?

## Answers

1. A face is 36 square centimetres, and there are six of them, so the surface is 216 square centimetres. The volume is 6 times 6 times 6, and that is 216 cubic centimetres. The number is the same, but squares aren't cubes. Measure the same cube in millimetres, and the two numbers are different.

2. The radius is 0.6 centimetres, and the hose is 2000 centimetres long. It is a long thin cylinder:

   ```keys E02 entry=alg
   GOLD π × 0.6 × 0.6 × 2000 ENTER
   ```

   ```keys E02 entry=rpn
   GOLD π 0.6 × 0.6 × 2000 ×
   ```

   The screen shows <disp v="E02" e="alg">2,261.9467</disp><disp v="E02" e="rpn">≈2,261.9467</disp>, so about 2.3 litres. In summer that is the water that comes out hot.

3. The radius is half of the way round, divided by π. And a circle's area is half of the way round times the radius. The wide tube has a way round of 30, so half of it is 15. Its radius is $15 ÷ π$, and its floor is $15 × 15 ÷ π$. It is 20 high:

   ```keys E03 entry=alg
   15 × 15 ÷ GOLD π × 20 ENTER
   ```

   ```keys E03 entry=rpn
   15 ENTER 15 × GOLD π ÷ 20 ×
   ```

   The screen shows <disp v="E03" e="alg">1,432.3945</disp><disp v="E03" e="rpn">≈1,432.3945</disp>. The tall one has a way round of 20, and it is 30 high:

   ```keys E04 entry=alg
   10 × 10 ÷ GOLD π × 30 ENTER
   ```

   ```keys E04 entry=rpn
   10 ENTER 10 × GOLD π ÷ 30 ×
   ```

   The screen shows <disp v="E04" e="alg">954.9297</disp><disp v="E04" e="rpn">≈954.9297</disp>. So the wide one holds one and a half times as much, from the same sheet. It is 1.5 times as wide, and that counts twice in the floor. The tall one is 1.5 times as high, and that counts only once. Try it with rice.

## Mixed review

```item VO2M1
prompt: A prism is 7 centimetres high. Its floor is a triangle with a base of 8 centimetres and a height of 5. How many cubic centimetres is its volume?
operands: 7, 8, 5
topics: prism-volume
answer: type
calculator: no
slip: VO2M1A | the half of the triangle forgotten | That is a box. The floor is a triangle, so it's half as large.
```

```item VO2M2
prompt: Into a tank run 240 litres. Its floor is 0.6 square metres large. How many centimetres high does the water stand?
operands: 240, 0.6
topics: height-from-volume
answer: type
calculator: no
slip: VO2M2A | metres and not centimetres | That is the height in metres. A metre has 100 centimetres.
slip: VO2M2B | litres divided by the floor | Those are millimetres, because a litre on a square metre stands 1 millimetre high.
```

```item VO2M3
prompt: A stick of 1.5 metres has a shadow of 2.4 metres. At the same time the shadow of a mast is 16 metres long. How many metres high is the mast?
operands: 1.5, 2.4, 16
topics: shadow-height
answer: type
calculator: no
slip: VO2M3A | the same difference | The stick is 0.9 metres shorter than its shadow. But it's the ratio that is equal, and not the difference.
```

```item VO2M4
prompt: Solve $11x − 9 = 7x + 23$.
topics: letter-and-numbers
answer: type
calculator: no
slip: VO2M4A | the 9 taken away on the right | Add 9 on both sides. Then $4x = 32$.
```
