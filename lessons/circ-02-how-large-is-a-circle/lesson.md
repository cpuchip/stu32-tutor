---
id: circ-02
title: How large is a circle?
modes: STU
modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG
# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too
entries: alg rpn
requires: calc-setup calc-shift-keys calc-soft-keys calc-first-calculation calc-ans letter-and-numbers short-side straight-line-angles shared-factor area-squares parallelogram-area triangle-area trapezoid-area circle-parts pi-closer pi-one-number circumference diameter-from-circumference
status: draft prose (accuracy: lessons/ACCEPTED; not yet read by Michael; Gullhaven and its names are stand-ins, lore/WORLD.md)
setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
display: FIX 4
cast: Corwen
voices: story plain
---

# How large is a circle?

<voice v="story">Behind Gullhaven's lighthouse the grass has died. Corwen ties a rope of 5 metres to a post, walks round it, and marks a circle. Everything inside is to be sown again.</voice><voice v="plain">Somebody ties a rope of 5 metres to a post, walks round it, and marks a circle. Everything inside is to be sown with grass.</voice>
Grass seed is sold by the square metre. How many are there, if no square fits a circle?

## From before

```item CI2F1
prompt: The radius of a circle is 11 centimetres. Its circumference is how many times π centimetres?
topics: circumference
answer: type
calculator: no
slip: CI2F1A | the radius for the diameter | 11 is only from the centre to the edge. How long is the way across?
slip: CI2F1B | the radius times itself | The way round is π times the way across, and across is twice the radius.
```

```item CI2F2
prompt: The base of a triangle is 15 centimetres long, and its height is 6. How many square centimetres is its area?
operands: 15, 6
topics: triangle-area
answer: type
calculator: no
slip: CI2F2A | the half forgotten | That is the parallelogram made of two such triangles.
```

## Before you start

You need paper, something round to draw round, scissors, a pencil and a ruler.

```keys setup
BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4
```

## Between 2 and 4

Draw a circle with the radius $r$, and two lines through its centre that cross at a right angle.

Put a square round the circle, with its sides parallel to those lines. The lines cut it into four small squares, and each has sides of $r$. So its area is $4 × r × r$, and the circle is smaller.

Now join the four points where the lines meet the circle. That is a square too, standing on a corner. The lines cut it into four right triangles with short sides of $r$, and each is half of $r × r$. So its area is $2 × r × r$, and the circle is larger.

So a circle's area lies between 2 and 4 times $r × r$. How many times is it exactly?

## Slices

**Make it.** Draw a circle, cut it out, and fold it in half, again in half, and once more. Cut along the folds, and you have 8 slices. Lay them side by side, one with its point up, the next with its point down. Or do it here, with more of them:

```widget W01 slices
count: 12
step: 0
move: on
```

It looks almost like a parallelogram. The more slices, the less its long edges are curved. Its height comes close to $r$. And each long edge is made of half of the circle's edge, so it is $π × r$ long. That would make an area of $π × r × r$.

But "almost" is no reason. Can it be shut in, like the way round?

## Shut in between triangles

Take an outer polygon, as in [Round and across](lesson:circ-01). Join its corners to the centre, and it falls into triangles, each with a side of the polygon as its base. The polygon was enlarged until the middles of its sides reached the circle. The line from the centre to such a middle is $r$ long, and it meets the side at a right angle, because the triangle's two other sides are equal. So the height of every triangle is exactly $r$. Each is half of its base times $r$, and all together they are half of the polygon's way round, times $r$.

Now take the inner polygon. It falls into triangles too. But their bases are shorter, and their heights are a little less than $r$, like OM in the last lesson.

```widget W02 polygon-circle
sides: 12
with: spokes
marks: names
move: off
```

The circle lies between the two. With more and more sides, both ways round come as close as you like to the circumference, $2 × π × r$, and the inner heights as close as you like to $r$. So both areas come as close as you like to half of $2 × π × r$, times $r$. Half of $2 × π × r$ is $π × r$, so that is $π × r × r$: π times the square on the radius. There is no room for another number between them, so this is the area of the circle. It fits, because π lies between 2 and 4. For the grass, the radius is 5:

```keys A01 entry=alg
GOLD π × 5 × 5 ENTER
```

```keys A01 entry=rpn
GOLD π 5 × 5 ×
```

The screen shows <disp v="A01" e="alg">78.5398</disp><disp v="A01" e="rpn">≈78.5398</disp>. That is a little more than 78.5 square metres. It fits between the two squares: the one outside has $4 × 25 = 100$, and the one inside $2 × 25 = 50$.

```why
ask: Why does the radius stand twice in the area, and only once in the way round?
because: The area is half of the way round, times the height of the triangles. The radius is in the way round already, and the height is the radius once more.
```

```item CI2T1
prompt: The radius of a circle is 9 centimetres. Its area is how many times π square centimetres?
twin: A01
topics: circle-area
answer: type
calculator: no
slip: CI2T1A | the circumference | That is the way round, 2 times 9. The area is π times the square on the radius.
slip: CI2T1B | the diameter for the radius | You squared the way across. The area is π times the square on the radius.
```

## One large or two small?

One large pizza is 30 centimetres across. A small one is 20. Which is more to eat, the large one or two small ones? The radius is half of the way across:

```keys B01 entry=alg
GOLD π × 15 × 15 ENTER
```

```keys B01 entry=rpn
GOLD π 15 × 15 ×
```

The screen shows <disp v="B01" e="alg">706.8583</disp><disp v="B01" e="rpn">≈706.8583</disp>. And two with a radius of 10:

```keys B02 entry=alg
2 × GOLD π × 10 × 10 ENTER
```

```keys B02 entry=rpn
2 GOLD π × 10 × 10 ×
```

The screen shows <disp v="B02" e="alg">628.3185</disp><disp v="B02" e="rpn">≈628.3185</disp>. The one large pizza is more than the two small ones, because the radius counts twice: $r × r$. If it is twice as long, the area is 4 times as large.

```item CI2T2
prompt: One circle has a radius 3 times as long as another. How many times as large is its area?
twin: B02
topics: circle-area-scale
answer: type
calculator: no
slip: CI2T2A | the length and not the area | The way round is 3 times as long. In the area the radius counts twice.
slip: CI2T2B | added | The radius is multiplied by itself, so the 3 is too.
```

## A ring

A round pond has a radius of 3 metres. With the path round it, the radius is 5. How large is the path? Take the small circle away from the large one. Both have π in them, so you can take it out, as you took a number out of brackets:

```keys C01 entry=alg
GOLD π × () 5 × 5 − 3 × 3 ▶ ENTER
```

```keys C01 entry=rpn
5 ENTER 5 × 3 ENTER 3 × − GOLD π ×
```

The screen shows <disp v="C01" e="alg">50.2655</disp><disp v="C01" e="rpn">≈50.2655</disp>. That is $25 − 9 = 16$ times π. You can't take 3 from 5 first: a circle with a radius of 2 has only 4 times π.

```item CI2T3
prompt: A ring lies between two circles with the same centre. Their radii are 8 and 5 centimetres. The ring's area is how many times π square centimetres?
operands: 8, 5
twin: C01
topics: ring-area
answer: type
calculator: no
slip: CI2T3A | the radii subtracted first | That is a circle with a radius of 3. Work out both circles, and then take one from the other.
slip: CI2T3B | added | The ring is what is left of the large circle. Take the small one away.
```

## Back to the radius

Say the seed is enough for 50 square metres. How long must the rope be? Undo the steps: divide by π, and you have $r × r$. Then take the root:

```keys D01 entry=alg
√x 50 ÷ GOLD π ENTER
```

```keys D01 entry=rpn
50 GOLD π ÷ √x
```

The screen shows <disp v="D01" e="alg">3.9894</disp><disp v="D01" e="rpn">≈3.9894</disp>, so almost 4 metres. Check it forwards: $π × 4 × 4$ is 16 times π, a little more than 50.

```item CI2T4
prompt: The area of a circle is 144 times π square centimetres. How many centimetres long is its diameter?
twin: D01
topics: radius-from-area
answer: type
calculator: no
slip: CI2T4A | the radius for the diameter | That is from the centre to the edge. How long is the way across?
slip: CI2T4B | halved, and no root | 144 is the radius times itself. Which number times itself is 144?
```

## Exercises

1. A round table is 1.2 metres across. How many square metres is it?
2. A rope is 20 metres long. Laid out as a square, it goes round 25 square metres. How many does it go round as a circle?
3. A window is half of a circle, and it is 3 metres wide at the bottom. How many square metres is it?

## Answers

1. The radius is 0.6 metres:

   ```keys E01 entry=alg
   GOLD π × 0.6 × 0.6 ENTER
   ```

   ```keys E01 entry=rpn
   GOLD π 0.6 × 0.6 ×
   ```

   The screen shows <disp v="E01" e="alg">1.1310</disp><disp v="E01" e="rpn">≈1.1310</disp>, so about 1.13 square metres.

2. First the radius. The way round is $2 × π × r$, so divide by $2 × π$:

   ```keys E02 entry=alg
   20 ÷ () 2 × GOLD π ▶ ENTER
   ```

   ```keys E02 entry=rpn
   20 ENTER 2 GOLD π × ÷
   ```

   The screen shows <disp v="E02" e="alg">3.1831</disp><disp v="E02" e="rpn">≈3.1831</disp>. Now the area:

   ```keys E03 entry=alg after=E02
   GOLD π × GOLD LASTx × GOLD LASTx ENTER
   ```

   ```keys E03 entry=rpn after=E02
   ENTER × GOLD π ×
   ```

   The screen shows <disp v="E03" e="alg">31.8310</disp><disp v="E03" e="rpn">≈31.8310</disp>. That is almost 7 square metres more than the square, with the same rope. No figure with the same way round holds more than the circle. (That can be proved, but it is hard.)

3. The radius is 1.5 metres. Take half of the circle:

   ```keys E04 entry=alg
   GOLD π × 1.5 × 1.5 ÷ 2 ENTER
   ```

   ```keys E04 entry=rpn
   GOLD π 1.5 × 1.5 × 2 ÷
   ```

   The screen shows <disp v="E04" e="alg">3.5343</disp><disp v="E04" e="rpn">≈3.5343</disp>, so about 3.53 square metres.

## Mixed review

```item CI2M1
prompt: The circumference of a circle is 26 times π centimetres. How many centimetres long is its radius?
topics: diameter-from-circumference
answer: type
calculator: no
slip: CI2M1A | the diameter for the radius | That is the way across. The radius is half of it.
slip: CI2M1B | doubled | The way round is π times the way across. So across is less than the way round, and the radius is less again.
```

```item CI2M2
prompt: The parallel sides of a trapezoid are 6 and 11 centimetres, and it is 4 centimetres high. How many square centimetres is its area?
operands: 6, 11, 4
topics: trapezoid-area
answer: type
calculator: no
slip: CI2M2A | the half forgotten | That is the parallelogram made of two such trapezoids.
slip: CI2M2B | the parallel sides multiplied | The two parallel sides lie end to end, so add them. Then multiply by the height, and take half.
slip: CI2M2C | the brackets forgotten | Add the two parallel sides first. The height goes with both of them.
```

```item CI2M3
prompt: The hypotenuse of a right triangle is 37 centimetres long, and one short side is 12. How many centimetres long is the other?
operands: 37, 12
topics: short-side
answer: type
calculator: no
slip: CI2M3A | the sides subtracted | The rule is about the squares of the sides, $1369 − 144$, and then asks for the root.
slip: CI2M3B | the root forgotten | That is the area of the square on the missing side. Which number times itself is that?
```

```item CI2M4
prompt: Two lines cross, and one of the angles is 127°. How many degrees is the angle beside it?
topics: straight-line-angles
answer: type
calculator: no
slip: CI2M4A | taken as equal | The angle opposite is equal. The one beside it makes a straight line with it, and that is 180°.
```
