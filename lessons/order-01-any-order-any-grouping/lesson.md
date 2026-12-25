---
id: order-01
title: Any order, any grouping
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation column-addition multiply-first add-negatives subtract-negatives
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Hesk
voices: story plain
---

# Any order, any grouping

<voice v="story">Three carts reach the mill in Thornwick, with 38, 75 and 62 sacks of grain. Hesk has the total before the last cart stops.</voice><voice v="plain">Three carts bring 38, 75 and 62 sacks of grain. You can have the total in a moment, without writing anything down.</voice>
The trick is to choose the order. This lesson shows when you may do that, and when you may not.

## From before

```item OR1F1
prompt: Work out $4 + (−9)$.
topics: add-negatives
answer: type
calculator: no
slip: OR1F1A | the sign lost | From 4, move 9 to the left. That goes past 0, so the answer is below zero.
```

```item OR1F2
prompt: Work out $2 + 3 × 4$.
topics: multiply-first
answer: type
calculator: no
slip: OR1F2A | added first | Multiplying comes before adding: $3 × 4$ first, then the 2.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Adding in any order

From left to right, $38 + 75$ needs a carry. But 38 and 62 make 100 at once, so add those two first: $100 + 75 = 175$ sacks.

```keys A01 entry=alg
38 + 62 + 75 ENTER
```

```keys A01 entry=rpn
38 ENTER 62 + 75 +
```

The screen shows <disp v="A01">175.0000</disp>. In the order the carts came:

```keys A02 entry=alg
38 + 75 + 62 ENTER
```

```keys A02 entry=rpn
38 ENTER 75 + 62 +
```

The screen shows <disp v="A02">175.0000</disp>, the same. The sacks don't care which cart is counted first.

Two rules are at work. You may swap two numbers that you add: adding is **commutative**. And you may choose which pair to add first: adding is
**associative**. Together they say that numbers you only add can be added in any order and in any groups.

```item OR1T1
prompt: Work out $46 + 89 + 54$. Look for a pair that makes a round number.
twin: A02
topics: any-order-add
answer: type
calculator: no
slip: OR1T1A | a carry lost | $46 + 54$ is 100, not 90: the 6 and the 4 make another ten.
slip: OR1T1B | stopped at the pair | 100 is $46 + 54$. The 89 still has to be added.
```

## Multiplying in any order

Multiplying follows the same two rules. For $25 × 17 × 4$, take 25 and 4 first: they make 100, and $100 × 17 = 1700$.

```keys B01 entry=alg
25 × 17 × 4 ENTER
```

```keys B01 entry=rpn
25 ENTER 17 × 4 ×
```

The screen shows <disp v="B01">1,700.0000</disp>.

```item OR1T2
prompt: Work out $5 × 13 × 20$. Look for a pair that makes a round number.
twin: B01
topics: any-order-times
answer: type
calculator: no
slip: OR1T2A | a 0 lost | $5 × 20$ is 100, not 10.
slip: OR1T2B | the last number added | $5 × 20$ is 100. The 13 is multiplied too, not added.
```

The rules are for adding alone, or for multiplying alone. In $2 + 3 × 4$ the two are mixed, and there the multiplying still comes first: 14.

## Not for taking away, and not for dividing

With $−$, the order matters. $12 − 7$ is 5. Turn it round:

```keys C01 entry=alg
7 − 12 ENTER
```

```keys C01 entry=rpn
7 ENTER 12 −
```

The screen shows <disp v="C01">-5.0000</disp>, not 5. Dividing is the same: $24 ÷ 6$ is 4, but $6 ÷ 24$ is a quarter.

The grouping matters too. In $12 − 7 − 2$ nothing says which − comes first, so everyone reads it from left to right: $12 − 7$ is 5, and
$5 − 2$ is 3.

```keys D01 entry=alg
12 − 7 − 2 ENTER
```

```keys D01 entry=rpn
12 ENTER 7 − 2 −
```

The screen shows <disp v="D01">3.0000</disp>.

```item OR1T3
prompt: Work out $30 − 12 − 6$.
twin: D01
topics: left-to-right
answer: type
calculator: no
slip: OR1T3A | the second pair first | Read from left to right: $30 − 12$ first, then take away the 6.
```

Now go back to 12, 7 and 2, and take $7 − 2$ first:

```keys D02 entry=alg
12 − () 7 − 2 ▶ ENTER
```

```keys D02 entry=rpn
12 ENTER 7 ENTER 2 − −
```

The screen shows <disp v="D02">7.0000</disp>, a different answer. <entry e="alg">Only brackets ask for that order.</entry><entry e="rpn">The first − takes the 2 from the 7, and the second takes that from the 12. On paper, only
brackets ask for that order: $12 − (7 − 2)$.</entry>

```why
ask: Why is $12 − (7 − 2)$ more than $12 − 7 − 2$?
because: In $12 − 7 − 2$ both the 7 and the 2 are taken away. In $12 − (7 − 2)$ the 2 makes the 7 smaller, so less is taken away.
```

Dividing is read from left to right as well: $24 ÷ 6 ÷ 2$ is $4 ÷ 2$, which is 2.

```keys D03 entry=alg
24 ÷ 6 ÷ 2 ENTER
```

```keys D03 entry=rpn
24 ENTER 6 ÷ 2 ÷
```

The screen shows <disp v="D03">2.0000</disp>. With $6 ÷ 2$ first it would be $24 ÷ 3$, which is 8.

## A minus sign travels with its number

What about $15 − 9 + 6$? From left to right it is $6 + 6 = 12$.

```keys F01 entry=alg
15 − 9 + 6 ENTER
```

```keys F01 entry=rpn
15 ENTER 9 − 6 +
```

The screen shows <disp v="F01">12.0000</disp>. Adding the 9 and the 6 first would give $15 − 15 = 0$, which is wrong: only the 9 is taken away, not the 6.

You can still choose an order here, if you first turn the − into adding. Taking away 9 is the same as adding −9 (neg-01):

$15 + (−9) + 6$

Now it is all adding, so the numbers may move, and each keeps its sign: $15 + 6 + (−9)$. That is $21 − 9$, again 12.

```item OR1T4
prompt: Work out $23 − 8 + 7$.
twin: F01
topics: minus-travels
answer: type
calculator: no
slip: OR1T4A | the 8 and the 7 added first | Only the 8 is taken away. $23 + 7$ is a round number, and then take away the 8.
```

## Exercises

By hand first, then check.

1. Work out $57 + 68 + 43$.
2. Work out $4 × 19 × 25$.
3. Work out $40 − 15 − 5$.
4. Work out $18 − 11 + 2$.

## Answers

1. 57 and 43 make 100: $100 + 68 = 168$.

   ```keys E01 entry=alg
   57 + 68 + 43 ENTER
   ```

   ```keys E01 entry=rpn
   57 ENTER 68 + 43 +
   ```

   The screen shows <disp v="E01">168.0000</disp>.

2. 4 and 25 make 100: $100 × 19 = 1900$.

   ```keys E02 entry=alg
   4 × 19 × 25 ENTER
   ```

   ```keys E02 entry=rpn
   4 ENTER 19 × 25 ×
   ```

   The screen shows <disp v="E02">1,900.0000</disp>.

3. From left to right: $25 − 5 = 20$.

   ```keys E03 entry=alg
   40 − 15 − 5 ENTER
   ```

   ```keys E03 entry=rpn
   40 ENTER 15 − 5 −
   ```

   The screen shows <disp v="E03">20.0000</disp>.

4. Only the 11 is taken away. $18 + 2 = 20$, and $20 − 11 = 9$.

   ```keys E04 entry=alg
   18 − 11 + 2 ENTER
   ```

   ```keys E04 entry=rpn
   18 ENTER 11 − 2 +
   ```

   The screen shows <disp v="E04">9.0000</disp>.

## Mixed review

```item OR1M1
prompt: Work out $2 × 37 × 5$.
topics: any-order-times
answer: type
calculator: no
slip: OR1M1A | the last number added | $2 × 5$ is 10. The 37 is multiplied by it, not added to it.
```

```item OR1M2
prompt: Work out $−3 − (−10)$.
topics: subtract-negatives
answer: type
calculator: no
slip: OR1M2A | moved the wrong way | Taking away a negative is adding: $−3 + 10$.
```

```item OR1M3
prompt: Work out $48 ÷ 8 ÷ 2$.
topics: left-to-right
answer: type
calculator: no
slip: OR1M3A | the second pair first | Read from left to right: $48 ÷ 8$ first, then divide by 2.
```

```item OR1M4
prompt: Work out $20 − 2 × 6$.
topics: multiply-first
answer: type
calculator: no
slip: OR1M4A | took away first | Multiplying comes before taking away: $2 × 6$ first.
```
