---
id: area-01
title: How many squares
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation multiply-first multiply-decimals squaring pythagoras-why long-side short-side right-angle-test triangle-sum congruent distance-signs point-distance
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# How many squares

<voice v="story">Gullhaven's sail loft sells its cloth by the square metre. Corwen needs a cloth that covers a deck 12 metres long and 9 wide, but a hatch in one corner, 5 metres by 4, has to stay free.</voice><voice v="plain">A shop sells cloth by the square metre. A cloth is to cover a deck 12 metres long and 9 wide, but a hatch in one corner, 5 metres by 4, has to stay free.</voice>
How many square metres is that?

## From before

```item AR1F1
prompt: Work out $1.4 × 0.3$.
topics: multiply-decimals
answer: type
calculator: no
slip: AR1F1A | tenths instead of hundredths | Tenths times tenths are hundredths, so the answer has two decimal places.
```

```item AR1F2
prompt: Work out $50 − 6 × 7$.
topics: multiply-first
answer: type
calculator: no
slip: AR1F2A | worked from left to right | Multiply first: $6 × 7$. Then take that from 50.
```

## Before you start

You need squared paper, a pencil and a ruler.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Counting squares

How large is a surface? Take squares, all of one size, and count how many cover it, with no gaps and none on top of another. That number is its area. If each side of the square is 1 centimetre long, it is called a square centimetre.

Here is a rectangle, 6 centimetres long and 4 wide:

```widget W01 grid
across: centimetres
xlo: 0
xhi: 8
xstep: 1
up: centimetres
ylo: 0
yhi: 6
ystep: 1
points: . 0 0, . 6 0, . 6 4, . 0 4
labels: dots
join: on
drag: off
```

You don't have to count every square. There are 4 rows, with 6 squares in each:

```keys R01 entry=alg
6 × 4 ENTER
```

```keys R01 entry=rpn
6 ENTER 4 ×
```

The screen shows <disp v="R01">24.0000</disp>. The area is 24 square centimetres. So the area of a rectangle is its length times its width.

```item AR1T1
prompt: A rectangle is 8 centimetres long and 7 wide. How many square centimetres is its area?
twin: R01
topics: area-squares
answer: type
calculator: no
slip: AR1T1A | the perimeter | That is the way round the edge. How many rows of squares are there, and how many squares are in each?
slip: AR1T1B | length and width added | That is half the way round. How many rows of squares are there, and how many squares are in each?
```

## The way round the edge

The way round the edge is something else. It is called the perimeter, and it is a length. For the rectangle above it is twice the 6 and the 4 together:

```keys P01 entry=alg
2 × () 6 + 4 ▶ ENTER
```

```keys P01 entry=rpn
6 ENTER 4 + 2 ×
```

The screen shows <disp v="P01">20.0000</disp>, so 20 centimetres.

**Draw it.** Draw two more rectangles with a perimeter of 20 centimetres, one 9 long and 1 wide, and one 5 long and 5 wide. Count the squares in each. One holds 9, and the other holds 25.

```why
ask: Why can two rectangles have the same perimeter, but not the same area?
because: The perimeter measures the edge, and the area counts the squares inside. A long, thin rectangle spends nearly all its edge on a single row.
```

## When the squares don't fit

A flag is 35 centimetres long and 25 wide. Lay squares on it that are 10 centimetres long and wide. The flag is 3.5 of them long and 2.5 of them wide:

```widget W02 grid
across: centimetres
xlo: 0
xhi: 50
xstep: 10
up: centimetres
ylo: 0
yhi: 40
ystep: 10
points: . 0 0, . 35 0, . 35 25, . 0 25
labels: dots
join: on
drag: off
```

Count the pieces. There are 6 whole squares, 3 halves along the top, 2 halves on the right, and a quarter in the corner: $6 + 1.5 + 1 + 0.25$. And length times width?

```keys A01 entry=alg
3.5 × 2.5 ENTER
```

```keys A01 entry=rpn
3.5 ENTER 2.5 ×
```

The screen shows <disp v="A01">8.7500</disp>, the same as the pieces together.

It works for every fraction, because you can always take smaller squares, so small that they fit both sides. On the flag, squares of 5 centimetres would do. But no fraction is exactly $\sqrt{2}$. ([Numbers that are not fractions](lesson:root-01) shows why.) So for a side of $\sqrt{2}$ even tiny squares only come closer and closer. The area is still length times width.

```item AR1T2
prompt: A rectangle is 4.5 centimetres long and 1.5 wide. How many square centimetres is its area?
twin: A01
topics: area-part-squares
answer: type
calculator: no
slip: AR1T2A | the halves along the edges left out | Whole times whole and half times half aren't all the pieces. There are halves along the top and on the right as well.
slip: AR1T2B | length and width added | Adding gives half the way round. Multiply the length by the width.
```

## A corner cut out

Now the deck with its hatch, one square for each square metre:

```widget W03 grid
across: metres
xlo: 0
xhi: 14
xstep: 1
up: metres
ylo: 0
yhi: 10
ystep: 1
points: . 0 0, . 12 0, . 12 5, . 7 5, . 7 9, . 0 9
labels: dots
join: on
drag: off
```

You have used two things about area already, when you slid Pythagoras' triangles about ([Squares on the sides](lesson:pyth-01)). They always hold:

- Congruent figures have equal areas, wherever they lie.
- If you cut a figure into pieces, the areas of the pieces add up to the area of the whole.

So the hatch and the rest are together the whole deck. Take the hatch away from it:

```keys B01 entry=alg
12 × 9 − 5 × 4 ENTER
```

```keys B01 entry=rpn
12 ENTER 9 × 5 ENTER 4 × −
```

The screen shows <disp v="B01">88.0000</disp>. That is 88 square metres of cloth.

The pieces give you a check as well. Cut the figure in two, straight down beside the hatch. That gives a rectangle 7 metres long and 9 wide, and another 5 metres long and 5 wide:

```widget W04 grid
across: metres
xlo: 0
xhi: 14
xstep: 1
up: metres
ylo: 0
yhi: 10
ystep: 1
points: . 0 0, . 12 0, . 12 5, . 7 5, . 7 9, . 0 9
labels: dots
join: on
cuts: 7 0 7 5
drag: off
```

```keys B02 entry=alg
7 × 9 + 5 × 5 ENTER
```

```keys B02 entry=rpn
7 ENTER 9 × 5 ENTER 5 × +
```

The screen shows <disp v="B02">88.0000</disp> again.

```item AR1T3
prompt: A card is 10 centimetres long and 6 wide. A piece of 3 by 2 centimetres is cut out of one corner. How many square centimetres are left?
operands: 10, 6, 3, 2
twin: B02
topics: area-pieces
answer: type
calculator: no
slip: AR1T3A | the corner added | The corner is cut out, so the card gets smaller. Take its area away.
slip: AR1T3B | the corner not taken away | That is the whole card. The piece of 3 by 2 is gone.
slip: AR1T3C | a whole strip cut off each side | You took 3 from the length and 2 from the width. That cuts off two strips. Only the corner is gone.
```

## How large is the square?

A square metre is a square with sides of 1 metre. That is 100 centimetres. How many square centimetres does it hold? There are 100 rows, with 100 squares in each:

```keys C01 entry=alg
100 × 100 ENTER
```

```keys C01 entry=rpn
100 ENTER 100 ×
```

The screen shows <disp v="C01">10,000.0000</disp>. So a square metre isn't 100 square centimetres. It is 10,000 of them: 100 along the side, and 100 such rows.

It is the same with the flag. A square with sides of 10 centimetres holds $10 × 10 = 100$ square centimetres. So 8.75 such squares are 875 square centimetres, and $35 × 25$ is 875 too.

```item AR1T4
prompt: A square is 2 metres long on every side. How many square centimetres is its area?
twin: C01
topics: area-units
answer: type
calculator: no
slip: AR1T4A | 2 square metres | A square with sides of 2 metres holds more than two squares of 1 metre. How many are in a row, and how many rows are there?
slip: AR1T4B | 100 for one square metre | One square metre holds 100 rows of 100 square centimetres.
```

## Exercises

Make a quick sketch, work it out, and then check.

1. A rectangle has a perimeter of 24 centimetres and is 8 centimetres long. What is its area?
2. A room is 4.5 metres long and 3.2 wide. A stove in one corner takes up 1.5 by 0.6 metres. How much floor is left for a carpet?
3. A tile is a square with sides of 20 centimetres. How many tiles cover a floor of 3 by 2 metres?

## Answers

1. Length and width together are half of 24, so the width is $12 − 8 = 4$ centimetres:

   ```keys E01 entry=alg
   8 × 4 ENTER
   ```

   ```keys E01 entry=rpn
   8 ENTER 4 ×
   ```

   The screen shows <disp v="E01">32.0000</disp>. The area is 32 square centimetres.

2. Take the stove away:

   ```keys E02 entry=alg
   4.5 × 3.2 − 1.5 × 0.6 ENTER
   ```

   ```keys E02 entry=rpn
   4.5 ENTER 3.2 × 1.5 ENTER 0.6 × −
   ```

   The screen shows <disp v="E02">13.5000</disp>, so 13.5 square metres are left.

3. Along a side of 3 metres lie 15 tiles, because 300 ÷ 20 is 15. Along a side of 2 metres lie 10:

   ```keys E03 entry=alg
   15 × 10 ENTER
   ```

   ```keys E03 entry=rpn
   15 ENTER 10 ×
   ```

   The screen shows <disp v="E03">150.0000</disp>. You need 150 tiles.

## Mixed review

```item AR1M1
prompt: The short sides of a right triangle are 15 and 20 centimetres. How many centimetres long is the hypotenuse?
topics: long-side
answer: type
calculator: no
slip: AR1M1A | the sides added | The rule adds the squares of the sides, $225 + 400$, and then asks for the root.
slip: AR1M1B | the root forgotten | That is the area of the square on the hypotenuse. Which number times itself is that?
```

```item AR1M2
prompt: The hypotenuse of a right triangle is 41 centimetres long, and one short side is 9. How many centimetres long is the other?
topics: short-side
answer: type
calculator: no
slip: AR1M2A | the sides subtracted | The rule is about the squares of the sides, $1681 − 81$, and then asks for the root.
slip: AR1M2B | the root forgotten | That is the area of the square on the missing side. Which number times itself is that?
```

```item AR1M3
prompt: How many steps is it straight from $(−1, 7)$ to $(4, −5)$?
operands: 1, 7, 4, 5
topics: point-distance distance-signs
answer: type
calculator: no
slip: AR1M3A | across and down added | That is the way along the grid. The straight way is the hypotenuse.
slip: AR1M3B | the minus signs lost | From −1 to 4 it is 5 steps, and from 7 down to −5 it is 12.
```

```item AR1M4
prompt: Two angles of a triangle are 48° and 71°. How many degrees is the third?
topics: triangle-sum
answer: type
calculator: no
slip: AR1M4A | the two angles added | That is what the two take together. The third is what is left of 180°.
```
