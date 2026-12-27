---
id: area-02
title: Cut and slide
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation parallel corresponding-angles alternate-angles co-interior straight-line-angles vertical-angles triangle-sum triangle-kinds congruent angles-and-side short-side area-squares area-pieces area-units letter-and-numbers
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Cut and slide

<voice v="story">A piece of cloth is left over in Gullhaven's sail loft. Its two long edges are parallel, 9 metres long and 5 metres apart. But both ends are cut on a slant. Corwen wants to buy it.</voice><voice v="plain">A piece of cloth is left over in a shop. Its two long edges are parallel, 9 metres long and 5 metres apart. But both ends are cut on a slant.</voice>
How many square metres is it?

## From before

```item AR2F1
prompt: A right triangle has an angle of 58°. What is its third angle, in degrees?
topics: triangle-kinds
answer: type
calculator: no
slip: AR2F1A | the right angle left out | The right angle takes 90° of the 180°. The other two share the rest.
```

```item AR2F2
prompt: A rectangle is 6.5 centimetres long and 4 wide. How many square centimetres is its area?
topics: area-squares
answer: type
calculator: no
slip: AR2F2A | the perimeter | That is the way round the edge. The area is the length times the width.
```

## Before you start

You need squared paper, a pencil, a ruler and scissors.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Four sides, two and two parallel

The cloth has four sides, and each side is parallel to the one opposite. Such a figure is called a parallelogram. A rectangle is one too, with four right angles.

Opposite sides of a parallelogram are equal. Draw a line from one corner to the opposite one. It cuts the figure into two triangles, and they agree in three things:

- The line belongs to both.
- At one end of it, the angle in one triangle is alternate to an angle in the other, because two sides are parallel. So they are equal.
- At its other end it is the same, because of the other two sides.

Two angles and the side between them agree, so the triangles are congruent ([Three facts fix a triangle](lesson:tri-02)). Then the opposite sides are equal as well.

## Make it a rectangle

Choose one side as the base. The height is the distance from the base to the side opposite, measured at a right angle to the base. For the cloth, the base is 9 and the height is 5. The slanted ends are longer than 5, and they are not the height.

**Make it.** Draw this parallelogram on squared paper and cut it out. Cut straight down from its top left corner, and slide the triangle to the other end:

```widget W01 cut-slide
base: 9
height: 5
lean: 3
strips: 1
step: 0
marks: numbers
move: on
shows: area | 45
```

Does the triangle fit there exactly? Look at the gap it has to fill. Carry the base on to the right, and draw a line straight down to it from the top right corner. Between that line and the slanted end there is a triangle missing. Compare it with the one you cut off:

- Both have a right angle.
- Their angles at the base are equal, because they are corresponding angles at the parallel ends.
- Their slanted sides are equal, because they are opposite sides of the parallelogram.

The slanted side lies across from the right angle in both. So two angles and a side in the same place agree, and the two triangles are congruent.

The pieces are the same, so the area is the same. The top edge of the rectangle is still the top edge of the parallelogram, 9 metres. Its side is the cut, and that is the height, 5 metres:

```keys A01 entry=alg
9 × 5 ENTER
```

```keys A01 entry=rpn
9 ENTER 5 ×
```

The screen shows <disp v="A01">45.0000</disp>. The cloth has 45 square metres. The area of a parallelogram is its base times its height.

```item AR2T1
prompt: Two sides of a parallelogram are 8 centimetres long, and the other two are 12. The height on a side of 12 is 7 centimetres. How many square centimetres is the area?
operands: 8, 12, 7
twin: A01
topics: parallelogram-area
answer: type
calculator: no
slip: AR2T1A | the slanted side for the height | The 8 lies on a slant. The height is measured at a right angle to the base.
slip: AR2T1B | the perimeter | That is the way round the edge. Which rectangle can you make by cutting and sliding?
```

## When it leans too far

This parallelogram has the base 4 and the height 6, and it leans over by 9. Straight down from its top left corner there is no base to cut. So slice it into three flat strips first, each 2 high:

```widget W02 cut-slide
base: 4
height: 6
lean: 9
strips: 3
step: 0
marks: numbers
move: on
shows: area | 24
```

The three share the 9, so each strip leans over by only 3. That is less than its base, so in each one the triangle can be cut off and slid across. Now you have three rectangles, standing like stairs. Slide them until they lie straight above each other, and they make one, again with the base and the height of the parallelogram:

```keys B01 entry=alg
4 × 6 ENTER
```

```keys B01 entry=rpn
4 ENTER 6 ×
```

The screen shows <disp v="B01">24.0000</disp>. However far a parallelogram leans, you can make the strips so thin that this works. So the area is always base times height.

## Half of it

Now a triangle. **Make it.** Draw any triangle, and cut out two copies. Lay them side by side, and turn one of them half round, without flipping it over. Put them together along the same side of each:

```widget W03 slide-top
kind: triangle
base: 9
height: 5
top: 2
copy: on
marks: names
move: off
```

You always get a parallelogram. The half turn has swapped the ends of the side where they meet. So the angle of one copy at one end is equal to the angle of the other copy at the other end. These two are alternate angles, and the other two angles beside that side are as well. If alternate angles are equal, the lines are parallel. You know that for corresponding angles ([Parallel lines and a line across them](lesson:parallel-01)), and the angle vertically opposite one of the two is equal to it, and is the corresponding angle to the other. So both pairs of opposite sides are parallel.

The parallelogram has the base and the height of the triangle, and it holds two such triangles. So the area of a triangle is half of its base times its height. With the base 9 and the height 5:

```keys C01 entry=alg
9 × 5 ÷ 2 ENTER
```

```keys C01 entry=rpn
9 ENTER 5 × 2 ÷
```

The screen shows <disp v="C01">22.5000</disp>.

```item AR2T2
prompt: One side of a triangle is 14 centimetres long, and another is 11. The height on the side of 14 is 9 centimetres. How many square centimetres is the area?
operands: 14, 11, 9
twin: C01
topics: triangle-area
answer: type
calculator: no
slip: AR2T2A | the half forgotten | That is the parallelogram made of two such triangles.
slip: AR2T2B | the slanted side for the height | The 11 is a side. The height is measured at a right angle to the base.
```

## Every side can be the base

A right triangle has short sides of 3 and 4 centimetres, and its hypotenuse is 5. Take the 3 as the base. Then the 4 is the height, because the two meet at a right angle. The area is half of $3 × 4$, so 6 square centimetres.

But the 5 can be the base too. How long is the height on it? The area stays 6, so half of 5 times the height is 6, and 5 times the height is $2 × 6$:

```keys D01 entry=alg
2 × 6 ÷ 5 ENTER
```

```keys D01 entry=rpn
2 ENTER 6 × 5 ÷
```

The screen shows <disp v="D01">2.4000</disp>. The height on the hypotenuse is 2.4 centimetres.

```item AR2T3
prompt: The short sides of a right triangle are 9 and 12 centimetres, and its hypotenuse is 15. How many centimetres long is the height on the hypotenuse?
operands: 9, 12, 15
twin: D01
topics: height-from-area
answer: type
calculator: no
slip: AR2T3A | the half forgotten once | The area is half of $9 × 12$. Half of 15 times the height is the same number.
slip: AR2T3B | the area itself | That is the area. Which height, times 15 and halved, gives it?
```

**Measure it.** Draw a large triangle. Measure each side and the height on it, and work out the area three times. The three results will be close, and hardly ever equal. But it is one triangle and one area. So if two of them differ, at least one is wrong, by at least half of the difference. If they agree, that is a good sign, but no more than that. A ruler that is wrong all along would agree with itself too.

## The top may move

In the area of a triangle only the base and the height count. So the top corner may move along a line parallel to the base, and the area stays:

```widget W04 slide-top
kind: triangle
base: 9
height: 5
top: 2
copy: off
marks: numbers
move: on
shows: area | 22.5
```

If the top moves far enough, the height stands outside the triangle. You measure it to the line of the base, carried on. It is still the height, because the copies still make a parallelogram, and that may lean as far as it likes.

Euclid says that triangles on the same base and between the same parallels are equal (his Book I, proposition 37). By "equal" he means equally large here, not congruent.

## Exercises

Make a quick sketch, work it out, and then check.

1. The sides of a parallelogram are 10 and 6 centimetres, and the height on a side of 10 is 4.8. What is its area, and how long is the height on a side of 6?
2. The base of a triangle is 7 centimetres, and its top stands 4 centimetres above the line of the base, but outside it. What is the area?
3. A sail is a right triangle, 2.6 metres along the bottom and 5 metres high. How many square metres is it?

## Answers

1. The area is $10 × 4.8 = 48$ square centimetres. With 6 as the base, 6 times the height is 48 too:

   ```keys E01 entry=alg
   10 × 4.8 ÷ 6 ENTER
   ```

   ```keys E01 entry=rpn
   10 ENTER 4.8 × 6 ÷
   ```

   The screen shows <disp v="E01">8.0000</disp>. The height on a side of 6 is 8 centimetres.

2. It makes no difference that the height stands outside:

   ```keys E02 entry=alg
   7 × 4 ÷ 2 ENTER
   ```

   ```keys E02 entry=rpn
   7 ENTER 4 × 2 ÷
   ```

   The screen shows <disp v="E02">14.0000</disp>, so 14 square centimetres.

3. The two sides meet at a right angle, so one is the base and the other the height:

   ```keys E03 entry=alg
   2.6 × 5 ÷ 2 ENTER
   ```

   ```keys E03 entry=rpn
   2.6 ENTER 5 × 2 ÷
   ```

   The screen shows <disp v="E03">6.5000</disp>. The sail has 6.5 square metres.

## Mixed review

```item AR2M1
prompt: A board is 11 centimetres long and 7 wide. A piece of 5 by 3 centimetres is cut out of one corner. How many square centimetres are left?
operands: 11, 7, 5, 3
topics: area-pieces
answer: type
calculator: no
slip: AR2M1A | the corner added | The corner is cut out, so the board gets smaller. Take its area away.
slip: AR2M1B | the corner not taken away | That is the whole board. The piece of 5 by 3 is gone.
slip: AR2M1C | a whole strip cut off each side | You took 5 from the length and 3 from the width. That cuts off two strips. Only the corner is gone.
```

```item AR2M2
prompt: How many square centimetres are 5 square metres?
topics: area-units
answer: type
calculator: no
slip: AR2M2A | 100 for one square metre | One square metre holds 100 rows of 100 square centimetres.
```

```item AR2M3
prompt: The hypotenuse of a right triangle is 34 centimetres long, and one short side is 16. How many centimetres long is the other?
topics: short-side
answer: type
calculator: no
slip: AR2M3A | the sides subtracted | The rule is about the squares of the sides, $1156 − 256$, and then asks for the root.
slip: AR2M3B | the root forgotten | That is the area of the square on the missing side. Which number times itself is that?
```

```item AR2M4
prompt: A line crosses two parallel lines. One co-interior angle is 124°. What is the other, in degrees?
topics: co-interior
answer: type
calculator: no
slip: AR2M4A | taken as equal | Co-interior angles lie on the same side of the line. Together they are 180°.
```
