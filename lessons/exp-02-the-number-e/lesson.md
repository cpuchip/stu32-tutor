---
id: exp-02
title: The number e
requires: setup shift-keys rpn-arithmetic enter-copies stack-lift display-rounds power reciprocal growth
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael)
setup: BLUE MODE {mode} GOLD DISP FIX 4
display: FIX 4
---

# The number e

exp-01 grew an amount by a factor once a year. Growth can also be added more often: interest of 6%
a year (a percent, as in num-04) paid as 0.5% every month, or as a tiny share every day. The more often, the more the amount
grows, but by less and less: the total gets closer and closer to a value it never passes, called
its limit. That limit is a new number, $e$, about 2.7183. The eˣ key raises $e$ to
a power.

## From before

```item EX2F1
prompt: 1000 grows by a factor of 1.06 each year. How much after 2 years?
topics: growth
answer: type
calculator: no
slip: EX2F1A | multiplied by the number of years | Each year multiplies by 1.06 again: $1000 × 1.06 × 1.06$.
```

```item EX2F2
prompt: What is 6% of 250?
topics: percent
answer: type
calculator: no
slip: EX2F2A | forgot the hundredth | 6% means 6 hundredths: $0.06 × 250$.
```

## Before you start

Every example starts fresh.

```keys setup
BLUE MODE {mode} GOLD DISP FIX 4
```

## Compounding more often

Paying interest on interest already paid is called compounding. 1000 at 6% a year, paid once at
the end of the year:

```keys C01
1000 ENTER 1.06 ×
```

X shows <disp v="C01">1,060.0000</disp>. Paid monthly instead, each month adds $6\% ÷ 12 = 0.5\%$ of
what is there, twelve times: the year's factor is $(1 + 0.06 ÷ 12)^{12}$. On the stack: 1000, then 0.06
divided by 12, plus 1, to the power 12. The 1000 waits in Z most of the way; yˣ drops it to Y, and
the last × multiplies by it:

```keys C02
1000 ENTER 0.06 ENTER 12 ÷ 1 + 12 yˣ ×
```

X shows <disp v="C02" m="33s,35s">1,061.6778</disp><disp v="C02" m="STU">≈1,061.6778</disp>: more than 1060, because each month's interest earns
interest in the months after it. Daily, 365 times:

```keys C03
1000 ENTER 0.06 ENTER 365 ÷ 1 + 365 yˣ ×
```

X shows <disp v="C03" m="33s,35s">1,061.8313</disp><disp v="C03" m="STU">≈1,061.8313</disp>. About thirty times as many payments added only 0.15.
Paying ever more often keeps adding, but less each time, towards a limit.

Now 2000 at 4% a year, paid quarterly: four times a year, each time a quarter of the 4%.

```keys C02T twin=C02
2000 ENTER 0.04 ENTER 4 ÷ 1 + 4 yˣ ×
```

X holds 2,081.2080.

## The number e

Take the simplest case: an amount of 1, and growth of 100% shared out $n$ times, so each share adds
$\frac{1}{n}$ and the factor for the whole is

```math shared-growth name="the factor for growth of 100% shared out n times"
(1 + \frac{1}{n})^{n}
```

Here the keys put the 1 first and then add $\frac{1}{n}$ to it; adding in either order gives the same. For
$n = 12$, with 1/x (the fifth key of the top row) for one twelfth:

```keys L01
1 ENTER 12 1/x + 12 yˣ
```

X shows <disp v="L01" m="33s,35s">2.6130</disp><disp v="L01" m="STU">≈2.6130</disp>. For $n = 365$:

```keys L02
1 ENTER 365 1/x + 365 yˣ
```

X shows <disp v="L02" m="33s,35s">2.7146</disp><disp v="L02" m="STU">≈2.7146</disp>. For a million:

```keys L03
1 ENTER 1000000 1/x + 1000000 yˣ
```

X shows <disp v="L03" m="33s,35s">2.7183</disp><disp v="L03" m="STU">≈2.7183</disp>. The limit as $n$ grows without end is the number called $e$. eˣ,
the second key of the top row, raises $e$ to the power in X; $e$ itself is $e$ to the power 1:

```keys L04
1 eˣ
```

X shows <disp v="L04" m="33s,35s">2.7183</disp><disp v="L04" m="STU">≈2.7183</disp>. A million shares agree with $e$ in every place FIX 4 shows; the
calculator keeps 34 digits (ALL, from rpn-03, shows more of them), and the two first differ in the
sixth decimal place. Like π, $e$ never ends and never repeats.

The slider below runs $n$ from once a year to a million times, through monthly, daily and hourly. It starts at
$n = 12$, with the factor you found for twelve shares, and the line above it is $e$. Slide $n$ up and the factor climbs toward
the line, by less at each step. At a million it agrees with $e$ in every place shown, and it never passes the line.

```widget W01 compounding
rate: 1
n: 12
mark: factor | ≈
mark: limit | ≈
shows: factor | 2.6130
shows: limit | 2.7183
```

```why
ask: Why is the factor for $n$ shares $(1 + \frac{1}{n})^{n}$?
because: Each share keeps the whole amount, the 1, and adds one $n$-th of it, so it multiplies by $1 + \frac{1}{n}$; $n$ shares multiply by that $n$ times.
```

## Continuous growth

Growth shared out without end, every instant, is called continuous. For a rate $r$, written as a
decimal (0.06 for 6%, not 6), the factor for a year is the limit of $(1 + \frac{r}{n})^{n}$, and that limit is
$e^{r}$. A million shares of 6% come close:

```keys L05
1 ENTER 0.06 ENTER 1000000 ÷ + 1000000 yˣ
```

X shows <disp v="L05" m="33s,35s">1.0618</disp><disp v="L05" m="STU">≈1.0618</disp>, and $e$ to the 0.06:

```keys L06
0.06 eˣ
```

X shows <disp v="L06" m="33s,35s">1.0618</disp><disp v="L06" m="STU">≈1.0618</disp>. So 1000 at 6% a year, continuously:

```keys G01
1000 ENTER 0.06 eˣ ×
```

X shows <disp v="G01" m="33s,35s">1,061.8365</disp><disp v="G01" m="STU">≈1,061.8365</disp>: just above the daily 1061.8313, and above every way of
paying 6% a fixed number of times. Over $t$ years the factor is $e^{r}$ multiplied by itself $t$ times,
$(e^{r})^{t}$, and a power of a power multiplies the powers, as $(2^{3})^{2} = 2^{6} = 64$: so the factor is $e^{r × t}$,
and continuous growth from an amount $a$ is

```math continuous-growth name="continuous growth from an amount a, at rate r for t years"
a × e^{r × t}
```

```why
ask: Why is continuous growth above every way of paying 6% a fixed number of times?
because: Paying more often always adds a little more, from yearly to monthly to daily, and continuous growth is the limit those payments rise toward, so no fixed number of them reaches it.
```

## Exercises

1. 2500 grows at 4% a year, continuously, for 10 years. How much is there?
2. The same 2500 at 4% paid once a year for 10 years, as in the last lesson. How much less is it?
3. The same 2500 at 4% a year paid monthly for 10 years: 120 payments of $4\% ÷ 12$ each.

## Answers

1. The power is $r × t = 0.04 × 10$: work it out, then eˣ. The × that makes 0.4 drops the 2500 from
   Z to Y, where the last × finds it:

   ```keys E01
   2500 ENTER 0.04 ENTER 10 × eˣ ×
   ```

   X shows <disp v="E01" m="33s,35s">3,729.5617</disp><disp v="E01" m="STU">≈3,729.5617</disp>.

2. The factor is 1.04, ten times:

   ```keys E02
   2500 ENTER 1.04 ENTER 10 yˣ ×
   ```

   X shows <disp v="E02" m="33s,35s">3,700.6107</disp><disp v="E02" m="STU">≈3,700.6107</disp>: about 28.95 less than continuous growth gives.

3. The factor is $(1 + 0.04 ÷ 12)^{120}$:

   ```keys E03
   2500 ENTER 0.04 ENTER 12 ÷ 1 + 120 yˣ ×
   ```

   X shows <disp v="E03" m="33s,35s">3,727.0817</disp><disp v="E03" m="STU">≈3,727.0817</disp>: between the yearly and the continuous amounts, and much
   nearer the continuous one.

## Mixed review

```item EX2M1
prompt: $(2^{3})^{2}$ is one power of 2. What is the power?
topics: power-of-power
answer: type
calculator: no
slip: EX2M1A | added the powers | A power of a power multiplies them: $(2^{3})^{2}$ is $2^{3} × 2^{3}$, which is $2^{6}$.
```

```item EX2M2
prompt: An amount goes from 50 to 60 in one step. What is the factor?
topics: find-factor
answer: type
calculator: no
slip: EX2M2A | gave the difference | The factor is what 50 is multiplied by: $60 ÷ 50$.
```

```item EX2M3
prompt: What is $e^{0}$?
topics: e
answer: type
calculator: no
working: none
slip: EX2M3A | zero | Any number to the power 0 is 1, $e$ too.
```

```item EX2M4
prompt: A car loses 20% of its value each year. What factor is that each year?
topics: decay
answer: type
calculator: no
slip: EX2M4A | gave the share lost | What is kept is $100\% − 20\%$, which is 80%: the factor is 0.8.
```
