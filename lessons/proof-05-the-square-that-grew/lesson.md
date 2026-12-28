---
id: proof-05
title: The square that grew
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers quotient-remainder prime straight-line-angles triangle-sum triangle-kinds congruent side-angle-side three-sides equal-angles-equal-sides alternate-angles parallelogram pythagoras-why short-side area-squares triangle-area trapezoid-area shadow-height volume-scale steepness slope-any-points not-always counterexample definitions-givens circular-reason middle-line three-houses suppose-not equal-angles-parallel no-largest-prime
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# The square that grew

<voice v="story">At Gullhaven's market somebody shows Corwen a square sheet of gold foil with 64 little squares on it. Three straight cuts, and the four pieces make a rectangle with 65 little squares. "Do it often enough," says the seller, "and you'll be rich."</voice><voice v="plain">At a market somebody shows you a square sheet of gold foil with 64 little squares on it. Three straight cuts, and the four pieces make a rectangle with 65 little squares. "Do it often enough," says the seller, "and you'll be rich."</voice>
Would you buy the foil?

## From before

```item PF5F1
prompt: What is the slope of the line through $(1, 3)$ and $(9, 7)$?
operands: 1, 3, 9, 7
topics: slope-any-points
answer: type
calculator: no
slip: PF5F1A | across divided by up | How far does the line go up for one step across? So divide the steps up by the steps across.
slip: PF5F1B | only the steps up | That is how far it goes up from one point to the other. How far is it across?
```

```item PF5F2
prompt: In a right triangle one of the two smaller angles is 27 degrees. How many degrees is the other one?
operands: 27
topics: triangle-kinds
answer: type
calculator: no
slip: PF5F2A | the right angle forgotten | That is what is left for two angles. One of them is the right angle.
slip: PF5F2B | the right angle added | That is the right angle and the 27 degrees together. What is missing to 180?
```

## Before you start

You need squared paper, a pencil, a ruler and scissors.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Four pieces

Draw a square of 8 by 8 on squared paper. Cut off a strip along the top, 3 high, and cut the strip from corner to corner. The rest is 8 wide and 5 high. Cut it on a slant, so that one piece is 5 wide at the bottom and 3 at the top, and the other one the other way round. Now lay the four pieces as a rectangle of 5 by 13. A side of 3 always goes against a side of 3.

```widget W01 grown-square
laid: square
gap: true
move: on
```

The square has this many little squares:

```keys A01 entry=alg
8 × 8 ENTER
```

```keys A01 entry=rpn
8 ENTER 8 ×
```

The screen shows <disp v="A01">64.0000</disp>. And the rectangle, 5 by 13:

```keys A02 entry=alg
5 × 13 ENTER
```

```keys A02 entry=rpn
5 ENTER 13 ×
```

The screen shows <disp v="A02">65.0000</disp>. The pieces fit, you can see it. And there is one little square more.

```item PF5T1
prompt: The trick works with a square of 13 by 13 too. Its four pieces are laid as a rectangle of 8 by 21. How many little squares does this rectangle have?
operands: 13, 13, 8, 21
topics: pieces-laid-again
twin: A02
answer: type
calculator: no
slip: PF5T1A | the square's | That is the square. What is 8 times 21?
slip: PF5T1B | the way round | That is the way round the rectangle. How many squares lie inside?
```

This time it's one fewer than the square's 169. So the seller had better not take that one.

## The line that isn't one

Paper doesn't grow when you slide or turn it. So something in the picture must be wrong. Which step did nobody give a reason for? We only saw that the pieces fit.

Look at the line from corner to corner in the rectangle. It's made of two edges. The long triangle goes 8 across and 3 up:

```keys B01 entry=alg
3 ÷ 8 ENTER
```

```keys B01 entry=rpn
3 ENTER 8 ÷
```

The screen shows <disp v="B01">0.3750</disp>. The other piece goes on from there, 5 across and 2 up, from 3 to 5:

```keys B02 entry=alg
2 ÷ 5 ENTER
```

```keys B02 entry=rpn
2 ENTER 5 ÷
```

The screen shows <disp v="B02">0.4000</disp>. The slopes aren't the same. So the two edges don't make a straight line, they make a bend.

```item PF5T2
prompt: The points $(0, 0)$, $(10, 2)$ and $(18, 4)$ look as if they were on one line. The slope from the first to the second is 0.2. What is the slope from the second to the third?
operands: 0, 0, 10, 2, 18, 4, 0.2
topics: line-or-bend
twin: B02
answer: type
calculator: no
slip: PF5T2A | the same as the first | That would be so if they were on one line. Count the steps from (10, 2) to (18, 4).
slip: PF5T2B | across divided by up | How far does it go up for one step across? So divide the steps up by the steps across.
```

```why
ask: You can see that the pieces fit. Why isn't that enough?
because: Slopes of 0.375 and 0.4 look the same to the eye. It can't tell such a small bend from a straight line. The numbers can. And that an edge is straight has to be shown, not seen.
```

The upper pieces make the same bend, turned round. Between the two bends lies a long thin gap from corner to corner. You can't see it, because it's hardly wider than a pencil line. But the four pieces are 64 little squares, as before, and the rectangle is 65. So the gap has an area of exactly 1.

```widget W02 grown-square
laid: rectangle
gap: larger
move: on
```

## Why the other picture is no trick

In [Squares on the sides](lesson:pyth-01) you also laid four pieces in two ways, and out came Pythagoras' rule. Was that a trick like this one? Then the rule would be worth nothing. So go through it step by step and ask at each one what it stands on. The short sides are $a$ and $b$, the hypotenuse is $c$.

```widget W03 four-triangles
a: 5
b: 12
slid: 0
marks: names
move: off
```

| Step | What we say | Why |
|---|---|---|
| 1 | In a square with the side $a + b$, an $a$ meets a $b$ on every side. In each corner lies a triangle. | That is how we draw it. |
| 2 | The four triangles are congruent. | Two sides, $a$ and $b$, and the right angle between them agree. |
| 3 | So each of the four tilted sides is $c$. | It's the third side of the triangle. |
| 4 | Each corner of the shape in the middle is a right angle. | Three angles lie there on a straight line. Two of them are the triangle's smaller angles, and they make 90° together. |
| 5 | So the shape in the middle is a square on $c$. | Steps 3 and 4. |
| 6 | Laid in pairs, the triangles make two rectangles, $a$ by $b$. | In each pair two corners are the right angles of the triangles. At the other two the smaller angles make 90° together. |
| 7 | In a second square of the same size, the two rectangles leave a square on $a$ and one on $b$ free. | One rectangle stands and one lies, in opposite corners. $a$ and $b$ together make the whole side, so just $a$ by $a$ and $b$ by $b$ are left beside them. |
| 8 | So $a^{2} + b^{2} = c^{2}$. | Equal pieces taken from equal squares leave equal areas. |

Here nobody says "you can see that it fits". The corners are right angles because the angles of a triangle make 180°. That is the step that is missing in the square of 8 by 8. There nobody asked whether the edges are straight, and they aren't.

So a picture can show you the way to a proof, but the proof stands in the right column. And if that column holds, one example more doesn't make it any surer. It's still good to try one, because you may have made a mistake. For 5 and 12 the free space is the large square without the four triangles, 30 each:

```keys C01 entry=alg
17 × 17 − 4 × 30 ENTER
```

```keys C01 entry=rpn
17 ENTER 17 × 4 ENTER 30 × −
```

The screen shows <disp v="C01">169.0000</disp>, and that is $5 × 5 + 12 × 12$.

```item PF5T3
prompt: Four right triangles with short sides of 6 and 8 centimetres lie in the corners of a square of 14 by 14. How many square centimetres do they leave free?
operands: 6, 8, 14, 14
topics: pythagoras-steps
twin: C01
answer: type
calculator: no
slip: PF5T3A | the large square | That is the whole square. How large are the four triangles together?
slip: PF5T3B | only one triangle taken away | There are four of them.
```

```item PF5T4
prompt: Look at the eight steps of Pythagoras' proof. Which is the first one that needs the angle sum of a triangle?
topics: pythagoras-steps
answer: type
calculator: no
working: none
slip: PF5T4A | the congruent triangles | Step 2 only needs two sides and the angle between them.
slip: PF5T4B | the square in the middle | Step 5 uses the angles too, but takes them from the step before it.
slip: PF5T4C | the two pairs | Step 6 needs it too. Is there an earlier one?
```

## Exercises

1. Work out the area of each of the four pieces of the 8 by 8 square. What do they tell you about the rectangle?
2. The square of 13 by 13 is cut into two triangles, 13 by 5, and two pieces that are 8 high, 8 wide at one end and 5 at the other. Laid as 8 by 21, it seems to lose one little square. Where is it? Compare the slopes 5 ÷ 13 and 3 ÷ 8.
3. ABC is a right triangle with the right angle at C. Show that the middle of AB is equally far from all three corners. Begin like this: from C draw a line that makes the same angle with CA as there is at A. It meets AB at a point D.

## Answers

1. The triangles have an area of $\frac{1}{2} × 8 × 3 = 12$ each. The other two are trapezoids, $\frac{1}{2} × (5 + 3) × 5 = 20$ each. Together that is $12 + 12 + 20 + 20 = 64$. So they can't cover a rectangle of 65.

2. The slopes are 0.3846, rounded, and 0.375. This time the long triangle is the steeper one. So the bends go the other way, and the pieces lie on top of each other along the line from corner to corner. The missing square lies double.

3. Call the angles at A and B $a$ and $b$. Step 1: The triangle ACD has two equal angles $a$, so $DA = DC$. Step 2: What is left of the right angle at C is $90° − a$, and that is $b$, because $a + b = 90°$. Step 3: So the triangle BCD has two equal angles $b$, and $DB = DC$. Step 4: So DA, DB and DC are all equal. D is as far from A as from B and lies on AB, so it's the middle.

## Mixed review

```item PF5M1
prompt: A round pot holds 4 litres. Another pot has the same shape, but every length is twice as long. How many litres does it hold?
operands: 4
topics: volume-scale
answer: type
calculator: no
slip: PF5M1A | only twice | It is twice as long, and also twice as wide and twice as high.
slip: PF5M1B | as for an area | That would be right for its lid. A volume grows in three directions.
```

```item PF5M2
prompt: A stick 2 metres high throws a shadow of 3 metres. At the same time a tower throws a shadow of 36 metres. How many metres high is the tower?
operands: 2, 3, 36
topics: shadow-height
answer: type
calculator: no
slip: PF5M2A | higher than its shadow | The stick is shorter than its shadow. So is the tower.
slip: PF5M2B | one metre less | The two triangles are similar. How many times as long is the tower's shadow?
```

```item PF5M3
prompt: The hypotenuse of a right triangle is 41 centimetres long, and one short side is 9. How long is the other one?
operands: 41, 9
topics: short-side
answer: type
calculator: no
slip: PF5M3A | only subtracted | Subtract the squares, not the lengths.
slip: PF5M3B | the root forgotten | That is the square of the length. Which number times itself is that?
```

```item PF5M4
prompt: Solve $9x − 4 = 5x + 32$.
topics: letter-and-numbers
answer: type
calculator: no
slip: PF5M4A | the 4 taken away on the right | Add 4 on both sides. Then $4x = 36$.
```

## Checkpoint

Questions on the whole unit.

```item CPG9A
prompt: Take $n$ times $n$, add $n$, and add 11. You get a prime for $n = 1$, 2, 3 and so on, but not for ever. Which is the first $n$ that doesn't give a prime?
operands: 11, 1, 2, 3
topics: not-always
answer: type
calculator: no
working: none
slip: CPG9A1 | one too far | That one doesn't give a prime either. But does the $n$ before it?
slip: CPG9A2 | the number, not the $n$ | That is what you get. Which $n$ did you put in?
```

```item CPG9B
prompt: A figure has four equal sides, but it isn't a square. Its larger angles are 110 degrees. How many degrees are its smaller ones?
operands: 110
topics: counterexample
answer: type
calculator: no
slip: CPG9B1 | a square after all | With 90 degrees all four would be equal. What is missing from 110 to 180?
slip: CPG9B2 | half of the large one | The four angles make 360 degrees together. How many do two neighbours make?
```

```item CPG9C
prompt: Somebody wants to show that the opposite sides of a parallelogram ABCD are equal. Step 1: The line AC cuts it into two triangles. Step 2: AB is as long as CD, because they are opposite sides. Step 3: The angles between AC and these two sides are equal, because they are alternate angles. Step 4: AC belongs to both triangles. Step 5: Two sides and the angle between them agree, so the triangles are congruent. Which step already uses what is to be shown?
operands: 1, 2, 3, 4, 5
topics: circular-reason
answer: type
calculator: no
working: none
slip: CPG9C1 | the alternate angles | AB and CD are parallel, so this step is right.
slip: CPG9C2 | the last one | It would be right if everything in it were known. Which step does it take the equal sides from?
```

```item CPG9D
prompt: A and B are 10 metres apart. P lies on their middle line, 12 metres from the middle of AB. How many metres is it from P to A?
operands: 10, 12
topics: middle-line
answer: type
calculator: no
slip: CPG9D1 | both ways added | That is the way over the middle. The straight way is shorter.
slip: CPG9D2 | the whole of AB added | From the middle to A it's only half of AB. And the straight way is shorter than both together.
slip: CPG9D3 | the root forgotten | That is the square of the distance. Which number times itself is that?
```

```item CPG9E
prompt: Three houses stand at $(0, 0)$, $(10, 0)$ and $(4, 8)$. A well is to be equally far from all three. What is its first number?
operands: 0, 0, 10, 0, 4, 8
topics: three-houses
answer: type
calculator: no
slip: CPG9E1 | under the third house | The well must be equally far from the first two houses. Where does their middle line stand?
slip: CPG9E2 | at the second house | Go only half of the way from the first house to the second.
```

```item CPG9F
prompt: A line crosses two others. The corresponding angles are 83 and 74 degrees. How many degrees is the angle where the two lines meet?
operands: 83, 74
topics: equal-angles-parallel
answer: type
calculator: no
slip: CPG9F1 | the two added | Only one of the two lies in the triangle. In place of the other it's the neighbour.
slip: CPG9F2 | both taken into the triangle | That would be the third angle if both lay in the triangle. At one crossing it's the neighbour, on a straight line.
```

```item CPG9G
prompt: Multiply 2, 3, 5 and 7, and add 13. What is left over when you divide the result by 7?
operands: 2, 3, 5, 7, 13, 7
topics: no-largest-prime
answer: type
calculator: no
slip: CPG9G1 | nothing | The product can be divided by 7. But then something was added.
slip: CPG9G2 | all that was added | That is what was added. But 7 fits into it once more.
```

```item CPG9H
prompt: The points $(0, 0)$, $(5, 1)$ and $(15, 4)$ look as if they were on one line. What is the slope from the second to the third?
operands: 0, 0, 5, 1, 15, 4
topics: line-or-bend
answer: type
calculator: no
slip: CPG9H1 | from the first to the second | That is the first piece. Count the steps from (5, 1) to (15, 4).
slip: CPG9H2 | only the steps up | That is how far it goes up from one point to the other. How far is it across?
```
