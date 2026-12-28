---
id: sim-02
title: Two angles are enough
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation proportion proportion-or-not corresponding-angles vertical-angles triangle-sum congruent three-sides not-enough triangle-area same-base-same-height equilateral angle-at-the-edge long-side similar scale-factor map-scale
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Two angles are enough

<voice v="story">How high is Gullhaven's church tower? Nobody in the town knows, and nobody wants to climb up with a tape. But the sun is shining, and Corwen has a stick.</voice><voice v="plain">How high is a church tower? Nobody knows, and nobody wants to climb up with a tape. But the sun is shining, and you have a stick.</voice>
The tower has a shadow, and the stick has one too. That is enough. This lesson shows why.

## From before

```item SI2F1
prompt: Two triangles are similar. A side of the small one is 4 centimetres long, and the same side of the large one is 10. Another side of the small one is 6 centimetres long. How many centimetres long is that side of the large one?
operands: 4, 10, 6
topics: scale-factor
answer: type
calculator: no
slip: SI2F1A | the same added to both sides | You added 6. Similar figures have every length multiplied by the same number.
slip: SI2F1B | the wrong way round | The sides of the large triangle are longer. Divide 10 by 4, and not 4 by 10.
```

```item SI2F2
prompt: A triangle has a base of 14 centimetres and a height of 9. Its top corner moves along a line parallel to the base. How many square centimetres is its area then?
operands: 14, 9
topics: same-base-same-height
answer: type
calculator: no
slip: SI2F2A | the half forgotten | That is the parallelogram made of two such triangles.
```

## Before you start

You need a sunny day, a stick and a tape measure, if you want to try it yourself.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## A line parallel to a side

In the triangle ABC the line DE runs parallel to the side BC. Move D up and down:

```widget W01 parallel-cut
ab: 10
ac: 15
ad: 4
with: nothing
marks: numbers
move: on
```

Compare the parts. If AD is 4 and DB is 6, then AE is 6 and EC is 9. The ratio is 2 to 3 on the left side, and 2 to 3 on the bottom side. Wherever D stands, the two ratios are equal.

## Why the two ratios are equal

Draw the lines DC and EB as well. Now look at three triangles:

```widget W02 parallel-cut
ab: 8
ac: 12
ad: 3
with: areas
marks: names
move: off
```

- ADE and DBE have their bases AD and DB on one line, and the same top E. So they have the same height. An area is half of base times height, and here only the bases differ. So the areas are to each other as AD to DB.
- ADE and DEC have their bases AE and EC on one line, and the same top D. So their areas are to each other as AE to EC.
- DBE and DEC have the same base DE. Their tops B and C lie on a line parallel to it. So they are equally large, as in [Cut and slide](lesson:area-02).

So the triangle ADE is compared twice with the same area. The two ratios must be equal: AD to DB is AE to EC. Euclid shows it in this way too (Book VI, proposition 2).

In another triangle AD is 5, DB is 7 and AE is 4. How long is EC?

```keys A01 entry=alg
7 ÷ 5 × 4 ENTER
```

```keys A01 entry=rpn
7 ENTER 5 ÷ 4 ×
```

The screen shows <disp v="A01">5.6000</disp>.

```item SI2T1
prompt: In the triangle ABC, D lies on AB and E on AC, and DE is parallel to BC. AD is 6 centimetres long, DB is 21 and AE is 10. How many centimetres long is EC?
operands: 6, 21, 10
topics: parallel-to-a-side
twin: A01
answer: type
calculator: no
slip: SI2T1A | the same added on both sides | DB is 15 longer than AD, but it's the ratio that is equal and not the difference.
slip: SI2T1B | the whole side AC | That is AE and EC together. EC is only the second part.
```

The whole sides have equal ratios too. AB is AD and DB together, so $AB ÷ AD$ is always 1 more than $DB ÷ AD$. (In the first figure $10 ÷ 4 = 2.5$ and $6 ÷ 4 = 1.5$, because $4 ÷ 4 = 1$.) And $AC ÷ AE$ is 1 more than $EC ÷ AE$. If two numbers are equal, they are still equal when both are 1 more. So AB to AD is AC to AE.

## Two equal angles

Now take a large triangle and a small one, and let two angles of the one be equal to two angles of the other. Is the small one always similar to the large one?

Lay the small one into the large one, so that two of the equal angles lie on each other at A. It may have to be turned over first. The third side of the small one is then a line DE across the large one. The second pair of equal angles is then at D and at B. They are corresponding angles, so DE is parallel to BC ([Parallel lines and a line across them](lesson:parallel-01)). So two pairs of sides have the same ratio.

Lay the small one into the corner B instead. Then the side at AB and the third side have the same ratio. The side at AB was in the first two pairs already, so all three sides have grown by one factor. (If the two triangles are equally large, that factor is 1, and they are congruent.) And the third angles are equal too, because in each triangle they are what is missing to 180°.

If two angles of a triangle are equal to two angles of another, the triangles are similar.

That is true only for triangles. A square and a long rectangle have all four angles equal, and they are not similar.

For triangles it works the other way round too. Say every side of a triangle has been divided by the same number, and that gave a small one. Make AD in the large triangle as long as the small one's side there, and draw DE parallel to BC. The triangle ADE has the angles of the large one, so its sides are those of the large one, all divided by one number. It is the same number, because AD is already as long as that side of the small one. So ADE and the small triangle have the same three sides, and three sides fix a triangle ([Three facts fix a triangle](lesson:tri-02)). So the small one has the angles of the large one. (That too is only for triangles. A square and a slanted diamond have four equal sides each, but not the same angles.)

## The tower

The stick stands upright, and it is 1.5 metres high. Its shadow is 2 metres long. At the same time the shadow of the tower is 48 metres long, measured on level ground from the point straight below its top.

Stick and tower both make a right angle with the ground. And the sun is so far away that its rays are parallel, so they meet the ground at the same angle. That makes two equal angles, and the triangles are similar:

```keys B01 entry=alg
1.5 ÷ 2 × 48 ENTER
```

```keys B01 entry=rpn
1.5 ENTER 2 ÷ 48 ×
```

The screen shows <disp v="B01">36.0000</disp>, so the tower is 36 metres high. Its shadow is 46 metres longer than the stick's, but the tower is only 34.5 metres higher.

You can't stand below the top of a tower. So measure the shadow from the wall, and add half of the tower's width. That is right when the shadow falls straight away from the wall, so wait until it does. Whoever forgets the half width gets a tower that is too low.

```why
ask: The tower's shadow is 46 metres longer than the stick's. Why isn't the tower 46 metres higher than the stick?
because: In similar triangles it's the ratio that is equal. The stick is 1.5 high for a shadow of 2, so it is three quarters as high as its shadow is long. The tower is too, and three quarters of 48 is 36.
```

```item SI2T2
prompt: A stick of 2 metres has a shadow of 2.5 metres. At the same time the shadow of a flagpole is 15 metres long. How many metres high is the flagpole?
operands: 2, 2.5, 15
topics: shadow-height
twin: B01
answer: type
calculator: no
slip: SI2T2A | the same difference | The stick is half a metre shorter than its shadow. But for a long shadow the difference grows too. The ratio stays.
slip: SI2T2B | the ratio upside down | The stick is shorter than its shadow, so the flagpole is shorter than its shadow as well.
```

## Across the water

How wide is a river, if you can't cross it? Stand at A, straight opposite a post P on the far bank. Walk straight along the bank, put a stake in at B, and walk on to C. Then turn away from the water at a right angle, and walk until the stake and the post stand in one line. That is D:

```widget W03 over-water
ab: 24
bc: 15
cd: 18
marks: numbers
```

There are right angles at A and at C. The two angles at B are vertically opposite, so they are equal. So the triangle over the water is similar to the one on the land, and that one you can measure. BC and AB belong together, and CD and the width AP:

```keys C01 entry=alg
24 ÷ 15 × 18 ENTER
```

```keys C01 entry=rpn
24 ENTER 15 ÷ 18 ×
```

The screen shows <disp v="C01">28.8000</disp>, so the water is 28.8 metres wide.

```item SI2T3
prompt: Somebody does the same at another river. From A to the stake at B it is 21 metres, from B on to C 14 metres, and from C to D 16 metres. How many metres wide is the river?
operands: 21, 14, 16
topics: width-across
twin: C01
answer: type
calculator: no
slip: SI2T3A | the same difference | AB is 7 metres longer than BC. But it's the ratio that is equal in both triangles.
slip: SI2T3B | as wide as CD | Only if the stake stood in the middle between A and C. How many times as long as BC is AB?
```

## A right triangle needs only one more

A right triangle has one angle of 90° already. If one more is known, its shape is fixed, and so is the ratio of any two of its sides. Your calculator knows these ratios for every angle, under SIN, COS and TAN. [Right triangles](lesson:trig-02) shows how to use them.

## Exercises

1. In the triangle ABC, DE is parallel to BC. AD is 6 centimetres long, the whole side AB is 15, and BC is 20. How long is DE?
2. Somebody who is 1.6 metres tall has a shadow of 2.5 metres. A tree next to them has one of 20 metres. How high is the tree?
3. Hold your thumb out in front of one eye, 60 centimetres away. It is 2 centimetres wide, and it just hides a boat that is 9 metres long. How far away is the boat?

## Answers

1. The triangles ADE and ABC are similar. AD belongs to the whole side AB, and DE to BC:

   ```keys E01 entry=alg
   6 ÷ 15 × 20 ENTER
   ```

   ```keys E01 entry=rpn
   6 ENTER 15 ÷ 20 ×
   ```

   The screen shows <disp v="E01">8.0000</disp>, so 8 centimetres.

2. The person's height belongs to their shadow, and the tree's to its own:

   ```keys E02 entry=alg
   1.6 ÷ 2.5 × 20 ENTER
   ```

   ```keys E02 entry=rpn
   1.6 ENTER 2.5 ÷ 20 ×
   ```

   The screen shows <disp v="E02">12.8000</disp>, so 12.8 metres.

3. From your eye, thumb and boat are seen at the same angle. The thumb is 30 times as far away as it is wide. So the boat is too:

   ```keys E03 entry=alg
   60 ÷ 2 × 9 ENTER
   ```

   ```keys E03 entry=rpn
   60 ENTER 2 ÷ 9 ×
   ```

   The screen shows <disp v="E03">270.0000</disp>, so 270 metres. It works only if you see the boat from the side.

## Mixed review

```item SI2M1
prompt: A map has the scale 1 : 60,000. A lake is 5 centimetres long on it. How many kilometres long is the lake?
operands: 1, 60,000, 5
topics: map-scale
answer: type
calculator: no
slip: SI2M1A | metres and not kilometres | That is the lake in metres. A kilometre has 1,000 of them.
slip: SI2M1B | centimetres and not kilometres | That is the lake in centimetres. A kilometre has 100,000 of them.
```

```item SI2M2
prompt: Seen from the centre of a circle, two points on its edge stand at 146° to each other. At how many degrees do they stand, seen from a point of the edge on the far side?
topics: angle-at-the-edge
answer: type
calculator: no
slip: SI2M2A | doubled | The angle at the centre is the larger one. It is twice the one at the edge. Which of the two do you know?
slip: SI2M2B | the same angle | That is the angle at the centre. From the edge it is half of that.
```

```item SI2M3
prompt: The short sides of a right triangle are 24 and 45 centimetres long. How many centimetres long is the hypotenuse?
operands: 24, 45
topics: long-side
answer: type
calculator: no
slip: SI2M3A | the sides added | That is the way along both short sides. The straight way across is shorter.
slip: SI2M3B | the root forgotten | That is the area of the square on the hypotenuse. Which number times itself is that?
```

```item SI2M4
prompt: Two squares, two rectangles, two equilateral triangles, two right triangles: how many of these four pairs are always similar?
topics: two-angles
answer: type
calculator: no
working: none
slip: SI2M4A | the rectangles counted too | All angles of two rectangles are equal. But that is enough only for triangles. Think of a square and a long plank.
slip: SI2M4B | all four | Two right triangles have only the right angle for certain. They need one more equal angle. And a square is a rectangle too, but not every rectangle is similar to it.
```
