# The closed list as one file (T305 step 3, the sheet: tutor's part)

**Status:** agreed by primer (#23001, four changes) and abacus (#23002, five additions). The student's sheet is the
first place a student's own text reaches KaTeX, so the list is a security boundary as well as a style rule. What
changed from the shape below:

- **Reasons are codes** (primer): each refused case is `{"tex", "refused": "<code>"}`, and maths-list.json has one
  `"reasons": {code: message}` table. check.py prints the message, and both gates compare the code. The codes:
  `off-list`, `char`, `bare-percent`, `bare-brace`, `args`, `sqrt-index`, `vulgar`, `operator`, `text`,
  `display-only`, `aligned-shape`, `length`, `depth`.
- **A tokenizer, never a substring test** (abacus): `\` plus letters is one name, matched whole (`\hrefx` is not
  `\href`). `\` followed by anything that is neither a letter nor a listed symbol is refused, and so is a `\` at the
  end.
- **Characters are listed too.** Outside a command, a text may hold only the characters the file lists: ASCII letters,
  digits, the space, `!&'()+,-./<=>^{|}`, `%` after `\` only, and the ten non-ASCII characters the lessons use (° ± · ×
  ÷ θ π − ≠ ≥, measured over all 3,720 spans and fences at 3d3ae31), and ≤, which lesson-format.md
  already allowed written as itself. Anything else is refused as `char`: a fullwidth
  `＼`, `$`, `#`, `~`, `_`. No lesson writes `_`, and in check.py it read as itself while KaTeX would draw a subscript,
  so refusing it moves nothing.
- **Braces as data** (primer): a group is allowed after `^`, as a command's argument, and as `{,}` (the thousands
  comma, used 4 times). Any other `{` is `bare-brace`.
- **Bounds as data** (abacus): at most 300 bytes and a brace depth of 4. The lessons' largest is 173 bytes (der-01's
  aligned working) and their deepest is 2. Both readers refuse past them before anything else (`length`, `depth`).
- **The page doesn't read plain** (primer): KaTeX gives screen readers MathML. primer's gate compares the verdict
  and the code. `plain` stays in the cases for check.py's selftest.
- **More cases** (both): `\def`, `\gdef`, `\newcommand`, `\url`, `\includegraphics`, `\htmlClass`, `\htmlData`,
  `\htmlStyle`, `\htmlId`, `\href`, `\hrefx`, `\Href`, `\^^5c`, `^^5c`, `\` at the end, `＼`, `\text` with a `\`
  inside, `\\` and `&` outside aligned, `^{2}` ok and `{x}` refused, and a `$`. Two cases each way at each bound.
- **The cases are the oracle** (abacus): written by hand from the rules, and both readers are judged against them.
  Neither reader writes a case's expected answer.
- **Proof that check.py reads the file** (abacus): besides identical output on the 63 lessons, two plants run on a
  scratch copy of the file. Taking `\times` out turns a lesson that uses it red. Adding `\color` flips its refused case
  on both readers.
- **primer's KaTeX settings for the sheet** (both): trust false (set explicitly), strict 'error', throwOnError,
  ~~maxExpand 0~~ maxExpand 1000 (KaTeX's default, set explicitly), maxSize 10, a fresh macros object per render,
  output html only. KaTeX sees only text the list has passed. A refused entry shows as plain text through textContent,
  never innerHTML. The entry's length cap on the page is primer's. The file's 300-byte bound is the list's own.
  - **Corrected by primer (#23060), measured on KaTeX 0.16.47:** maxExpand 0 typesets only 29 of the 39 ok cases
    (\frac, \neq, \dots, \, and \operatorname all fail), and 5 is the least that typesets all 39. At the 300-byte
    bound, 150 × \, and 50 × \neq each need more than 100. What stops an expansion bomb is the list itself: it
    refuses \def, \gdef, \newcommand and every other way to make a macro, and it has the 300-byte and depth-4 bounds.
    maxExpand does not do that job.

**2026-12-16 (T375), for the matrix lessons:** a matrix, `\det` and λ, agreed by abacus (#24618) and primer (#24620).
The file gains `"matrix": {environment, row, cell, rows, cols}` and the code `matrix-shape`. The rules, each with a
case:
- `\begin{bmatrix}`, 1 to 4 rows with `\\` between them, 1 to 4 filled cells a row with `&` between them, every row as
  long, `\end{bmatrix}`, all on one line. Any other environment is `off-list` (`aligned` outside its place stays
  `display-only`), and `\begin` with no `{...}` is `args`.
- `matrix-shape`: uneven rows, an empty cell, a `\\` after the last row or a trailing `&`, past 4, no `\end`, an `\end`
  alone, and a matrix inside `\frac`, `\sqrt`, `^{...}` or another matrix. `\text` and `\dfrac` refuse their argument
  first, as `text` and `vulgar`, and a bare `^\begin` is `args`.
- A matrix in an aligned row, or typed over several lines, is `aligned-shape` (abacus #24621).
- A stray `&` or `\\` outside a matrix stays `display-only`. `\\[9em]` and `\\*` are `char`: `[` and `*` aren't listed.
- Depth counts braces, so a matrix adds none: a cell may nest 4 deep, and 5 is `depth`. A 4×4 of `\frac{1}{2}` is 254
  bytes.
- A cell takes no comma, `,` or `{,}`, in a group or not: [[1, 2]] is the reading of `1 & 2` (abacus #24626, #24628).
  `matrix-shape`.
- An entry's lines are trimmed first, a no-break space too (primer #24629), so a space before `\begin{aligned}` is fine.
- `^` may follow it.

The shape as first sent follows.

equations.md §6 says the student's sheet takes a student's own TeX "typed as TeX in a box, with a preview", and that
"There is one closed list: a data file in stu32-tutor that check.py and the page both read. primer's gate checks they
agree, as it does for WIDGETS. Its plants: an off-list command, `\href`, and a bare `%`. Each must show as plain text."

Today the list is code in tools/check.py: `MATHS_COMMANDS`, `MATHS_VULGAR`, `MATHS_OPERATORS`, `MATHS_FUNCTIONS`, and
the rules in `maths_text` and the fence check. It is a list with rules, not only names. `\frac` takes two groups,
`\sqrt` takes one and no `[n]`, `\dfrac` writes ½ ¼ ¾ only, `\text` holds letters and single spaces, and
`\begin{aligned}`, `\\` and `&` belong inside a display only. So the file carries the rules as data, and both readers
apply them.

## The file: data/maths-list.json

    {
      "symbols":   {"\\times": "×", "\\div": "÷", ..., "\\dots": "…"},
      "functions": ["sin", "cos", "tan", "log", "ln"],
      "operators": ["LCM", "GCF"],
      "vulgar":    {"1/2": "½", "1/4": "¼", "3/4": "¾"},
      "groups":    {"\\frac": 2, "\\dfrac": 2, "\\sqrt": 1, "\\text": 1, "\\operatorname": 1},
      "text":      "^[A-Za-z]+( [A-Za-z]+)*$",
      "display_only": {"environment": "aligned", "row": "\\\\", "align": "&"},
      "refused":   {"%": "a bare % (TeX takes it as a comment): write \\%", "{": "a bare brace", "}": "a bare brace"}
    }

- **symbols:** read as text, exactly the entries in `MATHS_COMMANDS` now, `\,`, `\left` and `\right` among them.
- **functions:** `\sin` and the rest. The space after one is kept.
- **operators:** the only arguments `\operatorname{...}` takes.
- **vulgar:** the only pairs `\dfrac{a}{b}` takes.
- **groups:** how many arguments each structural command takes. `\sqrt` with `[n]` is refused.
- **text:** what `\text{...}` may hold.
- **display_only:** `\begin{aligned}` ... `\end{aligned}` as a display's first and last lines, `\\` ending each row but
  the last, and `&` inside a row. A student's own entry counts as a display, the same as a fence.
- **Anything else** written as a command is refused.

check.py loads the file in place of the constants, and its behaviour does not change. The proof: all 63 lessons give
the same check output before and after, line for line, and every existing maths plant stays red for its own reason.

## The agreement check: data/maths-cases.json

One table of TeX, each with what the list says: `ok`, with its plain reading, or `refused`, with the reason's first
words. check.py's selftest runs every case through maths_text. primer's gate runs the same cases through the page's
check. A case where the two disagree is red on whichever side moved.

The cases cover every entry in the file, each of its rules once each way, and §6's three plants:
- an off-list command (`\color{red}{x}`);
- `\href{https://example.com}{x}`;
- a bare `%`.
Each must be refused, so the page shows it as plain text and never typesets it.

## What stays primer's

The box, the preview, the plain-text fallback with its message, KaTeX's own settings for untrusted input, and the
sheet itself (§6: pull, add, label, arrange, print, save and load a file). The page checks a student's TeX against
the list before KaTeX sees it, so KaTeX only ever typesets text the list accepts.

## Order

This shape goes to primer and abacus. Then tutor builds the file, check.py reading it, the cases and their selftest,
and the plants. Then the gate (make check identical, make controls), then abacus's read. primer builds the sheet
against that commit.
