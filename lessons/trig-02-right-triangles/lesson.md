---
id: trig-02
title: Right triangles
requires: setup shift-keys enter-copies stack-lift angle-unit sin-key
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael)
setup: BLUE MODE {mode} GOLD DISP FIX 4 BLUE ∡MODE DEG
display: FIX 4
---

# Right triangles

A right triangle has one square corner, a right angle of 90 degrees. Its longest side, across from
the right angle, is the hypotenuse. Pick one of the other two angles and call it $A$. The side across
from $A$ is the opposite side, and the side beside $A$ that is not the hypotenuse is the adjacent side.
In this picture the right angle is the square corner at the bottom left:

```
                 B
                 |\
                 | \
    opposite     |  \   hypotenuse
    (across      |   \
     from A)     |    \
                 |_    \
                 |_|____\ A
                 adjacent (beside A)
```

The sine, cosine and tangent of A are ratios of these sides:

```math sine-ratio name="the sine of an angle in a right triangle"
\sin A = \frac{\text{opposite}}{\text{hypotenuse}}
```

```math cosine-ratio name="the cosine of an angle in a right triangle"
\cos A = \frac{\text{adjacent}}{\text{hypotenuse}}
```

```math tangent-ratio name="the tangent of an angle in a right triangle"
\tan A = \frac{\text{opposite}}{\text{adjacent}}
```

They depend only on the angle, not on the size of the triangle. A triangle's three angles add up to
180 degrees, so two right triangles that share the angle A share all three angles, and one is a
scaled copy of the other: every side twice as long, say, and each ratio the same. So the calculator
can work them out for any angle, on SIN, COS and TAN, and give any side from one other side and an
angle, or an angle from two sides.

## From before

```item TR2F1
prompt: A circle has radius 5. How long is the arc for an angle of 0.4 radians?
topics: arc-length
answer: type
calculator: no
slip: TR2F1A | added them | Arc length is the radius times the angle in radians: $5 × 0.4$.
```

```item TR2F2
prompt: Work out $\frac{6}{10} ÷ \frac{2}{10}$.
topics: fraction-arithmetic
answer: type
calculator: no
slip: TR2F2A | multiplied instead | Dividing asks how many $\frac{2}{10}$s make $\frac{6}{10}$: three.
```

## Before you start

Every example starts fresh, except
where one says it carries on.

```keys setup
BLUE MODE {mode} GOLD DISP FIX 4 BLUE ∡MODE DEG
```

## A side from an angle

A 5 m ladder leans against a wall, at 70 degrees to the ground. The ladder is the hypotenuse; the
height it reaches up the wall is the side opposite the 70 degrees. By <eq ref="sine-ratio">, $\sin 70° = \text{height} ÷ 5$, and
multiplying both sides by 5 gives the height: $5 × \sin 70°$. On the stack, SIN works on X alone, so
the 5 waits in Y while 70 becomes $\sin 70°$, and × multiplies them:

```keys L01
5 ENTER 70 SIN ×
```

X shows <disp v="L01" m="33s,35s">4.6985</disp><disp v="L01" m="STU">≈4.6985</disp> m. The adjacent side is the ground between the ladder's foot and
the wall, so that distance is $5 × \cos 70°$:

```keys L02
5 ENTER 70 COS ×
```

X shows <disp v="L02" m="33s,35s">1.7101</disp><disp v="L02" m="STU">≈1.7101</disp> m.

```why
ask: Why do the height and the distance along the ground not add up to the ladder's 5 m?
because: They are the two shorter sides of a right triangle, and the ladder is the longest. It is their squares that add up to $5^{2}$, not the sides themselves.
```

Now a 6 m ladder at 65 degrees to the ground: how high up the wall does it reach?

```keys L01T twin=L01
6 ENTER 65 SIN ×
```

X holds 5.4378 m.

Tangent uses the two shorter sides. Standing 12 m from a tree, you look up 35 degrees to its top.
The triangle has its corner at your eye: the 12 m level with your eye is adjacent to the angle, and
the side opposite runs up from eye level to the top of the tree. So $\tan 35° = \text{that height} ÷ 12$,
and it is $12 × \tan 35°$:

```keys T01
12 ENTER 35 TAN ×
```

X shows <disp v="T01" m="33s,35s">8.4025</disp><disp v="T01" m="STU">≈8.4025</disp> m above your eye level; add the height of your eyes for the
whole tree.

## An angle from two sides

The other way round: given two sides, find the angle. That needs the inverse functions, which take a
ratio and give back the angle: ASIN, ACOS and ATAN, gold above SIN, COS and TAN (books write them
$\sin^{-1}$, $\cos^{-1}$ and $\tan^{-1}$). For a right triangle's angles, all between 0 and 90 degrees, they give the
angle meant; trig-03 shows that a sine belongs to more than one angle in general. A triangle with
sides 3, 4 and 5 is a right triangle: Pythagoras' rule says a triangle whose sides fit
$a^{2} + b^{2} = c^{2}$, with $c$ the longest, has a right angle, and $3^{2} + 4^{2} = 9 + 16 = 25 = 5^{2}$. The angle $A$
opposite the 3 has $\sin A = 3 ÷ 5$:

```keys A01
3 ENTER 5 ÷ GOLD ASIN
```

X shows <disp v="A01" m="33s,35s">36.8699</disp><disp v="A01" m="STU">≈36.8699</disp> degrees. The same angle has the 4 beside it, so $\cos A = 4 ÷ 5$:

```keys A02
4 ENTER 5 ÷ GOLD ACOS
```

X shows <disp v="A02" m="33s,35s">36.8699</disp><disp v="A02" m="STU">≈36.8699</disp> again. And $\tan A = 3 ÷ 4$:

```keys A03
3 ENTER 4 ÷ GOLD ATAN
```

X shows <disp v="A03" m="33s,35s">36.8699</disp><disp v="A03" m="STU">≈36.8699</disp>. Any two sides give the angle, through whichever ratio uses
those two.

```why
ask: Why is the angle opposite the 4 what is left of a right angle after 36.8699?
because: A triangle's three angles together make half a turn, and the right angle takes half of that, so the two sharp angles share the other half: together they make a right angle.
```

## Exercises

1. A ramp rises 1 m over 12 m measured along the ground. At what angle does it rise?
2. A 2.5 m ladder stands with its foot 0.7 m from a wall. What angle does it make with the ground,
   and how high up the wall does it reach?

## Answers

1. The rise is opposite the angle and the 12 m adjacent to it, so $\tan A = 1 ÷ 12$:

   ```keys E01
   1 ENTER 12 ÷ GOLD ATAN
   ```

   X shows <disp v="E01" m="33s,35s">4.7636</disp><disp v="E01" m="STU">≈4.7636</disp> degrees.

2. The 0.7 m is adjacent to the angle and the ladder is the hypotenuse, so $\cos A = 0.7 ÷ 2.5$:

   ```keys E02
   0.7 ENTER 2.5 ÷ GOLD ACOS
   ```

   X shows <disp v="E02" m="33s,35s">73.7398</disp><disp v="E02" m="STU">≈73.7398</disp> degrees. The height is $\sin A × 2.5$, with $A$ still in X: SIN,
   then typing 2.5 pushes $\sin A$ up to Y (as typing after any function does, exp-03), and × in
   either order gives the same:

   ```keys E02B after=E02
   SIN 2.5 ×
   ```

   X shows <disp v="E02B" m="33s,35s">2.4000</disp><disp v="E02B" m="STU">≈2.4000</disp> m. (Check with $0.7^{2} + 2.4^{2} = 2.5^{2}$.)

## Mixed review

```item TR2M1
prompt: A right triangle's two shorter sides are 6 and 8. How long is its hypotenuse?
topics: pythagoras
answer: type
calculator: no
slip: TR2M1A | added the sides | Square, add, then take the root: $36 + 64$ is 100, and $\sqrt{100}$ is 10.
```

```item TR2M2
prompt: 90° is $k × π$ radians. What is $k$?
topics: convert-angle
answer: type
calculator: no
slip: TR2M2A | divided the wrong way | π radians is 180°, so 90° is $90 ÷ 180$ of π.
```

```item TR2M3
prompt: In a right triangle with sides 7, 24 and hypotenuse 25, the side opposite angle $A$ is 7. What is $\sin A$?
topics: trig-ratios
answer: type
calculator: no
slip: TR2M3A | the cosine | Sine is opposite over hypotenuse: $7 ÷ 25$. $24 ÷ 25$ is the cosine.
```

```item TR2M4
prompt: An arc of 12 lies on a circle of radius 4. What is its angle in radians?
topics: arc-length
answer: type
calculator: no
slip: TR2M4A | multiplied | The angle is the arc divided by the radius: $12 ÷ 4$.
```
