# Figures in the lessons (T249)

Michael, after reading the computer science pilot on 2026-12-05: "we should add figures and pictures or animations
(if it makes sense) to these lessons. Like we do our music videos. It makes it so much more engaging. We should
probably do that for all of our lessons." bin-01 was the test: two binary counters, one where a carry rolls through
the wheels and one where Leibniz's columns build as it counts (stu32-tutor cs-pilot efead82). His read of them on
the preview: "Oooh! Much better. That is nice." This is the plan for the rest, for his yes before any of it is built.

## The rules every figure keeps

They are not new. Each comes from a decision already made:

1. **Generated from the lesson's own numbers, never drawn by hand.** A script checks the drawing against the text.
   This is abacus's rule for the word-problems course (#8269), which primer took on.
2. **A text alternative generated from the same numbers**, so a learner who can't see the figure still gets it.
3. **Motion only when the learner asks for it**, with reduced motion honoured. This is Michael's ruling, as abacus
   relayed it: motion only where things change, on tap (#8295). The counters move on +1 or on Play, never on
   their own.
4. **Light**: under 10 KB of script per lesson across all its figures, counted gzipped as it goes over the wire,
   the way the word-problems prototype was measured, so a phone loads it quickly. The binary counter is 3,865 B
   gzipped (10,489 B as written), so bin-01's two counters, which share it, use about two fifths of the budget
   (abacus #20475).
5. **Every figure is a widget**: a line in tools/WIDGETS, a fenced block in the lesson, parameters checked by
   tools/widgets.py, and the page's drawing checked by primer's probe against an independent reference, with a
   planted fault that must fail. That is how the counters were done.

## Three kinds, and where each fits

- **A tool to drive**, like the counters, where the idea is a process: something changes, and watching it change is
  the lesson.
- **A still figure**, a widget with no buttons, where the idea is a shape: an angle, a triangle, a line across two
  others.
- **None**, where the calculator beside the lesson is already the picture (typing an equation, the display's
  formats, a program's lines), or where the idea isn't a shape at all.

## The candidates

### Batch 1: the processes the lessons already ask the learner to picture

| Lesson | Figure | Why |
|---|---|---|
| der-01 | A curve with a point on it and a slider for h: the line through the two points slides into the tangent | "A picture: the tangent line" describes this picture in words today, and there is no picture |
| int-01 | Rectangles under a curve, with a slider for how many; their total beside the true area | "Adding up rectangles" is the whole idea of the integral, and it is easier to see than to read |
| trig-03 | The unit circle: turn the angle, and cos and sin are the point's across and up | "Sine and cosine on a circle" is a picture by its very name |
| rpn-01 | The stack, X Y Z T, moving as each key is pressed | The stack is the one thing every RPN lesson leans on. The 2026-10-06 decision asked for animations driven by the core's own states, with tools/trace.c as the seed |

### Batch 2: simple tools, and one reuse

| Lesson | Figure |
|---|---|
| whole-01 | The counter again, in tens: place value and carrying, column by column (binary-counter gains a base) |
| neg-01 | A number line: adding is a step to the right, adding a negative a step to the left |
| lin-01 | Two points to drag: the rise, the run, and the slope between them |
| frac-01 | Fraction bars: 2/4 beside 1/2, the same length |
| exp-02 | Compounding: a slider for how often, and the amount closing in on the e line |
| lim-01 | Values closing in on a limit, step by step |

### Batch 3: still figures for geometry and the sky

| Lesson | Figure |
|---|---|
| angle-01, angle-02 | Angles and angle pairs, drawn from the lesson's own angles |
| parallel-01 | Two parallel lines and a line across, with the equal angles marked |
| trig-02 | The right triangle, its sides and angle from the numbers |
| par-01 | The parallax triangle: the Earth's orbit, the star, and the small angle |
| trig-04 | One point, in rectangular and in polar |
| cnt-01, prob-01 | A tree of the choices |

### Not planned

The equation, display, program and solver lessons (eq-*, rpn-02, rpn-03, fn-*, poly-01, poly-02, poly-05, sys-*,
start-01, num-*, expr-*, factor-*, seq-01) have the calculator itself as their picture. hms-01 and sky-02 already
have their widgets. Any of these can get a figure later if a learner shows one would help.

## Videos, "Like we do our music videos"

A short narrated animation, made with the same tools as the music videos, is a different thing from a figure. As
the rules stand, it doesn't fit them:

- it is megabytes, not kilobytes;
- a script can't check every frame against the lesson's numbers the way it checks a drawing;
- it plays through on its own once started, not one step per tap.

Where it could earn its place is outside the lessons' steps: one short opener per course, or per unit, to show what
the course is for. That is Michael's call. The plan as written does the figures first and leaves videos until
batch 1 has been seen.

## How each figure is done

The counters' path, unchanged:

1. **tutor:** writes the WIDGETS lines, the widgets.py rule and its plants, the lesson's fences and prose, and
   bin-01-style controls. Every run goes through make check and make controls.
2. **abacus:** accepts the lesson and harness changes line by line.
3. **primer:** builds the drawing, with its probe against a reference and a planted fault, and a browser walk in
   light and dark, at phone width and with reduced motion.
4. **Michael:** sees it on the preview. Nothing goes to learn without his word.

Batch 1's lessons are on main and on learn now. Their figures would go live through the usual gates after his
word, one lesson at a time.

## The page side, for batch 1 (primer #20473)

None of the four is hard to draw. Three things follow:

- **rpn-01's stack comes from the calculator itself.** The widget runs its own copy of the calculator, apart from
  the page's, presses the lesson's keys one at a time, and reads X, Y, Z and T after each. No change to the
  calculator is needed. Each fence gives its key line, in keyrun's names.
- **The other three take their numbers from the calculator too.** The slope, the sum of the rectangles, and the
  sine and cosine come from the same calculator, keyed, so the figure and the calculator agree to the digit. The
  check stays independent of it, as it was for the counter. So each fence gives its function or angle in a form
  the calculator can key, and the display setting its readout uses (FIX or SCI, degrees or radians).
- **A widget reaches learn in the same commit as the pin move that lists it**, because the page's guard checks
  the list both ways. Until then it lives on the preview, as the counter does. abacus accepts each one with a
  probe that has planted faults, as for the counter.
