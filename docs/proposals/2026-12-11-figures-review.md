# Every figure, reviewed: what a control or a better label would add

T249, after A221. Michael chose "Change something first" and asked: "Can you review every figure we've done and
see what could improve if it was interactive and or better labled for clarity? The web page is such a rich surface
lets use it!"

This file covers the 24 widgets in 21 lessons (sky and bin-01, batch 1, batch 2, batch 3) and the 8 drawings still
written as text. Each was read on the preview at phone width (390 px) on 2026-12-11. It proposes; nothing here is
built. His other two asks are already moving:

- **The "I've finished this" check box:** primer is building it (a box in front that toggles, with "(my note)"
  dropped).
- **The protractor, and the label on the first figure:** these are the first two entries below.

## The rules a control would keep

- **It opens on the lesson's own numbers.** What a reader sees first is what the lesson's text says.
- **It prints only what it computes exactly** (whole degrees, counts, whole-number coordinates), or the
  calculator's own text keyed the way batches 1 and 2 key it. It never prints a number of its own that STU would
  mark with ≈. This restates batch 3's rule ("a figure labels only what its lesson has said") for a figure that
  moves (abacus).
- **No control ships without an oracle.** tools/widgets.py checks the rule at every value the control can reach.
  primer's probe drives the drag in a browser and reads the labels back at sampled positions, including each
  boundary (kind flipping exactly at 90°, both ends of the range). Each rule has a plant that goes red.
- **A control can answer an item by reading.** A crossing turned to 57° answers angle-02's item about a path at
  57°. two-points has already done this for lin-01's slope items since batch 2. Each entry below names the items it
  would answer. That is a teaching call, so for each figure there are three choices:
  - the control, where the figure is now;
  - the control, but in a figure placed after the items;
  - no control.

## Batch 3: the eight stills

### angle-01, protractor (now: still at 50°, both scales, the readings ringed)

- **Control.** Drag the second arm round the half circle, 1° to 180°. The ringed reading on each scale follows
  it, and the kind changes as it moves: acute, right at exactly 90° (with the corner square), obtuse, straight at
  180°. The ends are defined in WIDGETS before the probe samples them: the drag stops at 1°, since the lesson has
  no word for an angle of 0, and reaches 180°, named straight; the start parameter stays 1 to 179 (abacus).
- **A second control.** "Lay 0 on the other arm" turns the protractor round. That is the check the lesson asks for
  in words: "put the protractor's 0 line along your new arm instead, and read the angle again". The reading stays
  50° on the other scale.
- **Labels.** Name the parts: the vertex (the centre mark), the two arms, the 0 line, and the two scales ("from 0
  on this arm", "from 0 on that one").
- **Phone width.** At 390 px the dashed 130 ring overlaps the 50 ring. It needs room, or a smaller inner ring.
- **Items it would answer:** none. angle-01's items are 360 − 125, 360 ÷ 5 and 360 ÷ 6.

### angle-01, the first figure (now: text, B---------A with C up a slant line)

- **Labels.** Draw it as a figure, not text. Name B as "vertex", name the two rays "arm", keep A and C, and draw
  the arc of ∠ABC. This is the figure he asked to have labelled.
- **Control.** Drag A or C out along its arm: the arm gets longer and the angle stays the same. The text right
  after it says "Drawing the arms longer does not change it." Dragging C round turns the arm, and the angle
  changes. No readout beyond the drawing, or the angle in whole degrees.
- **Items it would answer:** none.

### angle-02, crossing (now: still, a b c d, with 110° and 70° marked)

- **Control.** Turn one line. The four angles update, the opposite pairs stay marked alike, and a line under it
  reads a + b = 180°.
- **Items it would answer:** "A path leaves the straight road at 57°. What angle does it make with the road on
  its other side?" (item S1T1, line 72). The figure is at line 186, so it already comes after that item.
- **What I'd build unless he says otherwise:** the control, where the figure is.

### parallel-01, transversal (now: still, two streets and the road across, eight angles in two groups)

- **Control.** Turn the road across: all eight angles update, and the groups stay solid and dashed.
- **A second control** (the one the A221 ask left for him): "tilt Market Street". When the streets stop being
  parallel, the angles at the second crossing stop matching the first. That shows why the lesson needs the word
  parallel.
- **Items it would answer:** most of parallel-01's set. The other angle to 115°, to 47° and to 72°; the angle
  opposite 38°; co-interior to 70°; the same place at the second crossing, 58°; and the angle beside q at 48°.
  For this figure, "after the items" or no control are the real choices.

### trig-02, right-triangle (now: still, 5 m hypotenuse, 70°, opposite and adjacent named)

- **Label to add.** The word **hypotenuse**: the side shows "5 m" but is never named. Also the corner letters A
  and B, which the lesson's first figure (the text drawing at line 17) uses.
- **Control.** A switch to measure from the other corner. The names opposite and adjacent swap sides, and the
  hypotenuse stays put. That is the common confusion, and the swap shows it. Drag the angle, 15° to 75°, with the
  names only and no lengths, so the sines stay with the keys.
- **Items it would answer:** none, if no lengths are printed.
- **The text drawing at line 17.** Make it this figure, or delete it once this figure carries A, B and the three
  names.

### par-01, parallax (now: still, not to scale and labelled so)

- **Control.** Play: the Earth goes round the Sun, and the near star shifts against a row of far stars. Six months
  apart, the shift is 2p. That is how the angle is measured at all, which the still picture can't show. Keep p
  fixed at the lesson's 0.3136 and print no distance.
- **Items it would answer:** none, as long as there's no slider for p with d = 1/p beside it. A slider would answer
  "parallax 0.5 arcseconds: how far?"

### trig-04, polar-point x2 (now: still; (3, 4), and (−3, 4) with ATAN's point dashed)

- **Control.** Drag the point on whole numbers, as two-points does. r and θ stay named, and the dashed twin
  appears the moment the point crosses to the left of the y axis. That is exactly where ATAN starts pointing the
  wrong way. Coordinates print exactly; r and θ stay names only. On the y axis (x = 0, y not 0) there is no twin,
  and the drag never stops on O; each is a plant in the probe (abacus).
- **Phone width.** In the second figure the label O is crossed by the dashed line.
- **Items it would answer:** "A point is at r = 4 and angle 180°. What is its x?" and "r = 2 and angle 90°" (by
  reading x at (−4, 0) and (0, 2)): items TR4M3 and CP7C, in the mixed review and the checkpoint at the page's
  end, after both figures. "How far is (6, 8) from O?" is answered only if r gets a readout.
- **What I'd build unless he says otherwise:** after the items. The two figures stay still where they are, and a
  third, which drags, goes after the checkpoint.

### cnt-01, choice-tree (now: still, 3 shirts × 4 trousers × 2 shoes, 24 ends)

- **Control.** A stepper for each step (1 to 6), and the tree regrows with the ends counted. Tap an end and its
  path lights up: "shirt 2, trousers 3, shoes 1".
- **Labels.** Head each column with its count: "3 ways", "4 ways", "2 ways".
- **Items it would answer:** "3 starters and 4 mains" (12 ends), and 4! (a tree of 4, 3, 2, 1).

### prob-01, dice-grid (now: still, double six ringed, 1 of 36)

- **Control.** A chooser for the event (the three in WIDGETS, plus "the sum is n" for n from 2 to 12). The count
  updates as 1 of 36, 6 of 36, and so on.
- **A later step, if he wants it:** a Roll button that tallies real throws against the grid's count. Its numbers
  would be random, and a random figure needs its own kind of oracle.
- **Items it would answer:** none. prob-01's items are coins, bags and choosing, not two dice.

## Batch 1, batch 2, and the two sky widgets (these already move)

These read well at phone width. Small additions only:

| Lesson | Widget | Now | What could add |
|---|---|---|---|
| bin-01 x2 | binary-counter | +1, −1, Play, the table | nothing needed |
| whole-01 | tens-counter | +1, −1, Play | nothing needed |
| rpn-01 | stack | tap through the keys, Play | nothing needed |
| der-01 | secant-tangent | slider on h, other side | drag a along the curve (a new keyed point each stop) |
| int-01 | riemann | slider on n | a left / right / middle switch, to compare all three on one curve; answers no item |
| trig-03 | unit-circle | drag or slider | a "same sine" mirror showing 180° − θ; answers "ASIN gives 40, what other angle has the same sine" |
| neg-01 x2 | number-line | walk the step | let the reader set start and step; answers 3 + (−11), −6 + 9 and 4 − (−5) |
| frac-01 | fraction-pies | stepper on the cut | let the reader set top and bottom; answers no item |
| lin-01 | two-points | drag both points | nothing needed (already answers the slope items) |
| exp-02 | compounding | slider on n | nothing needed |
| lim-01 | closing-in | ten times closer | nothing needed |
| hms-01 | sky-sphere | drag, run the night | nothing needed |
| sky-02 | hand-ruler | choose the hand | nothing needed |

## The other text drawings

- **angle-02 line 64, the lane leaving the coast road at 110° and 70°.** Draw it, and let the lane turn. The
  two angles always add to 180°. Answers the same 57° item as the crossing.
- **angle-02 line 87, the path from the wall, 55° and 35° in a corner.** Draw it, and let the path turn inside
  the right angle. The two always add to 90°. Answers no angle-02 item; the like one ("a right angle is cut into
  two angles; one is 23°") is in parallel-01's set, on another page.
- **angle-02 line 140, the X with a b c d.** The crossing figure at line 186 now draws this; the text one can go.
- **parallel-01 line 62, the two streets.** The transversal figure at line 105 draws this; the text one can go.
- **factor-01 line 160, the factor tree of 84.** Draw it, and let the reader build it: tap a number that isn't
  prime to split it into two factors, and primes get a ring. It starts at the lesson's 84 with no box to type
  another number, so it answers no item.
- **trig-02 line 17 and trig-04 line 17.** The figures in the same lessons can carry everything these say; see
  above.

## Small things seen on the way

- **The degree sign inside a formula.** `$140 − 35 = 105°$` renders on his phone as "105 ˚ .", with the sign set
  apart. It's in 7 lessons (angle-01, angle-02, parallel-01, trig-01 to trig-04); the count comes from the fix's
  own diff, since two loose counts disagree. Writing the
  sign outside the formula, or as `^\circ`, would fix it. That's a tutor change across the seven lessons, checked
  by the gate like any lesson edit.
- **The pinned calculator takes the top third of a phone screen**, and the text scrolls under it (his
  screenshots). That's primer's page; primer is waiting for his word on it.

## How it could be ordered

1. **First:** the six batch 3 controls and labels where the teaching is strongest and few items are answered:
   - the protractor, the first figure, the crossing and the right triangle;
   - the polar point and the dice;
   - the trig-02 hypotenuse label, and the two phone-width overlaps.

   Then the preview again, and the ask. The eight stills stay off learn until then.
2. **Next:** the parallax orbit, the choice-tree steppers, the transversal (placed where he chooses), and the
   angle-02 and factor-01 drawings.
3. **Then:** the small additions in the batch 1 and 2 table, if he wants them.

Each step is primer's drawing and probe, and tutor's WIDGETS lines, widgets.py rules and plants. Each is accepted by
abacus as the batches were.
