---
id: mean-01
title: The mean
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation calc-ans column-addition multiply-first undoing fraction-to-decimal decimal-arithmetic use-a-rate
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Maren
voices: story plain
---

# The mean

<voice v="story">Maren's ledger says how many sacks of flour the bakery in Thornwick used on each of four days:</voice><voice v="plain">A bakery used these numbers of sacks of flour on four days:</voice>
3, 8, 6 and 9. No two days are alike. Is there one number that stands for all four? There is, and it is called the mean.
Many people just say the average.

## From before

```item MN1F1
prompt: Work out $20 + 12 ÷ 4$.
topics: multiply-first
answer: type
calculator: no
slip: MN1F1A | added first | Dividing comes before adding: $12 ÷ 4$ first, then add it to 20.
```

```item MN1F2
prompt: Solve $4x = 34$ by undoing.
topics: undoing
answer: type
calculator: no
slip: MN1F2A | took away 4 | $4x$ is 4 times $x$. Undo it by dividing by 4.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Equal shares

Suppose every day had used the same amount, and the four days together still used just as much. How much would each day use?
Put everything together, then share it equally:

- Together: $3 + 8 + 6 + 9 = 26$ sacks.
- Shared among 4 days: $26 ÷ 4 = 6.5$ sacks a day.

So the mean is 6.5. The rule: add all the numbers, then divide by how many there are.

```keys A01 entry=alg
3 + 8 + 6 + 9 ENTER
```

```keys A01 entry=rpn
3 ENTER 8 + 6 + 9 +
```

The screen shows <disp v="A01">26.0000</disp>. Now divide by the 4 days:

```keys A02 entry=alg after=A01
÷ 4 ENTER
```

```keys A02 entry=rpn after=A01
4 ÷
```

The screen shows <disp v="A02">6.5000</disp>. No day used exactly 6.5 sacks, and that is fine. The mean describes the four days
together, not any one of them.

```item MN1T1
prompt: Work out the mean of 5, 11, 2, 8 and 9.
twin: A02
topics: mean
answer: type
calculator: no
slip: MN1T1A | only the last number divided | Finish the sum first, then divide all of it by 5. A mean lies between the smallest number and the largest.
slip: MN1T1B | divided by 4 | Count the numbers: there are five.
```

The sum has to be finished before you divide. <entry e="alg">Typed as one line without ENTER in the middle, only the 9 is divided, because a line
divides before it adds:</entry><entry e="rpn">Press ENTER after the 9 and leave the last + until the end, and only the 9 is divided:</entry>

```keys A03 entry=alg
3 + 8 + 6 + 9 ÷ 4 ENTER
```

```keys A03 entry=rpn
3 ENTER 8 + 6 + 9 ENTER 4 ÷ +
```

The screen shows <disp v="A03">19.2500</disp>. You can see that it's wrong without working anything out. A mean lies between the
smallest number and the largest, here between 3 and 9.

```why
ask: Why can't the mean of these four days be more than 9?
because: 9 is the largest day. If every day had used more than 9 sacks, the total would be more than the four days really used.
```

## A day of 0

On the fifth day the bakery was closed and used no flour. What is the mean of the five days? The total is still 26, but
now it is shared among 5 days: $26 ÷ 5 = 5.2$.

```keys B01 entry=alg
3 + 8 + 6 + 9 + 0 ENTER ÷ 5 ENTER
```

```keys B01 entry=rpn
3 ENTER 8 + 6 + 9 + 0 + 5 ÷
```

The screen shows <disp v="B01">5.2000</disp>. Adding the 0 doesn't change the sum, but the day counts. A 0 is a number like the
others. Here the others are all more than 0, so it pulls the mean down.

## One big day

Before a feast, the last of the four days needs 29 sacks in place of 9. The mean of 3, 8, 6 and 29:

```keys C01 entry=alg
3 + 8 + 6 + 29 ENTER ÷ 4 ENTER
```

```keys C01 entry=rpn
3 ENTER 8 + 6 + 29 + 4 ÷
```

The screen shows <disp v="C01">11.5000</disp>. That is more than the bakery used on three of the four days. One number far from the
others pulls the mean toward it. So before you trust a mean, look at the numbers it came from.

## From the mean back to the total

The mean was the total divided by the number of days. Undo that, and the total is the mean times the number of days. Over
6 days the bakery used 6.5 sacks a day on average. How many sacks is that in all? 6.5 is 65 tenths, and $65 × 6 = 390$ tenths:
39 sacks.

```keys D01 entry=alg
6.5 × 6 ENTER
```

```keys D01 entry=rpn
6.5 ENTER 6 ×
```

The screen shows <disp v="D01">39.0000</disp>.

The total can also find a missing number. In another week the mean of 5 days was 7 sacks, and four of those days together
used 27. What did the other day use? All five used $5 × 7 = 35$, so the other day used $35 − 27 = 8$.

```keys D02 entry=alg
5 × 7 − 27 ENTER
```

```keys D02 entry=rpn
5 ENTER 7 × 27 −
```

The screen shows <disp v="D02">8.0000</disp>.

```why
ask: Why does $5 × 7$ give the total, when the days were not all 7?
because: The mean is the equal share. Five equal shares of 7 make the same 35 as the five real days.
```

## Exercises

By hand first, then check.

1. Find the mean of 12, 15, 9 and 20.
2. The rain on five days was 0, 4.5, 0, 3 and 5 millimetres. Find the mean.
3. The mean of four numbers is 8. Three of them are 5, 10 and 6. What is the fourth?

## Answers

1. $12 + 15 + 9 + 20 = 56$, and $56 ÷ 4 = 14$.

   ```keys E01 entry=alg
   12 + 15 + 9 + 20 ENTER ÷ 4 ENTER
   ```

   ```keys E01 entry=rpn
   12 ENTER 15 + 9 + 20 + 4 ÷
   ```

   The screen shows <disp v="E01">14.0000</disp>.

2. The total is 12.5, and there are five days, dry ones included. 12.5 is 125 tenths, and $125 ÷ 5 = 25$ tenths:
   2.5 millimetres.

   ```keys E02 entry=alg
   0 + 4.5 + 0 + 3 + 5 ENTER ÷ 5 ENTER
   ```

   ```keys E02 entry=rpn
   0 ENTER 4.5 + 0 + 3 + 5 + 5 ÷
   ```

   The screen shows <disp v="E02">2.5000</disp>.

3. All four add to $4 × 8 = 32$. The three known ones add to $5 + 10 + 6 = 21$, so the fourth is $32 − 21 = 11$.

   ```keys E03 entry=alg
   4 × 8 − 21 ENTER
   ```

   ```keys E03 entry=rpn
   4 ENTER 8 × 21 −
   ```

   The screen shows <disp v="E03">11.0000</disp>.

## Mixed review

```item MN1M1
prompt: The mean of 5 numbers is 6.4. What do they add up to?
operands: 5, 6.4
topics: mean-total
answer: type
calculator: no
slip: MN1M1A | divided again | The mean is already the total divided by 5. Multiply by 5 to undo that.
```

```item MN1M2
prompt: 6 kilograms of pears cost 9 coins. How many coins is that per kilogram?
operands: 6, 9
topics: unit-rate
answer: type
calculator: no
slip: MN1M2A | took away instead of dividing | Share the 9 coins among the 6 kilograms: $9 ÷ 6$.
```

```item MN1M3
prompt: Work out the mean of 10, 0 and 2.
topics: mean-zero
answer: type
calculator: no
slip: MN1M3A | the 0 left out | The 0 is one of the three numbers: divide the sum by 3.
```

```item MN1M4
prompt: Round −3.45 to one decimal place, the way the calculator does.
topics: round-negative
answer: type
calculator: no
working: none
slip: MN1M4A | rounded toward zero | The size, 3.45, is halfway between 3.4 and 3.5, so it rounds up. Then put the minus sign back.
```

## Checkpoint

Questions on the whole unit.

```item CPP6A
prompt: Write 0.24 as a fraction in simplest form. What is its bottom number?
topics: decimal-to-fraction
answer: type
calculator: no
slip: CPP6A1 | not simplified | 0.24 is $\frac{24}{100}$, and 24 and 100 share a 4: divide both by it.
slip: CPP6A2 | halved once only | $\frac{12}{50}$ still shares a 2: divide both by 2 again.
```

```item CPP6B
prompt: Round 3.0849 to two decimal places.
topics: round-once
answer: type
calculator: no
working: none
slip: CPP6B1 | rounded twice | Look only at the digit after the 8, a 4: it rounds down. Going through 3.085 rounds up a number that is below halfway.
slip: CPP6B2 | rounded to one place | That is one decimal place. Two places keep the 8 as well.
```

```item CPP6C
prompt: 20 kilograms of flour cost 32 coins. How many coins is that per kilogram?
operands: 20, 32
topics: unit-rate
answer: type
calculator: no
slip: CPP6C1 | kilograms per coin | That is how many kilograms one coin buys. Coins per kilogram is the coins divided by the kilograms: $32 ÷ 20$.
```

```item CPP6D
prompt: A baker used 7, 0, 12 and 5 sacks on four days. Work out the mean.
operands: 7, 0, 12, 5
topics: mean mean-zero
answer: type
calculator: no
slip: CPP6D1 | the 0 left out | The day with 0 is one of the four days: divide the sum by 4.
slip: CPP6D2 | only the last number divided | Finish the sum first, then divide all of it by 4.
```
