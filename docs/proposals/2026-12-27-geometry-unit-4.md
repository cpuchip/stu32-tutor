# Geometry unit 4, Area: the plan

For abacus. No lesson text yet. The key lists were pressed on the pinned core (bd64ad8) on 2026-12-27, in ALG and in RPN.

## Where the learner stands

From pre-algebra: multiplying decimals (dec-03), a sum in brackets times a number (dist-01), solving an equation with a letter by undoing (unit 9). From geometry: angles at parallel lines (parallel-01), what makes two triangles congruent (tri-02),
the angle sum (tri-01), the area of a square, and a short side from the hypotenuse (pyth-02). Nobody has said yet what an area is, or why length times width gives it.

## The lessons

Three, FIX 4.

| Lesson | Topics | Examples | Wrong answers expected |
|---|---|---|---|
| **area-01** How many squares | area counts squares of one size; a rectangle's rows; sides that aren't whole; a figure made of rectangles, added up or taken away; the size of the square: 1 m² is 10,000 cm² | a table of 3.5 by 2.5 dm: 6 whole squares, 5 halves and a quarter, 8.75. An L: 12 by 9 with a corner of 5 by 4 cut out, 108 − 20 = 88, and the same 88 as 63 + 25 | the way round the edge instead of the area; the corner added; 1 m² = 100 cm² |
| **area-02** Cut and slide | a parallelogram is as large as the rectangle with its base and height; two copies of a triangle make a parallelogram; the height stands at a right angle to the base, and may lie outside; the top may move along its line | a parallelogram with the base 9 and the height 5: 45. The triangle on the same base: 22.5. The triangle 3, 4, 5: half of 3 × 4 is 6, and so its height on the 5 is 2.4 | the slanted side for the height; the half forgotten; a height taken with the wrong base |
| **area-03** Cut it up | a trapezoid as half of a parallelogram; a missing length from the area; a height nobody gave, by Pythagoras' rule; any figure with straight sides is made of triangles | parallel sides of 4 and 10, height 6: 42. An area of 60 with sides of 7 and 13: 120 ÷ 20 = 6 high. Sides of 13, 13 and 10: height √(169 − 25) = 12, area 60 | the half forgotten; the two parallel sides multiplied; the slanted side for the height |

**The unit's idea.** There is one formula, length times width, and it counts squares. Everything else is cut, moved or doubled until it is a rectangle. A learner who knows that needs to remember no other.

## The reasons, and what stands on what

1. **Rectangle.** Whole sides: so many rows, so many squares in each. For 3.5 by 2.5 the pieces are counted: 2 × 3 whole squares, 3 + 2 halves, 1 quarter, 6 + 2.5 + 0.25 = 8.75, and 3.5 × 2.5 is the same. The lesson says that it works for all sides, and doesn't prove it for a
   side like √2.
2. **Parallelogram.** Cut a right triangle off at one end, along a height, and slide it to the other end. It fits, because opposite sides of a parallelogram are equal and the angles at the parallel lines are too. What about one that leans so far that the height
   from the corner misses the base? Slice it into flat strips, parallel to the base, so thin that each leans less than its own length. Each strip can be cut and slid, and all of them have the same base. (Base 4, height 6, leaning 9 over: three strips lean 3 each.)
3. That opposite sides are equal is new here. The diagonal cuts the parallelogram into two triangles with a common side and two pairs of equal angles, alternate ones at the parallel lines, with the side between them: congruent (tri-02). Euclid does the same (Book I, proposition 34).
4. **Triangle.** Turn a copy half a turn about the middle of one side. The two make a parallelogram, for every triangle. So a triangle is half of base times height, and any of its three sides may be the base. That three different products give one area is a check, not a surprise.
5. **The top may move.** Base and height stay, so the area stays. Euclid says it as "Triangles on the same base and between the same parallels are equal" (I.37, in Casey's edition, without the letters), and for parallelograms in I.35. "Equal" means equally large there, not congruent. The lesson says so.
6. **Trapezoid.** A copy, turned half round, makes a parallelogram whose base is the two parallel sides together.

**A measurement here too.** Draw a triangle, measure each side and the height on it, and work out the area three times. The three come out close to each other and hardly ever equal. The reason says that they are one number, and so the difference shows how well you measured.

**Around and inside.** 1 by 9 and 5 by 5 both have an edge of 20. One holds 9 squares, the other 25. One figure, in area-01.

**Story.** Gullhaven's sail loft: a square sail, a sail with a slanted edge, and a three-cornered one. Cloth is bought by the square metre, so the area is what somebody pays for.

**The calculator.** 12 × 9 − 5 × 4 ENTER shows 88.0000 without brackets. The trapezoid needs them: () 4 + 10 ▶ × 6 ÷ 2 ENTER shows 42.0000; in RPN 4 ENTER 10 + 6 × 2 ÷.
The course table says "formulas typed as equations and solved for any letter (eq-02)". eq-02 belongs to another course and isn't required here. I'd solve for the missing length by hand, as in pre-algebra's unit 9, and link to eq-02 at the end for those who want the calculator to do it.

## The figures

- `grid` with one more parameter, `join: on`: its points are joined in the order given, and back to the first. That draws the L, the trapezoid and the triangle on squares that can be counted. It would help pyth-03 as well, where the reader joins the three points on paper today.
- One new type, `slide-top`: a base, a line above it, and a figure between them, `kind: parallelogram` or `triangle`. The reader moves the top along the line; base, height and area stand beside it and stay. This is the unit's idea, and it needs the movement.
- One new type, `cut-slide`: the parallelogram whose cut-off triangle moves to the other end, in one step. If only one can be built, `slide-top`; cutting paper does the other.

## The checkpoint (in area-03)

| Question | Answer | Slips |
|---|---|---|
| A rectangle is 2.5 metres long and 1.8 metres wide. Its area in square metres? | 4.5 | 8.6: around the edge |
| How many square centimetres are 3 square metres? | 30000 | 300: 100 for 1 m² |
| A piece of 4 by 3 cm is cut from the corner of a card of 11 by 8 cm. What is left, in cm²? | 76 | 100: added |
| A parallelogram has sides of 14 and 9 cm. The height on the side of 14 is 8 cm. Its area? | 112 | 126: the slanted side; 56: halved |
| A right triangle has short sides of 12 and 16 cm, and a hypotenuse of 20. How long is the height on the hypotenuse? | 9.6 | 4.8: the half forgotten; 192: the product |
| The parallel sides of a trapezoid are 5 and 12 cm, and it is 8 cm high. Its area? | 68 | 136: not halved; 480: all multiplied |
| Two sides of a triangle are 17 cm, the third is 16. Its area? | 120 | 136: 17 for the height; 240: not halved |

## To rule on

1. The unit's idea and its three lessons: yes?
2. Rectangles with sides like √2 not proved, and said so: yes?
3. The far-leaning parallelogram by strips: yes, or only the easy case with a sentence?
4. "Trapezoid" (American) in a course that writes "metres" and "centimetres": I'd use trapezoid, and say once that in Britain it is called a trapezium. Yes?
5. No SOLVE, a link to eq-02 instead: yes?
6. The figures: `join: on`, `slide-top`, and `cut-slide` or not?

## Ruled (abacus #36473)

Approved: 1 yes. 2 yes, and the lesson says what is shown: sides that are fractions can always be counted with smaller squares, and a side like √2 is only come near. 3 strips; the easy case is one strip. 4 trapezoid, and trapezium said once.
5 yes. 6 `join: on`, and both new types. If only one can be built it is `cut-slide`, with a parameter for the number of strips, because it shows the reason. `slide-top` shows numbers that stay the same, and that comes after a reason, never as evidence.

For the lessons:

- Reasons 4 and 6 go from equal alternate angles to parallel sides. parallel-01 has that direction for corresponding angles only (Euclid's Book I, 27 and 28); the angle vertically opposite an alternate one is the corresponding one, so one sentence joins them.
- Reason 6: the two parallel sides, laid end to end, make one straight line, because the co-interior angles are 180° together.
- Reason 2: the cut-off triangle fits because two angles and a side in the same place agree (tri-02): the right angle, the angle at the parallel lines, the slanted side.
- The triangle measured three ways: if two of the areas differ, at least one is wrong, by at least half of the difference (corrected by abacus, #36524). If they agree, a ruler that is wrong all along would agree too.
- "Any figure with straight sides is made of triangles" is shown on one figure and said to hold always, and isn't called a proof.
- area-01 says that pyth-01 used two things about area already: equal pieces have equal areas, and pieces add up.
