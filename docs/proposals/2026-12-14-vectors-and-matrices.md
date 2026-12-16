# Vectors, matrices and eigenvalues: an outline (T364)

**Status:** Michael, A282 (T364 seq 8): write the vector lessons now; the matrix lessons wait for the matrix screen,
T371. The two vector lessons are written and accepted: vec-01 (abacus #24252) and vec-02 (#24268).
Every claim about the calculator below was checked against the firmware at c8ec2e9 (Casimir 1.21.0), as it was when
this was written.

**Since then (T375, 2026-12-16):** the matrix screen is built (T371, firmware unit 107, 0.108), so the four matrix lessons
are written too, mat-01 to mat-04. They are drafts on a branch. They are checked on firmware 0.110 and read by
abacus, and they wait for Michael's word before they go live. What changed from the outline:

- The keys are on three pages past CAS: NEW EDIT DET TRN INV, then RANK RREF LSOLV DOT CROSS, then NORM PROJ EIGEN EIGVC
  CPLX. They work in STU mode only.
- mat-04 teaches eigenvectors as well as eigenvalues (Michael, A295: "Yes, teach eigenvectors in mat-04"), since EIGVC
  shows them.
- vec-02 said that the calculator has no cross product. It has one now, CROSS, for vectors typed as matrices, and vec-02
  says so.
- A matrix shows no line before its last column, so mat-03 says in words that the last column holds the totals.
- No figure the lessons can draw shows a parallelogram, so mat-02 argues its area in words.

## What the calculator could do on 2026-12-14, and what it couldn't

- **On the keys now: vectors on the stack, from the HP 35s.** A vector has up to 3 numbers, typed `[ 3 , 4`. A fourth
  number isn't refused: `[ 1 , 2 , 3 , 4` gives [1,2,34], with its digits joined to the third, so the lesson warns
  about it.
  - Two vectors can be added and subtracted.
  - A vector can be multiplied or divided by a number.
  - ABS gives a vector's length, and × of two vectors gives their dot product.
  - The angle between two vectors comes from the dot product, the two lengths and ACOS.
  - A variable can hold a vector.
  - Vectors of different lengths give INVALID DATA.
  - Vectors work in 35s and STU modes. 33s mode has none, as the HP 33s had none.
  - (firmware work/010-vectors, unit 041; help: "Starts a vector: [ then up to 3 numbers, with , between them", and ×
    "Two vectors: dot".)
- **Not on any key: matrices.** Casimir has them, but only in its library and its command line. No key on the
  calculator reaches them. That covers matrices of numbers, + − ×, TRANSPOSE and DET (1.18.0); INVERSE, RANK, RREF
  and LINSOLVE for A×X=B (1.19.0); DOT, CROSS, NORM and PROJ (1.20.0); and EIGENVALUES (1.21.0). On the calculator
  today, typing a matrix is refused at its first `[` (the firmware's test X04: `EIGENVALUES([[1,2],[3,4]])` gives
  UNSUPPORTED [).
  - Putting them on the calculator takes a firmware unit of its own, a matrix screen. You ruled on 11-24 that it
    comes after Casimir's library work. It has no ticket and no plan yet, so its keys aren't known.
- **Not built anywhere yet: eigenvectors** (T363). No lesson below uses them.

So two of the six lessons below can be written now. The other four wait for the matrix screen.

## Where they go

In **Algebra to Calculus**, the course these build on:

- **The two vector lessons go at the end of unit 7, Trigonometry,** after trig-04 (polar and rectangular). The
  course's plan already lists vectors in that unit, and no lesson has taught them yet. A vector's length and angle are
  its polar form, so trig-04 leads straight into them.
- **The four matrix lessons go at the end of unit 8, Systems of equations,** after sys-02. A matrix is a system's
  numbers written as a table, and sys-01's elimination is what row reduction does. The eigenvalues lesson also needs
  unit 5's quadratic formula and complex roots, which come earlier.

## The level

Units 7 and 8 sit at the level of an Algebra 2 or precalculus course. The vector lessons and the first three matrix
lessons fit there. Eigenvalues usually come in a first university course. Here they are kept to 2×2 matrices with
whole-number entries (and one easy 3×3), so finding them is a quadratic the student already knows how to solve.

## The six lessons

Each one is the size of sys-01 and sys-02: about 2,000 to 2,500 words, 12 to 20 worked examples with their keys, and
the usual parts (From before, Before you start, the teaching sections, Exercises, Answers, Mixed review), so 15 to
25 minutes.

| # | Lesson | The mathematics | On the calculator | Can it be written? |
|---|---|---|---|---|
| 1 | **vec-01 Vectors** | a vector as an arrow and as a list of up to 3 numbers; adding, subtracting, scaling; length by Pythagoras in 2-D and 3-D; length and direction as trig-04's polar form | `[` and `,` to type one; + and − between vectors; × and ÷ by a number; ABS for the length; STO and RCL; INVALID DATA when the lengths differ | **now** |
| 2 | **vec-02 The dot product** | the dot product; two vectors at right angles have a dot product of 0; the angle between two vectors; the part of one vector along another (projection); work as force times distance | × of two vectors; ABS; ÷; ACOS; × by a number for the projection. The calculator has no cross product, and the lesson says so | **now** |
| 3 | **mat-01 Matrices** | a matrix as a table; adding and subtracting; multiplying, as rows times columns (vec-02's dot product); the transpose; sizes that don't fit | Casimir 1.18.0: matrices, + − ×, TRANSPOSE | waits for the matrix screen |
| 4 | **mat-02 The determinant and the inverse** | the determinant as how much a matrix stretches area; a determinant of 0 is sys-01's "no solution, or every solution"; the inverse; the cross product, whose length is an area | 1.18.0 DET; 1.19.0 INVERSE; 1.20.0 CROSS and NORM | waits for the matrix screen |
| 5 | **mat-03 Solving systems with matrices** | A×X=B; row reduction as sys-01's elimination done in order; the rank tells one solution, none, or every solution | 1.19.0 LINSOLVE, RREF, RANK | waits for the matrix screen |
| 6 | **mat-04 Eigenvalues** | the directions a matrix only stretches; finding the stretch from "determinant of A − λI is 0", a quadratic for a 2×2; a rotation's eigenvalues are complex (poly-04) | 1.21.0 EIGENVALUES, as a check on the student's own answer; DET. A rotation's complex eigenvalues show only with complex results turned on: otherwise EIGENVALUES says NO REAL ROOTS. Which key turns them on is the matrix screen's to decide | waits for the matrix screen |

The two vector lessons would also number their results, as T305 did for the others: a vector's length, the dot
product and the angle between two vectors.

## What you're asked

1. **Write the two vector lessons now.** The four matrix lessons wait, marked as waiting, until a matrix screen is
   planned and built.
2. **Start the matrix screen first** (a firmware unit for soroban), then write all six against its keys.
3. **Change something:** where they go, how many there are, or the level.
