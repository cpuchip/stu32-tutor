# The typed figures, drawn: their shape (T249, after A226)

**Agreed by abacus (#22582, five notes) and primer (#22583, six points); built on figures-b3 with these changes:**
- **The triangle (5)** takes primer's layout, the moving triangle's: A at the bottom left, the right angle at the
  bottom right under B. trig-02:15 now says "the square corner at the bottom right" (abacus #22589).
- **Names only** draws every arc alike, so the equal pairs aren't given away before "What do you find?". It has no
  control. A names-only crossing has b 70, and is never b 90 (a widgets.py rule, planted). A names-only transversal
  takes q 60 for its slant, and is never q 90.
- **split-angle** takes `base` and `arm` (words): coast road and lane, wall and path. Its angle is measured from the
  right-hand base. primer's probe measures the drawn arm against the printed angle, within 1°, with a plant turned
  10°.
- **The bare number line** prints U+2212 and every integer from −8 to 5. **polar-point** in names has no grid, and
  draws a dashed drop from the point to the x axis. **right-triangle** in names may leave out hyp and unit.
- **Other surfaces:** no tutor tool renders a widget fence as text. check.py, nodevice.py and widgets.py only check
  it, and the walks press keys blocks only, so the page is the one surface. primer states each figure's fallback.
  check.py refuses any plain fence, so a typed figure can't come back.

On A226 Michael chose "Change something first" (T249 event 113, 2026-12-12), with this note: "These (and others)
typed figures should be drawn like the new figures so they are easily interpreted. Especially the 55/35 one the
typed / doesn't carry a proper line." His three screenshots were angle-02's lane and coast road, its path in the
harbour master's corner, and its typed X with a, b, c and d.

"These (and others)" is every typed figure in the lessons. A count of every plain fence in lessons/ and placement/ on
figures-b3 891c6c6 finds eight, and no others:

| # | lesson:line | the typed figure | drawn as |
|---|---|---|---|
| 1 | angle-02:64 | a lane leaves the coast road, 110° and 70° | **split-angle**, new: whole 180, angle 70 |
| 2 | angle-02:87 | a path from the corner of a right angle, 55° and 35° | **split-angle**, new: whole 90, angle 35 |
| 3 | angle-02:140 | two crossing lines, a b c d named | **crossing**, names only |
| 4 | parallel-01:62 | a road across two parallel streets, p to w named | **transversal**, names only |
| 5 | trig-02:17 | a right triangle, its sides named from A | **right-triangle**, names only |
| 6 | trig-04:17 | a point as (x, y) and as (r, θ) | **polar-point**, names only |
| 7 | neg-01:52 | the integers −8 to 5 on a line | **number-line**, no marker |
| 8 | factor-01:160 | the factor tree of 84 | **factor-tree**, new: n 84 |

Each drawn figure takes the typed one's place, and the typed fence goes. The prose around it is unchanged, except
where a sentence points at the picture in words that no longer fit (listed below, each to be read by abacus).

## Drawn, and still

All eight are stills: drawn, with no control. That is what the note asks for. The review proposed that 1 and 2 also
turn, so the pair always adds to 180° or to 90°. But figure 1 sits directly above S1T1, a by-hand item ("A path
leaves the straight road at 57°…"), and a turning lane would answer it by reading. So turning is left as a question
for Michael's next ask, not built into this one.

## New in WIDGETS

**split-angle**: a line from a point on a straight line (whole 180), or from the corner of a right angle (whole 90),
with the two angles it makes marked by arcs and printed.

    split-angle | param | whole | one-of 90 180 | 180: a line leaving a straight line; 90: a line from the corner of a right angle, its square marked
    split-angle | param | angle | number 1 179 | the angle against the base line, whole degrees, below whole; the other is whole − angle
    split-angle | shows | angle | the angle, as 70°
    split-angle | shows | other | whole − angle, as 110°

widgets.py: angle is below whole. Its second reading checks that the two printed angles add to whole.

**factor-tree**: a number split into two factors at each step, smallest prime first, until every leaf is prime, with
the primes ringed.

    factor-tree | param | n | number 4 999 | a whole number that is not prime; split by its smallest prime at each step
    factor-tree | shows | primes | its prime factors, smallest first, as 2 × 2 × 3 × 7

widgets.py: n is not prime. Its second reading factors n by trial division and compares the leaves, and the product
of the leaves must be n. For 84 the tree is 84 → 2, 42 → 2, 21 → 3, 7, which is the typed tree, branch for branch.

## A names-only form for four figures we have

Figures 3 to 6 name their parts with letters and print no number. One new parameter on each:

    crossing | param | marks | one-of numbers names | names: a b c d only, no degrees (b is still given: it sets the drawing)
    transversal | param | marks | one-of numbers names | names: p to w only, no degrees
    right-triangle | param | marks | one-of numbers names | names: A, B, opposite, adjacent, hypotenuse; no lengths or angle
    polar-point | param | marks | one-of numbers names | names: (x, y), or (r, θ); r, θ, x and y on the drawing

numbers is what each draws now and stays the default, so no existing fence changes. widgets.py: a fence with
marks: names has no shows lines, and no `<disp kind="widget">` may read it. A names-only right-triangle still takes
angle (it sets the drawing) and a hyp, which is not printed.

Figure 6 needs a point; the typed one is in the first quadrant, so x 4, y 3. Figure 5 keeps the typed figure's
picture: the right angle at the bottom left, A at the bottom right, B at the top, from: a.

## A number line with no marker

    number-line | param | op | one-of add take none | none: the line and its numbers only; no start, step or marker

Figure 7: lo −8, hi 5, op none. widgets.py: op none takes no start and no step, and has no shows lines.

## What moves in the lessons

- **Widget IDs renumber** where a new figure comes first: angle-02 gains W01 to W03, so the crossing at line 186 becomes
  W04; parallel-01's transversal becomes W02; trig-02's right triangle W02; trig-04's three polar points W02 to W04;
  neg-01's number line W02. Every `<disp v="W0n">` follows its widget. controls.py's renumbering check (the one that
  caught W01 in angle-01) watches each.
- **Sentences to reread:** trig-02:15 "In this picture the right angle is the square corner at the bottom left" stays
  true, since figure 5 keeps that picture. The lines before figures 2, 3, 4, 5, 7 and 8 end with a colon, which still
  reads before a drawing. Figures 1 and 6 follow a finished sentence ("…supplementary.", "…written ($r$, θ)."), as
  they do now. No sentence names
  a typed character. (parallel-01:177's "the same drawing" is the reader's own, from exercise 1.)
- **ACCEPTED:** angle-02, parallel-01, trig-02, trig-04, neg-01 and factor-01 change, so each needs abacus's read and
  a new line. angle-01, prob-01 and der-01 don't change.

## Plants

At least one for each rule above, red for its own fault:
- split-angle with angle 180 at whole 180, or 90 at whole 90;
- factor-tree with n 97 (prime);
- marks: names with a shows line, and a disp reading it;
- number-line op none with a start;
- an ID renumber that leaves a disp pointing at the old ID.

## Order

This shape goes to primer and abacus. Then tutor's WIDGETS rows, widgets.py rules and plants, and the six lessons;
primer's drawings and probe; abacus's accept; the preview with the six controls and these eight together; and the ask.
