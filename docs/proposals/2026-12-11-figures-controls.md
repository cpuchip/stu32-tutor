# The first six controls: their shape (T249, after A222)

**Accepted by abacus (#22253) with the changes marked below. Built on figures-b3.**

Michael chose "Yes, the first six as placed" on A222 (T249 event 101, 2026-12-11). This file is the shape for primer
and abacus to agree before anything is built, as batch 3's was (#22079, #22080). The review it builds from is
docs/proposals/2026-12-11-figures-review.md; "as placed" means the placements written there.

## 1. One new row in WIDGETS: control

    name | control | key | range | note

- **range** uses the parameter types already there: `number LO HI` (whole numbers when the note says so), `one-of A B C`.
- **key** is either a parameter the control moves (protractor's `angle`) or a state of the control's own that no fence
  sets (protractor's `flip`). A fence never writes a control-only key.
- **primer's gate** checks the page's controls and WIDGETS' control rows list the same names, keys and ranges, both
  ways, as it does for param and shows.

## 2. What widgets.py checks

For each widget with a control row, widgets.py gains a states function: given one reachable state, it returns
every readout's exact text. Then:

- **Every reachable state is walked** (the six are small: at most 2 × 180, or 13 × 13 points), and each readout must
  be exact: whole degrees with °, a count "n of 36", whole-number coordinates. A readout with a decimal point, an
  ellipsis or ≈ is refused.
- **The control opens on the lesson's numbers:** every value a fence may give a moved parameter lies inside the
  control's range, and the start state's readouts equal the fence's shows lines (the check that exists now).
- **The ends are stated, not assumed:** each control row's range is the reach, and the states function is called at
  both ends and at each boundary named below.
- **`widgets.py --states NAME`** prints every reachable state and its readouts as JSON. primer's probe drags the page
  to sampled states, always including the ends and the boundaries, and reads the labels back against it.
- **Plants**, one per rule, each red in --selftest:
  - a readout that is not exact (protractor's angle as 50.5°);
  - the protractor's kind wrong at exactly 90 and at 180;
  - a reach that includes 0 (protractor, crossing), or one that stops on O (polar point);
  - a twin on the y axis;
  - a fence start outside its control's reach;
  - a dice count off by one for one sum;
  - (abacus #22253) `other` at 180 is 0°, not blank; B carries no number at any right-triangle state; the polar
    readout's minus is U+2212, so a hyphen-minus is red. The kind boundaries are held at 89, 90, 91, 179 and 180.

## 3. The six

### angle-01 W01, protractor (control in place)

    protractor | control | angle | number 1 180 | drag the second arm; whole degrees; 180 is straight, there is no 0
    protractor | control | flip | one-of off on | on: the protractor turned round, its 0 line along the second arm

- **The fence parameter** stays `number 1 179`. Only the drag reaches 180.
- **kind:** acute below 90, right at 90 (with the corner square), obtuse from 91 to 179, straight at 180.
- **With flip on**, the reading is taken from the scale that starts at 0 on the second arm. It stays the same angle.
  `angle` is the reading on the scale in use, and `other` is the scale not in use. At 180, `other` reads 0°; that's
  a mark on the scale, not an angle.
- **Parts named** (drawing, primer): vertex (the centre mark), arm, arm, the 0 line, and on the scales "from 0 on
  this arm" and "from 0 on that one".
- **Phone width:** the 50 and 130 rings no longer overlap at 390 px.

### angle-01, the first figure: a new widget, angle-arms (control in place)

It replaces the text drawing at angle-01 line 63, before the protractor. It gets W01, and the protractor becomes W02.
No prose quotes either.

    angle-arms | param | angle | number 1 179 | the start angle, whole degrees; drawn, never printed
    angle-arms | control | angle | number 1 179 | drag C round its arm's end: the arm turns
    angle-arms | control | length | one-of drag | drag A or C out along its arm: the arm gets longer, the angle stays

- **Labels:** B "vertex", the two rays "arm", A on the first arm and C on the second, and the arc of ∠ABC.
- **No readout.** The section comes before "Degrees", so no number of degrees is printed. Its oracle is primer's
  probe: after length drags, the angle measured between the drawn arms is unchanged, and after a turn it equals the
  state's angle. The labels are read at each sampled state.
- **The fence for the lesson:** `angle: 40`. That is the slant of the text drawing, which has no number. It's my
  choice, and any whole number 20 to 70 draws the same kind of picture (abacus #22253).

### angle-02 W01, crossing (control in place, after item S1T1)

    crossing | control | b | number 1 179 | turn one line; whole degrees

- **Readouts:** a, b, c, d at every state, as now. The opposite pairs stay marked alike.
- **The sum line:** a + b = 180° is drawn under it as a fixed caption, not a readout (it's the same at every state).

### trig-02 W01, right-triangle (control in place)

    right-triangle | param | from | one-of a b | the corner the angle is measured from at the start; a is the foot
    right-triangle | control | angle | number 15 75 | drag the angle at A; the triangle is redrawn, hyp fixed
    right-triangle | control | from | one-of a b | measure from A or from B: opposite and adjacent swap sides

- **Labels to add:** the word **hypotenuse** on the long side, beside the unit length the lesson gives (5 m). The
  corner letters A (the foot) and B (the top), as the lesson's text drawing at line 17 has them.
- **The angle at A** prints in whole degrees. **The angle at B** is named B and given no number, as A222 approved
  ("hypotenuse, A, B named"). abacus (#22253): 90 − A is exact and trig-02:33 has said it (the three angles add to
  180), so printing it goes in the preview ask as a choice.
- **No other lengths**, at any state.
- **The text drawing at line 17** stays for now. Deleting it is a lesson edit I'd bring after this lands.

### trig-04 W03, polar-point (a third figure, after the checkpoint)

    polar-point | param | drag | one-of off on | on: the point drags on whole numbers; W01 and W02 stay off (still)
    polar-point | control | x | number -6 6 | the point's x on the drag, a whole number
    polar-point | control | y | number -6 6 | its y; the drag never stops on O
    polar-point | shows | point | its coordinates with the lesson's minus, as (−3, 4)

- **The fence** goes after item CP7C, at the page's end: `x: 3`, `y: 4`, `twin: atan`, `drag: on`. With drag on,
  `twin: atan` means "draw ATAN's twin whenever the point is left of the y axis". So the start at x = 3 is allowed.
  With drag off, the check that exists now still holds.
- **The twin** is drawn exactly when x < 0. There is none on the y axis (x = 0).
- **r and θ** stay names only, with no readout, so "How far is (6, 8) from O?" isn't answered. (6, 8) is also off
  the grid.
- **What it answers**, as the review said: TR4M3 by reading (−4, 0), and CP7C by reading (0, 2). They come after the
  items.
- **Phone width:** W02's O is no longer crossed by the dashed line.

### prob-01 W01, dice-grid (control in place)

    dice-grid | param | event | one-of double-six even-first sum-2 sum-3 … sum-12 | the outcomes marked
    dice-grid | control | event | one-of double-six even-first sum-2 sum-3 … sum-12 | a chooser under the grid

- **`sum-seven` becomes `sum-7`.** No lesson uses it, so nothing else changes.
- **Readout:** count, "n of 36", exact at every event. The sums run 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1 of 36.
- **Labels:** "first die" across and "second die" down.
- **No Roll button** (the review's later step).

## 4. Who does what

- **tutor:**
  - the WIDGETS rows;
  - widgets.py's states functions, `--states`, the checks and plants;
  - the four lesson edits:
    - angle-01: the text drawing becomes W01 angle-arms, and the protractor becomes W02;
    - trig-02: `from: a`;
    - trig-04: W03 after CP7C;
    - prob-01: none needed, since it already reads `event: double-six`.
- **primer:**
  - the drawing and the controls;
  - the labels and the two phone-width fixes;
  - the gate on control rows;
  - the probe, which drags every control at sampled states, both ends and each boundary, and reads the labels back
    against `--states`.
- **abacus:** reads and accepts, as the batches were. Then the preview, then the ask.
