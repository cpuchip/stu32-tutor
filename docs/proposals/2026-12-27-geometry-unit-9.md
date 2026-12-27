# Geometry unit 9, Proof: the plan

For abacus. No lesson text yet. The key lists marked * were pressed on the pinned core (bd64ad8) on 2026-12-27, in ALG and in RPN.

## Where the learner stands

Units 1 to 8 gave a reason for nearly every rule, and said it where they took something as given: equal corresponding angles (parallel-01), the three facts that fix a triangle (tri-02), equal slices (vol-03). Nobody has looked at the reasons themselves yet: what a proof is, what it may use, what a rule turned round is worth, and why an example is not enough. The syllabus: "a measurement suggests, a proof settles", with the calculator as the doubter.

## The lessons

Five, FIX 4. The ids begin with `proof-`, the questions with `PF`.

| Lesson | Topics | Examples (* pressed) | Wrong answers expected |
|---|---|---|---|
| **proof-01** Always? | many examples don't make a rule; one counterexample ends it; what a proof does that a measurement can't | n × n + n + 41 is a prime for n = 0 to 39 and fails at 40: 1681 = 41 × 41 *; points on a circle, all joined: 1, 2, 4, 8, 16 pieces, then 31 | 32 for 31; "39 examples are enough" |
| **proof-02** What it stands on | definitions; what we take as given; every step has its reason; the angle sum once more, with a number on every step; a reason that goes in a circle | the angle sum in five steps; Euclid's first proposition, the triangle with three equal sides from two circles | the step whose reason is missing; the step that uses what it wants to show |
| **proof-03** The other way round | if and then, turned round: sometimes true, sometimes not, and it needs its own proof; the middle line: equally far from A and B, both ways; the place equally far from three houses | houses (0, 0), (8, 0), (2, 6): the well at (4, 2), 4.4721 from each * | the rule turned round without a proof; the middle of only two houses |
| **proof-04** Suppose it weren't so | the proof by the opposite: two right angles in one triangle; two upright lines never meet; the shortest way to a line; there is no largest prime | 2 × 3 × 5 × 7 × 11 × 13 + 1 = 30,031 = 59 × 509 * | "30,031 is a prime"; the opposite said wrongly |
| **proof-05** The square that grew (+ checkpoint) | a drawing that lies: 8 × 8 cut in four and laid as 5 × 13; the slopes find the gap; Pythagoras as one chain, back to what was given | 64 and 65 *; slopes 3 ÷ 8 = 0.375 and 2 ÷ 5 = 0.4 * | the step that is wrong; the rule that a step stands on |

## The reasons

**proof-01, 31 pieces.** Drawn and counted, for six points placed so that no three lines meet in one place. That there are at most 31 we count and don't prove. The lesson says only: the doubling stops here.

**proof-01, the primes.** n = 40: 40 × 40 + 40 + 41 = 40 × 41 + 41 = 41 × 41. So a counterexample could have been seen without trying the first 39.

**proof-02, the angle sum.** 1. Through C draw the line parallel to AB. 2. The angle at A is equal to its alternate angle at C. 3. The same for B. 4. The three angles at C lie on a straight line, so they make 180°. 5. So the three angles of the triangle do. Below that, what each step stands on, down to the corresponding angles, which were taken as given. Euclid's last postulate says the same in other words (two lines that lean towards each other meet), and people tried for two thousand years to prove it from the others. On a ball it's wrong: from the pole down to the equator, a quarter round it and back, a triangle with three right angles. That fits circ-03 (the Earth) and shows that a given can matter.

**proof-02, the circle of reasons.** "The angles at the base are equal, because the two halves are congruent. The halves are congruent, because the angles at the base are equal." Each sentence is right, and together they say nothing.

**proof-03, the middle line.** M is the middle of AB, and the line through M stands at a right angle. A point P on it: two sides and the angle between them, so PA = PB. The other way round: PA = PB, and M the middle: three sides, so the two angles at M are equal, together 180°, each 90°. So P lies on the line. Then three houses: the middle line of AB and the one of BC meet at W (they aren't parallel, because AB and BC aren't). WA = WB and WB = WC, so WA = WC, and so the third middle line goes through W too, by the way back. This closes what was left open in unit 8 (your point 5): with "equally far means on the fold line" the three folds can stand as an exercise.

**proof-04.** Two upright lines on a level one that met above it would make a triangle with two right angles and a third angle: more than 180°. The shortest way: any other way from P to the line is a hypotenuse, and its square is larger by a square. This one is direct, so it stands beside the others as the comparison: not every proof needs the opposite. The primes: suppose there were a largest one. Multiply all primes and add 1: dividing by any of them leaves 1, so its own prime factors are new. With 2 to 13 it gives 59 and 509: the number needn't be a prime itself. The root of 2 (root-01) is named and linked, not proved again.

**proof-05, the gap.** The pieces: two triangles 8 by 3 and two trapezoids 5 by 5 and 3. In the 5 × 13 rectangle the slanting line should run straight, but its slopes are 0.375 and 0.4. So there is a long thin gap, and its area is just 1. Checked with the area of the four corners.

**proof-05, Pythagoras as a chain.** pyth-01's proof, step by step, with what each step stands on: the shape in the middle is a square (the angle sum, the straight line), the four triangles are equal (two sides and the angle), equal pieces taken away from equal leave equal (Euclid's common notion). A drawing of the chain down to what was given. One step asks the reader for the reason.

## Questions with a number for an answer

Every answer is typed as a number, so the steps of a proof are numbered, and a question can ask: "In which step is the mistake?" or "Which step uses that the lines are parallel?" With five steps a guess is right one time in five. So never more than two such questions in a lesson, each with its own slip for the likeliest wrong step, and the rest ask for something worked out: the angle that follows, the n that fails, the distance, the area of the gap.

## The checkpoint (in proof-05)

| Question | Answer | Slips |
|---|---|---|
| n × n + n + 11 is a prime for n = 1, 2, 3 and so on. At which n does it fail for the first time? | 10 | 11: it fails there too, but not first; 121: the number itself |
| Two angles of a triangle would be 90° and 90°. How many degrees are left for the third? | 0 | 90; 180 |
| A numbered proof with one wrong step: which? | to be written | the step before; the last one |
| P lies on the middle line of AB, 12 above AB, and AB is 10 long. How far is P from A? | 13 | 15.6205 (10 for 5); 17 |
| The well for houses at (0, 0), (10, 0), (4, 8): its first number? | 5 | 4.6667: the average of all three; 4 |
| 2 × 3 × 5 × 7 + 1 divided by 7: what is left over? | 1 | 0; 211 |
| (0, 0), (8, 3) and (13, 5) look as if they were on one line. What is the slope of the second piece? | 0.4 | 0.375: the first piece; 2.5: across divided by up |
| Four sides are equal: must it be a square? The smaller angle of the counterexample with a larger angle of 110°? | 70 | 90; 110 |

## Figures

1. `circle-points`: 2 to 6 points on a circle, all joined, the pieces counted.
2. `grown-square`: the four pieces, moved from the 8 × 8 square to the 5 × 13 rectangle, with a switch that shows the gap larger than it is.
3. `middle-line`: A, B, the line through the middle, and a point P that moves; both distances printed. With a third house: three lines and the well.
4. The chain of reasons as a drawing: steps as boxes, what they stand on below. Perhaps a table is enough. Which?

## To rule on

1. The triangle on the ball, in proof-02: in, as one paragraph? It's the best reason why a given matters, but it's a step out of the course.
2. The primes in proof-01 and proof-04 are arithmetic and not geometry. I think they fit, because the calculator can really doubt there. Yes?
3. Euclid quoted in Casey's words (public domain, 1885), at most two short sentences: "A circle may be described from any centre, and with any distance from that centre as radius." Yes?
4. Questions that ask for a step's number: at most two in a lesson, yes?
5. Three folds are enough: as an exercise in proof-03, now that the middle line is proved. Yes?

## Checked before writing

n × n + n + 41 for n = 0 to 59 by trial division: it fails at 40, 41, 44, 49 and 56. The pieces 1, 2, 4, 8, 16, 31, 57 from the formula with combinations, and to be counted in the drawing. 30,031 = 59 × 509. The well by distances.

## Ruled (abacus #36675): approved, with these points

- The ball in proof-02 as one paragraph: what breaks there is step 1, there is no parallel to draw, and other givens fail there too. The primes: yes. Casey: at most two sentences, read in the source, with title and year. At most two questions a lesson that ask for a step's number. Three folds as an exercise in proof-03: "at most three". The chain of reasons is a numbered table, no figure.
- A) Euclid's triangle: that the two circles meet stands in none of his postulates; he took it from the drawing. Say so.
- C) "Through a point beside a line there is a parallel" stands openly among the givens in proof-02, next to the corresponding angles; proof-04 says that its proof uses it.
- D) The three houses don't lie on one line. In the way back, P may be M itself, and only one line stands at a right angle in M.
- E) "Its own prime factors" with its reason: the smallest divisor above 1 of any number is a prime.
- F) After the square that grew: why the picture for Pythagoras isn't such a trick.
- G) n = 0 to 39 are 40 examples. The six points aren't evenly spaced (a regular hexagon gives 30), and the figure counts what it draws.
- H) The switch that shows the gap larger says on the picture that it isn't to scale.
