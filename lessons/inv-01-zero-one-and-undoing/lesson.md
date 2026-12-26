---
id: inv-01
title: 0, 1 and undoing
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation equation undoing equivalent-fractions fraction-is-division multiply-fractions divide-fractions negative-number add-negatives sign-rules multiply-sum proportion round-once
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
---

# 0, 1 and undoing

Two numbers do nothing at all, each in its own way: 0 when you add it, and 1 when you multiply by it. That sounds too simple to be worth a
lesson. But every equation you solve by undoing goes through one of them, or both.

## From before

```item IV1F1
prompt: Solve $n − 8 = 15$ by undoing.
topics: undoing
answer: type
calculator: no
slip: IV1F1A | took away 8 again | The rule took 8 away. Undo that by adding 8.
```

```item IV1F2
prompt: Work out $\frac{2}{3} × \frac{3}{5}$, as a decimal.
topics: multiply-fractions
answer: type
calculator: no
slip: IV1F2A | added the tops and the bottoms | Tops times tops, and bottoms times bottoms: $\frac{6}{15}$, which is $\frac{2}{5}$.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## The numbers that change nothing

$7 + 0$ is 7, and $7 × 1$ is 7. That holds for every number: adding 0 changes nothing, and multiplying by 1 changes nothing. You will hear 0 called the **identity** for adding,
and 1 the identity for multiplying.

You have used the 1 already. $\frac{2}{3} = \frac{10}{15}$, because $\frac{2}{3}$ was multiplied by $\frac{5}{5}$, and $\frac{5}{5}$ is 1 (frac-01).

## Opposites add to 0

The opposite of 7 is −7, and the opposite of −3 is 3. They lie equally far from 0 on the number line, on its two sides. A number and its opposite always add to 0:

```keys A01 entry=alg
7 + 7 +/− ENTER
```

```keys A01 entry=rpn
7 ENTER 7 +/− +
```

The screen shows <disp v="A01">0.0000</disp>. The opposite of 0 is 0 itself.

```item IV1T1
prompt: What is the opposite of −12?
twin: A01
topics: opposite-number
answer: type
calculator: no
working: none
slip: IV1T1A | the same number again | The opposite lies on the other side of 0. Which number adds to −12 to make 0?
```

(In expr-02, "opposite" was about steps: their order, and what undoes them. Here it is the opposite of a number.)

## Reciprocals multiply to 1

The number that multiplies 8 to give 1 is $\frac{1}{8}$, since eight eighths are one whole. $\frac{1}{8}$ is the **reciprocal** of 8, and 8 is the reciprocal of $\frac{1}{8}$.
The calculator has the 1/x key for it. <entry e="alg">In ALG you press it before the number:</entry><entry e="rpn">In RPN it comes after the number:</entry>

```keys B01 entry=alg
1/x 8 ENTER
```

```keys B01 entry=rpn
8 1/x
```

The screen shows <disp v="B01">0.1250</disp>, which is $\frac{1}{8}$ as a decimal. <entry e="alg">The line reads <disp v="B01" kind="line">INV(8)</disp>, the calculator's way to write it. The key types both brackets, and you can press ENTER from inside them.</entry> Carrying on, multiply it by 8:

```keys B02 entry=alg after=B01
× 8 ENTER
```

```keys B02 entry=rpn after=B01
8 ×
```

The screen shows <disp v="B02">1.0000</disp>.

```item IV1T2
prompt: What is the reciprocal of 5, as a decimal?
twin: B01
topics: reciprocal-number
answer: type
calculator: no
slip: IV1T2A | the opposite | $5 × (−5)$ is −25. The reciprocal multiplies 5 to give 1.
slip: IV1T2B | the same number again | $5 × 5$ is 25. The reciprocal multiplies 5 to give 1: $\frac{1}{5}$.
```

For a fraction, turn it over: $\frac{2}{3} × \frac{3}{2} = \frac{6}{6} = 1$, so the reciprocal of $\frac{2}{3}$ is $\frac{3}{2}$. This is the flipped fraction of frac-03: dividing by a
fraction is multiplying by its reciprocal.

The same is true for a whole number: dividing by 8 is multiplying by $\frac{1}{8}$. That is why $5 ÷ 8 × 12$ and $5 × 12 ÷ 8$ give the same number. Written with × alone, the numbers may change places (order-01).

A reciprocal keeps the sign: the reciprocal of −4 is $−\frac{1}{4}$, because a negative times a negative is positive.

## Undoing makes a 0, and then a 1

At first you undid steps on the number at the right alone. Then, in a proportion, you multiplied both sides (prop-01). Every step can be done to both sides: when two things are equal, they stay equal if you do the same to both. Solve $4n + 6 = 26$ that way.

- Take away 6 on both sides. On the left, $6 − 6$ is 0, and adding 0 changes nothing. What is left is $4n = 20$.
- Divide both sides by 4. On the left, $4 ÷ 4$ is 1, and $1n$ is just $n$. What is left is $n = 5$.

Taking away 6 is adding its opposite, and dividing by 4 is multiplying by its reciprocal. So undoing makes a 0 where there was something added, and a 1 where
there was something multiplied.

That helps when the number before the letter is a fraction. In $\frac{2}{3} × n = 10$, multiply both sides by the reciprocal, $\frac{3}{2}$. On the left that makes $1n$. On the
right it is $10 × \frac{3}{2}$, which is $30 ÷ 2 = 15$.

```keys C01 entry=alg
10 × 3 ÷ 2 ENTER
```

```keys C01 entry=rpn
10 ENTER 3 × 2 ÷
```

The screen shows <disp v="C01">15.0000</disp>. Put it back to check: two thirds of 15 is 10.

```item IV1T4
prompt: Solve $\frac{3}{4} × n = 6$.
twin: C01
operands: 3, 4, 6
topics: undo-fraction
answer: type
calculator: no
slip: IV1T4A | multiplied by the same fraction | That gives $\frac{9}{16}$ of $n$ on the left. Multiply by the reciprocal, $\frac{4}{3}$, and it is $1n$.
```

## Dividing by 0

Every number but one has a reciprocal. For 0 you would need a number that multiplies 0 to give 1. But anything times 0 is 0, so there is none.

That is why you can't divide by 0. The division $5 ÷ 0$ asks: what times 0 is 5? No number is.

```keys D01 entry=alg
5 ÷ 0 ENTER
```

```keys D01 entry=rpn
5 ENTER 0 ÷
```

The screen shows <disp v="D01" kind="message">DIVIDE BY 0</disp>. <entry e="alg">Press C twice, once for the message and once for the line.</entry><entry e="rpn">Press C to clear the message.</entry> The other way round there is no
trouble. $0 ÷ 5$ asks what times 5 is 0, and that is 0:

```keys D02 entry=alg after=D01
C C 0 ÷ 5 ENTER
```

```keys D02 entry=rpn after=D01
C 0 ENTER 5 ÷
```

The screen shows <disp v="D02">0.0000</disp>.

$0 ÷ 0$ has no answer either, for a different reason. What times 0 is 0? Every number is, so there is no single one to call the answer. The calculator says DIVIDE BY 0 there too.

```item IV1T5
prompt: Work out $0 ÷ 8$.
twin: D02
topics: zero-below
answer: type
calculator: no
slip: IV1T5A | the 0 taken as changing nothing | 8 is $0 + 8$. Here 0 is shared among 8: what times 8 is 0?
```

## Exercises

By hand first, then check.

1. What is the opposite of 6, and what is the opposite of −6?
2. What is the reciprocal of 4, as a decimal? And the reciprocal of $\frac{5}{2}$?
3. Solve $\frac{3}{5} × n = 12$.
4. Which of these has no answer: $0 ÷ 7$, $7 ÷ 0$, $7 − 7$?

## Answers

1. The opposite of 6 is −6, and the opposite of −6 is 6.
2. The reciprocal of 4 is $\frac{1}{4}$, which is 0.25.

   ```keys E01 entry=alg
   1/x 4 ENTER
   ```

   ```keys E01 entry=rpn
   4 1/x
   ```

   The screen shows <disp v="E01">0.2500</disp>. The reciprocal of $\frac{5}{2}$ is $\frac{2}{5}$, which is 0.4.

   ```keys E02 entry=alg
   2 ÷ 5 ENTER
   ```

   ```keys E02 entry=rpn
   2 ENTER 5 ÷
   ```

   The screen shows <disp v="E02">0.4000</disp>.

3. Multiply both sides by $\frac{5}{3}$: $12 × 5 = 60$, and $60 ÷ 3 = 20$.

   ```keys E03 entry=alg
   12 × 5 ÷ 3 ENTER
   ```

   ```keys E03 entry=rpn
   12 ENTER 5 × 3 ÷
   ```

   The screen shows <disp v="E03">20.0000</disp>.

4. $7 ÷ 0$. The other two are both 0.

## Mixed review

```item IV1M1
prompt: Which number adds to −9 to make 0?
topics: opposite-number
answer: type
calculator: no
working: none
slip: IV1M1A | the same number again | $−9 + (−9)$ is −18. You need the number on the other side of 0.
```

```item IV1M2
prompt: Work out $7 × 103$ in parts.
operands: 7, 103
topics: multiply-sum
answer: type
calculator: no
slip: IV1M2A | only the 100 multiplied | 103 is $100 + 3$, and the 7 multiplies both parts.
```

```item IV1M5
prompt: Round 7.0349 to two decimal places.
topics: round-once
answer: type
calculator: no
working: none
slip: IV1M5A | rounded twice | Look only at the digit after the 3, a 4: it rounds down.
```

```item IV1M3
prompt: What do you multiply $\frac{5}{8}$ by to get 1? Give a decimal.
topics: reciprocal-number
answer: type
calculator: no
slip: IV1M3A | the opposite | $−\frac{5}{8}$ adds to $\frac{5}{8}$ to make 0. To multiply to 1, turn the fraction over.
slip: IV1M3B | not turned over | $\frac{5}{8}$ as a decimal is 0.625. Turn the fraction over first: $\frac{8}{5}$.
```

```item IV1M4
prompt: Solve $2n + 7 = 31$ by undoing.
topics: undoing
answer: type
calculator: no
slip: IV1M4A | added the 7 | The rule added 7. Undo that by taking 7 away, so that a 0 is left there.
```
