---
id: pct-01
title: Percent
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation calc-frac-display fraction-is-division simplest-form decimal-places fraction-to-decimal decimal-to-fraction decimal-arithmetic unit-rate multiply-decimals
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 2
display: FIX 2
cast: Maren, Tobin
voices: story plain
---

# Percent

<voice v="story">At the market in Thornwick, Maren sells bread for 240 coins, and pays the town 15 percent of it for the stall.</voice><voice v="plain">A stall at a market takes 240 coins, and pays the town 15 percent of it.</voice>
How many coins is that? Percent means "per hundred". So 15 percent, written 15%, is 15 out of every 100.

## From before

```item PC1F1
prompt: Write 0.08 as a fraction in simplest form. What is its bottom number?
topics: decimal-to-fraction
answer: type
calculator: no
slip: PC1F1A | not simplified | 0.08 is $\frac{8}{100}$, and 8 and 100 share a 4: divide both by it.
slip: PC1F1B | halved once only | $\frac{4}{50}$ still shares a 2: divide both by 2 again.
```

```item PC1F2
prompt: Work out $0.3 × 40$.
topics: decimal-arithmetic
answer: type
calculator: no
slip: PC1F2A | the point left out | 0.3 is 3 tenths, so the answer is 120 tenths.
```

## Before you start

The numbers are coins, so this lesson uses FIX 2.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 2
```

## Three names for one number

35% is 35 per hundred: $\frac{35}{100}$. As a decimal that is 35 hundredths, 0.35. As a fraction in simplest form it is $\frac{7}{20}$,
since 5 divides both 35 and 100. To check, divide with fraction display on:

```keys A01 entry=alg
BLUE →FRAC 35 ÷ 100 ENTER
```

```keys A01 entry=rpn
BLUE →FRAC 35 ENTER 100 ÷
```

The screen shows <disp v="A01">0 7/20</disp>. Turn fraction display off again:

```keys A02 after=A01
BLUE →FRAC
```

The screen shows <disp v="A02">0.35</disp>.

Percents count hundredths, so take care with the small ones. 8% is 8 hundredths: 0.08. It is not 0.8, which is 80 hundredths: 80%.
Going back works the same way: 0.6 is 60 hundredths, so it is 60%. And 0.125 is 12 hundredths and 5 thousandths. 5 thousandths are half a hundredth, so it is 12.5%.

All of something is 100%, which is $\frac{100}{100} = 1$. Half of it is 50%, and a quarter is 25%.

```item PC1T1
prompt: Write 45% as a decimal.
twin: A01
topics: percent-hundredths
answer: type
calculator: no
slip: PC1T1A | the percent sign dropped | 45% is 45 per hundred, less than a half. Divide by 100.
slip: PC1T1B | divided by 1000 | 45 hundredths are 4 tenths and 5 hundredths.
```

## A percent of a number

Now the stall: 15% of 240. "Of" says to multiply, as it does with a fraction. 15% is 0.15, so work out $0.15 × 240$. There are
$15 × 240 = 3600$ hundredths, which is 36 coins.

In your head you can go through 10%, which is a tenth. A tenth of 240 is 24. And 5% is half of that, 12. Together they
make 15%: $24 + 12 = 36$.

```keys B01 entry=alg
0.15 × 240 ENTER
```

```keys B01 entry=rpn
0.15 ENTER 240 ×
```

The screen shows <disp v="B01">36.00</disp>.

```why
ask: Why does 15% of 240 come out as more than 15 coins?
because: 15% is not 15 coins. It is 15 coins for every hundred, and 240 is more than two hundreds.
```

```item PC1T2
prompt: Work out 35% of 120.
twin: B01
operands: 35, 120
topics: percent-of
answer: type
calculator: no
slip: PC1T2A | not divided by 100 | 35% is 0.35, not 35. A percent below 100 gives less than the whole.
slip: PC1T2B | the percent read as coins | 35% is 35 for every 100, and there are more than 100 here.
```

For a percent below 10, put a 0 in the tenths place. 8% of 225 is $0.08 × 225$: 1800 hundredths, 18.

```keys B02 entry=alg
0.08 × 225 ENTER
```

```keys B02 entry=rpn
0.08 ENTER 225 ×
```

The screen shows <disp v="B02">18.00</disp>. With 0.8 you would get ten times as much, 180, which is most of the 225.

## What percent is it?

18 of 24 loaves are sold. What percent is that? Write the part over the whole and divide:
$\frac{18}{24} = 0.75$. That is 75 hundredths, 75%. On the calculator, multiply by 100 to read the percent directly:

```keys C01 entry=alg
18 ÷ 24 × 100 ENTER
```

```keys C01 entry=rpn
18 ENTER 24 ÷ 100 ×
```

The screen shows <disp v="C01">75.00</disp>.

The number that comes after "of" is the whole, the one you compare with. It goes at the bottom.

## More than 100%

A percent can be more than 100. <voice v="story">Tobin planned to carry 40 baskets, and carried 50.</voice><voice v="plain">A cart was planned to carry 40 baskets, and carried 50.</voice>
What percent of the plan is that? You compare with the plan, so the 40 goes at the bottom, even though it is the smaller number:

```keys D01 entry=alg
50 ÷ 40 × 100 ENTER
```

```keys D01 entry=rpn
50 ENTER 40 ÷ 100 ×
```

The screen shows <disp v="D01">125.00</disp>. The plan was 100%, and 50 baskets are the whole plan and a quarter of it more: 125%.

It works the other way too. 125% is 125 hundredths, 1.25, and 125% of 40 is $1.25 × 40 = 50$. More than 100% of a positive number
is always more than the number itself.

```item PC1T3
prompt: The plan was 20 loaves, and 32 were baked. What percent of the plan is that?
twin: D01
operands: 20, 32
topics: percent-over-100
answer: type
calculator: no
slip: PC1T3A | the smaller number put on top | A percent can be more than 100. Compare with the plan: 20 goes at the bottom.
slip: PC1T3B | only the extra loaves counted | That is how much more than the plan. The question asks for all 32 loaves.
```

## Exercises

By hand first, then check.

1. Write 55% as a fraction in simplest form.
2. Work out 30% of 70.
3. 9 of 40 eggs are broken. What percent is that?
4. Work out 120% of 45.

## Answers

1. $\frac{55}{100}$, and 5 divides both: $\frac{11}{20}$.

   ```keys E01 entry=alg
   BLUE →FRAC 55 ÷ 100 ENTER
   ```

   ```keys E01 entry=rpn
   BLUE →FRAC 55 ENTER 100 ÷
   ```

   The screen shows <disp v="E01">0 11/20</disp>. Turn fraction display off again:

   ```keys E01B after=E01
   BLUE →FRAC
   ```

   The screen shows <disp v="E01B">0.55</disp>.

2. 10% is 7, so 30% is three times that: 21.

   ```keys E02 entry=alg
   0.3 × 70 ENTER
   ```

   ```keys E02 entry=rpn
   0.3 ENTER 70 ×
   ```

   The screen shows <disp v="E02">21.00</disp>.

3. $\frac{9}{40}$ is 0.225, which is 22.5 hundredths: 22.5%.

   ```keys E03 entry=alg
   9 ÷ 40 × 100 ENTER
   ```

   ```keys E03 entry=rpn
   9 ENTER 40 ÷ 100 ×
   ```

   The screen shows <disp v="E03">22.50</disp>.

4. 100% is 45, and 20% is two tenths of it, 9. Together that is 54, more than 45, as it should be.

   ```keys E04 entry=alg
   1.2 × 45 ENTER
   ```

   ```keys E04 entry=rpn
   1.2 ENTER 45 ×
   ```

   The screen shows <disp v="E04">54.00</disp>.

## Mixed review

```item PC1M1
prompt: Write 3% as a decimal.
topics: percent-hundredths
answer: type
calculator: no
slip: PC1M1A | read as tenths | 3% is 3 hundredths, not 3 tenths.
```

```item PC1M2
prompt: Work out $4.8 ÷ 0.6$.
topics: divide-decimals
answer: type
calculator: no
slip: PC1M2A | only the 0.6 multiplied by 10 | Multiply both numbers by 10: $48 ÷ 6$.
```

```item PC1M3
prompt: What percent of 56 is 14?
operands: 14, 56
topics: what-percent
answer: type
calculator: no
slip: PC1M3A | the whole divided by the part | The number after "of" is the whole, and it goes at the bottom: $\frac{14}{56}$.
```

```item PC1M4
prompt: 4 metres of cloth cost 14 coins. How many coins is that per metre?
operands: 4, 14
topics: unit-rate
answer: type
calculator: no
slip: PC1M4A | took away instead of dividing | Share the 14 coins among the 4 metres: $14 ÷ 4$.
```
