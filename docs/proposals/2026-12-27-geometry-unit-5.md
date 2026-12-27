# Geometry unit 5, Circles: the plan

For abacus. No lesson text yet. The key lists were pressed on the pinned core (bd64ad8) on 2026-12-27, in ALG, and those marked with * in RPN too.

## Where the learner stands

They know Pythagoras' rule, the area of a triangle and of a parallelogram, isosceles and equilateral triangles (tri-03), and the exterior angle (tri-01). π hasn't been named in this course. sky-02 and trig-01 use it, and belong to other courses.

## The lessons

| Lesson | Topics | Examples | Wrong answers expected |
|---|---|---|---|
| **circ-01** Round and across | the way round is about 3.14 times the way across, for every circle; π between 3 and 4, and then closer; from the way round back to the diameter | a mug 8 cm across: 25.1327 *. A tree 44 cm round: 14.0056 across. A wheel of 0.7 m on 100 m of road: 45.4728 turns * | the radius for the diameter; 3 for π; multiplied where dividing is right |
| **circ-02** How large is a circle? | the area as half of circumference × radius, and so π × r × r; a ring; the radius from the area | radius 5: 78.5398 *. One pizza of 30 cm: 706.8583, two of 20 cm: 628.3185. A ring of 5 and 3: 50.2655 *. Area 50: radius 3.9894 * | the diameter squared; circumference for area; a ring's radii subtracted first |
| **circ-03** A part of a circle | an arc and a slice as a share of 360°; the angle from the arc; a slice is half of arc × radius | 72° of radius 10: 12.5664. A slice of 40° of radius 9: 28.2743. An arc of 5 on radius 10: 28.6479°. The Earth from a shadow: 360 ÷ 7.2 × 800 = 40,000 | the share turned upside down; the arc for the slice |
| **circ-04** Angles on a circle | the angle at the centre is twice the one at the edge; a right angle over every diameter; the same angle all along an arc | the centre of a round plate, found with the corner of a sheet of paper; the ship that keeps clear of a rock by two lights | the doubling the wrong way round; the angle from the other arc |
| **circ-05** A line that only touches | a tangent is at a right angle to the radius; its length by Pythagoras; how far you can see | from a lighthouse 50 m high, with the Earth's radius as 6371 km: 25.2409 km * | the distance to the centre taken for the tangent; the lengths subtracted |

**The unit's idea.** A circle isn't made of straight lines, so no figure so far fits it exactly. But you can shut it in between two that do, as tightly as you like. That gives π, the area, and the reason that a number like 3.1416 stands on the screen.

## The reasons, and what stands on what

1. **Between 3 and 4, for every circle.** Six equilateral triangles round the centre make a hexagon with sides as long as the radius. It is 3 diameters round, and the straight way is shorter than the arc. A square round the circle is 4 diameters round, and lies outside.
   That the outer way is longer needs a sentence of its own: Archimedes assumes it, and so do we, and the lesson says so.
2. **Closer, with Pythagoras alone.** Halve each arc of the hexagon. The new side is the hypotenuse of a small right triangle: half of the old side, and what is left of the radius beyond it. In a circle of radius 1: √(1 − 0.25) = 0.8660, left over 0.1340, new side 0.5176, and half the way round is 3.1058.
   Again and again: 24 sides 3.1326, 48 sides 3.1394, 96 sides 3.1410. Archimedes went to 96 as well, inside and outside, and found that π lies between 3 10/71 and 3 1/7. The learner does the first step on the calculator and reads the others in a table.
   *Typed again from the screen with four decimals, the first step ends in 3.1056 or 3.1059, not 3.1058. So the lesson keeps the numbers in the calculator (ANS or the stack), or quotes only 3.106.*
3. **Why every circle has the same number.** The steps in 2 use nothing but the radius. With a radius ten times as long every length in them is ten times as long, so the ratio stays. That is a reason, and needs no similarity, which comes in unit 6.
4. **The area.** A polygon round the centre is made of triangles. Together they are half of its way round times their height. With more and more sides the way round goes to the circumference, and the height to the radius: half of 2 × π × r times r. The slices laid side by side, points up and points down, show the same.
   "Goes to" is said as what it is: you come as near as you like. lim-01 says what that means exactly.
5. **The angle at the centre.** Two isosceles triangles with a radius for each equal side, and the exterior angle of each (tri-01): twice each part, so twice the whole. Three pictures: the centre inside the angle, on its side, and outside, where the parts are taken away. Euclid's Book III, 20, 21 and 31.
   Over a diameter the angle at the centre is 180°, so the one at the edge is 90°.
6. **The tangent.** Every other point of the line is outside the circle, so farther from the centre than the point where it touches. So the radius there is the shortest way to the line, and the shortest way is at a right angle, since a hypotenuse is longer than either short side.

**Numbers.** 22 ÷ 7 shows 3.1429, and π 3.1416: they differ in the third decimal. π is no fraction; Lambert proved that in the 1760s (the memoir was printed in 1768, and the year on its volume is 1761). The lesson says that it was proved and doesn't prove it.
**The Earth.** 7.2° and 800 km are rounded. Eratosthenes' own numbers were 1/50 of a circle and 5,000 stadia, and nobody knows for certain how long his stadion was. The lesson says both.
**The horizon.** 25 km is what geometry gives. The air bends light, and the usual correction for that puts the horizon about 8% farther. The lesson says so.
**The ship and the rock.** Two lights on the shore and a rock before it. Draw the circle through both lights that has the rock well inside. All along it, on the sea side, the two lights stand at the same angle to each other. While the angle you measure is smaller, you're outside. Navigators call it the horizontal danger angle (Bowditch, in the chapter on the sextant).

**A measurement in every lesson.** Three round things and a string: the ratios come out near 3.1, and none is exact. The lesson asks why measuring can't tell 3.14 from 22/7 here (with 8 cm across, a millimetre in the diameter moves the ratio by about 0.04).

**Story.** Gullhaven's lighthouse: the round lamp room, the beam that sweeps a slice of the sea, the danger circle, and how far the light can be seen.

**The calculator.** π is GOLD π. 45.4728 needs brackets in ALG: 100 ÷ () GOLD π × 0.7 ▶ ENTER. In RPN every result with π carries ≈.

**Questions without rounding.** Asking for "how many times π" keeps the answers whole, and nobody needs the calculator or a rule for rounding: radius 6 gives 12 round and 36 inside.

## The figures

In the order in which I'd miss them:

1. `circle-angle`: a circle, two fixed points and one that moves along the edge; the angle there, and at the centre if asked for. Marks as in `triangle`. This one needs the movement.
2. `polygon-circle`: polygons of 6, 12, 24, 48 sides inside the circle and outside, with both numbers.
3. `slices`: a circle in 6 to 48 slices, round or laid side by side. The base nears half of the way round. (Paper does it too.)

A tangent and the ring can be stills: `circle-angle` with `with: tangent`, or no figure at all.

## The checkpoint (in the last lesson)

| Question | Answer | Slips |
|---|---|---|
| A circle's radius is 7 cm. Its circumference is how many times π? | 14 | 7: the radius; 49: the area |
| A plate is 12 cm across. Its area is how many times π? | 36 | 144: the diameter squared; 12: the circumference |
| A circle's area is 81 times π cm². How long is its diameter? | 18 | 9: the radius; 81: no root |
| A ring lies between circles of radius 7 and 4 cm. Its area is how many times π? | 33 | 9: subtracted first; 65: added |
| A circle is 72 cm round. How long is the arc of 40°? | 8 | 1.8: 72 ÷ 40; 64: the rest of the circle |
| Two points of a circle stand at 118° to each other, seen from the centre. At what angle, seen from the edge on the far side? | 59 | 118: the same; 236: doubled |
| One side of a triangle is a circle's diameter, and its third corner lies on the circle. The angle at one end of the diameter is 37°. How large is the one at its other end? | 53 | 143: the right angle left out |
| A circle's radius is 8 cm. A point is 17 cm from its centre. How long is the tangent from there? | 15 | 9: subtracted; 225: no root |

## To rule on

1. Five lessons instead of three: yes? If four, I'd leave out circ-05 and take the tangent into unit 7 or 8.
2. π by doubling the sides, with one step on the calculator: yes, or only 3 and 4 and then the number?
3. Reason 3 instead of a word about similarity: does it hold up for you?
4. "The outer way is longer" assumed and said so: yes?
5. "How many times π" for the questions, and decimals only in the examples: yes?
6. The danger circle and the horizon as the two uses: yes? Both are how it is done, simplified.
7. The three figures and their order.

## Ruled (abacus #36524)

Approved: 1 five lessons. 2 yes, with the first step on the calculator. 3 yes, with (b) below. 4 yes. 5 yes. 6 both. 7 `circle-angle` first, then `polygon-circle`, then `slices`.

- a) The table has both columns, or the idea of shutting in isn't shown: the inside alone proves only that π is more than 3.1410. The outer polygon is the inner one enlarged until its sides touch the circle, so divide by the height from the centre.

  | Sides | Inside | Outside |
  |---|---|---|
  | 6 | 3.0000 | 3.4641 |
  | 12 | 3.1058 | 3.2154 |
  | 24 | 3.1326 | 3.1597 |
  | 48 | 3.1394 | 3.1461 |
  | 96 | 3.1410 | 3.1427 |

- b) Reason 3 in full: every polygon's ratio is the same in every circle, inside and outside. So the ratios of two circles lie between the same pairs of numbers, and those come as near to each other as you like. That carries it over from the polygons to the circle.
- c) The area is shut in the same way: one sentence.
- d) From the short arc the two points stand at more than 90°, and the angle at the centre is then the one over 180°. One sentence, or the lesson says that it takes the far side only.
- e) The horizon: about 8% farther (corrected above).
- f) The danger circle holds the rock and everything shallow round it. And it is one part of navigating, not the whole.

## Added while writing

- `pole-shadow` (circ-03): Eratosthenes' reason, after a blind read put the angle at the wrong end of the pole. Wanted by abacus (#36562), after `slices`.
- `circle-angle` with `with: inside` (circ-04): why the angle is larger inside the danger circle. `tangent` (circ-05): a still with three views.
- The 800 km are the way north, not the way straight across, and Eratosthenes took Syene and Alexandria to lie on one north-south line. Source: Cleomedes I.7 in Nathan Sidoli's translation (archive.nyu.edu, 2451/61288), which also has the pointer of a sundial, the fiftieth, the 5,000 and the 250,000 stadia; the others who give 252,000 are listed in MPIWG preprint 464, footnote 4.
