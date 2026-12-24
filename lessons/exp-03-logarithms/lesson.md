---
id: exp-03
title: Logarithms
requires: setup shift-keys stack-lift display-rounds power neg-frac-powers ten-to-x clear-message growth decay e continuous power-of-power
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael)
setup: BLUE MODE {mode} GOLD DISP FIX 4
display: FIX 4
---

# Logarithms

exp-01 and exp-02 worked out an amount after a given time. The opposite question is just as
common: how long until an amount doubles, or halves? The time is the power in $a × b^{n}$, so the
question is "what power?", and the answer is a logarithm.

## From before

```item EX3F1
prompt: Work out $10^{-2}$.
topics: neg-frac-powers
answer: type
calculator: no
slip: EX3F1A | made it negative | A negative power means one over: $10^{-2}$ is $1 ÷ 10^{2}$, which is 0.01.
```

```item EX3F2
prompt: 100 grows by 10% a year. How much after 2 years?
topics: growth
answer: type
calculator: no
slip: EX3F2A | added 10 each year | The second year's 10% is of 110: the factor 1.1, twice.
```

## Before you start

Most examples start fresh; where one carries
on from the one before, it says so.

```keys setup
BLUE MODE {mode} GOLD DISP FIX 4
```

## What power?

A logarithm is a power. The logarithm of a number to the base 10 is the power 10 must be raised to
to give that number: $10^{3} = 1000$, so the logarithm of 1000, base 10, is 3, written $\log 1000 = 3$. LOG
is gold above LN, the third key of the top row:

```keys L01
1000 GOLD LOG
```

X shows <disp v="L01">3.0000</disp>. Most numbers are not whole powers of 10. The logarithm of 2:

```keys L02
2 GOLD LOG
```

X shows <disp v="L02" m="33s,35s">0.3010</disp><disp v="L02" m="STU">≈0.3010</disp>, rounded to four places: 10 to the power 0.30102999… is 2, and
the calculator keeps 34 digits of it. 10ˣ from num-03 (gold above eˣ) raises 10 to the power in X, so it undoes LOG.
Carry on, with the full value still in X:

```keys L03 after=L02
GOLD 10ˣ
```

X shows <disp v="L03" m="33s,35s">2.0000</disp><disp v="L03" m="STU">≈2.0000</disp>, the 2 back again. Typing the rounded 0.3010 instead would give
a little less than 2: the four places shown are not the whole number.

```why
ask: Why would the rounded 0.3010 give a little less than 2, and not a little more?
because: The rounding dropped digits from the end of 0.30102999…, so 0.3010 is below the true power, and a smaller power of 10 gives a smaller number.
```

LN is the logarithm to the base $e$: the natural logarithm, the power of $e$ that gives a number. eˣ
undoes it:

```keys N01
2 LN
```

X shows <disp v="N01" m="33s,35s">0.6931</disp><disp v="N01" m="STU">≈0.6931</disp>: $e$ to the power 0.69314…, in full, is 2. Carry on:

```keys N02 after=N01
eˣ
```

X shows <disp v="N02" m="33s,35s">2.0000</disp><disp v="N02" m="STU">≈2.0000</disp>.

## Solving for the power

How long does an amount take to double at 4% a year? That is the $n$ with $1.04^{n} = 2$. Take the
logarithm of both sides. 1.04 is 10 to the power $\log 1.04$, so

$1.04^{n} = (10^{\log 1.04})^{n} = 10^{n × \log 1.04}$,

since a power of a power multiplies the powers. So the logarithm of $1.04^{n}$ is $n × \log 1.04$.
A logarithm turns a power into a multiplication, and then

$n × \log 1.04 = \log 2$, and $n = \log 2 ÷ \log 1.04$.

On the stack: 2, LOG, then 1.04 and LOG. Typing a number after a function like LOG pushes its
result up to Y, as after + or ×, so $\log 2$ waits in Y while $\log 1.04$ is worked out in X,
and ÷ divides them:

```keys S01
2 GOLD LOG 1.04 GOLD LOG ÷
```

X shows <disp v="S01" m="33s,35s">17.6730</disp><disp v="S01" m="STU">≈17.6730</disp>. Check it: 1.04 to that power. The 1.04 goes in first and waits
in Z while the power is worked out; ÷ drops it to Y, and yˣ uses it:

```keys S02
1.04 ENTER 2 GOLD LOG 1.04 GOLD LOG ÷ yˣ
```

X shows <disp v="S02" m="33s,35s">2.0000</disp><disp v="S02" m="STU">≈2.0000</disp>. With growth paid once a year, though, the amount grows only at
each payment, so 17.67 years means it doubles at the 18th payment. After 17:

```keys Y17
1.04 ENTER 17 yˣ
```

X shows <disp v="Y17" m="33s,35s">1.9479</disp><disp v="Y17" m="STU">≈1.9479</disp>, not yet double. After 18:

```keys Y18
1.04 ENTER 18 yˣ
```

X shows <disp v="Y18" m="33s,35s">2.0258</disp><disp v="Y18" m="STU">≈2.0258</disp>. So: 18 years. A fraction of a year counts only for growth that
goes on smoothly, as continuous growth does (below) and decay did before.

The same argument with $e$ in place of 10 gives $n × \ln 1.04 = \ln 2$, so natural logarithms give the
same $n$:

```keys S03
2 LN 1.04 LN ÷
```

X shows <disp v="S03" m="33s,35s">17.6730</disp><disp v="S03" m="STU">≈17.6730</disp>. Use whichever is nearer to hand; LN saves the gold key.

```why
ask: Why do LOG and LN give the same $n$, when their logarithms differ?
because: Each natural logarithm is the base-10 one times the same number, $\ln 10$. In $\ln 2 ÷ \ln 1.04$ that number is on the top and the bottom, so it cancels.
```

Now the doubling time at 5% a year, with LN.

```keys S03T twin=S03
2 LN 1.05 LN ÷
```

X holds 14.2067: paid once a year, it doubles at the 15th payment.

## Halving, and numbers with no logarithm

Something that keeps 90% of itself each hour, decaying smoothly, has a factor of 0.9 an hour, and
it is half gone when $0.9^{n} = 0.5$:

```keys H01
0.5 LN 0.9 LN ÷
```

X shows <disp v="H01" m="33s,35s">6.5788</disp><disp v="H01" m="STU">≈6.5788</disp> hours: its half-life. Both logarithms are negative here. A number
between 0 and 1 is $e$ (or 10) to a negative power, since a negative power is one over the positive
power; the quotient of two negatives is positive.

0 and the negative numbers have no logarithm: no power of 10 or of $e$ is 0 or below. The calculator
refuses them:

```keys V01
0 GOLD LOG
```

The screen shows <disp v="V01" kind="message">LOG(0)</disp> (and LN of a negative number shows
LOG(NEG)). Clear it:

```keys V01B after=V01
C
```

## Continuous growth

For continuous growth, $e^{r × t} = 2$ means $r × t = \ln 2$, because LN undoes eˣ. So the time
to double at a rate $r$ is $\ln 2 ÷ r$. At 6%:

```keys C01
2 LN 0.06 ÷
```

X shows <disp v="C01" m="33s,35s">11.5525</disp><disp v="C01" m="STU">≈11.5525</disp> years. Here the fraction counts: continuous growth reaches double
partway through the twelfth year.

## Exercises

1. How long does an amount take to triple at 4% paid once a year? Find $n$ with logarithms, then
   check the whole years on either side of it.
2. Something loses 20% of itself each day, smoothly. What is its half-life?
3. How long does an amount take to double at 3% a year, continuously?

## Answers

1. $1.04^{n} = 3$, so $n = \ln 3 ÷ \ln 1.04$:

   ```keys E01
   3 LN 1.04 LN ÷
   ```

   X shows <disp v="E01" m="33s,35s">28.0110</disp><disp v="E01" m="STU">≈28.0110</disp>, just over 28. After 28 payments:

   ```keys E01B after=E01
   1.04 ENTER 28 yˣ
   ```

   X shows <disp v="E01B" m="33s,35s">2.9987</disp><disp v="E01B" m="STU">≈2.9987</disp>, not quite triple; after 29:

   ```keys E01C after=E01B
   1.04 ENTER 29 yˣ
   ```

   X shows <disp v="E01C" m="33s,35s">3.1187</disp><disp v="E01C" m="STU">≈3.1187</disp>. So 29 years.

2. Losing 20% leaves a factor of 0.8, so $0.8^{n} = 0.5$:

   ```keys E02
   0.5 LN 0.8 LN ÷
   ```

   X shows <disp v="E02" m="33s,35s">3.1063</disp><disp v="E02" m="STU">≈3.1063</disp> days.

3. $\ln 2 ÷ 0.03$:

   ```keys E03
   2 LN 0.03 ÷
   ```

   X shows <disp v="E03" m="33s,35s">23.1049</disp><disp v="E03" m="STU">≈23.1049</disp> years.

## Mixed review

```item EX3M1
prompt: What is $\log 1000$ (base 10)?
topics: log
answer: type
calculator: no
slip: EX3M1A | divided by 10 | $\log 1000$ asks what power of 10 makes 1000: $10^{3}$.
```

```item EX3M2
prompt: A town falls from 400 to 300 people. What is the percent change?
topics: percent-change
answer: type
calculator: no
slip: EX3M2A | lost the sign | It fell, so the change is negative: $−100 ÷ 400$, as a percent.
```

```item EX3M3
prompt: $\log x$ is defined only for $x$ greater than what number?
topics: no-log
answer: type
calculator: no
working: none
slip: EX3M3A | 1 | Numbers between 0 and 1 have logarithms too ($\log 0.5$ is negative). No power of 10 is 0 or below.
```

```item EX3M4
prompt: Interest of 12% a year is paid as 1% each month. What factor is that each month?
topics: compounding
answer: type
calculator: no
slip: EX3M4A | the year's factor | Each month adds $12\% ÷ 12$, which is 1%: the factor is 1.01.
```
