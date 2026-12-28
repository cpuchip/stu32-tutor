---
id: sim-03
title: Twice as long, four times as large
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers square-root-meaning area-units triangle-area trapezoid-area cut-into-triangles circle-area-scale scale-factor map-scale map-scale-back parallel-to-a-side
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Twice as long, four times as large

<voice v="story">On Corwen's map of Gullhaven's bay the shallow water is coloured red. The red patch is 3 square centimetres large, and the scale is 1 : 50,000.</voice><voice v="plain">On a map of a bay the shallow water is coloured red. The red patch is 3 square centimetres large, and the scale is 1 : 50,000.</voice>
So the shallow water is 150,000 square centimetres large? That is 15 square metres, as much as a small room. Something is wrong there.

## From before

```item SI3F1
prompt: Which positive number times itself is 196?
operands: 196
topics: square-root-meaning
answer: type
calculator: no
slip: SI3F1A | halved | $98 × 98$ is far more than 196. Which number times itself is it?
```

```item SI3F2
prompt: How many square centimetres is the area of a triangle with a base of 12 centimetres and a height of 5?
operands: 12, 5
topics: triangle-area
answer: type
calculator: no
slip: SI3F2A | the half forgotten | That is the rectangle around it. The triangle is half of that.
```

## Before you start

Have two sheets of paper ready, as they come out of a printer, and a ruler.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Count the copies

Here is a triangle. Make its sides 2, 3, 4 and 5 times as long, and count how many of the small ones fit into it:

```widget W01 tiles
times: 2
move: on
```

With sides twice as long it's 4, in rows of 1 and 3. With sides three times as long it's 9, in rows of 1, 3 and 5. Then 16, then 25. It's always the scale factor times itself.

## Why it is so for every figure

A triangle is half of its base times its height. If everything becomes 3 times as long, the base does, and so does the height. So the area is multiplied by 3, and by 3 once more.

That works for a scale factor of 2.5 too, although you can't lay whole copies then. And every figure with straight sides can be cut into triangles ([Cut it up](lesson:area-03)). Each of them grows in the same way, so the whole figure does. For the circle you have seen it already: twice the radius, four times the area.

And a patch with any other edge, like the shallow water? Lay a fine grid over it. Every little square grows in the same way, and the finer the grid, the better the squares fill the patch.

If all lengths of a figure are multiplied by a number, its area is multiplied by that number twice.

A small flag needs 0.6 square metres of cloth. The large one has the same shape, and it is 2.5 times as long and 2.5 times as wide:

```keys A01 entry=alg
0.6 × 2.5 × 2.5 ENTER
```

```keys A01 entry=rpn
0.6 ENTER 2.5 × 2.5 ×
```

The screen shows <disp v="A01">3.7500</disp>, so 3.75 square metres.

```why
ask: The large flag is 2.5 times as long as the small one. Why isn't 2.5 times as much cloth enough?
because: That would make a flag 2.5 times as long, but as narrow as the small one. It is also 2.5 times as wide, so the cloth is multiplied by 2.5 once more.
```

```item SI3T1
prompt: A small terrace needs 8 square metres of tiles. A larger one has the same shape, and all its lengths are 1.5 times as long. How many square metres of tiles does it need?
operands: 8, 1.5
topics: area-scale
twin: A01
answer: type
calculator: no
slip: SI3T1A | multiplied only once | That terrace is longer, but not wider. The width has grown too.
slip: SI3T1B | doubled and not squared | Times 1.5 and times 1.5 again isn't times 3. What is $1.5 × 1.5$?
```

## The red patch

Back to the map. The 150,000 came from multiplying by 50,000 only once, as for a length. At a scale of 1 : 50,000 a centimetre is 500 metres, so half a kilometre. A square centimetre of the map is then a square of half a kilometre by half a kilometre. There are 3 of them:

```keys B01 entry=alg
3 × 0.5 × 0.5 ENTER
```

```keys B01 entry=rpn
3 ENTER 0.5 × 0.5 ×
```

The screen shows <disp v="B01">0.7500</disp>, so the shallow water is three quarters of a square kilometre large. It isn't a room any more.

Do it in this order: first find out how long one centimetre is, and only then think of squares. Then there is no row of zeros to lose your way in.

```item SI3T2
prompt: A map has the scale 1 : 40,000. A lake covers 50 square centimetres of it. How many square kilometres large is the lake?
operands: 1, 40,000, 50
topics: map-area
twin: B01
answer: type
calculator: no
slip: SI3T2A | multiplied only once | A centimetre is 0.4 kilometres. But a square centimetre is 0.4 by 0.4 kilometres.
slip: SI3T2B | a centimetre taken as 4 kilometres | 40,000 centimetres are 400 metres. How many kilometres is that?
```

## Back, with the root

A flower bed is 20 square metres large, and one of its sides is 4 metres long. A new one is to have the same shape, and 45 square metres. How long does that side get?

The area is multiplied by $45 ÷ 20 = 2.25$. That is the scale factor times itself. So the scale factor is the square root, and the side is multiplied by it:

```keys C01 entry=alg
4 × √x 45 ÷ 20 ENTER
```

```keys C01 entry=rpn
45 ENTER 20 ÷ √x 4 ×
```

The screen shows <disp v="C01">6.0000</disp>, so 6 metres. Check it: 6 is 1.5 times 4, and $1.5 × 1.5 = 2.25$.

```item SI3T3
prompt: Two gardens have the same shape. One is 12 square metres large, and its longest side is 6 metres long. The other is 75 square metres large. How many metres long is its longest side?
operands: 12, 6, 75
topics: scale-from-area
twin: C01
answer: type
calculator: no
slip: SI3T3A | the root forgotten | The area is 6.25 times as large. The sides aren't. Which number times itself is 6.25?
slip: SI3T3B | half instead of the root | Half of 6.25 is 3.125, but $3.125 × 3.125$ is almost 10. Which number times itself is 6.25?
```

## A sheet of paper

In most countries paper comes in sizes such as A4 and A3. Fold an A4 sheet in the middle, so that the long side is halved. The half is a sheet of A5, and it has the same shape as the whole one. Not every sheet can do that. Which one can?

The whole sheet has twice the area of the half. If the two have the same shape, the long side of the whole sheet is $\sqrt{2}$ times as long as the long side of the half. Now look at the fold: it runs across the sheet, as long as the short side. The other side of the half is half of the long side, and it is shorter. (If it were the longer one, the whole sheet would be twice as long as the half and not $\sqrt{2}$ times.) So the long side of the half is the short side of the whole. So the long side of the sheet is $\sqrt{2}$ times its short side, and that is about 1.4142.

An A4 sheet is 29.7 centimetres long and 21 wide:

```keys D01 entry=alg
29.7 ÷ 21 ENTER
```

```keys D01 entry=rpn
29.7 ENTER 21 ÷
```

The screen shows <disp v="D01" e="alg">1.4143</disp><disp v="D01" e="rpn">≈1.4143</disp>. The makers of paper round to whole millimetres, so it isn't quite the root.

In the United States and Canada a sheet of paper is 11 inches long and 8.5 wide, and $11 ÷ 8.5$ is about 1.29. Its half is 8.5 by 5.5, and $8.5 ÷ 5.5$ is about 1.55. That is another shape, longer and narrower. Try it with your paper. Fold one sheet in the middle and turn it by a quarter, so that its long side lies along the long side of the other sheet, corner on corner. Hold the ruler along the diagonal of the whole sheet, from that corner. With A4 the opposite corner of the half lies on the ruler. With the American sheet it doesn't.

```item SI3T4
prompt: You fold an A4 sheet in the middle, and then the half, and so on, always across the long side. How often do you have to fold until the sides of the small sheet are an eighth as long as those of the A4 sheet?
topics: paper-sizes
twin: D01
answer: type
calculator: no
working: none
slip: SI3T4A | an eighth of the area | After three folds the area is an eighth, but the sides aren't. How many folds make them half as long?
slip: SI3T4C | one fold for every eighth | Two folds make the sides half as long. How often do you have to halve them until they are an eighth?
slip: SI3T4B | the small sheets counted | That is how many of the small sheets fit into the large one. Every fold doubles that number.
```

## Exercises

1. A map has the scale 1 : 10,000. A park covers 14 square centimetres of it. How large is the park? A square of 100 by 100 metres is called a hectare.
2. A photo is made of 12 million points. It is made smaller, to a quarter of its width and a quarter of its height. How many points does it have then?
3. A square garden has sides of 10 metres. The new one is to be a square too, and twice as large. How long are its sides?

## Answers

1. A centimetre is 10,000 centimetres in the real world, so 100 metres. So a square centimetre is exactly one hectare, and the park is 14 hectares large.

2. It has a quarter as many points in each row, and a quarter as many rows:

   ```keys E02 entry=alg
   12 ÷ 4 ÷ 4 ENTER
   ```

   ```keys E02 entry=rpn
   12 ENTER 4 ÷ 4 ÷
   ```

   The screen shows <disp v="E02">0.7500</disp>, so three quarters of a million. That is a sixteenth.

3. The area is multiplied by 2, so the sides are multiplied by the root of 2:

   ```keys E03 entry=alg
   10 × √x 2 ENTER
   ```

   ```keys E03 entry=rpn
   2 √x 10 ×
   ```

   The screen shows <disp v="E03" e="alg">14.1421</disp><disp v="E03" e="rpn">≈14.1421</disp>, so about 14.14 metres, and not 20.

## Mixed review

```item SI3M1
prompt: In the triangle ABC, D lies on AB and E on AC, and DE is parallel to BC. AD is 4 centimetres long, DB is 14 and AE is 6. How many centimetres long is EC?
operands: 4, 14, 6
topics: parallel-to-a-side
answer: type
calculator: no
slip: SI3M1A | the same added on both sides | DB is 10 longer than AD, but it's the ratio that is equal and not the difference.
slip: SI3M1B | the whole side AC | That is AE and EC together. EC is only the second part.
```

```item SI3M2
prompt: Two lighthouses are 8 kilometres apart. How many centimetres is that on a map with the scale 1 : 25,000?
operands: 8, 1, 25,000
topics: map-scale-back
answer: type
calculator: no
slip: SI3M2A | multiplied by the scale | On the map everything is smaller. So divide by 25,000.
slip: SI3M2B | metres and not centimetres | 8 kilometres are 8,000 metres, and each of those has 100 centimetres.
```

```item SI3M3
prompt: The parallel sides of a trapezoid are 9 and 15 centimetres long, and its height is 7. How many square centimetres is its area?
operands: 9, 15, 7
topics: trapezoid-area
answer: type
calculator: no
slip: SI3M3A | the half forgotten | That is the parallelogram made of two such trapezoids.
```

```item SI3M4
prompt: Solve $8x + 3 = 5x + 24$.
topics: letter-and-numbers
answer: type
calculator: no
slip: SI3M4A | the 3 added on the right | Take away 3 on both sides. Then $3x = 21$.
```
