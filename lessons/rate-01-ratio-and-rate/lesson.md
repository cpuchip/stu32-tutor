---
id: rate-01
title: Ratio and rate
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation calc-ans calc-frac-display fraction-is-division equivalent-fractions simplest-form fraction-to-decimal decimal-compare decimal-arithmetic round-decimal
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 2
display: FIX 2
cast: Maren, Hesk
voices: story plain
---

# Ratio and rate

<voice v="story">Maren needs flour for the bakery in Thornwick, and Hesk's mill sells it in two sacks.</voice><voice v="plain">A mill sells flour in two sacks.</voice>
One holds 12 kilograms and costs 30 coins. The other holds 20 kilograms and costs 46. Which is the better buy? The
second costs more, but it holds more too. To compare them fairly, you need a rate. First comes its simpler
relative, the ratio.

## From before

```item RA1F1
prompt: Put $\frac{16}{24}$ in simplest form. What is its top?
topics: simplest-form
answer: type
calculator: no
slip: RA1F1A | divided by 4 only | $\frac{4}{6}$ still shares a 2: divide top and bottom by 2 again.
```

```item RA1F2
prompt: Write $\frac{9}{4}$ as a decimal, by dividing past the point.
topics: fraction-to-decimal
answer: type
calculator: no
slip: RA1F2A | the remainder written as a tenth | 4 goes into 9 twice, and 1 is left. That 1 is 10 tenths, still to be divided by 4.
```

## Before you start

The prices need two decimal places, so this lesson uses FIX 2.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 2
```

## A ratio

A bread dough takes 8 cups of water to 20 cups of flour. That is a ratio: it compares two amounts in the same unit, here
cups with cups. The order matters. Water to flour is 8 to 20.

A ratio simplifies as a fraction does. Divide both numbers by 4, and 8 to 20 is 2 to 5: for every 2 cups of water there
are 5 cups of flour. So the water is $\frac{2}{5}$ of the flour. Check it with fraction display on:

```keys A01 entry=alg
BLUE →FRAC 8 ÷ 20 ENTER
```

```keys A01 entry=rpn
BLUE →FRAC 8 ENTER 20 ÷
```

The screen shows <disp v="A01">0 2/5</disp>. Turned round, flour to water is 5 to 2.

Be careful which two amounts you compare. The dough has $8 + 20 = 28$ cups in all, and the water is $\frac{8}{28}$ of the
dough. That is a true fraction too, but it compares the water with everything, not with the flour.

Turn fraction display off again:

```keys A02 after=A01
BLUE →FRAC
```

The screen shows <disp v="A02">0.40</disp>, which is $\frac{2}{5}$ as a decimal.

```item RA1T1
prompt: A pudding takes 9 cups of milk to 12 cups of fruit. In simplest form, milk to fruit is 3 to what number?
twin: A01
operands: 9, 12
topics: ratio
answer: type
calculator: no
slip: RA1T1A | the milk compared with everything | $9 + 12$ is the whole pudding. Compare the milk with the fruit alone: 9 to 12.
```

## Equal ratios

Now make a bigger dough with 35 cups of flour, and keep it just as wet. How much water? 35 is 7 times 5, so take 7 times
2 as well: 14 cups. The dough keeps its 2 to 5, because both numbers were multiplied by the same 7.

```keys B01 entry=alg
35 ÷ 5 × 2 ENTER
```

```keys B01 entry=rpn
35 ENTER 5 ÷ 2 ×
```

The screen shows <disp v="B01">14.00</disp>.

A common slip is to add. From 20 cups of flour to 35 is 15 more, so why not 15 more cups of water, 23? Then the dough
would be 23 to 35, much wetter than 2 to 5. A ratio stays the same when you multiply both numbers by the same number.
Adding the same amount to both changes it, unless the two were equal to begin with.

```item RA1T2
prompt: The same dough, 2 cups of water to 5 of flour, is made with 45 cups of flour. How many cups of water does it take?
twin: B01
operands: 2, 5, 45
topics: equal-ratios
answer: type
calculator: no
slip: RA1T2A | the same amount added to both | From 5 to 45 is 9 times as much flour, not only 40 cups more. Multiply the water by 9 as well.
slip: RA1T2B | the order turned round | There is less water than flour: 2 cups for every 5. So the answer is less than 45.
```

## A rate

Back to the sacks. 30 coins for 12 kilograms compares amounts in two different units, coins and kilograms. A comparison
like that is called a rate. To compare two rates, bring each one down to a single kilogram: that is a unit rate. Share
the 30 coins among the 12 kilograms: $30 ÷ 12 = 2.5$. So the flour costs 2.50 coins per kilogram. Per means "for each".

```keys C01 entry=alg
30 ÷ 12 ENTER
```

```keys C01 entry=rpn
30 ENTER 12 ÷
```

The screen shows <disp v="C01">2.50</disp>. The other sack is 46 coins for 20 kilograms:

```keys C02 entry=alg
46 ÷ 20 ENTER
```

```keys C02 entry=rpn
46 ENTER 20 ÷
```

The screen shows <disp v="C02">2.30</disp>. At 2.30 coins per kilogram the larger sack is the better buy, although it costs
more in all.

```item RA1T3
prompt: A sack holds 16 kilograms and costs 20 coins. How many coins is that per kilogram?
twin: C02
operands: 16, 20
topics: unit-rate
answer: type
calculator: no
slip: RA1T3A | kilograms per coin | $16 ÷ 20$ is a true rate, but it says how many kilograms one coin buys. If you compared two sacks that way, the bigger number would be the better buy. Coins per kilogram is the coins divided by the kilograms.
```

You can also divide the other way round, kilograms by coins. $12 ÷ 30$ is a true rate too, but it answers another
question: how much flour do you get for one coin?

```keys C03 entry=alg
12 ÷ 30 ENTER
```

```keys C03 entry=rpn
12 ENTER 30 ÷
```

The screen shows <disp v="C03">0.40</disp> kilograms for one coin. And for the larger sack:

```keys C04 entry=alg after=C03
20 ÷ 46 ENTER
```

```keys C04 entry=rpn after=C03
20 ENTER 46 ÷
```

The screen shows <disp v="C04" e="alg">0.43</disp><disp v="C04" e="rpn">≈0.43</disp>. This time the bigger number is the better buy, and it picks the same sack. So always say what a
rate is per: coins per kilogram, or kilograms per coin.

```why
ask: Why is the smaller number better in coins per kilogram, but the bigger one in kilograms per coin?
because: You want to pay few coins for each kilogram, and to get much flour for each coin.
```

## Using a rate

The mill grinds 45 kilograms of grain in 6 minutes. At the same rate, how much does it grind in 8 minutes? Find one minute
first: $45 ÷ 6 = 7.5$ kilograms per minute.

```keys D01 entry=alg
45 ÷ 6 ENTER
```

```keys D01 entry=rpn
45 ENTER 6 ÷
```

The screen shows <disp v="D01">7.50</disp>. Then 8 minutes are 8 times as much. 7.5 is 75 tenths, and $75 × 8 = 600$ tenths,
which is 60 kilograms:

```keys D02 entry=alg after=D01
× 8 ENTER
```

```keys D02 entry=rpn after=D01
8 ×
```

The screen shows <disp v="D02">60.00</disp>.

```why
ask: Why go through one minute, when nobody asked about one minute?
because: Once you know 7.5 kilograms for one minute, any number of minutes is a single multiplication. For 8 minutes it is $7.5 × 8$.
```

## Exercises

By hand first, then check.

1. A basket holds 18 rolls and 24 buns. Write the ratio of rolls to buns in simplest form.
2. 15 kilograms of oats cost 33 coins, and 8 kilograms cost 18 coins. Which is the better buy?
3. A cart goes 27 kilometres in 6 hours. At the same rate, how far does it go in 10 hours?

## Answers

1. 6 divides both 18 and 24, so the ratio is 3 to 4. As a fraction:

   ```keys E01 entry=alg
   BLUE →FRAC 18 ÷ 24 ENTER
   ```

   ```keys E01 entry=rpn
   BLUE →FRAC 18 ENTER 24 ÷
   ```

   The screen shows <disp v="E01">0 3/4</disp>. Turn fraction display off again:

   ```keys E01B after=E01
   BLUE →FRAC
   ```

   The screen shows <disp v="E01B">0.75</disp>.

2. Coins per kilogram for the first: 15 goes into 33 two times, and 3 coins are left. That is 30 tenths, and 15 goes into 30 two
   times: 2.2.

   ```keys E02 entry=alg
   33 ÷ 15 ENTER
   ```

   ```keys E02 entry=rpn
   33 ENTER 15 ÷
   ```

   The screen shows <disp v="E02">2.20</disp>. For the second, 8 goes into 18 two times, and 2 coins are left. That is 20 tenths, and 8 goes into 20 two times,
   with 4 tenths left. That is 40 hundredths, and 8 goes into 40 five times: 2.25.

   ```keys E02B entry=alg
   18 ÷ 8 ENTER
   ```

   ```keys E02B entry=rpn
   18 ENTER 8 ÷
   ```

   The screen shows <disp v="E02B">2.25</disp>. The 15 kilograms are the better buy, by a little.

3. $27 ÷ 6 = 4.5$ kilometres per hour, and 45 tenths times 10 is 450 tenths, which is 45 kilometres.

   ```keys E03 entry=alg
   27 ÷ 6 ENTER × 10 ENTER
   ```

   ```keys E03 entry=rpn
   27 ENTER 6 ÷ 10 ×
   ```

   The screen shows <disp v="E03">45.00</disp>.

## Mixed review

```item RA1M1
prompt: 5 kilograms of beans cost 13 coins. How many coins is that per kilogram?
operands: 5, 13
topics: unit-rate
answer: type
calculator: no
slip: RA1M1A | took away instead of dividing | "Per kilogram" means the 13 coins shared among the 5 kilograms: $13 ÷ 5$.
```

```item RA1M2
prompt: Round 2.347 to two decimal places.
topics: round-decimal
answer: type
calculator: no
working: none
slip: RA1M2A | the digits cut off | The next digit is a 7, so the 4 hundredths go up to 5.
```

```item RA1M3
prompt: A paint is 3 parts blue to 4 parts white. With 28 parts white, how many parts blue?
operands: 3, 4, 28
topics: equal-ratios
answer: type
calculator: no
slip: RA1M3A | the same amount added to both | 28 is 7 times 4, so the blue is 7 times 3. Adding 24 to both changes the ratio.
```

```item RA1M4
prompt: Write $\frac{7}{8}$ as a decimal.
topics: fraction-to-decimal
answer: type
calculator: no
slip: RA1M4A | the digits written after a point | Divide: $7 ÷ 8$. The 8 goes into 70 tenths eight times, and 6 tenths are left.
```
