---
id: mat-03
title: Solving systems with matrices
requires: setup shift-keys soft-keys stack-levels change-sign clear-message equation-list cas-key intercept dot-product system elimination no-or-every-solution matrix-entry matrix-product matrix-order determinant determinant-zero matrix-inverse
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael)
modes: STU
modes_reason: The calculator's matrix keys are STU mode's alone (firmware unit 107's matrix screen); in 33s and 35s modes they say STU ONLY.
setup: BLUE MODE {mode} GOLD DISP FIX 2
display: FIX 2
---

# Solving systems with matrices

In sys-01, two adult tickets and three child tickets cost 37 dollars, and one of each cost 15. Elimination found the
prices, with a little thought about which step to take next. A matrix holds the same numbers with the letters left out.
Then the steps can be done in the same order every time, for two unknowns or for four, and the calculator can do them
all at once.

## From before

```item MA3F1
prompt: $2x + y = 7$ and $x + y = 4$. What is $x$?
operands: 7, 4
topics: elimination
answer: type
calculator: no
slip: MA3F1A | added the equations | Adding leaves $3x + 2y$. Take the second from the first, and the $y$ goes.
```

```item MA3F2
prompt: What is $\det \begin{bmatrix} 2 & 3 \\ 1 & 1 \end{bmatrix}$?
topics: determinant
answer: type
calculator: no
slip: MA3F2A | added the two products | Take the second from the first: $2 × 1 − 3 × 1$.
```

## Before you start

The matrix keys are in STU mode only. Open the equation list, press CAS, then ▸ three times. This lesson also uses the
next page of them, one more ▸ on: RANK, RREF and LSOLV.

```keys setup
BLUE MODE {mode} GOLD DISP FIX 2
```

## A system as one equation

The tickets are $2x + 3y = 37$ and $x + y = 15$. Each left side is a row of numbers times the unknowns, which is how a
matrix meets a column. So the two equations are one:

```math
\begin{bmatrix} 2 & 3 \\ 1 & 1 \end{bmatrix} × \begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 37 \\ 15 \end{bmatrix}
```

Call the first matrix $A$, the column of unknowns $X$ and the column of totals $B$. Then the whole system is $A × X = B$.

With numbers you would divide by $A$. A matrix has its inverse in place of that. Multiply both sides by $A^{−1}$, on the
left: $A^{−1} × A$ is the identity, which changes nothing, so only $X$ is left.

```math matrix-system name="a system's solution from the inverse of its matrix"
X = A^{−1} × B
```

Type $A$, press INV, then type $B$ and multiply:

```keys T01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 2 ENTER 3 ENTER 1 ENTER 1 ENTER INV NEW 2 1 37 ENTER 15 ENTER ×
```

X shows <disp v="T01" kind="drawn">[[8],[7]]</disp>: $x$ is 8 and $y$ is 7, the prices elimination found.

```why
ask: Why must $A^{−1}$ go on the left of $B$?
because: The order matters with matrices. It has to stand next to $A$ to undo it, and $A$ is at the left end of its side. The sizes say so too: 2×2 times 2×1 fits, and 2×1 times 2×2 doesn't.
```

## LSOLV

LSOLV does it in one key. It wants $A$ in Y and $B$ in X, so type $A$ first:

```keys L01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 2 ENTER 3 ENTER 1 ENTER 1 ENTER NEW 2 1 37 ENTER 15 ENTER ▸ LSOLV
```

X shows <disp v="L01" kind="drawn">[[8],[7]]</disp> again.

Three unknowns take a 3×3 matrix. At a market, two apples, a loaf and a cheese cost 9.50. An apple, two loaves and a
cheese cost 10, and an apple, a loaf and two cheeses cost 12.50. Each row of $A$ is one person's shopping, in the order
apples, loaves, cheeses:

```keys L02
GOLD EQN CAS ▸ ▸ ▸ NEW 3 3 2 ENTER 1 ENTER 1 ENTER 1 ENTER 2 ENTER 1 ENTER 1 ENTER 1 ENTER 2 ENTER NEW 3 1 9.5 ENTER 10 ENTER 12.5 ENTER ▸ LSOLV
```

X shows <disp v="L02" kind="drawn">[[1.5],[2],[4.5]]</disp>: an apple is 1.50, a loaf 2 and a cheese 4.50. Check the
first person's shopping in your head: $2 × 1.5 + 2 + 4.5 = 9.5$.

The solver from sys-02 stops at three unknowns. A matrix can be 4×4, so LSOLV takes four.

## Row reduction

What happens inside? Elimination, in a fixed order. Write the system as one matrix, with the totals as its last column:

```math
\begin{bmatrix} 2 & 3 & 37 \\ 1 & 1 & 15 \end{bmatrix}
```

Each row is an equation. The calculator draws no line before the last column, so remember that it holds the right-hand
sides. Three moves change the rows and keep the solution:

- swap two rows;
- multiply or divide a row by a number that is not 0;
- take a multiple of one row from another.

The aim is a 1 at the start of each row, with 0s above and below it. Swap the rows, because the second already starts
with 1:

```math
\begin{bmatrix} 1 & 1 & 15 \\ 2 & 3 & 37 \end{bmatrix}
```

Take twice the first row from the second, which clears the 2:

```math
\begin{bmatrix} 1 & 1 & 15 \\ 0 & 1 & 7 \end{bmatrix}
```

The second row now says $y = 7$. Take it from the first row:

```math
\begin{bmatrix} 1 & 0 & 8 \\ 0 & 1 & 7 \end{bmatrix}
```

The rows say $x = 8$ and $y = 7$. RREF does all of this. Its name is short for reduced row echelon form, the staircase
shape that the moves end in:

```keys R01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 3 2 ENTER 3 ENTER 37 ENTER 1 ENTER 1 ENTER 15 ENTER ▸ RREF
```

X shows <disp v="R01" kind="drawn">[[1,0,8],[0,1,7]]</disp>.

Three equations go the same way. Take $x + y + z = 6$, $2x − y + z = 3$ and $x + 2y − z = 2$.

```keys R02
GOLD EQN CAS ▸ ▸ ▸ NEW 3 4 1 ENTER 1 ENTER 1 ENTER 6 ENTER 2 ENTER 1 +/− ENTER 1 ENTER 3 ENTER 1 ENTER 2 ENTER 1 +/− ENTER 2 ENTER ▸ RREF
```

X shows <disp v="R02" kind="drawn">[[1,0,0,1],[0,1,0,2],[0,0,1,3]]</disp>. Read down the last column: $x = 1$, $y = 2$ and
$z = 3$.

```why
ask: Why does taking a multiple of one row from another keep the solution?
because: Each row is an equation. The numbers that make both equations true still make their difference true, and the move can be undone by adding the row back, so nothing is gained or lost.
```

## No solution, or every solution

Not every system has one solution. Two pairs show the other cases. First $x + y = 3$ and $x + y = 5$:

```keys N01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 3 1 ENTER 1 ENTER 3 ENTER 1 ENTER 1 ENTER 5 ENTER ▸ RREF
```

X shows <disp v="N01" kind="drawn">[[1,1,0],[0,0,1]]</disp>. Read the last row as an equation: $0x + 0y = 1$. Nothing
makes that true, so there is no solution.

Then $x + y = 3$ and $2x + 2y = 6$:

```keys N02
GOLD EQN CAS ▸ ▸ ▸ NEW 2 3 1 ENTER 1 ENTER 3 ENTER 2 ENTER 2 ENTER 6 ENTER ▸ RREF
```

X shows <disp v="N02" kind="drawn">[[1,1,3],[0,0,0]]</disp>. The last row says $0 = 0$, which is always true and says
nothing. One equation is left, $x + y = 3$, and every point on its line is a solution.

LSOLV answers both in words. The first pair:

```keys N03
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 1 ENTER 1 ENTER 1 ENTER 1 ENTER NEW 2 1 3 ENTER 5 ENTER ▸ LSOLV
```

The screen shows <disp v="N03" kind="message">NO SOLUTION</disp>. C clears it. The second pair:

```keys N04 after=N03
C GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 1 ENTER 1 ENTER 2 ENTER 2 ENTER NEW 2 1 3 ENTER 6 ENTER ▸ LSOLV
```

The screen shows <disp v="N04" kind="message">MULT SOLUTION</disp>, more than one solution. Both matrices have determinant
0, so neither has an inverse, and $A^{−1} × B$ could not have told you which case it was.

## The rank

The rank of a matrix is how many of its rows are not all 0 after row reduction. In a system, it counts the equations that
say something new. Compare two ranks: that of $A$ alone, and that of $A$ with the totals as its last column.

Start with $A$ from the pair that had no solution:

```keys K01 after=N04
C GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 1 ENTER 1 ENTER 1 ENTER 1 ENTER ▸ RANK
```

X shows <disp v="K01">1.00</disp>. Now the same rows with the totals 3 and 5:

```keys K02
GOLD EQN CAS ▸ ▸ ▸ NEW 2 3 1 ENTER 1 ENTER 3 ENTER 1 ENTER 1 ENTER 5 ENTER ▸ RANK
```

X shows <disp v="K02">2.00</disp>. The totals raised the rank, which means they disagree: there is no solution. For the
other pair, with the totals 3 and 6:

```keys K03
GOLD EQN CAS ▸ ▸ ▸ NEW 2 3 1 ENTER 1 ENTER 3 ENTER 2 ENTER 2 ENTER 6 ENTER ▸ RANK
```

X shows <disp v="K03">1.00</disp>. Both ranks are 1, so the equations agree. But one equation can't fix two unknowns, so
there are endlessly many solutions.

So the two ranks decide every system:

- If the totals raise the rank, there is no solution.
- If the ranks are equal, and equal to the number of unknowns, there is one solution.
- If the ranks are equal but smaller than the number of unknowns, there are endlessly many.

```why
ask: Why do two equal ranks, as big as the number of unknowns, give one solution?
because: Row reduction then leaves a row for each unknown, and the other unknowns are gone from that row. So each of those rows gives one unknown its value, and with equal ranks no row says something impossible.
```

## Exercises

1. Solve $4x + 3y = 2$ and $2x + 5y = 8$ with LSOLV.
2. Row-reduce $\begin{bmatrix} 1 & 2 & 8 \\ 3 & 1 & 9 \end{bmatrix}$ by hand, then check with RREF.
3. How many solutions have $x + 2y + z = 4$, $2x + y − z = 2$ and $3x + 3y = 6$?
4. Solve $2x + y = 3$ and $x + 3y = 5$ with LSOLV. The answers aren't whole.

## Answers

1. $x = −1$ and $y = 2$:

   ```keys E01
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 4 ENTER 3 ENTER 2 ENTER 5 ENTER NEW 2 1 2 ENTER 8 ENTER ▸ LSOLV
   ```

   X shows <disp v="E01" kind="drawn">[[-1],[2]]</disp>. Check: $−4 + 6 = 2$ and $−2 + 10 = 8$.

2. Take 3 times the first row from the second: 0, −5, −15. Divide it by −5: 0, 1, 3. Take twice that from the first row:
   1, 0, 2. So $x = 2$ and $y = 3$:

   ```keys E02
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 3 1 ENTER 2 ENTER 8 ENTER 3 ENTER 1 ENTER 9 ENTER ▸ RREF
   ```

   X shows <disp v="E02" kind="drawn">[[1,0,2],[0,1,3]]</disp>.

3. Endlessly many. The third equation is the first two added, so it says nothing new. Its missing $z$ is typed as 0:

   ```keys E03
   GOLD EQN CAS ▸ ▸ ▸ NEW 3 4 1 ENTER 2 ENTER 1 ENTER 4 ENTER 2 ENTER 1 ENTER 1 +/− ENTER 2 ENTER 3 ENTER 3 ENTER 0 ENTER 6 ENTER ▸ RREF
   ```

   X shows <disp v="E03" kind="drawn">[[1,0,-1,0],[0,1,1,2],[0,0,0,0]]</disp>. The rank is 2 and there are 3 unknowns. The
   rows say $x = z$ and $y = 2 − z$, so each choice of $z$ gives a solution.

4. $x = \frac{4}{5}$ and $y = \frac{7}{5}$:

   ```keys E04
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 2 ENTER 1 ENTER 1 ENTER 3 ENTER NEW 2 1 3 ENTER 5 ENTER ▸ LSOLV
   ```

   X shows <disp v="E04" kind="drawn">[[4],[7]]÷5</disp>: both entries are divided by 5.

## Mixed review

```item MA3M1
prompt: For which number $k$ is $\det \begin{bmatrix} 2 & k \\ 3 & 6 \end{bmatrix}$ equal to 0?
topics: determinant-zero
answer: type
calculator: no
slip: MA3M1A | stopped at 3k | $2 × 6 − 3k = 0$, so $3k = 12$ and $k$ is a third of that.
```

```item MA3M2
prompt: Row reduction leaves the rows 1, 0, 4, then 0, 1, 2, then 0, 0, 0. What is the rank?
topics: rank
answer: type
calculator: no
working: none
slip: MA3M2A | counted the row of 0s | The rank counts only the rows that are not all 0.
```

```item MA3M3
prompt: Where does the line $2x + 3y = 12$ cross the $y$ axis? Give $y$.
topics: intercept
answer: type
calculator: no
slip: MA3M3A | found where it crosses the x axis | On the $y$ axis $x$ is 0, so $3y = 12$.
```

```item MA3M4
prompt: What is the dot product of [3, −1] and [2, 5]?
topics: dot-product
answer: type
calculator: no
slip: MA3M4A | lost the minus | $3 × 2 + (−1) × 5$ is $6 − 5$.
```
