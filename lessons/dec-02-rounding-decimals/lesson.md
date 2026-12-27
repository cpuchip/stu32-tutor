---
id: dec-02
title: Rounding decimals
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation calc-ans calc-frac-display calc-frac-arrows estimating negative-number decimal-places decimal-compare fraction-to-decimal decimal-to-fraction decimal-arithmetic
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Maren
voices: story plain
---

# Rounding decimals

<voice v="story">In Thornwick's bakery, Maren shares 1 kilogram of sugar equally among 3 jars and writes the weight on each label.</voice><voice v="plain">1 kilogram of sugar is shared equally among 3 jars, and the weight goes on each label.</voice>
The decimal for $\frac{1}{3}$ never ends, and a label is small. So the weight has to be rounded. This lesson rounds by hand, then
on the calculator, and shows what the calculator keeps when it rounds.

## From before

```item DC2F1
prompt: Round 7268 to the nearest hundred.
topics: estimating
answer: type
calculator: no
slip: DC2F1A | the digits cut off | The tens digit is 6, and 5 or more rounds up.
```

```item DC2F2
prompt: Which is less, 0.3 or 0.29? Type it.
topics: decimal-compare
answer: type
calculator: no
working: none
slip: DC2F2A | the shorter decimal taken as the smaller | Compare the tenths first: 3 tenths against 2.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## A decimal that never ends

Divide 1 by 3 past the point, as in dec-01. Trade the 1 for 10 tenths: 3 goes into 10 three times, which uses 9, and 1 tenth is
left. Trade it for 10 hundredths: three times again, and 1 left again. Every step is the same as the one before, so the
3s never stop: $\frac{1}{3}$ is 0.333..., where the dots mean that the 3s go on without end.

A label with two decimal places can hold 0.33. That is not $\frac{1}{3}$, but it is the nearest number of hundredths to it.

## Rounding to a place

To round a decimal, first choose the last place you want to keep. Then look at the next digit, and only that one: 5 or
more rounds up, less than 5 rounds down. It is the rule you know from rounding to the nearest hundred.

- $\frac{1}{3}$ is 0.333..., and to two places the next digit is a 3, so it rounds down: 0.33.
- $\frac{2}{3}$ is twice as much, 0.666..., and to two places the next digit is a 6, so it rounds up: 0.67.

FIX rounds the same way. FIX 4 has shown four decimal places so far. For two places, press gold, then DISP (above the 2
key), then the soft key FIX, then 2:

```keys A01 entry=alg
GOLD DISP FIX 2 1 ÷ 3 ENTER
```

```keys A01 entry=rpn
GOLD DISP FIX 2 1 ENTER 3 ÷
```

The screen shows <disp v="A01" e="alg">0.33</disp><disp v="A01" e="rpn">≈0.33</disp>. FIX 2 stays on until you change it. Now two thirds:

```keys A02 entry=alg after=A01
2 ÷ 3 ENTER
```

```keys A02 entry=rpn after=A01
2 ENTER 3 ÷
```

The screen shows <disp v="A02" e="alg">0.67</disp><disp v="A02" e="rpn">≈0.67</disp>.

0.125 lies exactly halfway between 0.12 and 0.13. The third digit after the point is a 5, so the rule says up, and the calculator agrees:

```keys A03 after=A02
0.125 ENTER
```

The screen shows <disp v="A03" e="alg">0.13</disp><disp v="A03" e="rpn">≈0.13</disp>.

Rounding up can carry, as adding does. In 3.996 the third digit after the point is a 6, so the hundredths go up from 99 to 100, which is
one more whole:

```keys A04 after=A03
3.996 ENTER
```

The screen shows <disp v="A04" e="alg">4.00</disp><disp v="A04" e="rpn">≈4.00</disp>. Keep the two 0s when you write it down: they say that it was rounded to
hundredths.

## Round once

Round 1.449 to one decimal place. The next digit after the 4 tenths is a 4, so it rounds down: 1.4. It is tempting to go in two
steps, first to 1.45 and then to 1.5. But 1.449 is less than 1.45, the halfway point, so it is nearer to 1.4. Round
once, from the number you started with. For one place, choose FIX 1:

```keys B01 after=A04
GOLD DISP FIX 1 1.449 ENTER
```

The screen shows <disp v="B01" e="alg">1.4</disp><disp v="B01" e="rpn">≈1.4</disp>.

```why
ask: Why does rounding 1.449 in two steps give a wrong answer?
because: The first step moves it up to 1.45, the halfway point. The second step then rounds up a number that is really below halfway.
```

```item DC2T1
prompt: Round 6.348 to one decimal place.
twin: B01
topics: round-once
answer: type
calculator: no
working: none
slip: DC2T1A | rounded twice | Look only at the digit after the 3, a 4. Going through 6.35 rounds a number up that is below halfway.
slip: DC2T1B | rounded to two places | That is two decimal places. For one place, keep the 3 and look at the 4.
```

## Rounding a negative

Round −2.5 to a whole number. It is halfway between −3 and −2, so a rule has to choose. The calculator rounds the size, the
number without its sign, and then puts the minus sign back: 2.5 rounds up to 3, so −2.5 rounds to −3. Be careful with the
word "up" here: −3 is the smaller number, further left on the number line. The size went up, and the number went down.
For no decimal places, choose FIX 0:

```keys C01 after=B01
GOLD DISP FIX 0 2.5 +/− ENTER
```

The screen shows <disp v="C01" e="alg">-3</disp><disp v="C01" e="rpn">≈-3</disp>.

## What the calculator keeps

FIX changes only what you see. Underneath, the calculator keeps the number itself, with
all its digits. Go back to FIX 2 and type 0.125 again:

```keys D01 after=C01
GOLD DISP FIX 2 0.125 ENTER
```

The screen shows <disp v="D01" e="alg">0.13</disp><disp v="D01" e="rpn">≈0.13</disp>. Now multiply by 8:

```keys D02 entry=alg after=D01
× 8 ENTER
```

```keys D02 entry=rpn after=D01
8 ×
```

The screen shows <disp v="D02">1.00</disp>, because $0.125 × 8$ is exactly 1. The number on the screen would have given
something else:

```keys D03 entry=alg after=D02
0.13 × 8 ENTER
```

```keys D03 entry=rpn after=D02
0.13 ENTER 8 ×
```

The screen shows <disp v="D03">1.04</disp>. So work with the number the calculator kept, and round only at the end.

```why
ask: Why is the second answer too big?
because: 0.13 is a little more than the 0.125 that was kept, and multiplying by 8 makes that little eight times as large.
```

A decimal that never ends can't be kept complete. The calculator keeps 34 digits of it, so its $\frac{1}{3}$ is a row of 34
threes. Multiply that by 3:

```keys D04 entry=alg after=D03
1 ÷ 3 ENTER × 3 ENTER
```

```keys D04 entry=rpn after=D03
1 ENTER 3 ÷ 3 ×
```

The screen shows <disp v="D04" e="alg">1.00</disp><disp v="D04" e="rpn">≈1.00</disp>. The calculator doesn't know that it had a third. Three times a row of 34 threes is a row of
34 nines, a tiny bit less than 1, and FIX 2 rounds that to 1.00. With the 0.33 from the label, the gap is big enough to see:

```keys D05 entry=alg after=D04
0.33 × 3 ENTER
```

```keys D05 entry=rpn after=D04
0.33 ENTER 3 ×
```

The screen shows <disp v="D05">0.99</disp>.

Fraction display tells the two apart. First $1 ÷ 3$:

```keys D06 entry=alg after=D05
1 ÷ 3 ENTER BLUE →FRAC
```

```keys D06 entry=rpn after=D05
1 ENTER 3 ÷ BLUE →FRAC
```

The screen shows <disp v="D06" e="alg">0 1/3</disp><disp v="D06" e="rpn">≈0 1/3</disp>, with a small <disp v="D06" kind="status">▼</disp> at the top: the number kept is a tiny bit less than $\frac{1}{3}$ (start-01).
Now type 0.33:

```keys D07 after=D06
0.33 ENTER
```

The screen shows <disp v="D07">0 33/100</disp>, with no arrow. 0.33 is exactly 33 hundredths, which is a different number
from $\frac{1}{3}$.

Choosing a FIX turns fraction display off. Go back to FIX 4, as you started:

```keys D08 after=D07
GOLD DISP FIX 4
```

The screen shows <disp v="D08">0.3300</disp>.

## Exercises

By hand first, then check with the FIX you need.

1. Write $\frac{5}{6}$ as a decimal, to two places.
2. Round 2.0951 to two places, and then, from the start again, to one place.
3. Round −0.75 to one place.
4. 2 kilograms of flour are shared equally among 3 bowls. What does each get, to two places? Multiply that rounded weight
   by 3. Why isn't it 2?

## Answers

1. $5 ÷ 6$ is 0.8333..., and the third digit after the point is a 3: 0.83.

   ```keys E01 entry=alg
   GOLD DISP FIX 2 5 ÷ 6 ENTER
   ```

   ```keys E01 entry=rpn
   GOLD DISP FIX 2 5 ENTER 6 ÷
   ```

   The screen shows <disp v="E01" e="alg">0.83</disp><disp v="E01" e="rpn">≈0.83</disp>.

2. To two places, the next digit is a 5, so the 9 hundredths go up to 10, and one tenth is carried: 2.10. With FIX 2 still on:

   ```keys E02 after=E01
   2.0951 ENTER
   ```

   The screen shows <disp v="E02" e="alg">2.10</disp><disp v="E02" e="rpn">≈2.10</disp>. To one place, the next digit is the 9, so 2.1:

   ```keys E02B after=E02
   GOLD DISP FIX 1
   ```

   The screen shows <disp v="E02B" e="alg">2.1</disp><disp v="E02B" e="rpn">≈2.1</disp>.

3. The size, 0.75, rounds up to 0.8, so the answer is −0.8. With FIX 1 still on:

   ```keys E03 after=E02B
   0.75 +/− ENTER
   ```

   The screen shows <disp v="E03" e="alg">-0.8</disp><disp v="E03" e="rpn">≈-0.8</disp>.

4. $2 ÷ 3$ is 0.666..., so each bowl gets 0.67 kilograms, to two places. Three times 0.67 is 2.01:

   ```keys E04 entry=alg after=E03
   GOLD DISP FIX 2 0.67 × 3 ENTER
   ```

   ```keys E04 entry=rpn after=E03
   GOLD DISP FIX 2 0.67 ENTER 3 ×
   ```

   The screen shows <disp v="E04">2.01</disp>. The rounded weight is a little more than each bowl really holds,
   and three of them together show it. Go back to FIX 4:

   ```keys E05 after=E04
   GOLD DISP FIX 4
   ```

   The screen shows <disp v="E05">2.0100</disp>.

## Mixed review

```item DC2M1
prompt: Round 7.962 to one decimal place.
topics: round-decimal
answer: type
calculator: no
working: none
slip: DC2M1A | the digits cut off | The next digit is a 6, so the 9 tenths go up to 10 tenths, which is one more whole.
```

```item DC2M2
prompt: Work out $\frac{1}{2} + \frac{1}{5}$, as a decimal.
topics: common-bottom
answer: type
calculator: no
slip: DC2M2A | multiplied instead of adding | Give them a common bottom of 10: $\frac{5}{10} + \frac{2}{10}$.
```

```item DC2M3
prompt: Round −6.5 to a whole number, the way the calculator does.
topics: round-negative
answer: type
calculator: no
working: none
slip: DC2M3A | rounded toward zero | 6.5 is halfway, so the size rounds up. Then put the minus sign back.
```

```item DC2M4
prompt: Write 0.36 as a fraction in simplest form. What is its top?
topics: decimal-to-fraction
answer: type
calculator: no
slip: DC2M4A | halved once only | $\frac{18}{50}$ still shares a 2: divide both by 2 again.
```
