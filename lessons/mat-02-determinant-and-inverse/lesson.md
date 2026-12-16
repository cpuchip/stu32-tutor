---
id: mat-02
title: The determinant and the inverse
requires: setup shift-keys soft-keys stack-levels change-sign last-x sto rcl clear-message equation-list cas-key slope no-or-every-solution perpendicular vector-length matrix-entry matrix-product matrix-sizes
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael)
modes: STU
modes_reason: The calculator's matrix keys are STU mode's alone (firmware unit 107's matrix screen); in 33s and 35s modes they say STU ONLY.
setup: BLUE MODE {mode} GOLD DISP FIX 2
display: FIX 2
---

# The determinant and the inverse

A drawing program leans and stretches a picture by multiplying every point of it by a matrix. Two questions follow. How
much bigger did the picture get? And can the program undo it? One number, the determinant, answers the first question,
and it also says whether there is an answer to the second.

## From before

```item MA2F1
prompt: What is the top entry of $\begin{bmatrix} 3 & 1 \\ 4 & 2 \end{bmatrix} × \begin{bmatrix} 1 \\ 2 \end{bmatrix}$?
topics: matrix-product
answer: type
calculator: no
slip: MA2F1A | went down the first column | It is the first row times the column: $3 × 1 + 1 × 2$.
```

```item MA2F2
prompt: What is the slope of the line $x + 2y = 3$?
topics: slope
answer: type
calculator: no
slip: MA2F2A | lost the minus | $2y = −x + 3$, so $y = −\frac{1}{2}x + \frac{3}{2}$.
```

## Before you start

The matrix keys are in STU mode only. They are on the CAS menu's fourth page, as in mat-01: open the equation list,
press CAS, then ▸ three times.

```keys setup
BLUE MODE {mode} GOLD DISP FIX 2
```

## What a matrix does to a square

Write a point as a column, its $x$ above its $y$. A 2×2 matrix times the column is another column, so the matrix moves
the point. Take

```math
A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}
```

and the square with corners (0, 0), (1, 0), (1, 1) and (0, 1), whose area is 1. Put the four corners side by side as the
columns of one 2×4 matrix, and one multiplication moves them all:

```keys Q01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 4 ENTER 1 ENTER 2 ENTER 3 ENTER NEW 2 4 0 ENTER 1 ENTER 1 ENTER 0 ENTER 0 ENTER 0 ENTER 1 ENTER 1 ENTER ×
```

X shows <disp v="Q01" kind="drawn">[[0,4,5,1],[0,2,5,3]]</disp>. Read it down the columns: the corners are now (0, 0),
(4, 2), (5, 5) and (1, 3). The corner (1, 0) went to the first column of $A$ and (0, 1) went to the second. The square has
become a leaning shape with two pairs of parallel sides, a parallelogram.

## The determinant

How big is the parallelogram? It fits in a box 5 wide and 5 high, whose area is 25. Four triangles and two small
rectangles fill the rest of the box. Two triangles are 4 by 2, so together they are 8. The other two are 1 by 3, so
together they are 3. Each rectangle is 1 by 2, so the pair is 4. That leaves $25 − 8 − 3 − 4 = 10$. The square's area was
1, so $A$ multiplied it by 10.

The same steps with letters leave one short rule. It is called the determinant, written $\det A$:

```math determinant name="the determinant of a 2 by 2 matrix"
\det \begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad − bc
```

Multiply down from the left, multiply up from the left, and take the second from the first. For $A$ it is
$4 × 3 − 1 × 2$. DET works it out:

```keys D01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 4 ENTER 1 ENTER 2 ENTER 3 ENTER DET
```

X shows <disp v="D01">10.00</disp>, the area from the box. Every shape is multiplied by the same number, not only this
square: a picture 6 square centimeters in area comes out as 60.

```why
ask: Why does one number do for every shape?
because: A picture can be cut into tiny squares. The matrix does the same thing to each one, so each tiny area is multiplied by the same 10, and so is their total.
```

A determinant can be negative. Type the rows of $A$ the other way round:

```keys D02
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 2 ENTER 3 ENTER 4 ENTER 1 ENTER DET
```

X shows <disp v="D02">-10.00</disp>. The area is still multiplied by 10. The minus says that the picture has also been
turned over, as in a mirror. Only a square matrix, with as many rows as columns, has a determinant.

## A determinant of 0

Now a matrix whose second row is twice its first:

```keys B01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 1 ENTER 2 ENTER 2 ENTER 4 ENTER DET
```

X shows <disp v="B01">0.00</disp>: $1 × 4 − 2 × 2$. Every picture comes out with no area at all. To see how, move the
square's corners. LASTx brings the matrix back:

```keys B02 after=B01
GOLD LASTx NEW 2 4 0 ENTER 1 ENTER 1 ENTER 0 ENTER 0 ENTER 0 ENTER 1 ENTER 1 ENTER ×
```

X shows <disp v="B02" kind="drawn">[[0,1,3,2],[0,2,6,4]]</disp>. The corners are (0, 0), (1, 2), (3, 6) and (2, 4). In each
one $y$ is twice $x$, so they are all on one line, and the square has been squashed flat.

This is the odd case from sys-01 again. Take the matrix's rows as the left sides of two equations, $x + 2y$ and $2x + 4y$. Both
lines have the slope $−\frac{1}{2}$, so the system has no solution, or every point of one line. A determinant of 0 says that
the two lines have the same slope.

```why
ask: Why does 0 mean the same slope?
because: When $b$ and $d$ are not 0, the lines have slopes $−\frac{a}{b}$ and $−\frac{c}{d}$. They are equal when $ad = bc$, and that is when $ad − bc$ is 0.
```

## The inverse

The inverse of a matrix undoes it. It is written $A^{−1}$, and it moves every point back to where it started. INV finds it:

```keys I01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 4 ENTER 1 ENTER 2 ENTER 3 ENTER STO A INV
```

X shows <disp v="I01" kind="drawn">[[3,-1],[-2,4]]÷10</disp>. The $\frac{1}{10}$ means that every entry is
divided by 10. For any 2×2 matrix the rule is this:

```math matrix-inverse name="the inverse of a 2 by 2 matrix"
\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{−1} = \frac{1}{ad − bc} \begin{bmatrix} d & −b \\ −c & a \end{bmatrix}
```

Swap $a$ and $d$, change the signs of $b$ and $c$, and divide by the determinant. Here the 4 and the 3 changed places, the
1 and the 2 became −1 and −2, and the 10 is the determinant.

A matrix times its inverse does something and then undoes it, so it moves nothing. Carry on:

```keys I03 after=I01
RCL A ×
```

X shows <disp v="I03" kind="drawn">[[1,0],[0,1]]</disp>. This is the identity matrix, with 1s down the diagonal and 0s
everywhere else. It is to matrices what 1 is to numbers: multiplying by it changes nothing.

Now undo one point. $A$ moved the corner (1, 1) to (5, 5). Multiply the inverse by (5, 5):

```keys U01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 4 ENTER 1 ENTER 2 ENTER 3 ENTER INV NEW 2 1 5 ENTER 5 ENTER ×
```

X shows <disp v="U01" kind="drawn">[[1],[1]]</disp>, the corner it came from.

If $A$ makes areas 10 times as big, the inverse must make them a tenth of the size:

```keys I02
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 4 ENTER 1 ENTER 2 ENTER 3 ENTER INV DET
```

X shows <disp v="I02" kind="drawn">1÷10</disp>, one tenth. The entries of this matrix are fractions, so its determinant is kept
as a fraction too.

## When there is no inverse

The rule divides by the determinant, so a determinant of 0 leaves no inverse. Ask for one anyway:

```keys S01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 1 ENTER 2 ENTER 2 ENTER 4 ENTER INV
```

The screen shows <disp v="S01" kind="message">SINGULAR</disp>. A singular matrix is one with no inverse. C clears the
message:

```keys S02 after=S01
C
```

X still holds the matrix, <disp v="S02" kind="drawn">[[1,2],[2,4]]</disp>.

```why
ask: Why can't the squashed square be undone?
because: This matrix puts the whole flat page onto one line, so many points land in the same place. From that place there is no way to tell which one to go back to.
```

## The cross product

The determinant gives the area between two vectors on a flat page. In space there is another way to it. The cross product
of two vectors is a third vector, at right angles to both, and its length is the area of the parallelogram they make.

Each of its numbers is a 2×2 determinant. Write [1, 2, 2] above [2, 1, −2]. For the first number, cover the first column:
$2 × (−2) − 2 × 1 = −6$. For the second, take the third column and then the first: $2 × 2 − 1 × (−2) = 6$. For the third,
cover the third column: $1 × 1 − 2 × 2 = −3$.

On the calculator, type each vector as a matrix with one row, and store the second in V for a check later. CROSS is on
the next page of matrix keys:

```keys C01
GOLD EQN CAS ▸ ▸ ▸ NEW 1 3 1 ENTER 2 ENTER 2 ENTER NEW 1 3 2 ENTER 1 ENTER 2 +/− ENTER STO V ▸ CROSS
```

X shows <disp v="C01" kind="drawn">[[-6,6,-3]]</disp>. Two vectors at right angles have a dot product of 0, as in vec-02.
Store the answer in C, bring back the second vector, and take the dot product with DOT:

```keys C02 after=C01
STO C RCL V ▸ DOT
```

X shows <disp v="C02">0.00</disp>, so the two are at right angles. The length of a vector is NORM, one page further on:

```keys C03 after=C02
RCL C ▸ ▸ NORM
```

X shows <disp v="C03">9.00</disp>. You can check this area by hand. Both vectors have length 3, and their dot product is
$2 + 2 − 4 = 0$, so the parallelogram is a square with sides of 3.

The cross product and the determinant agree. Give the columns of $A$ a third number, 0, so that they lie flat in space:

```keys C04
GOLD EQN CAS ▸ ▸ ▸ NEW 1 3 4 ENTER 2 ENTER 0 ENTER NEW 1 3 1 ENTER 3 ENTER 0 ENTER ▸ CROSS
```

X shows <disp v="C04" kind="drawn">[[0,0,10]]</disp>. It points straight up from the page, and its length is 10, the
determinant of $A$. The order matters here too: the other way round, every sign changes.

## Exercises

1. Work out $\det \begin{bmatrix} 4 & 3 \\ 2 & 5 \end{bmatrix}$ by hand, then check.
2. For which number $k$ does $\begin{bmatrix} 2 & 3 \\ 4 & k \end{bmatrix}$ have no inverse?
3. Find the inverse of $\begin{bmatrix} 2 & 1 \\ 5 & 3 \end{bmatrix}$ by hand, then check.
4. A triangle has corners (0, 0), (5, 1) and (2, 4). What is its area? It is half of a parallelogram.

## Answers

1. $4 × 5 − 3 × 2 = 14$:

   ```keys E01
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 4 ENTER 3 ENTER 2 ENTER 5 ENTER DET
   ```

   X shows <disp v="E01">14.00</disp>.

2. The determinant is $2k − 3 × 4$, which is 0 when $k = 6$. Then the second row is twice the first:

   ```keys E02
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 2 ENTER 3 ENTER 4 ENTER 6 ENTER DET
   ```

   X shows <disp v="E02">0.00</disp>.

3. The determinant is $2 × 3 − 1 × 5 = 1$, so there is nothing to divide by. Swap the 2 and the 3, and change the signs of
   the 1 and the 5:

   ```keys E03
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 2 ENTER 1 ENTER 5 ENTER 3 ENTER INV
   ```

   X shows <disp v="E03" kind="drawn">[[3,-1],[-5,2]]</disp>.

4. Put (5, 1) and (2, 4) in the columns. The parallelogram's area is $5 × 4 − 2 × 1$, and the triangle is half of it:

   ```keys E04
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 5 ENTER 2 ENTER 1 ENTER 4 ENTER DET 2 ÷
   ```

   X shows <disp v="E04">9.00</disp>.

## Mixed review

```item MA2M1
prompt: What is $\det \begin{bmatrix} 5 & 2 \\ 3 & 4 \end{bmatrix}$?
topics: determinant
answer: type
calculator: no
slip: MA2M1A | added the two products | Take the second from the first: $5 × 4 − 2 × 3$.
```

```item MA2M2
prompt: A 3×2 matrix times a 2×4 matrix: how many columns does the answer have?
topics: matrix-sizes
answer: type
calculator: no
working: none
slip: MA2M2A | gave the rows | The outside numbers are 3 and 4, rows first, so the answer is 3×4.
```

```item MA2M3
prompt: A matrix has determinant 4. It moves a shape of area 3. What is the new area?
topics: determinant
answer: type
calculator: no
slip: MA2M3A | added | The determinant multiplies the area: $4 × 3$.
```

```item MA2M4
prompt: The vectors [2, k] and [6, −4] are at right angles. What is $k$?
topics: perpendicular
answer: type
calculator: no
slip: MA2M4A | the sign the wrong way round | The dot product is 0: $2 × 6 − 4k = 0$, so $4k = 12$.
```
