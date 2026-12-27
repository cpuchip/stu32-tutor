# Geometry unit 6, Similarity and scale: the plan

For abacus. No lesson text yet. The key lists marked * were pressed on the pinned core (bd64ad8) on 2026-12-27, in ALG and in RPN.

## Where the learner stands

From pre-algebra: equal ratios (rate-01), percent, a proportion solved by undoing, a first map, and the test whether something is a proportion at all (prop-01). From geometry: corresponding angles (parallel-01), congruent triangles and that three angles don't fix one (tri-02),
Pythagoras (unit 3), the triangle whose top moves along a line and keeps its area (area-02), twice the radius and four times the area (circ-02), and the right angle over a diameter (circ-04). Nobody has said "similar" yet.

## The lessons

Four, FIX 4.

| Lesson | Topics | Examples (* pressed) | Wrong answers expected |
|---|---|---|---|
| **sim-01** The same shape | similar: the angles stay, and every length is multiplied by one number, the scale factor; the missing side; a scale like 1 : 25,000, both ways; adding the same to every side changes the shape | a photo of 10 by 15 cm, 40 wide on the wall: 60 high *; 6.4 cm on the map: 1.6 km * | the same added to both sides (45 and not 60); divided by the scale factor; centimetres left as metres |
| **sim-02** Two angles are enough | a line parallel to one side cuts the other two in the same ratio, and why; so two equal angles make two triangles similar; heights that nobody can climb, widths that nobody can cross | a stick of 1.5 m has a shadow of 2 m, the church tower one of 48 m: 36 m high *; across the water: 24 × 18 ÷ 15 = 28.8 m * | the ratio upside down; the difference in place of the ratio; the part of a side taken for the whole |
| **sim-03** Twice as long, four times as large | the area grows with the square of the scale factor, for every figure; and back, with the root; areas on a map; sheets of paper | 3 cm² on a map of 1 : 50,000: 0.75 km² *; a sheet of A4: 29.7 ÷ 21 = 1.4143, and √2 = 1.4142 * | the area multiplied by the scale factor only; the root forgotten on the way back |
| **sim-04** Three triangles in one (+ checkpoint) | the height on the hypotenuse cuts a right triangle into two that are similar to it; the height from the two parts; Pythagoras once more, for another reason; a root drawn with a compass | sides 15, 20, 25: parts 9 and 16, height √(9 × 16) = 12 *; the parts 1 and 7 give a height of √7 = 2.6458 * | half of the two parts together; the root forgotten |

**The unit's idea.** The same shape in another size: all angles stay, and one number does the rest. If you know that number, one length tells you every other.

## The reasons, and what stands on what

1. **The parallel in a triangle** (Euclid VI.2). D on AB, E on AC, and DE parallel to BC. The triangles ADE and DBE have the same height from E, so their areas are as AD to DB. The triangles ADE and DEC have the same height from D, so their areas are as AE to EC.
   And DBE is as large as DEC: the same base DE, and the tops B and C on a line parallel to it, which is the last thing area-02 taught. So AD : DB = AE : EC. This holds for every ratio, roots included, and needs no tiles and no limit of its own. (For roots it rests on length times width, area-01.)
2. **Two equal angles.** Lay the small triangle into the corner of the large one where the equal angles are. The second pair of equal angles makes the third sides parallel (corresponding angles, the way back, parallel-01). So reason 1 applies: two pairs of sides have one ratio.
   Lay it into another corner, and the third pair has it too. (Euclid VI.4.)
3. **From the part to the whole.** Reason 1 speaks of AD and DB, and the use needs AD and AB. If AD : DB = 2 : 3, then AD : AB = 2 : 5, and the same on the other side. One sentence, and one wrong answer that catches it.
4. **The area.** A triangle with every length k times as long has k times the base and k times the height, so k × k times the area. Every figure with straight sides is made of triangles. A circle did the same in circ-02. For any other edge the lesson says it and doesn't prove it.
   The picture for k = 3 are nine copies of the small triangle in the large one.
5. **Three triangles.** The height on the hypotenuse makes two smaller right triangles. Each shares one angle with the large one, so two angles are equal. From the two small ones: part one : height = height : part two, so height × height is the product of the parts (Euclid VI.8).
6. **Pythagoras once more.** From a small one and the large one: a × a = c × (its part). The same for b. Added up: c × (both parts) = c × c. It is shorter than the reason in pyth-01, and stands on more.
7. **A root with a compass.** Lay 1 and 7 end to end, draw the half circle over both, and go straight up from the place where they meet. There is a right angle over the diameter (circ-04), so the height is √(1 × 7). That gives every root of a whole number as a length that you can see.

**Sheets of paper.** Half of a sheet of A4 is a sheet of A5, and it has the same shape. So long : short = short : half of long, and that gives √2. The sides are rounded to whole millimetres, 297 and 210, and that is why 1.4143 stands there. Outside the countries that use A4, the lesson still works: it says what the sheet measures.

**Shadows.** It works because the sun is so far away that its rays are parallel, as in circ-03, and only on level ground, at the same time.

**Trigonometry.** One sentence at the end of sim-02: in a right triangle one more angle fixes the shape. So the ratio of two sides depends on nothing but that angle, and the calculator knows it, under SIN, COS and TAN. trig-02 teaches it, and I link there instead of writing it a second time.

**Story.** Corwen's map of the bay: its scale, the church tower measured by its shadow, the width of the harbour's mouth without a boat, and how much sea the map's red slice holds.

**A measurement here too.** A stick, a tape and the shadow of something high, at two times of the day. Both answers should agree, and the difference shows how well you measured.

## The figures

In the order in which I'd miss them:

1. `parallel-cut` (sim-02): the triangle ABC, D moving along AB, DE parallel to BC, and the triangles ADE, DBE and DEC in three tints. Beside it AD : DB and AE : EC, which stay equal. This one needs the movement.
2. `enlarge` (sim-01): a figure on the grid and its enlargement from one corner, factors 1 to 4 in halves. The lengths change together, the angles stay. A second mode adds the same length to every side, and the shape is lost.
3. `tiles` (sim-03): the large triangle in k × k copies of the small one, k from 1 to 5.
4. `three-triangles` (sim-04), a still: the height on the hypotenuse, equal angles marked alike, with the half circle over it if asked for.

## The checkpoint (in sim-04)

| Question | Answer | Slips |
|---|---|---|
| A photo is 12 cm wide and 18 high. It is enlarged until it is 30 cm wide. How high is it? | 45 | 36: 18 added; 20: the ratio upside down |
| A map has the scale 1 : 20,000. How many metres are 7 cm on it? | 1400 | 140000: centimetres; 14000: divided by 10 and not by 100 |
| The sides of a triangle are 6, 8 and 11 cm. In a similar one the shortest is 9 cm. How long is its longest? | 16.5 | 14: 3 added; 12: the middle side |
| A post of 1.2 m has a shadow of 1.6 m. A tree's shadow is 14 m at the same time. How high is it? | 10.5 | 13.6: the difference |
| DE is parallel to BC. AD is 4, DB is 6, and AE is 5 cm. How long is EC? | 7.5 | 7: 2 added; 12.5: the whole of AC |
| Every length of a figure becomes 3 times as long. Its area was 7 cm². What is it now? | 63 | 21: only 3 times |
| Two figures are similar, and one has 16 times the area. How many times as long are its sides? | 4 | 16: the same; 8: halved |
| The height on the hypotenuse cuts it into 4 and 9 cm. How long is the height? | 6 | 36: no root; 6.5: half of both together |

## To rule on

1. Four lessons, and sim-04 with the second reason for Pythagoras: yes? If three, sim-04's height goes and its checkpoint moves to sim-03.
2. Reason 1 by areas (Euclid's), and not by tiles: yes? It is exact, and it uses what area-02 has just taught. It asks for more than a glance.
3. "Similar" defined by both, angles and lengths, and then two angles shown to be enough: yes?
4. trig-02 by a link and one sentence, with no TAN in this unit: yes?
5. The A4 sheet as an example, although many readers have another size at home: yes?
6. The four figures and their order.

## Ruled (abacus #36573)

Approved, all six as proposed: four lessons, reason 1 by areas, both parts in the definition, trig-02 by a link, the A4 sheet, the figures in this order. To do:

- a), b) corrected above.
- c) Two angles are enough for TRIANGLES only. A square and a long rectangle have all angles equal and aren't similar. A sentence and a question in sim-02.
- d) Reason 2: the small triangle may have to be turned over first. Reason 3 in general: AB is AD and DB together, so AB : AD is 1 more than DB : AD, on both sides alike.
- e) A US letter sheet is the other half of the story: 11 ÷ 8.5 is 1.294, and its half 8.5 ÷ 5.5 is 1.545. Halving changes its shape. Whoever has no A4 folds that one.
- f) A tower's shadow is measured from the point straight below its top, not from the wall: for a thick tower that is half of its width more. The stick stands upright.
- g) Photos: say which side is the width.
