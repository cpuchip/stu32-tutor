---
id: proof-03
title: The other way round
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers straight-line-angles vertical-angles congruent three-sides side-angle-side base-angles equal-angles-equal-sides right-angle-test pythagoras-back point-distance midpoint right-angle-slopes congruent-moves fold area-scale angle-at-the-edge triangle-area steps-and-reasons counterexample
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# The other way round

<voice v="story">Three houses in Gullhaven want to dig a well together. No house shall have a longer way to it than another. Corwen is asked where to dig.</voice><voice v="plain">Three houses want to dig a well together. No house shall have a longer way to it than another. They ask you where to dig.</voice>
Is there such a place at all?

## From before

```item PF3F1
prompt: How far is it from $(2, 9)$ to $(6, 12)$?
operands: 2, 9, 6, 12
topics: point-distance
answer: type
calculator: no
slip: PF3F1A | both ways added | That is the way round the corner. The straight way is shorter.
slip: PF3F1B | the root forgotten | That is the square of the distance. Which number times itself is that?
```

```item PF3F2
prompt: Two angles lie side by side on a straight line, and they are equal. How many degrees is each?
topics: straight-line-angles
answer: type
calculator: no
slip: PF3F2A | both together | That is what the two make together.
slip: PF3F2B | half too many times | That would be four of them on the line.
```

## Before you start

You need paper, a pencil, a ruler and a compass, the kind that draws circles.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## If, then

"If it has rained, the street is wet." That's right. Now turn it round: "If the street is wet, it has rained." That isn't always so. Somebody may have washed the street.

Many sentences in geometry have this form too: if this, then that. Turned round, such a sentence makes a new claim. It may be right or wrong, and the old proof doesn't help it:

- "If a figure is a square, its four sides are equal." That's right. Turned round it's wrong: the figure of four sticks that leans over is the counterexample.
- "If a triangle has a right angle, the squares on its short sides fit the square on the longest one." That's right, and it's right turned round too. But in [The rule turned round](lesson:pyth-02) that needed a reason of its own.

## Equally far from two houses

Begin with two houses, A at (1, 1) and B at (9, 5). Move the place P until it's equally far from both. Find more than one such place.

```widget W01 middle-line
points: A 1 1, B 9 5
x: 5
y: 8
lines: no
move: on
```

One of them is (3, 7). From A it's 2 across and 6 up:

```keys A01 entry=alg
√x 2 × 2 + 6 × 6 ENTER
```

```keys A01 entry=rpn
2 ENTER 2 × 6 ENTER 6 × + √x
```

The screen shows <disp v="A01" e="alg">6.3246</disp><disp v="A01" e="rpn">≈6.3246</disp>. From B it's 6 across and 2 up, so the same two numbers and the same distance.

Now let the picture show the middle line of AB. That is the line through the middle M of AB, at a right angle to it. Every place that you found lies on it. So here is what we expect: the places equally far from both houses are exactly the points of the middle line. That makes two claims. Whoever stands on the middle line is equally far from both. And whoever is equally far from both stands on the middle line.

```item PF3T1
prompt: A house stands at $(1, 4)$. The place $(13, 13)$ lies on the middle line of this house and another one. How far is it from the other house?
operands: 1, 4, 13, 13
topics: middle-line
twin: A01
answer: type
calculator: no
slip: PF3T1A | both ways added | That is the way round the corner. The straight way is shorter.
slip: PF3T1B | the root forgotten | That is the square of the distance. Which number times itself is that?
```

## Two claims, two proofs

A few places that fit are only examples. Let P be any point on the middle line:

| Step | What we say | Why |
|---|---|---|
| 1 | AM is as long as BM. | M is the middle. If P is M itself, we are done. |
| 2 | At M there is a right angle on both sides. | That is how the middle line is drawn. |
| 3 | PM belongs to both triangles, PMA and PMB. | It's the same side. |
| 4 | The two triangles are congruent. | Two sides and the angle between them agree. |
| 5 | So PA is as long as PB. | It's the third side in both. |

This says: if P is on the middle line, then it's equally far from A and B. It doesn't say that there are no other such places, somewhere beside the line. That is the sentence turned round: if P is equally far from A and B, then it's on the middle line. It needs its own proof:

| Step | What we say | Why |
|---|---|---|
| 1 | Let M be the middle of AB. If P lies on the line AB, it's M, and so it's on the middle line. | Only the middle is equally far from both ends. |
| 2 | If not, draw PM. The triangles PMA and PMB agree in all three sides. | PA and PB are equal, AM and BM are equal, and PM is the same. |
| 3 | So their angles at M are equal. | Three sides fix a triangle. |
| 4 | Each of them is a right angle. | Together they make a straight line, 180°. |
| 5 | So P lies on the middle line. | Through M there is only one line at a right angle to AB. |

Compare the two. The first one knows the right angle and finds the equal sides. The second knows the equal sides and finds the right angle. Only both together say: the middle line is all places that are equally far from A and B, and no others.

## The well

Now three houses, A at (0, 0), B at (8, 0) and C at (2, 6). They don't stand on one line.

```widget W02 middle-line
points: A 0 0, B 8 0, C 2 6
x: 5
y: 5
lines: yes
move: on
```

The middle line of AB and the one of AC meet at a point W. In the picture that is (4, 2). To A it's 4 across and 2 up:

```keys B01 entry=alg
√x 4 × 4 + 2 × 2 ENTER
```

```keys B01 entry=rpn
4 ENTER 4 × 2 ENTER 2 × + √x
```

The screen shows <disp v="B01" e="alg">4.4721</disp><disp v="B01" e="rpn">≈4.4721</disp>. To B it's also 4 and 2, and to C it's 2 and 4. So the well belongs there, and it works for every three houses that don't stand on one line:

- The sides AB and AC have different directions, so their middle lines aren't parallel. They meet at a point W.
- W is on the middle line of AB, so $WA = WB$. It's on the one of AC too, so $WA = WC$.
- So WB and WC are equal as well. And now comes the sentence turned round: W is also on the middle line of BC.

All three middle lines go through one point. Nobody has to try that out, and there is only one place for the well. If you draw a circle round W through A, it goes through B and C too.

If the three houses stand on one line, the middle lines are parallel, and there is no such place.

```why
ask: Why is there no second place for the well?
because: A second place would be equally far from A and B, so it would lie on their middle line. In the same way it would lie on the middle line of A and C. But these two lines meet only once.
```

```item PF3T2
prompt: Three houses stand at $(0, 0)$, $(16, 0)$ and $(2, 14)$. The well is at $(8, 6)$. How far is it from each house?
operands: 0, 0, 16, 0, 2, 14, 8, 6
topics: three-houses
twin: B01
answer: type
calculator: no
slip: PF3T2A | both ways added | That is the way round the corner. The straight way is shorter.
slip: PF3T2B | the root forgotten | That is the square of the distance. Which number times itself is that?
```

```item PF3T3
prompt: Turn each of these three sentences round. First: "If a number ends in 0, it can be divided by 5." Second: "If two sides of a triangle are equal, the angles opposite them are equal." Third: "If two angles are opposite each other where two lines cross, they are equal." How many of them stay right?
operands: 0, 5
topics: claim-turned
answer: type
calculator: no
working: none
slip: PF3T3A | the numbers or the crossing taken as right | Can 15 be divided by 5? Must two equal angles always lie opposite each other at a crossing?
slip: PF3T3B | all three | Look for a counterexample to each. Begin with the numbers that can be divided by 5.
slip: PF3T3C | none | Draw a triangle with two equal angles. What do you see about its sides?
```

## Exercises

1. "If two triangles are congruent, they have the same area." Turn the sentence round. Is it right?
2. Three houses stand at (0, 0), (6, 0) and (0, 8). Where does the well belong, and what is special about the place?
3. Two congruent triangles ABC and DEF lie anywhere on a sheet, A belongs to D, B to E and C to F. Show that at most three folds lay the first one on the second. Begin with the middle line of A and D.

## Answers

1. "If two triangles have the same area, they are congruent." That's wrong. A right triangle with short sides 3 and 4 and one with short sides 2 and 6 both have the area 6. Their longest sides are 5 and $\sqrt{40}$, about 6.32, so they aren't congruent.

2. The middle line of the first two is upright at $x = 3$, and the one of the first and the third is level at $y = 4$. So the well belongs at (3, 4), 5 from each house. That is the middle of the line between (6, 0) and (0, 8). At (0, 0) there is a right angle, and the circle has the longest side as its diameter.

3. Step 1: Fold over the middle line of A and D. A lands on D. Step 2: B has landed somewhere, and from D it's as far away as E, because AB and DE are equal and a fold keeps lengths. So D lies on the middle line of that place and E. Fold over it: D stays, and B lands on E. Step 3: If C isn't on F yet, both are equally far from D, and equally far from E. So D and E both lie on their middle line, and it's the line through D and E. Fold over it: D and E stay, and C lands on F. If a corner already lies where it belongs, you leave out its fold. Steps 2 and 3 use the sentence turned round.

## Mixed review

```item PF3M1
prompt: Two points on a circle and its centre make an angle of 146 degrees at the centre. How many degrees is the angle at a point on the far side of the circle, over the same two points?
operands: 146
topics: angle-at-the-edge
answer: type
calculator: no
slip: PF3M1A | as large as at the centre | From farther away the two points look closer together.
slip: PF3M1B | doubled | Which of the two is the larger one, the one at the centre or the one at the edge?
```

```item PF3M2
prompt: A picture has an area of 5 square centimetres. You make every length 3 times as long. How many square centimetres is the new area?
operands: 5, 3
topics: area-scale
answer: type
calculator: no
slip: PF3M2A | only once | It gets longer, and it gets wider too.
slip: PF3M2B | once too often | An area grows in two directions, not in three.
```

```item PF3M3
prompt: A triangle has a base of 14 centimetres and a height of 9. How many square centimetres is its area?
operands: 14, 9
topics: triangle-area
answer: type
calculator: no
slip: PF3M3A | not halved | That is the parallelogram with this base and height.
slip: PF3M3B | added | An area counts squares. What is 14 times 9, and what is half of it?
```

```item PF3M4
prompt: Solve $7x + 5 = 3x + 49$.
topics: letter-and-numbers
answer: type
calculator: no
slip: PF3M4A | the 5 added on the right | Take 5 away on both sides. Then $4x = 44$.
```
