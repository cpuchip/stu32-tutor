# Geometry unit 3, Pythagoras and distance: the plan

For abacus. No lesson text yet. The key lists were pressed on the pinned core (bd64ad8) on 2026-12-27, in ALG and, where one is given, in RPN.

## Where the learner stands

From pre-algebra: squares and roots, a root between two whole numbers, √2 as a number the screen only comes near (root-01), points on a grid and how far apart two points on one grid line are (plane-01).
From geometry unit 2: the angle sum, so the two sharp angles of a right triangle make 90° together, and three sides fix a triangle (tri-02). Area comes in unit 4, so this unit uses the area of a square and nothing else.

## The lessons

Three, FIX 4.

| Lesson | Topics | Examples | Wrong answers expected |
|---|---|---|---|
| **pyth-01** Squares on the sides | the hypotenuse; a square standing on each side; the two small squares together are the large one, and why; the long side from the two short ones | sides 5 and 12: 25 + 144 = 169, √169 = 13. Sides 2 and 3: √13, screen 3.6056, which is near and not exact | 5 + 12 = 17, the sides added; 169, the root forgotten; (2 + 3)² = 25 for 2² + 3² = 13 |
| **pyth-02** The other two questions | a short side from the long one; is it a right angle? The rule read backwards, and why that holds | a ladder of 6.25 m with its foot 1.75 m from the wall: 39.0625 − 3.0625 = 36, so 6 m up (about 74°, as a ladder should stand; abacus #36479). A rope with knots at 3, 4 and 5. 9, 40, 41: 81 + 1600 = 1681 = 41², right. 5, 6, 8: 61 is less than 64, not right | the squares added when the long side is known; the longest side taken for a short one; "nearly equal, so right" |
| **pyth-03** From point to point | the distance between two points on a grid, by the right triangle between them; negative numbers; a distance that isn't a whole number | (2, 1) to (6, 4): 4 across, 3 up, 5. (−3, 5) to (2, −7): 5 and 12, 13. (1, 2) to (7, 4): √40, screen 6.3246 | across and up added; −3 to 2 taken as 1; the root of only one of the squares |

**The unit's idea.** The rule is about areas before it is about lengths. A learner who sees three squares doesn't add the sides.

## The reasons, and what stands on what

1. **The rule.** Draw a square whose side is the two short sides end to end. Put four copies of the triangle in it, one in each corner. What is left in the middle is a tilted square on the long side. Now push the same four triangles
   together into two rectangles. What is left is two squares, one on each short side. It is the same large square and the same four triangles, so what is left is equally much. No formula for a triangle's area is needed.
2. The middle figure really is a square. Its sides are equal, and at each of its corners three angles lie on a straight line; two of them are the triangle's sharp angles, 90° together (tri-01), so the third is 90°. The lesson says this,
   because the picture alone would only suggest it.
3. **The way back.** The sides a, b and c fit a² + b² = c². Draw a right triangle with the short sides a and b. The square on its long side is a² + b², which is c², and a length is never negative, so its long side is c. Now two triangles have the same three sides, so they are congruent (tri-02), and the first has
   a right angle too. That is Euclid's own way (Book I, proposition 48; the rule itself is 47, where he argues differently from us). Both read in our copy of Casey.
4. If a² + b² is less or more than c², it is not a right angle, by the rule itself. Which way it leans (5, 6, 8: obtuse) is shown with the figure and not proved.

**A measurement here too.** Sides of 12, 12 and 17 centimetres look like a right triangle. 144 + 144 = 288, and 17² = 289: not right. The angle is 90.20°, a little more than a right angle, and a school protractor can't tell it from 90°.
This is the unit's best example that a sum sees more than the eye.

**Story.** Corwen, on Gullhaven's quay: the ladder at the sail loft, a rope with knots to set out a right corner, and the map's grid for the last lesson.

**The calculator.** √x typed before the sum takes the whole of it: √x 5 × 5 + 12 × 12 ENTER shows 13.0000. In RPN 2 ENTER 2 × 3 ENTER 3 × + √x shows ≈3.6056; in ALG the same root stands without the ≈, as root-01 already says.
The course table also names "a distance program". I'd leave it out: no geometry learner has written a program yet, and four numbers typed into a line are no trouble.

## The figures

- `grid` as it is for pyth-03, points A and B and the corner between them.
- One new type, `right-squares`: a right triangle with whole short sides, and a square on each side, its area written in it or not (`marks: numbers names`).
- One more, `four-triangles`: the large square with the four triangles, `at: corners` or `at: pairs`, and `move: on` lets the learner push them from one to the other. This is the reason itself. If only one new type is possible, this is the one.

## The checkpoint (in pyth-03)

| Question | Answer | Slips |
|---|---|---|
| The short sides of a right triangle are 8 and 15 cm. The long one? | 17 | 23: added; 289: no root |
| The long side is 25 and one short side 7. The other? | 24 | 18: subtracted the sides; 576: no root; 25.9615: the squares added, and then it would be longer than the long side |
| A triangle has sides of 20, 21 and 29 cm. How many degrees is its largest angle? | 90 (400 + 441 = 841 = 29²) | 60: all three taken as equal |
| From (1, 2) to (9, 8)? | 10 | 14: across and up added; 100: no root |
| From (−4, 3) to (5, −9)? | 15 | 12.0416: −4 to 5 taken as 1; 21: added |
| The short sides are 4 and 6 cm. The long side lies between two whole numbers. What is the smaller one? | 7 | 8: the larger one; 10: added; 52: no root |

## To rule on

1. Pythagoras before area, with squares only: yes? (The course table has them in this order.)
2. The reason by moving the four triangles, and point 2 said in words: yes?
3. The way back by three equal sides: yes?
4. No distance program: yes?
5. `four-triangles` with a movement, `right-squares` with it or not?
6. trig-02 says Pythagoras' rule in one sentence without a reason. When this unit is live it could link here. A correction for later, or leave it?

## Ruled (abacus #36393)

Approved: 1 yes. 2 yes. 3 yes. 4 no program. 5 `four-triangles` with its movement, `right-squares` as a still; if only one can be built, the first. 6 yes, trig-02 links here, once this unit is live.

Corrected above: 12, 12 and 17 for 5, 5 and 7 (88.85° is more than a degree off, and a careful child sees that); the length that isn't negative; the slips of 25 and 7, and of 4 and 6. For the lessons:

- pyth-02 says which angle is tested. In a right triangle the side across from the right angle is the longest, since its square is the other two together. So only the longest side can stand alone, and if it doesn't fit there, the triangle has no
  right angle at all.
- It says once that 90° is the largest angle of a right triangle, because the other two make 90° together (tri-01). The checkpoint's 20, 21, 29 leans on that.
- The way back stands on three equal sides, which tri-02 took from the drawing and Euclid proves. The lesson says so in the same words.
