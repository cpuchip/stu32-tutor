---
id: dec-03
title: Multiplying and dividing decimals
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation partial-products long-division equivalent-fractions multiply-fractions decimal-places decimal-arithmetic decimal-compare use-a-rate
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Maren
voices: story plain
---

# Multiplying and dividing decimals

<voice v="story">It is market day in Thornwick, and Maren wants cloth for new aprons.</voice><voice v="plain">Cloth is sold at a market by length.</voice>
A metre costs 1.4 coins. What do 2.5 metres cost? You can already multiply a decimal by a whole number. Here both
numbers are decimals. This lesson multiplies two decimals, and then divides by a decimal.

## From before

```item DC3F1
prompt: Work out $\frac{3}{10} × \frac{7}{10}$, as a fraction. What is its bottom number?
topics: multiply-fractions
answer: type
calculator: no
slip: DC3F1A | the bottoms added | Multiply the bottoms, as you multiply the tops.
slip: DC3F1B | the bottom kept | Tops times tops, and bottoms times bottoms: the bottom changes too.
```

```item DC3F2
prompt: Work out $24 × 15$ in parts.
topics: partial-products
answer: type
calculator: no
slip: DC3F2A | the 1 taken as 1, not 10 | The 1 in 15 sits in the tens place: $24 × 10$, and then $24 × 5$.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Tenths times tenths

Start small: $0.3 × 0.2$. That is 3 tenths times 2 tenths. As fractions, tops times tops and bottoms times bottoms
(frac-03):

$\frac{3}{10} × \frac{2}{10} = \frac{6}{100}$

Tenths times tenths are hundredths. So the answer is 6 hundredths: 0.06.

```keys A01 entry=alg
0.3 × 0.2 ENTER
```

```keys A01 entry=rpn
0.3 ENTER 0.2 ×
```

The screen shows <disp v="A01">0.0600</disp>.

It may look strange that the answer is smaller than both numbers. But 0.2 of something is only a part of it. When you multiply
a positive number by a number between 0 and 1, the answer is smaller than the number you started with.

```why
ask: Why does the 6 count hundredths here, and not tenths?
because: A tenth of a tenth is a hundredth, so tenths times tenths are hundredths. 3 tenths times 2 tenths make 6 of them.
```

```item DC3T1
prompt: Work out $0.4 × 0.7$.
twin: A01
topics: multiply-decimals
answer: type
calculator: no
slip: DC3T1A | read as tenths | $4 × 7$ is 28, but tenths times tenths are hundredths: 28 hundredths.
```

## Any two decimals

Now the cloth: $2.5 × 1.4$. Estimate first. $2.5 × 1$ is 2.5 and $2.5 × 2$ is 5, so the answer lies between 2.5 and 5.
Then count the pieces. 2.5 is 25 tenths and 1.4 is 14 tenths. $25 × 14 = 350$, and the pieces are hundredths. 350 hundredths are
3.50, so the cloth costs 3.5 coins.

```keys B01 entry=alg
2.5 × 1.4 ENTER
```

```keys B01 entry=rpn
2.5 ENTER 1.4 ×
```

The screen shows <disp v="B01">3.5000</disp>.

It works for smaller pieces too. In $1.2 × 0.35$ there are 12 tenths and 35 hundredths. Tenths times hundredths are thousandths,
and $12 × 35 = 420$. So the answer is 420 thousandths: 0.420, or 0.42.

```keys B02 entry=alg
1.2 × 0.35 ENTER
```

```keys B02 entry=rpn
1.2 ENTER 0.35 ×
```

The screen shows <disp v="B02">0.4200</disp>.

There is a short way to say all this. Multiply as if there were no points. Then count the decimal places of both numbers
together, and give the answer that many. 1.2 has one and 0.35 has two, so 420 gets three: 0.420. Place the point before you drop
a 0 from the end. If there are too few digits, write 0s in front: $0.3 × 0.2$ gives a 6 and needs two places, so it is 0.06.

## Dividing a decimal by a whole number

Count the pieces here as well. $7.2 ÷ 3$ is 72 tenths shared among 3. Each gets 24 tenths: 2.4.

```keys C01 entry=alg
7.2 ÷ 3 ENTER
```

```keys C01 entry=rpn
7.2 ENTER 3 ÷
```

The screen shows <disp v="C01">2.4000</disp>.

## Dividing by a decimal

<voice v="story">Maren also buys 4.5 metres of ribbon, and each apron needs 0.5 metres.</voice><voice v="plain">A ribbon is 4.5 metres long, and each apron needs 0.5 metres of it.</voice>
For how many aprons is that enough? The question is how many times 0.5 fits into 4.5: $4.5 ÷ 0.5$. In tenths, it is how many times 5
fits into 45. That is 9.

Written as a fraction, you multiplied top and bottom by 10, and that doesn't change its value (frac-01):

$\frac{4.5}{0.5} = \frac{45}{5} = 9$

```keys D01 entry=alg
4.5 ÷ 0.5 ENTER
```

```keys D01 entry=rpn
4.5 ENTER 0.5 ÷
```

The screen shows <disp v="D01">9.0000</disp>. The answer is larger than 4.5, because pieces of half a metre are shorter than a
metre, so more of them fit.

```why
ask: Why may you change $4.5 ÷ 0.5$ into $45 ÷ 5$?
because: The ribbon and the piece are the same as before, only counted in tenths. Just as many pieces fit.
```

```item DC3T2
prompt: Work out $5.6 ÷ 0.8$.
twin: D01
topics: divide-decimals
answer: type
calculator: no
slip: DC3T2A | only the 0.8 multiplied by 10 | Multiply both numbers by 10: $56 ÷ 8$.
slip: DC3T2B | only the 5.6 multiplied by 10 | Multiply both numbers by 10: $56 ÷ 8$.
```

Sometimes 10 is not enough. In $3.6 ÷ 0.24$ the second number has two decimal places, so count both in hundredths. 3.6
is 36 tenths, which is 360 hundredths, and 0.24 is 24 hundredths. The new numbers, 360 and 24, are 100 times the old ones: $360 ÷ 24 = 15$. What matters is that the number you divide by becomes whole.

```keys D02 entry=alg
3.6 ÷ 0.24 ENTER
```

```keys D02 entry=rpn
3.6 ENTER 0.24 ÷
```

The screen shows <disp v="D02">15.0000</disp>. To check it by hand, multiply back: $15 × 0.24$ is 360 hundredths, 3.6.

## Exercises

By hand first, then check.

1. Work out $0.6 × 0.4$.
2. A room is 3.5 metres long and 2.2 metres wide. How many square metres is its floor? (A square metre is a
   square with sides of 1 metre. Multiply the length by the width.)
3. Work out $2.8 ÷ 0.7$.
4. A rope of 6 metres is cut into pieces of 0.75 metres. How many pieces are there?

## Answers

1. $6 × 4 = 24$, and tenths times tenths are hundredths: 0.24.

   ```keys E01 entry=alg
   0.6 × 0.4 ENTER
   ```

   ```keys E01 entry=rpn
   0.6 ENTER 0.4 ×
   ```

   The screen shows <disp v="E01">0.2400</disp>.

2. $35 × 22 = 770$ hundredths: 7.7 square metres. An estimate agrees: $3 × 2$ is 6 and $4 × 3$ is 12, and 7.7 lies between them.

   ```keys E02 entry=alg
   3.5 × 2.2 ENTER
   ```

   ```keys E02 entry=rpn
   3.5 ENTER 2.2 ×
   ```

   The screen shows <disp v="E02">7.7000</disp>.

3. Multiply both by 10: $28 ÷ 7 = 4$.

   ```keys E03 entry=alg
   2.8 ÷ 0.7 ENTER
   ```

   ```keys E03 entry=rpn
   2.8 ENTER 0.7 ÷
   ```

   The screen shows <disp v="E03">4.0000</disp>.

4. In hundredths, 6 is 600 and 0.75 is 75. So multiply both by 100: $600 ÷ 75 = 8$ pieces.

   ```keys E04 entry=alg
   6 ÷ 0.75 ENTER
   ```

   ```keys E04 entry=rpn
   6 ENTER 0.75 ÷
   ```

   The screen shows <disp v="E04">8.0000</disp>.

## Mixed review

```item DC3M1
prompt: Work out $0.5 × 0.09$.
topics: multiply-decimals
answer: type
calculator: no
slip: DC3M1A | one place too few | One place and two places make three: 45 thousandths.
```

```item DC3M2
prompt: Two amounts are in the ratio 5 to 8. The second is 40. What is the first?
operands: 5, 8, 40
topics: equal-ratios
answer: type
calculator: no
slip: DC3M2A | the same amount added to both | 40 is 5 times 8, so the first is 5 times 5. Adding 32 to both changes the ratio.
```

```item DC3M3
prompt: Work out $3.2 ÷ 0.4$.
topics: divide-decimals
answer: type
calculator: no
slip: DC3M3A | only the 0.4 multiplied by 10 | Multiply both numbers by 10: $32 ÷ 4$.
```

```item DC3M4
prompt: Round 5.0647 to two decimal places.
topics: round-once
answer: type
calculator: no
working: none
slip: DC3M4A | rounded twice | Look only at the digit after the 6, a 4: it rounds down.
```
