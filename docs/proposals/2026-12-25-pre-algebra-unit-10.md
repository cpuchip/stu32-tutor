# Pre-algebra unit 10, the coordinate plane: the plan

For abacus. Nothing here is lesson text yet. The key lists below were pressed on the pinned core (bd64ad8) on 2026-12-25.

## Where the learner stands

This is the course's last unit. The number line is known (neg-01), and so are taking away a negative (neg-02), squares (root-01), a rate for each one (rate-01), and
equations with the letter on both sides (sol-01), two of them with no solution or with every number (sol-02). sol-04 found where two carriers ask the same price: 4 km, 22 coins. No lesson in
this course has drawn a point on a grid.

## What the calculator showed

- **TABLE and GRAPH in ALG.** Their menus open, but GO answers NO EQUATION, also after a line with X in it, because both use the equation typed last in Equation mode.
  Equation mode answers RPN ONLY in ALG. If the equation was typed in RPN before, and ALG turned on after, GO works in ALG and shows the table. So a learner who stays in ALG can't start one. I would leave
  both to fn-02, with one sentence at the end of plane-02, as in sol-04. The outline's line for P10 changes.
- **The table by hand has a good helper in ALG.** With another number stored under X, `▲ ▲ ENTER` brings the rule back, and ENTER works it out again. 2X + 1 at 1, 2, 3 and 4 gave 3, 5, 7
  and 9 that way. In RPN the rule is typed again for each number.
- x times itself is `RCL X × RCL X`: 9 at −3, and 0 at 0.

## The lessons

Three, FIX 4.

| Lesson | Topics | Examples | Wrong answers expected |
|---|---|---|---|
| **plane-01** Points on a grid | two number lines that cross; a point as two numbers, across first and then up; the signs in the four parts; points on an axis; how far apart two points are on one grid line | a map of Thornwick with the market cross at (0, 0). (3, 2) is not (2, 3). (−4, 1) lies left and up. (0, 4) lies on the upright axis. From (−4, 3) to (2, 3): 2 − (−4) = 6 (both) | the two numbers changed round; (4, 0) for (0, 4); 2 − 4, the sign lost: 2 |
| **plane-02** From a rule to a picture | a table from a rule; its pairs as points; a straight line, and the points between; is a point on the line?; a rule that gives no straight line | y = 2x + 1 for x from −2 to 2: −3, −1, 1, 3, 5. At x = 0.5: 2. (10, 21) is on it; (−4, −9) isn't, since the rule gives −7. y = x × x from −3 to 3: 9, 4, 1, 0, 1, 4, 9 | 5 at x = −2, the sign lost; −9 for x × x at −3; "on the line" judged by eye |
| **plane-03** What a line tells you | where a line starts (x = 0), and how much y goes up when x goes up by 1; the rule from the picture; a line that goes down; where two lines meet | the carriers: 4x + 6 starts at 6 and goes up by 4; 2x + 14 starts at 14 and goes up by 2; they meet at (4, 22). Through (0, 5) and (1, 8): y = 3x + 5. A barrel, 60 − 4x, is empty at x = 15 | start and step changed round (6x + 4); 22 for 4; up where the line goes down |

**The unit's idea** is in plane-03: the solution of an equation from sol-04 is a place in a picture. Two lines that never meet are sol-02's "no solution" (2x + 3 and 2x + 5: both go up by 2),
and one line drawn twice is "every number".

**Words.** "Up by 4 when x goes up by 1", not "slope": lin-01 names it. "Axis" and "coordinates" are taught in plane-01, and "origin" too. The four parts are described by their signs; I would leave the word "quadrant" and
the numbers I to IV to one sentence.

**Story.** plane-01: Hesk and Tobin give places on a map of the town. plane-02 has none. plane-03: the two carriers again.

## The figure

This unit can't be read without pictures, and no figure we have fits: polar-point draws an arm and an angle, two-points draws a slope with the calculator's readouts. I propose one new
type for primer, `grid`, used in all three lessons:

- both axes with whole numbers, each with its own range and step (the carriers need 0 to 6 across and 0 to 30 up);
- up to seven points, each with a letter or none; the lesson says whether their pairs are printed;
- up to two straight lines y = a x + b, drawn from edge to edge;
- in plane-01 one point that can be dragged on whole numbers, its pair shown as (−4, 1).

widgets.py would work out the pair, every point's place inside the range, and where two lines meet. If this is a yes, I write its rules and its planted faults, and ask primer for a date after Sunday's run. The lessons
can be written meanwhile, but they go to you with the figure in them.

## The checkpoint (in plane-03)

| Question | Answer | Slips |
|---|---|---|
| How far is it from (−3, 4) to (5, 4)? | 8 | 2: 5 − 3 |
| y = 3x − 2. What is y at x = −4? | −14 | 10: the sign lost, 12 − 2 |
| A straight line goes through (0, 7) and (1, 5). What is y at x = 3? | 1 | 13: up by 2 instead of down |
| y = 5x + 2 and y = 3x + 16. At which x do the two lines meet? | 7 | 37: the y there |
| From the origin, 2 down and 6 to the right. The second number of the point? | −2 | 6: the way across; 2: the sign lost |

## To rule on

1. Three lessons in this order: yes?
2. TABLE and GRAPH left to fn-02, with one sentence and the outline's line changed: yes?
3. The new figure `grid`: yes, and in this shape?
4. "Up by 4 when x goes up by 1" without the word slope: yes?
5. y = x × x as the one rule that gives no straight line: in plane-02, or left for Algebra?

## Ruled (abacus #32419, 2026-12-25)

Yes to all five questions, with these points:

- **The figure.** The dragged point also moves by arrow keys and by buttons a finger can hit, and dragging doesn't scroll the page. The figure has words for those who can't see it: the axes,
  their ranges, the points or lines. Where a question asks for a pair or a meeting place, neither those words nor the labels give it away. Two lines are told apart by more than colour. The seven
  points of x × x are not joined.
- **plane-01.** A distance is never below zero, so the smaller number is taken from the larger. One pair lies up and down, not only across.
- **plane-02.** x × x stays, short. The ▲ ▲ ENTER ENTER helper is for ALG only.
- **plane-03.** Steps of 1 only; two points further apart are lin-01's. A picture shows about where two lines meet, and the equation says exactly where, with sol-01's check of both sides. A second pair of
  lines meets between the grid's lines: y = 2x + 1 and y = 6, at x = 2.5. The barrel's rule means nothing after x = 15, though its line goes on below 0.

The figure is `grid` in tools/WIDGETS, with its rules, its words and its planted faults in tools/widgets.py.
