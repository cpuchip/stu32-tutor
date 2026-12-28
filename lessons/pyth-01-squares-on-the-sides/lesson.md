---
id: pyth-01
title: Squares on the sides
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation degrees squaring square-root-meaning root-between root-of-two straight-line-angles triangle-sum triangle-kinds isosceles-angles pair-order
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Squares on the sides

<voice v="story">A new flagpole stands on Gullhaven's quay, 12 metres high. Corwen is to cut a rope that runs from its top to a ring in the ground, 5 metres from its foot.</voice><voice v="plain">A flagpole is 12 metres high. A rope is to run from its top to a ring in the ground, 5 metres from its foot.</voice>
How long must the rope be, if nobody climbs up with a tape?

## From before

```item PY1F1
prompt: Work out $4^{2} + 7^{2}$.
operands: 4, 7
topics: squaring
answer: type
calculator: no
slip: PY1F1A | added first, then squared | Square each number first, $16 + 49$.
```

```item PY1F2
prompt: A right triangle has an angle of 37°. What is its third angle, in degrees?
topics: triangle-kinds
answer: type
calculator: no
slip: PY1F2A | the right angle left out | The right angle takes 90° of the 180°. The other two share the rest.
```

## Before you start

You need paper, a pencil, a ruler and scissors.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Three squares

The pole stands upright on level ground. So the pole, the ground and the rope make a right triangle. The two sides that meet at the right angle are its short sides. The third side lies opposite the right angle, and is called the hypotenuse. Here it is the rope.

**Draw it.** Draw two lines that meet at a right angle, one 3 centimetres long and one 4. Join their ends and measure the third side. It is 5 centimetres long.

Now think of a square standing on each side:

```widget W01 right-squares
a: 3
b: 4
marks: numbers
shows: first | 9
shows: second | 16
shows: long | 25
```

The two small squares hold 9 and 16 square centimetres. The large one holds 25, and $9 + 16 = 25$. Is that luck, or is it always so?

## Why it is always so

Call the short sides $a$ and $b$, and the hypotenuse $c$. Draw a large square whose side is $a$ and $b$ end to end. Put four copies of the triangle in it, one in each corner, so that on every side of the large square an $a$ meets a $b$:

```widget W02 four-triangles
a: 5
b: 12
slid: 0
marks: names
move: off
```

What do the four triangles leave free? A tilted shape in the middle, and each of its sides is $c$. Is it really a square? Look at one of its corners. Three angles lie there on a straight line. An $a$ meets a $b$ there, so two of them are the triangle's two different acute angles, and those make 90° together ([The angles of a triangle](lesson:tri-01)). So the third is 90° too. The shape is a square on $c$, and its area is $c^{2}$.

Now leave the triangle at the bottom left where it is, and slide the other three without turning them. The top right one goes across the free square until it lies against the first. The top left one goes to the right, and the bottom right one goes up, each as far as it can. Then the four lie in pairs:

```widget W03 four-triangles
a: 5
b: 12
slid: 3
marks: names
move: off
```

Each pair makes a rectangle. What is left free now is two squares, one on $a$ and one on $b$. Their areas are $a^{2}$ and $b^{2}$.

It is the same large square, and the same four triangles lie in it. So the space they leave is equally large both times:

$a^{2} + b^{2} = c^{2}$

This is called Pythagoras' rule. In a right triangle, the squares on the two short sides are together as large as the square on the hypotenuse. We never used how long $a$ and $b$ are, so it holds for every right triangle.

Slide the triangles yourself. The number is the space that they leave free:

```widget W04 four-triangles
a: 5
b: 12
slid: 0
marks: numbers
move: on
shows: left | 169
```

You can also cut four such triangles out of paper, and push them about in a square you have drawn.

## How long is the rope?

The short sides are 5 and 12 metres. First add their squares:

```keys A01 entry=alg
5 × 5 + 12 × 12 ENTER
```

```keys A01 entry=rpn
5 ENTER 5 × 12 ENTER 12 × +
```

The screen shows <disp v="A01">169.0000</disp>. That is not the length of the rope. It is the area of the square on it. Which number times itself is 169?

```keys A02 entry=alg
√x 169 ENTER
```

```keys A02 entry=rpn after=A01
√x
```

The screen shows <disp v="A02">13.0000</disp>. The rope must be 13 metres long.

```item PY1T1
prompt: The short sides of a right triangle are 6 and 8 centimetres. How many centimetres long is the hypotenuse?
twin: A02
topics: long-side
answer: type
calculator: no
slip: PY1T1A | the sides added | That is the way along both short sides. The rule adds their squares, $36 + 64$.
slip: PY1T1B | the root forgotten | That is the area of the square on the hypotenuse. Which number times itself is that?
```

<entry e="alg">You can also type it in one line. The √x key puts everything after it under the root, up to ENTER:</entry><entry e="rpn">In one go:</entry>

```keys A03 entry=alg
√x 5 × 5 + 12 × 12 ENTER
```

```keys A03 entry=rpn
5 ENTER 5 × 12 ENTER 12 × + √x
```

The screen shows <disp v="A03">13.0000</disp> again.

## When it doesn't come out even

The hypotenuse is seldom a whole number. Take short sides of 2 and 3 centimetres. Then $c^{2} = 4 + 9 = 13$:

```keys B01 entry=alg
√x 2 × 2 + 3 × 3 ENTER
```

```keys B01 entry=rpn
2 ENTER 2 × 3 ENTER 3 × + √x
```

The screen shows <disp v="B01" e="alg">3.6056</disp><disp v="B01" e="rpn">≈3.6056</disp>. As with √2, that is close to the length, but not exactly it. The exact length is $\sqrt{13}$ centimetres.

```item PY1T2
prompt: The short sides of a right triangle are 5 and 7 centimetres. Which whole number of centimetres is the hypotenuse closest to?
twin: B01
topics: long-side root-between
answer: type
calculator: no
working: none
slip: PY1T2A | the sides added | The rule adds the squares of the sides, $25 + 49$, and then asks for the root.
slip: PY1T2B | the root forgotten | That is the area of the square on the hypotenuse. Which whole number, times itself, comes closest to it?
```

Could you add the sides first, and then square? $(2 + 3)^{2}$ is 25, not 13. Think of the four triangles again. The 25 is the whole large square, with the triangles in it. You want only what they leave free.

```why
ask: Why is the hypotenuse always shorter than the two short sides together?
because: The large square stands on the two short sides end to end. The square on the hypotenuse lies inside it and leaves room for four triangles, so it is smaller, and so is its side.
```

## Exercises

Make a quick sketch, work it out, and then check.

1. The short sides of a right triangle are 9 and 12 centimetres. How long is the hypotenuse?
2. A square has sides of 1 metre. How long is the line from one corner to the opposite one?
3. A field is a rectangle, 7 metres wide and 24 metres long. You walk straight across from corner to corner. How many metres do you save against walking along the two sides?

## Answers

1. The squares are 81 and 144:

   ```keys E01 entry=alg
   √x 9 × 9 + 12 × 12 ENTER
   ```

   ```keys E01 entry=rpn
   9 ENTER 9 × 12 ENTER 12 × + √x
   ```

   The screen shows <disp v="E01">15.0000</disp>. The hypotenuse is 15 centimetres long.

2. The line cuts the square into two right triangles with short sides of 1 metre. So $c^{2} = 1 + 1 = 2$:

   ```keys E02 entry=alg
   √x 2 ENTER
   ```

   ```keys E02 entry=rpn
   2 √x
   ```

   The screen shows <disp v="E02" e="alg">1.4142</disp><disp v="E02" e="rpn">≈1.4142</disp>. The line is exactly $\sqrt{2}$ metres long.

3. Straight across it is

   ```keys E03 entry=alg
   √x 7 × 7 + 24 × 24 ENTER
   ```

   ```keys E03 entry=rpn
   7 ENTER 7 × 24 ENTER 24 × + √x
   ```

   The screen shows <disp v="E03">25.0000</disp>. Along the two sides it is $7 + 24 = 31$ metres. You save $31 − 25 = 6$ metres.

## Mixed review

```item PY1M1
prompt: The short sides of a right triangle are 5 and 5 centimetres. What is the area of the square on the hypotenuse, in square centimetres?
topics: pythagoras-why
answer: type
calculator: no
slip: PY1M1A | sides added, then squared | That is the whole large square. The rule adds the two squares, $25 + 25$.
```

```item PY1M2
prompt: The top angle of an isosceles triangle is 68°. How many degrees is each base angle?
topics: isosceles-angles
answer: type
calculator: no
slip: PY1M2A | not halved | That is both base angles together. Each is half of it.
```

```item PY1M3
prompt: From the point (0, 0) you go to (6, 2). How many steps up is that?
topics: pair-order
answer: type
calculator: no
working: none
slip: PY1M3A | the first number taken | The first number says how far across, and the second how far up.
```

```item PY1M4
prompt: Two angles of a triangle are 33° and 52°. What is the third, in degrees?
topics: triangle-sum
answer: type
calculator: no
slip: PY1M4A | from a full turn | The angles of a triangle add to 180°, not 360°.
```
