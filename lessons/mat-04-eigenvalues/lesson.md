---
id: mat-04
title: Eigenvalues and eigenvectors
requires: setup shift-keys soft-keys stack-levels change-sign swap-roll sto rcl clear-message equation-list cas-key quadratic quadratic-formula negative-discriminant complex complex-roots elimination perpendicular matrix-entry matrix-product matrix-scale matrix-moves determinant determinant-zero matrix-inverse
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael)
modes: STU
modes_reason: it uses the matrix keys on the CAS menu, and only STU mode has that menu
# record, the matrix screen is firmware unit 107
setup: BLUE MODE {mode} GOLD DISP FIX 2
display: FIX 2
---

# Eigenvalues and eigenvectors

A matrix moves the points of a picture, and as a rule most arrows drawn on the picture end up pointing a new way. But a few
special directions may not turn at all. Along those, the matrix only stretches. They are the simplest way to see what a
matrix does, and they tell you what happens when it is used again and again.

## From before

```item MA4F1
prompt: What is the larger solution of $x^{2} − 5x + 6 = 0$?
topics: quadratic-formula
answer: type
calculator: no
slip: MA4F1A | gave the smaller one | The solutions are $\frac{5 + 1}{2}$ and $\frac{5 − 1}{2}$.
```

```item MA4F2
prompt: What is the top entry of $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} × \begin{bmatrix} 1 \\ 1 \end{bmatrix}$?
topics: matrix-product
answer: type
calculator: no
slip: MA4F2A | stopped after the first product | It is the whole first row times the column: $2 × 1 + 1 × 1$.
```

## Before you start

The matrix keys are in STU mode only. Open the equation list, press CAS, then ▸ three times. This lesson uses the last
page of them, two more ▸ on: NORM, PROJ, EIGEN, EIGVC and CPLX.

```keys setup
BLUE MODE {mode} GOLD DISP FIX 2
```

## A direction that doesn't turn

Take the matrix from mat-02:

```math
A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}
```

Store it in A, and see where it sends the arrow from (0, 0) to (1, 0):

```keys V01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 4 ENTER 1 ENTER 2 ENTER 3 ENTER STO A NEW 2 1 1 ENTER 0 ENTER ×
```

X shows <disp v="V01" kind="drawn">[[4],[2]]</disp>. The arrow pointed along the page, and now it points up as well. It has
turned. Now the arrow to (1, 1):

```keys V02 after=V01
RCL A NEW 2 1 1 ENTER 1 ENTER ×
```

X shows <disp v="V02" kind="drawn">[[5],[5]]</disp>. This arrow has not turned. It points the same way and is 5 times as
long.

An arrow that a matrix only stretches is an eigenvector of the matrix, and the number it is stretched by is its
eigenvalue. The eigenvalue is written λ, the Greek letter lambda. So for an eigenvector $v$:

```math
A × v = λv
```

"Stretched" covers more than longer. If λ is between 0 and 1 the arrow gets shorter, and if λ is negative it points the
opposite way along the same line. It is still an eigenvector, because it stays on its line.

The arrow of length 0 goes to itself under every matrix, so it doesn't count.

## Finding the eigenvalues

Trying arrows one at a time would take all day. There is a way to find λ first.

Multiplying by λ is the same as multiplying by λ times the identity matrix, which is written $I$. So $A × v = λv$ says
that the matrix $A − λI$ sends $v$ to 0. A matrix that has an inverse can't do that. The inverse would have to bring $v$ back
from 0, but every matrix sends 0 to 0, and $v$ is not 0. So $A − λI$ has no inverse, and its determinant is 0:

```math eigenvalue-equation name="the equation for a matrix's eigenvalues"
\det(A − λI) = 0
```

$A − λI$ is $A$ with λ taken from each number on the diagonal:

```math
\det \begin{bmatrix} 4 − λ & 1 \\ 2 & 3 − λ \end{bmatrix} = (4 − λ)(3 − λ) − 1 × 2
```

Multiply out, and the equation is $λ^{2} − 7λ + 10 = 0$. That is a quadratic, so you can solve it. It is
$(λ − 2)(λ − 5) = 0$, and the eigenvalues are 2 and 5.

With letters, for any 2×2 matrix:

```math eigenvalue-quadratic name="the eigenvalue equation of a 2 by 2 matrix"
λ^{2} − (a + d)λ + (ad − bc) = 0
```

The middle number is the sum of the diagonal with its sign changed, and the last is the determinant. They give a quick check: the two
eigenvalues add to $a + d$ and multiply to the determinant. Here $2 + 5 = 7$ and $2 × 5 = 10$.

EIGEN finds them. Its answer is a report, like the one SOLVE gives:

```keys G01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 4 ENTER 1 ENTER 2 ENTER 3 ENTER ▸ ▸ EIGEN
```

The screen shows <disp v="G01" kind="message">SOLVED</disp>. ▼ goes down to the first one:

```keys G02 after=G01
▼
```

It is <disp v="G02" kind="message">X=2</disp>. The calculator calls the unknown X, not λ. Once more:

```keys G03 after=G02
▼
```

The second is <disp v="G03" kind="message">X=5</disp>. ENTER copies the one you are looking at:

```keys G04 after=G03
ENTER
```

X shows <disp v="G04">5.00</disp>, and the matrix is in Y.

## Finding the eigenvectors

Put each eigenvalue back, and look for the arrow that goes to 0. Take λ = 5 first:

```math
\begin{bmatrix} 4 − 5 & 1 \\ 2 & 3 − 5 \end{bmatrix} × \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}
```

The rows say $−x + y = 0$ and $2x − 2y = 0$. Both say $y = x$. The second row says nothing new: the determinant is
0, so one row is a multiple of the other. So any arrow with $y = x$ will do, and the simplest is [1, 1], the one found by trying.

Now λ = 2. The rows say $2x + y = 0$, twice. So $y = −2x$, and the simplest arrow is [1, −2].

EIGVC finds both at once. It opens as pages, and the first page lists the eigenvalues:

```keys P01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 4 ENTER 1 ENTER 2 ENTER 3 ENTER ▸ ▸ EIGVC
```

The first page says <disp v="P01" kind="message">SOLVED: X=2; X=5</disp>. ▼ turns to the page for 2, which shows its
eigenvector. ENTER copies the eigenvector to X as a column:

```keys P02 after=P01
▼ ENTER
```

X shows <disp v="P02" kind="drawn">[[1],[-2]]</disp>, the one found by hand. The matrix is in Y, so × checks it:

```keys P03 after=P02
×
```

X shows <disp v="P03" kind="drawn">[[2],[-4]]</disp>, twice the eigenvector. The page for 5 is one ▼ further on:

```keys P04
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 4 ENTER 1 ENTER 2 ENTER 3 ENTER ▸ ▸ EIGVC ▼ ▼ ENTER
```

X shows <disp v="P04" kind="drawn">[[1],[1]]</disp>.

```why
ask: Why is there a whole line of eigenvectors, not one?
because: If an arrow is only stretched, so is an arrow twice as long in the same direction. The eigenvector names a direction, and any length of it will do.
```

Now you can see the whole of what $A$ does. It stretches the page by 2 along one line and by 5 along another. That is why
it multiplies areas by 10.

## When every direction turns

This matrix turns the page a quarter turn to the left. It sends (1, 0) to (0, 1), and (0, 1) to (−1, 0):

```math
\begin{bmatrix} 0 & −1 \\ 1 & 0 \end{bmatrix}
```

Every arrow turns, so there should be no eigenvector to draw. The equation agrees: $λ^{2} + 1 = 0$, and no real number has
a square of −1.

```keys R01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 0 ENTER 1 +/− ENTER 1 ENTER 0 ENTER ▸ ▸ EIGEN
```

The screen shows <disp v="R01" kind="message">NO REAL ROOTS. MATRIX3 CPLX ON</disp>. The second half is advice: CPLX, on
the third matrix page, turns complex answers on. C closes the report. Then turn CPLX on, and ask again:

```keys R02 after=R01
C ▸ ▸ CPLX EIGEN ▼
```

The first answer is <disp v="R02" kind="message">X=-0i1</disp>, which is $−i$. The next:

```keys R03 after=R02
▼
```

<disp v="R03" kind="message">X=0i1</disp> is $i$. They are a conjugate pair, like the complex roots in poly-04. For a 2×2
matrix of real numbers, complex eigenvalues are the sign that it turns every direction. Close the report, press CPLX again to turn it off, and ask
once more to be sure:

```keys R04 after=R03
C ▸ ▸ CPLX EIGEN
```

The screen shows <disp v="R04" kind="message">NO REAL ROOTS. MATRIX3 CPLX ON</disp>, so it is off.

## The long run

A town has two bakeries. Each week, 9 in 10 of North's customers come back to North and the rest go to South. Of South's
customers, 8 in 10 come back and the rest go to North. Each column says where one shop's customers go next:

```math
M = \begin{bmatrix} 0.9 & 0.2 \\ 0.1 & 0.8 \end{bmatrix}
```

Start with all 300 customers at North. C closes the last report. One week later:

```keys L01 after=R04
C GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 0.9 ENTER 0.2 ENTER 0.1 ENTER 0.8 ENTER STO M NEW 2 1 300 ENTER 0 ENTER ×
```

X shows <disp v="L01" kind="drawn">[[270],[30]]</disp>. For the next week, bring back M. It has to go on the left, so swap
the two before you multiply:

```keys L02 after=L01
RCL M x↔y ×
```

X shows <disp v="L02" kind="drawn">[[249],[51]]</disp>. Where is this heading? Ask for the eigenvectors:

```keys L03
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 0.9 ENTER 0.2 ENTER 0.1 ENTER 0.8 ENTER ▸ ▸ EIGVC
```

The first page says <disp v="L03" kind="message">SOLVED: X=7÷10; X=1</disp>. An eigenvalue of 1 means a direction that the
matrix leaves exactly as it is. Its page is the second one down:

```keys L04 after=L03
▼ ▼ ENTER
```

X shows <disp v="L04" kind="drawn">[[1],[1÷2]]</disp>. Any length will do, so double it: [2, 1], two customers at North for
every one at South. With 300 customers that is 200 and 100, and once they are there the numbers stop changing.

```why
ask: Why do the customers end up in that direction?
because: Any start is a mix of the two eigenvectors. Each week the part along the first is multiplied by $\frac{7}{10}$, so it fades away. The part along the second is multiplied by 1, so it stays.
```

## Exercises

1. Find the eigenvalues and eigenvectors of $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ by hand, then check. What angle
   do the eigenvectors make?
2. Is [1, 2] an eigenvector of $\begin{bmatrix} 1 & 2 \\ 4 & 3 \end{bmatrix}$? If so, what is its eigenvalue?
3. Does $\begin{bmatrix} 1 & −2 \\ 2 & 1 \end{bmatrix}$ leave any direction unturned?
4. Use EIGVC to find the eigenvalues of this 3×3 matrix. Which one could you have seen without it?

   $\begin{bmatrix} 2 & 1 & 0 \\ 1 & 2 & 0 \\ 0 & 0 & 5 \end{bmatrix}$

## Answers

1. The diagonal adds to 4 and the determinant is 3, so $λ^{2} − 4λ + 3 = 0$, and the eigenvalues are 1 and 3:

   ```keys E01
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 2 ENTER 1 ENTER 1 ENTER 2 ENTER ▸ ▸ EIGVC
   ```

   The first page says <disp v="E01" kind="message">SOLVED: X=1; X=3</disp>. For 1, the rows say $x + y = 0$:

   ```keys E01B after=E01
   ▼ ENTER
   ```

   X shows <disp v="E01B" kind="drawn">[[1],[-1]]</disp>. For 3, the rows say $y = x$, so the eigenvector is [1, 1]. Their
   dot product is $1 × 1 + (−1) × 1 = 0$, so they are at right angles.

2. Multiply and see:

   ```keys E02
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 1 ENTER 2 ENTER 4 ENTER 3 ENTER NEW 2 1 1 ENTER 2 ENTER ×
   ```

   X shows <disp v="E02" kind="drawn">[[5],[10]]</disp>. That is 5 times [1, 2], so yes, and the eigenvalue is 5.

3. No. The equation is $λ^{2} − 2λ + 5 = 0$, and its discriminant is $4 − 20$, which is negative:

   ```keys E03
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 1 ENTER 2 +/− ENTER 2 ENTER 1 ENTER ▸ ▸ EIGEN
   ```

   The screen shows <disp v="E03" kind="message">NO REAL ROOTS. MATRIX3 CPLX ON</disp>. The complex ones are $1 + 2i$ and
   $1 − 2i$.

4. 1, 3 and 5. C closes the last report first:

   ```keys E04 after=E03
   C GOLD EQN CAS ▸ ▸ ▸ NEW 3 3 2 ENTER 1 ENTER 0 ENTER 1 ENTER 2 ENTER 0 ENTER 0 ENTER 0 ENTER 5 ENTER ▸ ▸ EIGVC
   ```

   The first page says <disp v="E04" kind="message">SOLVED: X=1; X=3; X=5</disp>. The 5 can be seen at once. The last
   column is 0, 0, 5, so the arrow [0, 0, 1] goes to 5 times itself. The rest is the matrix from exercise 1.

## Mixed review

```item MA4M1
prompt: $A$ sends the arrow [1, 2] to [5, 10]. What is the eigenvalue?
topics: eigenvector
answer: type
calculator: no
slip: MA4M1A | read the second number | Compare the same place in each: $10 ÷ 2$, and $5 ÷ 1$.
```

```item MA4M2
prompt: A 2×2 matrix has 6 and 1 on its diagonal, and one eigenvalue is 5. What is the other?
topics: eigenvalue
answer: type
calculator: no
slip: MA4M2A | used the product of the diagonal | The eigenvalues add to the sum of the diagonal: $6 + 1 = 7$.
```

```item MA4M3
prompt: What is $i^{2}$?
topics: complex
answer: type
calculator: no
working: none
slip: MA4M3A | lost the minus | $i$ is the number whose square is −1.
```

```item MA4M5
prompt: $x + y = 3$ and $x − y = 13$. What is $x$?
operands: 3, 13
topics: elimination
answer: type
calculator: no
was: MA4M4
slip: MA4M5A | stopped at 2x | Adding the equations gives $2x = 16$.
```
