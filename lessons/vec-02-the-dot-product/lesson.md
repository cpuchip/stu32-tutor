---
id: vec-02
title: The dot product
requires: setup shift-keys soft-keys stack-levels enter-copies change-sign angle-unit inverse-trig vector-entry vector-scale vector-length
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael)
modes: 35s STU
modes_reason: 33s mode has no vectors, so choose 35s or STU
# record, firmware 041
setup: BLUE MODE {mode} GOLD DISP FIX 2 BLUE ∡MODE DEG
display: FIX 2
---

# The dot product

Two vectors can point the same way, opposite ways, or anywhere between. One number measures how much they agree: the
dot product. Multiply the numbers that match, across by across and up by up, and add what you get. For [1, 2] and
[3, 4] it is $1 × 3 + 2 × 4$, which is 11. It is written with a raised dot, $u \cdot v$, and it is a number, not a
vector. In space the third numbers are multiplied and added too:

```math dot-product name="the dot product of u = [a, b, c] and v = [d, e, f]"
u \cdot v = ad + be + cf
```

From that one number come the angle between two vectors and how far one goes along the other, and on the
calculator it is one key.

## From before

```item VC2F1
prompt: How long is the vector [2, 6, 9]?
topics: vector-length
answer: type
calculator: no
slip: VC2F1A | added the numbers | A length is Pythagoras: square each number, add, then take the square root of $4 + 36 + 81$.
```

```item VC2F2
prompt: Work out $0.6^{2} + 0.8^{2}$.
topics: x-squared
answer: type
calculator: no
slip: VC2F2A | added without squaring | Square each first: $0.36 + 0.64$.
```

## Before you start

The angles here are in degrees. Every example starts fresh, except where one says it carries on.

```keys setup
BLUE MODE {mode} GOLD DISP FIX 2 BLUE ∡MODE DEG
```

## The dot product

× of two vectors gives their dot product. Put one vector in Y and the other in X, as for any ×. For [1, 2] and
[3, 4], the products are $1 × 3 = 3$ and $2 × 4 = 8$, and their sum is $3 + 8 = 11$:

```keys D01
BLUE CMPLX [ 1 GOLD , 2 ENTER BLUE CMPLX [ 3 GOLD , 4 ×
```

X shows <disp v="D01">11.00</disp>: a number, where the two vectors were.

```why
ask: Why is the dot product of [1, 2] and [3, 4] equal to 11?
because: Across times across is 3, up times up is 8, and the dot product adds them: 3 and 8 make 11.
```

In space, three products. For [2, −1, 3] and [4, 5, 1]:

```keys D02
BLUE CMPLX [ 2 GOLD , 1 +/− GOLD , 3 ENTER BLUE CMPLX [ 4 GOLD , 5 GOLD , 1 ×
```

X shows <disp v="D02">6.00</disp>: $8 − 5 + 3$.

## At right angles

[2, 3] and [3, −2] are at right angles: turn [2, 3] a quarter turn clockwise and you get [3, −2]. Their dot
product:

```keys R01
BLUE CMPLX [ 2 GOLD , 3 ENTER BLUE CMPLX [ 3 GOLD , 2 +/− ×
```

X shows <disp v="R01">0.00</disp>. Two vectors at right angles always have a dot product of 0, and a dot product of
0 means the two are at right angles. That is the quickest test there is.

The sign says more. Vectors less than a right angle apart have a positive dot product; more than a right angle apart,
a negative one. [4, 1] and [−1, 2] point more than a quarter turn apart:

```keys R02
BLUE CMPLX [ 4 GOLD , 1 ENTER BLUE CMPLX [ 1 +/− GOLD , 2 ×
```

X shows <disp v="R02">-2.00</disp>.

## The angle between two vectors

The dot product is the two lengths multiplied, times the cosine of the angle between the vectors. So dividing by
both lengths leaves the cosine, and ACOS gives the angle:

```math angle-between name="the angle θ between vectors u and v"
\cos θ = \frac{u \cdot v}{|u| \times |v|}
```

The angle between [3, 4] and [5, 12], a step at a time. The dot product first:

```keys A01
BLUE CMPLX [ 3 GOLD , 4 ENTER BLUE CMPLX [ 5 GOLD , 12 ×
```

X shows <disp v="A01">63.00</disp>. Now divide by the length of [3, 4], which is 5:

```keys A01B after=A01
BLUE CMPLX [ 3 GOLD , 4 GOLD ABS ÷
```

X shows <disp v="A01B">12.60</disp>. Then by the length of [5, 12], which is 13:

```keys A01C after=A01B
BLUE CMPLX [ 5 GOLD , 12 GOLD ABS ÷
```

X shows <disp v="A01C" m="35s">0.97</disp><disp v="A01C" m="STU">≈0.97</disp>, the cosine of the angle: 63 divided
by 65, the product of the two lengths. ACOS, gold above COS, turns it into the angle:

```keys A01D after=A01C
GOLD ACOS
```

X shows <disp v="A01D" m="35s">14.25</disp><disp v="A01D" m="STU">≈14.25</disp> degrees.

```why
ask: Why is the cosine 63 divided by 65?
because: The dot product is 63, and the bottom of the fraction is the two lengths multiplied, which is 65.
```

The same keys for [3, 4] and [−5, −12], which point almost opposite ways:

```keys A02
BLUE CMPLX [ 3 GOLD , 4 ENTER BLUE CMPLX [ 5 +/− GOLD , 12 +/− × BLUE CMPLX [ 3 GOLD , 4 GOLD ABS ÷ BLUE CMPLX [ 5 +/− GOLD , 12 +/− GOLD ABS ÷ GOLD ACOS
```

X shows <disp v="A02" m="35s">165.75</disp><disp v="A02" m="STU">≈165.75</disp> degrees: the dot product was
negative, so the angle is more than a right angle.

## Along another vector

How far does [2, 5] go in the direction of [3, 4]? Its dot product with [3, 4] divided by the length of [3, 4]:

```keys P01
BLUE CMPLX [ 2 GOLD , 5 ENTER BLUE CMPLX [ 3 GOLD , 4 × BLUE CMPLX [ 3 GOLD , 4 GOLD ABS ÷
```

X shows <disp v="P01">5.20</disp>: the dot product 26, divided by 5. The part of [2, 5] that lies along [3, 4] is
5.2 times the direction of [3, 4], the vector of length 1 from vec-01. Make the direction and multiply:

```keys P02 after=P01
BLUE CMPLX [ 3 GOLD , 4 ENTER GOLD ABS ÷ ×
```

X shows <disp v="P02">[3.12,4.16]</disp>. What is left over, [2, 5] minus that, is at right angles to [3, 4].

```math projection name="the part of u along v"
p = \frac{u \cdot v}{|v|} \times \frac{v}{|v|}
```

There is another way of multiplying two vectors in space, the cross product. × doesn't give it. In STU mode the
calculator has a key for it, CROSS, on its matrix menus. CROSS takes vectors typed as matrices, not the ones typed
with [ as here.

## Exercises

1. Are [6, −4] and [2, 3] at right angles?
2. Find the angle between [1, 2, 2] and [2, −1, 2].
3. A rope pulls a sled with a force of [30, 40] newtons while the sled moves [5, 0] metres. The work done, in joules,
   is the dot product of the force and the move. How much work is done?

## Answers

1. Their dot product:

   ```keys E01
   BLUE CMPLX [ 6 GOLD , 4 +/− ENTER BLUE CMPLX [ 2 GOLD , 3 ×
   ```

   X shows <disp v="E01">0.00</disp>, so yes: $12 − 12 = 0$.

2. Both lengths are 3. The dot product, divided by each length, then ACOS:

   ```keys E02
   BLUE CMPLX [ 1 GOLD , 2 GOLD , 2 ENTER BLUE CMPLX [ 2 GOLD , 1 +/− GOLD , 2 × BLUE CMPLX [ 1 GOLD , 2 GOLD , 2 GOLD ABS ÷ BLUE CMPLX [ 2 GOLD , 1 +/− GOLD , 2 GOLD ABS ÷ GOLD ACOS
   ```

   X shows <disp v="E02" m="35s">63.61</disp><disp v="E02" m="STU">≈63.61</disp> degrees: the cosine is $\frac{4}{9}$.

3. The dot product of the force and the move:

   ```keys E03
   BLUE CMPLX [ 30 GOLD , 40 ENTER BLUE CMPLX [ 5 GOLD , 0 ×
   ```

   X shows <disp v="E03">150.00</disp> joules. Only the pull along the move does work.

## Mixed review

```item VC2M1
prompt: What is the dot product of [3, −2] and [4, 5]?
topics: dot-product
answer: type
calculator: no
slip: VC2M1A | the minus dropped | Up times up is $−2 × 5 = −10$, so the sum is $12 − 10$.
```

```item VC2M2
prompt: A point is at $r = 6$ and angle 90°. What is its $y$?
topics: to-rect
answer: type
calculator: no
slip: VC2M2A | the cosine's | That is $x$, $6 × \cos 90°$. $y$ is $6 × \sin 90°$, and $\sin 90°$ is 1.
```

```item VC2M3
prompt: Two vectors have a dot product of 0. What is the angle between them, in degrees?
topics: perpendicular
answer: type
calculator: no
working: none
slip: VC2M3A | 0 degrees | A dot product of 0 means the cosine is 0, and the cosine is 0 at 90°.
```

```item VC2M4
prompt: What is the second number of 3 times [2, −5]?
topics: vector-scale
answer: type
calculator: no
slip: VC2M4A | added 3 | Each number is multiplied by 3: $3 × −5$.
```
