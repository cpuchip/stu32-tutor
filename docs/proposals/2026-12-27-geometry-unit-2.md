# Geometry unit 2, Triangles: the plan

For abacus. Nothing here is lesson text yet. The key lists below were pressed on the pinned core (bd64ad8) on 2026-12-27, in ALG and in RPN.

## Where the learner stands

Unit 1 is done: angles and the protractor, angles on a straight line (180°), vertically opposite angles, and parallel lines with alternate angles, each with its reason. Pre-algebra is done as well, so
`x + 2x + 3x = 180` can be solved, and brackets in ALG are known. The compass hasn't been used in any lesson.

## The lessons

Three, FIX 4. Draw first, then measure, then say why. This is the unit where a reason first carries another reason.

| Lesson | Topics | Examples | Wrong answers expected |
|---|---|---|---|
| **tri-01** The angles of a triangle | the three angles add to 180°, and why; the third angle from two; the outside angle equals the two far angles together, and why; acute, right and obtuse triangles, and why there is never more than one right or obtuse angle | tear off the three corners and lay them side by side. 180 − 62 − 71 = 47. The outside angle beside the 47: 62 + 71 = 133, and 180 − 47 = 133 too. Angles x, 2x and 3x: x = 30 | taken from 360; one of the two left out; the two added, and stopped (133); the outside angle taken for the inside one |
| **tri-02** Three facts fix a triangle | congruent; three sides with a compass, and when they don't close; two sides and the angle between; two angles and a side; what does not fix it | sides 6, 7 and 8 cm. 3, 4 and 9 don't close, since 3 + 4 is less than 9. With 9 and 5, the third side is more than 9 − 5 = 4 and less than 14. Three angles alone: any size. Two sides and an angle that isn't between: 30° at A, AB = 8, BC = 5 gives two triangles | "any three sides make a triangle"; 4 + 5 = 9 taken to close; the angle taken anywhere |
| **tri-03** Two equal sides | the isosceles triangle: equal sides, equal angles, and why; the way back; the equilateral triangle, drawn with a compass, 60° each | top angle 40°: (180 − 40) ÷ 2 = 70. Base angles 52°: 180 − 2 × 52 = 76. 180 ÷ 3 = 60. Base angles twice the top one: x + 2x + 2x = 180, x = 36 | 180 − 40 ÷ 2 = 160 without the brackets; not halved, 140; the base angle taken for the top one; 180 − 52 = 128, one base angle forgotten |

**The unit's idea.** A measurement suggests, and a reason settles. The measured triangle shows it: a triangle with sides 6, 7 and 8 has angles of 46.57°, 57.91° and 75.52°, so a careful protractor reads
47, 58 and 76. They add to 181. Nobody measured badly; each was rounded. So "add to 180" can't come from measuring, and tri-01 says so before it gives the reason.

**The reasons, and what stands on what.**

1. The angle sum: a line through the top corner, parallel to the base; alternate angles (unit 1); a straight line. Euclid's Book I, proposition 32, draws the parallel at a base corner and gets the outside angle first.
2. Two sides and the angle between are taken as given, as corresponding angles were in unit 1, and the lesson says it. (Euclid argues it in I.4 by laying one triangle on the other.)
3. Three sides: two circles meet in two places, one the mirror image of the other. The lesson shows it with the compass and calls it a drawing, not a proof (I.8 proves it).
4. Equal sides, equal angles: a line that halves the top angle makes two triangles with two sides and the angle between equal. So 4 stands on 2. (Euclid's I.5 goes another way.)
5. The way back, equal angles, equal sides: the same line; the third angles are equal by 1, so a side and its two angles are equal.
6. Equilateral: Euclid's very first construction, I.1.

Checked in our copy of Casey's Euclid: I.1, 4, 5, 6, 8, 20 (two sides together are longer than the third), 26 and 32.

**Story.** Corwen, still in Gullhaven. tri-01: the lighthouse stands on a rock, and nobody can hold a protractor there; from the harbour wall and the church tower she knows its angle anyway. tri-02: a map
needs one length and two angles, and that is all surveying is. tri-03 has a mast held by two ropes of one length.

**The calculator** does little here, and that is right: sums from 180, one bracket, one equation. No new key.

## The figures

As in unit 10, the pictures are the lesson. I propose one new type for primer, `triangle`, in whole degrees only, so that every readout is exact:

- the angles at A and B in whole degrees; C is what is left, and the side AB keeps its length;
- marks: the numbers, or the letters only, so that a question can use it without giving the answer away;
- `with`: nothing; the parallel through C, with the alternate angles marked (tri-01's reason); the side carried on past C (the outside angle); or the line that halves the angle at C (tri-03's reason);
- equal sides get the same small stroke when A and B are equal;
- in tri-01 one of them can be moved: C goes by drag, by arrow keys and by buttons, on whole degrees, and the three numbers change while their sum stays 180.

And one still picture, `swing`, for tri-02: 30° at A, AB = 8, and the arc of radius 5 round B, which meets the other arm twice (about 3.9 and 9.9 from A). If one type is enough for now, I'd take `triangle`, and `swing`
becomes a drawing the learner makes.

tri-02 introduces the compass (`tools: compass`), so the site's drawing bar gains it there.

## The checkpoint (in tri-03)

| Question | Answer | Slips |
|---|---|---|
| Two angles of a triangle are 35° and 84°. The third? | 61 | 241: from 360; 119: the two added |
| One side is carried on past a corner. The two far angles are 48° and 65°. The outside angle? | 113 | 67: the inside one |
| The angles are x, x + 10 and x + 20 degrees. x? | 50 | 60: the 10 and 20 left out |
| Two sides are 12 cm and 7 cm. The third side is longer than how many cm? | 5 | 19: the other end |
| An isosceles triangle has a top angle of 36°. Each base angle? | 72 | 144: not halved; 162: only the 36 halved |
| Its base angles are 65° each. The top angle? | 50 | 115: one taken away |
| Two triangles both have the angles 50°, 60° and 70°. Must they be congruent? | no | yes: same shape, any size |

## To rule on

1. Three lessons in this order: yes?
2. Two sides and the angle between taken as given, and said so: yes?
3. `triangle` as a new figure, and `swing` with it or not?
4. tri-01 says that measured angles may add to 179 or 181, before the reason: yes?
5. An extra at the end of tri-03 for whoever likes it: the five points of any five-pointed star add to 180°, by two outside angles and one triangle. In, or left out?
