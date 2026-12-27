# Geometry unit 7, Solids: the plan

For abacus. No lesson text yet. The key lists marked * were pressed on the pinned core (bd64ad8) on 2026-12-27, in ALG and in RPN.

## Where the learner stands

Areas of everything with straight sides (unit 4), of circles, slices and rings (unit 5), and what a scale factor does to an area (sim-03). Pythagoras. The triangle that keeps its area while its top moves (area-02), and the circle shut in between triangles (circ-02).
Nobody has counted a cube yet: no lesson of ours says what a volume is, and litres have only been used in words.

## The lessons

Five, FIX 4. The ids begin with `vol-`, because `sol-` is taken by pre-algebra.

| Lesson | Topics | Examples (* pressed) | Wrong answers expected |
|---|---|---|---|
| **vol-01** Layer on layer | the cubic unit; a box, layer by layer; base times height for every solid that goes straight up, with any base; a litre, and 1000 litres in a cubic metre; how high the water stands | a cistern of 2.4 by 1.5 by 1.2 m: 4.32 m³, 4320 litres *; 500 litres on a floor of 0.8 m²: 0.625 m * | a cubic metre taken for 100 litres; the sides added; the triangle's half forgotten in the base |
| **vol-02** Unrolled | a surface laid out flat; a box from six rectangles; a cylinder's side is a rectangle, as long as the way round; paint and paper; how much a cylinder holds | a tin with a radius of 3.7 cm, 10.8 high: 464.4908 cm³ *, and a label of 251.0761 cm² * | the diameter for the radius; the label from the way across; lid and floor forgotten |
| **vol-03** A third of it | a cube cut into three equal pyramids; slices; every pyramid and every cone is a third of base times height; the height that you can't measure from outside | the Great Pyramid as it was built, 230.3 m wide and 146.6 high: 2,591,794.6647 m³ *; a cone with a radius of 5 and a height of 12: 314.1593 * | a half in place of a third; the slope taken for the height |
| **vol-04** The ball | half a ball is a cylinder less a cone, slice by slice; so 4/3 of π times the radius three times; the surface is four circles | a ball with a radius of 11 cm: 5575.2798 cm³ *; the Earth's surface with 6371 km: about 510 million km² * | the diameter for the radius; the radius squared for the volume; surface and volume mixed up |
| **vol-05** Eight times as heavy (+ checkpoint) | the volume grows with the scale factor three times; back, by trying; why a glass filled to half its height is nearly empty; surface against volume | 0.4 kg of clay, and the figure 1.5 times as large: 1.35 kg *; a cube twice as large: 1.26 times as long, since 1.26 × 1.26 × 1.26 = 2.0004 * | only once; twice, as for an area; three times the factor |

**The unit's idea.** Cut a solid into thin slices. If you know every slice, you know the whole.

## The reasons, and what stands on what

1. **A box.** One layer has as many cubes as the floor has squares, and there are as many layers as the height says. For sides that aren't whole it's the argument of area-01 once more, with smaller cubes.
2. **Any base, straight up.** A layer one unit high holds as many cubes as the base has squares, pieces included. So base times height, for a triangle as well as for a circle.
3. **Slices, taken as given.** Two solids stand on one table and are equally high. If at every height the two slices are equally large, the solids are equally large. A stack of coins, pushed crooked, makes it believable. The lesson says openly that it is taken as given (Cavalieri's principle), as corresponding angles were in parallel-01.
4. **The third.** Join one corner of a cube to the three faces that don't meet there. That makes three pyramids, and they are the same one, turned. So each is a third of the cube. Euclid does it with a prism (XII.7).
   For any other pyramid or cone: at a given part of the way down from the top, the slice is the base times that part twice (sim-03). So with the same height and equally large bases, all slices are equal. Another height only stretches every slice's thickness by one factor.
5. **The ball.** Half a ball with radius r stands beside a cylinder with radius r and height r, from which a cone is cut out with its tip at the centre of the floor. At the height x the ball's slice has the radius squared r × r − x × x (Pythagoras). The cylinder's slice less the cone's is r × r − x × x too, since the cone is as wide as it is high. So half a ball is a cylinder less a third of it.
6. **The surface of the ball.** Thin pyramids with their tips at the centre fill the ball, and their height is r. So the volume is a third of the surface times r. A reason and no proof, and the lesson says so, as circ-02 did with its slices.
7. **Three times.** Length, width and height each grow by the factor. For any solid: fill it with small cubes, and every one of them grows so (your sentence in sim-03, one dimension up).

**The Great Pyramid.** 146.6 m high when it was built, and 230.33 m wide. The stones on the outside are gone, and today it is lower. The lesson says "as it was built", and 2.6 million cubic metres.

**Archimedes.** He found that the ball is two thirds of the cylinder around it, in its volume and in its surface, and wanted that on his tomb. Cicero found the grave by it (Tusculan Disputations, V.23): a small column with "the figure of a sphere and a cylinder upon it". That quotation is from Yonge's translation, Project Gutenberg 14988, read today.

**Story.** Corwen measures the town's cistern, the harbour's buoy (a ball), and a heap of sand (a cone).

**A measurement here too.** A cone rolled from paper, a cylinder with the same width and height, and rice: three cones fill it. An orange for the ball's surface: its peel fills nearly four circles.

## The figures

All of them are flat drawings of solids, in slanted view, with the hidden edges dashed. In the order in which I'd miss them:

1. `half-ball` (vol-04): the half ball, and beside it the cylinder with the cone cut out. A height x moves up and down, both slices stand below, seen from above, a disc and a ring, equally large. This one needs the movement.
2. `three-pyramids` (vol-03): the cube, and its three pyramids moved apart, in steps.
3. `layers` (vol-01): a box, filled with cubes layer by layer.
4. `unrolled` (vol-02): the box or the cylinder, closed and laid out flat.
5. `cubes` (vol-05): a cube with sides 1 to 4 times as long, made of small ones.

## The checkpoint (in vol-05)

| Question | Answer | Slips |
|---|---|---|
| A box is 5 dm long, 4 wide and 3.5 high. How many cubic decimetres? | 70 | 12.5: added; 103: the surface |
| A prism is 8 cm high. Its base is a triangle, 6 cm wide and 5 high. How many cm³? | 120 | 240: the half forgotten |
| 900 litres run into a tank with a floor of 1.5 m². How many cm high does the water stand? | 60 | 0.6: metres; 6: decimetres |
| A cylinder has a radius of 3 cm and a height of 7. Its volume is how many times π? | 63 | 21: the radius only once; 42: its side |
| A cylinder has a radius of 4 cm and a height of 9. Its side, without lid and floor, is how many times π? | 72 | 36: the radius for the diameter; 144: the volume |
| A pyramid has a square base with sides of 9 m, and it is 10 m high. How many m³? | 270 | 810: the third forgotten; 405: a half in its place |
| A ball has a radius of 6 cm. Its volume is how many times π? | 288 | 216: without 4/3; 144: the surface |
| A clay figure weighs 2 kg. Another one is 3 times as high, with the same shape. How many kg? | 54 | 6: once; 18: twice |

## To rule on

1. Five lessons: yes? If four, vol-05 goes into vol-04, and its checkpoint with it.
2. Slices taken as given, and said so: yes? The other way is a limit argument for every solid, and no child reads that.
3. The surface of the ball by thin pyramids, called a reason and no proof: yes?
4. The surface of a cone. It is a slice of a circle when unrolled, and circ-03 has slices. I'd leave it out of the lessons and give it as an exercise in vol-03. Yes?
5. The syllabus says "a formula as a program, SOLVE for a missing dimension". Both belong to the algebra course, which geometry doesn't require. I'd do everything by keys and link eq-02 and fn-01 in one sentence at the end of vol-05. Yes?
6. The way back in vol-05 only by trying (1.2 is too small, 1.3 too large, 1.26 is close), with a link to num-03 for the key. Yes?
7. The five figures, and their order.

## Ruled (abacus #36607)

Approved, all seven as proposed. To do:

- a) The pushed stack of coins shows only that moving slices changes nothing. For the ball the slices have other shapes too, a disc and a ring. So a second picture in words: a stack of round slices beside a stack of square ones, each pair equally large and equally thick.
- b) Weights: "made of the same clay and solid all through", in the example and in the checkpoint.
- c) "A cube that holds twice as much", not "twice as large". The glass that is nearly empty at half its height is a cone, tip down: an eighth.
- d) Archimedes' two thirds for the surface count the cylinder's lid and floor too.
- e) The third: the cube gives it for one pyramid, with its tip above a corner. Then equal slices carry it to every base and every place of the tip, and stretching carries it to every height. In that order.
- f) ˣ√y in ALG is no finding: it takes both numbers inside, the index first, with the comma between them: GOLD ˣ√y 3 GOLD , 2 ▶ ENTER gives 1.2599 *. num-03 prints it for RPN only.
- The cone's surface as an exercise: half of the arc times the radius, from circ-03.
