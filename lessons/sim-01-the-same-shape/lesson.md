---
id: sim-01
title: The same shape
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers equal-ratios proportion proportion-or-not isosceles-angles congruent hypotenuse arc-from-angle tangent-length
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# The same shape

<voice v="story">Corwen has drawn Gullhaven's lighthouse on a sheet 10 centimetres wide and 15 high. The harbour office wants it on a wall, 40 centimetres wide.</voice><voice v="plain">A drawing of a lighthouse is 10 centimetres wide and 15 high. It is to be painted on a wall, 40 centimetres wide.</voice>
How high does it get? It is 30 centimetres wider, so 30 centimetres higher? Try that, and the lighthouse gets fat.

## From before

```item SI1F1
prompt: The ratios 6 to 9 and 8 to $x$ are equal. Which number is $x$?
topics: equal-ratios
answer: type
calculator: no
slip: SI1F1A | the same added to both | You added 2 to both numbers. In equal ratios both are multiplied by the same number.
slip: SI1F1B | the wrong way round | 6 became 8, so it got larger. The 9 has to get larger too.
```

```item SI1F2
prompt: On a map, 2 centimetres stand for 5 kilometres. For how many kilometres do 6 centimetres stand?
operands: 2, 5, 6
topics: proportion
answer: type
calculator: no
slip: SI1F2A | the same added to both | 6 is 4 more than 2, but it is also 3 times 2. On a map it's the times that counts.
slip: SI1F2B | multiplied, and not divided by 2 | The 5 kilometres belong to 2 centimetres and not to one.
```

## Before you start

Is there a paper map at home? Lay it beside you, and look for its scale.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Times, or plus?

Here is a small rectangle, and a larger one in the same corner. The dashed line is the diagonal of the small one, carried on. Change the amount, and switch between "multiplied" and "added to":

```widget W01 enlarge
wide: 2
high: 3
by: times
amount: 1.5
move: on
```

Multiply both sides by the same number, and the corner of the large one always lies on the dashed line. Add the same length to both, and it doesn't. The rectangle gets fatter and fatter. Add 100 to 2 and to 3, and you have 102 by 103, almost a square. Multiply them by 100, and you have 200 by 300. That is still one and a half times as high as wide.

So a figure keeps its shape only if every length in it is multiplied by the same number. That number is the scale factor. The angles stay as they are. (Why, the next lesson shows for triangles.)

Two such figures are called similar. In everyday speech, similar things are only a little alike. In geometry the word is strict: all angles are equal, and all lengths have grown by one factor.

Does that hold for a slanted line too? A rectangle of 3 by 4 has a diagonal of 5, because $9 + 16 = 25$. Double the sides to 6 and 8. Now it's $36 + 64 = 100$, and the diagonal is 10. It has doubled as well. Every slanted line on a grid goes so far across and so far up, and it is the hypotenuse over the two. If both are multiplied by a number, their squares are multiplied by it twice, and the root undoes one of the two ([Round and across](lesson:circ-01)). So the slanted line is multiplied by the same number. For curved lines it holds as well, as you saw with the circle.

## On the wall

The drawing is 10 centimetres wide, and on the wall it's 40. So the scale factor is $40 ÷ 10 = 4$, and the height is multiplied by the same:

```keys A01 entry=alg
40 ÷ 10 × 15 ENTER
```

```keys A01 entry=rpn
40 ENTER 10 ÷ 15 ×
```

The screen shows <disp v="A01">60.0000</disp>, so it gets 60 centimetres high. The width has grown by 30, and the height by 45.

```why
ask: From 10 to 40 it is 30 more. Why is the height not 30 more as well?
because: The width has become 4 times as large. The height has to do the same, and 4 times 15 is 60. Only a height of 10 would grow by 30.
```

```item SI1T1
prompt: A photo is 8 centimetres wide and 14 high. It is enlarged until it is 20 centimetres wide. How many centimetres high is it then?
operands: 8, 14, 20
topics: scale-factor
twin: A01
answer: type
calculator: no
slip: SI1T1A | the same added to both sides | That is 12 more, as for the width. But a photo keeps its shape only if both sides are multiplied by the same number.
slip: SI1T1B | the wrong way round | The photo gets larger, so its height does too. Divide the new width by the old one.
```

## Smaller

Things can shrink as well. A boat is 12.5 metres long and 4 metres wide. A model of it is 0.5 metres long. How wide is the model?

```keys B01 entry=alg
0.5 ÷ 12.5 × 4 ENTER
```

```keys B01 entry=rpn
0.5 ENTER 12.5 ÷ 4 ×
```

The screen shows <disp v="B01">0.1600</disp>, so 16 centimetres. This scale factor is $0.5 ÷ 12.5 = 0.04$. It is less than 1, and so everything gets smaller.

```item SI1T2
prompt: A house is 14 metres long and 8 metres high. A model of it is 35 centimetres long. How many centimetres high is the model?
operands: 14, 8, 35
topics: scale-down
twin: B01
answer: type
calculator: no
slip: SI1T2A | the same difference | The house is 6 metres less high than long. But the model isn't 6 centimetres less. Which part of the length is the height?
slip: SI1T2B | metres and not centimetres | That is the model in metres. A metre has 100 centimetres.
```

## The scale of a map

A map is a drawing that is similar to the land. (That works for a town or a bay. The whole Earth is round, and no flat map of it keeps every length in one ratio.) At its edge stands a scale, such as 1 : 25,000. That is a ratio, 1 to 25,000. It says that 1 centimetre on the map is 25,000 centimetres in the real world. That is 250 metres, so 4 centimetres on the map are 1 kilometre. The land is always much larger than the map: from the map to the land you multiply by the scale, and back you divide.

A path is 6.4 centimetres long on the map. Multiply by 25,000, and you have centimetres. A metre has 100 of them, and a kilometre has 1,000 metres. So a kilometre has 100,000 centimetres:

```keys C01 entry=alg
6.4 × 25000 ÷ 100000 ENTER
```

```keys C01 entry=rpn
6.4 ENTER 25000 × 100000 ÷
```

The screen shows <disp v="C01">1.6000</disp>, so the path is 1.6 kilometres long. That fits: 6.4 centimetres are a little more than one and a half times 4.

```item SI1T3
prompt: A map has the scale 1 : 30,000. A road is 9 centimetres long on it. How many kilometres long is the road?
operands: 1, 30,000, 9
topics: map-scale
twin: C01
answer: type
calculator: no
slip: SI1T3A | metres and not kilometres | That is the road in metres. A kilometre has 1,000 of them.
slip: SI1T3B | centimetres and not kilometres | That is the road in centimetres. A kilometre has 100,000 of them.
```

And back: an island is 3 kilometres long. How long is it on the map of 1 : 25,000? Turn the kilometres into centimetres, and divide by 25,000:

```keys D01 entry=alg
3 × 100000 ÷ 25000 ENTER
```

```keys D01 entry=rpn
3 ENTER 100000 × 25000 ÷
```

The screen shows <disp v="D01">12.0000</disp>, so 12 centimetres.

```item SI1T4
prompt: Two villages are 2 kilometres apart. How many centimetres is that on a map with the scale 1 : 40,000?
operands: 2, 1, 40,000
topics: map-scale-back
twin: D01
answer: type
calculator: no
slip: SI1T4A | multiplied by the scale | On the map everything is smaller. So divide by 40,000.
slip: SI1T4B | metres and not centimetres | 2 kilometres are 2,000 metres, and each of those has 100 centimetres.
```

## Exercises

1. A photo is 10 centimetres wide and 15 high. A frame is 13 wide and 18 high inside. Can the whole photo be enlarged so that it fills the frame exactly?
2. A model railway has the scale 1 : 87. A real carriage is 26.4 metres long. How long is the model?
3. A triangle has sides of 5, 7 and 9 centimetres. The longest side of a similar one is 13.5 centimetres. How long are its other two sides?

## Answers

1. For the width it would have to be $13 ÷ 10 = 1.3$ times as large, and for the height $18 ÷ 15 = 1.2$ times. Those are two different numbers, so the answer is no. Either a strip of the frame stays empty, or a strip of the photo is cut off.

2. 26.4 metres are 2640 centimetres:

   ```keys E02 entry=alg
   2640 ÷ 87 ENTER
   ```

   ```keys E02 entry=rpn
   2640 ENTER 87 ÷
   ```

   The screen shows <disp v="E02" e="alg">30.3448</disp><disp v="E02" e="rpn">≈30.3448</disp>, so about 30 centimetres.

3. The scale factor is $13.5 ÷ 9 = 1.5$. First the side of 5:

   ```keys E03 entry=alg
   13.5 ÷ 9 × 5 ENTER
   ```

   ```keys E03 entry=rpn
   13.5 ENTER 9 ÷ 5 ×
   ```

   The screen shows <disp v="E03">7.5000</disp>. And the side of 7:

   ```keys E04 entry=alg
   13.5 ÷ 9 × 7 ENTER
   ```

   ```keys E04 entry=rpn
   13.5 ENTER 9 ÷ 7 ×
   ```

   The screen shows <disp v="E04">10.5000</disp>. So they are 7.5 and 10.5 centimetres long.

## Mixed review

```item SI1M1
prompt: The radius of a circle is 9 centimetres. A point is 41 centimetres from its centre. How many centimetres long is a tangent from that point to the circle?
operands: 9, 41
topics: tangent-length
answer: type
calculator: no
slip: SI1M1A | the lengths subtracted | That is the straight way to the edge, towards the centre. The tangent is a short side of a right triangle.
slip: SI1M1B | the root forgotten | That is the area of the square on the tangent. Which number times itself is that?
```

```item SI1M2
prompt: A circle is 104 centimetres round. How many centimetres long is an arc of 45°?
operands: 104, 45
topics: arc-from-angle
answer: type
calculator: no
slip: SI1M2A | the rest of the circle | That is the arc on the other side. How many arcs of 45° make a full turn?
```

```item SI1M3
prompt: The top angle of an isosceles triangle is 46°. How many degrees is each of its base angles?
topics: isosceles-angles
answer: type
calculator: no
slip: SI1M3A | the half forgotten | That is both base angles together. They are equal.
slip: SI1M3B | the top angle itself | That is the angle at the top. What is left for the other two, and how much is it for each?
```

```item SI1M4
prompt: Solve $9x − 4 = 5x + 24$.
topics: letter-and-numbers
answer: type
calculator: no
slip: SI1M4A | the 4 taken away on the right | Add 4 on both sides. Then $4x = 28$.
```
