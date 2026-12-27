# Geometry unit 8, Coordinates and transformations: the plan

For abacus. No lesson text yet. The key lists marked * were pressed on the pinned core (bd64ad8) on 2026-12-27, in ALG and in RPN.

## Where the learner stands

From pre-algebra unit 10: a point as two numbers, tables, lines, "the start and the step". From geometry: angle pairs, parallel lines, what fixes a triangle, the distance between two points (pyth-03), figures on a grid cut into pieces (area-03), and the scale factor (sim-01).
Nobody has moved a figure yet. "Laid on each other" was said in tri-02 without saying what may be done to the figure.

## The lessons

Five, FIX 4. The ids begin with `move-`, the questions with `MV`.

| Lesson | Topics | Examples (* pressed) | Wrong answers expected |
|---|---|---|---|
| **move-01** Halfway | the middle of two points, one number at a time; a third of the way; the fourth corner of a parallelogram; the middles of any four-cornered figure | from (120, 340) to (480, 90): (300, 215) *; from −5 to 8: 1.5 *; A (1, 1), B (6, 2), C (8, 6), so D (3, 5), and both diagonals have the middle (4.5, 3.5) | half of the difference; not halved; the two numbers of one point added |
| **move-02** How steep? | up divided by across, for any two points; a road with 7 percent; the same slope: parallel, or one line; a line straight up has no slope | 84 m up on 1200 m across: 7 percent *; from (1, 7) to (9, 2): −0.625 *; 5 ÷ 0 shows DIVIDE BY 0 * | across divided by up; the minus sign lost; the two subtractions in different orders |
| **move-03** Slide and fold | a slide adds the same to every point; a fold over an axis, over x = a, over y = x; lengths and angles stay; the shortest way that touches a shore | A (0, 3) and B (12, 6), shore on the x axis: B folded over is (12, −6), the way is 15 *, and it touches the shore at (4, 0) | x and y mixed up; folded over 0 and not over the line; the straight way from A to B |
| **move-04** A quarter turn | a quarter turn about the origin, (x, y) to (−y, x), and why; a half turn; about another point; a square from one side; the slopes of two lines at a right angle | A (1, 2), B (5, 4): the square's other corners are (3, 8) and (−1, 6); slopes 0.5 and −2, and 0.5 × −2 = −1 * | swapped without the minus sign; the minus sign on the wrong number; the slope only turned over, or only made negative |
| **move-05** One after the other (+ checkpoint) | two folds over parallel lines are a slide, twice as far as the lines are apart; two folds over the axes are a half turn; the order matters; what "the same figure" means; every point times k: the enlargement of sim-01 | folds over x = 2, then x = 7: every point goes 10 to the right; (3, 1) slid by 4 and then turned: (−1, 7), first turned and then slid: (3, 3) | the distance only once; the order swapped; only one number multiplied |

**Every step gets its reason.** The middle: half of the way across and half of the way up (two equal triangles, tri-02). Slides, folds and turns keep every length, because the steps across and up stay the same two numbers, only their signs or their order change, and pyth-03 needs only their squares. The quarter turn: the triangle under the way from the origin lies down on its other side.

**The surprise in move-01.** Draw any figure with four corners, join the middles of its sides, and you get a parallelogram, every time. Worked for (0, 0), (8, 2), (6, 8), (2, 6): the middles are (4, 1), (7, 5), (4, 7), (1, 3), and opposite sides have the steps (3, 4) and (−3, 2). The reason: each side of the inner figure is half as long as a diagonal and parallel to it (sim-02's small triangle), so two of them are equal and parallel.

**The way by the shore in move-03.** Folded over, every way from A to the shore and on to B becomes a way from A to the folded B, equally long. The shortest is the straight one. The two angles at the shore are equal, as with a ball against a wall.

**Story.** Corwen draws the map of Gullhaven's bay: a marker halfway between two posts, a steep road, a path from the lighthouse to the water and on to the village, a square field from one of its sides.

**A measurement here too.** Tracing paper: slide, turn and fold a drawn flag, and read off its corners before and after.

## The keys

Everything here is done by hand or with + − × ÷ and √x. →POL and →REC, which the syllabus names for turning a point, show RPN ONLY in ALG *, and they need sine and cosine to be understood. This course doesn't require trigonometry. So: only quarter and half turns here, and one sentence with a link to trig-04 for every other angle.

## Figures

1. `moved` (move-03, move-04): a flag on a grid and its image. `by` slide, fold or turn, with the numbers of the slide, the fold line or the quarter turns to set. The image's corners are printed.
2. `shore` (move-03): A, B and the shore, a point on the shore that moves, the length of the way, and the folded B with its straight line.
3. `middles` (move-01): a figure with four corners, one of which moves, and the figure of its middles.

Everything else is drawn by the `grid` we have: points, joined figures, lines.

## The checkpoint (in move-05)

| Question | Answer | Slips |
|---|---|---|
| A (−4, 3), B (10, 9): the first number of the middle? | 3 | 7: half of the difference; 6: not halved |
| A (1, 1), B (7, 3), C (9, 8) and D make a parallelogram, in this order. The second number of D? | 6 | 5: only the step from B to C; 10: the step from A to B put on C the wrong way round |
| The slope from (2, 3) to (6, 13)? | 2.5 | 0.4: across divided by up; 10: only up |
| A line is parallel to one with the slope 3 and goes through (2, 1). How large is y at x = 6? | 13 | 12: the start forgotten; 18: 3 × 6 |
| (2, 7) is folded over the line x = 5. The first number? | 8 | −2: folded over 0; 3: only the distance |
| From (0, 2) to the x axis and on to (15, 6): how long is the shortest way? | 17 | 23: across and down added |
| (5, 2) makes a quarter turn to the left about the origin. The first number? | −2 | 2: the sign; −5: the half turn |
| A line has the slope 4. The slope of a line at a right angle to it? | −0.25 | −4; 0.25 |

## To rule on

1. Five lessons, in this order: yes?
2. Turns only by quarters and halves, and trig-04 linked for the rest: yes?
3. Slope once more, although plane-03 has "the step" and lin-01 the slope: here for any two points, with parallel and right-angled lines as the new thing. I'd link lin-01 and not require it. Yes?
4. Vectors: I'd write a slide as "4 to the right and 1 down" and leave the word and vec-01 to a link. Yes?
5. "The same figure" (congruent) in move-05: said as "one can be laid on the other by slides, turns and folds", tied back to tri-02. That three folds are always enough I'd say as a fact, without a proof, or leave out. Which?
6. The middles of the four sides: in move-01 as the last part, or as an exercise?
7. The three figures.

## Ruled (abacus #36634)

Approved. Questions 1 to 4 and 7 yes, 6 as the last part of move-01 with its reason. To do:

- 5) The three folds stay out of the text. As an exercise in move-05 only if a lesson before it has "equally far from two points means on the fold line".
- a) The middles: from the middle of AB to the middle of BC it's half of the way from A to C, and from the middle of AD to the middle of DC too. So two sides are equal and parallel.
- b) move-02: why any two points of a line give the same slope (similar triangles, sim-02). "Across" for a road is measured level, not along the road.
- c) The fold over y = x needs its own reason: (a, b), (a, a), (b, a), (b, b) are the corners of a square, and the line is its diagonal.
- d) Angles stay because lengths stay: three sides fix a triangle.
- e) Quarter turn: always say to the left or to the right, and show it for a point left of the y axis too. Slopes at a right angle: not for level and upright lines, and say so.
- f) The shore: both places on the same side of it.
