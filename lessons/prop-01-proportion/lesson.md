---
id: prop-01
title: Proportion
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation undoing check-by-putting-back fraction-is-division ratio equal-ratios unit-rate use-a-rate percent-of what-percent percent-from-change
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Tobin, Maren
voices: story plain
---

# Proportion

<voice v="story">A pot of porridge at the bakery in Thornwick takes 5 cups of oats to 8 cups of water. This morning Maren has put in 12 cups of water.</voice><voice v="plain">A porridge takes 5 cups of oats to 8 cups of water. Today the pot has 12 cups of water in it.</voice>
How many cups of oats does it need? 12 is not a whole number of 8s, so the quick way with equal ratios is not so quick here. This lesson
writes the question as an equation, and solves it by undoing.

## From before

```item PP1F1
prompt: Two amounts are in the ratio 3 to 7. The first is 12. What is the second?
operands: 3, 7, 12
topics: equal-ratios
answer: type
calculator: no
slip: PP1F1A | the same amount added to both | 12 is 4 times 3, so the second is 4 times 7. Adding 9 to both changes the ratio.
```

```item PP1F2
prompt: Solve $\frac{x}{6} = 7$ by undoing.
topics: undoing
answer: type
calculator: no
slip: PP1F2A | added 6 | $\frac{x}{6}$ is $x$ divided by 6. Undo it by multiplying by 6.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Two equal ratios

Call the cups of oats $x$. Today's pot must have the same ratio of oats to water as the recipe:

$\frac{x}{12} = \frac{5}{8}$

An equation that says two ratios, or two rates, are equal is called a proportion. Keep the same order on both sides. Here the oats are on top both times,
and the water is at the bottom.

On the left, $x$ is divided by 12. Undo that by multiplying by 12 (expr-02). The two sides are equal, so multiply both of
them by 12, and they stay equal:

$x = \frac{5}{8} × 12$

By hand, $5 × 12 = 60$, and $60 ÷ 8 = 7.5$ cups of oats.

```keys A01 entry=alg
5 ÷ 8 × 12 ENTER
```

```keys A01 entry=rpn
5 ENTER 8 ÷ 12 ×
```

The screen shows <disp v="A01">7.5000</disp>.

```item PP1T1
prompt: Solve $\frac{x}{15} = \frac{4}{6}$.
twin: A01
operands: 15, 4, 6
topics: proportion
answer: type
calculator: no
slip: PP1T1A | the same amount added to both | From 6 to 15 is 9 more, but adding 9 to both changes this ratio. Multiply both sides by 15.
slip: PP1T1B | one ratio turned round | Keep $\frac{4}{6}$ as it stands, and multiply it by 15.
```

Now back to the oats. Put the 7.5 cups in to check. Both ratios, worked out as decimals, must agree. First
today's pot:

```keys A02 entry=alg
7.5 ÷ 12 ENTER
```

```keys A02 entry=rpn
7.5 ENTER 12 ÷
```

The screen shows <disp v="A02">0.6250</disp>. Then the recipe:

```keys A03 entry=alg
5 ÷ 8 ENTER
```

```keys A03 entry=rpn
5 ENTER 8 ÷
```

The screen shows <disp v="A03">0.6250</disp> as well.

```why
ask: Why must the two ratios give the same decimal, 0.625?
because: The decimal is the cups of oats for one cup of water. Two pots taste the same when that number is the same.
```

## A map

On a map, 2 centimetres stand for 5 kilometres. <voice v="story">Tobin measures 7 centimetres to the next village.</voice><voice v="plain">The next village is 7 centimetres away on it.</voice>
How far is it really? Write kilometres over centimetres on both sides:

$\frac{x}{7} = \frac{5}{2}$

Multiply both sides by 7: $x = \frac{5}{2} × 7$. By hand, $5 × 7 = 35$, and $35 ÷ 2 = 17.5$ kilometres.

```keys B01 entry=alg
5 ÷ 2 × 7 ENTER
```

```keys B01 entry=rpn
5 ENTER 2 ÷ 7 ×
```

The screen shows <disp v="B01">17.5000</disp>. It is the unit rate again: $5 ÷ 2$ is 2.5 kilometres for one centimetre, and there are 7 of
them.

## When the unknown is at the bottom

Solve $\frac{12}{x} = \frac{3}{5}$. If two fractions are equal, and no top is 0, they are still equal when you turn both of them over, the flip you know from dividing fractions. For example, $\frac{2}{4}$ and $\frac{3}{6}$ are both a half, and $\frac{4}{2}$ and $\frac{6}{3}$ are both 2. Here that gives:

$\frac{x}{12} = \frac{5}{3}$

Now it is the kind you know: $x = \frac{5}{3} × 12$. By hand, $5 × 12 = 60$, and $60 ÷ 3 = 20$. Typed in that order, it stays in whole
numbers:

```keys C01 entry=alg
5 × 12 ÷ 3 ENTER
```

```keys C01 entry=rpn
5 ENTER 12 × 3 ÷
```

The screen shows <disp v="C01">20.0000</disp>. Check: $\frac{12}{20}$ is $\frac{3}{5}$ in simplest form.

You may hear this called "cross-multiplying": from $\frac{12}{x} = \frac{3}{5}$ straight to $3 × x = 12 × 5$. It is the same undoing, done
twice at once: both sides are multiplied by $x$ and by 5.

```item PP1T2
prompt: Solve $\frac{20}{x} = \frac{4}{5}$.
twin: C01
operands: 20, 4, 5
topics: proportion-bottom
answer: type
calculator: no
slip: PP1T2A | not turned over | Turn both fractions over first: $\frac{x}{20} = \frac{5}{4}$. Then multiply by 20.
```

## Is it a proportion at all?

A proportion works when twice as much of one always goes with twice as much of the other. Before you write one, ask whether that is true.

- Twice the water needs twice the oats. So you can write a proportion.
- Twice the distance on the map is twice the real distance. You can write one here too.
- Three loaves bake in 40 minutes. Six loaves, side by side in the same oven, also take 40 minutes, not 80. No proportion
  fits: the loaves all bake at the same time.
- A baker asks 3 coins for each pie, and 5 coins for bringing them. 2 pies cost 11 coins, and 4 pies cost 17, not 22. The bill grows with the
  pies, but it doesn't double, so no proportion fits.
- Two people paint a fence in 6 hours. Four people, working just as fast, need less time, not more. No proportion of this kind fits.

The calculator can't tell you which kind you have. It works out whatever you type.

## Exercises

By hand first, then check.

1. Solve $\frac{x}{9} = \frac{4}{6}$.
2. 5 kilograms of beans cost 8 coins. What do 12 kilograms cost, at the same price?
3. Solve $\frac{18}{x} = \frac{4}{10}$.
4. 5 people sing a song in 3 minutes. How long do 10 people take to sing it together?

## Answers

1. $x = \frac{4}{6} × 9$. By hand, $4 × 9 = 36$, and $36 ÷ 6 = 6$.

   ```keys E01 entry=alg
   4 × 9 ÷ 6 ENTER
   ```

   ```keys E01 entry=rpn
   4 ENTER 9 × 6 ÷
   ```

   The screen shows <disp v="E01">6.0000</disp>.

2. Coins over kilograms: $\frac{x}{12} = \frac{8}{5}$, so $x = \frac{8}{5} × 12$. By hand, $8 × 12 = 96$, and $96 ÷ 5 = 19.2$ coins.

   ```keys E02 entry=alg
   8 ÷ 5 × 12 ENTER
   ```

   ```keys E02 entry=rpn
   8 ENTER 5 ÷ 12 ×
   ```

   The screen shows <disp v="E02">19.2000</disp>.

3. Turn both over: $\frac{x}{18} = \frac{10}{4}$, so $x = \frac{10}{4} × 18$. By hand, $10 × 18 = 180$, and $180 ÷ 4 = 45$.

   ```keys E03 entry=alg
   10 ÷ 4 × 18 ENTER
   ```

   ```keys E03 entry=rpn
   10 ENTER 4 ÷ 18 ×
   ```

   The screen shows <disp v="E03">45.0000</disp>.

4. 3 minutes. They sing at the same time, so more people don't make the song longer. There is nothing to work out.

## Mixed review

```item PP1M1
prompt: Solve $\frac{x}{35} = \frac{3}{5}$.
operands: 35, 3, 5
topics: proportion
answer: type
calculator: no
slip: PP1M1A | the same amount added to both | Adding 30 to both changes the ratio. Multiply both sides by 35.
```

```item PP1M2
prompt: Work out 45% of 60.
operands: 45, 60
topics: percent-of
answer: type
calculator: no
slip: PP1M2A | the percent read as the answer | 45% is 45 for every 100, and here there are only 60.
```

```item PP1M3
prompt: Solve $\frac{21}{x} = \frac{7}{4}$.
operands: 21, 7, 4
topics: proportion-bottom
answer: type
calculator: no
slip: PP1M3A | not turned over | Turn both fractions over first: $\frac{x}{21} = \frac{4}{7}$. Then multiply by 21.
```

```item PP1Q1
prompt: One loaf bakes in 35 minutes. How many minutes do 4 loaves take, side by side in the same oven?
operands: 35, 4
topics: proportion-or-not
answer: type
calculator: no
working: none
slip: PP1Q1A | a proportion where there is none | The loaves bake at the same time, not one after the other. Do twice as many loaves need twice as long?
```

```item PP1M4
prompt: 22 is what percent of 55?
operands: 22, 55
topics: what-percent
answer: type
calculator: no
slip: PP1M4A | the whole divided by the part | The number after "of" is the whole, and it goes at the bottom: $\frac{22}{55}$.
```

## Checkpoint

Questions on the whole unit.

```item CPP7B
prompt: Work out 6% of 150.
operands: 6, 150
topics: percent-of
answer: type
calculator: no
slip: CPP7B1 | read as 60% | 6% is 6 hundredths: 0.06, not 0.6.
```

```item CPP7D
prompt: 3 kilograms of apples cost 7.5 coins. What do 8 kilograms cost, at the same price?
operands: 3, 7.5, 8
topics: proportion use-a-rate
answer: type
calculator: no
slip: CPP7D1 | the same amount added to both | 5 kilograms more don't cost 5 coins more. Find the price of one kilogram, or write a proportion.
```

```item CPP7A
prompt: Work out $0.6 × 0.05$.
topics: multiply-decimals
answer: type
calculator: no
slip: CPP7A1 | one place too few | Tenths times hundredths are thousandths, and there are 30 of them.
```

```item CPP7C
prompt: A price goes from 240 coins to 150. By what percent does it fall?
operands: 240, 150
topics: percent-from-change
answer: type
calculator: no
slip: CPP7C1 | compared with the new price | Compare with the number it started from: the fall over 240.
slip: CPP7C2 | the coins, not the percent | It falls by 90 coins. What percent of 240 is that?
```
