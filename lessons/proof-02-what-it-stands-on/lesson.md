---
id: proof-02
title: What it stands on
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers straight-line-angles vertical-angles parallel corresponding-angles alternate-angles co-interior triangle-sum congruent three-sides side-angle-side base-angles isosceles-angles equilateral equal-slices parallelogram-area long-side slope-down what-a-proof-does
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# What it stands on

<voice v="story">Corwen tells a child in Gullhaven that the angles of a triangle always add to 180 degrees. "Why?" asks the child. Corwen gives the reason. "And why is that so?" Corwen gives the reason for the reason. "And why is that so?"</voice><voice v="plain">You tell a child that the angles of a triangle always add to 180 degrees. "Why?" asks the child. You give the reason. "And why is that so?" You give the reason for the reason. "And why is that so?"</voice>
Does it ever end?

## From before

```item PF2F1
prompt: A line crosses two parallel lines. Between them, on the same side of the line, lie two angles. One is 71 degrees. How many degrees is the other?
operands: 71
topics: co-interior
answer: type
calculator: no
slip: PF2F1A | the same angle | Angles across from each other are equal here. These two lie on the same side.
slip: PF2F1B | to 90 degrees | Together they make a straight line, not a right angle.
```

```item PF2F2
prompt: Two sides of a triangle are equal, and the angle at each end of the third side is 38 degrees. How many degrees is the angle between the equal sides?
operands: 38
topics: isosceles-angles
answer: type
calculator: no
slip: PF2F2A | only one taken away | There are two angles of 38 degrees.
slip: PF2F2B | half of what is left | That would be right if you had the angle between the equal sides, and wanted the other two.
```

## Before you start

You need paper, a pencil, a ruler and a compass, the kind that draws circles.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Every step has its reason

Here is the proof about the triangle's angles once more. This time every step has a number, and beside it stands what it's built on.

```widget W01 triangle
a: 62
b: 71
marks: names
with: parallel
move: off
```

| Step | What we say | Why |
|---|---|---|
| 1 | Through C runs a line that is parallel to AB. | Through a point beside a line there is always a parallel. |
| 2 | The angle $a$ at C is as large as the one at A. | They are alternate angles. |
| 3 | The angle $b$ at C is as large as the one at B. | They are alternate angles. |
| 4 | At C, $a$, $c$ and $b$ make 180°. | They lie side by side on a straight line. |
| 5 | So the three angles of the triangle make 180°. | Steps 2, 3 and 4. |

It holds for the triangle in the picture too. There the angle at A is 62° and the one at B is 71°, so nobody has to measure the angle at C:

```keys A01 entry=alg
180 − 62 − 71 ENTER
```

```keys A01 entry=rpn
180 ENTER 62 − 71 −
```

The screen shows <disp v="A01">47.0000</disp>.

```item PF2T1
prompt: In the first step somebody draws a line through C that is not parallel to AB. Which is the first step whose reason no longer holds?
topics: steps-and-reasons
twin: A01
answer: type
calculator: no
working: none
slip: PF2T1A | the straight line | Step 4 is right for every straight line through C that stays outside the triangle. Which reason needs parallel lines?
slip: PF2T1B | the last step | Step 5 goes wrong too, but only because an earlier one did.
slip: PF2T1C | the line itself | That step is the one they changed. Which later step says something about angles that is only true for a parallel?
```

## Down to the ground

"And why are alternate angles equal?" Because corresponding angles are equal, and angles opposite each other are equal too. "And why are the opposite ones equal?" Because each of them makes 180° with the same neighbour. "And why are corresponding angles equal?"

Here it ends. In [Parallel lines and a line across them](lesson:parallel-01) we said openly that we take this as given. Every reason is built on another one, and if that went on for ever, no proof would be finished. So every proof must begin somewhere, and you need two things that you don't prove:

- **Definitions.** They say what a word means. Parallel lines are lines in one plane that never meet, however far you draw them.
- **Givens.** They are sentences that everybody is asked to agree to at the start.

These are the most important ones that this course has asked you for:

- Through a point beside a line there is a parallel to it.
- If a line crosses two parallels, the corresponding angles are equal.
- Three sides, two sides and the angle between them, or two angles and a side fix a triangle. (We took these from a drawing. Euclid proves them.)
- Slides, turns and folds don't change any length.
- Two solids that have equal slices at every height have equal volumes.

In the lesson about parallel lines we also asked you for the second of these turned round: if the corresponding angles are equal, the lines are parallel. That one we didn't have to ask for. You'll see its proof in [Suppose it weren't so](lesson:proof-04).

There are smaller ones that we used without a word, such as this: if you take equal pieces from equal areas, equal areas are left. Euclid wrote even that one down.

It's good to have few givens, and to say them openly. Then everybody who doesn't believe the end can go down step by step and see where they don't agree.

## Euclid's first proof

About 2300 years ago Euclid wrote the book that does all this in order. First come the definitions, then the givens, and then one proof after the other. One of his givens reads, in John Casey's English edition from 1885 (The First Six Books of the Elements of Euclid): "A circle may be described from any centre, and with any distance from that centre as radius."

His first proof makes a triangle with three equal sides. Draw it along with him. Begin with any two points A and B.

| Step | What we say | Why |
|---|---|---|
| 1 | Draw the circle round A that goes through B. | That is one of the givens. |
| 2 | Draw the circle round B that goes through A. | The same given. |
| 3 | The two circles meet at a point C. | ? |
| 4 | AC is as long as AB. | Both are radii of the first circle. |
| 5 | BC is as long as AB. | Both are radii of the second circle. |
| 6 | So all three sides are equal. | Steps 4 and 5. |

And why step 3? You can see it in the drawing. But it stands in none of his givens, and Euclid doesn't say a word about it. The most famous book of proofs has a gap on its first page of proofs. What it says is true all the same. People later added one more given that closes the gap.

So a drawing helps you to find a proof, but it isn't a reason. That is why you ask at every step: do I know this, or do I only see it?

In this triangle all three angles are equal, so each one is:

```keys B01 entry=alg
180 ÷ 3 ENTER
```

```keys B01 entry=rpn
180 ENTER 3 ÷
```

The screen shows <disp v="B01">60.0000</disp>.

```why
ask: You can see that the two circles meet. Why isn't that a reason?
because: A drawing shows one case, and only as exactly as a pencil can draw. A reason must hold for every two points A and B, also for those that nobody has drawn. So it has to come from the definitions and the givens, and not from the paper.
```

```item PF2T2
prompt: You draw Euclid's triangle ABC, and the circles meet at a second point D below AB. How many degrees is the whole angle at A between AC and AD?
topics: euclids-triangle
twin: B01
answer: type
calculator: no
slip: PF2T2A | only one triangle | That is the angle between AC and AB. Below AB lies the same triangle once more.
slip: PF2T2B | a straight line | That would be three such angles. How many are there at A?
```

## On a ball

Do the givens matter at all? Go from the North Pole straight down to the equator, a quarter of the way round along it, and straight back up to the Pole. You have walked round a triangle. Every straight path down from the Pole meets the equator at a right angle, and a quarter of the way round makes a right angle at the Pole too:

```keys C01 entry=alg
90 × 3 ENTER
```

```keys C01 entry=rpn
90 ENTER 3 ×
```

The screen shows <disp v="C01">270.0000</disp>, and not 180. Was the proof wrong? No. On a ball it already stops at step 1. The straightest lines there are the largest circles, like the equator. Two of these always meet, so there is no parallel to AB through C. Some of our other givens don't hold there either. So what we have proved is true for flat paper, where we agreed on the givens. For a small field the Earth is flat enough.

```item PF2T3
prompt: Two paths go straight down from the North Pole to the equator, with 40 degrees between them at the Pole. How many degrees do the three angles of this triangle make together?
operands: 40
topics: triangle-on-a-ball
twin: C01
answer: type
calculator: no
slip: PF2T3A | the rule for flat paper | On a ball there are no parallels. How large are the two angles at the equator?
slip: PF2T3B | only one right angle | Both paths meet the equator at a right angle.
```

## A reason that goes in a circle

"The two angles at the bottom are equal, because the two halves of the triangle are equal. And the two halves are equal, because the angles at the bottom are equal." Each sentence sounds right. But each one leans on the other, and nothing carries both. That is a circle, and no proof.

Sometimes such a circle hides inside a longer proof. Here AC and BC are equal, and somebody wants to show that the angles at A and B are equal too:

| Step | What they say |
|---|---|
| 1 | Let M be the middle of AB, and draw the line from C to M. |
| 2 | AM is as long as BM, because M is the middle. |
| 3 | The angle at A is as large as the one at B, because both halves look the same. |
| 4 | Two sides and the angle between them agree, so the two halves are congruent. |
| 5 | So the angle at A is as large as the one at B. |

```item PF2T4
prompt: Look at the five steps about the angles at A and B. One step already uses what the last one is meant to show. Which one?
topics: circular-reason
answer: type
calculator: no
working: none
slip: PF2T4A | the fourth | Step 4 would be right if everything in it were known. Which step does it take the angle from?
slip: PF2T4B | the second | M is the middle, so that is known.
slip: PF2T4C | the last one | That is the sentence to be shown. Where has it stood before?
```

## Exercises

1. Two straight lines cross. Prove that the angles opposite each other are equal. Write it in steps, each with its reason.
2. Repair the proof that goes in a circle. You may change only steps 3 and 4.
3. Prove that the four angles of every figure with four corners make 360°. On which givens does your proof stand in the end?

## Answers

1. Call an angle $a$, its neighbour $b$, and the angle opposite the first one $c$. Step 1: $a + b = 180°$, because they lie on a straight line. Step 2: $b + c = 180°$, because they lie on the other straight line. Step 3: So $a$ and $c$ are both $180° − b$, and they are equal.

2. Step 3: The side CM belongs to both halves. Step 4: AC and BC are equal, AM and BM are equal, and CM is the same. So all three sides agree, and the two halves are congruent. Then step 5 follows, and no step uses it before.

3. Step 1: A line from one corner to the opposite one cuts the figure into two triangles. (If the figure has a dent, draw the line from the corner of the dent.) Step 2: The angles of each triangle make 180°. Step 3: The angles of the two triangles together are the four angles of the figure, so $2 × 180° = 360°$. It stands on the triangle's angles, and so on the parallel through a point and on corresponding angles.

## Mixed review

```item PF2M1
prompt: The short sides of a right triangle are 12 and 35 centimetres long. How long is the hypotenuse?
operands: 12, 35
topics: long-side
answer: type
calculator: no
slip: PF2M1A | the two added | The hypotenuse is shorter than the way along the two short sides.
slip: PF2M1B | the root forgotten | That is the area of its square. Which number times itself is that?
```

```item PF2M2
prompt: What is the slope of the line through $(2, 8)$ and $(7, −2)$?
operands: 2, 8, 7, 2
topics: slope-down
answer: type
calculator: no
slip: PF2M2A | the sign wrong | Go from left to right. Does the line go up or down?
slip: PF2M2B | only the steps down | That is how far it goes down from one point to the other. How far is it across?
```

```item PF2M3
prompt: A parallelogram has a base of 12 centimetres and a height of 7. How many square centimetres is its area?
operands: 12, 7
topics: parallelogram-area
answer: type
calculator: no
slip: PF2M3A | halved | Half of it would be a triangle.
slip: PF2M3B | all sides added | That would be the way round a rectangle. How many squares lie inside?
```

```item PF2M4
prompt: Solve $8x − 3 = 5x + 33$.
topics: letter-and-numbers
answer: type
calculator: no
slip: PF2M4A | the 3 taken away on the right | Add 3 on both sides. Then $3x = 36$.
```
