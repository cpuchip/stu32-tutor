---
id: proof-01
title: Always?
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation letter-and-numbers prime triangle-sum three-sides area-squares quarter-turn right-angle-slopes midpoint
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# Always?

<voice v="story">Round Gullhaven's market place, which is a circle, stand posts. For the fair Corwen joins every post to every other with a rope. With 2 posts the ropes cut the place into 2 parts, with 3 posts into 4, with 4 posts into 8, and with 5 posts into 16.</voice><voice v="plain">Round a market place, which is a circle, stand posts. For a fair you join every post to every other with a rope. With 2 posts the ropes cut the place into 2 parts, with 3 posts into 4, with 4 posts into 8, and with 5 posts into 16.</voice>
How many parts will there be with 6 posts?

## From before

```item PF1F1
prompt: The number 91 is not a prime. What is the smallest prime that divides it?
operands: 91
topics: prime
answer: type
calculator: no
slip: PF1F1A | the larger one | That one divides it too. Which number do you multiply it by to get 91?
slip: PF1F1B | 3 tried by the look of it | 3 times 30 is 90. Try 5 and 7 as well.
```

```item PF1F2
prompt: Two angles of a triangle are 47 and 85 degrees. How many degrees is the third one?
operands: 47, 85
topics: triangle-sum
answer: type
calculator: no
slip: PF1F2A | only the two together | That is the first two together. What is missing to 180?
```

## Before you start

You need paper, a pencil, a ruler and a compass, the kind that draws circles.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Count the parts

Write down your guess first. Then draw a large circle with six points on it, not evenly spaced. Leave one gap that is clearly wider than the others. Join every point to every other, and write a number into each part as you count.

```widget W01 circle-parts
points: 5
move: on
```

2, 4, 8, 16, and then it isn't 32. With six points there are 31 parts. Did you count one too few? Count again, it stays 31. (If three ropes meet in the same place inside, there are even fewer.)

Nothing was wrong with the first four numbers. They really are each twice the one before. But that was no reason why the next one should be twice as large too. We only expected it.

## Forty examples in a row

Here is a rule that holds much longer. Take a whole number $n$, multiply it by itself, add $n$, and add 41. For $n = 0$ that's 41, for $n = 1$ it's 43, for $n = 2$ it's 47, and for $n = 3$ it's 53. They are all primes. Is it always so? For $n = 39$:

```keys A01 entry=alg
39 × 39 + 39 + 41 ENTER
```

```keys A01 entry=rpn
39 ENTER 39 × 39 + 41 +
```

The screen shows <disp v="A01">1,601.0000</disp>. That is a prime too, and so are all the others in between. Forty examples, from 0 to 39, and not one is wrong. Now $n = 40$:

```keys A02 entry=alg
40 × 40 + 40 + 41 ENTER
```

```keys A02 entry=rpn
40 ENTER 40 × 40 + 41 +
```

The screen shows <disp v="A02">1,681.0000</disp>. Is it a prime? Take the root:

```keys A03 entry=alg
√x 1681 ENTER
```

```keys A03 entry=rpn
1681 √x
```

The screen shows <disp v="A03">41.0000</disp>. So 1681 is 41 times 41, and no prime.

You could have seen that without trying the first forty. $40 × 40 + 40$ is 40 times 40 and one 40 more, so $41 × 40$. Add one more 41, and it is $41 × 41$. Somebody who asks for the reason finds the mistake sooner than somebody who collects examples.

```item PF1T1
prompt: Take $n$ times $n$, add $n$, and add 17. You get a prime for $n = 0$, 1, 2 and so on, but not for ever. Which is the first $n$ that doesn't give a prime?
operands: 17, 0, 1, 2
topics: not-always
twin: A03
answer: type
calculator: no
slip: PF1T1A | one too far | That one doesn't give a prime either. But does the $n$ before it?
slip: PF1T1B | the number, not the $n$ | That is what you get. Which $n$ did you put in?
```

## One is enough

"It is always so" is a large claim. To show that it's wrong, you need only one case where it isn't so. Such a case is called a counterexample. $n = 40$ is one, and so is the circle with six points.

Here is another claim: "If a figure with four corners has four equal sides, it is a square." Lay four equal sticks on the table, joined at their ends, and push. The sides stay equal, but the figure leans over. It isn't a square any more, and the claim is wrong. What do its angles still do? A line from corner to corner cuts it into two triangles with the same three sides. So the two angles that this line doesn't touch are equal. The other line from corner to corner shows the same for the other two. All four together make 360°, twice 180°. So two angles next to each other make 180°. If one is 65°, the next one is:

```keys B01 entry=alg
180 − 65 ENTER
```

```keys B01 entry=rpn
180 ENTER 65 −
```

The screen shows <disp v="B01">115.0000</disp>.

```why
ask: One counterexample shows that a claim is wrong. Why doesn't one example show that a claim is right?
because: The claim speaks about all cases. A single case that doesn't fit breaks it. But a case that fits says nothing about the others, and there may be one among them that doesn't.
```

```item PF1T2
prompt: A figure has four equal sides, but it isn't a square. Its larger angles are 128 degrees. How many degrees are its smaller ones?
operands: 128
topics: counterexample
twin: B01
answer: type
calculator: no
slip: PF1T2A | half of the large one | The four angles make 360 degrees together. How many do two neighbours make?
slip: PF1T2B | a square after all | With 90 degrees all four would be equal. What is missing from 128 to 180?
```

## What a proof does

In [The angles of a triangle](lesson:tri-01) you tore off three corners and laid them side by side. They fitted along a straight line. You could do that with a hundred triangles, and it would be like the forty primes: a hundred examples. And the protractor even said 181°, because each reading was rounded a little.

But then came a reason, with a parallel line through one corner. It never said how large the angles are. So it speaks about all triangles at once, also about those that nobody has drawn yet. That is a proof: a reason that holds for every case.

So examples can do two things. They can give you an idea of what may be true, and one of them may be a counterexample. But a counterexample must be exact, and not a slip of the ruler or the protractor. What examples can't do is show that something is always so.

## Exercises

1. "If you add two primes, you get an even number." Is it always so? If not, find a counterexample.
2. "If the way round a rectangle is longer, its area is larger too." Compare a rectangle of 9 by 1 with one of 5 by 4.
3. $n × n + n$ is 2 for $n = 1$, 6 for $n = 2$, 12 for $n = 3$ and 20 for $n = 4$. These are all even. Is it always so? Look for a counterexample, or for a reason.

## Answers

1. $3 + 5 = 8$ and $5 + 7 = 12$ are even. But $2 + 3 = 5$ is odd, so the claim is wrong. 2 is the only even prime, and every counterexample has it in it.

2. The first one has a way round of 20 and an area of 9. The second has a way round of 18 and an area of 20. So the way round is longer and the area smaller, and the claim is wrong.

3. It is always so, and there is a reason. $n × n + n$ is $n$ times the next number, $n × (n + 1)$. Of two numbers next to each other one is even. And if you multiply an even number by any whole number, the result is even. So this isn't four examples any more, it is every $n$.

## Mixed review

```item PF1M1
prompt: The point $(5, 8)$ is turned a quarter turn to the left about $(0, 0)$. What is the first number of its new place?
operands: 5, 8, 0, 0
topics: quarter-turn
answer: type
calculator: no
working: none
slip: PF1M1A | turned to the right | Up becomes left, if you turn to the left.
slip: PF1M1B | a half turn | That is two quarter turns. After one, the two numbers have changed places.
```

```item PF1M2
prompt: A line has the slope −2. What is the slope of a line at a right angle to it?
operands: 2
topics: right-angle-slopes
answer: type
calculator: no
slip: PF1M2A | only turned over | One line goes down to the right. Which way does the other one go?
slip: PF1M2B | only the sign | With 1 across it goes 2 down. After the turn it's 2 across.
```

```item PF1M3
prompt: What is the first number of the point in the middle between $(−11, 6)$ and $(3, 9)$?
operands: 11, 6, 3, 9
topics: midpoint
answer: type
calculator: no
slip: PF1M3A | the minus sign lost, or half of the way | One point is left of 0. Take $−11 + 3$, and then half of it.
slip: PF1M3B | not halved | That is −11 and 3 together. Now take half.
```

```item PF1M4
prompt: Solve $9x + 7 = 4x + 52$.
topics: letter-and-numbers
answer: type
calculator: no
slip: PF1M4A | the 7 added on the right | Take 7 away on both sides. Then $5x = 45$.
```
