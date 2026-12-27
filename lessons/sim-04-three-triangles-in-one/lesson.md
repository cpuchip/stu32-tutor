---
id: sim-04
title: Three triangles in one
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers equal-ratios square-root-meaning hypotenuse pythagoras-why angle-over-diameter tangent-length similar scale-factor map-scale parallel-to-a-side two-angles shadow-height area-scale map-area scale-from-area
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Three triangles in one

<voice v="story">The two slopes of a boat hall in Gullhaven meet at a right angle at the top. Corwen lets a plumb line down from there. It touches the floor 9 metres from one end of the wall and 16 metres from the other.</voice><voice v="plain">The two slopes of a boat hall meet at a right angle at the top. A plumb line hangs down from there. It touches the floor 9 metres from one end of the wall and 16 metres from the other.</voice>
The slopes go right down to the floor. How high is the hall? Nobody has measured a height or a slope, and still these two numbers are enough.

## From before

```item SI4F1
prompt: The ratios 4 to 10 and 10 to $x$ are equal. Which number is $x$?
topics: equal-ratios
answer: type
calculator: no
slip: SI4F1A | the same added to both | From 4 to 10 it is 6 more. In equal ratios both numbers are multiplied by the same number. By what is 4 multiplied to give 10?
```

```item SI4F2
prompt: AB is a diameter of a circle, and C lies on its edge. The angle at A is 34°. How many degrees is the angle at B?
topics: angle-over-diameter
answer: type
calculator: no
slip: SI4F2A | the right angle forgotten | That is the rest to 180°, for the angles at B and C together. Over a diameter the angle at C is a right angle.
```

## Before you start

A sheet of paper, scissors and a ruler help. For the last part take a compass too.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Cut it along the height

Here is a right triangle with the right angle at C, lying on its hypotenuse AB. The height from C meets AB at H:

```widget W01 three-triangles
left: 9
right: 16
with: angles
marks: names
```

There are three triangles in the picture: the large one ABC, and the two small ones, ACH and CBH.

- ACH has a right angle at H, and it shares the angle at A with the large one. So two of its angles are equal to two of the large one.
- CBH has a right angle at H too, and it shares the angle at B with the large one.

Two angles are enough, so both small triangles are similar to the large one ([Two angles are enough](lesson:sim-02)). And so they are similar to each other. Equal angles are marked alike in the picture.

You can hold that in your hands. Cut a sheet of paper along its diagonal, and you have two equal right triangles. Cut one of them along its height, from the right angle to the longest side. Now lay all three on each other, right angle on right angle, with their longer short sides along the same edge. (You will have to turn some of them over.) Their longest sides are parallel.

## The height from the two parts

Compare the two small triangles, each time the shorter of the two short sides with the longer one. In ACH those are $p$ and $h$. In CBH they are $h$ and $q$. The triangles are similar, so $p$ is to $h$ as $h$ is to $q$:

$p ÷ h = h ÷ q$

Multiply both sides by $h$ and by $q$, and you have

$p × q = h × h$

So the square on the height is as large as the rectangle made of the two parts. In the boat hall the parts are 9 and 16 metres:

```keys A01 entry=alg
√x 9 × 16 ENTER
```

```keys A01 entry=rpn
9 ENTER 16 × √x
```

The screen shows <disp v="A01">12.0000</disp>, so the hall is 12 metres high. Halfway between 9 and 16 it would be 12.5.

```why
ask: The height lies between the two parts of 9 and 16. Why isn't it halfway between them, 12.5?
because: The three lengths belong to similar triangles, so it's the ratio that is equal and not the difference. From 9 to 12 it is a third more, and from 12 to 16 it is a third more again.
```

```item SI4T1
prompt: The height on the hypotenuse of a right triangle cuts it into parts of 5 and 45 centimetres. How many centimetres long is the height?
operands: 5, 45
topics: height-from-parts
twin: A01
answer: type
calculator: no
slip: SI4T1A | the root forgotten | That is the height times itself. Which number times itself is it?
slip: SI4T1B | halfway between the parts | That is half of 5 and 45 together. But the ratios are equal, and not the differences.
```

## Pythagoras once more

Now compare a small triangle with the large one. In ACH the hypotenuse is AC, and the short side at A is AH. In ABC the hypotenuse is AB, and the short side at A is AC. So AH is to AC as AC is to AB, and

$AC × AC = AB × AH$

How long is the shorter slope of the hall? AB is 9 and 16 together, so 25 metres, and AH is 9:

```keys B01 entry=alg
√x 25 × 9 ENTER
```

```keys B01 entry=rpn
25 ENTER 9 × √x
```

The screen shows <disp v="B01">15.0000</disp>, so 15 metres.

```item SI4T2
prompt: The hypotenuse of a right triangle is 50 centimetres long. The height cuts it into two parts. The part next to one of the short sides is 18 centimetres long. How many centimetres long is that short side?
operands: 50, 18
topics: side-from-part
twin: B01
answer: type
calculator: no
slip: SI4T2A | the root forgotten | That is the side times itself. Which number times itself is it?
slip: SI4T2B | the height instead | That is the height, from the two parts of 18 and 32. The side is worked out from the part next to it and the whole hypotenuse.
```

It's the same on the other side: $BC × BC = AB × HB$. Now put the two together. The square on AC and the square on BC are as large as $AB × AH$ and $AB × HB$. But AH and HB together are AB. So the two squares together are $AB × AB$, the square on the hypotenuse.

That is Pythagoras' theorem again, for another reason. The first time you pushed four triangles around in a square ([Squares on the sides](lesson:pyth-01)). This reason is shorter, but it stands on more: on similar triangles, and so on the parallels and the areas before them.

## A root drawn with a compass

How long is $\sqrt{7}$ centimetres? You can draw it. Draw a line AB 8 centimetres long, and mark H on it, 1 centimetre from A. The other part is 7 centimetres then. Draw a half circle over AB, with the point of the compass in the middle, 4 centimetres from A. Then draw a line at a right angle up from H. It meets the half circle at C:

```widget W02 three-triangles
left: 1
right: 7
with: circle
marks: numbers
```

AB is a diameter, so the angle at C is a right angle ([Angles on a circle](lesson:circ-04)). So CH is the height of a right triangle, and it cuts the hypotenuse into 1 and 7. Therefore CH times itself is $1 × 7$:

```keys C01 entry=alg
√x 1 × 7 ENTER
```

```keys C01 entry=rpn
1 ENTER 7 × √x
```

The screen shows <disp v="C01" e="alg">2.6458</disp><disp v="C01" e="rpn">≈2.6458</disp>. Measure your line. It should be a little more than 2.6 centimetres long.

Euclid has the same drawing (Book VI, proposition 13). He knew no decimals. For him the line itself was the answer.

```item SI4T3
prompt: AB is 29 centimetres long, and there is a half circle over it. H lies on AB, 4 centimetres from A. A line at a right angle to AB runs from H up to the half circle. How many centimetres long is it?
operands: 29, 4
topics: root-with-compass
twin: C01
answer: type
calculator: no
slip: SI4T3A | the root forgotten | That is the length times itself. Which number times itself is it?
slip: SI4T3B | the half of AB | That is the radius. Only the line up from the centre is that long.
```

## Exercises

1. The short sides of a right triangle are 5 and 12 centimetres long, and its hypotenuse is 13. How long is the height on the hypotenuse?
2. You want to draw $\sqrt{12}$ centimetres with a compass. How long can AB be, and where is H?
3. The height on the hypotenuse is 6 centimetres long, and one part of the hypotenuse is 4. How long is the other part, and how long is the whole hypotenuse?

## Answers

1. The small triangle at the side of 5 is similar to the large one. Its hypotenuse is 5, and the hypotenuse of the large one is 13. So the scale factor is $5 ÷ 13$, and the side of 12 becomes the height:

   ```keys E01 entry=alg
   5 × 12 ÷ 13 ENTER
   ```

   ```keys E01 entry=rpn
   5 ENTER 12 × 13 ÷
   ```

   The screen shows <disp v="E01" e="alg">4.6154</disp><disp v="E01" e="rpn">≈4.6154</disp>, so about 4.6 centimetres. The area gives the same: $5 × 12$ and 13 times the height are both twice the triangle.

2. The two parts have to give 12 when they are multiplied. 1 and 12 will do, with AB 13 centimetres long. 2 and 6 will do too, with 8, and 3 and 4, with 7. H lies where the two parts meet.

3. $6 × 6 = 36$, and that is 4 times the other part. So the other part is 9 centimetres long, and the hypotenuse is 13.

## Mixed review

```item SI4M1
prompt: The area of a triangle is 12 square centimetres. Every side becomes 2.5 times as long. How many square centimetres is its area then?
operands: 12, 2.5
topics: area-scale
answer: type
calculator: no
slip: SI4M1A | multiplied only once | The base is 2.5 times as long, and the height is too.
```

```item SI4M2
prompt: A map has the scale 1 : 20,000. A wood covers 75 square centimetres of it. How many square kilometres large is the wood?
operands: 1, 20,000, 75
topics: map-area
answer: type
calculator: no
slip: SI4M2A | multiplied only once | A centimetre is 0.2 kilometres. But a square centimetre is 0.2 by 0.2 kilometres.
```

```item SI4M3
prompt: The radius of a circle is 20 centimetres. A point is 101 centimetres from its centre. How many centimetres long is a tangent from that point to the circle?
operands: 20, 101
topics: tangent-length
answer: type
calculator: no
slip: SI4M3A | the lengths subtracted | That is the straight way to the edge, towards the centre. The tangent is a short side of a right triangle.
slip: SI4M3B | the root forgotten | That is the area of the square on the tangent. Which number times itself is that?
```

```item SI4M4
prompt: Solve $11x − 7 = 4x + 56$.
topics: letter-and-numbers
answer: type
calculator: no
slip: SI4M4A | the 7 taken away on the right | Add 7 on both sides. Then $7x = 63$.
```

## Checkpoint

Questions on the whole unit.

```item CPG6A
prompt: A photo is 12 centimetres wide and 18 high. It is enlarged until it is 30 centimetres wide. How many centimetres high is it then?
operands: 12, 18, 30
topics: scale-factor
answer: type
calculator: no
slip: CPG6A1 | the same added to both sides | That is 18 more, as for the width. A photo keeps its shape only if both sides are multiplied by the same number.
slip: CPG6A2 | the ratio upside down | The photo is higher than it is wide, and that doesn't change. How many times as wide has it become?
```

```item CPG6B
prompt: A map has the scale 1 : 20,000. A street is 7 centimetres long on it. How many metres long is the street?
operands: 1, 20,000, 7
topics: map-scale
answer: type
calculator: no
slip: CPG6B1 | centimetres and not metres | That is the street in centimetres. A metre has 100 of them.
slip: CPG6B3 | kilometres and not metres | That is the street in kilometres. The question asks for metres.
slip: CPG6B2 | divided by 10 and not by 100 | A metre has 100 centimetres, and not 10.
```

```item CPG6C
prompt: The sides of a triangle are 6, 8 and 11 centimetres long. In a similar triangle the shortest side is 9 centimetres long. How many centimetres long is its longest side?
operands: 6, 8, 11, 9
topics: scale-factor
answer: type
calculator: no
slip: CPG6C1 | the same added to every side | You added 3. Similar triangles have every side multiplied by the same number.
slip: CPG6C2 | the middle side | That is the side of 8 in the new triangle. The longest one is the side of 11.
```

```item CPG6D
prompt: A post of 1.2 metres has a shadow of 1.6 metres. At the same time the shadow of a tree is 14 metres long. How many metres high is the tree?
operands: 1.2, 1.6, 14
topics: shadow-height
answer: type
calculator: no
slip: CPG6D1 | the same difference | The post is 0.4 metres shorter than its shadow. But it's the ratio that is equal, and not the difference.
```

```item CPG6E
prompt: In the triangle ABC, D lies on AB and E on AC, and DE is parallel to BC. AD is 4 centimetres long, DB is 6 and AE is 5. How many centimetres long is EC?
operands: 4, 6, 5
topics: parallel-to-a-side
answer: type
calculator: no
slip: CPG6E1 | the same added on both sides | DB is 2 longer than AD, but it's the ratio that is equal and not the difference.
slip: CPG6E2 | the whole side AC | That is AE and EC together. EC is only the second part.
```

```item CPG6F
prompt: Every length of a figure becomes 3 times as long. Its area was 7 square centimetres. How many square centimetres is it now?
operands: 3, 7
topics: area-scale
answer: type
calculator: no
slip: CPG6F1 | multiplied only once | The figure is 3 times as long, and 3 times as wide too.
```

```item CPG6G
prompt: Two figures are similar, and one has 16 times the area of the other. How many times as long are its sides?
topics: scale-from-area
answer: type
calculator: no
slip: CPG6G1 | the same as the area | With sides 16 times as long, the area would be 256 times as large. Which number times itself is 16?
slip: CPG6G2 | half instead of the root | With sides 8 times as long, the area would be 64 times as large. Which number times itself is 16?
```

```item CPG6H
prompt: The height on the hypotenuse of a right triangle cuts it into parts of 4 and 9 centimetres. How many centimetres long is the height?
operands: 4, 9
topics: height-from-parts
answer: type
calculator: no
slip: CPG6H1 | the root forgotten | That is the height times itself. Which number times itself is it?
slip: CPG6H2 | halfway between the parts | That is half of 4 and 9 together. But the ratios are equal, and not the differences.
```
