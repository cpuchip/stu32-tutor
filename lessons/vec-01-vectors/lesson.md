---
id: vec-01
title: Vectors
requires: setup shift-keys soft-keys stack-levels enter-copies change-sign clear-message pythagoras to-polar
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael)
modes: 35s STU
modes_reason: 33s mode has no vectors, so choose 35s or STU
# record, firmware 041
setup: BLUE MODE {mode} GOLD DISP FIX 2
display: FIX 2
---

# Vectors

A walk across a field can be told as a list of moves: 3 steps east and 1 north, then 1 east and 4 north. Each
move is a vector: how far across and how far up, together. A vector is written as its numbers in square brackets,
across first, so the first move is [3, 1]. Drawn, it is an arrow from where the move starts to where it ends, and the
same move starting somewhere else is the same vector. Only its length and its direction matter, not where it starts.

A move in space needs a third number, how far out: [2, 3, 6] is 2 across, 3 up and 6 out. The calculator keeps
vectors of up to three numbers, adds them, stretches them and measures them, all on the stack.

## From before

```item VC1F1
prompt: Work out $(−5)^{2} + 2^{2}$.
topics: x-squared
answer: type
calculator: no
slip: VC1F1A | squared without the sign | The minus is inside the brackets, so it is squared too: $(−5)^{2}$ is 25.
```

```item VC1F2
prompt: How far is the point (−6, 8) from O?
topics: to-polar
answer: type
calculator: no
slip: VC1F2A | added the coordinates | The distance is Pythagoras: square each coordinate and add, $36 + 64$, then take the square root.
```

## Before you start

The calculator keeps vectors in 35s and STU modes. This lesson shows two decimal places, so a vector of three
numbers fits on one line. Every example starts fresh, except where one says it carries on.

```keys setup
BLUE MODE {mode} GOLD DISP FIX 2
```

## Typing a vector

The CMPLX menu, blue above +/−, has [ as its fourth soft key: it starts a vector. Type the first number, then the
gold comma (gold above the point) and the next. ENTER ends the vector, as it ends a number. For [3, 4]:

```keys V01
BLUE CMPLX [ 3 GOLD , 4 ENTER
```

X shows <disp v="V01">[3.00,4.00]</disp>. The whole vector is one value on the stack: ENTER copied it into Y, as it
copies a number.

A negative number in a vector takes +/− after its digits, as any number does. For [2, −3, 6]:

```keys V02
BLUE CMPLX [ 2 GOLD , 3 +/− GOLD , 6 ENTER
```

X shows <disp v="V02">[2.00,-3.00,6.00]</disp>.

Three numbers is the most a vector holds. A third comma is not refused, though: it is skipped, and the next
digits join the third number. Typing [1, 2, 3, 4]:

```keys V03
BLUE CMPLX [ 1 GOLD , 2 GOLD , 3 GOLD , 4 ENTER
```

X shows <disp v="V03">[1.00,2.00,34.00]</disp>, not what was meant. Check a vector on the screen before you use it.

## Adding vectors

Two moves, one after the other, make one move: add the across numbers, and add the up numbers. The walk's first two
moves, [3, 1] and then [1, 4], end at $3 + 1 = 4$ across and $1 + 4 = 5$ up. Drawn, the second arrow starts where
the first ends, and their sum runs from the first one's start to the second one's end. The calculator adds vectors
with +, as it adds numbers:

```keys A01
BLUE CMPLX [ 3 GOLD , 1 ENTER BLUE CMPLX [ 1 GOLD , 4 +
```

X shows <disp v="A01">[4.00,5.00]</disp>.

```why
ask: Why is the sum [4, 5] and not [3, 1] beside [1, 4]?
because: The second move starts where the first ends, so the across moves add, 3 and 1 make 4, and so do the up moves, 1 and 4 make 5.
```

Subtracting works number by number too. [6, 2] − [1, 5] is the move that gets from the end of [1, 5] to the end of
[6, 2], both starting from one place:

```keys A02
BLUE CMPLX [ 6 GOLD , 2 ENTER BLUE CMPLX [ 1 GOLD , 5 −
```

X shows <disp v="A02">[5.00,-3.00]</disp>: 5 across and 3 down.

Only vectors with the same count of numbers can be added. A move on the ground and a move in space don't match number for number:

```keys A03
BLUE CMPLX [ 1 GOLD , 2 ENTER BLUE CMPLX [ 1 GOLD , 2 GOLD , 3 +
```

The screen shows <disp v="A03" kind="message">INVALID DATA</disp>, and both vectors are left as they were. Press C to
clear the message:

```keys A04 after=A03
C
```

## A number times a vector

Twice a move is the same move made twice: [3, 4] times 2 is [6, 8], each number doubled. The arrow points the same
way and is twice as long. Put the vector in Y and the number in X, and press ×:

```keys S01
BLUE CMPLX [ 3 GOLD , 4 ENTER 2 ×
```

X shows <disp v="S01">[6.00,8.00]</disp>.

Times −1 turns a vector round: the same length, the opposite direction.

```keys S02
BLUE CMPLX [ 3 GOLD , 4 ENTER 1 +/− ×
```

X shows <disp v="S02">[-3.00,-4.00]</disp>. Dividing a vector by a number divides each of its numbers, so dividing by 2 halves it:

```keys S03
BLUE CMPLX [ 6 GOLD , 8 ENTER 2 ÷
```

X shows <disp v="S03">[3.00,4.00]</disp>, half of [6, 8].

## How long a vector is

A vector's length is how far its move goes, start to end. Across and up are the two shorter sides of a right
triangle, and the move is its hypotenuse, so Pythagoras gives the length. For [3, 4], $\sqrt{3^{2} + 4^{2}} = 5$. It
is the distance $r$ of trig-04, the point (3, 4) from O. A length is written between bars, $|v|$, and in space the
third number joins the sum:

```math vector-length name="a vector's length from its three numbers"
|v| = \sqrt{x^{2} + y^{2} + z^{2}}
```

ABS, gold above +/−, gives a vector's length, as it gives a number's size:

```keys L01
BLUE CMPLX [ 3 GOLD , 4 GOLD ABS
```

X shows <disp v="L01">5.00</disp>. The length of [2, 3, 6]:

```keys L02
BLUE CMPLX [ 2 GOLD , 3 GOLD , 6 GOLD ABS
```

X shows <disp v="L02">7.00</disp>.

```why
ask: Why is the length of [2, 3, 6] exactly 7?
because: 2 squared, 3 squared and 6 squared add up to 7 squared, so the square root of their sum is 7 exactly.
```

Any vector whose numbers are not all 0, divided by its own length, keeps its direction and has length 1. Keep a copy of the vector with ENTER, take
the length of the copy, and divide:

```keys L03
BLUE CMPLX [ 3 GOLD , 4 ENTER GOLD ABS ÷
```

X shows <disp v="L03">[0.60,0.80]</disp>: [3, 4] divided by 5, the direction of [3, 4] with nothing else.

## Exercises

1. A boat goes [5, −2] and then [−1, 6]. Where does it end, and how far is that from where it started?
2. How long is the vector [1, 2, 2]?
3. Find the vector of length 1 in the direction of [6, −8].

## Answers

1. Add the two moves:

   ```keys E01
   BLUE CMPLX [ 5 GOLD , 2 +/− ENTER BLUE CMPLX [ 1 +/− GOLD , 6 +
   ```

   X shows <disp v="E01">[4.00,4.00]</disp>: 4 across and 4 up from the start. Its length is how far:

   ```keys E01B after=E01
   GOLD ABS
   ```

   X shows <disp v="E01B" m="35s">5.66</disp><disp v="E01B" m="STU">≈5.66</disp>, which is $\sqrt{32}$.

2. ABS of [1, 2, 2]:

   ```keys E02
   BLUE CMPLX [ 1 GOLD , 2 GOLD , 2 GOLD ABS
   ```

   X shows <disp v="E02">3.00</disp>: $1 + 4 + 4 = 9$, and 9 is 3 squared.

3. Divide [6, −8] by its length, 10:

   ```keys E03
   BLUE CMPLX [ 6 GOLD , 8 +/− ENTER GOLD ABS ÷
   ```

   X shows <disp v="E03">[0.60,-0.80]</disp>.

## Mixed review

```item VC1M1
prompt: How long is the vector [7, 24]?
topics: vector-length
answer: type
calculator: no
slip: VC1M1A | added the numbers | A length is Pythagoras: $\sqrt{49 + 576}$.
```

```item VC1M2
prompt: $\sin A = 0.5$, and $A$ is between 0° and 90°. What is $A$ in degrees?
topics: inverse-trig
answer: type
calculator: no
slip: VC1M2A | the cosine's angle | That angle has a cosine of 0.5. The sine is 0.5 at 30°.
```

```item VC1M3
prompt: What is the first number of [4, −1] + [−7, 3]?
topics: vector-add
answer: type
calculator: no
slip: VC1M3A | subtracted | The first numbers add: $4 + (−7)$.
```

```item VC1M4
prompt: How far is the point (20, −21) from O?
topics: to-polar
answer: type
calculator: no
slip: VC1M4A | added the coordinates | Square each coordinate and add, $400 + 441$, then take the square root.
```
