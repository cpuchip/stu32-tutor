# Equations on their own lines, numbered, listed, and a student's sheet (PROPOSAL, with primer)

**Status:** Michael chose "All three as recommended" on A224 (T305, 2026-12-11). Step 1 (§8) is built on this
branch: the fence's id and name, aligned rows, `<eq ref>`, check.py's rules with their plants, tools/equations.py's
export, and der-01 and trig-02 as the first two. It waits for abacus's read. A widget fence's `eq:` line (§3.3) comes
with primer's page, when a figure first needs one. The page side (numbers drawn, links, listings, the sheet) is
primer's.

Michael opened T305 from der-01 on his phone, where a paragraph runs five equations inline (his screenshot, "The speed
at every moment"):

> Lots of equations in texts maybe needs to be latex or typst, like in a text book to make it easier to read and
> reference equations.
>
> If equations are labeled (##) or something the figures and later text can reference back or hyperlinks back.
>
> (##) or (abc.##) should be self consistent within a course I think. And maybe a global id unique across our lesson
>
> Then we could make 2 things
> 1. An equations listing for a course and or lesson
> 2. A student equations cheat sheet the can use / modify /add their own too that they can "pull out" and use any
> time like a student may get to creat and keep to study and to use on a test. Custom lables and organize too.

(Michael, T305, 2026-12-11, quoted as written.)

## 1. What there is now

- **The maths markup** (docs/proposals/maths-markup.md, docs/lesson-format.md "Maths") is KaTeX: TeX inside `$…$`.
  check.py reads every span back to plain text over a closed list of commands, refuses anything else, and has
  plants in rpn-01's and whole-01's sets.
- **A display equation already exists in the format:** a ```` ```math ```` fence holding one equation on one line.
  No lesson uses one, so every equation is inline. That is why der-01's working wraps mid-expression on a phone.
- **Nothing is numbered**, nothing refers to an equation, and there is no listing.

## 2. LaTeX or Typst: TeX, through the KaTeX we already have

- **TeX.** All 62 lessons are already written in it, and check.py's closed list and plants read it. KaTeX is
  vendored in the page and renders without a server.
- **Typst can render in a browser** (typst.ts). But its docs say the renderer alone "will take 350 KB network
  bandwidth", and "it will take 12MB (7.62 MB wasm and 4.42 MB fonts) to run a compiler"
  (https://myriad-dreamin.github.io/typst.ts/cookery/get-started.html, read 2026-12-11). The sheet (§6) needs a
  compiler on the page, because a student types their own equations. Typst would also be a second maths language
  beside the one every lesson and check uses.
- **What KaTeX can't do, we do.** KaTeX has `\tag` on rows of `align` and `gather`, but its supported-functions
  page (https://katex.org/docs/supported.html, read 2026-12-11) doesn't list `\label`, `\ref` or `\eqref`. So numbers and references are ours: the lesson names each
  equation, our tools work out its number, and the page draws the number and the links as ordinary HTML. No TeX
  numbering command joins the closed list.

## 3. The format

### 3.1 A numbered equation

A ```` ```math ```` fence takes an id and a name on its opening line, the way a keys or widget fence takes its id:

    ```math derivative-from-average name="the speed at time a, from the average"
    \frac{d(a + h) − d(a)}{h} = 4a + 2h
    ```

- **The id** (`derivative-from-average`) is written by the author: lower-case words joined by hyphens, unique
  across all the lessons. This is the "global id unique across our lesson". It never changes when lessons are
  reordered or equations are added, so a link to it never breaks. check.py refuses a repeated id anywhere in the
  tree.
- **The shown number** is worked out, never written. It is the equation's place among the lesson's numbered
  equations. Its form is Michael's choice (§7, choice 1); for example (2) inside der-01 and (der-01.2) everywhere
  else. Adding an equation renumbers only the ones after it in that lesson, and every reference follows, because
  references name the id.
- **The name** is plain words, shown in the listings and on the sheet. A numbered equation must have one.
- **A fence with no id** is an unnumbered display: working set out on its own line, not a result to keep.

### 3.2 Working on several lines (widens the closed list)

der-01's working reads best as aligned steps. The only additions, and only inside a ```` ```math ```` fence:

    ```math
    \begin{aligned}
    d(a + h) − d(a) &= 2(a + h)^{2} − 2a^{2} \\
    &= 2a^{2} + 4ah + 2h^{2} − 2a^{2} \\
    &= 4ah + 2h^{2}
    \end{aligned}
    ```

- The list gains `\begin{aligned}`, `\end{aligned}`, `&` and `\\`.
- The fence may now hold one row per line, but only inside `aligned`.
- maths_text reads each row as its own line of plain text, so the number checks (the why rule, the voices rule)
  read each step as written.
- check.py refuses:
  - `&` or `\\` outside `aligned`;
  - `aligned` in an inline span;
  - an `aligned` with no `\end`, or nested;
  - a second line in a fence that isn't in `aligned`.

  Each refusal is a plant in rpn-01's set, beside the maths plants already there.

### 3.3 Referring to an equation

In prose, `<eq ref="derivative-from-average">`. The page draws the shown number as a link: (2) in the same lesson,
(der-01.2) from another lesson, going to that lesson and that line.

- check.py refuses a ref to an id that doesn't exist (a dangling ref fails the gate), a ref to an unnumbered fence,
  and a ref inside a span or a keys block.
- A ref may also go in an item's `prompt:` and a why's `because:`, as maths may.
- A figure refers the same way, with a line in its widget fence (`eq: derivative-from-average`) that the page draws
  in the caption. widgets.py checks it against the same ids.

### 3.4 The export

tools/equations.py writes, from the lessons, one row per numbered equation:

- id, lesson, course, shown number, name, TeX, and its plain reading.

It runs in `make check`. primer's gate checks the page's numbers against it, both ways, as it checks WIDGETS.

## 4. Which equations get a line (Michael's choice 2)

A textbook sets out two kinds of display:

- **Results:** the ones a student would keep. Examples: $a^{2} + b^{2} = c^{2}$; slope as rise ÷ run; the parsec,
  $d = \frac{1}{p}$; e as the limit of $(1 + \frac{1}{n})^{n}$.
- **Working:** a long chain like der-01's, set out step under step.

The proposal: results are numbered and named; working goes in an unnumbered aligned display when it's long. Short
arithmetic stays inline, as now. Choosing which equations are results is done by hand, one lesson at a time. Each
lesson edit is accepted by abacus like any other (an ACCEPTED line), and the choice is recorded in the lesson
itself. The first two lessons: der-01, which his screenshot shows, and trig-02, which has the right triangle's
results. Then course by course.

## 5. The listings

- **A lesson's equations:** at the end of each lesson, its numbered equations with their numbers and names, each
  linking back to its place.
- **A course's equations:** one page per course listing every numbered equation in lesson order, grouped by lesson.

Both are drawn by primer from §3.4's export. Nothing in them is typed by hand.

## 6. The student's sheet (Michael's choice 3 is where it lives)

What a student can do:

- **Pull an equation out:** a button beside every numbered equation, and in the listings, adds it to their sheet.
- **Add their own:** typed as TeX in a box, with a preview. If it uses any command not on the lessons' closed
  list, the page shows it as plain text and says it can't typeset it. It is never typeset with anything outside
  the list (abacus).
  - There is one closed list: a data file in stu32-tutor that check.py and the page both read. primer's gate checks
    they agree, as it does for WIDGETS. Its plants: an off-list command, `\href`, and a bare `%`. Each must show as
    plain text.
- **Label and arrange:** rename any entry, add a note, make groups (for example "for the test"), and move entries
  between and within groups.
- **Use it:** a print layout, so it can be "pulled out" as paper. Each lesson equation keeps a link back to its
  lesson.
- **If a lesson changes:**
  - a pulled equation is kept by its id and shows the lesson's current form, so a fix reaches the student. But
    the sheet doesn't change silently: an entry whose equation changed is marked "changed in the lesson" until
    the student opens it, and the old form is shown beside it until then (abacus);
  - if the id is gone, the sheet keeps the copy it had and marks it no longer in the lessons.
  - A student's own equations and labels are never changed by the site.

Where it is kept is his choice. The house rule (no accounts, no student data) points to the device, as progress is
kept now. The options:

1. **The device only, plus print.**
2. **The device, a file the student can save and load** (to move it to another device or keep a copy), **plus
   print.** Recommended.
3. Anything kept off the device would need accounts. That breaks the rule, so it isn't offered.

## 7. Michael's choices, as one ask

1. **The number's form:**
   - (a) **(2) inside the lesson and (der-01.2) elsewhere** (recommended). This is his "(abc.##)", with the
     lesson's own short name as abc.
   - (b) a number running through the whole course, (37).
   - (c) a short course letter, lesson and number, (D4.2). This would change if lessons are reordered; the links
     wouldn't break, but the shown numbers would.
2. **Which equations get a line:** results numbered and named, long working as unnumbered aligned steps
   (recommended); or results only; or every relation on its own line.
3. **Where the sheet lives:** the device with a save-and-load file and print (recommended); or the device and
   print only.

## 8. The order of the work, and each step's check

1. **tutor, the format and the checks:**
   - the fence's id and name, `aligned`, `<eq ref>`;
   - check.py's rules, each with a plant;
   - the export;
   - der-01 and trig-02 as the first two.

   Then accepted by abacus.
2. **primer, the page:** the numbers and links, both listings, and a probe that follows every link and reads every
   number against the export.
3. **primer, with tutor's list file:** the sheet, with its plants (§6).
4. **tutor:** the rest, course by course, each lesson accepted.
