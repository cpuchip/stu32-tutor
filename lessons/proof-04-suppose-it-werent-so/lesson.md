---
id: proof-04
title: Suppose it weren't so
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers straight-line-angles corresponding-angles quotient-remainder divides prime triangle-sum triangle-kinds root-two-proof circle-tangent tangent-length pyramid-volume map-scale not-always definitions-givens circular-reason triangle-on-a-ball
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Suppose it weren't so

<voice v="story">It rained in Gullhaven all night, and somebody left the harbour gate open. Was it Corwen? "Suppose it was me," she says. "Then I walked an hour through the rain, and my only coat is wet. Here it is. It's dry."</voice><voice v="plain">It rained all night, and somebody left the garden gate open. Was it you? "Suppose it was me," you say. "Then I walked an hour through the rain, and my only coat is wet. Here it is. It's dry."</voice>
How can you show something by saying the opposite?

## From before

```item PF4F1
prompt: What is left over when you divide 47 by 5?
operands: 47, 5
topics: quotient-remainder
answer: type
calculator: no
slip: PF4F1A | how often it goes | That is how many times 5 fits into it. How much is left then?
slip: PF4F1B | how much is missing | That much is missing to 50. Count from 45 instead.
```

```item PF4F2
prompt: A triangle has a right angle and an angle of 34 degrees. How many degrees is the third angle?
operands: 34
topics: triangle-kinds
answer: type
calculator: no
slip: PF4F2A | the right angle forgotten | That is what is left for two angles. One of them is the right angle.
slip: PF4F2B | the right angle added | That is the right angle and the other one together. What is missing to 180?
```

## Before you start

You need paper and a pencil.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Two right angles in one triangle

Can a triangle have two right angles? Try to draw one. The two sides go up side by side, and they don't seem to meet. But a drawing that doesn't work isn't a proof yet. Perhaps they meet very far up.

So suppose that there is such a triangle. The three angles of every triangle make 180°. Then this much is left for the third one:

```keys A01 entry=alg
180 − 90 − 90 ENTER
```

```keys A01 entry=rpn
180 ENTER 90 − 90 −
```

The screen shows <disp v="A01">0.0000</disp>. An angle of 0° is no corner at all. But a triangle has three corners. So such a triangle can't exist, and we know that without looking very far up.

```item PF4T1
prompt: Suppose a triangle had three angles that are all smaller than 60 degrees. Each of them is a whole number of degrees. How many degrees would the three make together at most?
operands: 60
topics: suppose-not
twin: A01
answer: type
calculator: no
slip: PF4T1A | three times 60 | Then each would be 60, and not smaller. Which is the largest whole number below 60?
slip: PF4T1B | one of them alone | That is one of the angles. There are three.
slip: PF4T1C | only one of them made smaller | All three must be smaller than 60, not only one.
```

```why
ask: Why was it right to begin with something wrong?
because: We didn't say that such a triangle exists. We only asked what would follow. Every step after that was right, and right steps never lead from something true to something impossible. We came to a corner with 0°. So the beginning wasn't true.
```

## Equal angles make parallel lines

Here a line crosses two others at A and B. The angles marked at A and B are corresponding angles. Turn the line at B, and watch where the two meet.

```widget W01 two-lines
left: 61
right: 64
move: on
```

If the two angles are equal, the lines seem never to meet. In [Parallel lines and a line across them](lesson:parallel-01) you were asked to believe that the two lines are parallel then. Now you can prove it. Call each of the two equal angles $a$. Could the lines meet after all, far out, perhaps behind the clouds?

1. Suppose they meet at a point C above AB.
2. Then A, B and C are the corners of a triangle.
3. Its angle at A is $a$. Its angle at B is the neighbour of the marked one, on a straight line. So it is $180° − a$.
4. These two make 180° together already. Nothing is left for the angle at C, and that can't be.
5. So they don't meet above AB. Below AB it's the same: there the triangle has $180° − a$ at A, the neighbour of the marked angle, and $a$ at B, opposite the marked one.

Two lines in one plane that never meet are parallel. So these two are. If both stand at a right angle to the line across, that's the case of 90° and 90°.

And if the corresponding angles are only nearly equal, as in the picture at first, 61° at A and 64° at B? Then the triangle has 61° at A and $180° − 64° = 116°$ at B, and for C this is left:

```keys A02 entry=alg
180 − 61 − 116 ENTER
```

```keys A02 entry=rpn
180 ENTER 61 − 116 −
```

The screen shows <disp v="A02">3.0000</disp>. So these two lines do meet, far out, at an angle of 3°.

```item PF4T2
prompt: A line crosses two others. The corresponding angles are 72 and 65 degrees. How many degrees is the angle where the two lines meet?
operands: 72, 65
topics: equal-angles-parallel
twin: A02
answer: type
calculator: no
slip: PF4T2A | the two added | Only one of the two lies in the triangle. In place of the other it's the neighbour.
slip: PF4T2B | both taken into the triangle | That would be the third angle if both lay in the triangle. At one crossing it's the neighbour, on a straight line.
```

Now go down to the ground, as in the lesson before last. Step 4 stands on the angle sum. That stands on corresponding angles between parallels, and on the given that through a point beside a line there is a parallel. So our proof needs those two. You mustn't take it as a reason for them, or you would go in a circle. And on the ball, where the parallel is missing, the proof fails. All the straight paths down from the North Pole cross the equator at the same right angle, and yet they meet at the Pole. Euclid found a proof that does without the angle sum.

## The opposite

This kind of proof always has the same four parts:

1. Say the opposite of what you want to show.
2. Go on from there with right steps only.
3. Come to something that can't be.
4. So the opposite is wrong, and what you wanted to show is right.

Be careful with the first part. What is the opposite of "all swans are white"? It isn't "no swan is white". It is "at least one swan isn't white". For a claim about all, one counterexample is the opposite.

## Is there a largest prime?

The larger the numbers get, the rarer the primes become. Between 1 and 100 there are 25 of them, and between 1001 and 1100 only 16. Do they stop somewhere?

Suppose there were a largest prime. Then you could write all primes on one list. Say the list is 2, 3, 5, 7, 11, 13, and that's all. Multiply them all, and add 1:

```keys B01 entry=alg
2 × 3 × 5 × 7 × 11 × 13 + 1 ENTER
```

```keys B01 entry=rpn
2 ENTER 3 × 5 × 7 × 11 × 13 × 1 +
```

The screen shows <disp v="B01">30,031.0000</disp>. Divide this number by any prime on the list. The product can be divided by each of them, because each is in it. So 1 is left over every time, and no prime on the list divides our number.

```item PF4T3
prompt: Multiply 2, 3, 5, 7 and 11, and add 15. What is left over when you divide the result by 11?
operands: 2, 3, 5, 7, 11, 15, 11
topics: no-largest-prime
twin: B01
answer: type
calculator: no
slip: PF4T3A | nothing | The product can be divided by 11. But then something was added.
slip: PF4T3B | as in the example | In the example 1 was added. How much was it here?
slip: PF4T3C | all that was added | That is what was added. But 11 fits into it once more.
```

Now take the smallest number above 1 that divides 30,031. It is a prime. For if a smaller number above 1 divided it, that one would divide 30,031 too, and it would be smaller than the smallest. That can't be. So here is a prime that isn't on the list. But all primes were on the list.

It's the same with every list, however long it is. You multiply, add 1, and find a prime that is missing. So no list has all the primes, and there is no largest one. Euclid already knew that.

Is 30,031 a prime itself? You may think so, but nobody said it. Its smallest divisor above 1 is 59:

```keys C01 entry=alg
59 × 509 ENTER
```

```keys C01 entry=rpn
59 ENTER 509 ×
```

The screen shows <disp v="C01">30,031.0000</disp>. Both 59 and 509 are primes, and neither was on the list. That is all that the proof promised.

## When you need it

You know another proof of this kind already. [Numbers that are not fractions](lesson:root-01) shows that $\sqrt{2}$ is not a fraction. It begins: suppose it were one.

But don't use the opposite where you can do without. The shortest way from a point to a line is the one at a right angle. Every other way is the hypotenuse of a right triangle, and the first one is one of its short sides. That says at once why, and nothing has to be supposed.

```item PF4T4
prompt: In a box are 12 balls. Somebody says: "All 12 are red." The opposite is: "At least … of them are not red." Which number belongs in the gap?
operands: 12, 12
topics: the-opposite
answer: type
calculator: no
working: none
slip: PF4T4A | none is red | That would say much more. How many balls are enough to make the first sentence wrong?
slip: PF4T4B | not one is meant | Then all could still be red. How many do you need to show that it's wrong?
```

```item PF4T5
prompt: How many people must be in a room, so that surely two of them were born on the same day of the week?
topics: suppose-not
answer: type
calculator: no
slip: PF4T5A | one for each day | Suppose no two share a day. Then this many still fit, one on each day.
slip: PF4T5B | two for each day | With that many it's sure, but fewer are enough. How many can come without two sharing a day?
```

## Exercises

1. Show that every triangle has an angle of 60° or more.
2. A whole number $n$ multiplied by itself gives an even number. Show that $n$ is even too. Suppose it were odd.
3. 25 people are in a room. Show that at least three of them were born in the same month.

## Answers

1. Suppose all three angles were smaller than 60°. Then together they would be smaller than $3 × 60° = 180°$. But they make exactly 180°. So at least one of them is 60° or more.

2. Suppose $n$ were odd. Then $n$ is an even number and 1 more. So $n × n$ is $n$ times that even number, and one $n$ more. The first part is even, and $n$ is odd, so the sum is odd. But $n × n$ is even. So $n$ isn't odd, it's even.

3. Suppose no month had more than two of them. There are 12 months, so there would be at most $12 × 2 = 24$ people in the room. But there are 25. So at least one month has three or more.

## Mixed review

```item PF4M1
prompt: A pyramid has a floor of 30 square metres and a height of 8 metres. How many cubic metres is its volume?
operands: 30, 8
topics: pyramid-volume
answer: type
calculator: no
slip: PF4M1A | the whole box | That is the box with this floor and height. How many such pyramids are as large as the box?
slip: PF4M1B | halved | A triangle is half of its parallelogram. What part of its box is a pyramid?
```

```item PF4M2
prompt: On a map with the scale 1 : 25,000 two bridges are 6 centimetres apart. How many metres is that on the land?
topics: map-scale
answer: type
calculator: no
slip: PF4M2A | left in centimetres | That many centimetres it is. How many centimetres are in a metre?
slip: PF4M2B | divided by 1000 | You divided by 1000. How many centimetres are in a metre?
```

```item PF4M3
prompt: A circle has a radius of 8 centimetres. A point is 17 centimetres from its centre. How many centimetres long is the tangent from this point to the circle?
operands: 8, 17
topics: tangent-length
answer: type
calculator: no
slip: PF4M3A | only subtracted | Subtract the squares, not the lengths.
slip: PF4M3B | the root forgotten | That is the square of the length. Which number times itself is that?
```

```item PF4M4
prompt: Solve $6x + 11 = 2x + 59$.
topics: letter-and-numbers
answer: type
calculator: no
slip: PF4M4A | the 11 added on the right | Take 11 away on both sides. Then $4x = 48$.
```
