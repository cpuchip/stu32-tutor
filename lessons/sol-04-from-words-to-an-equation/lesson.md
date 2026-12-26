---
id: sol-04
title: From words to an equation
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation variable algebraic-expression evaluating equation undoing check-by-putting-back expand-letter letter-both-sides letter-and-numbers which-side open-brackets minus-bracket clear-fractions percent-of
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Tobin, Maren
voices: story plain
---

# From words to an equation

<voice v="story">Tobin carries parcels out of Thornwick for 6 coins, and 4 coins more for each kilometre. A carrier from the next village asks 14 coins, and 2 more for each kilometre. Maren wants to know whom to send.</voice><voice v="plain">One carrier brings a parcel for 6 coins, and 4 coins more for each kilometre. Another asks 14 coins, and 2 more for each kilometre.</voice>
For a short way the first is cheaper, and for a long way the second. At what distance do they cost the same? Nobody gives you an equation here. You have to write it yourself, and that is what this lesson is about.

## From before

```item SL4F1
prompt: Evaluate $5n + 8$ when $n = 3$.
operands: 5, 8, 3
topics: evaluating
answer: type
calculator: no
slip: SL4F1A | added before multiplying | $5n$ means 5 times $n$: $5 × 3$ first, then 8 more.
```

```item SL4F2
prompt: Solve $5x + 4 = 2x + 28$.
topics: letter-and-numbers
answer: type
calculator: no
slip: SL4F2A | stopped one step early | $3x$ is 24. Divide both sides by 3.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Say one amount in two ways

**Name the unknown.** Write a whole sentence, with the unit: $d$ is the number of kilometres.

**Say one amount in two ways.** The amount is the price. The first carrier's price for $d$ kilometres is $4d + 6$. The second's is $2d + 14$. At the distance you want, these are the same number:

$4d + 6 = 2d + 14$

**Solve.** Take $2d$ from both sides, $2d + 6 = 14$. Take 6 from both sides, $2d = 8$. So $d = 4$.

**Answer the question that was asked.** It asks for a distance: 4 kilometres.

**Check in the words.** Go back to the story, not to your equation, because the equation itself might be wrong. The first carrier takes 6 coins, and 4 coins for each of 4 kilometres:

```keys A01 entry=alg
6 + 4 × 4 ENTER
```

```keys A01 entry=rpn
6 ENTER 4 ENTER 4 × +
```

The screen shows <disp v="A01">22.0000</disp>. The second takes 14, and 2 for each of 4 kilometres:

```keys A02 entry=alg
14 + 2 × 4 ENTER
```

```keys A02 entry=rpn
14 ENTER 2 ENTER 4 × +
```

The screen shows <disp v="A02">22.0000</disp>. Both ask 22 coins. For less than 4 kilometres the first carrier is cheaper, and for more than 4 the second.

```item SL4T1
prompt: One hall costs 30 coins, and 5 more for each guest. Another costs 54 coins, and 2 more for each guest. For how many guests do they cost the same?
twin: A02
operands: 30, 5, 54, 2
topics: words-to-equation
answer: type
calculator: no
slip: SL4T1A | the price, not the guests | 70 coins is what both halls cost then. The question asks for the number of guests.
slip: SL4T1B | the $2g$ and the 30 added | With $g$ guests, $5g + 30 = 2g + 54$. Take $2g$ and 30 from both sides.
```

## Words that turn round

"5 more than $n$" is $n + 5$. But "5 less than $n$" is $n − 5$, not $5 − n$, although the 5 comes first in the words. Try it with a number: 5 less than 12 is 7, and that is $12 − 5$.

Here is a riddle: three times a number is 8 less than five times the number. Let $n$ be the number. "8 less than five times the number" is $5n − 8$, so

$3n = 5n − 8$

Add 8 to both sides, and take $3n$ from both sides: $8 = 2n$, so $n = 4$. Check in the words. Three times 4:

```keys B01 entry=alg
3 × 4 ENTER
```

```keys B01 entry=rpn
3 ENTER 4 ×
```

The screen shows <disp v="B01">12.0000</disp>. And 8 less than five times 4:

```keys B02 entry=alg
5 × 4 − 8 ENTER
```

```keys B02 entry=rpn
5 ENTER 4 × 8 −
```

The screen shows <disp v="B02">12.0000</disp>.

```item SL4T2
prompt: Twice a number is 21 less than five times the number. What is the number?
twin: B02
operands: 21
topics: turned-round
answer: type
calculator: no
slip: SL4T2A | the 21 taken from the wrong side | Five times the number is the larger amount, and 21 less than that is $5n − 21$. So $2n = 5n − 21$.
slip: SL4T2B | turned round | "21 less than five times the number" is $5n − 21$, not $21 − 5n$.
```

## An amount that changes

An aunt is 40 years old, and her niece is 12. In how many years will the aunt be exactly 3 times as old as the niece?

Let $y$ be the number of years. Then both are $y$ years older: the aunt is $40 + y$, and the niece is $12 + y$. The aunt's age, said in two ways:

$40 + y = 3(12 + y)$

The brackets are needed, because 3 multiplies all of the niece's age then, the added years as well. Open them: $40 + y = 36 + 3y$. Take $y$ and 36 from both sides: $4 = 2y$, so $y = 2$.

Check in the words. In 2 years the aunt is 42, and the niece is 14. Three times 14:

```keys C01 entry=alg
3 × 14 ENTER
```

```keys C01 entry=rpn
3 ENTER 14 ×
```

The screen shows <disp v="C01">42.0000</disp>.

```why
ask: Why does the side with the niece need brackets?
because: The niece grows older too. Without the brackets, only the age she has now would be taken 3 times, and not the years that are added to it.
```

```item SL4T3
prompt: A father is 50 years old, and his son is 14. In how many years will the father be exactly 3 times as old as the son?
twin: C01
operands: 50, 14
topics: age-problem
answer: type
calculator: no
slip: SL4T3A | the years added to the son's age left out | The son grows older too: $50 + y = 3(14 + y)$.
slip: SL4T3B | the father's age, not the years | 54 is how old the father is then. The question asks in how many years that is.
```

The calculator can solve an equation too. The lesson eq-01, in the algebra course, shows how. It is written for RPN. In ALG its keys just show the message RPN ONLY. And in either one, no key writes the equation for you.

## Exercises

By hand first, then check.

1. A barrel holds 60 litres and loses 4 litres each hour. Another holds 20 litres, and 4 litres run into it each hour. After how many hours do they hold the same?
2. Multiply a number by 6 and take away 9. You get the same as when you multiply it by 3 and add 12. What is the number?
3. A rope of 24 metres is cut into two pieces. One is three times as long as the other. How long is the shorter piece?
4. A grandfather is 66 years old, and a girl is 10. In how many years will he be exactly 5 times as old as she is?

## Answers

1. Let $h$ be the number of hours. $60 − 4h = 20 + 4h$. Add $4h$ and take away 20 on both sides: $40 = 8h$, so $h = 5$ hours. The first barrel loses 4 litres in each of the 5 hours, and the second gains 4 in each:

   ```keys E01 entry=alg
   60 − 4 × 5 ENTER
   ```

   ```keys E01 entry=rpn
   60 ENTER 4 ENTER 5 × −
   ```

   The screen shows <disp v="E01">40.0000</disp>.

   ```keys E01B entry=alg
   20 + 4 × 5 ENTER
   ```

   ```keys E01B entry=rpn
   20 ENTER 4 ENTER 5 × +
   ```

   The screen shows <disp v="E01B">40.0000</disp>.

2. $6n − 9 = 3n + 12$. Take $3n$ from both sides and add 9: $3n = 21$, so $n = 7$.

   ```keys E02 entry=alg
   6 × 7 − 9 ENTER
   ```

   ```keys E02 entry=rpn
   6 ENTER 7 × 9 −
   ```

   The screen shows <disp v="E02">33.0000</disp>.

   ```keys E02B entry=alg
   3 × 7 + 12 ENTER
   ```

   ```keys E02B entry=rpn
   3 ENTER 7 × 12 +
   ```

   The screen shows <disp v="E02B">33.0000</disp>.

3. Let $x$ be the metres in the shorter piece. The other is $3x$. The length of the rope, said in two ways, is $x + 3x$ and 24: $x + 3x = 24$. So $4x = 24$, and $x = 6$ metres. The longer piece is 18 metres.

   ```keys E03 entry=alg
   6 + 18 ENTER
   ```

   ```keys E03 entry=rpn
   6 ENTER 18 +
   ```

   The screen shows <disp v="E03">24.0000</disp>.

4. $66 + y = 5(10 + y)$, which is $66 + y = 50 + 5y$. Take $y$ and 50 from both sides: $16 = 4y$, so $y = 4$ years. Then he is 70, and she is 14.

   ```keys E04 entry=alg
   5 × 14 ENTER
   ```

   ```keys E04 entry=rpn
   5 ENTER 14 ×
   ```

   The screen shows <disp v="E04">70.0000</disp>.

## Mixed review

```item SL4M1
prompt: 18 more than a number is the same as four times the number. What is the number?
operands: 18
topics: words-to-equation
answer: type
calculator: no
slip: SL4M1A | the $n$ added | $n + 18 = 4n$. Take $n$ from both sides: $4n − n$ is $3n$, not $5n$.
```

```item SL4M2
prompt: Solve $\frac{x}{3} + \frac{x}{6} = 6$.
operands: 3, 6, 6
topics: clear-fractions
answer: type
calculator: no
slip: SL4M2A | the 6 on the right not multiplied | 6 multiplies both sides: $2x + x = 36$.
```

```item SL4M5
prompt: 28 is 40% of a number. What is the number?
operands: 28, 40
topics: percent-of
answer: type
calculator: no
slip: SL4M5A | 40% of 28 | The number is not 28. Call it $x$: $0.4x = 28$.
```

```item SL4M3
prompt: Solve $8 − 2(x − 5) = 4$.
topics: minus-bracket
answer: type
calculator: no
slip: SL4M3A | the sign not changed | $−2 × (−5)$ is 10, and it is added: $8 − 2x + 10 = 4$.
```

```item SL4M4
prompt: Solve $3x + 2 = 5x − 8$.
topics: which-side
answer: type
calculator: no
slip: SL4M4A | the 8 taken away again | The 8 is taken away on the right. Add 8 to both sides: $2 + 8$.
```

## Checkpoint

Questions on the whole unit.

```item CPP9C
prompt: Solve $\frac{x}{3} + \frac{x}{5} = 16$.
operands: 3, 5, 16
topics: clear-fractions
answer: type
calculator: no
slip: CPP9C1 | the 16 not multiplied | 15 multiplies both sides: $5x + 3x = 240$.
```

```item CPP9A
prompt: Solve $9x − 5 = 4x + 20$.
topics: letter-and-numbers
answer: type
calculator: no
slip: CPP9A1 | the 5 taken away | The 5 is taken away on the left. Add 5 to both sides: $20 + 5$.
```

```item CPP9D
prompt: Multiply a number by 3 and add 10. You get the same as when you multiply it by 5 and add 2. What is the number?
operands: 3, 10, 5, 2
topics: words-to-equation
answer: type
calculator: no
slip: CPP9D1 | the 2 added | $3n + 10 = 5n + 2$. Take $3n$ and 2 from both sides: $10 − 2$.
```

```item CPP9B
prompt: Solve $20 − 3(x + 2) = 5$.
topics: minus-bracket
answer: type
calculator: no
slip: CPP9B1 | the 6 added | $−3 × 2$ is −6, so the 6 is taken away: $20 − 3x − 6 = 5$.
```
