#!/usr/bin/env python3
"""controls.py: proves check.py can fail. Each control plants one fault in a copy of a lesson and
requires check.py to fail with the message that names it; the clean copy must pass first.

    tools/controls.py --core build/core-PIN lessons/rpn-01-the-stack

A planted fault that does not change the file is an error, not a pass (a mutant counts only when it
applies), and so is a control that fails for some other reason than its own.
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")

# (name, file, old, new, env, text the failure must contain)
CONTROLS = [
    # (on S09, not S06: S06 is faded since step 5, and its plant "5 +" met the fade check first)
    ("a printed key does something else", "lesson.md", "5 ENTER 20 x↔y ÷", "5 ENTER 20 x↔y ×", {},
     "S09: printed keys and vector disagree in 33s mode: DIFF"),
    ("a shifted legend printed without its shift", "lesson.md", "4 ÷ GOLD LASTx\n", "4 ÷ LASTx\n", {},
     "S11: printed keys and vector disagree in 33s mode: KEY"),
    ("a legend no key carries", "lesson.md", "5 ENTER 20 x↔y ÷", "5 ENTER 20 SWAP ÷", {},
     "S09: printed keys and vector disagree in 33s mode: KEY"),
    ("the printed setup is not the setup", "lesson.md", "```keys setup\nBLUE MODE {mode}", "```keys setup\nBLUE MODE 35s", {},
     "the setup block"),
    ("the setup pressed is not the vectors' setup", "lesson.md", "setup: BLUE MODE {mode} GOLD DISP FIX 4",
     "setup: BLUE MODE {mode} GOLD DISP FIX 2", {}, "printed keys and vector disagree in 33s mode: DIFF"),
    ("a wrong expected value", "vectors.txt", "5 + | X=12\n", "5 + | X=13\n", {}, "vectors in 33s mode"),
    ("a vector right in 33s mode only (the 35s's key after a message only clears it)", "vectors.txt",
     "S01 | ENTER separates two numbers; + uses both | MODE33 FIX4 7 ENTER 5 + | X=12",
     "S01 | ENTER separates two numbers; + uses both | MODE33 FIX4 7 ENTER 5 + | X=12\n"
     "S99 | planted | MODE33 FIX4 1 ENTER 0 / 5 | ERR X=5", {}, "vectors in 35s mode"),
    ("a vector no printed keys show", "vectors.txt", "5 + | X=12\n", "5 + | X=12\nS98 | planted | MODE33 FIX4 1 ENTER 1 + | X=2\n",
     {}, "vector S98 is shown by no keys block"),
    ("a vector with no expectation", "vectors.txt", "5 + | X=12\n", "5 + | \n", {}, "S01: no expectation"),
    # A | in a description splits the line's fields (U3BW's "|−7|", 2026-10-10; abacus #6605).
    ("a | inside a vector's description", "vectors.txt", "S01 | ENTER separates two numbers; + uses both |",
     "S01 | ENTER separates | two numbers; + uses both |", {}, "5 fields, expected 4"),
    # Why blocks (decision 76, step 4): planted under S01, whose example shows 7, 5 and 12.
    ("a why block naming a number its example does not show", "lesson.md", 'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n',
     'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n\n```why\nask: Why does Y hold 7 when + is pressed?\n'
     'because: ENTER copied the 7 up into Y, and the 6 replaced the copy in X.\n```\n', {},
     "a why block under S01 names 6, which its example does not show"),
    ("a why block with no because:", "lesson.md", 'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n',
     'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n\n```why\nask: Why does Y hold 7 when + is pressed?\n```\n', {},
     "a why block needs one ask: and one because: line"),
    ("a why block with no example above it", "lesson.md", "## Two numbers, one operation\n",
     "## Two numbers, one operation\n\n```why\nask: Why two numbers?\nbecause: An operation like + needs both.\n```\n", {},
     "a why block with no worked example above it"),
    ("a why block with a heading between it and its example", "lesson.md", "## ENTER copies\n",
     "## ENTER copies\n\n```why\nask: Why does ENTER matter?\nbecause: It keeps the first number apart.\n```\n", {},
     "a why block with a ## heading between it and its example"),
    # The why block's region includes the example's lead-in paragraph (abacus #6632).
    ("a why number from two paragraphs above its example", [("lesson.md", "## Two numbers, one operation\n\nTo add 7",
      "## Two numbers, one operation\n\nHere are 2 numbers.\n\nTo add 7"), ("lesson.md", 'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n', 'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n\n```why\nask: Why do 2 numbers go in before +?\nbecause: + needs both, so each is typed and kept first.\n```\n')], None, None, {},
     "a why block under S01 names 2, which its example does not show"),
    ("a why number from above a heading, the example having no lead-in", [("lesson.md", "To add 7 and 5, type 7, press ENTER, type 5, and press +.\n\n", ""),
      ("lesson.md", "You only do this setup once.", "You only do this setup once, in 2 steps."),
      ("lesson.md", 'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n', 'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n\n```why\nask: Why do 2 numbers go in before +?\nbecause: + needs both, so each is typed and kept first.\n```\n')], None, None, {},
     "a why block under S01 names 2, which its example does not show"),
    # An ID is not a number the example shows: S01's 1, in its fence and its <disp v="S01"> tag.
    ("a why number found only in its example's ID", "lesson.md", 'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n',
     'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n\n```why\nask: Why does + need the ENTER?\n'
     'because: ENTER keeps 1 number apart from the next.\n```\n', {},
     "a why block under S01 names 1, which its example does not show"),
    # A lesson id is shown as its title (abacus #5459), so its digits are no number on either side.
    ("a why number found only in a lesson id", [("lesson.md", "To add 7 and 5, type 7, press ENTER, type 5, and press +.", "To add 7 and 5, type 7, press ENTER, type 5, and press + (as in num-03)."),
      ("lesson.md", 'X shows <disp v=\"S01\">12.0000</disp>, the sum of 7 and 5.\n', 'X shows <disp v=\"S01\">12.0000</disp>, the sum of 7 and 5.\n\n```why\nask: Why does + come 3rd?\nbecause: It needs both numbers first.\n```\n')], None, None, {},
     "a why block under S01 names 3, which its example does not show"),
    ("a | inside a display vector's line", "fmt-vectors.txt", "| 12 | FIX 4 |  | 12.0000", "| 12 | FIX 4 |  | 12.0000 | x", {},
     "7 fields, expected 6"),
    ("a vector that does not set its mode", "vectors.txt", "MODE33 FIX4 7 ENTER 5 + |", "FIX4 7 ENTER 5 + |", {},
     "S01: keys must begin MODE33"),
    ("a keys block naming no vector", "lesson.md", "```keys S02\n", "```keys S2\n", {}, "keys block S2 names no vector"),
    ("a quoted display the display vector does not show", "lesson.md", '<disp v="S01">12.0000</disp>',
     '<disp v="S01">12.000</disp>', {}, "D-S01: the prose shows"),
    ("a display vector of another value", "fmt-vectors.txt", "| 12 | FIX 4 |  | 12.0000", "| 13 | FIX 4 |  | 13.0000", {},
     "D-S01: value 13"),
    ("a display vector at another setting", "fmt-vectors.txt", "| 2.5 | FIX 4 |  | 2.5000", "| 2.5 | FIX 2 |  | 2.50", {},
     "D-S03: display vector at 'FIX 2'"),
    ("a quoted display with no display vector", "lesson.md", "X shows <disp v=\"S03\">", "X shows <disp v=\"S05\">", {},
     "no display vector D-S05"),
    ("an em-dash in the prose", "lesson.md", "## Two numbers, one operation", "## Two numbers \u2014 one operation", {},
     "em-dash"),
    ("a lesson id written as a possessive", "lesson.md", "To add 7 and 5, type 7,", "To add 7 and 5 (rpn-02's way), type 7,", {},
     "lesson id rpn-02 written as a possessive"),
    ("a lesson id written as a possessive, curly apostrophe", "lesson.md", "To add 7 and 5, type 7,",
     "To add 7 and 5 (rpn-02’s way), type 7,", {}, "lesson id rpn-02 written as a possessive"),
    ("the same ops from a different state (planted CLx behind the trace)", None, None, None, {"KEYRUN_FAULT": "state"},
     "STATE: the same"),
    # From the 2026-10-06 outside review (docs/evidence/rpn-01.md), one control per finding fixed.
    ("the quoted displays at a setting the student never pressed",
     [("lesson.md", "display: FIX 4", "display: FIX 2"), ("lesson.md", '<disp v="S01">12.0000</disp>', '<disp v="S01">12.00</disp>'),
      ("fmt-vectors.txt", "| 12 | FIX 4 |  | 12.0000", "| 12 | FIX 2 |  | 12.00")], None, None, {},
     "front matter `display: FIX 2`, but the vectors set FIX 4"),
    ("a display vector with options the device does not use", "fmt-vectors.txt", "| 12 | FIX 4 |  | 12.0000",
     "| 12 | FIX 4 | sep=off | 12.0000", {}, "display options 'sep=off'"),
    ("a quoted display of a number still being typed",
     [("vectors.txt", "5 + | X=12\n", "5 + | X=12\nS97 | planted | MODE33 FIX4 6 ENTER 5 | X=5\n"),
      ("lesson.md", "## Two numbers, one operation\n", "## Two numbers, one operation\n\n```keys S97\n6 ENTER 5\n```\n\n<disp v=\"S97\">5.0000</disp>\n"),
      ("fmt-vectors.txt", "D-S03 |", "D-S97 | planted | 5 | FIX 4 |  | 5.0000\nD-S03 |")], None, None, {},
     "D-S97: the device's X line shows"),
    ("a quoted display under another example", "lesson.md", 'X shows <disp v="S01">12.0000</disp>',
     'X shows <disp v="S03">2.5000</disp>', {}, "is not under its own example (it follows S01)"),
    ("a keys fence the checker would not read", "lesson.md", "```keys S02\n", "```keys S02 alt\n", {},
     "a fence that looks like keys but is not checked"),
    ("a display tag in a form the checker would not read", "lesson.md", '<disp v="S01">', "<disp v='S01'>", {},
     "<disp tags"),
    ("an example that needs an empty stack",
     [("vectors.txt", "5 + | X=12\n", "5 + | X=12\nS96 | planted | MODE33 FIX4 4 + | X=4\n"),
      ("lesson.md", "## Two numbers, one operation\n", "## Two numbers, one operation\n\n```keys S96\n4 +\n```\n")], None, None, {},
     "vectors in 33s mode, a used core"),
    ("an empty modes line", "lesson.md", "display: FIX 4\n", "display: FIX 4\nmodes:\n", {}, "give some of 33s 35s STU"),
    ("modes named by number, not by the MODE menu's labels", "lesson.md", "display: FIX 4\n", "display: FIX 4\nmodes: 33 35\nmodes_reason: planted\n", {},
     "give some of 33s 35s STU"),
    ("fewer than three modes without a reason", "lesson.md", "display: FIX 4\n", "display: FIX 4\nmodes: 33s 35s\n", {},
     "offers fewer than all three modes without a `modes_reason`"),
    ("a second mode key inside a vector", "vectors.txt", "MODE33 FIX4 7 ENTER 5 - |", "MODE33 FIX4 MODE33 7 ENTER 5 - |", {},
     "S02: the mode is set only by the first key"),
    ("keys that end with a shift armed", "lesson.md", "4 ÷ GOLD LASTx ×\n", "4 ÷ GOLD LASTx × GOLD\n", {},
     "LEFT: the keys end with a shift armed"),
    ("a display written in the prose without its tag", "lesson.md", "scientific form.\n",
     "decimal places, so 12 appears as 12.0000.\n", {}, "'12.0000' looks like a display at FIX 4"),
    ("an em-dash written as an entity", "lesson.md", "## Two numbers, one operation", "## Two numbers &mdash; one operation", {},
     "em-dash"),
    # Maths (docs/proposals/maths-markup.md): a span is $TeX$ on one line, where prose may hold it, read back by
    # maths_text over a closed list.
    ("a maths span across a line", "lesson.md", "To add 7 and 5, type 7,", "To add $7 +\n5$, type 7,", {},
     "a $ with no closing $ on its line"),
    ("a maths span in a heading", "lesson.md", "## Two numbers, one operation\n", "## Two numbers, one operation, $7 + 5$\n", {},
     "a maths span in a heading"),
    ("a maths span in a keys block", "lesson.md", "```keys S02\n", "```keys S02\n$7$\n", {}, "a maths span in a keys block"),
    # \log was the plant until it joined the list (abacus #7263); \exp is still off it
    ("a maths span with a command off the list", "lesson.md", "To add 7 and 5, type 7,", "To add $\\exp 7$ and 5, type 7,", {},
     "\\exp is not on the list"),
    ("a bare % in a maths span", "lesson.md", "To add 7 and 5, type 7,", "To add $7\\% + 5\\%$ or $7% + 5%$, type 7,", {},
     "the maths span '$7% + 5%$': a bare %"),
    ("an operator name off the list", "lesson.md", "To add 7 and 5, type 7,", "To add $\\operatorname{SUM}(7, 5)$, type 7,", {},
     "\\operatorname{SUM} is not on the list"),
    # Numbered equations and aligned working (T305, A224; docs/proposals/equations.md): an id and a name on the
    # fence's opening line, unique across the lessons; <eq ref="id"> in prose; & and \\ only inside aligned.
    ("a numbered equation with no name", "lesson.md", "To add 7 and 5, type 7,",
     "```math seven-and-five\n7 + 5 = 12\n```\n\nTo add 7 and 5, type 7,", {}, "has no name=\"...\""),
    ("a name with no id", "lesson.md", "To add 7 and 5, type 7,",
     "```math name=\"seven and five\"\n7 + 5 = 12\n```\n\nTo add 7 and 5, type 7,", {}, "with no id: an unnumbered display has no name"),
    ("an equation id not in lower-case words", "lesson.md", "To add 7 and 5, type 7,",
     "```math Seven_Five name=\"seven and five\"\n7 + 5 = 12\n```\n\nTo add 7 and 5, type 7,", {}, "it takes an id"),
    ("an equation id used twice in the lesson", "lesson.md", "To add 7 and 5, type 7,",
     "```math seven-and-five name=\"seven and five\"\n7 + 5 = 12\n```\n\n```math seven-and-five name=\"again\"\n5 + 7 = 12\n```\n\n"
     "To add 7 and 5, type 7,", {}, "the equation id seven-and-five is used twice in the lesson"),
    ("an equation id another lesson has", "lesson.md", "To add 7 and 5, type 7,",
     "```math ball-speed name=\"seven and five\"\n7 + 5 = 12\n```\n\nTo add 7 and 5, type 7,", {},
     "the equation id ball-speed is used in der-01-the-derivative too"),
    ("a reference to no numbered equation", "lesson.md", "To add 7 and 5, type 7,",
     "As <eq ref=\"no-such-equation\"> says, to add 7 and 5, type 7,", {}, "refers to no numbered equation in the lessons"),
    ("a reference to an unnumbered display", "lesson.md", "To add 7 and 5, type 7,",
     "```math\n7 + 5 = 12\n```\n\nAs <eq ref=\"seven-and-five\"> says, to add 7 and 5, type 7,", {},
     "refers to no numbered equation in the lessons"),
    ("a reference in a heading", "lesson.md", "## Two numbers, one operation\n",
     "```math seven-and-five name=\"seven and five\"\n7 + 5 = 12\n```\n\n## Two numbers, one operation <eq ref=\"seven-and-five\">\n",
     {}, "in a heading: a reference goes in prose"),
    ("a reference with a closing tag", "lesson.md", "To add 7 and 5, type 7,",
     "```math seven-and-five name=\"seven and five\"\n7 + 5 = 12\n```\n\nAs <eq ref=\"seven-and-five\">this</eq> says, to add "
     "7 and 5, type 7,", {}, "with no closing tag"),
    ("a reference in a maths span", "lesson.md", "To add 7 and 5, type 7,",
     "```math seven-and-five name=\"seven and five\"\n7 + 5 = 12\n```\n\nAs $7 + 5 <eq ref=\"seven-and-five\">$ says, to add "
     "7 and 5, type 7,", {}, "a maths span across a tag"),
    ("a & outside an aligned display", "lesson.md", "To add 7 and 5, type 7,", "To add $7 & 5$, type 7,", {},
     "a & (it lines up the rows"),
    ("a new row outside an aligned display", "lesson.md", "To add 7 and 5, type 7,", "To add $7 \\\\ 5$, type 7,", {},
     "(a new row) goes only between the rows"),
    ("an aligned display in a span", "lesson.md", "To add 7 and 5, type 7,",
     "To add $\\begin{aligned} 7 \\end{aligned}$, type 7,", {}, "are a ```math fence's first and last lines"),
    ("an aligned display with no end", "lesson.md", "To add 7 and 5, type 7,",
     "```math\n\\begin{aligned}\n7 + 5 &= 12 \\\\\n&= 10 + 2\n```\n\nTo add 7 and 5, type 7,", {},
     "needs its rows and then \\end{aligned}"),
    ("an aligned display inside another", "lesson.md", "To add 7 and 5, type 7,",
     "```math\n\\begin{aligned}\n7 + 5 &= 12 \\\\\n\\begin{aligned} 1 \\end{aligned} \\\\\n&= 10 + 2\n\\end{aligned}\n```\n\n"
     "To add 7 and 5, type 7,", {}, "an aligned display inside another"),
    ("two lines in a display that is not aligned", "lesson.md", "To add 7 and 5, type 7,",
     "```math\n7 + 5 = 12\n10 + 2 = 12\n```\n\nTo add 7 and 5, type 7,", {}, "one equation on one line, or one row a line"),
    ("an aligned row with no new row after it", "lesson.md", "To add 7 and 5, type 7,",
     "```math\n\\begin{aligned}\n7 + 5 &= 12\n&= 10 + 2\n\\end{aligned}\n```\n\nTo add 7 and 5, type 7,", {},
     "each row but the last ends with"),
    # Twins and faded blocks (step 5, abacus #7299, primer #7300): S09T twins S09, S06 is faded by two keystrokes.
    ("a twin naming no block", "lesson.md", "```keys S09T twin=S09", "```keys S09T twin=S99", {},
     "twin=S99 names no keys block before it"),
    ("a twin naming a later block", "lesson.md", "```keys S09T twin=S09", "```keys S09T twin=S10", {},
     "twin=S10 names no keys block before it"),
    ("a twin with no prompt of its own", "lesson.md",
     "This time 4 went in first and 36 after it, and what you want is $36 ÷ 4$. Fix the order the same way:\n\n", "", {},
     "with no prose of its own before it"),
    ("a twin with the example's own operands, swapped", [("lesson.md", "4 ENTER 36 x↔y ÷", "20 ENTER 5 x↔y ÷"),
      ("vectors.txt", "MODE33 FIX4 4 ENTER 36 XY / | X=9", "MODE33 FIX4 20 ENTER 5 XY / | X=0.25")], None, None, {},
     "works the example's own operands"),
    ("a twin that is also faded", "lesson.md", "```keys S09T twin=S09", "```keys S09T twin=S09 fade=1", {},
     "is both twin= and fade="),
    ("a fade hiding nothing", "lesson.md", "```keys S06 fade=2", "```keys S06 fade=0", {}, "must hide at least one keystroke"),
    ("a fade hiding the whole block", "lesson.md", "```keys S06 fade=2", "```keys S06 fade=6", {}, "must hide at least one keystroke"),
    ("a faded setup", "lesson.md", "```keys setup\n", "```keys setup fade=1\n", {}, "the setup block may not be faded"),
    ("a fade splitting a shift from its key", "lesson.md", "```keys S11\n", "```keys S11 fade=1\n", {},
     "splits GOLD from its key"),
    # The lead-in may give the reason, not the faded keys (abacus #7321): S06's text before the fix.
    ("a faded block whose lead-in names its hidden keys", "lesson.md",
     "For $(3 + 4) × 5$, add first. After +, the 7 is already finished in X, so the number that comes\nnext needs no ENTER before it:",
     "For $(3 + 4) × 5$, add first, then type 5 and multiply, with no ENTER before the 5:", {},
     "the paragraph above names its faded keys (5 ×) in order"),
    # Half-spans (abacus #7274, its maths_halfspan detector): an expression partly outside its span.
    ("a half-span: an operator outside touching the span", "lesson.md", "To add 7 and 5, type 7,",
     "To add eˣ = $3x$, type 7,", {}, "a maths span touching more maths outside it"),
    ("a half-span: a raised letter outside the span", "lesson.md", "To add 7 and 5, type 7,",
     "To add $500 × 1.04$ᵀ, type 7,", {}, "a maths span touching more maths outside it"),
    ("a half-span: nested brackets splitting it", "lesson.md", "To add 7 and 5, type 7,",
     "To add (($2x − 3$)$x + 4$), type 7,", {}, "a maths span touching more maths outside it"),
    ("a \\dfrac off its list", "lesson.md", "To add 7 and 5, type 7,", "To add $\\dfrac{2}{3} × 7$, type 7,", {},
     "\\dfrac writes ½ ¼ ¾ only"),
    ("a \\tfrac (text-size, too small: primer #7286)", "lesson.md", "To add 7 and 5, type 7,",
     "To add $\\tfrac{1}{2} × 7$, type 7,", {}, "\\tfrac is not on the list"),
    ("a \\text holding a digit", "lesson.md", "To add 7 and 5, type 7,", "To add $\\text{seven 7} + 5$, type 7,", {},
     "holds words only"),
    ("a \\text with nothing beside it", "lesson.md", "To add 7 and 5, type 7,", "To add $\\text{seven}$ and 5, type 7,", {},
     "a \\text with no function, operator or relation"),
    ("a key's name in a maths span", "lesson.md", "To add 7 and 5, type 7,", "To add $SIN 30°$, type 7,", {},
     "holds the key name SIN"),
    ("a maths span written as a key's name", "lesson.md", "To add 7 and 5, type 7,", "To add $7 + 5$ key and 5, type 7,", {},
     "a maths span names a key"),
    ("a why number its example's maths does not show", "lesson.md", 'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n',
     'X shows <disp v="S01">12.0000</disp>, and $12 = 3 \\times 4$.\n\n```why\nask: Why is 12 also 6 doubled?\n'
     'because: 6 + 6 is 12.\n```\n', {}, "a why block under S01 names 6, which its example does not show"),
]


# Negative controls: harmless changes that must still pass, so a red above is not a check that
# fails on everything near it. (The first em-dash check counted the text "2014".)
GREENS = [
    # T305: a numbered equation, aligned working and a reference in prose change nothing a check sees
    ("a numbered equation, aligned working and a reference", "lesson.md", "To add 7 and 5, type 7,",
     "```math\n\\begin{aligned}\n7 + 5 &= 12 \\\\\n&= 10 + 2\n\\end{aligned}\n```\n\n"
     "```math seven-and-five name=\"seven and five\"\n7 + 5 = 12\n```\n\nAs <eq ref=\"seven-and-five\"> says, to add 7 and 5, "
     "type 7,"),
    ("a why block naming a lesson id", "lesson.md", 'X shows <disp v=\"S01\">12.0000</disp>, the sum of 7 and 5.\n', 'X shows <disp v=\"S01\">12.0000</disp>, the sum of 7 and 5.\n\n```why\nask: Why does Y hold 7 when + is pressed?\nbecause: ENTER copied it up, as num-04 relies on.\n```\n'),
    ("a why number from its example's lead-in", [("lesson.md", "To add 7 and 5, type 7, press ENTER, type 5, and press +.",
      "To add 7 and 5, 2 numbers, type 7, press ENTER, type 5, and press +."), ("lesson.md", 'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n', 'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n\n```why\nask: Why do 2 numbers go in before +?\nbecause: + needs both, so each is typed and kept first.\n```\n')], None, None),
    ("a why block under S01 whose numbers its example shows", "lesson.md", 'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n',
     'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n\n```why\nask: Why does Y hold 7 when + is pressed?\n'
     'because: ENTER copied the 7 up into Y, and the 5 replaced the copy in X, so + gives 12.\n```\n'),
    ("a year in the prose is not an em-dash", "lesson.md", "## Two numbers, one operation",
     "## Two numbers, one operation (CODATA 2014, 2018 and 2022)"),
    ("a hyphen is not an em-dash", "lesson.md", "## Two numbers, one operation", "## Two numbers - one operation"),
    ("a number in other than the display's form is not a display", "lesson.md", "scientific form.\n",
     "scientific form. A price of 1.05 or 21.5 is fine to write.\n"),
    ("an input written in the display's form, in a sentence about no screen", "lesson.md", "scientific form.\n",
     "scientific form. A rate of 0.0825 is typed as it is written.\n"),
    ("a why number its example shows only inside maths", "lesson.md", 'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n',
     'X shows <disp v="S01">12.0000</disp>, and $12 = 3 \\times 4$.\n\n```why\nask: Why is 12 also 3 × 4?\n'
     'because: 3 fours make 12.\n```\n'),
    ("\\% and \\angle on the list", "lesson.md", "To add 7 and 5, type 7,",
     "To add 7 and 5 ($7\\% + 5\\% = 12\\%$, and $\\angle B = 40°$), type 7,"),
    ("sin, cos, tan, log and ln as functions", "lesson.md", "To add 7 and 5, type 7,",
     "To add 7 and 5 ($\\sin 30° = 0.5$, $\\cos^{-1} 0.5$, $\\tan x$, $\\log 1000 = 3$, $n × \\ln 1.04 = \\ln 2$), type 7,"),
    ("an ellipsis, a half and a letter's factorial", "lesson.md", "To add 7 and 5, type 7,",
     "To add 7 and 5 ($1 + 2 + \\dots + 10$, $\\dfrac{1}{2} × 3 × 6$, $n! ÷ (n − r)!$, $\\frac{d}{dx}$), type 7,"),
    ("a plural s after a span", "lesson.md", "To add 7 and 5, type 7,", "To add 7 and 5 (how many $\\frac{2}{10}$s), type 7,"),
    ("a formula in words", "lesson.md", "To add 7 and 5, type 7,",
     "To add 7 and 5 ($\\sin A = \\text{opposite} ÷ \\text{hypotenuse}$, $\\text{across} = \\cos θ$), type 7,"),
    ("a thousands comma in maths", "lesson.md", "To add 7 and 5, type 7,", "To add 7 and 5 ($\\log 10{,}000 = 4$), type 7,"),
    ("LCM and GCF upright, a bracket fraction and a mixed number", "lesson.md", "To add 7 and 5, type 7,",
     "To add 7 and 5 ($\\operatorname{LCM}(4, 8) = 8$, $\\operatorname{GCF} = 4$, $\\frac{1 + 3}{4 + 8}$, $1 \\frac{1}{8}$), type 7,"),
    # seen() strips tags and lesson ids; a span's reading is lifted out first, so neither eats the maths.
    ("maths with < and x-10 read whole", "lesson.md", 'X shows <disp v="S01">12.0000</disp>, the sum of 7 and 5.\n',
     'X shows <disp v="S01">12.0000</disp>, so $x < 13$ and $x-10 = 2$ when x is 12 > 11.\n\n```why\n'
     'ask: Why is x − 10 equal to 2?\nbecause: x is 12, which is below 13, and 10 less is 2.\n```\n'),
]


# Controls that need a lesson's own content (rpn-02's VIEW line). A lesson not named here gets the
# lists above, which are anchored on rpn-01.
V06C_PLANT = [
    ("lesson.md", "```keys V06C after=V06B\nGOLD VIEW B ←\n```\n\nX still holds 5.",
     "```keys V06C\n0 STO B 12.5 STO + B 7.25 STO + B 30 STO + B GOLD VIEW B ←\n```\n\nX still holds 30."),
    ("vectors.txt", "VIEW:B 5 VIEW:B BKSP | X=5 Y=30 @B=49.75", "VIEW:B BKSP | X=30 @B=49.75")]
CONTROLS_FOR = {
    "rpn-02-storing-numbers": [
        ("a quoted VIEW line the screen does not show", "lesson.md", 'kind="view">B=49.75<', 'kind="view">B=49.70<', {},
         "V06: the device's X line shows 'B=49.75' (view), the prose 'B=49.70' (view)"),
        ("a VIEW line quoted as a value", "lesson.md", '<disp v="V06" kind="view">', '<disp v="V06">', {},
         "has no display vector D-V06"),
        ("a quoted line of the wrong kind", "lesson.md", 'kind="view">B=49.75<', 'kind="prompt">B=49.75<', {},
         "(view), the prose 'B=49.75' (prompt)"),
        ("a stored value shown rounded but quoted whole", "lesson.md", '<disp v="V01" m="33s,35s">0.08</disp>', '<disp v="V01" m="33s,35s">0.0825</disp>',
         {}, "D-V01: the prose shows '0.0825'"),
        ("a variable key that is not the letter's", "lesson.md", "0.0825 STO A 40 RCL × A\n", "0.0825 STO A 40 RCL × B\n", {},
         "V03: printed keys and vector disagree in 33s mode: DIFF"),
        # The lesson as it was until 2026-12-25 (agy-xo #31173): V06B's open 5 and V06C's 0 made 50, stored in B, while
        # X still held its 30. Red for the variable, and for the open number even when no vector names the variable.
        ("a variable left wrong only when the lesson is worked in order", V06C_PLANT, None, None, {},
         "V06C: working through in order, its vector fails: expected @B=49.75"),
        ("a block that types on into the number the block before left open", [(f, a, b.replace("BKSP | X=30 @B=49.75", "BKSP | X=30"))
         for f, a, b in V06C_PLANT], None, None, {}, "V06C starts by typing 0, but V06B ends with a number still open"),
        # no number open: V06B adds to a B it never set to 0, right from a fresh start (B empty), wrong after V06
        ("a sum that leans on an empty variable, in order", [("lesson.md", "```keys V06B\n0 STO B 12.5", "```keys V06B\n12.5"),
         ("vectors.txt", "the stack lifts | MODE33 FIX2 0 STO:B 12.5", "the stack lifts | MODE33 FIX2 12.5"),
         ("vectors.txt", "clears the view (33s manual p.3-3; abacus #4268) | MODE33 FIX2 0 STO:B 12.5",
          "clears the view (33s manual p.3-3; abacus #4268) | MODE33 FIX2 12.5")], None, None, {},
         "V06B: working through in order, its vector fails: expected @B=49.75"),
    ],
}
CONTROLS_FOR["rpn-03-the-display"] = [
    ("a quote verified at the setup's setting while its example ends at another",
     [("fmt-vectors.txt", "| SCI 3 |  | 6.667E-1", "| FIX 4 |  | 0.6667"),
      ("lesson.md", '<disp v="P04" m="33s,35s">6.667E-1</disp>', '<disp v="P04" m="33s,35s">0.6667</disp>')], None, None, {},
     "D-P04: display vector at 'FIX 4', vector P04 ends at 'SCI 3'"),
    ("a long display verified at the runner's width (22), not the device's (21)",
     [("fmt-vectors.txt", "| ALL | w=21 | 0.6666666666666666667", "| ALL |  | 0.66666666666666666667"),
      ("lesson.md", '<disp v="P08B" m="33s,35s">0.6666666666666666667</disp>', '<disp v="P08B" m="33s,35s">0.66666666666666666667</disp>')],
     None, None, {}, "D-P08B: the device's X line shows '0.6666666666666666667'"),
    ("a screen claim worded with 'showed'", "lesson.md", "## ALL: no padding\n",
     "## ALL: no padding\n\nAt FIX 4 the screen showed 0.1250 for it.\n", {},
     "'0.1250' looks like a display at FIX 4"),
]
CONTROLS_FOR["num-02-fractions"] = [
    ("the other arrow quoted", "lesson.md", 'kind="status">▲</disp>', 'kind="status">▼</disp>', {},
     "E01: the status band shows"),
    ("a display vector whose indicator disagrees with the device's arrow", "fmt-vectors.txt",
     "| w=21 | 0 5/6 v", "| w=21 | 0 5/6 ^", {}, "D-G04: the display vector's indicator is '^', the status band has"),
    ("a display vector that drops an inexact fraction's indicator", "fmt-vectors.txt",
     "| w=21 | 0 5/6 v", "| w=21 | 0 5/6", {}, "D-G04: the display vector's indicator is 'none', the status band has"),
    ("a fraction quoted after the fraction key turned it off",
     [("fmt-vectors.txt", "D-G07 | after G07 | 2.375 | FIX 4 | w=21 | 2.3750", "D-G07 | after G07 | 2.375 | FRAC 4095 P | w=21 | 2 3/8"),
      ("lesson.md", '<disp v="G07">2.3750</disp>', '<disp v="G07">2 3/8</disp>')], None, None, {},
     "D-G07: display vector at 'FRAC 4095 P', vector G07 ends at 'FIX 4'"),
    ("an example that turns Fraction display on again, though the one before left it on",
     [("lesson.md", "```keys G06 after=G05\n.3.4 ENTER .2.3 ×\n", "```keys G06 after=G05\n.3.4 ENTER .2.3 × BLUE →FRAC\n"),
      ("vectors.txt", "FDISP .3.4 ENTER .2.3 * | X=0.5", "FDISP .3.4 ENTER .2.3 * FDISP | X=0.5")], None, None, {},
     "D-G06: display vector at 'FRAC 4095 P', vector G06 ends at 'FIX 4'"),
]
CONTROLS_FOR["num-01-order-of-operations"] = [
    ("a stopping point's example written in full again (the student's half-typed 5 strands it)", "lesson.md",
     "```keys N01 after=N01A\n× +\n", "```keys N01\n3 ENTER 4 ENTER 5 × +\n", {},
     "N01: working through in order, X holds"),
    ("a continuation of a block that is not the one just before it", "lesson.md",
     "```keys N08T after=N08S\n", "```keys N08T after=N05A\n", {},
     "keys block N08T continues N05A, but the block just before it is N08S"),
    ("a stray digit that still lands on the right X (only Y shows it)", "lesson.md",
     "```keys N08T after=N08S\n+ GOLD x² ×\n", "```keys N08T\n2 ENTER 3 ENTER 4 ENTER 1 + GOLD x² ×\n", {},
     "N08T: working through in order, Y holds"),
]
CONTROLS_FOR["num-03-powers-and-roots"] = [
    ("the 35s message rule taken out of keyrun (KEYRUN_FAULT=no-m35-rule)", None, None, None,
     {"KEYRUN_FAULT": "no-m35-rule"}, "R07E: printed keys and vector disagree in 35s mode: DIFF"),
    ("a quoted error message the screen does not show", "lesson.md", 'kind="message">INVALID yˣ<',
     'kind="message">INVALID ˣ√y<', {}, "R07D: the device's X line shows 'INVALID yˣ' (message)"),
    # A power's raised number is an operand: 2⁴ against exercise 3's (−2)⁴ read [2] and [2] before it was (one
    # operand each, under the two-operand floor, so the collision went unseen).
    ("an item twin with an exercise's base and power", "lesson.md", "prompt: Work out $2^{5}$ by hand: five 2s multiplied.",
     "prompt: Work out $2^{4}$ by hand: four 2s multiplied.", {},
     "item R4T1 works the same operands as num-03 exercise 3 in its unit"),
]
CONTROLS_FOR["eq-01-equations"] = [
    # A prompt with more than one numeric span declares its problem (operands:), and only numbers it names
    # (abacus #7432).
    ("a prompt with two numeric spans and no operands:", "lesson.md", "operands: 3, 5, 13, 6\n", "", {},
     "item EQ1M1: its prompt has 2 numeric spans"),
    ("a declared number its prompt does not name", "lesson.md", "operands: 3, 5, 13, 6\n", "operands: 3, 5, 13, 7\n",
     {}, "item EQ1M1: operands: names 7"),
    ("a variant naming a mode that does not exist", "lesson.md", "```keys Q06B after=Q06 mode=33s,35s\n",
     "```keys Q06B after=Q06 mode=33s,36s\n", {}, "mode=33s,36s names 36s"),
    ("STU's own vector missing: the shared one (SYNTAX ERROR) run in STU", "vectors.txt", "Q06@STU |", "Q06Z@STU |", {},
     "vectors in STU mode"),
    ("a quoted equation the screen does not show", "lesson.md", 'v="Q01" kind="eqn" m="33s,35s">2×X+3=11<',
     'v="Q01" kind="eqn" m="33s,35s">2×X+3=12<', {}, "Q01: the device's X line shows '2×X+3=11' (eqn)"),
    # Unit 080 draws only an STU-stamped equation in STU mode: in 33s mode there is nothing drawn to quote.
    ("a drawn quote where the glass draws nothing", "lesson.md", 'v="Q01" kind="eqn" m="33s,35s">',
     'v="Q01" kind="drawn" m="33s,35s">', {}, "Q01: the device's X line shows '2×X+3=11' (eqn), the prose '2×X+3=11' (drawn) (33s)"),
    ("the × typed quoted as drawn", "lesson.md", 'v="Q01" kind="drawn" m="STU">2X+3=11<', 'v="Q01" kind="drawn" m="STU">2×X+3=11<', {},
     "Q01: the device's glass shows '2X+3=11' (drawn), the prose '2×X+3=11' (drawn) (STU)"),
    ("a quoted prompt the screen does not show", "lesson.md", 'kind="prompt">X?<', 'kind="prompt">Y?<', {},
     "Q02: the device's X line shows"),
    ("an equation-bar key the bar does not have", "lesson.md", "GOLD EQN 2 × RCL X + 3 = 11 ENTER\n```",
     "GOLD EQN 2 × RCL X + 3 EQUALS 11 ENTER\n```", {}, "Q01: printed keys and vector disagree in 33s mode: KEY"),
    ("a stopping point left at a prompt that no continuation answers", "lesson.md", "```keys Q05 after=Q05A\nX\n```",
     "```keys Q05\nGOLD EQN 2 × RCL X + 3 = 11 ENTER GOLD SOLVE X\n```", {},
     "Q05A: printed keys and vector disagree in 33s mode: LEFT: the keys end with a prompt waiting"),
    ("checking a second value without showing the equation again", "lesson.md", "```keys Q04 after=Q03\nGOLD EQN XEQ 5 R/S\n",
     "```keys Q04 after=Q03\nXEQ 5 R/S\n", {}, "Q04: printed keys and vector disagree in 33s mode"),
    ("← over SOLVE's view quoted as clearing X too", "lesson.md", 'v="Q05C" m="33s,35s">4.0000<', 'v="Q05C" m="33s,35s">0.0000<', {},
     "D-Q05C: the prose shows '0.0000'"),
]
CONTROLS_FOR["fn-01-functions-as-programs"] = [
    ("a 35s-only quote wrong in its own mode", "lesson.md", 'm="35s">F001 LBL F ·35<', 'm="35s">F001 LBL F ·33<', {},
     "F01B: the device's X line shows 'F001 LBL F ·35' (program), the prose 'F001 LBL F ·33' (program) (35s)"),
    ("a quoted program line the screen does not show", "lesson.md", 'kind="program">K004 3<', 'kind="program">K004 +<', {},
     "M02: the device's X line shows 'K004 3' (program)"),
    ("program entry quoted as resuming at F's last line after a run", "lesson.md", 'v="G01A" kind="program">PRGM TOP<',
     'v="G01A" kind="program">F006 RTN<', {}, "G01A: the device's X line shows 'PRGM TOP' (program)"),
    ("a program entered with the wrong key", "lesson.md", "```keys F01C after=F01B\n2 × 3 +\n", "```keys F01C after=F01B\n2 × 3 −\n", {},
     "F01C: printed keys and vector disagree in 33s mode: DIFF"),
]
CONTROLS_FOR["num-04-percent-and-powers-of-ten"] = [
    ("a small number quoted in FIX form, where the display falls back to scientific", "lesson.md",
     'v="C06">4.00E-3<', 'v="C06">0.00<', {}, "D-C06: the prose shows '0.00'"),
    ("% keyed as %CHG", "lesson.md", "```keys C01\n80 ENTER 15 GOLD %\n", "```keys C01\n80 ENTER 15 BLUE %CHG\n", {},
     "C01: printed keys and vector disagree in 33s mode"),
]
CONTROLS_FOR["eq-02-formulas"] = [
    ("the letter C put on the TAN key", "lesson.md", "F is on the Σ+ key and C on LN", "F is on the Σ+ key and C on TAN", {},
     "the text puts the letter C on the TAN key, and it isn't there"),
    ("a SOLVE root's view under the wrong letter", "lesson.md", 'kind="view">W=3.5000<', 'kind="view">A=3.5000<', {},
     "S01: the device's X line shows 'W=3.5000' (view)"),
    ("a SOLVE root quoted as a plain value (before firmware 035)", "lesson.md",
     'The X line shows <disp v="S01" kind="view">W=3.5000</disp>', 'X shows <disp v="S01">3.5000</disp>', {},
     "S01: working through in order, X shows 'W=3.5000' (view), the prose '3.5000'"),
    ("solved for the wrong letter", "lesson.md", "GOLD EQN GOLD SOLVE F 100 R/S", "GOLD EQN GOLD SOLVE C 100 R/S", {},
     "T02: printed keys and vector disagree in 33s mode"),
]
CONTROLS_FOR["eq-04-rearranging-a-formula"] = [
    # Casimir's SOLVE on letters (CAS 038, firmware 99a62eb): the report's rows are the device's text, read row by row.
    ("the answer's row quoted in the hand's / for ÷", "lesson.md", 'kind="message">R=V÷I<', 'kind="message">R=V/I<', {},
     "C02:"),
    ("Casimir's form quoted as the hand's", "lesson.md", 'kind="message">C=5×F÷9-160÷9<', 'kind="message">C=(F-32)÷1.8<',
     {}, "F02:"),
    ("SOLVE pressed without the CAS menu's ▸", "lesson.md", "```keys C01\nGOLD EQN RCL V = RCL I × RCL R ENTER CAS ▸ SOLVE R\n",
     "```keys C01\nGOLD EQN RCL V = RCL I × RCL R ENTER CAS SOLVE R\n", {}, "C01:"),
    ("a row the report does not have", "vectors.txt", "SST SST | %CASROW=I≠0\n", "SST SST | %CASROW=V≠0\n", {},
     "%CASROW=V≠0"),
    ("the check's numbers stored the wrong way round", "lesson.md", "C C 12 STO V 3 STO I\n", "C C 3 STO V 12 STO I\n", {},
     "K01: printed keys and vector disagree"),
    # Unit 094 (decision 98): ENTER on an answer row copies the answer into X, and EVAL evaluates; the old key fails.
    ("ENTER pressed where EVAL evaluates", "lesson.md", "GOLD EQN CAS ▸ SOLVE R ▼ EVAL\n```\n\nEVAL on",
     "GOLD EQN CAS ▸ SOLVE R ▼ ENTER\n```\n\nEVAL on", {}, "K02: printed keys and vector disagree"),
]
CONTROLS_FOR["eq-03-two-answers-and-inequalities"] = [
    # | separates a slip's fields (check.py splits on it), so an absolute value may not sit in a slip's maths.
    ("an absolute value in a slip's maths", "lesson.md", "Square each first: $49 − 16$.", "Square each first: $|49 − 16|$.", {},
     "a | inside a maths span on a slip line"),
    # An absolute value's bars outside its span (CP2B's own first form, abacus #7372): half the expression is prose.
    ("an absolute value's bars outside its span", "lesson.md", "prompt: $|x − 2| = 5$ has two answers.",
     "prompt: |$x − 2$| = 5 has two answers.", {}, "prompt: |$x − 2$| = 5 has tw'; put the whole expression in the span"),
    # On E01, not A03: A04's why block names A03's 8, so a wrong A03 quote stops at the why check first.
    ("the other root quoted", "lesson.md", 'kind="view">X=3.0000<', 'kind="view">X=-5.0000<', {},
     "E01: the device's X line shows 'X=3.0000' (view)"),
    ("a guess keyed without its sign", "lesson.md", "```keys A04 after=A03\n0 STO X 10 +/− ",
     "```keys A04 after=A03\n0 STO X 10 ", {}, "A04: printed keys and vector disagree in 33s mode"),
    # A computed answer's working (abacus #6439): a wrong typed answer is caught by the core, not only a reader.
    ("a typed answer its working does not give", "vectors.txt", "CP2A | checkpoint, unit 2: the answer typed | MODE33 FIX4 5 | X=5",
     "CP2A | checkpoint, unit 2: the answer typed | MODE33 FIX4 6 | X=6", {},
     "item CP2A: its working CP2AW gives 5, not the typed answer 6"),
    ("a computed answer with no working", "vectors.txt", "CP2BW | CP2B's working: 5 + 2 | MODE33 FIX4 5 ENTER 2 + | X=7\n", "", {},
     "item CP2B: a computed answer needs its working, vector CP2BW"),
    ("working: none on an item whose working is there", "lesson.md", "topics: solve-guesses\nanswer: type\ncalculator: yes\n",
     "topics: solve-guesses\nanswer: type\ncalculator: yes\nworking: none\n", {},
     "item EQ3M1: working: none, but vector EQ3M1W is there"),
    ("a working: line that is not none", "lesson.md", "topics: solve-guesses\nanswer: type\ncalculator: yes\n",
     "topics: solve-guesses\nanswer: type\ncalculator: yes\nworking: SOLVE\n", {},
     "item EQ3M1: working: is none"),
]
CONTROLS_FOR["lin-01-slope-and-intercept"] = [
    ("the slope keyed run over rise", "lesson.md", "```keys L01\n13 ENTER 9 − 5 ENTER 3 − ÷\n",
     "```keys L01\n5 ENTER 3 − 13 ENTER 9 − ÷\n", {}, "L01: printed keys and vector disagree in 33s mode"),
    ("a vertical line's message misquoted", "lesson.md", 'v="L07" kind="message">DIVIDE BY 0<',
     'v="L07" kind="message">INVALID DATA<', {}, "L07: the device's X line shows 'DIVIDE BY 0' (message)"),
    ("the intercept quoted as the slope", "lesson.md", 'v="L03">3.0000<', 'v="L03">2.0000<', {},
     "D-L03: the prose shows '2.0000'"),
]
CONTROLS_FOR["lin-02-lines-through-data"] = [
    ("a point entered x first (the Σ+ order reversed)", "lesson.md", "```keys D01\nGOLD CLEAR Σ 3 ENTER 1 Σ+\n",
     "```keys D01\nGOLD CLEAR Σ 1 ENTER 3 Σ+\n", {}, "D01: printed keys and vector disagree in 33s mode"),
    ("the statistics not cleared first", "lesson.md", "```keys D01\nGOLD CLEAR Σ 3 ENTER 1 Σ+\n",
     "```keys D01\n3 ENTER 1 Σ+\n", {}, "D01: printed keys and vector disagree in 33s mode"),
    ("r quoted with the sign of the falling set", "lesson.md", 'v="D05" m="33s,35s">0.9851<', 'v="D05" m="33s,35s">-0.9851<', {},
     "D-D05: the prose shows '-0.9851'"),
    ("Σ− taken as removing the last point, whatever its values", "lesson.md", "```keys W02A after=W01\n11 ENTER 5 GOLD Σ−\n",
     "```keys W02A after=W01\nGOLD Σ−\n", {}, "W02A: printed keys and vector disagree in 33s mode"),
]
CONTROLS_FOR["lin-03-when-a-line-does-not-fit"] = [
    # One exercise, headed "## Exercise" and unnumbered, is exercise 1 of the unit's problems: a twin may not work it.
    ("a twin with the operands of the lesson's single exercise", "lesson.md",
     "Something that doubles each step: 2, 4, 8, 16 and 32 at $x = 1$ to 5. Look at the points first: how\n"
     "much does each step add? Then find $r$, and use the line at $x = 1$, at $x = 3$ and at $x = 6$. Is a line a\n"
     "good model?\n",
     "Five points, (0, 8), (1, 5), (2, 4), (3, 5) and (4, 8), mirror each other about the middle one. What is $b$?\n", {},
     "item AV1T1 works the same operands as lin-03 exercise 1 in its unit"),
    ("q(2) keyed as 1, its sign lost", "lesson.md", "0 ENTER 1 Σ+ 1 +/− ENTER 2 Σ+", "0 ENTER 1 Σ+ 1 ENTER 2 Σ+", {},
     "Q01: printed keys and vector disagree in 33s mode"),
    ("the curve's r quoted as a weak rising fit", "lesson.md", 'v="Q02">0.0000<', 'v="Q02">0.3000<', {},
     "D-Q02: the prose shows '0.3000'"),
    ("the doubling estimate quoted as the doubling", "lesson.md", 'v="E01D">34.0000<', 'v="E01D">64.0000<', {},
     "D-E01D: the prose shows '64.0000'"),
    ("flat data's r quoted as 0 instead of the refusal", "lesson.md", 'v="F01" kind="message">STAT ERROR<',
     'v="F01">0.0000<', {}, "F01: working through in order, X shows 'STAT ERROR' (message)"),
]
CONTROLS_FOR["poly-01-evaluating-a-polynomial"] = [
    ("the stack filled with two ENTERs, not three", "lesson.md", "```keys H02\n2 ENTER ENTER ENTER 2 ×",
     "```keys H02\n2 ENTER ENTER 2 ×", {}, "H02: printed keys and vector disagree in 33s mode"),
    ("a coefficient's sign lost (+ 3 for − 3)", "lesson.md", "```keys H01B after=H01C\n−\n",
     "```keys H01B after=H01C\n+\n", {}, "H01B: printed keys and vector disagree in 33s mode"),
    ("the missing power's 0 left out", "lesson.md", "   2 ENTER ENTER ENTER 1 × 0 + × 2 − × 1 +\n",
     "   2 ENTER ENTER ENTER 1 × 2 − × 1 +\n", {}, "E01: printed keys and vector disagree in 33s mode"),
]
CONTROLS_FOR["poly-02-roots-with-solve"] = [
    # A typed answer judged within a tolerance (X#c,t) is still an answer to the twin rules: here CP5B's 5 on root.
    ("a twin's within-tolerance answer equal to the checkpoint's",
     [("lesson.md", "twin: S03\ntopics: polynomial\n", "twin: S03\ntopics: root\n"),
      ("vectors.txt", "MODE33 FIX4 6 | X#6,1E-30", "MODE33 FIX4 5 | X#5,1E-30")], None, None, {},
     "item RT1T1: twin's answer 5 is checkpoint CP5B's"),
    ("a <mode> span naming a mode that does not exist", "lesson.md", '<mode m="35s,STU">: in this mode', '<mode m="35s,STV">: in this mode', {},
     "STV is not one of 33s 35s STU"),
    ("the message left showing before the next example (the 35s and STU key only clears it)", "lesson.md",
     "```keys N02 after=N01\nC\n```\n", "", {}, "E01A: working through in order, X holds +1E+0, the vector says -1 (35s)"),
    ("guesses that straddle two roots (0 and 2.5) quoted as the first", "lesson.md",
     "```keys S01 after=R05\n0 STO X 1.5 GOLD EQN", "```keys S01 after=R05\n0 STO X 2.5 GOLD EQN", {},
     "S01: printed keys and vector disagree in 33s mode"),
    ("a sign misread in the table of values", "lesson.md", 'v="R04">-0.3750<', 'v="R04">0.3750<', {},
     "D-R04: the prose shows '0.3750'"),
    ("x² + 1 quoted as having a root", "lesson.md", 'v="N01" kind="message">NO ROOT FND<',
     'v="N01" kind="view">X=0.0000<', {}, "N01: the device's X line shows 'NO ROOT FND' (message)"),
]
CONTROLS_FOR["poly-03-the-quadratic-formula"] = [
    ("b stored without its sign", "lesson.md", "```keys Q01\n1 STO A 4 +/− STO B 3 STO C\n",
     "```keys Q01\n1 STO A 4 STO B 3 STO C\n", {}, "Q01: printed keys and vector disagree in 33s mode"),
    ("dividing by 2 instead of 2a in the exercise", "lesson.md", "```keys E01B after=E01\nRCL B +/− RCL D √x + 2 RCL A × ÷\n",
     "```keys E01B after=E01\nRCL B +/− RCL D √x + 2 ÷\n", {}, "E01B: printed keys and vector disagree in 33s mode"),
    ("a negative discriminant's refusal misquoted", "lesson.md", 'v="N02" kind="message">SQRT(NEG)<',
     'v="N02" kind="message">INVALID DATA<', {}, "N02: the device's X line shows 'SQRT(NEG)' (message)"),
]
CONTROLS_FOR["poly-04-complex-roots"] = [
    ("33s: a pair typed real part first", "lesson.md", "```keys C01A mode=33s\n1 ENTER 0\n",
     "```keys C01A mode=33s\n0 ENTER 1\n", {}, "C01A: printed keys and vector disagree in 33s mode"),
    ("33s: the imaginary part quoted as the X line", "lesson.md", '<disp v="R01" m="33s">-1.0000<',
     '<disp v="R01" m="33s">2.0000<', {}, "D-R01: the prose shows '2.0000'"),
    ("a root's i part quoted with the wrong sign", "lesson.md", 'v="R01" m="35s,STU">-1.0000i2.0000<', 'v="R01" m="35s,STU">-1.0000i-2.0000<', {},
     "D-R01: the prose shows '-1.0000i-2.0000'"),
    ("−b typed without ENTER (the −2 runs into the 0 of 0 i 4)", "lesson.md", "```keys R01\n2 +/− ENTER 0 BLUE CMPLX i 4 + 2 ÷\n",
     "```keys R01\n2 +/− 0 BLUE CMPLX i 4 + 2 ÷\n", {}, "R01: printed keys and vector disagree in 35s mode"),
    ("the conjugate checked with its i part's sign lost", "lesson.md", "```keys H02A\n1 +/− BLUE CMPLX i 2 +/−\n",
     "```keys H02A\n1 +/− BLUE CMPLX i 2\n", {}, "H02A: printed keys and vector disagree in 35s mode"),
]
CONTROLS_FOR["poly-05-an-expression-you-can-hold"] = [
    # The expression rules (G3, 082): a plain quote where the glass draws, Y's one-line form, and an expression
    # expectation that passes from the setup but not on the student's carried device.
    ("X's expression quoted as its line, where the glass draws it", "lesson.md", '<disp v="B02" kind="drawn">3X^2-4</disp>',
     "<disp v=\"B02\">'3×X^2-4'</disp>", {}, "B02: working through in order, the glass shows '3X^2-4' (drawn)"),
    ("Y's one-line form quoted without its ×", "lesson.md", "<disp v=\"B03\" kind=\"y\">'3×X^2-4'<",
     "<disp v=\"B03\" kind=\"y\">'3X^2-4'<", {},
     "B03: the device's line above X shows ''3×X^2-4'' (value), the prose ''3X^2-4'' (y)"),
    # Since unit 084 the carried device reaches E01 with N01's doubled expression in Y.
    ("exercise 1 expecting nothing held in Y, true only from the setup", "vectors.txt",
     "| %XEXPR=2×X+5=11 %XDRAWN=2X+5=11\n", "| %XEXPR=2×X+5=11 %XDRAWN=2X+5=11 %YEXPR=none\n", {},
     "E01: working through in order, Y's expression is (3×X^2-4)×2, the vector says none (STU)"),
    ("→EQN pressed without EQN MORE's ▸", "lesson.md", "```keys L02 after=L01\n▸ →EQN\n", "```keys L02 after=L01\n→EQN\n", {},
     "L02: printed keys and vector disagree"),
    ("the doubled expression quoted tidied, as the calculator does not write it", "lesson.md",
     '<disp v="N01" kind="drawn">(3X^2-4)·2<', '<disp v="N01" kind="drawn">6X^2-8<', {}, "N01: working through in order"),
]
CONTROLS_FOR["exp-01-growth-and-decay"] = [
    ("4% growth keyed as a factor of 0.04", "lesson.md", "```keys G01\n500 ENTER 1.04 ENTER 10 yˣ ×\n",
     "```keys G01\n500 ENTER 0.04 ENTER 10 yˣ ×\n", {}, "G01: printed keys and vector disagree in 33s mode"),
    ("15% loss keyed as a factor of 1.15", "lesson.md", "   18000 ENTER 0.85 ENTER 4 yˣ ×\n",
     "   18000 ENTER 1.15 ENTER 4 yˣ ×\n", {}, "E02: printed keys and vector disagree in 33s mode"),
    ("the decay quoted as halfway between 20 and 10", "lesson.md", 'v="D01" m="33s,35s">14.1421<', 'v="D01" m="33s,35s">15.0000<', {},
     "D-D01: the prose shows '15.0000'"),
]
CONTROLS_FOR["exp-02-the-number-e"] = [
    # Readers of 12-24 met block names, which the page never prints, in four lessons (abacus #31910).
    ("a block's name in the prose, as it stood until 12-25", "lesson.md", "with the factor you found for twelve shares, and",
     "with L01's factor, and", {}, "the text names the block L01, a name the page never shows"),
    ("a monthly rate keyed as the yearly one (no ÷ 12)", "lesson.md", "```keys C02\n1000 ENTER 0.06 ENTER 12 ÷ 1 + 12 yˣ ×\n",
     "```keys C02\n1000 ENTER 0.06 1 + 12 yˣ ×\n", {}, "C02: printed keys and vector disagree in 33s mode"),
    ("continuous growth keyed with 10ˣ for eˣ", "lesson.md", "```keys G01\n1000 ENTER 0.06 eˣ ×\n",
     "```keys G01\n1000 ENTER 0.06 GOLD 10ˣ ×\n", {}, "G01: printed keys and vector disagree in 33s mode"),
    ("the limit quoted as e to more places than FIX 4 shows", "lesson.md", 'v="L03" m="33s,35s">2.7183<', 'v="L03" m="33s,35s">2.71828<', {},
     "D-L03: the prose shows '2.71828'"),
]
CONTROLS_FOR["exp-03-logarithms"] = [
    ("the division the wrong way round (log 1.04 ÷ log 2)", "lesson.md", "```keys S01\n2 GOLD LOG 1.04 GOLD LOG ÷\n",
     "```keys S01\n1.04 GOLD LOG 2 GOLD LOG ÷\n", {}, "S01: printed keys and vector disagree in 33s mode"),
    ("LOG keyed without its gold shift", "lesson.md", "```keys L01\n1000 GOLD LOG\n", "```keys L01\n1000 LOG\n", {},
     "'LOG': no key has that legend on its face"),
    ("the half-life quoted as negative", "lesson.md", 'v="H01" m="33s,35s">6.5788<', 'v="H01" m="33s,35s">-6.5788<', {},
     "D-H01: the prose shows '-6.5788'"),
]
CONTROLS_FOR["exp-04-exponential-equations"] = [
    ("EXP( typed without ▶ out of its parentheses", "lesson.md", "```keys Q01\nGOLD EQN eˣ RCL X ▶ = 3 × RCL X ENTER\n",
     "```keys Q01\nGOLD EQN eˣ RCL X = 3 × RCL X ENTER\n", {}, "Q01: printed keys and vector disagree in 33s mode"),
    ("guesses that straddle both roots (0 and 2)", "lesson.md", "```keys S01 after=Q04\n0 STO X 1 GOLD EQN",
     "```keys S01 after=Q04\n0 STO X 2 GOLD EQN", {}, "S01: printed keys and vector disagree in 33s mode"),
    ("a sign misread at x = 1", "lesson.md", 'v="Q03" m="33s,35s">-0.2817<', 'v="Q03" m="33s,35s">0.2817<', {}, "D-Q03: the prose shows '0.2817'"),
]
CONTROLS_FOR["trig-01-degrees-and-radians"] = [
    ("the radians example quoted as if still in degrees", "lesson.md", 'v="A02" m="33s,35s">-0.9880<', 'v="A02" m="33s,35s">0.5000<', {},
     "D-A02: the prose shows '0.5000'"),
    ("the status band quoted as DEG", "lesson.md", 'v="A02" kind="status">RAD<', 'v="A02" kind="status">DEG<', {},
     "A02: the status band shows"),
    ("the exercise's sine left in radians (DEG not set)", "lesson.md", "   BLUE ∡MODE DEG 45 SIN\n", "   45 SIN\n", {},
     "E03: printed keys and vector disagree in 33s mode"),
]
CONTROLS_FOR["trig-02-right-triangles"] = [
    ("an inverse function's power left plain", "lesson.md", "$\\sin^{-1}$, $\\cos^{-1}$", "sin⁻¹, $\\cos^{-1}$", {},
     "a plain sin⁻¹ that is not a recorded key"),
    ("the ladder's height taken with cos (the adjacent side)", "lesson.md", "```keys L01\n5 ENTER 70 SIN ×\n",
     "```keys L01\n5 ENTER 70 COS ×\n", {}, "L01: printed keys and vector disagree in 33s mode"),
    ("an angle from SIN instead of ASIN", "lesson.md", "```keys A01\n3 ENTER 5 ÷ GOLD ASIN\n", "```keys A01\n3 ENTER 5 ÷ SIN\n", {},
     "A01: printed keys and vector disagree in 33s mode"),
    ("the tree's height quoted from the wrong ratio (12 ÷ tan 35)", "lesson.md", 'v="T01" m="33s,35s">8.4025<', 'v="T01" m="33s,35s">17.1378<', {},
     "D-T01: the prose shows '17.1378'"),
]
CONTROLS_FOR["trig-03-the-unit-circle"] = [
    ("cos 120 quoted with the sign of the right-hand side", "lesson.md", 'v="U01">-0.5000<', 'v="U01">0.5000<', {},
     "D-U01: the prose shows '0.5000'"),
    ("ASIN 0.5 quoted as the other angle", "lesson.md", 'v="U07">30.0000<', 'v="U07">150.0000<', {},
     "D-U07: the prose shows '150.0000'"),
    ("a negative angle keyed without its sign", "lesson.md", "```keys U09\n30 +/− SIN\n", "```keys U09\n30 SIN\n", {},
     "U09: printed keys and vector disagree in 33s mode"),
]
CONTROLS_FOR["trig-04-polar-and-rectangular"] = [
    ("->POL with x and y the wrong way round", "lesson.md", "```keys P01\n4 ENTER 3 BLUE ANGLE →POL\n",
     "```keys P01\n3 ENTER 4 BLUE ANGLE →POL\n", {}, "P01: printed keys and vector disagree in 33s mode"),
    ("the second-quadrant angle quoted as ATAN gives it", "lesson.md", 'v="Q01" m="33s,35s">126.8699<', 'v="Q01" m="33s,35s">-53.1301<', {},
     "D-Q01: the prose shows '-53.1301'"),
    ("->REC with r and the angle the wrong way round", "lesson.md", "```keys R01\n30 ENTER 10 BLUE ANGLE →REC\n",
     "```keys R01\n10 ENTER 30 BLUE ANGLE →REC\n", {}, "R01: printed keys and vector disagree in 33s mode"),
]
CONTROLS_FOR["vec-01-vectors"] = [
    ("a vector's two numbers typed the wrong way round", "lesson.md", "```keys A01\nBLUE CMPLX [ 3 GOLD , 1 ENTER",
     "```keys A01\nBLUE CMPLX [ 1 GOLD , 3 ENTER", {}, "A01: printed keys and vector disagree in 35s mode"),
    ("the sum quoted as the first move, unchanged", "lesson.md", 'v="A01">[4.00,5.00]<', 'v="A01">[3.00,1.00]<', {},
     "D-A01: the prose shows '[3.00,1.00]'"),
    ("a length quoted as the sum of the numbers", "lesson.md", 'v="L01">5.00<', 'v="L01">7.00<', {},
     "D-L01: the prose shows '7.00'"),
    # T364: the student run reads a vector on the stack (report.c's level_text). A vector that says Y is 0 after S03
    # holds from a fresh start, but a student working through has the last example's vector there.
    ("S03's Y as a fresh start leaves it", "vectors.txt", "2 / | X=[3,4]\n", "2 / | X=[3,4] Y=0\n", {},
     "S03: working through in order, Y holds ["),
]
CONTROLS_FOR["vec-02-the-dot-product"] = [
    ("the dot product taken as a sum, not a product", "lesson.md", "```keys D01\nBLUE CMPLX [ 1 GOLD , 2 ENTER BLUE CMPLX [ 3 GOLD , 4 ×\n",
     "```keys D01\nBLUE CMPLX [ 1 GOLD , 2 ENTER BLUE CMPLX [ 3 GOLD , 4 +\n", {}, "D01: printed keys and vector disagree in 35s mode"),
    ("a right angle quoted as a dot product of 1", "lesson.md", 'v="R01">0.00<', 'v="R01">1.00<', {},
     "D-R01: the prose shows '1.00'"),
    ("the angle quoted without its rounding mark in STU", "lesson.md", 'v="A01D" m="STU">≈14.25<', 'v="A01D" m="STU">14.25<', {},
     "D-A01D: the device draws ≈ before X's number, the prose no mark (STU)"),
    ("the length along taken over |v| squared but quoted as over |v|", "lesson.md", 'v="P01">5.20<', 'v="P01">1.04<', {},
     "D-P01: the prose shows '1.04'"),
]
CONTROLS_FOR["sys-01-two-equations-at-once"] = [
    ("a pair that fits one equation quoted as fitting both", "lesson.md", 'v="C01">40.0000<', 'v="C01">37.0000<', {},
     "D-C01: the prose shows '37.0000'"),
    ("elimination done the wrong way round: (37 - 15) x 2", "lesson.md", "```keys L01\n37 ENTER 2 ENTER 15 × −\n",
     "```keys L01\n37 ENTER 15 − 2 ×\n", {}, "L01: printed keys and vector disagree in 33s mode"),
    ("no solution read off a 0 = 0", "lesson.md", 'v="E02">3.0000<', 'v="E02">0.0000<', {},
     "D-E02: the prose shows '0.0000'"),
    ("the fruit's bottom taken the wrong way round: 0.75 - 1.25", "lesson.md", "6 × − 1.25 ENTER 0.75 − ÷\n```\n\nX shows",
     "6 × − 0.75 ENTER 1.25 − ÷\n```\n\nX shows", {}, "F01: printed keys and vector disagree in 33s mode"),
]
CONTROLS_FOR["sys-02-the-built-in-solvers"] = [
    ("A and B typed the wrong way round", "lesson.md", "```keys T01 after=T01B\n2 R/S 3 R/S 37 R/S",
     "```keys T01 after=T01B\n3 R/S 2 R/S 37 R/S", {}, "T01: printed keys and vector disagree in 35s mode"),
    ("y quoted as x's value", "lesson.md", 'kind="view">Y=7.0000<', 'kind="view">Y=8.0000<', {},
     "T02: the device's X line shows 'Y=7.0000' (view)"),
    ("the list opened without NEW (only right on a fresh list)", "lesson.md", "```keys T01Z\nGOLD EQN NEW\n",
     "```keys T01Z\nGOLD EQN\n", {}, "T01Z: printed keys and vector disagree in 35s mode"),
    ("one line twice quoted as no solution", "lesson.md", 'kind="message">MULT SOLUTION<',
     'kind="message">NO SOLUTION<', {}, "N02: the device's X line shows 'MULT SOLUTION' (message)"),
]
CONTROLS_FOR["mat-01-matrices"] = [
    ("the weekend multiplied, not added", "lesson.md", "```keys A02 after=A01\n+\n", "```keys A02 after=A01\n×\n", {},
     "A02: printed keys and vector disagree in STU mode"),
    ("the prices typed as a column where the row is meant", "lesson.md", "9 ENTER NEW 1 2 3 ENTER 7 ENTER ×",
     "9 ENTER NEW 2 1 3 ENTER 7 ENTER ×", {}, "Z01: printed keys and vector disagree in STU mode"),
    ("B times A quoted as A times B", "lesson.md", '<disp v="O02" kind="drawn">[[44,24],[100,53]]<',
     '<disp v="O02" kind="drawn">[[71,22],[87,26]]<', {}, "O02: the device's glass shows '[[44,24],[100,53]]' (drawn)"),
    ("a transpose read along its rows", "vectors.txt", "%XEXPR=[[1,4],[2,5],[3,6]] %XDRAWN=[[1,4],[2,5],[3,6]]",
     "%XEXPR=[[1,2],[3,4],[5,6]] %XDRAWN=[[1,2],[3,4],[5,6]]", {}, "R01"),
    ("a why block with an entry no example shows", "lesson.md", "the 5 pies at 7 dollars make 35.",
     "the 5 pies at 7 dollars make 34.", {}, "a why block under M01 names 34, which its example does not show"),
]
CONTROLS_FOR["mat-02-determinant-and-inverse"] = [
    ("the inverse asked for where the determinant is meant", "lesson.md", "2 ENTER 3 ENTER DET\n", "2 ENTER 3 ENTER INV\n", {},
     "D01: printed keys and vector disagree in STU mode"),
    ("the determinant taken as ad + bc", "vectors.txt", "ENTER 2 ENTER 5 ENTER MATDET | X=14", "ENTER 2 ENTER 5 ENTER MATDET | X=26", {}, "E01"),
    ("an inverse quoted without its division", "lesson.md", 'v="I01" kind="drawn">[[3,-1],[-2,4]]÷10<',
     'v="I01" kind="drawn">[[3,-1],[-2,4]]<', {}, "I01: the device's glass shows '[[3,-1],[-2,4]]÷10' (drawn)"),
    ("the cross product the other way round", "lesson.md", 'v="C01" kind="drawn">[[-6,6,-3]]<',
     'v="C01" kind="drawn">[[6,-6,3]]<', {}, "C01: the device's glass shows '[[-6,6,-3]]' (drawn)"),
    ("NORM looked for on the wrong page", "lesson.md", "RCL C ▸ ▸ NORM\n", "RCL C ▸ NORM\n", {},
     "C03: printed keys and vector disagree in STU mode"),
]
CONTROLS_FOR["mat-03-solving-systems-with-matrices"] = [
    ("the totals typed before the matrix", "lesson.md", "```keys E01\n   GOLD EQN CAS ▸ ▸ ▸ NEW 2 2 4", "```keys E01\n   GOLD EQN CAS ▸ ▸ ▸ NEW 2 1 4", {},
     "E01: printed keys and vector disagree in STU mode"),
    ("a pair with no solution quoted as having many", "lesson.md", 'v="N03" kind="message">NO SOLUTION<',
     'v="N03" kind="message">MULT SOLUTION<', {}, "N03: the device's X line shows 'NO SOLUTION' (message)"),
    ("the row of 0s counted in the rank", "vectors.txt", "2 ENTER 2 ENTER 6 ENTER MATRANK | X=1", "2 ENTER 2 ENTER 6 ENTER MATRANK | X=2", {}, "K03"),
    ("the message not cleared first", "lesson.md", "```keys K01 after=N04\nC GOLD EQN", "```keys K01 after=N04\nGOLD EQN", {}, "K01"),
    ("x and y read the wrong way round", "lesson.md", 'v="R01" kind="drawn">[[1,0,8],[0,1,7]]<',
     'v="R01" kind="drawn">[[1,0,7],[0,1,8]]<', {}, "R01: the device's glass shows '[[1,0,8],[0,1,7]]' (drawn)"),
]
CONTROLS_FOR["mat-04-eigenvalues"] = [
    ("the eigenvalues read off the diagonal", "lesson.md", 'v="G03" kind="message">X=5<', 'v="G03" kind="message">X=4<', {},
     "G03: the device's X line shows 'X=5' (message)"),
    ("the other eigenvalue's page copied", "lesson.md", "```keys P02 after=P01\n▼ ENTER\n", "```keys P02 after=P01\n▼ ▼ ENTER\n", {},
     "P02: printed keys and vector disagree in STU mode"),
    ("the week's matrix multiplied on the wrong side", "lesson.md", "```keys L02 after=L01\nRCL M x↔y ×\n", "```keys L02 after=L01\nRCL M ×\n", {},
     "L02: printed keys and vector disagree in STU mode"),
    ("an eigenvector with its sign lost", "vectors.txt", "MATEIGVC SST ENTER | %XEXPR=[[1],[-2]] %XDRAWN=[[1],[-2]]",
     "MATEIGVC SST ENTER | %XEXPR=[[1],[2]] %XDRAWN=[[1],[2]]", {}, "P02"),
    ("complex answers looked for with CPLX left off", "lesson.md", "C ▸ ▸ CPLX EIGEN ▼\n", "C ▸ ▸ EIGEN ▼\n", {},
     "R02: printed keys and vector disagree in STU mode"),
]
CONTROLS_FOR["seq-01-sequences-and-sums"] = [
    ("the nth term with n steps, not n - 1", "lesson.md", "```keys A01\n20 ENTER 14 ENTER 2 × +\n",
     "```keys A01\n20 ENTER 15 ENTER 2 × +\n", {}, "A01: printed keys and vector disagree in 33s mode"),
    ("the geometric sum quoted as the next term", "lesson.md", 'v="G02">3,069.0000<', 'v="G02">3,072.0000<', {},
     "D-G02: the prose shows '3,072.0000'"),
    ("the loop's row k as 20 + 2k (one row out)", "lesson.md", "IP 2 × 18 + STO + T BLUE ISG I GOLD GTO W RCL T",
     "IP 2 × 20 + STO + T BLUE ISG I GOLD GTO W RCL T", {}, "P01B: printed keys and vector disagree in 33s mode"),
]
CONTROLS_FOR["cnt-01-counting"] = [
    ("a team counted with order (Pn,r for Cn,r)", "lesson.md", "```keys C01\n10 ENTER 3 BLUE PROB Cn,r\n",
     "```keys C01\n10 ENTER 3 BLUE PROB Pn,r\n", {}, "C01: printed keys and vector disagree in 33s mode"),
    ("n and r typed the wrong way round", "lesson.md", "```keys P01\n10 ENTER 3 BLUE PROB Pn,r\n",
     "```keys P01\n3 ENTER 10 BLUE PROB Pn,r\n", {}, "P01: printed keys and vector disagree in 33s mode"),
    ("52! quoted with one power of ten too many", "lesson.md", 'v="F02" m="33s,35s">8.0658E67<', 'v="F02" m="33s,35s">8.0658E68<', {},
     "D-F02: the prose shows '8.0658E68'"),
]
CONTROLS_FOR["prob-01-probability"] = [
    # A problem written wholly in words reads its number words (abacus #7418): CP9B, "a fair coin is tossed twice ...
    # two heads", is [2, 2], so a twin working 2 and 2 works its numbers.
    ("a twin with the operands of a checkpoint written in words",
     [("lesson.md", "```keys H01T twin=H01\n13 ENTER 4 BLUE PROB Cn,r 52 ENTER 4 BLUE PROB Cn,r ÷\n```",
       "```keys H01T twin=H01\n2 ENTER 2 ×\n```"),
      ("vectors.txt", "MODE33 FIX4 13 ENTER 4 NCR 52 ENTER 4 NCR / | X=0.002641056422569027611044417767106843",
       "MODE33 FIX4 2 ENTER 2 * | X=4")], None, None, {},
     "keys block H01T works the same operands as CP9B in its unit"),
    ("the die game quoted as fair (expected value 0)", "lesson.md", 'v="X01" m="33s,35s">-0.1667<', 'v="X01" m="33s,35s">0.0000<', {},
     "D-X01: the prose shows '0.0000'"),
    ("not worked the wrong way round: 1/6 - 1", "lesson.md", "```keys N01\n1 ENTER 1 ENTER 6 ÷ −\n",
     "```keys N01\n1 ENTER 6 ÷ 1 −\n", {}, "N01: printed keys and vector disagree in 33s mode"),
    ("at least one 6 quoted without the not: (5/6)^4", "lesson.md", 'v="A02" m="33s,35s">0.5177<', 'v="A02" m="33s,35s">0.4823<', {},
     "D-A02: the prose shows '0.4823'"),
    ("the same seed shown without seeding again", "lesson.md",
     "7 BLUE SEED GOLD RAND STO A 7 BLUE SEED GOLD RAND RCL A −", "7 BLUE SEED GOLD RAND STO A GOLD RAND RCL A −",
     {}, "S01: printed keys and vector disagree in 33s mode"),
    ("a die face claimed far outside 1 to 6 (the tolerance is checked)", "vectors.txt", "| X#3.5,2.5", "| X#10,0.5", {},
     "R02"),
]
CONTROLS_FOR["lim-01-approaching-a-limit"] = [
    ("the function 1/x left plain", "lesson.md", "$\\frac{1}{x}$ near 0 settles on nothing.",
     "1/x near 0 settles on nothing.", {}, "a plain 1/x that is not a recorded key"),
    ("program L without x<>y: (x^2 - 1) divided the wrong way", "lesson.md",
     "GOLD LBL L ENTER GOLD x² 1 − x↔y 1 − ÷ BLUE RTN", "GOLD LBL L ENTER GOLD x² 1 − 1 − ÷ BLUE RTN", {},
     "P01A: printed keys and vector disagree in 33s mode"),
    ("two sides that disagree quoted as agreeing", "lesson.md", 'v="N04">-1.0000<', 'v="N04">1.0000<', {},
     "D-N04: the prose shows '1.0000'"),
    ("sin(x)/x quoted at FIX 4, hiding the approach", "lesson.md", 'v="S02" m="33s,35s">0.999983333<', 'v="S02" m="33s,35s">1.0000<', {},
     "D-S02: the prose shows '1.0000'"),
    ("the limit from below quoted as from above", "lesson.md", 'v="L04">1.9000<', 'v="L04">2.1000<', {},
     "D-L04: the prose shows '2.1000'"),
]
CONTROLS_FOR["lim-02-rates-of-change"] = [
    # A legend read as maths, left plain (abacus #7445): CP10A's own first form.
    ("a maths x² left plain", "lesson.md", "rate of change of $x^{2}$ from", "rate of change of x² from", {},
     "a plain x² that is not a recorded key"),
    ("program D without taking away d(1)", "lesson.md", "GOLD LBL D STO H 1 + GOLD x² 2 × 2 − RCL H ÷ BLUE RTN",
     "GOLD LBL D STO H 1 + GOLD x² 2 × RCL H ÷ BLUE RTN", {}, "P01A: printed keys and vector disagree in 33s mode"),
    ("the cancelled h = 1E-34 quoted as if it still gave 4", "lesson.md", 'v="D05" m="33s,35s">0.0000<', 'v="D05" m="33s,35s">4.0000<', {},
     "D-D05: the prose shows '4.0000'"),
    ("the average speed quoted as the speed at an instant", "lesson.md", 'v="A01">8.0000<', 'v="A01">4.0000<', {},
     "D-A01: the prose shows '4.0000'"),
    # A display set inside a sentence (T305 step 4, abacus #23186): A01's lead-in is the paragraph above it, the
    # average-rate display and the one prose paragraph before that, where the why block's 18 is. The clean lesson
    # is the green case. Each plant moves the 18 out of reach, or puts something between, and must be red.
    ("a why number in neither paragraph of the lead-in", "lesson.md",
     "Here the rise is the change in $d$, $18 − 2$,", "Here the rise is the change in $d$, $19 − 2$,", {},
     "a why block under A01 names 19, which its example does not show"),
    ("a why number two paragraphs before the display", "lesson.md",
     "average speed is $(18 − 2) ÷ (3 − 1)$. A function has such",
     "average speed is $(18 − 2) ÷ (3 − 1)$.\n\nA function has such", {},
     "a why block under A01 names 18, which its example does not show"),
    ("a heading between the display and the prose before it", "lesson.md",
     "how much $x$ changed:\n\n```math average-rate",
     "how much $x$ changed:\n\n## A planted heading\n\n```math average-rate", {},
     "a why block under A01 names 18, which its example does not show"),
    ("a second display between the prose and the display", "lesson.md",
     "how much $x$ changed:\n\n```math average-rate",
     "how much $x$ changed:\n\n```math\nx = 1\n```\n\n```math average-rate", {},
     "a why block under A01 names 18, which its example does not show"),
]
CONTROLS_FOR["int-01-area-under-a-curve"] = [
    ("a block's name in a why block", "lesson.md", "because: Each rectangle is as tall as", "because: As in A02, each rectangle is as tall as",
     {}, "the text names the block A02, a name the page never shows"),
    ("a block's name in an item's hint", "lesson.md", "| forgot to halve | Pair the first", "| forgot to halve | As A03 shows, pair the first",
     {}, "the text names the block A03, a name the page never shows"),
    ("the strips' heights at their left ends (k - 1)", "lesson.md",
     "GOLD LBL B RCL I BLUE POW IP 3 × RCL N ÷ GOLD x² 3 × RCL N ÷ STO + T BLUE ISG I GOLD GTO B RCL T",
     "GOLD LBL B RCL I BLUE POW IP 1 − 3 × RCL N ÷ GOLD x² 3 × RCL N ÷ STO + T BLUE ISG I GOLD GTO B RCL T", {},
     "P01A: printed keys and vector disagree in 33s mode"),
    ("three rectangles quoted as the true area", "lesson.md", 'v="A01">14.0000<', 'v="A01">9.0000<', {},
     "D-A01: the prose shows '9.0000'"),
    ("the integral's limits the wrong way round", "lesson.md", "GOLD EQN 0 ENTER 3 GOLD EQN GOLD ∫ X",
     "GOLD EQN 3 ENTER 0 GOLD EQN GOLD ∫ X", {}, "I01B: printed keys and vector disagree in 33s mode"),
]
CONTROLS_FOR["prob-01b-loot-boxes"] = [
    ("at least one in 100 quoted as 1 in 100 makes it certain", "lesson.md", 'v="P03" m="33s,35s">0.6340<', 'v="P03" m="33s,35s">1.0000<', {},
     "D-P03: the prose shows '1.0000'"),
    ("the pity timer's sum without taking 0.99^90 from 1", "lesson.md", "```keys T01\n1 ENTER 0.99 ENTER 90 yˣ − 0.01 ÷\n",
     "```keys T01\n0.99 ENTER 90 yˣ 0.01 ÷\n", {}, "T01: printed keys and vector disagree in 33s mode"),
    ("exactly one without the C(100, 1) ways", "lesson.md", "```keys K01\n100 ENTER 1 BLUE PROB Cn,r 0.01 × 0.99 ENTER 99 yˣ ×\n",
     "```keys K01\n0.01 0.99 ENTER 99 yˣ ×\n", {}, "K01: printed keys and vector disagree in 33s mode"),
]
CONTROLS_FOR["fn-02-a-table-of-values"] = [
    ("a label's line numbered from the program's top, not its own label", "lesson.md", 'kind="program">U008 RTN<',
     'kind="program">T022 RTN<', {}, "T01B: the device's X line shows 'U008 RTN' (program)"),
    ("the loop entered without IP", "lesson.md", "GOLD LBL U RCL I BLUE POW IP XEQ Q R/S", "GOLD LBL U RCL I XEQ Q R/S", {},
     "T01B: printed keys and vector disagree in 33s mode: DIFF"),
    ("a TABLE row misquoted (q(0) where q(1) is)", "lesson.md", 'kind="row">1.0000 0.0000<', 'kind="row">1.0000 3.0000<',
     {}, "B05: the device's X line shows"),
    ("a graph readout misquoted (the trace at x = 2.02 read as the lowest point)", "lesson.md",
     'kind="readout">x=2.0200 y=-0.9996<', 'kind="readout">x=2.0200 y=-1.0000<', {},
     "W03: the graph's readout shows 'x=2.0200 y=-0.9996'"),
    ("the fitted y axis misquoted", "lesson.md", 'kind="ymin">-1.8000<', 'kind="ymin">-1.0000<', {},
     "W02: the graph's ymin shows '-1.8000'"),
]
CONTROLS_FOR["fn-03-domain"] = [
    ("a stopped program quoted as stopped after the line that refused", "lesson.md",
     'v="S05" kind="program">S004 √x<', 'v="S05" kind="program">S005 RTN<', {},
     "S05: the device's X line shows 'S004 √x' (program)"),
    ("program entry quoted at the top while a program is stopped", "lesson.md",
     'v="D04" kind="program">R002 1/x<', 'v="D04" kind="program">PRGM TOP<', {},
     "D04: the device's X line shows 'R002 1/x' (program)"),
    ("the wrong error message", "lesson.md", 'v="S03" kind="message">SQRT(NEG)<',
     'v="S03" kind="message">DIVIDE BY 0<', {}, "S03: the device's X line shows 'SQRT(NEG)' (message)"),
    ("a negative input keyed with − instead of +/−", "lesson.md", "2 +/− XEQ R\n", "2 − XEQ R\n", {},
     "E01: printed keys and vector disagree in 33s mode"),
    ("GTO . with one dot: the prompt left waiting", "lesson.md", "```keys S07 after=S06\nGOLD GTO . .\n",
     "```keys S07 after=S06\nGOLD GTO .\n", {}, "S07: printed keys and vector disagree in 33s mode"),
]
# hms-01: every mode, with alg in STU alone (check.py's lesson_pairs, abacus #12198). The RPN vectors serve 33s, 35s
# and STU; the alg vectors STU's algebraic line.
CONTROLS_FOR["hms-01-hours-minutes-and-seconds"] = [
    ("HMS-> and ->HMS swapped in the first example", "lesson.md", "```keys H01\n2.3045 BLUE ANGLE HMS→\n",
     "```keys H01\n2.3045 BLUE ANGLE →HMS\n", {}, "H01: printed keys and vector disagree in 33s rpn mode"),
    ("the algebraic block typed number first, which is a SYNTAX ERROR", "lesson.md",
     "```keys H03 entry=alg\nBLUE ANGLE →HMS 1.5 ▶ ENTER\n", "```keys H03 entry=alg\n1.5 BLUE ANGLE →HMS ENTER\n", {},
     "H03: printed keys and vector disagree in STU alg mode"),
    ("Vega's declination quoted as typed, not as HMS-> gives it", "lesson.md", 'v="H05" m="33s,35s">38.7836<', 'v="H05" m="33s,35s">38.4701<',
     {}, "D-H05: the prose shows '38.4701'"),
    ("an algebraic keys block scoped to 33s mode", "lesson.md", "```keys H01 entry=alg\n",
     "```keys H01 entry=alg mode=33s\n", {}, "H01: entry=alg in 33s mode"),
    ("the widget's right ascension quoted to the catalog's minute, not the readout's", "lesson.md",
     'k="ra">18h 37m<', 'k="ra">18h 36m<', {}, "the prose quotes '18h 36m', the widget shows '18h 37m'"),
    ("the RPN vector's value wrong, caught in 33s before STU", "vectors.txt", "MODE33 FIX4 1.5 HMS | X=1.3\n",
     "MODE33 FIX4 1.5 HMS | X=1.5\n", {}, "vectors in 33s rpn mode"),
    ("no = between + 36 and ÷ 60, so ÷ goes first and only the 36 is divided", "lesson.md",
     "56.3 ÷ 60 ENTER + 36 ENTER ÷ 60 ENTER + 18 ENTER\n", "56.3 ÷ 60 ENTER + 36 ÷ 60 ENTER + 18 ENTER\n", {},
     "M01: printed keys and vector disagree in STU alg mode"),
]
# par-01: the parallax triangle and the parsec (astronomy-how-we-know unit 1).
CONTROLS_FOR["par-01-parallax"] = [
    ("arcseconds taken as degrees: TAN of 0.3136 degrees", "lesson.md", "```keys P01\n0.3136 ENTER 3600 ÷ TAN 1/x\n",
     "```keys P01\n0.3136 TAN 1/x\n", {}, "P01: printed keys and vector disagree in 33s mode"),
    ("the parallax taken as the distance (no 1/x)", "vectors.txt", "MODE33 FIX4 DEG 0.3136 INV | X=3.188775510204081632653061224489796",
     "MODE33 FIX4 DEG 0.3136 ENTER | X=3.188775510204081632653061224489796", {}, "vectors in 33s mode"),
    ("the range's ends swapped in the prose", "lesson.md", 'v="U02" m="33s,35s">1.3450<', 'v="U02" m="33s,35s">1.3500<', {},
     "D-U02: the prose shows '1.3500'"),
    ("Bessel's light-years quoted as he wrote them, not as the calculator gives them", "lesson.md",
     'v="P05" m="33s,35s">10.4004<', 'v="P05" m="33s,35s">10.3000<', {}, "D-P05: the prose shows '10.3000'"),
]
# sky-01: before you go out (astronomy-practice unit 1), STU with alg and rpn, with no calculator work since abacus
# #12844 (Michael on card astro-no-calc): no setup and no keys blocks, its items alone.
CONTROLS_FOR["sky-01-before-you-go-out"] = [
    ("a keys block put back in a lesson with no setup", "lesson.md", "than in a city. What five",
     "than in a city.\n\n```keys L01\n7 ENTER 2 −\n```\n\nWhat five", {},
     "front matter has no `setup:` keys"),
    ("an item offered the calculator with no setup", "lesson.md",
     "prompt: Work out $45 + 25$.\ntopics: column-addition\nanswer: type\ncalculator: no\n",
     "prompt: Work out $45 + 25$.\ntopics: column-addition\nanswer: type\ncalculator: yes\n", {},
     "front matter has no `setup:` keys"),
    ("a setup kept though no keys block is left", "lesson.md", "display: FIX 4\n",
     "display: FIX 4\nsetup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4\n", {},
     "front matter has a `setup:` but the lesson has no keys blocks"),
    ("an item given keys: with no setup to press them from", "lesson.md", "topics: light-pollution\n",
     "topics: light-pollution\nkeys: 6 ENTER 2 −\n", {}, "an item with keys: in a lesson without the calculator"),
    ("the country against the city answered 5 magnitudes, not 4", "vectors.txt", "MODE33 FIX4 4 ENTER | X=4\n",
     "MODE33 FIX4 4 ENTER | X=5\n", {}, "vectors in STU rpn mode"),
]
# sky-02: angles with your hand (astronomy-practice unit 2), STU with alg and rpn, with no calculator work since abacus
# #12844, its check on the stars led by the hand-ruler widget (primer's spec, #12867).
CONTROLS_FOR["sky-02-angles-with-your-hand"] = [
    ("a keys block put back in a lesson with no setup", "lesson.md", "hand? $5.37 − 5 = 0.37$ degrees",
     "hand?\n\n```keys S01\n5.37 ENTER 5 −\n```\n\n$5.37 − 5 = 0.37$ degrees", {},
     "front matter has no `setup:` keys"),
    ("the separation quoted to the catalog's third decimal, not the readout's", "lesson.md",
     'k="sep">5.37°<', 'k="sep">5.374°<', {}, "the prose quotes '5.374°', the widget shows '5.37°'"),
    ("a hand the widget does not offer", "lesson.md", "hand: three\n", "hand: palm\n", {},
     "hand is 'palm', not one of finger three fist"),
    ("the hand's shortfall answered 0.38, not 0.37", "vectors.txt", "MODE33 FIX4 0.37 ENTER | X=0.37\n",
     "MODE33 FIX4 0.37 ENTER | X=0.38\n", {}, "vectors in STU rpn mode"),
]
# The entry axis (decision 63), proven on the first lesson to offer entries.
# bin-01: counting in two symbols (computer-science unit 1; T65), a lesson with no device (tools/nodevice.py): its
# answers judged by judge.c and recomputed in docs/evidence/bin-01.py, its quotes found in their cached sources.
CONTROLS_FOR["bin-01-counting-in-two-symbols"] = [
    ("an expectation the recomputation does not give (44 as 101110)", "vectors.txt", "| - | BASE=2:101100\n",
     "| - | BASE=2:101110\n", {}, "evidence: BN1C: vectors.txt says BASE=2:101110"),
    ("a slip whose value is the answer itself", "vectors.txt",
     "BN1DA | slip: every column added with no carry | - | BASE=2:1100\n",
     "BN1DA | slip: every column added with no carry | - | BASE=2:10010\n", {},
     "slip BN1DA (no carries) gives the answer itself"),
    # a slip whose value the answer does not take, but which takes the answer: BN1E's 00001111 read in base 2 is 15
    # (abacus #20228, T250); of the slip checks only the answer judged against each slip sees it (the recomputation
    # in docs/evidence/bin-01.py objects too, with its own words)
    ("a slip that takes the item's own answer", "vectors.txt",
     "BN1EA | slip: the twos column down the same count | - | TEXT=00110011\n",
     "BN1EA | slip: the twos column down the same count | - | BASE=2:1111\n", {},
     "item BN1E: its own answer, 00001111, would take slip BN1EA's hint"),
    # its widgets (T249): checked by widgets.py as in any lesson, and no quotes from them
    ("a counter that starts past its places", "lesson.md", "places: 3\nstart: 0\n", "places: 3\nstart: 8\n", {},
     "widget W01: start 8 does not fit in 3 places"),
    ("a widget whose ID is an item's", "lesson.md", "```widget W02 binary-counter", "```widget BN1E binary-counter", {},
     "widget BN1E: its ID is used twice"),
    ("a quote from a widget in a lesson with no device", "lesson.md", "Press +1 and watch",
     "From <disp v=\"W01\" kind=\"widget\" k=\"value\">0</disp>, press +1 and watch", {},
     "a <disp> quote in a lesson with no device"),
    ("a slip with no vector", "lesson.md", "slip: BN1EA |", "slip: BN1EZ |", {}, "no vector BN1EZ for its slip"),
    ("a vector no item or slip uses", "vectors.txt", "BN1EA | slip: the twos", "BN1EZ | slip: the twos", {},
     "vector BN1EZ is no item's answer and no slip's"),
    ("a table with one blank fewer than its answer's cells", "lesson.md", "row: 1 | 1 | ? | ?\n", "row: 1 | 1 | 0 | ?\n",
     {}, "item BN1F: GRID= gives 8 cells, the table has 7 blanks"),
    ("a table row with a cell missing", "lesson.md", "row: 0 | 1 | ? | ?\n", "row: 0 | 1 | ?\n", {},
     "item BN1F: a row of 3 cells under a head of 4"),
    ("a table answer given a text expectation", "vectors.txt", "| - | GRID=0,0,1,0,1,0,0,1\n",
     "| - | TEXT=0,0,1,0,1,0,0,1\n", {}, "item BN1F: a table answer's vector is GRID="),
    ("a base answer with a digit its base does not have", "vectors.txt", "| - | BASE=2:10010\n", "| - | BASE=2:10012\n",
     {}, "BN1D: BASE= is a base"),
    ("an item's answer written in the lesson before it", "lesson.md", "## Writing a number in binary\n",
     "## Writing a number in binary\n\nForty-four is 101100.\n", {}, "item BN1C: its answer 101100 is in the lesson before"),
    ("a word of a quote changed", "lesson.md", "Cependant je ne recommande point", "Cependant je recommande", {},
     "quote from leibniz-1703: not in the source"),
    ("a quote put on the wrong page", "lesson.md", "```quote leibniz-1703 p. 225\nCependant",
     "```quote leibniz-1703 p. 224\nCependant", {}, "quote from leibniz-1703: it is on p. 225, the fence says 'p. 224'"),
    ("a quote from a source not in the table", "lesson.md", "```quote leibniz-1703 p. 224\nC’est",
     "```quote leibniz-1704 p. 224\nC’est", {}, "quote from leibniz-1704: not a source in sources/SOURCES.tsv"),
    ("a quote that names no place in its source", "lesson.md", "```quote boole-1854 ch. II, section 15\n",
     "```quote boole-1854\n", {}, "quote from boole-1854: the fence names where in the source it is"),
    ("a keys block in a lesson with no device", "lesson.md", "## Reading a binary number\n",
     "## Reading a binary number\n\n```keys K01\n1 ENTER\n```\n", {}, "a keys block in a lesson with no device"),
    ("a setup in a lesson with no device", "lesson.md", "requires:\n", "requires:\nsetup: BLUE MODE {mode}\n", {},
     "front matter `setup:` in a lesson with no device"),
    ("a device other than none", "lesson.md", "device: none\n", "device: abacus\n", {},
     "the one device a lesson may name is none"),
    ("an item offering the calculator", "lesson.md", "topics: binary-counting\nanswer: text\ncalculator: no\n",
     "topics: binary-counting\nanswer: text\ncalculator: yes\n", {}, "item BN1A: calculator: is no"),
    ("an item with a calculator answer kind", "lesson.md", "topics: binary-to-decimal\nanswer: text\n",
     "topics: binary-to-decimal\nanswer: type\n", {}, "item BN1B: answer: is text or table"),
    ("an em-dash in a lesson with no device", "lesson.md", "That is: \"This", "That is — \"This", {},
     "em-dash(es) in lesson.md"),
]
FRAC01_REASON = ("modes_reason: it uses ALG, which lets you type a calculation the way it is written, and only STU mode has ALG\n"
                 "# record, algebraic entry is STU mode's alone (firmware 029), and RPN is offered in STU mode too\n")
CONTROLS_FOR["frac-01-equivalent-fractions"] = [
    # Since abacus #12198 a lesson in every mode may offer alg in STU, so the plant takes STU away.
    ("algebraic entry offered in the 33s and 35s modes alone, which refuse ALG", "lesson.md", "modes: STU\n",
     "modes: 33s 35s\n", {}, "algebraic entry is STU mode's alone"),
    ("algebraic entry alone in a lesson that also offers 33s and 35s", "lesson.md",
     "modes: STU\n" + FRAC01_REASON + "entries: alg rpn\n", "modes: 33s 35s STU\n" + FRAC01_REASON + "entries: alg\n",
     {}, "it offers rpn as well"),
    ("an algebraic keys block scoped to 33s mode", "lesson.md", "```keys Q01 entry=alg\n",
     "```keys Q01 entry=alg mode=33s\n", {}, "Q01: entry=alg in 33s mode"),
    ("an algebraic vector scoped to 33s mode", "vectors.txt", "Q01@alg |", "Q01@33s,alg |", {},
     "vector Q01@33s,alg: alg in 33s mode"),
    ("the entry pressed after the display setting, not right after the mode", "lesson.md",
     "setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4 BLUE →FRAC",
     "setup: BLUE MODE {mode} GOLD DISP FIX 4 BLUE MODE {entry} BLUE →FRAC", {},
     "the setup must press the entry right after the mode"),
    ("a lesson offering entries whose setup presses none", "lesson.md",
     "setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4 BLUE →FRAC",
     "setup: BLUE MODE {mode} GOLD DISP FIX 4 BLUE →FRAC", {}, "as {entry}, once"),
    ("an entry the core has not", "lesson.md", "entries: alg rpn\n", "entries: alg rpn tex\n", {},
     "give some of rpn alg"),
    ("an algebraic result expected in X (the line leaves the stack alone)", "vectors.txt",
     "ENTER | N=0.5 %LINE=2÷4", "ENTER | X=0.5 %LINE=2÷4", {}, "vectors in STU alg mode"),
    ("RPN keys printed in the algebraic block", "lesson.md", "```keys Q03 entry=alg\n6 ÷ 8 ENTER\n",
     "```keys Q03 entry=alg\n6 ENTER 8 ÷\n", {}, "Q03: printed keys and vector disagree in STU alg mode"),
    ("algebraic keys printed in the RPN block", "lesson.md", "```keys Q05 entry=rpn\n8 ENTER 37 ×\n",
     "```keys Q05 entry=rpn\n8 × 37 ENTER\n", {}, "Q05: printed keys and vector disagree in STU rpn mode"),
    ("the typed line misquoted", "lesson.md", 'kind="line">2÷4<', 'kind="line">2/4<', {},
     "the prose '2/4' (line) (STU alg)"),
    ("the line's sentence left in the RPN reading, which has no line",
     [("lesson.md", '<entry e="alg">The line you typed', "The line you typed"),
      ("lesson.md", '>2÷4</disp>.</entry>', '>2÷4</disp>.')], None, None, {},
     "the prose '2÷4' (line) (STU rpn)"),
    ("an RPN vector missing: the RPN block shows nothing", "vectors.txt", "Q04@rpn |", "Q04@35s |", {},
     "keys block Q04 names no vector in STU rpn mode"),
    ("two algebraic variants of one block", "lesson.md", "```keys Q05 entry=rpn", "```keys Q05 entry=alg", {},
     "2 variants for STU alg"),
    ("a keys variant naming no entry", "lesson.md", "```keys E01 entry=rpn", "```keys E01 entry=rnp", {},
     "not one of rpn alg"),
    ("an <entry> span naming no entry", "lesson.md", '<entry e="rpn">In RPN', '<entry e="RPN">In RPN', {},
     "RPN is not one of rpn alg"),
    ("fraction display left out of the setup: the student sees decimals", "lesson.md",
     "setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4 BLUE →FRAC\n",
     "setup: BLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4\n", {},
     "printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["start-01-the-calculator"] = [
    ("the setup printed without its entry", "lesson.md", "```keys setup\nBLUE MODE {mode} BLUE MODE {entry} GOLD DISP FIX 4\n",
     "```keys setup\nBLUE MODE {mode} GOLD DISP FIX 4\n", {}, "the setup block"),
    ("an answer quoted without FIX 4's digits", "lesson.md", '<disp v="C01">12.0000<', '<disp v="C01">12<', {},
     "D-C01: the prose shows '12'"),
    ("ANS's line misquoted", "lesson.md", 'kind="line">ANS×2<', 'kind="line">2×ANS<', {},
     "the prose '2×ANS' (line) (STU alg)"),
    ("LASTx printed without its shift", "lesson.md", "100 − GOLD LASTx ENTER", "100 − LASTx ENTER", {},
     "C03: printed keys and vector disagree in STU alg mode: KEY"),
    ("the RPN subtraction without x↔y (24 − 100)", "lesson.md", "100 x↔y −\n", "100 −\n", {},
     "C03: printed keys and vector disagree in STU rpn mode"),
    ("fraction display turned on as a fresh example, not carrying on", "lesson.md", "```keys F02 after=F01\n",
     "```keys F02\n", {}, "F02: printed keys and vector disagree"),
    ("the arrow quoted the wrong way", "lesson.md", 'kind="status">▼<', 'kind="status">▲<', {},
     "F03: the status band shows"),
    ("exercise 2 without fraction display turned on", "lesson.md", "BLUE →FRAC 9 ÷ 4 ENTER\n", "9 ÷ 4 ENTER\n", {},
     "E02: printed keys and vector disagree in STU alg mode"),
    # Unit 096 (look A): STU's RPN home draws ≈ before a number not shown exact; ALG draws none.
    ("the ≈ left off a rounded number (RPN)", "lesson.md", '<disp v="F04" e="rpn">≈0.3333<',
     '<disp v="F04" e="rpn">0.3333<', {}, "D-F04: the device draws ≈ before X's number, the prose no mark (STU rpn)"),
    ("a ≈ quoted where ALG draws none", "lesson.md", '<disp v="F04" e="alg">0.3333<',
     '<disp v="F04" e="alg">≈0.3333<', {}, "D-F04: the device draws no mark before X's number, the prose ≈ (STU alg)"),
    ("a ≈ quoted on an exact number", "lesson.md", '<disp v="C01">12.0000<', '<disp v="C01">≈12.0000<', {},
     "D-C01: the device draws no mark before X's number, the prose ≈"),
]
DR1T1_AT_3 = [  # DR1T1 planted at t = 3: DR1M1's function and input, so DR1M1's numbers and answer
    ("lesson.md", "how fast is the ball going at $t = 3.5$? Work it out by hand.\noperands: 2, 2, 3.5",
     "how fast is the ball going at $t = 3$? Work it out by hand.\noperands: 2, 2, 3"),
    ("vectors.txt", "MODE33 FIX4 14 | X=14", "MODE33 FIX4 12 | X=12"),
    ("vectors.txt", "MODE33 FIX4 4 ENTER 3.5 * | X=14", "MODE33 FIX4 4 ENTER 3 * | X=12")]
CONTROLS_FOR["der-01-the-derivative"] = [
    # The hand file (abacus #7432): a listed pair passes; a listed pair that no longer collides is refused; an
    # unlisted collision is refused. tools/twin_hand_controls.txt lists DR1T1 against DR1M1.
    ("a hand line for a pair that does not collide", None, None, None, {"TWIN_HAND": "twin_hand_controls.txt"},
     "twin_hand.txt lists DR1T1 against DR1M1, which no longer collide"),
    ("a twin with a problem's numbers and no hand line", DR1T1_AT_3, None, None, {},
     "item DR1T1 works the same operands as DR1M1"),
    ("d(a) in program V not doubled", "lesson.md", "RCL A GOLD x² 2 × − RCL H", "RCL A GOLD x² − RCL H", {},
     "V01A: printed keys and vector disagree in 33s mode"),
    ("the speed at t = 3 quoted as exactly 12", "lesson.md", '<disp v="D01">12.0020<', '<disp v="D01">12.0000<', {},
     "D-D01: the prose shows '12.0000'"),
    ("h from below keyed with − instead of +/−", "lesson.md", "```keys D02 after=D01\n0.001 +/− XEQ V\n",
     "```keys D02 after=D01\n0.001 − XEQ V\n", {}, "D02: printed keys and vector disagree in 33s mode"),
    ("D/DX answered with X, not the equation's T", "lesson.md", "CAS D/DX T\n", "CAS D/DX X\n", {},
     "B01: printed keys and vector disagree in STU mode"),
    # Unit 080: STU draws Casimir's 4×T as 4T; casim's text quoted as drawn is the stale quote.
    ("Casimir's result quoted as its text, not as drawn", "lesson.md", 'kind="drawn">4T<', 'kind="drawn">4×T<', {},
     "B01: the device's glass shows '4T' (drawn), the prose '4×T' (drawn)"),
    ("Equation mode left on before exercise 3", "lesson.md", "   ```keys E02C after=E02B mode=STU\n   GOLD EQN\n   ```\n", "", {},
     "E03: working through in order"),
]
CONTROLS_FOR["der-02-the-power-rule"] = [
    ("the cube's x↔y left out (4 x 2.001^3 taken)", "lesson.md", "2.001 ENTER ENTER 3 yˣ x↔y 4 ×", "2.001 ENTER ENTER 3 yˣ 4 ×", {},
     "P01: printed keys and vector disagree in 33s mode"),
    ("an average quoted as the exact 8", "lesson.md", '<disp v="P01" m="33s,35s">8.0060<', '<disp v="P01" m="33s,35s">8.0000<', {},
     "D-P01: the prose shows '8.0000'"),
    ("Casimir's 3x² − 4 quoted as its text, not as drawn", "lesson.md", 'kind="drawn">3X^2-4<', 'kind="drawn">3×X^2-4<', {},
     "B01: the device's glass shows '3X^2-4' (drawn), the prose '3×X^2-4' (drawn)"),
    # The line's text and the drawn text agree ("0"), and the glass still draws it: an eqn quote is wrong there.
    ("a drawn answer quoted as its line, the texts the same", "lesson.md", 'v="E03" kind="drawn">0<', 'v="E03" kind="eqn">0<', {},
     "E03: the device's glass shows '0' (drawn), the prose '0' (eqn)"),
    ("1/x's average with + for −", "lesson.md", "2.001 1/x 0.5 − 0.001 ÷", "2.001 1/x 0.5 + 0.001 ÷", {},
     "R01: printed keys and vector disagree in 33s mode"),
    ("exercise 2 with no ENTER: 1.001 squared in the typing", "lesson.md", "1.001 ENTER GOLD x²", "1.001 GOLD x²", {},
     "E02: printed keys and vector disagree in 33s mode"),
    ("Equation mode left on after D/DX of 1/x", "lesson.md", "```keys R03 after=R02 mode=STU\nGOLD EQN\n```\n", "", {},
     "E01: working through in order"),
]
CONTROLS_FOR["der-03-using-the-derivative"] = [
    ("the tangent's value quoted as the curve's", "lesson.md", '<disp v="T02">0.2000<', '<disp v="T02">0.2100<', {},
     "D-T02: the prose shows '0.2100'"),
    ("SOLVE answered with the wrong variable", "lesson.md", "4 ENTER GOLD SOLVE X\n", "4 ENTER GOLD SOLVE Y\n", {},
     "S01: printed keys and vector disagree in 33s mode"),
    ("f(−1) keyed as f(1): the +/− left out", "lesson.md", "```keys C01\n1 +/− ENTER ENTER", "```keys C01\n1 ENTER ENTER", {},
     "C01: printed keys and vector disagree in 33s mode"),
    ("EXTR's readout misquoted", "lesson.md", 'kind="readout">EXTRM: 2.0000<', 'kind="readout">EXTRM: 1.9999<', {},
     "G03: the graph's readout shows 'EXTRM: 2.0000'"),
    ("TANL pressed without its gold shift", "lesson.md", "```keys G05 after=G04 mode=STU\nGOLD TANL\n", "```keys G05 after=G04 mode=STU\nTANL\n", {},
     "G05: printed keys and vector disagree in STU mode"),
    ("the trace left at x = 2: EXTR has nothing to find", "lesson.md", "BLUE GRAPH GO 6 6 6 6 6\n", "BLUE GRAPH GO\n", {},
     "G02: printed keys and vector disagree in STU mode"),
    ("the graph left open before the exercises", "lesson.md", "```keys G06 after=G05 mode=STU\nC\n```\n", "", {},
     "E01: working through in order"),
    # Items (decision 67): the checkpoint's rules.
    ("a slip that is the answer itself", "lesson.md", "slip: K01A | the −2x term dropped", "slip: K01 | the −2x term dropped", {},
     "item K01: slip K01 (the −2x term dropped) gives the answer itself"),
    ("a slip that names no vector", "lesson.md", "slip: K02B |", "slip: K02Z |", {},
     "item K02: slip K02Z names no vector"),
    ("a worked item's keys that make another number", "lesson.md", "keys: 3 ENTER GOLD x² x↔y 6 × − 10 +",
     "keys: 3 ENTER GOLD x² x↔y 6 × + 10 +", {}, "item K03: its keys and vector disagree"),
    ("a worked item with no working", "lesson.md", "keys: 3 ENTER GOLD x² x↔y 6 × − 10 +\n", "", {},
     "item K03: answer: work needs the working"),
    ("an item with no answer: line", "lesson.md", "answer: type\ncalculator: no\nslip: K02A", "calculator: no\nslip: K02A", {},
     "item K02: no answer:"),
    ("an item's answer quoted before it asks", "lesson.md", "## Checkpoint\n", "## Checkpoint\n\nX shows <disp v=\"K01\">10.0000</disp>.\n", {},
     "item K01: K01 is shown before the item asks it"),
]
CONTROLS_FOR["algebra-to-calculus"] = [    # placement/algebra-to-calculus (graph.py --selftest plants the course rules)
    ("a placement item with no places:", "lesson.md", "calculator: no\nplaces: 2\n```\n\n```item U2B", "calculator: no\n```\n\n```item U2B", {},
     "item U2A: a placement item needs places:"),
    ("a wrong answer", "vectors.txt", "MODE33 FIX4 19 | X=19", "MODE33 FIX4 19 | X=18", {}, "vectors in 33s mode"),
]
CONTROLS_FOR["whole-01-adding-and-subtracting"] = [
    ("a carry dropped in the quoted sum", "lesson.md", '<disp v="A01">5,331.0000<', '<disp v="A01">5,231.0000<', {},
     "D-A01: the prose shows '5,231.0000'"),
    ("a quote without the device's comma", "lesson.md", '<disp v="A03">4,331.0000<', '<disp v="A03">4331.0000<', {},
     "D-A03: the prose shows '4331.0000'"),
    ("RPN's subtraction in the wrong order", "lesson.md", "```keys A02 entry=rpn\n5000 ENTER 2768 −\n",
     "```keys A02 entry=rpn\n2768 ENTER 5000 −\n", {}, "A02: printed keys and vector disagree in STU rpn mode"),
    ("the algebraic line added where it should take away", "lesson.md", "```keys A02 entry=alg\n5000 − 2768 ENTER\n",
     "```keys A02 entry=alg\n5000 + 2768 ENTER\n", {}, "A02: printed keys and vector disagree in STU alg mode"),
]
# Voices (docs/proposals/voices.md): whole-01 is told in a story voice and a plain one (pre-algebra unit 1), so the
# faults are planted in its own spans.
CONTROLS_FOR["whole-01-adding-and-subtracting"] += [
    ("a plain exercise with another number", "lesson.md", "and 1756 of them have been.</voice>",
     "and 1765 of them have been.</voice>", {}, "the plain reading's prose has other numbers"),
    ("a plain setup with another number outside the exercises", "lesson.md",
     "the summer and 1879 in the autumn.</voice> How much", "the summer and 1897 in the autumn.</voice> How much", {},
     "the plain reading's prose has other numbers than the story reading's: at numeral"),
    ("a quote inside a voice span", "lesson.md", '<disp v="A01">5,331.0000</disp>',
     '<voice v="story"><disp v="A01">5,331.0000</disp></voice>', {}, '<voice v="story"> holds a <disp> quote'),
    ("a keys block inside a voice span", "lesson.md", "```keys A02 entry=rpn\n5000 ENTER 2768 −\n```",
     '<voice v="story">\n```keys A02 entry=rpn\n5000 ENTER 2768 −\n```\n</voice>', {},
     '<voice v="story"> holds a keys block'),
    ("voice spans in a lesson with no voices: line", "lesson.md", "voices: story plain\n", "", {},
     "a <voice> span, but the front matter offers no `voices:`"),
    ("a span in a voice the lesson does not offer", "lesson.md", '<voice v="plain">4003 loaves',
     '<voice v="tale">4003 loaves', {}, '<voice v="tale">: tale is not one of the lesson\'s voices'),
    ("a heading inside a voice span", "lesson.md", "\n## Answers\n", '\n<voice v="story">\n## Answers\n</voice>\n', {},
     '<voice v="story"> holds a ## heading'),
    ("a why block inside a voice span", "lesson.md", "\n## Answers\n",
     '\n<voice v="story">\n```why\nask: Why borrow?\nbecause: A column cannot give what it does not have.\n```\n</voice>\n## Answers\n',
     {}, '<voice v="story"> holds a why block'),
    # Maths in voices: a span lies inside one voice span or outside them all, and both voices' maths read the same
    # numbers (their prose numbers read each span through maths_text).
    ("a maths span across a voice tag", "lesson.md", '1879 in the autumn.</voice><voice v="plain">A mill',
     '$1879 in the autumn.</voice><voice v="plain">A$ mill', {}, "a maths span across a tag"),
    ("voices whose maths differ in a number",
     [("lesson.md", "and 1879 in the autumn.</voice><voice", "and 1879 in the autumn, $3452 + 1879$ in all.</voice><voice"),
      ("lesson.md", "and 1879 in the autumn.</voice> How much", "and 1879 in the autumn, $3452 + 1897$ in all.</voice> How much")],
     None, None, {}, "the plain reading's prose has other numbers than the story reading's"),
]
CONTROLS_FOR["whole-02-multiplying-and-dividing"] = [
    # An item twin (step 5): M1T1 twins M01.
    # Whole prompts, helper parts included, with the problem declared beside them (operands:, abacus #7432), as a
    # writer would change both (a bare prompt passed my first version for the wrong reason).
    ("an item twin with the example's operands, swapped", "lesson.md",
     "prompt: Work out $43 × 26$ in parts, as above: $43 × 6$, then $43 × 20$, then add them.\noperands: 43, 26",
     "prompt: Work out $23 × 46$ in parts, as above: $23 × 6$, then $23 × 40$, then add them.\noperands: 23, 46", {},
     "item M1T1: twin of M01 works the example's own operands"),
    ("an item twin equal to the unit's checkpoint CPP1B (abacus #7310)", "lesson.md",
     "prompt: Work out $43 × 26$ in parts, as above: $43 × 6$, then $43 × 20$, then add them.\noperands: 43, 26",
     "prompt: Work out $37 × 24$ in parts, as above: $37 × 4$, then $37 × 20$, then add them.\noperands: 37, 24", {},
     "item M1T1 works the same operands as CPP1B in its unit"),
    ("an item twin on the calculator", "lesson.md", "twin: M01\ntopics: partial-products\nanswer: type\ncalculator: no",
     "twin: M01\ntopics: partial-products\nanswer: type\ncalculator: yes", {}, "a twin item is answer: type and calculator: no"),
    ("an item twin naming a later block", "lesson.md", "twin: M01\n", "twin: D01\n", {}, "twin: D01 names no keys block before it"),
    ("an item twin in another section", "lesson.md", "The screen shows <disp v=\"M01\">1,058.0000</disp>.\n\n```item M1T1",
     "The screen shows <disp v=\"M01\">1,058.0000</disp>.\n\n## Your turn\n\n```item M1T1", {},
     "item M1T1: twin of M01 is not right after it"),
    ("INT÷ pressed without its gold shift", "lesson.md", "```keys D02 entry=alg\nGOLD INT÷ 59", "```keys D02 entry=alg\nINT÷ 59", {},
     "D02: printed keys and vector disagree in STU alg mode"),
    ("RPN's Rmdr with the divisor first", "lesson.md", "```keys D03 entry=rpn\n59 ENTER 9 BLUE Rmdr\n",
     "```keys D03 entry=rpn\n9 ENTER 59 BLUE Rmdr\n", {}, "D03: printed keys and vector disagree in STU rpn mode"),
    ("the comma left out of RMDR(1000,7)", "lesson.md", "BLUE Rmdr 1000 GOLD , 7 ▶ ENTER", "BLUE Rmdr 1000 7 ▶ ENTER", {},
     "D05: printed keys and vector disagree in STU alg mode"),
    ("the remainder misquoted", "lesson.md", '<disp v="D03">5.0000<', '<disp v="D03">4.0000<', {},
     "D-D03: the prose shows '4.0000'"),
]
CONTROLS_FOR["expr-01-letters-for-numbers"] = [
    ("the number typed where RCL X should be", "lesson.md", "```keys V02 entry=alg after=V01\n3 × RCL N + 5 ENTER\n",
     "```keys V02 entry=alg after=V01\n3 × 4 + 5 ENTER\n", {}, "V02: printed keys and vector disagree in STU alg mode"),
    ("the number stored under the wrong letter", "lesson.md", "```keys V01\n4 STO N\n", "```keys V01\n4 STO A\n", {},
     "V01: printed keys and vector disagree"),
    ("the line quoted without its ×", "lesson.md", 'kind="line">3×N+5<', 'kind="line">3N+5<', {},
     "the prose '3N+5' (line) (STU alg)"),
    ("RPN adding before it multiplies", "lesson.md", "```keys V02 entry=rpn after=V01\n3 ENTER RCL N × 5 +\n",
     "```keys V02 entry=rpn after=V01\n3 ENTER RCL N 5 + ×\n", {}, "V02: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["expr-02-solving-by-undoing"] = [
    # A twin's answer may not be its unit checkpoint's on a shared topic (abacus #7333): U1T1 at CPP2B's 7.
    ("a twin with the checkpoint's answer on its topic", "vectors.txt",
     "twin: 4n + 9 = 41, n typed | MODE33 FIX4 8 ENTER | N=8 %LINE=8", "twin: 4n + 9 = 41, n typed | MODE33 FIX4 7 ENTER | N=7 %LINE=7",
     {}, "item U1T1: twin's answer 7 is checkpoint CPP2B's"),
    ("the ×3 undone before the +5", "lesson.md", "```keys U01 entry=alg\n20 − 5 ENTER\n", "```keys U01 entry=alg\n20 ÷ 3 ENTER\n", {},
     "U01: printed keys and vector disagree in STU alg mode"),
    ("the answer misquoted", "lesson.md", '<disp v="U02">5.0000<', '<disp v="U02">6.0000<', {},
     "D-U02: the prose shows '6.0000'"),
    ("the check adding before it multiplies", "lesson.md", "```keys C01 entry=rpn\n3 ENTER 5 × 5 +\n",
     "```keys C01 entry=rpn\n3 ENTER 5 + 5 ×\n", {}, "C01: printed keys and vector disagree in STU rpn mode"),
    ("the ÷4 undone by dividing again", "lesson.md", "```keys U04 entry=alg after=U03\n× 4 ENTER\n",
     "```keys U04 entry=alg after=U03\n÷ 4 ENTER\n", {}, "U04: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["factor-01-factors-and-primes"] = [
    ("a remainder misquoted as 0 (5 called a factor of 84)", "lesson.md", '<disp v="R03">4.0000<', '<disp v="R03">0.0000<', {},
     "D-R03: the prose shows '0.0000'"),
    ("Rmdr pressed without its blue shift", "lesson.md", "```keys R04 entry=alg\nBLUE Rmdr 91", "```keys R04 entry=alg\nRmdr 91", {},
     "R04: printed keys and vector disagree in STU alg mode"),
    ("a factor left out of the factor tree's check", "lesson.md", "```keys F01 entry=alg\n2 × 2 × 3 × 7 ENTER\n",
     "```keys F01 entry=alg\n2 × 3 × 7 ENTER\n", {}, "F01: printed keys and vector disagree in STU alg mode"),
    ("RPN's Rmdr with the numbers swapped", "lesson.md", "```keys R05 entry=rpn\n97 ENTER 7 BLUE Rmdr\n",
     "```keys R05 entry=rpn\n7 ENTER 97 BLUE Rmdr\n", {}, "R05: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["factor-02-common-factors-and-multiples"] = [
    ("the LCM built with one 3 too few", "lesson.md", "```keys M01 entry=alg\n2 × 2 × 3 × 3 ENTER\n",
     "```keys M01 entry=alg\n2 × 2 × 3 ENTER\n", {}, "M01: printed keys and vector disagree in STU alg mode"),
    ("the box count misquoted", "lesson.md", '<disp v="G03">14.0000<', '<disp v="G03">15.0000<', {},
     "D-G03: the prose shows '15.0000'"),
    ("INT÷ for Rmdr in the GCF check", "lesson.md", "```keys G01 entry=alg\nBLUE Rmdr 84", "```keys G01 entry=alg\nGOLD INT÷ 84", {},
     "G01: printed keys and vector disagree in STU alg mode"),
    ("RPN's LCM missing a factor", "lesson.md", "   ```keys E03 entry=rpn\n   2 ENTER 2 × 2 × 3 ×\n",
     "   ```keys E03 entry=rpn\n   2 ENTER 2 × 3 ×\n", {}, "E03: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["neg-01-negative-numbers"] = [
    ("−3 quoted without its sign", "lesson.md", '<disp v="A01">-3.0000<', '<disp v="A01">3.0000<', {},
     "D-A01: the prose shows '3.0000'"),
    ("the slip's keys changed: −8 finished first", "lesson.md", "```keys S01\n8 +/− 5 ENTER\n",
     "```keys S01\n8 +/− + 5 ENTER\n", {}, "S01: printed keys and vector disagree in STU alg mode"),
    ("taking away −6 typed as taking away 6", "lesson.md", "```keys A02 entry=alg\n4 +/− − 6 +/− ENTER\n",
     "```keys A02 entry=alg\n4 +/− − 6 ENTER\n", {}, "A02: printed keys and vector disagree in STU alg mode"),
    ("the line quoted as written on paper", "lesson.md", 'kind="line">5+-8<', 'kind="line">5+(-8)<', {},
     "the prose '5+(-8)' (line) (STU alg)"),
]
CONTROLS_FOR["neg-02-multiplying-and-dividing-negatives"] = [
    ("a negative times a negative quoted as negative", "lesson.md", '<disp v="M02">12.0000<', '<disp v="M02">-12.0000<', {},
     "D-M02: the prose shows '-12.0000'"),
    ("the floored quotient quoted as chopped (−3)", "lesson.md", '<disp v="F01">-4.0000<', '<disp v="F01">-3.0000<', {},
     "D-F01: the prose shows '-3.0000'"),
    ("the divisor's sign left off", "lesson.md", "```keys D02 entry=alg\n12 +/− ÷ 4 +/− ENTER\n",
     "```keys D02 entry=alg\n12 +/− ÷ 4 ENTER\n", {}, "D02: printed keys and vector disagree in STU alg mode"),
    ("RPN's Rmdr of 7, not −7", "lesson.md", "```keys F02 entry=rpn\n7 +/− ENTER 2 BLUE Rmdr\n",
     "```keys F02 entry=rpn\n7 ENTER 2 BLUE Rmdr\n", {}, "F02: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["frac-02-adding-fractions"] = [
    ("the tops-and-bottoms slip quoted as the answer", "lesson.md", '<disp v="A01">0 5/8<', '<disp v="A01">0 1/3<', {},
     "D-A01: the prose shows '0 1/3'"),
    ("a fraction typed with + for ÷", "lesson.md", "```keys A02 entry=alg\n2 ÷ 5 + 1 ÷ 2 ENTER\n",
     "```keys A02 entry=alg\n2 ÷ 5 + 1 + 2 ENTER\n", {}, "A02: printed keys and vector disagree in STU alg mode"),
    ("RPN taking away in the wrong order", "lesson.md", "```keys S01 entry=rpn\n7 ENTER 8 ÷ 1 ENTER 4 ÷ −\n",
     "```keys S01 entry=rpn\n1 ENTER 4 ÷ 7 ENTER 8 ÷ −\n", {}, "S01: printed keys and vector disagree in STU rpn mode"),
    ("the mixed number misquoted", "lesson.md", '<disp v="A03">1 1/4<', '<disp v="A03">5/4<', {},
     "D-A03: the prose shows '5/4'"),
]
CONTROLS_FOR["frac-03-multiplying-fractions"] = [
    ("the brackets left out of the division", "lesson.md", "```keys D01 entry=alg\n3 ÷ 4 ÷ () 3 ÷ 8 ▶ ENTER\n",
     "```keys D01 entry=alg\n3 ÷ 4 ÷ 3 ÷ 8 ENTER\n", {}, "D01: printed keys and vector disagree in STU alg mode"),
    ("the product misquoted", "lesson.md", '<disp v="M01">0 3/8<', '<disp v="M01">0 4/6<', {},
     "D-M01: the prose shows '0 4/6'"),
    ("RPN multiplying where it should divide", "lesson.md", "```keys D01 entry=rpn\n3 ENTER 4 ÷ 3 ENTER 8 ÷ ÷\n",
     "```keys D01 entry=rpn\n3 ENTER 4 ÷ 3 ENTER 8 ÷ ×\n", {}, "D01: printed keys and vector disagree in STU rpn mode"),
    ("the bracket's line misquoted", "lesson.md", 'kind="line">3÷4÷(3÷8)<', 'kind="line">3÷4÷3÷8<', {},
     "the prose '3÷4÷3÷8' (line) (STU alg)"),
]
CONTROLS_FOR["dec-01-decimals-and-fractions"] = [
    ("five hundredths quoted as five tenths", "lesson.md", '<disp v="A01">0.0500<', '<disp v="A01">0.5000<', {},
     "D-A01: the prose shows '0.5000'"),
    ("the fraction of 2.35 left in hundredths", "lesson.md", '<disp v="C01">2 7/20<', '<disp v="C01">2 35/100<', {},
     "D-C01: the prose shows '2 35/100'"),
    ("a fraction divided upside down", "lesson.md", "```keys D01 entry=rpn\n3 ENTER 8 ÷\n", "```keys D01 entry=rpn\n8 ENTER 3 ÷\n",
     {}, "D01: printed keys and vector disagree in STU rpn mode"),
    ("the two bags' point misplaced: 24, not 2.4", "lesson.md", "```keys B01 entry=alg\n2.35 + 2.4 ENTER\n",
     "```keys B01 entry=alg\n2.35 + 24 ENTER\n", {}, "B01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["dec-02-rounding-decimals"] = [
    ("two thirds quoted cut off, not rounded", "lesson.md", '<disp v="A02" e="alg">0.67<', '<disp v="A02" e="alg">0.66<', {},
     "D-A02: the prose shows '0.66'"),
    ("1.449 quoted as rounded twice", "lesson.md", '<disp v="B01" e="alg">1.4<', '<disp v="B01" e="alg">1.5<', {},
     "D-B01: the prose shows '1.5'"),
    ("a negative half quoted as rounded toward zero", "lesson.md", '<disp v="C01" e="alg">-3<', '<disp v="C01" e="alg">-2<', {},
     "D-C01: the prose shows '-2'"),
    ("the kept number swapped for the rounded one", "lesson.md", "```keys D03 entry=alg after=D02\n0.13 × 8 ENTER\n",
     "```keys D03 entry=alg after=D02\n0.125 × 8 ENTER\n", {}, "D03: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["rate-01-ratio-and-rate"] = [
    ("the water compared with the whole dough", "lesson.md", "```keys A01 entry=alg\nBLUE →FRAC 8 ÷ 20 ENTER\n",
     "```keys A01 entry=alg\nBLUE →FRAC 8 ÷ 28 ENTER\n", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("kilograms per coin quoted as coins per kilogram", "lesson.md", '<disp v="C01">2.50<', '<disp v="C01">0.40<', {},
     "D-C01: the prose shows '0.40'"),
    ("the 8 minutes divided, not multiplied", "lesson.md", "```keys D02 entry=rpn after=D01\n8 ×\n",
     "```keys D02 entry=rpn after=D01\n8 ÷\n", {}, "D02: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["mean-01-the-mean"] = [
    ("the unfinished sum quoted as the mean", "lesson.md", '<disp v="A02">6.5000<', '<disp v="A02">19.2500<', {},
     "D-A02: the prose shows '19.2500'"),
    ("the day of 0 left out of the count", "lesson.md", "```keys B01 entry=alg\n3 + 8 + 6 + 9 + 0 ENTER ÷ 5 ENTER\n",
     "```keys B01 entry=alg\n3 + 8 + 6 + 9 + 0 ENTER ÷ 4 ENTER\n", {}, "B01: printed keys and vector disagree in STU alg mode"),
    ("the last + left out in RPN", "lesson.md", "```keys A01 entry=rpn\n3 ENTER 8 + 6 + 9 +\n",
     "```keys A01 entry=rpn\n3 ENTER 8 + 6 + 9\n", {}, "A01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["dec-03-multiplying-and-dividing-decimals"] = [
    ("tenths times tenths quoted as tenths", "lesson.md", '<disp v="A01">0.0600<', '<disp v="A01">0.6000<', {},
     "D-A01: the prose shows '0.6000'"),
    ("only one number moved by a place", "lesson.md", "```keys D01 entry=alg\n4.5 ÷ 0.5 ENTER\n", "```keys D01 entry=alg\n4.5 ÷ 5 ENTER\n",
     {}, "D01: printed keys and vector disagree in STU alg mode"),
    ("the ribbon divided into the piece in RPN", "lesson.md", "```keys D02 entry=rpn\n3.6 ENTER 0.24 ÷\n", "```keys D02 entry=rpn\n0.24 ENTER 3.6 ÷\n",
     {}, "D02: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["pct-01-percent"] = [
    ("8% keyed as 80%", "lesson.md", "```keys B02 entry=alg\n0.08 × 225 ENTER\n", "```keys B02 entry=alg\n0.8 × 225 ENTER\n", {},
     "B02: printed keys and vector disagree in STU alg mode"),
    ("a percent above 100 quoted upside down", "lesson.md", '<disp v="D01">125.00<', '<disp v="D01">80.00<', {},
     "D-D01: the prose shows '80.00'"),
    ("the times 100 left out in RPN", "lesson.md", "```keys C01 entry=rpn\n18 ENTER 24 ÷ 100 ×\n", "```keys C01 entry=rpn\n18 ENTER 24 ÷\n", {},
     "C01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["pct-02-up-and-down-by-a-percent"] = [
    ("the rise compared with the new price", "lesson.md", "```keys C01 entry=alg\n() 90 − 75 ▶ ÷ 75 × 100 ENTER\n",
     "```keys C01 entry=alg\n() 90 − 75 ▶ ÷ 90 × 100 ENTER\n", {}, "C01: printed keys and vector disagree in STU alg mode"),
    ("up and down by 10% quoted as back where it started", "lesson.md", '<disp v="D03">198.00<', '<disp v="D03">200.00<', {},
     "D-D03: the prose shows '200.00'"),
    ("the refused % line quoted with an answer", "lesson.md", '<disp v="K02" kind="message">SYNTAX ERROR<', '<disp v="K02" kind="message">DIVIDE BY 0<', {},
     "DIVIDE BY 0"),
    ("the %CHG key's two numbers swapped", "lesson.md", "BLUE %CHG 75 GOLD , 90 ENTER", "BLUE %CHG 90 GOLD , 75 ENTER", {},
     "K03: printed keys and vector disagree in STU alg mode"),
    ("the comma's key named wrongly, as a reader found it on 12-25", "lesson.md", "a comma between them (gold, above the point key)",
     "a comma between them (gold, then the 3 key)", {}, "the text puts something gold, then the 3 key, where only RADIX is printed"),
    ("the same in a slip's hint", "lesson.md", "115% is 1.15. But 1.5 would be", "115% is 1.15. 1.5 would be", {}, "115% is 1.15. 1.5 would be"),
]
CONTROLS_FOR["prop-01-proportion"] = [
    ("the recipe's ratio turned round", "lesson.md", "```keys A01 entry=alg\n5 ÷ 8 × 12 ENTER\n", "```keys A01 entry=alg\n8 ÷ 5 × 12 ENTER\n", {},
     "A01: printed keys and vector disagree in STU alg mode"),
    ("the unknown at the bottom not turned over", "lesson.md", '<disp v="C01">20.0000<', '<disp v="C01">7.2000<', {},
     "D-C01: the prose shows '7.2000'"),
    ("RPN multiplying by the map's 2, not dividing", "lesson.md", "```keys B01 entry=rpn\n5 ENTER 2 ÷ 7 ×\n", "```keys B01 entry=rpn\n5 ENTER 2 × 7 ×\n",
     {}, "B01: printed keys and vector disagree in STU rpn mode"),
    ("a sentence beginning with a number after one that ends in one, as abacus read it on 12-26", "lesson.md",
     "× 9$. By hand, $4 × 9 = 36$", "× 9$. $4 × 9 = 36$", {}, "which reads as one decimal: "),
]
CONTROLS_FOR["order-01-any-order-any-grouping"] = [
    ("7 − 12 keyed as 12 − 7", "lesson.md", "```keys C01 entry=alg\n7 − 12 ENTER\n", "```keys C01 entry=alg\n12 − 7 ENTER\n", {},
     "C01: printed keys and vector disagree in STU alg mode"),
    ("the brackets left out", "lesson.md", "```keys D02 entry=alg\n12 − () 7 − 2 ▶ ENTER\n", "```keys D02 entry=alg\n12 − 7 − 2 ENTER\n", {},
     "D02: printed keys and vector disagree in STU alg mode"),
    ("15 − 9 + 6 quoted as 0", "lesson.md", '<disp v="F01">12.0000<', '<disp v="F01">0.0000<', {}, "D-F01: the prose shows '0.0000'"),
]
CONTROLS_FOR["dist-01-multiplying-a-sum"] = [
    ("only the first part multiplied", "lesson.md", "```keys A02 entry=alg\n6 × 100 − 6 × 2 ENTER\n", "```keys A02 entry=alg\n6 × 100 − 2 ENTER\n", {},
     "A02: printed keys and vector disagree in STU alg mode"),
    ("4x + 3 quoted as the same as 4(x + 3)", "lesson.md", '<disp v="C04">23.0000<', '<disp v="C04">32.0000<', {},
     "D-C04: the prose shows '32.0000'"),
    ("the second x dropped in RPN", "lesson.md", "```keys D02 entry=rpn after=D01\n3 ENTER RCL X × 5 ENTER RCL X × +\n",
     "```keys D02 entry=rpn after=D01\n3 ENTER RCL X × 5 +\n", {}, "D02: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["inv-01-zero-one-and-undoing"] = [
    ("the opposite keyed without its sign", "lesson.md", "```keys A01 entry=alg\n7 + 7 +/− ENTER\n", "```keys A01 entry=alg\n7 + 7 ENTER\n", {},
     "A01: printed keys and vector disagree in STU alg mode"),
    ("a division by 0 quoted with an answer", "lesson.md", '<disp v="D01" kind="message">DIVIDE BY 0<', '<disp v="D01" kind="message">0.0000<', {},
     "0.0000"),
    ("multiplied by 2/3 again, not by its reciprocal", "lesson.md", "```keys C01 entry=rpn\n10 ENTER 3 × 2 ÷\n", "```keys C01 entry=rpn\n10 ENTER 2 × 3 ÷\n", {},
     "C01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["root-01-numbers-that-are-not-fractions"] = [
    ("a key name the runner doesn't know", "vectors.txt", "B01@alg | the root of 20, by isqrt | MODE33 FIX4 SQRT 20", "B01@alg | the root of 20, by isqrt | MODE33 FIX4 GOLD SQRT 20", {},
     "B01@alg: 'GOLD' is no key token"),
    ("the kept number quoted as exactly 2", "lesson.md", '<disp v="C03">1.99996164<', '<disp v="C03">2<', {}, "D-C03: the prose shows '2'"),
    ("the root keyed as a half", "lesson.md", "```keys B01 entry=rpn\n20 √x\n", "```keys B01 entry=rpn\n20 ENTER 2 ÷\n", {},
     "B01: printed keys and vector disagree in STU rpn mode"),
    ("√2 quoted in RPN without its ≈", "lesson.md", '<disp v="C01" e="rpn">≈1.4142<', '<disp v="C01" e="rpn">1.4142<', {},
     "D-C01"),
]
CONTROLS_FOR["sol-01-the-letter-on-both-sides"] = [
    ("the right side's 20 left out", "lesson.md", "```keys B03 entry=alg after=B02\n3 × RCL X + 20 ENTER\n", "```keys B03 entry=alg after=B02\n3 × RCL X ENTER\n", {},
     "B03: printed keys and vector disagree in STU alg mode"),
    ("the −3 stored without its sign", "lesson.md", "```keys D01\n3 +/− STO X\n", "```keys D01\n3 STO X\n", {}, "D01: printed keys and vector disagree"),
    ("a side below zero quoted without its sign", "lesson.md", '<disp v="D02">-1.0000<', '<disp v="D02">1.0000<', {}, "D-D02: the prose shows '1.0000'"),
]
CONTROLS_FOR["sol-02-brackets-in-an-equation"] = [
    ("the brackets left out of the check", "lesson.md", "```keys F02 entry=alg after=F01\n10 − 2 × () RCL X − 3 ▶ ENTER\n",
     "```keys F02 entry=alg after=F01\n10 − 2 × RCL X − 3 ENTER\n", {}, "F02: printed keys and vector disagree in STU alg mode"),
    ("the wrong x = 0 quoted as if it fitted", "lesson.md", '<disp v="F03">16.0000<', '<disp v="F03">4.0000<', {}, "D-F03: the prose shows '4.0000'"),
    ("an equation with no solution quoted with two equal sides", "lesson.md", '<disp v="G03">25.0000<', '<disp v="G03">23.0000<', {},
     "D-G03: the prose shows '23.0000'"),
]
CONTROLS_FOR["sol-03-fractions-in-an-equation"] = [
    ("x ÷ 4 keyed as x ÷ 3 again", "lesson.md", "```keys A02 entry=rpn after=A01\nRCL X 3 ÷ RCL X 4 ÷ +\n", "```keys A02 entry=rpn after=A01\nRCL X 3 ÷ RCL X 3 ÷ +\n", {},
     "A02: printed keys and vector disagree in STU rpn mode"),
    ("the wrong x = 2 quoted as if it fitted", "lesson.md", '<disp v="A03" e="alg">1.1667<', '<disp v="A03" e="alg">14.0000<', {}, "D-A03: the prose shows '14.0000'"),
    ("the 6 left out of the check", "lesson.md", "```keys B02 entry=alg after=B01\nRCL X ÷ 2 − 6 ENTER\n", "```keys B02 entry=alg after=B01\nRCL X ÷ 2 ENTER\n", {},
     "B02: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["sol-04-from-words-to-an-equation"] = [
    ("8 less keyed the wrong way round", "lesson.md", "```keys B02 entry=alg\n5 × 4 − 8 ENTER\n", "```keys B02 entry=alg\n8 − 5 × 4 ENTER\n", {},
     "B02: printed keys and vector disagree in STU alg mode"),
    ("the second carrier's price quoted as another", "lesson.md", '<disp v="A02">22.0000<', '<disp v="A02">28.0000<', {}, "D-A02: the prose shows '28.0000'"),
    ("the 6 coins multiplied too", "lesson.md", "```keys A01 entry=rpn\n6 ENTER 4 ENTER 4 × +\n", "```keys A01 entry=rpn\n6 ENTER 4 + 4 ×\n", {},
     "A01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["plane-01-points-on-a-grid"] = [
    ("the minus sign left out of a distance", "lesson.md", "```keys A01 entry=alg\n2 − 4 +/− ENTER\n", "```keys A01 entry=alg\n2 − 4 ENTER\n", {},
     "A01: printed keys and vector disagree in STU alg mode"),
    ("a distance up and down quoted as 4 − 3", "lesson.md", '<disp v="A02">7.0000<', '<disp v="A02">1.0000<', {}, "D-A02: the prose shows '1.0000'"),
    ("the moving point's pair up first, then across", "lesson.md", "shows: point | (3, 2)", "shows: point | (2, 3)", {},
     "shows point '(2, 3)', but it shows '(3, 2)'"),
]
CONTROLS_FOR["plane-02-from-a-rule-to-a-picture"] = [
    ("▲ pressed once, not twice", "lesson.md", "```keys A04 entry=alg after=A03\n▲ ▲ ENTER ENTER\n", "```keys A04 entry=alg after=A03\n▲ ENTER ENTER\n", {},
     "A04: printed keys and vector disagree in STU alg mode"),
    ("−3 times itself quoted below zero", "lesson.md", '<disp v="D02">9.0000<', '<disp v="D02">-9.0000<', {}, "D-D02: the prose shows '-9.0000'"),
    ("a point off the line quoted as on it", "lesson.md", '<disp v="C01">-7.0000<', '<disp v="C01">-9.0000<', {}, "D-C01: the prose shows '-9.0000'"),
]
CONTROLS_FOR["plane-03-what-a-line-tells-you"] = [
    ("the start and the step changed round", "lesson.md", "```keys A01 entry=rpn\n4 ENTER 3 × 6 +\n", "```keys A01 entry=rpn\n6 ENTER 3 × 4 +\n", {},
     "A01: printed keys and vector disagree in STU rpn mode"),
    ("a carrier's line drawn from another rule", "lesson.md", "lines: 4 6, 2 14", "lines: 6 4, 2 14", {}, "shows meet '(4, 22)', but it shows '(2.5, 19)'"),
    ("the meeting place quoted the wrong way round", "lesson.md", 'k="meet">(4, 22)<', 'k="meet">(22, 4)<', {}, "the prose quotes '(22, 4)'"),
]
CONTROLS_FOR["angle-01-points-lines-and-angles"] = [
    ("the wrong scale's reading quoted as the angle", "lesson.md", '<disp v="P01">130.0000<', '<disp v="P01">50.0000<', {},
     "D-P01: the prose shows '50.0000'"),
    ("a turn cut into 6, not 8", "lesson.md", "```keys K01 entry=alg\n360 ÷ 8 ENTER\n",
     "```keys K01 entry=alg\n360 ÷ 6 ENTER\n", {}, "K01: printed keys and vector disagree in STU alg mode"),
    ("RPN's reflex angle taken the wrong way round", "lesson.md", "```keys R01 entry=rpn\n360 ENTER 50 −\n",
     "```keys R01 entry=rpn\n50 ENTER 360 −\n", {}, "R01: printed keys and vector disagree in STU rpn mode"),
    ("the angles from the wall added, not taken away", "lesson.md", '<disp v="B01">75.0000<', '<disp v="B01">145.0000<', {},
     "D-B01: the prose shows '145.0000'"),
]
CONTROLS_FOR["tri-01-the-angles-of-a-triangle"] = [
    ("the third angle taken from a full turn", "lesson.md", "```keys B01 entry=alg\n180 − 62 − 71 ENTER\n", "```keys B01 entry=alg\n360 − 62 − 71 ENTER\n", {},
     "B01: printed keys and vector disagree in STU alg mode"),
    ("the three readings quoted as 180", "lesson.md", '<disp v="A01">181.0000<', '<disp v="A01">180.0000<', {}, "D-A01: the prose shows '180.0000'"),
    ("the moving corner's angle that is not what is left", "lesson.md", "shows: c | 47°", "shows: c | 48°", {}, "shows c '48°', but it shows '47°'"),
    ("a figure that prints an angle the lesson asks for", "lesson.md", "marks: names\nwith: outside\nmove: off\n", "marks: names\nwith: outside\nmove: off\nshows: out | 133°\n", {},
     "marks: names prints no number"),
]
CONTROLS_FOR["tri-02-three-facts-fix-a-triangle"] = [
    ("the least third side taken as the sum", "lesson.md", "```keys B01 entry=alg\n9 − 5 ENTER\n", "```keys B01 entry=alg\n9 + 5 ENTER\n", {},
     "B01: printed keys and vector disagree in STU alg mode"),
    ("two short sides quoted as long enough", "lesson.md", '<disp v="A01">7.0000<', '<disp v="A01">9.0000<', {}, "D-A01: the prose shows '9.0000'"),
    ("the second triangle left out of the figure", "lesson.md", "left: 30\nright: 5\nshows: meets | 2", "left: 30\nright: 5\nshows: meets | 1", {},
     "shows meets '1', but it shows '2'"),
]
CONTROLS_FOR["tri-03-two-equal-sides"] = [
    ("the top angle not halved away", "lesson.md", '<disp v="A02">70.0000<', '<disp v="A02">140.0000<', {}, "D-A02: the prose shows '140.0000'"),
    ("one base angle forgotten in the keys", "lesson.md", "```keys B01 entry=alg\n180 − 52 − 52 ENTER\n", "```keys B01 entry=alg\n180 − 52 ENTER\n", {},
     "B01: printed keys and vector disagree in STU alg mode"),
    ("a halving line between unequal sides", "lesson.md", "b: 70\nmarks: names\nwith: halved", "b: 60\nmarks: names\nwith: halved", {}, "halves C between equal sides"),
]
CONTROLS_FOR["pyth-01-squares-on-the-sides"] = [
    ("the sides added in the keys", "lesson.md", "```keys A01 entry=alg\n5 × 5 + 12 × 12 ENTER\n", "```keys A01 entry=alg\n5 + 12 ENTER\n", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("the root of 13 quoted as exact", "lesson.md", '<disp v="B01" e="rpn">≈3.6056<', '<disp v="B01" e="rpn">3.6056<', {}, "D-B01"),
    ("the area left free taken for the whole square", "lesson.md", "shows: left | 169", "shows: left | 289", {}, "shows left '289', but it shows '169'"),
]
CONTROLS_FOR["pyth-02-the-rule-turned-round"] = [
    ("the squares added where the long side is known", "lesson.md", "```keys A01 entry=alg\n6.25 × 6.25 − 1.75 × 1.75 ENTER\n", "```keys A01 entry=alg\n6.25 × 6.25 + 1.75 × 1.75 ENTER\n", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("a triangle that only looks right, quoted as fitting", "lesson.md", '<disp v="C01">288.0000<', '<disp v="C01">289.0000<', {}, "D-C01: the prose shows '289.0000'"),
]
CONTROLS_FOR["pyth-03-from-point-to-point"] = [
    ("the way across with its minus sign lost", "lesson.md", "```keys B01 entry=alg\n√x 5 × 5 + 12 × 12 ENTER\n", "```keys B01 entry=alg\n√x 1 × 1 + 12 × 12 ENTER\n", {}, "B01: printed keys and vector disagree in STU alg mode"),
    ("the way along the grid quoted as the straight one", "lesson.md", '<disp v="A01">5.0000<', '<disp v="A01">7.0000<', {}, "D-A01: the prose shows '7.0000'"),
]
CONTROLS_FOR["area-01-how-many-squares"] = [
    ("the corner added to the deck", "lesson.md", "```keys B01 entry=alg\n12 × 9 − 5 × 4 ENTER\n", "```keys B01 entry=alg\n12 × 9 + 5 × 4 ENTER\n", {}, "B01: printed keys and vector disagree in STU alg mode"),
    ("the halves along the edges left out", "lesson.md", '<disp v="A01">8.7500<', '<disp v="A01">6.2500<', {}, "D-A01: the prose shows '6.2500'"),
    ("the deck's outline crossing itself", "lesson.md", ". 12 0, . 12 5, . 7 5, . 7 9, . 0 9\nlabels: dots\njoin: on\ndrag", ". 12 5, . 12 0, . 7 5, . 7 9, . 0 9\nlabels: dots\njoin: on\ndrag", {}, "two of its sides meet away from their corners"),
]
CONTROLS_FOR["area-02-cut-and-slide"] = [
    ("the triangle's half forgotten", "lesson.md", "```keys C01 entry=alg\n9 × 5 ÷ 2 ENTER\n", "```keys C01 entry=alg\n9 × 5 ENTER\n", {}, "C01: printed keys and vector disagree in STU alg mode"),
    ("a parallelogram that leans past its base in one piece", "lesson.md", "lean: 9\nstrips: 3", "lean: 9\nstrips: 1", {}, "misses the base"),
    ("the moving top's area with the half forgotten", "lesson.md", "shows: area | 22.5", "shows: area | 45", {}, "shows area '45', but it shows '22.5'"),
]
CONTROLS_FOR["area-03-cut-it-up"] = [
    ("the brackets round the parallel sides forgotten", "lesson.md", "```keys A01 entry=alg\n() 4 + 10 ▶ × 6 ÷ 2 ENTER\n", "```keys A01 entry=alg\n4 + 10 × 6 ÷ 2 ENTER\n", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("a cut that misses the trapezoids' common side", "lesson.md", "cuts: 10 0 6 6", "cuts: 10 0 6 5", {}, "from edge to edge"),
    ("the end wall's roof not halved", "lesson.md", "```keys D01 entry=rpn\n8 ENTER 5 × 8 ENTER 4 × 2 ÷ +\n", "```keys D01 entry=rpn\n8 ENTER 5 × 8 ENTER 4 × +\n", {}, "D01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["circ-01-round-and-across"] = [
    ("the step that types ANS once instead of twice", "lesson.md", "+ GOLD LASTx × GOLD LASTx ENTER", "+ GOLD LASTx ENTER", {}, "A03: printed keys and vector disagree in STU alg mode"),
    ("the brackets round one turn of the wheel forgotten", "lesson.md", "100 ÷ () GOLD π × 0.7 ▶ ENTER", "100 ÷ GOLD π × 0.7 ENTER", {}, "D01: printed keys and vector disagree in STU alg mode"),
    ("the outer polygon's number a decimal off", "lesson.md", "shows: outside | 3.2154", "shows: outside | 3.2153", {}, "shows outside '3.2153', but it shows '3.2154'"),
]
CONTROLS_FOR["circ-02-how-large-is-a-circle"] = [
    ("the radius taken only once", "lesson.md", "```keys A01 entry=alg\nGOLD π × 5 × 5 ENTER\n", "```keys A01 entry=alg\nGOLD π × 5 ENTER\n", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("the ring's brackets forgotten", "lesson.md", "GOLD π × () 5 × 5 − 3 × 3 ▶ ENTER", "GOLD π × 5 × 5 − 3 × 3 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
    ("the root forgotten on the way back to the radius", "lesson.md", "50 GOLD π ÷ √x", "50 GOLD π ÷", {}, "D01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["circ-03-a-part-of-a-circle"] = [
    ("the slice worked out like the arc", "lesson.md", "40 ÷ 360 × GOLD π × 9 × 9 ENTER", "40 ÷ 360 × 2 × GOLD π × 9 ENTER", {}, "B01: printed keys and vector disagree in STU alg mode"),
    ("the brackets round the whole way round forgotten", "lesson.md", "360 × 5 ÷ () 2 × GOLD π × 10 ▶ ENTER", "360 × 5 ÷ 2 × GOLD π × 10 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
    ("the Earth's share upside down", "lesson.md", "360 ENTER 7.2 ÷ 800 ×", "7.2 ENTER 360 ÷ 800 ×", {}, "D01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["circ-04-angles-on-a-circle"] = [
    ("the angle at the edge doubled and not halved", "lesson.md", "110 ÷ 2 ENTER", "110 × 2 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("the brackets round what is left forgotten", "lesson.md", "() 180 − 2 × 42 ▶ ÷ 2 ENTER", "180 − 2 × 42 ÷ 2 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
    ("the angle at the centre not doubled", "lesson.md", "180 ENTER 2 ENTER 42 × − 2 ÷", "180 ENTER 42 − 2 ÷", {}, "C01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["circ-05-a-line-that-only-touches"] = [
    ("the squares added on the way to the tangent", "lesson.md", "√x 13 × 13 − 5 × 5 ENTER", "√x 13 × 13 + 5 × 5 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("one right angle forgotten", "lesson.md", "360 − 2 × 90 − 50 ENTER", "360 − 90 − 50 ENTER", {}, "B01: printed keys and vector disagree in STU alg mode"),
    ("metres added to kilometres", "lesson.md", "6371.05 ENTER 6371.05 × 6371 ENTER 6371 × − √x", "6421 ENTER 6421 × 6371 ENTER 6371 × − √x", {}, "C01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["sim-01-the-same-shape"] = [
    ("the scale factor upside down", "lesson.md", "40 ÷ 10 × 15 ENTER", "10 ÷ 40 × 15 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("metres taken for kilometres", "lesson.md", "6.4 × 25000 ÷ 100000 ENTER", "6.4 × 25000 ÷ 100 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
    ("multiplied by the scale on the way to the map", "lesson.md", "3 ENTER 100000 × 25000 ÷", "3 ENTER 25000 × 100000 ÷", {}, "D01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["sim-02-two-angles-are-enough"] = [
    ("the two parts of the side swapped", "lesson.md", "7 ÷ 5 × 4 ENTER", "5 ÷ 7 × 4 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("the shadow over the stick", "lesson.md", "1.5 ÷ 2 × 48 ENTER", "2 ÷ 1.5 × 48 ENTER", {}, "B01: printed keys and vector disagree in STU alg mode"),
    ("the river's triangles matched wrongly", "lesson.md", "24 ENTER 15 ÷ 18 ×", "15 ENTER 24 ÷ 18 ×", {}, "C01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["sim-03-twice-as-long"] = [
    ("an area multiplied only once", "lesson.md", "0.6 × 2.5 × 2.5 ENTER", "0.6 × 2.5 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("the zeros of the map lost", "lesson.md", "3 ENTER 0.5 × 0.5 ×", "3 ENTER 5 × 5 ×", {}, "B01: printed keys and vector disagree in STU rpn mode"),
    ("the root forgotten on the way back", "lesson.md", "4 × √x 45 ÷ 20 ENTER", "4 × 45 ÷ 20 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["sim-04-three-triangles-in-one"] = [
    ("the parts added and not multiplied", "lesson.md", "√x 9 × 16 ENTER", "√x 9 + 16 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("the wrong part of the hypotenuse", "lesson.md", "25 ENTER 9 × √x", "25 ENTER 16 × √x", {}, "B01: printed keys and vector disagree in STU rpn mode"),
    ("the whole line for the other part", "lesson.md", "√x 1 × 7 ENTER", "√x 1 × 8 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["vol-01-layer-on-layer"] = [
    ("the depth added to the floor", "lesson.md", "2.4 × 1.5 × 1.2 ENTER", "2.4 × 1.5 + 1.2 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("the triangle's half forgotten", "lesson.md", "2.4 × 1.7 ÷ 2 × 3.5 ENTER", "2.4 × 1.7 × 3.5 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
    ("100 litres to a cubic metre", "lesson.md", "500 ENTER 1000 ÷ 0.8 ÷", "500 ENTER 100 ÷ 0.8 ÷", {}, "D01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["vol-02-unrolled"] = [
    ("only three of the six rectangles", "lesson.md", "2 × () 40 × 30 + 40 × 25 + 30 × 25 ENTER", "40 × 30 + 40 × 25 + 30 × 25 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("a label as long as half the way round", "lesson.md", "2 GOLD π × 3.7 × 10.8 ×", "GOLD π 3.7 × 10.8 ×", {}, "B01: printed keys and vector disagree in STU rpn mode"),
    ("the radius only once", "lesson.md", "GOLD π × 3.7 × 3.7 × 10.8 ENTER", "GOLD π × 3.7 × 10.8 ENTER", {}, "D01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["vol-03-a-third-of-it"] = [
    ("half of the cylinder", "lesson.md", "GOLD π × 3.2 × 3.2 × 2.1 ÷ 3 ENTER", "GOLD π × 3.2 × 3.2 × 2.1 ÷ 2 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("the third forgotten", "lesson.md", "230.3 ENTER 230.3 × 146.6 × 3 ÷", "230.3 ENTER 230.3 × 146.6 ×", {}, "B01: printed keys and vector disagree in STU rpn mode"),
    ("the whole width for the half", "lesson.md", "√x 186.4 × 186.4 − 115.15 × 115.15 ENTER", "√x 186.4 × 186.4 − 115.15 × 230.3 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["vol-04-the-ball"] = [
    ("half a ball for the whole", "lesson.md", "4 ÷ 3 × GOLD π × 11 × 11 × 11 ENTER", "2 ÷ 3 × GOLD π × 11 × 11 × 11 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("the radius not multiplied by itself", "lesson.md", "4 GOLD π × 0.6 × 0.6 ×", "4 GOLD π × 0.6 ×", {}, "B01: printed keys and vector disagree in STU rpn mode"),
    ("a cylinder only as high as the radius", "lesson.md", "2 ÷ 3 × GOLD π × 11 × 11 × 22 ENTER", "2 ÷ 3 × GOLD π × 11 × 11 × 11 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["vol-05-eight-times-as-heavy"] = [
    ("the factor only twice", "lesson.md", "0.4 × 1.5 × 1.5 × 1.5 ENTER", "0.4 × 1.5 × 1.5 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("a half in place of an eighth", "lesson.md", "120 ENTER 0.5 × 0.5 × 0.5 ×", "120 ENTER 0.5 ×", {}, "C01: printed keys and vector disagree in STU rpn mode"),
    ("the ice still in one piece", "lesson.md", "8 × 6 × 4 × 4 ENTER", "6 × 8 × 8 ENTER", {}, "D01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["move-01-halfway"] = [
    ("the difference for the sum", "lesson.md", "() 120 + 480 ▶ ÷ 2 ENTER", "() 480 − 120 ▶ ÷ 2 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("the minus sign lost", "lesson.md", "5 +/− ENTER 8 + 2 ÷", "5 ENTER 8 + 2 ÷", {}, "B01: printed keys and vector disagree in STU rpn mode"),
    ("only the step", "lesson.md", "4 +/− + 9 ÷ 3 ENTER", "9 ÷ 3 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["move-02-how-steep"] = [
    ("across divided by up", "lesson.md", "84 ÷ 1200 ENTER", "1200 ÷ 84 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("the two orders mixed", "lesson.md", "2 ENTER 7 − 9 ENTER 1 − ÷", "7 ENTER 2 − 9 ENTER 1 − ÷", {}, "C01: printed keys and vector disagree in STU rpn mode"),
    ("the wrong point taken", "lesson.md", "() 6 − 0 ▶ ÷ () 10 − 2 ENTER", "() 6 − 0 ▶ ÷ () 10 − 0 ENTER", {}, "D01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["move-03-slide-and-fold"] = [
    ("slid up for down", "lesson.md", "260 − 375 ENTER", "260 + 375 ENTER", {}, "A02: printed keys and vector disagree in STU alg mode"),
    ("folded over 0", "lesson.md", "1 + () 1 − 5 +/− ENTER", "0 + () 0 − 5 +/− ENTER", {}, "B01: printed keys and vector disagree in STU alg mode"),
    ("the straight way without the fold", "lesson.md", "12 ENTER 12 × 9 ENTER 9 × + √x", "12 ENTER 12 × 3 ENTER 3 × + √x", {}, "D01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["move-04-a-quarter-turn"] = [
    ("turned to the right", "lesson.md", "80 − () 45 − 30 ENTER", "80 + () 45 − 30 ENTER", {}, "B01: printed keys and vector disagree in STU alg mode"),
    ("across taken for up", "lesson.md", "45 ENTER 95 ENTER 35 − +", "45 ENTER 45 ENTER 20 − +", {}, "C02: printed keys and vector disagree in STU rpn mode"),
    ("the slope only turned over", "lesson.md", "1 +/− ÷ 0.8 ENTER", "1 ÷ 0.8 ENTER", {}, "D01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["move-05-one-after-the-other"] = [
    ("the second fold from the wrong place", "lesson.md", "250 + () 250 − 160 ENTER", "250 + () 250 − 40 ENTER", {}, "A02: printed keys and vector disagree in STU alg mode"),
    ("the minus sign lost", "lesson.md", "1 +/− ENTER 4 +", "1 ENTER 4 +", {}, "B01: printed keys and vector disagree in STU rpn mode"),
    ("only one number doubled", "lesson.md", "√x 8 × 8 + 6 × 6 ENTER", "√x 8 × 8 + 3 × 3 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["proof-01-always"] = [
    ("41 left out", "lesson.md", "39 × 39 + 39 + 41 ENTER", "39 × 39 + 39 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("the n left out", "lesson.md", "40 ENTER 40 × 40 + 41 +", "40 ENTER 40 × 41 +", {}, "A02: printed keys and vector disagree in STU rpn mode"),
    ("the angle itself", "lesson.md", "180 − 65 ENTER", "90 − 65 ENTER", {}, "B01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["proof-02-what-it-stands-on"] = [
    ("one angle left out", "lesson.md", "180 − 62 − 71 ENTER", "180 − 62 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("half for a third", "lesson.md", "180 ENTER 3 ÷", "180 ENTER 2 ÷", {}, "B01: printed keys and vector disagree in STU rpn mode"),
    ("two right angles", "lesson.md", "90 × 3 ENTER", "90 × 2 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["proof-03-the-other-way-round"] = [
    ("only the way across", "lesson.md", "√x 2 × 2 + 6 × 6 ENTER", "√x 2 × 2 + 2 × 6 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("the root left out", "lesson.md", "2 ENTER 2 × 6 ENTER 6 × + √x", "2 ENTER 2 × 6 ENTER 6 × +", {}, "A01: printed keys and vector disagree in STU rpn mode"),
    ("the middle of only two houses", "lesson.md", "4 ENTER 4 × 2 ENTER 2 × + √x", "4 ENTER 4 × 0 ENTER 0 × + √x", {}, "B01: printed keys and vector disagree in STU rpn mode"),
]
CONTROLS_FOR["proof-04-suppose-it-werent-so"] = [
    ("only one right angle", "lesson.md", "180 − 90 − 90 ENTER", "180 − 90 ENTER", {}, "A01: printed keys and vector disagree in STU alg mode"),
    ("a prime forgotten", "lesson.md", "2 ENTER 3 × 5 × 7 × 11 × 13 × 1 +", "2 ENTER 3 × 5 × 7 × 11 × 1 +", {}, "B01: printed keys and vector disagree in STU rpn mode"),
    ("59 by 59", "lesson.md", "59 × 509 ENTER", "59 × 59 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["proof-05-the-square-that-grew"] = [
    ("the square's sides for the rectangle", "lesson.md", "5 × 13 ENTER", "5 × 8 ENTER", {}, "A02: printed keys and vector disagree in STU alg mode"),
    ("across divided by up", "lesson.md", "2 ENTER 5 ÷", "5 ENTER 2 ÷", {}, "B02: printed keys and vector disagree in STU rpn mode"),
    ("only one triangle taken away", "lesson.md", "17 × 17 − 4 × 30 ENTER", "17 × 17 − 1 × 30 ENTER", {}, "C01: printed keys and vector disagree in STU alg mode"),
]
CONTROLS_FOR["angle-02-angle-pairs"] = [
    # A twin may not be another problem run backwards (abacus #7350): S1T1's first draft, 52 giving 128, against
    # exercise 1's 128 giving 52.
    ("a twin that is an exercise's inverse", [
        ("lesson.md", "A path leaves the straight road at 57°.", "A path leaves the straight road at 52°."),
        ("vectors.txt", "57 path, typed | MODE33 FIX4 123 ENTER | N=123 %LINE=123", "52 path, typed | MODE33 FIX4 128 ENTER | N=128 %LINE=128")],
     None, None, {}, "item S1T1 has the same numbers, with its answer, as angle-02 exercise 1"),
    ("the opposite angle quoted as the one beside it", "lesson.md", '<disp v="V02">70.0000<', '<disp v="V02">110.0000<', {},
     "D-V02: the prose shows '110.0000'"),
    ("an angle round the point added, not taken away", "lesson.md", "```keys P01 entry=alg\n360 − 120 − 95 ENTER\n",
     "```keys P01 entry=alg\n360 − 120 + 95 ENTER\n", {}, "P01: printed keys and vector disagree in STU alg mode"),
    ("RPN taking 180 from 70", "lesson.md", "```keys S01 entry=rpn\n180 ENTER 70 −\n",
     "```keys S01 entry=rpn\n70 ENTER 180 −\n", {}, "S01: printed keys and vector disagree in STU rpn mode"),
    ("the angle beside 41 quoted as 41", "lesson.md", '<disp v="E04">139.0000<', '<disp v="E04">41.0000<', {},
     "D-E04: the prose shows '41.0000'"),
]
CONTROLS_FOR["parallel-01-parallel-lines"] = [
    ("the angle beside q quoted as equal to it", "lesson.md", '<disp v="A01">115.0000<', '<disp v="A01">65.0000<', {},
     "D-A01: the prose shows '65.0000'"),
    ("co-interior angles typed as equal", "lesson.md", "```keys I01 entry=alg\n65 + 115 ENTER\n",
     "```keys I01 entry=alg\n65 + 65 ENTER\n", {}, "I01: printed keys and vector disagree in STU alg mode"),
    ("RPN adding where it should take away", "lesson.md", "   ```keys E03 entry=rpn\n   180 ENTER 104 −\n",
     "   ```keys E03 entry=rpn\n   180 ENTER 104 +\n", {}, "E03: printed keys and vector disagree in STU rpn mode"),
    ("a slip that is the answer itself", "lesson.md", "slip: CPG1E1 | a straight line",
     "slip: CPG1E | a straight line", {}, "item CPG1E: slip CPG1E (a straight line, not a right angle) gives the answer itself"),
]
CONTROLS_FOR["rpn-03-the-display"].append(
    ("an example that relies on a setting the one before it changed", "lesson.md",
     "```keys P01\nGOLD DISP FIX 4 2 ENTER 3 ÷\n", "```keys P01\n2 ENTER 3 ÷\n", {},
     "P01: working through in order"))
GREENS_FOR = {
    "bin-01-counting-in-two-symbols": [
        # a quote is found by its words: its line breaks and its apostrophes' shapes are not part of it
        ("a quote's line broken elsewhere", "lesson.md", "par 1000, et\ndeux fois huit", "par 1000, et deux fois\nhuit"),
        ("a quote's curly apostrophe typed straight", "lesson.md", "C’est pourquoi deux s’écrit", "C'est pourquoi deux s'écrit"),
    ],
    "fn-01-functions-as-programs": [
        # a legend that reads as maths is a key beside "key" (abacus #7445): no hand line needed there
        ("the x² key, named as a key", "lesson.md", "in Y, x² squares the one in X, and + adds the two.",
         "in Y, the x² key squares the one in X, and + adds the two."),
    ],
    "der-01-the-derivative": [
        # the same planted pair, with its hand line: a judged cousin passes
        ("a twin with a problem's numbers, listed in the hand file", DR1T1_AT_3, None, None,
         {"TWIN_HAND": "twin_hand_controls.txt"}),
    ],
    "eq-03-two-answers-and-inequalities": [
        # A table's bars are cell walls, spaced from the span, not an absolute value (abacus #7372).
        ("a table whose cells hold maths, bars spaced", "lesson.md", "\n## Exercises\n",
         "\n| $x$ | 0 | 5 |\n|---|---|---|\n| $2x + 3 − 11$ | −8 | 2 |\n\n## Exercises\n"),
    ],
    "whole-01-adding-and-subtracting": [
        ("a plain sentence reworded, the same numbers in the same order", "lesson.md",
         "A store holds 742 loaves, and 368 are sent out.", "A store has 742 loaves and sends out 368."),
        ("a why number from the lead-in above an example's first entry variant",
         [("lesson.md", "So $3452 + 1879 = 5331$. Now the check:", "So, in 4 columns, $3452 + 1879 = 5331$. Now the check:"),
          ("lesson.md", "to make a long number easier to read.\n",
           "to make a long number easier to read.\n\n```why\nask: Why do the 4 columns add one at a time?\nbecause: Each column's carry belongs to the next column to the left.\n```\n")], None, None),
        ("a story sentence reworded, the same numbers", "lesson.md",
         "Tobin had 5000 loaves to deliver this season and has delivered 2768.",
         "This season Tobin had 5000 loaves to deliver, and 2768 are delivered."),
        ("the same maths in both voices",
         [("lesson.md", "and 1879 in the autumn.</voice><voice", "and 1879 in the autumn, $3452 + 1879$ in all.</voice><voice"),
          ("lesson.md", "and 1879 in the autumn.</voice> How much", "and 1879 in the autumn, $3452 + 1879$ in all.</voice> How much")],
         None, None),
    ],
    "frac-01-equivalent-fractions": [
        ("a block's RPN variant written before its algebraic one", "lesson.md",
         "```keys Q02 entry=alg\n1 ÷ 2 ENTER\n```\n\n```keys Q02 entry=rpn\n1 ENTER 2 ÷\n```\n",
         "```keys Q02 entry=rpn\n1 ENTER 2 ÷\n```\n\n```keys Q02 entry=alg\n1 ÷ 2 ENTER\n```\n"),
    ],
    "num-02-fractions": [
        ("an input written in the display's form, in a sentence about no screen", "lesson.md",
         "## Typing a fraction\n", "## Typing a fraction\n\nA board 0.3750 inches thick is typed as .3.8.\n"),
    ],
    "rpn-03-the-display": [
        ("an input written in the display's form, in a sentence about no screen", "lesson.md",
         "## ALL: no padding\n", "## ALL: no padding\n\nA rate of 0.0825 is typed as it is written.\n"),
    ],
    "rpn-02-storing-numbers": [
        ("a price written in prose at the display's places", "lesson.md", "## A running total\n",
         "## A running total\n\nA 12.50 lunch and a 7.25 coffee are typed as 12.5 and 7.25.\n"),
    ],
}


# T249 batch 1: the widgets (tools/widgets.py, tools/exprs.py and check.py's widget_keyrun; abacus #20484, #20488).
SECANT_W01 = "```widget W01 secant-tangent\nf: 2*x^2\na: 1\nh: 1\nhmin: 0.001\nshows: slope | 6.0000\n```\n"
# trig-03's fence as it stands: batch 2 gave cos 30° its mark line (STU draws ≈ before 0.8660, tutor H131)
CIRCLE_W01 = "```widget W01 unit-circle\nangle: 30\nunit: deg\nmark: cos | ≈\nshows: cos | 0.8660\nshows: sin | 0.5000\n```\n"
CONTROLS_FOR["der-01-the-derivative"] += [
    ("a widget function with implicit multiplication", "lesson.md", "f: 2*x^2\n", "f: 2x^2\n", {},
     "widget W01: f: no implicit multiplication"),
    ("a secant slope that is not the slope", "lesson.md", "shows: slope | 6.0000\n", "shows: slope | 6.0001\n", {},
     "widget W01: shows slope '6.0001', but it works out to 6.0000"),
    # T305: der-01's two numbered equations and its references (A224)
    ("a reference to an equation that was renamed", "lesson.md", 'as the rule <eq ref="ball-speed"> said.',
     'as the rule <eq ref="ball-speeds"> said.', {}, '<eq ref="ball-speeds"> refers to no numbered equation'),
    ("a reference in an item's topics", "lesson.md", "topics: average-rate\n",
     'topics: average-rate <eq ref="ball-speed">\n', {}, "in an item's field other than prompt:"),
    ("a numbered equation with no name", "lesson.md", '```math ball-speed name="the ball\'s speed at time t, the derivative of '
     'its distance"\n', "```math ball-speed\n", {}, "the numbered equation ball-speed has no name"),
]
CONTROLS_FOR.setdefault("angle-01-points-lines-and-angles", []).extend([
    # T305: a display is the same in every voice, so a voice span holds none
    ("a maths display in one voice", "lesson.md",
     '<voice v="plain">A harbour town on a wide bay is being mapped for the first time.</voice>',
     '<voice v="plain">A harbour town on a wide bay is being mapped for the first time.\n\n```math\n360 ÷ 8 = 45\n```\n</voice>',
     {}, '<voice v="plain"> holds a ```math display'),
])
GREENS_FOR.setdefault("der-01-the-derivative", []).append(
    ("a reference in an item's prompt", "lesson.md", "prompt: For $d(t) = 2t^{2}$, how fast is the ball going at $t = 3.5$?",
     'prompt: For $d(t) = 2t^{2}$, how fast is the ball going at $t = 3.5$? <eq ref="ball-speed"> gives it.'))
CONTROLS_FOR["trig-03-the-unit-circle"] += [
    # the calculator prints cos 90° and sin 180° as 0.0000, never -0.0000 (tutor #20494); Python cannot tell them apart
    ("a cos readout of -0.0000 at 90 degrees", "lesson.md", CIRCLE_W01,
     CIRCLE_W01 + "\n" + CIRCLE_W01.replace("W01", "W09").replace("angle: 30", "angle: 90")
     .replace("cos | 0.8660", "cos | -0.0000").replace("sin | 0.5000", "sin | 1.0000"), {},
     "widget W09: shows cos '-0.0000', but the calculator prints '0.0000'"),
    ("a sin readout of -0.0000 at 180 degrees", "lesson.md", CIRCLE_W01,
     CIRCLE_W01 + "\n" + CIRCLE_W01.replace("W01", "W09").replace("angle: 30", "angle: 180")
     .replace("cos | 0.8660", "cos | -1.0000").replace("sin | 0.5000", "sin | -0.0000"), {},
     "widget W09: shows sin '-0.0000', but the calculator prints '0.0000'"),
    # near pi/2 in radians the calculator prints a tiny cosine in SCI, where Python's 4 places read 0.0000
    ("a radian cos readout the calculator prints in SCI", "lesson.md", CIRCLE_W01,
     CIRCLE_W01 + "\n" + CIRCLE_W01.replace("W01", "W09").replace("angle: 30\nunit: deg", "angle: 1.5707963268\nunit: rad")
     .replace("cos | 0.8660", "cos | 0.0000").replace("sin | 0.5000", "sin | 1.0000"), {},
     "widget W09: shows cos '0.0000', but the calculator prints"),
]
CONTROLS_FOR["int-01-area-under-a-curve"] += [
    ("left rectangles with the right ones' total", "lesson.md", "side: right\n", "side: left\n", {},
     "widget W01: shows total '14.0000', but it works out to 5.0000"),
    ("a riemann integral that is not the integral", "lesson.md", "shows: integral | 9.0000\n",
     "shows: integral | 9.0001\n", {}, "widget W01: shows integral '9.0001', but it works out to 9.0000"),
]
CONTROLS += [                                   # rpn-01's own list (main() reads CONTROLS for it)
    ("a stack replaying a block that is not there", "lesson.md", "keys: S01\n```", "keys: S99\n```", {},
     "widget W01: keys 'S99' is not a keys block in the lesson"),
]
# -x^2 is -(x^2) and ^ is right-associative on the calculator in both entries as in Python: a second secant that leans
# on each stays green (abacus #20488)
GREENS_FOR.setdefault("der-01-the-derivative", []).extend([
    ("a function read as -(x^2), in rpn and alg", "lesson.md", SECANT_W01,
     SECANT_W01 + "\n" + SECANT_W01.replace("W01", "W09").replace("f: 2*x^2", "f: -x^2").replace("slope | 6.0000", "slope | -3.0000")),
    ("a power read right to left, in rpn and alg", "lesson.md", SECANT_W01,
     SECANT_W01 + "\n" + SECANT_W01.replace("W01", "W09").replace("f: 2*x^2", "f: 2^x^2").replace("slope | 6.0000", "slope | 14.0000")),
    # sin(x) keyed in radians, as Python works it, though the lesson's calculator starts in degrees (primer #20518).
    # Its slope is rounded, so STU draws ≈ before it, and the fence says so (batch 2, abacus #21719)
    ("a function with sin(x), keyed in radians", "lesson.md", SECANT_W01,
     SECANT_W01 + "\n" + SECANT_W01.replace("W01", "W09").replace("f: 2*x^2", "f: sin(x)")
     .replace("shows: slope | 6.0000", "mark: slope | ≈\nshows: slope | 0.0678")),
])

# T249 batch 2 (A211; abacus #21714, #21719; primer #21717, #21723): a plant per figure, each through check.py.
CONTROLS_FOR["der-01-the-derivative"] += [
    # a batch 1 widget's rounded readout with no mark line: found by this check's first run (tutor H133)
    ("a sin(x) slope's ≈ missing from the fence", "lesson.md", SECANT_W01,
     SECANT_W01 + "\n" + SECANT_W01.replace("W01", "W09").replace("f: 2*x^2", "f: sin(x)")
     .replace("slope | 6.0000", "slope | 0.0678"), {}, "widget W09: STU draws '≈' before slope (rpn), the fence no mark"),
]
CONTROLS_FOR.setdefault("whole-01-adding-and-subtracting", []).extend([
    ("a tens-counter start that does not fit its places", "lesson.md", "places: 4\nstart: 5000\n",
     "places: 4\nstart: 50000\n", {}, "widget W01: start 50000 does not fit in 4 places"),
    ("a tens-counter's digits after one press, not at its start", "lesson.md", "shows: digits | 5000\n",
     "shows: digits | 4999\n", {}, "widget W01: shows digits '4999', but it shows '5000'"),
])
CONTROLS_FOR.setdefault("neg-01-negative-numbers", []).extend([
    ("a number line's end with a hyphen for the minus", "lesson.md", "shows: end | −3\n", "shows: end | -3\n", {},
     "widget W02: shows end '-3', but it shows '−3'"),
    ("taking away −6 read as adding it", "lesson.md", "start: -4\nop: take\n", "start: -4\nop: add\n", {},
     "widget W03: end -10 off the line -6 to 4"),
])
CONTROLS_FOR.setdefault("lin-01-slope-and-intercept", []).extend([
    ("a point moved, the readouts not", "lesson.md", "x1: 3\ny1: 9\n", "x1: 3\ny1: 8\n", {},
     "widget G01: shows rise '4', but it shows '5'"),
    ("two points with one x at the start", "lesson.md", "x2: 5\ny2: 13\n", "x2: 3\ny2: 13\n", {},
     "widget G01: x1 and x2 are both 3"),
])
CONTROLS_FOR.setdefault("frac-01-equivalent-fractions", []).extend([
    ("a cut named in simplest form", "lesson.md", "shows: cut | 2/4\n", "shows: cut | 1/2\n", {},
     "widget W01: shows cut '1/2', but it shows '2/4'"),
])
CONTROLS_FOR.setdefault("exp-02-the-number-e", []).extend([
    ("a factor read at another rung", "lesson.md", "n: 12\n", "n: 365\n", {},
     "widget W01: shows factor '2.6130', but it works out to 2.7146"),
    # the mark, checked on keyrun (abacus #21719): one dropped where STU draws it
    ("the factor's ≈ dropped from the fence", "lesson.md", "mark: factor | ≈\n", "", {},
     "widget W01: STU draws '≈' before factor (rpn), the fence no mark"),
])
CONTROLS_FOR.setdefault("lim-01-approaching-a-limit", []).extend([
    ("rows from below where the fence's value is the row above", "lesson.md", "side: both\n", "side: below\n", {},
     "widget W01: shows value '2.1000', but it works out to 1.9000"),
    # and one given where STU draws none: (1.1^2 - 1) / (1.1 - 1) keyed is 2.1 exactly
    ("a ≈ on a readout the calculator gives exactly", "lesson.md", "shows: value | 2.1000\n",
     "mark: value | ≈\nshows: value | 2.1000\n", {}, "widget W01: STU draws no mark before value (rpn), the fence ≈"),
])
CONTROLS_FOR.setdefault("trig-03-the-unit-circle", []).extend([
    # batch 2 found the live figure's cos 30° unmarked where STU draws ≈ (tutor run H131); the fence and quote now say it
    ("cos 30° quoted bare in STU", "lesson.md", '<mode m="STU"><disp v="W01" kind="widget" k="cos">≈0.8660</disp>',
     '<mode m="STU"><disp v="W01" kind="widget" k="cos">0.8660</disp>', {},
     "STU draws ≈ before cos, and the prose quotes it bare there"),
    ("cos 30°'s mark dropped from the fence", "lesson.md", "mark: cos | ≈\n", "", {},
     "the prose quotes '≈0.8660', the widget shows '0.8660'"),
    ("the ≈ quoted in the 33s and 35s modes", "lesson.md", '<mode m="33s,35s"><disp v="W01" kind="widget" k="cos">0.8660</disp>',
     '<mode m="33s,35s"><disp v="W01" kind="widget" k="cos">≈0.8660</disp>', {}, "the prose quotes ≈ where the modes are 33s 35s"),
])
# T249 batch 3 (A220; abacus #22080, primer #22079): a plant per figure, each through check.py. The drawing's own
# plants (sides swapped, a twin misplaced, the dice transposed, names adjacent, "not to scale" dropped) are primer's.
CONTROLS_FOR.setdefault("angle-01-points-lines-and-angles", []).extend([
    ("a protractor read on the other scale", "lesson.md", "shows: angle | 50°\n", "shows: angle | 130°\n", {},
     "widget W02: shows angle '130°', but it shows '50°'"),
    # T249's controls (A222, abacus #22253): the first figure prints no number
    ("a number printed on the first figure", "lesson.md", "```widget W01 angle-arms\nangle: 40\n",
     "```widget W01 angle-arms\nangle: 40\nshows: angle | 40°\n", {}, "widget W01: angle-arms shows no 'angle'"),
])
CONTROLS_FOR.setdefault("angle-02-angle-pairs", []).extend([
    ("opposite angles at a crossing taken as neighbours", "lesson.md", "shows: c | 110°\n", "shows: c | 70°\n", {},
     "widget W04: shows c '70°', but it shows '110°'"),
])
CONTROLS_FOR.setdefault("parallel-01-parallel-lines", []).extend([
    ("co-interior angles taken as equal", "lesson.md", "shows: r | 115°\n", "shows: r | 65°\n", {},
     "widget W02: shows r '65°', but it shows '115°'"),
])
CONTROLS_FOR.setdefault("trig-02-right-triangles", []).extend([
    ("a ladder too steep for its sides' names", "lesson.md", "hyp: 5\nangle: 70\n", "hyp: 5\nangle: 85\n", {},
     "widget W02: angle is '85', not a number from 15 to 75"),
    ("the angle at A shown as B's", "lesson.md", "shows: angle | 70°\n", "shows: angle | 20°\n", {},
     "widget W02: shows angle '20°', but it shows '70°'"),
])
CONTROLS_FOR.setdefault("par-01-parallax", []).extend([
    ("a parallax angle of 0", "lesson.md", "p: 0.3136\n", "p: 0\n", {},
     "widget W01: p is '0', not a number from 0.0001 to 10"),
])
CONTROLS_FOR.setdefault("trig-04-polar-and-rectangular", []).extend([
    ("an ATAN twin for the point right of the y axis", "lesson.md", "x: 3\ny: 4\ntwin: none\n",
     "x: 3\ny: 4\ntwin: atan\n", {}, "widget W02: twin atan at x = 3"),
    ("the dragged point with a hyphen for its minus", "lesson.md", "x: 3\ny: 4\ntwin: atan\ndrag: on\nshows: point | (3, 4)\n",
     "x: -3\ny: 4\ntwin: atan\ndrag: on\nshows: point | (-3, 4)\n", {}, "widget W04: shows point '(-3, 4)', but it shows '(−3, 4)'"),
    ("the drag opening off its grid", "lesson.md", "x: 3\ny: 4\ntwin: atan\ndrag: on\n", "x: 9\ny: 4\ntwin: atan\ndrag: on\n", {},
     "widget W04: x '9' is outside its control's reach"),
])
CONTROLS_FOR.setdefault("cnt-01-counting", []).extend([
    ("a tree's ends added, not multiplied", "lesson.md", "shows: ends | 24\n", "shows: ends | 9\n", {},
     "widget W01: shows ends '9', but it shows '24'"),
])
CONTROLS_FOR.setdefault("prob-01-probability", []).extend([
    ("a double six counted in both orders", "lesson.md", "shows: count | 1 of 36\n", "shows: count | 2 of 36\n", {},
     "widget W01: shows count '2 of 36', but it shows '1 of 36'"),
])
# T249 after A226 (docs/proposals/2026-12-12-typed-figures.md; abacus #22582): the typed figures drawn. A plant for
# each lesson's new figure, each through check.py; the drawings' own plants (an arm turned 10°, a name in the wrong
# place) are primer's probe.
CONTROLS_FOR.setdefault("angle-02-angle-pairs", []).extend([
    ("a corner's other angle taken from 180", "lesson.md", "shows: other | 55°\n", "shows: other | 145°\n", {},
     "widget W02: shows other '145°', but it shows '55°'"),
    ("the names-only crossing drawn square", "lesson.md", "marks: names\nb: 70\n", "marks: names\nb: 90\n", {},
     "widget W03: b 90 with marks: names"),
    ("a typed figure put back", "lesson.md", "```widget W01 split-angle\n", "```\n      lane\n   ---+---\n```\n\n```widget W01 split-angle\n",
     {}, "opens a plain ``` fence"),
])
CONTROLS_FOR.setdefault("parallel-01-parallel-lines", []).extend([
    ("the names-only transversal printing q", "lesson.md", "marks: names\nq: 60\n", "marks: names\nq: 60\nshows: q | 60°\n",
     {}, "widget W01: marks: names prints no number"),
])
CONTROLS_FOR.setdefault("neg-01-negative-numbers", []).extend([
    ("the bare number line given a marker", "lesson.md", "hi: 5\nop: none\n", "hi: 5\nop: none\nstart: 0\n", {},
     "widget W01: op none draws no marker, so it takes no start"),
    ("a quote left on its widget's old ID", "lesson.md", '<disp v="W02" kind="widget" k="end">−3</disp>',
     '<disp v="W01" kind="widget" k="end">−3</disp>', {}, '<disp v="W01" kind="widget" k="end">: the widget has no shows: line for end'),
])
CONTROLS_FOR.setdefault("trig-02-right-triangles", []).extend([
    ("the names-only triangle printing its angle", "lesson.md", "marks: names\nangle: 50\nfrom: a\n",
     "marks: names\nangle: 50\nfrom: a\nshows: angle | 50°\n", {}, "widget W01: marks: names prints no number"),
])
CONTROLS_FOR.setdefault("trig-04-polar-and-rectangular", []).extend([
    ("the names-only point made to drag", "lesson.md", "marks: names\nx: 4\ny: 3\ntwin: none\ndrag: off\n",
     "marks: names\nx: 4\ny: 3\ntwin: none\ndrag: on\n", {}, "widget W01: marks: names is a still with no twin, so it takes drag: off"),
])
CONTROLS_FOR.setdefault("factor-01-factors-and-primes", []).extend([
    ("the factor tree's leaves missing a 2", "lesson.md", "shows: primes | 2 × 2 × 3 × 7\n", "shows: primes | 2 × 3 × 7\n", {},
     "widget W01: shows primes '2 × 3 × 7', but it shows '2 × 2 × 3 × 7'"),
    ("a factor tree of a prime", "lesson.md", "n: 84\nshows: primes | 2 × 2 × 3 × 7\n", "n: 89\nshows: primes | 89\n", {},
     "widget W01: n 89 is prime"),
])
# A second two-points that falls, to key negative numbers with +/− in both entries (the slope -2.0000, as L05)
POINTS_W01 = ("```widget G01 two-points\nx1: 3\ny1: 9\nx2: 5\ny2: 13\nshows: rise | 4\nshows: run | 2\n"
              "shows: slope | 2.0000\nshows: intercept | 3.0000\n```\n")
GREENS_FOR.setdefault("lin-01-slope-and-intercept", []).extend([
    ("a falling line, its negatives keyed in rpn and alg", "lesson.md", POINTS_W01,
     POINTS_W01 + "\n" + POINTS_W01.replace("G01", "G09").replace("x1: 3\ny1: 9\nx2: 5\ny2: 13", "x1: 0\ny1: 10\nx2: 5\ny2: 0")
     .replace("rise | 4", "rise | -10").replace("run | 2", "run | 5").replace("slope | 2.0000", "slope | -2.0000")
     .replace("intercept | 3.0000", "intercept | 10.0000")),
])


def run_check(core, lesson, env):
    e = dict(os.environ)
    e.update(env)
    here = os.path.dirname(os.path.abspath(__file__))
    r = subprocess.run([sys.executable, os.path.join(here, "check.py"), "--core", core, lesson],
                       capture_output=True, text=True, encoding="utf-8", env=e)
    return r.returncode, r.stdout + r.stderr


def not_applied(folder, planted, greens):
    """The planted faults and harmless changes that don't find their one place in the folder's files, without a core and in a moment. A lesson's text moves on, and a fault
    that no longer applies turns `make controls` red only when its folder's turn comes (the placement test, 2026-12-28: after 23 minutes)."""
    out = []
    for name, fn, old, new in [c[:4] for c in planted] + [g[:4] for g in greens]:
        texts = {}
        for efn, eold, enew in fn if isinstance(fn, list) else ([(fn, old, new)] if fn else []):
            if efn not in texts:
                with open(os.path.join(folder, efn), encoding="utf-8") as f:
                    texts[efn] = f.read()
            if texts[efn].count(eold) != 1:
                out.append(f"{folder}: '{name}' did not apply to {efn} ({texts[efn].count(eold)} matches)")
                break
            texts[efn] = texts[efn].replace(eold, enew)
    return out


def applies():
    """--applies: every folder in lessons/ and placement/ has controls, and every one of them applies; and this check can fail."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    bad, count = [], 0
    folders = [os.path.join(root, k, d) for k in ("lessons", "placement") for d in sorted(os.listdir(os.path.join(root, k))) if os.path.isdir(os.path.join(root, k, d))]
    for d in folders:
        name = os.path.basename(d)
        planted = CONTROLS if name == "rpn-01-the-stack" else CONTROLS_FOR.get(name)
        greens = GREENS if name == "rpn-01-the-stack" else GREENS_FOR.get(name, [])
        if not planted:
            bad.append(f"no controls are defined for {name}")
            continue
        count += len(planted) + len(greens)
        bad += not_applied(d, planted, greens)
    for b in bad:
        print(f"FAIL {b.replace(root + os.sep, '')}")
    gone = not_applied(folders[0], [("a line that isn't there", "lesson.md", "no lesson has this line\n", "", {}, "")], [])
    print(f"{'ok  ' if len(gone) == 1 else 'FAIL'} a fault whose line is gone is named")
    print(f"{count} planted faults and harmless changes in {len(folders)} folders: {len(bad)} don't apply")
    return 1 if bad or len(gone) != 1 else 0


def main():
    if sys.argv[1:] == ["--applies"]:
        return applies()
    ap = argparse.ArgumentParser()
    ap.add_argument("--core", required=True)
    ap.add_argument("lesson")
    a = ap.parse_args()
    lesson = a.lesson.rstrip("/")
    # The lists above are anchored on rpn-01's text; another lesson gets only its own, never a
    # silent borrow of rpn-01's (which would fail as "did not apply" and prove nothing).
    name = os.path.basename(lesson)
    controls = CONTROLS if name == "rpn-01-the-stack" else CONTROLS_FOR.get(name)
    greens = GREENS if name == "rpn-01-the-stack" else GREENS_FOR.get(name, [])
    if not controls:
        print(f"FAIL no controls are defined for {name}")
        return 1
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        clean = os.path.join(tmp, "clean")
        shutil.copytree(lesson, clean)
        rc, out = run_check(a.core, clean, {})
        if rc != 0:
            print("FAIL the clean lesson does not pass, so no control means anything:\n" + out)
            return 1
        print("ok   the clean lesson passes")
        for name, fn, old, new, env, want in controls:
            d = os.path.join(tmp, "c")
            shutil.rmtree(d, ignore_errors=True)
            shutil.copytree(lesson, d)
            edits = fn if isinstance(fn, list) else ([(fn, old, new)] if fn else [])
            applied = True
            for efn, eold, enew in edits:
                p = os.path.join(d, efn)
                s = open(p, encoding="utf-8").read()
                if s.count(eold) != 1:
                    print(f"FAIL {name}: the fault did not apply to {efn} ({s.count(eold)} matches)")
                    applied = False
                    break
                open(p, "w", encoding="utf-8").write(s.replace(eold, enew))
            if not applied:
                bad += 1
                continue
            rc, out = run_check(a.core, d, env)
            if rc == 0:
                print(f"FAIL {name}: check.py PASSED a lesson with this fault")
                bad += 1
            elif want not in out:
                print(f"FAIL {name}: check.py failed, but not for this fault:\n{out}")
                bad += 1
            else:
                line = next(l.strip() for l in out.splitlines() if want in l)
                print(f"ok   {name}\n       -> {line[:150]}")
        greens_bad = 0
        for g in greens:
            name, fn, old, new = g[:4]
            genv = g[4] if len(g) > 4 else {}   # (a green may run with an env, as a control does)
            d = os.path.join(tmp, "g")
            shutil.rmtree(d, ignore_errors=True)
            shutil.copytree(lesson, d)
            edits = fn if isinstance(fn, list) else [(fn, old, new)]
            applied = True
            for efn, eold, enew in edits:
                p = os.path.join(d, efn)
                s = open(p, encoding="utf-8").read()
                if s.count(eold) != 1:
                    print(f"FAIL {name}: the change did not apply to {efn} ({s.count(eold)} matches)")
                    applied = False
                    break
                open(p, "w", encoding="utf-8").write(s.replace(eold, enew))
            if not applied:
                greens_bad += 1
                continue
            rc, out = run_check(a.core, d, genv)
            if rc != 0:
                print(f"FAIL {name}: check.py failed a harmless change:\n{out}")
                greens_bad += 1
            else:
                print(f"ok   {name} (still passes)")
    print(f"{len(controls) - bad}/{len(controls)} controls red as planted; "
          f"{len(greens) - greens_bad}/{len(greens)} harmless changes still green")
    bad += greens_bad
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
