# The closed list as one file (T305 step 3, the sheet: tutor's part)

**Status:** a shape for primer and abacus to agree or change before anything is built.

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
