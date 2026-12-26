---
id: dec-01
title: Decimals and fractions
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation calc-frac-display place-value column-addition column-subtraction long-division fraction-is-division equivalent-fractions simplest-form over-a-whole
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Hesk
voices: story plain
---

# Decimals and fractions

<voice v="story">Thornwick's mill has a new scale, and Hesk weighs two bags of flour on it.</voice><voice v="plain">Two bags of flour are weighed on a scale.</voice>
The first shows 2.35 kilograms and the second shows 2.4. Which bag is heavier? 35 is more than 4, and yet the second
bag is the heavier one. This lesson shows why, and how a decimal and a fraction can be two names for one number.

## From before

```item DC1F1
prompt: In 5280, what is the 2 worth?
topics: place-value
answer: type
calculator: no
slip: DC1F1A | the digit, not what it is worth | The 2 sits in the hundreds place, so it counts hundreds.
```

```item DC1F2
prompt: Put $\frac{14}{20}$ in simplest form. What is its bottom number?
topics: simplest-form
answer: type
calculator: no
slip: DC1F2A | the top, not the bottom | 7 is the top. The question asks for the bottom.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Tenths and hundredths

In a whole number, each place is worth ten times the place to its right: ones, tens, hundreds (whole-01). The same
pattern goes on to the right of the ones, and there each place is worth a tenth of the one before it. The decimal point
marks where the ones end. After it come the tenths, then the hundredths, then the thousandths.

So 2.35 is 2 ones, 3 tenths and 5 hundredths. One tenth is 10 hundredths, so 3 tenths are 30 hundredths, and the other 5
make it 35 hundredths: 2.35 is $2 \frac{35}{100}$.

A 0 can hold a place open. In 0.05 there are no tenths, only 5 hundredths. That is much less than a half, which is 5
tenths: 0.5.

## Which is more?

To compare two positive decimals, line up their points and go place by place, from the left. 2.35 and 2.4 have the same ones. Next come the tenths: 3 against 4.
So 2.4 is more, whatever comes after.

Here is another way to see it. 4 tenths are 40 hundredths, so 2.4 is also 2.40: a 0 at the end of a decimal doesn't
change it. Now both are in hundredths, and 40 of them is more than 35. How much more? 40 hundredths take
away 35 hundredths are 5 hundredths: $2.40 − 2.35 = 0.05$. The check:

```keys A01 entry=alg
2.4 − 2.35 ENTER
```

```keys A01 entry=rpn
2.4 ENTER 2.35 −
```

The screen shows <disp v="A01">0.0500</disp>: 5 hundredths of a kilogram. The last two 0s are there because FIX 4 always
shows four places.

```why
ask: Why is 2.4 more than 2.35, when 35 is more than 4?
because: The 4 counts tenths and the 35 counts hundredths. 4 tenths are 40 hundredths, and 40 is more than 35.
```

```item DC1T1
prompt: Which is more, 3.7 or 3.65? Type it.
twin: A01
topics: decimal-compare
answer: type
calculator: no
working: none
slip: DC1T1A | the longer decimal taken as the larger | Compare the tenths first: 7 tenths against 6. Written with two places, 3.7 is 3.70.
```

## Adding, and multiplying by a whole number

Adding goes column by column with the points lined up, tenths under tenths, and so does taking away. The two bags together weigh
$2.35 + 2.40 = 4.75$ kilograms:

```keys B01 entry=alg
2.35 + 2.4 ENTER
```

```keys B01 entry=rpn
2.35 ENTER 2.4 +
```

The screen shows <disp v="B01">4.7500</disp>.

To multiply a decimal by a whole number, count its smallest pieces. 2.4 is 24 tenths. Six bags of 2.4 kilograms are
$24 × 6 = 144$ tenths, and 144 tenths are 14 ones and 4 tenths: 14.4 kilograms.

```keys B02 entry=alg
2.4 × 6 ENTER
```

```keys B02 entry=rpn
2.4 ENTER 6 ×
```

The screen shows <disp v="B02">14.4000</disp>.

## From a decimal to a fraction

2.35 is $2 \frac{35}{100}$, as you saw. 5 divides both 35 and 100, so in simplest form that is $2 \frac{7}{20}$. To check, type 2.35 and
turn on fraction display with BLUE →FRAC:

```keys C01
2.35 ENTER BLUE →FRAC
```

The screen shows <disp v="C01">2 7/20</disp>: the same number by its other name.

```why
ask: Why is the bottom 20, when 2.35 is counted in hundredths?
because: Fraction display shows simplest form. 35 and 100 are both divided by 5, which leaves 7 over 20.
```

Press BLUE →FRAC again to turn fraction display off:

```keys C02 after=C01
BLUE →FRAC
```

The screen shows <disp v="C02">2.3500</disp>.

## From a fraction to a decimal

An old bag at the mill is marked $2 \frac{3}{8}$ kilograms. Is it heavier than the 2.35 bag? To compare them, write $\frac{3}{8}$ as a
decimal. A fraction is a division (frac-01), so divide 3 by 8, and carry on past the point:

- 8 doesn't go into 3 ones, so write 0 and the point. Trade the 3 ones for 30 tenths.
- 8 goes into 30 three times, which uses 24. Write 3 tenths. 6 tenths are left: trade them for 60 hundredths.
- 8 goes into 60 seven times, which uses 56. Write 7 hundredths. 4 hundredths are left: trade them for 40 thousandths.
- 8 goes into 40 exactly five times. Write 5 thousandths. Nothing is left.

So $\frac{3}{8} = 0.375$. The check:

```keys D01 entry=alg
3 ÷ 8 ENTER
```

```keys D01 entry=rpn
3 ENTER 8 ÷
```

The screen shows <disp v="D01">0.3750</disp>. The old bag weighs 2.375 kilograms. Its tenths are the same as in 2.35, and
its hundredths are 7 against 5, so the old bag is heavier.

```item DC1T2
prompt: Write $\frac{5}{8}$ as a decimal, by dividing past the point.
twin: D01
topics: fraction-to-decimal
answer: type
calculator: no
slip: DC1T2A | the bottom divided by the top | A fraction is its top divided by its bottom: $5 ÷ 8$. The answer is less than 1, since 5 is less than 8.
slip: DC1T2B | the digits written after a point | The 5 and the 8 are not tenths and hundredths. Divide: 8 goes into 50 tenths six times.
```

## Exercises

By hand first, then check.

1. Write 0.45 as a fraction in simplest form.
2. Write $\frac{13}{20}$ as a decimal.
3. Put these in order, the smallest first: 0.6, 0.56, 0.506.
4. One bag of oats weighs 1.7 kilograms. What do 5 of them weigh?

## Answers

1. 0.45 is 45 hundredths. 5 divides both 45 and 100: $\frac{45}{100} = \frac{9}{20}$.

   ```keys E01
   0.45 ENTER BLUE →FRAC
   ```

   The screen shows <disp v="E01">0 9/20</disp>. Turn fraction display off again:

   ```keys E01B after=E01
   BLUE →FRAC
   ```

   The screen shows <disp v="E01B">0.4500</disp>.

2. 20 goes into 130 tenths six times, which uses 120. That leaves 10 tenths, which are 100 hundredths, and 20 goes into those
   five times: 0.65. (Or give it a bottom of 100: $\frac{13}{20} = \frac{65}{100}$.)

   ```keys E02 entry=alg
   13 ÷ 20 ENTER
   ```

   ```keys E02 entry=rpn
   13 ENTER 20 ÷
   ```

   The screen shows <disp v="E02">0.6500</disp>.

3. The tenths are 6, 5 and 5, so 0.6 is the largest. The other two have hundredths of 6 and 0, so 0.506 is the smallest: 0.506,
   0.56, 0.6. To check the close pair, take one from the other:

   ```keys E03 entry=alg
   0.56 − 0.506 ENTER
   ```

   ```keys E03 entry=rpn
   0.56 ENTER 0.506 −
   ```

   The screen shows <disp v="E03">0.0540</disp>, which is more than 0, so 0.56 is more than 0.506.

4. 1.7 is 17 tenths, and $17 × 5 = 85$ tenths: 8.5 kilograms.

   ```keys E04 entry=alg
   1.7 × 5 ENTER
   ```

   ```keys E04 entry=rpn
   1.7 ENTER 5 ×
   ```

   The screen shows <disp v="E04">8.5000</disp>.

## Mixed review

```item DC1M1
prompt: Write $\frac{3}{20}$ as a decimal.
topics: fraction-to-decimal
answer: type
calculator: no
slip: DC1M1A | the top read as tenths | $\frac{3}{20}$ is 3 twentieths, not 3 tenths. With a bottom of 100 it is $\frac{15}{100}$.
```

```item DC1M2
prompt: Work out $43 × 7$.
topics: partial-products
answer: type
calculator: no
slip: DC1M2A | the 4 taken as 4, not 40 | The 4 sits in the tens place: $40 × 7$, and then $3 × 7$.
```

```item DC1M3
prompt: Work out $1.25 + 0.7$.
topics: decimal-arithmetic
answer: type
calculator: no
slip: DC1M3A | the points not lined up | The 7 is 7 tenths, so it goes under the 2, not under the 5: 0.7 is 0.70.
```

```item DC1M4
prompt: What is the least common multiple of 6 and 10?
topics: lcm
answer: type
calculator: no
slip: DC1M4A | multiplied them | $6 × 10$ is a common multiple, but not the least: $6 = 2 × 3$ and $10 = 2 × 5$ need only $2 × 3 × 5$.
```
