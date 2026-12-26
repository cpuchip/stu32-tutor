---
id: dist-01
title: Multiplying a sum
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation partial-products multiply-first variable algebraic-expression evaluating store-letter undoing any-order-add what-percent
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Thornwick and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Maren
voices: story plain
---

# Multiplying a sum

<voice v="story">For the harvest supper in Thornwick, Maren bakes 6 trays of rolls, with 98 rolls on each.</voice><voice v="plain">A bakery makes 6 trays of rolls, with 98 rolls on each.</voice>
How many rolls is that? $6 × 98$ looks like work, but 98 is almost 100. This lesson uses that, and then does the same with a letter in
place of a number.

## From before

```item DS1F1
prompt: Work out $7 × 14$ in parts.
topics: partial-products
answer: type
calculator: no
slip: DS1F1A | only the 10 multiplied | Both parts are multiplied: $7 × 10$, and then $7 × 4$.
```

```item DS1F2
prompt: Evaluate $3n + 5$ when $n = 7$.
operands: 3, 5, 7
topics: evaluating
answer: type
calculator: no
slip: DS1F2A | added before multiplying | $3n$ means 3 times $n$: $3 × 7$ first, then 5 more.
```

## Before you start

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Every part gets multiplied

98 is $100 − 2$. Six trays of 100 would be 600 rolls. But each tray is 2 rolls short, and there are 6 trays, so take away $6 × 2 = 12$:

$6 × (100 − 2) = 6 × 100 − 6 × 2 = 588$

First as it stands on the left:

```keys A01 entry=alg
6 × () 100 − 2 ▶ ENTER
```

```keys A01 entry=rpn
6 ENTER 100 ENTER 2 − ×
```

The screen shows <disp v="A01">588.0000</disp>. Then as it stands on the right:

```keys A02 entry=alg
6 × 100 − 6 × 2 ENTER
```

```keys A02 entry=rpn
6 ENTER 100 × 6 ENTER 2 × −
```

The screen shows <disp v="A02">588.0000</disp>.

This is the **distributive** rule: when numbers in brackets are added or taken away, and the whole bracket is multiplied, every one of them gets multiplied. You have used it since whole-02, where
$46 × 23$ was $46 × 20 + 46 × 3$.

```item DS1T1
prompt: Work out $4 × 97$, using 100.
operands: 4, 97
twin: A02
topics: multiply-sum
answer: type
calculator: no
slip: DS1T1A | the 3 taken away once | 97 is $100 − 3$, and there are 4 of them. Take away $4 × 3$.
```

The usual slip is to multiply only the first part:

```keys A03 entry=alg
6 × 100 − 2 ENTER
```

```keys A03 entry=rpn
6 ENTER 100 × 2 −
```

The screen shows <disp v="A03">598.0000</disp>: 10 rolls too many.

```why
ask: Why is $6 × 100 − 2$ too many?
because: It takes 2 rolls off one tray only. Every one of the 6 trays is 2 rolls short of 100.
```

## Backwards: a number they share

Read the rule from right to left, and it saves work in another way. In $8 × 17 + 8 × 3$ both multiplications have the same number, 8. That is 17 eights and 3 more
eights, 20 eights in all:

$8 × 17 + 8 × 3 = 8 × (17 + 3) = 8 × 20 = 160$

```keys B01 entry=alg
8 × 17 + 8 × 3 ENTER
```

```keys B01 entry=rpn
8 ENTER 17 × 8 ENTER 3 × +
```

The screen shows <disp v="B01">160.0000</disp>.

```item DS1T2
prompt: Work out $7 × 36 + 7 × 4$.
twin: B01
topics: shared-factor
answer: type
calculator: no
slip: DS1T2A | the 7s added too | There are 36 sevens and 4 more sevens. That is 40 sevens, not 40 fourteens.
```

## With a letter

The rule holds for every number, so it holds for a letter. In $4(x + 3)$ the × is left out, as in $4x$: it means 4 times all of $x + 3$. Multiply
every part:

$4(x + 3) = 4x + 12$

Try it with a number. Store 5 under X (X is on the 6 key):<entry e="rpn"> This X is a letter to store under, like N. It isn't the level X of the stack, though they share a name.</entry>

```keys C01
5 STO X
```

The screen shows <disp v="C01">5.0000</disp>. Carrying on, the left side:

```keys C02 entry=alg after=C01
4 × () RCL X + 3 ▶ ENTER
```

```keys C02 entry=rpn after=C01
4 ENTER RCL X 3 + ×
```

The screen shows <disp v="C02">32.0000</disp>. Carrying on, the right side:

```keys C03 entry=alg after=C02
4 × RCL X + 12 ENTER
```

```keys C03 entry=rpn after=C02
4 ENTER RCL X × 12 +
```

The screen shows <disp v="C03">32.0000</disp> again.

```item DS1T3
prompt: $6(x + 2)$ is the same as $6x$ plus which number?
operands: 6, 2
twin: C03
topics: expand-letter
answer: type
calculator: no
slip: DS1T3A | only the letter multiplied | The 6 multiplies every part, the 2 as well.
slip: DS1T3B | added instead | The 6 multiplies the 2. It isn't added to it.
```

Now the slip, with only the $x$ multiplied:

```keys C04 entry=alg after=C03
4 × RCL X + 3 ENTER
```

```keys C04 entry=rpn after=C03
4 ENTER RCL X × 3 +
```

The screen shows <disp v="C04">23.0000</disp>, so $4x + 3$ is not the same as $4(x + 3)$.

One number is enough to show that two expressions are different. It is not enough to show that they are always the same: the rule does that.

## Putting like terms together

What is $3x + 5x$? Three of something and five more of the same thing are eight of it: $8x$. It is the rule read backwards, with $x$ as the number they share:
$3x + 5x = (3 + 5)x$. Pieces like $3x$ and $5x$, a number times the same letter, are called like terms.

Try it with 4 under X:

```keys D01
4 STO X
```

The screen shows <disp v="D01">4.0000</disp>. Carrying on, $3x + 5x$:

```keys D02 entry=alg after=D01
3 × RCL X + 5 × RCL X ENTER
```

```keys D02 entry=rpn after=D01
3 ENTER RCL X × 5 ENTER RCL X × +
```

The screen shows <disp v="D02">32.0000</disp>, and $8 × 4$ is 32 as well.

```item DS1T4
prompt: What is $2x + 7x$ when $x = 3$?
operands: 2, 7, 3
twin: D02
topics: like-terms
answer: type
calculator: no
slip: DS1T4A | multiplied everything | Two of something and seven more of it are nine of it: $9x$. Nothing multiplies the 2 by the 7.
slip: DS1T4B | the second letter dropped | The 7 stands before an $x$ too: $7x$ is $7 × 3$.
```

A letter alone is one of it: $x$ is $1x$. So $3x + x$ is $4x$, not $3x$.

$3x + 5$ can't be put together. The 5 is just 5, not five of $x$. Carrying on, with 4 still under X:

```keys D03 entry=alg after=D02
3 × RCL X + 5 ENTER
```

```keys D03 entry=rpn after=D02
3 ENTER RCL X × 5 +
```

The screen shows <disp v="D03">17.0000</disp>, not the 32 of $8x$.

## Exercises

By hand first, then check.

1. Work out $9 × 99$.
2. Work out $12 × 46 + 12 × 4$.
3. Write $5(x + 7)$ without brackets. Then work out both for $x = 2$.
4. Put the like terms together in $7x + x + 2$. What is it for $x = 10$?

## Answers

1. $9 × 100 − 9 × 1 = 900 − 9 = 891$.

   ```keys E01 entry=alg
   9 × 99 ENTER
   ```

   ```keys E01 entry=rpn
   9 ENTER 99 ×
   ```

   The screen shows <disp v="E01">891.0000</disp>.

2. $12 × (46 + 4) = 12 × 50 = 600$.

   ```keys E02 entry=alg
   12 × 46 + 12 × 4 ENTER
   ```

   ```keys E02 entry=rpn
   12 ENTER 46 × 12 ENTER 4 × +
   ```

   The screen shows <disp v="E02">600.0000</disp>.

3. $5x + 35$. For $x = 2$, $5 × (2 + 7)$ is $5 × 9 = 45$, and $5 × 2 + 35$ is $10 + 35 = 45$ too.

   ```keys E03 entry=alg
   5 × () 2 + 7 ▶ ENTER
   ```

   ```keys E03 entry=rpn
   5 ENTER 2 ENTER 7 + ×
   ```

   The screen shows <disp v="E03">45.0000</disp>.

4. $7x + x$ is $8x$, so it is $8x + 2$. The 2 stays alone. For $x = 10$ that is $80 + 2 = 82$.

   ```keys E04 entry=alg
   7 × 10 + 10 + 2 ENTER
   ```

   ```keys E04 entry=rpn
   7 ENTER 10 × 10 + 2 +
   ```

   The screen shows <disp v="E04">82.0000</disp>.

## Mixed review

```item DS1M1
prompt: Work out $3 × 205$ in parts.
operands: 3, 205
topics: multiply-sum
answer: type
calculator: no
slip: DS1M1A | only the 200 multiplied | 205 is $200 + 5$, and the 3 multiplies both parts.
```

```item DS1M2
prompt: Work out $62 + 19 + 38$.
topics: any-order-add
answer: type
calculator: no
slip: DS1M2A | a carry lost | $62 + 38$ is 100, not 90: the 2 and the 8 make another ten.
```

```item DS1M6
prompt: 12 is what percent of 48?
topics: what-percent
answer: type
calculator: no
slip: DS1M6A | the whole divided by the part | The number after "of" is the whole, and it goes at the bottom: $\frac{12}{48}$.
```

```item DS1M3
prompt: What is $4x + 9x$ when $x = 2$?
operands: 4, 9, 2
topics: like-terms
answer: type
calculator: no
slip: DS1M3A | the second letter dropped | The 9 stands before an $x$ too: $9x$ is $9 × 2$.
```

```item DS1M4
prompt: Solve $5n − 4 = 26$ by undoing.
topics: undoing
answer: type
calculator: no
slip: DS1M4A | took away 4 | The rule took 4 away. Undo that by adding it back: $26 + 4$, and then divide by 5.
```

```item DS1M5
prompt: Put $6x + x$ together. Which number stands before the $x$?
operands: 6
topics: like-terms
answer: type
calculator: no
slip: DS1M5A | the single letter not counted | $x$ alone is $1x$. Six of them and one more.
```
