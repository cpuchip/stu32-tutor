---
id: mat-01
title: Matrices
requires: setup shift-keys soft-keys stack-levels change-sign swap-roll last-x sto rcl clear-message equation-list cas-key dot-product check-pair
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael)
modes: STU
modes_reason: The calculator's matrix keys are STU mode's alone (firmware unit 107's matrix screen); in 33s and 35s modes they say STU ONLY.
setup: BLUE MODE {mode} GOLD DISP FIX 2
display: FIX 2
---

# Matrices

A bakery has two shops, North and South, and sells loaves and pies. On Saturday North sold 12 loaves and 5 pies, and
South sold 8 loaves and 9 pies. Put the shops in rows and the goods in columns, and the day is one table:

```math
A = \begin{bmatrix} 12 & 5 \\ 8 & 9 \end{bmatrix}
```

A table of numbers like this is a matrix, and each number in it is an entry. Rows go across and columns go down. This
one is 2 by 2, written 2×2: 2 rows, then 2 columns. The rows are always counted first.

Keeping the numbers together means one step can work on all of them at once: add two days, triple a day's sales, or
turn loaves and pies into money. This lesson does each of those by hand and on the calculator.

## From before

```item MA1F1
prompt: What is the dot product of [2, 5] and [4, 3]?
topics: dot-product
answer: type
calculator: no
slip: MA1F1A | paired the wrong numbers | First times first, second times second: $2 × 4 + 5 × 3$.
```

```item MA1F2
prompt: For the pair (3, 2), what is the left side of $4x + 5y = 22$? Work it out.
topics: check-pair
answer: type
calculator: no
slip: MA1F2A | swapped the pair | $x$ is the first number, 3, and $y$ the second, 2: $4 × 3 + 5 × 2$.
```

## Before you start

The matrix keys are in STU mode only. Each section's first example starts fresh, and the text says when the next one
carries on.

```keys setup
BLUE MODE {mode} GOLD DISP FIX 2
```

## Typing a matrix

The matrix keys are on the CAS menu from eq-04, three pages further on. Open the equation list, press CAS, then ▸ three
times, and the soft keys read NEW, EDIT, DET, TRN, INV and ▸. NEW starts a matrix. It asks for the size: press 2 for the
rows and 2 for the columns, with no ENTER. Then type the entries along the first row, then the second, with ENTER after
each. The last ENTER puts the matrix in X:

```keys T01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 12 ENTER 5 ENTER 8 ENTER 6 ENTER
```

X shows the matrix as a grid in brackets: <disp v="T01" kind="drawn">[[12,5],[8,6]]</disp>. While X holds a matrix, the
soft keys stay on the matrix keys, so you won't need the equation list again until X holds something else.

The last entry is wrong: South sold 9 pies, not 6. EDIT opens the matrix in X again. ENTER on an entry you haven't
touched keeps it and moves on, so three ENTERs reach the last one:

```keys T02 after=T01
EDIT ENTER ENTER ENTER 9 ENTER
```

X shows <disp v="T02" kind="drawn">[[12,5],[8,9]]</disp>, Saturday's table.

## Adding matrices

On Sunday North sold 10 loaves and 4 pies, and South sold 6 loaves and 7 pies. To add two matrices, add the entries in
the same place:

```math
\begin{bmatrix} 12 & 5 \\ 8 & 9 \end{bmatrix} + \begin{bmatrix} 10 & 4 \\ 6 & 7 \end{bmatrix} = \begin{bmatrix} 12 + 10 & 5 + 4 \\ 8 + 6 & 9 + 7 \end{bmatrix}
```

On the calculator, type Saturday's matrix, then Sunday's:

```keys A01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 12 ENTER 5 ENTER 8 ENTER 9 ENTER NEW 2 2 10 ENTER 4 ENTER 6 ENTER 7 ENTER
```

X shows <disp v="A01" kind="drawn">[[10,4],[6,7]]</disp>. Saturday's matrix moved up to Y, and Y has one line to show it
on, so it gives the size and the first row: <disp v="A01" kind="y">[2×2] [12,5]…</disp>. Now add:

```keys A02 after=A01
+
```

X shows <disp v="A02" kind="drawn">[[22,9],[14,16]]</disp>, the whole weekend.

```why
ask: Why is the top left entry 22?
because: It is North's loaves on both days. Saturday's 12 and Sunday's 10 are in the same place, so they are added.
```

Taking away works the same way, place by place. LASTx brings Sunday back, and taking Sunday from the weekend leaves
Saturday:

```keys A03 after=A02
GOLD LASTx −
```

X shows <disp v="A03" kind="drawn">[[12,5],[8,9]]</disp>.

## A number times a matrix

Three Sundays like that one would sell three times as much of everything. A number times a matrix multiplies every
entry:

```keys S01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 10 ENTER 4 ENTER 6 ENTER 7 ENTER 3 ×
```

X shows <disp v="S01" kind="drawn">[[30,12],[18,21]]</disp>. Dividing by a number divides every entry. Half of that:

```keys S02 after=S01
2 ÷
```

X shows <disp v="S02" kind="drawn">[[15,6],[9,21÷2]]</disp>. Half of 21 isn't whole, so its entry is drawn as a fraction,
21 over 2. A matrix keeps its entries exact, so they ignore FIX.

## Rows times columns

A loaf costs 3 dollars and a pie 7. North's Saturday was 12 loaves and 5 pies, so it took $12 × 3 + 5 × 7$ dollars. That
is the dot product of North's row and the prices. Write the prices as a column, and a matrix times the column does this
for every row:

```math
\begin{bmatrix} 12 & 5 \\ 8 & 9 \end{bmatrix} × \begin{bmatrix} 3 \\ 7 \end{bmatrix} = \begin{bmatrix} 12 × 3 + 5 × 7 \\ 8 × 3 + 9 × 7 \end{bmatrix}
```

The column is a 2×1 matrix: 2 rows, 1 column. Type Saturday, then the prices, and multiply:

```keys M01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 12 ENTER 5 ENTER 8 ENTER 9 ENTER NEW 2 1 3 ENTER 7 ENTER ×
```

X shows <disp v="M01" kind="drawn">[[71],[87]]</disp>. North took 71 dollars, $36 + 35$, and South took 87,
$24 + 63$.

```why
ask: Why is the top entry 71?
because: The 12 loaves at 3 dollars make 36 and the 5 pies at 7 dollars make 35. Together they are 71.
```

A second column can ask a second question. A loaf weighs 1 kilo and a pie 2, so put the weights beside the prices. Each
row now meets each column, and each meeting is one dot product:

```keys M02
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 12 ENTER 5 ENTER 8 ENTER 9 ENTER NEW 2 2 3 ENTER 1 ENTER 7 ENTER 2 ENTER ×
```

X shows <disp v="M02" kind="drawn">[[71,22],[87,26]]</disp>. The first column is the money again. The second is the weight:
North sold 22 kilos, $12 × 1 + 5 × 2$, and South 26.

In letters, for two 2×2 matrices:

```math matrix-product name="the product of two 2 by 2 matrices: each entry is a row times a column"
\begin{bmatrix} a & b \\ c & d \end{bmatrix} × \begin{bmatrix} p & q \\ r & s \end{bmatrix} = \begin{bmatrix} ap + br & aq + bs \\ cp + dr & cq + ds \end{bmatrix}
```

## Turning rows into columns

The transpose of a matrix is the same numbers with each row written as a column. The first row becomes the first column,
the second row the second column, so a 2×3 matrix becomes 3×2. TRN does it:

```keys R01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 3 1 ENTER 2 ENTER 3 ENTER 4 ENTER 5 ENTER 6 ENTER TRN
```

X shows <disp v="R01" kind="drawn">[[1,4],[2,5],[3,6]]</disp>: the row 1, 2, 3 now runs down the first column.

## Sizes that fit

Two matrices can be added only when they are the same size, since every entry needs a partner.

Multiplying has its own rule. A row of the first matrix meets a column of the second, and a dot product needs as many
numbers in one as in the other. So the first matrix must have as many columns as the second has rows. Write the two
sizes side by side: 2×2 and 2×1 fit, because the two numbers in the middle are both 2. The two on the outside, 2 and 1,
are the size of the answer.

Now type the prices as a row by mistake, 1×2 in place of 2×1:

```keys Z01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 12 ENTER 5 ENTER 8 ENTER 9 ENTER NEW 1 2 3 ENTER 7 ENTER ×
```

The screen shows <disp v="Z01" kind="message">SIZE MISMATCH</disp>. The sizes are 2×2 and 1×2, and the middle numbers are
2 and 1. Both matrices are still there. C clears the message, TRN stands the row up as a column, and × works:

```keys Z02 after=Z01
C TRN ×
```

X shows <disp v="Z02" kind="drawn">[[71],[87]]</disp>, the money again.

```why
ask: Why did TRN make the sizes fit?
because: It turned the 1×2 row into a 2×1 column. Saturday has 2 columns and the prices now have 2 rows, so the middle numbers match.
```

## The order matters

With numbers, 3 × 7 and 7 × 3 are the same. With matrices the order usually changes the answer, because the rows come
from the first matrix and the columns from the second. A letter can hold a matrix, so store Saturday in A and the
prices and weights in B:

```keys O01
GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 12 ENTER 5 ENTER 8 ENTER 9 ENTER STO A NEW 2 2 3 ENTER 1 ENTER 7 ENTER 2 ENTER STO B ×
```

X shows <disp v="O01" kind="drawn">[[71,22],[87,26]]</disp>, A times B, as before. Now B times A:

```keys O02 after=O01
RCL B RCL A ×
```

X shows <disp v="O02" kind="drawn">[[44,24],[100,53]]</disp>, another matrix altogether. These numbers answer no question
about the bakery: the top left one is $3 × 12 + 1 × 8$, which adds the price of North's loaves to the weight of South's.

## Exercises

1. Add $\begin{bmatrix} 4 & −1 \\ 2 & 5 \end{bmatrix}$ and $\begin{bmatrix} 3 & 6 \\ −2 & 1 \end{bmatrix}$ by hand, then check.
2. Work out $\begin{bmatrix} 2 & 1 \\ 0 & 3 \end{bmatrix} × \begin{bmatrix} 4 & 5 \\ 1 & 2 \end{bmatrix}$ by hand, then check.
3. A 2×3 matrix times a 3×1 matrix: what size is the answer? Try it with the rows 1, 2, 3 and 4, 5, 6, times the column
   1, 0, 2.
4. Can a 2×3 matrix be added to a 3×2 matrix? Try it.

## Answers

1. Place by place, $4 + 3 = 7$, $−1 + 6 = 5$, $2 − 2 = 0$ and $5 + 1 = 6$. A minus is typed after its number, with +/−:

   ```keys E01
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 4 ENTER 1 +/− ENTER 2 ENTER 5 ENTER NEW 2 2 3 ENTER 6 ENTER 2 +/− ENTER 1 ENTER +
   ```

   X shows <disp v="E01" kind="drawn">[[7,5],[0,6]]</disp>.

2. The first row gives $2 × 4 + 1 × 1 = 9$ and $2 × 5 + 1 × 2 = 12$. The second gives $0 × 4 + 3 × 1 = 3$ and
   $0 × 5 + 3 × 2 = 6$:

   ```keys E02
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 2 ENTER 1 ENTER 0 ENTER 3 ENTER NEW 2 2 4 ENTER 5 ENTER 1 ENTER 2 ENTER ×
   ```

   X shows <disp v="E02" kind="drawn">[[9,12],[3,6]]</disp>.

3. The sizes are 2×3 and 3×1. The middle numbers match, and the outside ones give 2×1:

   ```keys E03
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 3 1 ENTER 2 ENTER 3 ENTER 4 ENTER 5 ENTER 6 ENTER NEW 3 1 1 ENTER 0 ENTER 2 ENTER ×
   ```

   X shows <disp v="E03" kind="drawn">[[7],[16]]</disp>: $1 × 1 + 2 × 0 + 3 × 2$ is 7, and $4 × 1 + 5 × 0 + 6 × 2$ is 16.

4. No. The sizes are different, so some entries have no partner:

   ```keys E04
   GOLD EQN CAS ▸ ▸ ▸ NEW 2 3 1 ENTER 2 ENTER 3 ENTER 4 ENTER 5 ENTER 6 ENTER NEW 3 2 1 ENTER 2 ENTER 3 ENTER 4 ENTER 5 ENTER 6 ENTER +
   ```

   The screen shows <disp v="E04" kind="message">SIZE MISMATCH</disp>.

## Mixed review

```item MA1M1
prompt: What is the top left entry of $\begin{bmatrix} 2 & 3 \\ 1 & 4 \end{bmatrix} × \begin{bmatrix} 5 & 1 \\ 2 & 6 \end{bmatrix}$?
topics: matrix-product
answer: type
calculator: no
slip: MA1M1A | multiplied the two top left entries | It is the whole first row times the whole first column: $2 × 5 + 3 × 2$.
```

```item MA1M2
prompt: $x + y = 11$ and $x − y = 5$. What is $x$?
operands: 11, 5
topics: elimination
answer: type
calculator: no
slip: MA1M2A | found y | That is $y$. Adding the two equations gives $2x = 16$.
```

```item MA1M3
prompt: A matrix has 2 rows and 3 columns. How many rows does its transpose have?
topics: transpose
answer: type
calculator: no
working: none
slip: MA1M3A | kept the rows | Each column becomes a row, and there are 3 columns.
```

```item MA1M4
prompt: How long is the vector [9, 12]?
topics: vector-length
answer: type
calculator: no
slip: MA1M4A | added the numbers | A length is Pythagoras: the square root of $9^{2} + 12^{2}$.
```
