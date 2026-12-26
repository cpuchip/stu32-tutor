---
id: pct-02
title: Up and down by a percent
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation undoing percent-hundredths percent-of what-percent percent-over-100 divide-decimals
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 2
display: FIX 2
cast: Maren, Hesk
voices: story plain
---

# Up and down by a percent

<voice v="story">All year, Hesk's mill has asked 120 coins for each cart of grain it grinds. Now it needs a new millstone, and Hesk tells Maren that the price goes up by 5%.</voice><voice v="plain">A mill asks 120 coins for each cart of grain it grinds, and the price goes up by 5%.</voice>
What is the new price? And if a price goes up by a percent and then down by the same percent, is it back where it started? This lesson
answers both.

## From before

```item PC2F1
prompt: Work out 20% of 65.
operands: 20, 65
topics: percent-of
answer: type
calculator: no
slip: PC2F1A | read as 2% | 20% is 20 hundredths, 0.2. A fifth of 65 is more than 10.
```

```item PC2F2
prompt: Solve $5x = 45$ by undoing.
topics: undoing
answer: type
calculator: no
slip: PC2F2A | took away 5 | $5x$ is 5 times $x$. Undo it by dividing by 5.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 2
```

## Up by a percent

You can do it in two steps. 5% of 120 is 6, and $120 + 6 = 126$.

It also goes in one step. The old price is 100% of itself, and 5% more makes 105%. So the new price is 105% of the old one, and 105% is
1.05: $120 × 1.05$.

```keys A01 entry=alg
120 × 1.05 ENTER
```

```keys A01 entry=rpn
120 ENTER 1.05 ×
```

The screen shows <disp v="A01">126.00</disp>: the same, in one step. Mind the 0 in 1.05. Without it you would have 1.5, which is 150%, half as much again.

```item PC2T1
prompt: A price of 140 coins goes up by 15%. What is the new price?
twin: A01
operands: 140, 15
topics: percent-step
answer: type
calculator: no
slip: PC2T1A | only the rise | That is the 15% alone. Add it to the 140.
slip: PC2T1B | multiplied by 1.5 | 115% is 1.15. But 1.5 would be 50% more.
```

## Down by a percent

A coat costs 45 coins, and today it is 20% less. If 20% is taken away, 80% is left: $100 − 20 = 80$. So multiply by 0.8:

```keys B01 entry=alg
45 × 0.8 ENTER
```

```keys B01 entry=rpn
45 ENTER 0.8 ×
```

The screen shows <disp v="B01">36.00</disp>. Multiplying by 0.2 instead gives 9, which is how much you save, not what you pay.

```why
ask: Why multiply by 0.8 when the price goes down by 20%?
because: You pay what is left. 100% less 20% is 80%, and 80% is 0.8.
```

## By what percent did it change?

A price goes from 75 coins to 90. It rose by 15 coins. A percent of change always compares with the old number, the one it started
from: $\frac{15}{75} = 0.2$, so it rose by 20%.

```keys C01 entry=alg
() 90 − 75 ▶ ÷ 75 × 100 ENTER
```

```keys C01 entry=rpn
90 ENTER 75 − 75 ÷ 100 ×
```

The screen shows <disp v="C01">20.00</disp>. <entry e="alg">The brackets make the calculator take away first. Without them,
only the first 75 would be divided by 75, not the whole rise, and the answer would be −10.</entry><entry e="rpn">The − leaves the rise, 15. Then ÷ compares it with 75, and
× 100 makes it a percent.</entry>

```item PC2T2
prompt: A price falls from 150 coins to 120. By what percent does it fall?
twin: C01
operands: 150, 120
topics: percent-from-change
answer: type
calculator: no
slip: PC2T2A | compared with the new price | Compare with the number it started from: the fall over 150.
slip: PC2T2B | the coins, not the percent | It falls by 30 coins. What percent of 150 is that?
```

## Down, and back again

A price falls from 125 to 100. Take the old from the new, and the change comes out negative, which says that it fell:

```keys D01 entry=alg
() 100 − 125 ▶ ÷ 125 × 100 ENTER
```

```keys D01 entry=rpn
100 ENTER 125 − 125 ÷ 100 ×
```

The screen shows <disp v="D01">-20.00</disp>: down by 20%. Then it goes back up, from 100 to 125:

```keys D02 entry=alg
() 125 − 100 ▶ ÷ 100 × 100 ENTER
```

```keys D02 entry=rpn
125 ENTER 100 − 100 ÷ 100 ×
```

The screen shows <disp v="D02">25.00</disp>. The way down was 20%, and the same way back up is 25%.

```why
ask: Why is it 20% down but 25% up, when both are 25 coins?
because: Each percent compares with where it started. 25 coins are 20% of 125, but 25% of 100.
```

So up by a percent and then down by the same percent doesn't bring you back. Take 200 coins, up by 10% and then down by 10%:

```keys D03 entry=alg
200 × 1.1 × 0.9 ENTER
```

```keys D03 entry=rpn
200 ENTER 1.1 × 0.9 ×
```

The screen shows <disp v="D03">198.00</disp>. The rise was 10% of 200, 20 coins. The fall was 10% of 220, 22 coins.

## The price before

A coat costs 63 coins after 30% was taken off. What did it cost before? 70% was left, so the old price times 0.7 is 63. Undo the
multiplying by dividing:

```keys F01 entry=alg
63 ÷ 0.7 ENTER
```

```keys F01 entry=rpn
63 ENTER 0.7 ÷
```

The screen shows <disp v="F01">90.00</disp>. Check it forward: 30% of 90 is 27, and $90 − 27 = 63$.

Adding 30% to the 63 would give 81.9, which is not the old price. The 30% was 30% of the old price, not of the 63.

```item PC2T3
prompt: After 10% was taken off, a pot costs 108 coins. What did it cost before?
twin: F01
operands: 10, 108
topics: percent-before
answer: type
calculator: no
slip: PC2T3A | 10% added to the new price | The 10% was 10% of the old price. 90% of the old price is 108: divide by 0.9.
```

## The two percent keys

The calculator has two percent keys, both on the 1/x key. %, in gold above it, works out a percent of a number. %CHG, in blue, gives the percent of a
change. <entry e="alg">In ALG each one takes two numbers, with a comma between them (gold, above the point key). For %, the number comes first and the percent second. Here is 5% of 120:</entry><entry e="rpn">In RPN, enter the number first, and then the percent. Here is 5% of 120:</entry>

```keys K01 entry=alg
GOLD % 120 GOLD , 5 ENTER
```

```keys K01 entry=rpn
120 ENTER 5 GOLD %
```

The screen shows <disp v="K01">6.00</disp>.

<entry e="alg">You might want to type it as you say it, with the % after the 5. The calculator doesn't take it that way:</entry>

```keys K02 entry=alg
120 × 5 GOLD % ENTER
```

<entry e="alg">The screen shows <disp v="K02" kind="message">SYNTAX ERROR</disp>. In a line, 0.05 × 120 is the easier way. The next list begins with C twice, once for the message and once for the line.</entry>

%CHG gives the percent of a change, the old number first. From 75 to 90:

```keys K03 entry=alg after=K02
C C BLUE %CHG 75 GOLD , 90 ENTER
```

```keys K03 entry=rpn
75 ENTER 90 BLUE %CHG
```

The screen shows <disp v="K03">20.00</disp>, as before.

## Exercises

By hand first, then check.

1. A rent of 90 coins goes up by 30%. What is it now?
2. A hat costs 56 coins, and today it is 25% less. What does it cost today?
3. A flock grows from 160 sheep to 200, and then shrinks to 160 again. By what percent does it grow, and by what percent does it
   shrink?
4. After a rise of 25%, a barrel costs 85 coins. What did it cost before?

## Answers

1. 130% of 90 is $1.3 × 90 = 117$ coins.

   ```keys E01 entry=alg
   90 × 1.3 ENTER
   ```

   ```keys E01 entry=rpn
   90 ENTER 1.3 ×
   ```

   The screen shows <disp v="E01">117.00</disp>.

2. 75% is left. A quarter of 56 is 14, and $56 − 14 = 42$ coins.

   ```keys E02 entry=alg
   56 × 0.75 ENTER
   ```

   ```keys E02 entry=rpn
   56 ENTER 0.75 ×
   ```

   The screen shows <disp v="E02">42.00</disp>.

3. The change is 40 sheep both times. Growing, compare with 160: $\frac{40}{160}$ is 25%.

   ```keys E03 entry=alg
   () 200 − 160 ▶ ÷ 160 × 100 ENTER
   ```

   ```keys E03 entry=rpn
   200 ENTER 160 − 160 ÷ 100 ×
   ```

   The screen shows <disp v="E03">25.00</disp>. Shrinking, compare with 200: $\frac{40}{200}$ is 20%.

   ```keys E03B entry=alg
   () 160 − 200 ▶ ÷ 200 × 100 ENTER
   ```

   ```keys E03B entry=rpn
   160 ENTER 200 − 200 ÷ 100 ×
   ```

   The screen shows <disp v="E03B">-20.00</disp>: down by 20%.

4. The old price times 1.25 is 85, so divide: $85 ÷ 1.25 = 68$ coins. To do it by hand, count both in hundredths: 85 is 8500 and 1.25 is 125, and $8500 ÷ 125 = 68$.

   ```keys E04 entry=alg
   85 ÷ 1.25 ENTER
   ```

   ```keys E04 entry=rpn
   85 ENTER 1.25 ÷
   ```

   The screen shows <disp v="E04">68.00</disp>.

## Mixed review

```item PC2M1
prompt: A price of 250 coins goes down by 4%. What is the new price?
operands: 250, 4
topics: percent-step
answer: type
calculator: no
slip: PC2M1A | only the part taken off | That is the 4% alone. Take it away from the 250.
slip: PC2M1B | 4% read as 0.4 | 4% is 4 hundredths. 96% is left: multiply by 0.96.
```

```item PC2M2
prompt: Work out $0.7 × 0.08$.
topics: multiply-decimals
answer: type
calculator: no
slip: PC2M2A | one place too few | One place and two places make three: 56 thousandths.
```

```item PC2M3
prompt: 36 is what percent of 45?
operands: 36, 45
topics: what-percent
answer: type
calculator: no
slip: PC2M3A | the whole divided by the part | The number after "of" is the whole, and it goes at the bottom: $\frac{36}{45}$.
```

```item PC2M4
prompt: After 40% was taken off, a chair costs 72 coins. What did it cost before?
operands: 40, 72
topics: percent-before
answer: type
calculator: no
slip: PC2M4A | 40% added to the new price | 60% of the old price is 72. Undo the multiplying by 0.6.
```
