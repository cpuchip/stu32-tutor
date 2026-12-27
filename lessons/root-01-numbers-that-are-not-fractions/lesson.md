---
id: root-01
title: Numbers that are not fractions
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation prime prime-factorization fraction-is-division long-division sign-rules decimal-to-fraction endless-decimal fix-keeps multiply-decimals left-to-right expand-letter reciprocal-number zero-below multiply-sum
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Hesk
voices: story plain
---

# Numbers that are not fractions

<voice v="story">Behind the mill in Thornwick, Hesk stakes out a square plot for beans. It is to have an area of exactly 2 square metres.</voice><voice v="plain">You stake out a square plot for beans. It is to have an area of exactly 2 square metres.</voice>
How long is each side? An area is the length times the width, and here the two are equal. So you need a number that gives 2 when it is multiplied by itself. This lesson looks for that number, and finds that no
fraction will do.

## From before

```item RO1F1
prompt: Work out $1.3 × 1.3$.
topics: multiply-decimals
answer: type
calculator: no
slip: RO1F1A | one place too few | Tenths times tenths are hundredths: 169 hundredths.
```

```item RO1F2
prompt: Work out $−6 × (−6)$.
topics: sign-rules
answer: type
calculator: no
slip: RO1F2A | the sign kept | A negative times a negative is positive.
```

```item RO1F3
prompt: Break 24 into primes. How many times does 2 come in it?
operands: 24, 2
topics: prime-factorization
answer: type
calculator: no
working: none
slip: RO1F3A | stopped too soon | $24 = 4 × 6$, and both the 4 and the 6 break up further. Each 2 counts.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Squares

A square with sides of 3 metres has an area of $3 × 3 = 9$ square metres. A number times itself is called its **square**, and it is written with a small, raised 2: $3^{2} = 3 × 3 = 9$. You
say "3 squared". The raised 2 counts how many 3s are multiplied. It doesn't mean $3 × 2$.

$15^{2}$ is $15 × 15$, which is $150 + 75 = 225$:

```keys S01 entry=alg
15 × 15 ENTER
```

```keys S01 entry=rpn
15 ENTER 15 ×
```

The screen shows <disp v="S01">225.0000</disp>.

```item RO1T1
prompt: Work out $7^{2}$.
operands: 7
twin: S01
topics: squaring
answer: type
calculator: no
slip: RO1T1A | multiplied by 2 | The raised 2 says that two 7s are multiplied: $7 × 7$.
```

## Square roots

Now go the other way. A square has an area of 9 square metres. How long are its sides? 3 metres, because $3^{2} = 9$. The 3 is the **square root** of 9, written $\sqrt{9} = 3$. <entry e="alg">In ALG the √x key
comes before the number:</entry><entry e="rpn">In RPN the √x key comes after the number:</entry>

```keys A01 entry=alg
√x 9 ENTER
```

```keys A01 entry=rpn
9 √x
```

The screen shows <disp v="A01">3.0000</disp>. <entry e="alg">The line reads <disp v="A01" kind="line">SQRT(9)</disp>, short for the square root of 9. The key types both brackets, and you can press ENTER from inside them.</entry>

$−3 × (−3)$ is 9 too (neg-02). But the sign √ always means the root that isn't negative, so $\sqrt{9}$ is 3 and nothing else. And a negative number has no square root among the
numbers of this course: no number times itself is negative.

```item RO1T2
prompt: Work out $\sqrt{36}$.
operands: 36
twin: A01
topics: square-root-meaning
answer: type
calculator: no
slip: RO1T2A | halved | Half of 36 is 18, but $18 × 18$ is far more than 36. Which number times itself is 36?
```

## Between two whole numbers

20 is not the square of a whole number. But $4^{2} = 16$ and $5^{2} = 25$, so $\sqrt{20}$ lies between 4 and 5. Which one is it closer to? Try the number halfway: $4.5 × 4.5 = 20.25$, a little more than
20. So $\sqrt{20}$ is a little less than 4.5, and 4 is closer.

```keys B01 entry=alg
√x 20 ENTER
```

```keys B01 entry=rpn
20 √x
```

The screen shows <disp v="B01" e="alg">4.4721</disp><disp v="B01" e="rpn">≈4.4721</disp>.

```item RO1T3
prompt: Which whole number is $\sqrt{30}$ closest to?
operands: 30
twin: B01
topics: root-between
answer: type
calculator: no
working: none
slip: RO1T3A | halved | Half of 30 is 15, but $15 × 15$ is 225. Which squares lie on the two sides of 30?
```

## The side of the plot

The plot has an area of 2 square metres, so its side is $\sqrt{2}$ metres. $1^{2}$ is 1 and $2^{2}$ is 4, so the side lies between 1 and 2. Close in on it by hand:

| Side | Side times itself | |
|---|---|---|
| 1.4 | 1.96 | too small |
| 1.5 | 2.25 | too large |
| 1.41 | 1.9881 | too small |
| 1.42 | 2.0164 | too large |

Now ask the calculator:

```keys C01 entry=alg
√x 2 ENTER
```

```keys C01 entry=rpn
2 √x
```

The screen shows <disp v="C01" e="alg">1.4142</disp><disp v="C01" e="rpn">≈1.4142</disp>. Is that the number? Multiply 1.4142 by itself:

```keys C02 entry=alg
1.4142 × 1.4142 ENTER
```

```keys C02 entry=rpn
1.4142 ENTER 1.4142 ×
```

The screen shows <disp v="C02" e="alg">2.0000</disp><disp v="C02" e="rpn">≈2.0000</disp>. <entry e="alg">It looks as if we had found it.</entry><entry e="rpn">Have we found it? The ≈ warns that the number kept is not quite the one you see.</entry> Look at the last digits: $2 × 2 = 4$, so the full answer must end in a 4, far behind the point. The
screen shows four places and rounds the rest. Carrying on, ask for all the digits:

```keys C03 after=C02
GOLD DISP ALL
```

The screen shows <disp v="C03">1.99996164</disp>. That is close to 2, but it is not 2. Go back to four places:

```keys C04 after=C03
GOLD DISP FIX 4
```

The screen shows <disp v="C04" e="alg">2.0000</disp><disp v="C04" e="rpn">≈2.0000</disp> again.

```why
ask: Why can the screen show 2 with only zeros behind it, when the number isn't 2?
because: With FIX 4 the calculator shows four places and rounds. The number it keeps is less than 2 by a very small amount, too little to show in four places.
```

More digits don't help. Take any decimal between 1 and 2 that ends, and leave off any 0s at its end. Its last digit is then one of 1 to 9, and none of those times itself ends in 0. So the square always has something behind the
point, and it is never exactly 2.

## Rational and irrational

A number that can be written as a fraction, a whole number over a whole number that isn't 0, with or without a minus sign, is called **rational**. 3 is rational, since it is $\frac{3}{1}$. So are $−8$, and 0.25, which is $\frac{1}{4}$.

What does a fraction look like as a decimal? Divide the top by the bottom. Once you are past the point, you bring down only 0s, and each step leaves a remainder smaller than the bottom. So there are only so many
remainders. Either one of them is 0, and the decimal ends, or one comes back, and from there the digits repeat. So 0.3333…, with 3s for ever, is rational: it is $\frac{1}{3}$. A decimal that never ends can still be a fraction.

It works the other way round too: every decimal that ends or repeats is a fraction.

$\sqrt{2}$ is not a fraction. Its decimal never ends and never falls into a repeating pattern. Such a number is called **irrational**. $\sqrt{3}$ and $\sqrt{5}$ are irrational too. The square root of a whole number is either a whole
number, like $\sqrt{9}$, or irrational.

The side of the plot is exactly $\sqrt{2}$ metres long. But no fraction, and no decimal that ends, gives that length exactly. When you measure, you round: 1.41 metres.

## Why √2 is not a fraction

You can skip this part, but it is short, and it settles the matter for ever.

Suppose some fraction $\frac{a}{b}$, multiplied by itself, gave 2, with $a$ and $b$ whole numbers and neither of them 0. Then $\frac{a}{b} × \frac{a}{b} = 2$. Tops and bottoms multiplied, that is $\frac{a × a}{b × b} = 2$. Multiply both sides by $b × b$:

$a × a = 2 × b × b$

Break both sides into primes, and count the 2s. In $a × a$, every 2 in $a$ comes twice, so the number of 2s is even. (It may be none. None counts as even.) In $b × b$ it is even for the same reason. But on
the right there is one 2 more, so there the number is odd.

Both sides are the same number, and a number breaks into the same primes whichever way you start (factor-01). It can't have an even number of 2s and an odd number of 2s. So there is no such fraction.

## Exercises

By hand first, then check.

1. Work out $12^{2}$.
2. Work out $\sqrt{81}$.
3. Between which two whole numbers does $\sqrt{70}$ lie? Which is closer?
4. Rational or irrational: 0.125, $\sqrt{49}$, $\sqrt{7}$?

## Answers

1. $12 × 12 = 144$.

   ```keys E01 entry=alg
   12 × 12 ENTER
   ```

   ```keys E01 entry=rpn
   12 ENTER 12 ×
   ```

   The screen shows <disp v="E01">144.0000</disp>.

2. $9 × 9 = 81$, so it is 9.

   ```keys E02 entry=alg
   √x 81 ENTER
   ```

   ```keys E02 entry=rpn
   81 √x
   ```

   The screen shows <disp v="E02">9.0000</disp>.

3. $8^{2} = 64$ and $9^{2} = 81$, so between 8 and 9. Halfway, $8.5 × 8.5$ is 72.25, more than 70, so 8 is closer.

   ```keys E03 entry=alg
   √x 70 ENTER
   ```

   ```keys E03 entry=rpn
   70 √x
   ```

   The screen shows <disp v="E03" e="alg">8.3666</disp><disp v="E03" e="rpn">≈8.3666</disp>.

4. 0.125 ends, so it is rational: $\frac{1}{8}$. $\sqrt{49}$ is 7, so it is rational. $\sqrt{7}$ is irrational, since 7 is not the square of a whole number.

## Mixed review

```item RO1M1
prompt: Work out $9^{2}$.
operands: 9
topics: squaring
answer: type
calculator: no
slip: RO1M1A | multiplied by 2 | The raised 2 says that two 9s are multiplied: $9 × 9$.
```

```item RO1M2
prompt: Work out $0 ÷ 6$.
topics: zero-below
answer: type
calculator: no
slip: RO1M2A | the 0 taken as changing nothing | 6 is $0 + 6$. Here 0 is shared among 6: what times 6 is 0?
```

```item RO1M3
prompt: Work out $\sqrt{64}$.
operands: 64
topics: square-root-meaning
answer: type
calculator: no
slip: RO1M3A | halved | $32 × 32$ is far more than 64. Which number times itself is 64?
```

```item RO1M4
prompt: Work out $5 × 104$ in parts.
operands: 5, 104
topics: multiply-sum
answer: type
calculator: no
slip: RO1M4A | only the 100 multiplied | 104 is $100 + 4$, and the 5 multiplies both parts.
```

```item RO1M5
prompt: How many of these five numbers are irrational: 0.25, 3.14, 0.3333… (3s for ever), $\sqrt{4}$ and $\sqrt{5}$?
operands: 4, 5
topics: irrational
answer: type
calculator: no
working: none
slip: RO1M5A | one too many, often the repeating decimal | Only one of them is. 0.3333… repeats: it is $\frac{1}{3}$. $\sqrt{4}$ is 2. And 3.14 ends.
slip: RO1M5B | every root counted, and the repeating decimal | $\sqrt{4}$ is 2, a whole number, and 0.3333… is $\frac{1}{3}$.
```

## Checkpoint

Questions on the whole unit.

```item CPP8A
prompt: Work out $20 − 8 − 5$.
topics: left-to-right
answer: type
calculator: no
slip: CPP8A1 | the second pair first | Read from left to right: $20 − 8$ first, then take away the 5.
```

```item CPP8B
prompt: What do you multiply $\frac{2}{5}$ by to get 1? Give a decimal.
topics: reciprocal-number
answer: type
calculator: no
slip: CPP8B1 | the opposite | The opposite adds to $\frac{2}{5}$ to make 0. To multiply to 1, turn the fraction over.
slip: CPP8B2 | not turned over | $\frac{2}{5}$ as a decimal is 0.4. Turn the fraction over first: $\frac{5}{2}$.
```

```item CPP8C
prompt: Work out $5(x − 3)$ for $x = 20$.
operands: 5, 3, 20
topics: expand-letter
answer: type
calculator: no
slip: CPP8C1 | only the letter multiplied | The 5 multiplies all of $x − 3$. That is $5 × 17$, or $5 × 20 − 5 × 3$.
```

```item CPP8D
prompt: Which whole number is $\sqrt{50}$ closest to?
operands: 50
topics: root-between
answer: type
calculator: no
working: none
slip: CPP8D1 | halved | $25 × 25$ is far more than 50. Which squares lie on the two sides of 50?
```
