#!/usr/bin/env python3
"""check.py: every lesson's examples, run on the pinned core. The rules are docs/lesson-format.md.

    tools/check.py --core build/core-PIN lessons/*/

A lesson offers modes (front matter `modes:`, default all three: 33s 35s STU; decision 56), and is
checked in each of them on its own view: the keys blocks for that mode (a shared block, or the
variant that names the mode), the <mode m="..."> spans and <disp m="..."> quotes for that mode, and
the vectors for that mode (a vector applies to every mode, or to those named after an @ in its ID;
its first token, MODE33, is set to the mode's own). For each lesson and each offered mode:
  1. the vectors run on the firmware's vector runner, from a fresh core and from a used one (DIRTY:
     the stack full, LAST x set, RAD), and must pass.
  2. fmt-vectors.txt runs on the firmware's display runner (once: the formatter is every mode's).
  3. The ```keys setup``` block is the front matter's setup, with {mode} for the MODE soft key. Every
     other block in the view, after that setup with the mode filled in, is pressed on the device's
     key layer (keyrun) and must issue the same ops as its vector, leave the same core state, and
     leave the device at rest. Every vector of the mode is shown by a block of the view.
  4. Every <disp v="ID">text</disp> of the view sits after block ID and before the next block, is the
     text the device's screen shows after those keys in that mode, and (for a value) is the text of
     display vector D-ID@mode if there is one, else D-ID, of vector ID's exact X result.
  5. No em-dash anywhere in lesson.md, as a character or an entity.
  6. A student working through, in that mode: the setup once, then every block of the view in order
     on one device with nothing reset (student_sequence); every exact X, Y, Z, T and every quoted
     display must hold for that student too.
A lesson may also offer entries (front matter `entries:`, the default first: rpn, alg; decision 63).
Entry is a second axis built like modes: the setup presses {entry} right after {mode}, a keys block
may be a variant for `entry=alg`, a span is <entry e="alg">, a quote <disp ... e="alg">, a vector
ID@alg, and every step above runs once for each (mode, entry). A lesson with no `entries:` is RPN
and its setup has no {entry}. Algebraic entry is STU mode's alone (firmware 029 rule 2), so a lesson
offering alg offers STU mode only.
A file with no vectors, or a vector with no expectation, fails: a check that checks nothing is
not a pass.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from decimal import Decimal, InvalidOperation

sys.stdout.reconfigure(encoding="utf-8")

# The modes a lesson can offer, by the MODE menu's labels, and the vector token that sets each.
MODES = {"33s": "MODE33", "35s": "MODE35", "STU": "STU"}
ALL_MODES = ["33s", "35s", "STU"]
# The entries a lesson can offer, by name, and the MODE menu's soft key (and vector token) for each.
ENTRIES = {"rpn": "RPN", "alg": "ALG"}
ALL_ENTRIES = ["rpn", "alg"]
SETTING = re.compile(r"^(FIX|SCI|ENG)(\d+)$|^ALL$")
DISP = re.compile(r'<disp v="([^"]+)"(?: kind="(view|prompt|message|entry|status|eqn|drawn|program|row|line|y|readout|xmin|xmax|ymin|ymax|note)")?>(.*?)</disp>', re.S)
# A <disp> as written, attributes in any order (v, kind, m); mode_view rewrites it to DISP's form.
DISP_ANY = re.compile(r'<disp((?:\s+[a-z]+="[^"]*")*)\s*>(.*?)</disp>', re.S)
# A widget's quote, in the form mode_view writes it: kept in the view for the page, checked by tools/widgets.py.
WIDGET_DISP = re.compile(r'<disp v="[^"]*" kind="widget" k="[^"]*">.*?</disp>', re.S)
# A widget block, fence to fence: its shows: lines are readouts widget_keyrun keys on the calculator (T249 batch 1).
WIDGET_FENCE_BLOCK = re.compile(r"^[ \t]*```widget[ \t][^\n]*\n.*?^[ \t]*```[ \t]*$", re.M | re.S)
ATTR = re.compile(r'([a-z]+)="([^"]*)"')
MODE_SPAN = re.compile(r'<mode m="([^"]*)">(.*?)</mode>', re.S)
ENTRY_SPAN = re.compile(r'<entry e="([^"]*)">(.*?)</entry>', re.S)
# ```item ID```: a quiz or checkpoint item (docs/lesson-format.md, Items). Its fields, one a line:
# prompt, topics, answer (type or work), calculator (yes or no), keys (the working, needed for work),
# places (in a placement file: the unit it shows a learner is ready for), working (none: a typed answer
# that is counted or recalled, not computed), and any number of slip lines, "slip: VID | name | hint".
ITEM_BLOCK = re.compile(r"^[ \t]*```item[ \t]+(\S+)[ \t]*\n(.*?)^[ \t]*```[ \t]*$", re.M | re.S)
ITEM_FIELDS = ("prompt", "topics", "answer", "calculator", "keys", "places", "working", "slip", "twin", "operands", "was")
# A typed answer that is computed is made by the core too, as vector <ID>W beside the typed one (abacus #6439).
# The lessons and placement files whose typed items predate that rule; the sweep (decision 76) takes each off
# as its unit's batch gives every computed item its working. A listed file whose items all have it is refused,
# so the list cannot outlive its need.
WORKING_PENDING = set()             # empty since the sweep reached the placement file (decision 76)


def parse_items(view):
    """(id, start, fields, slips, problems) for each item block of a view."""
    out = []
    for m in ITEM_BLOCK.finditer(view):
        fields, slips, problems = {}, [], []
        for raw in m.group(2).splitlines():
            line = raw.strip()
            if not line:
                continue
            k, sep, v = line.partition(":")
            k, v = k.strip(), v.strip()
            if not sep or k not in ITEM_FIELDS:
                problems.append(f"item {m.group(1)}: a line not one of {', '.join(ITEM_FIELDS)}: '{line}'")
            elif k == "slip":
                parts = [p.strip() for p in v.split("|")]
                if len(parts) != 3 or not all(parts):
                    problems.append(f"item {m.group(1)}: a slip is 'slip: VID | name | hint': '{line}'")
                else:
                    slips.append(tuple(parts))
            elif k in fields:
                problems.append(f"item {m.group(1)}: {k} given twice")
            else:
                fields[k] = v
        for k in ("prompt", "topics", "answer", "calculator"):
            if not fields.get(k):
                problems.append(f"item {m.group(1)}: no {k}:")
        if fields.get("answer") not in (None, "type", "work"):
            problems.append(f"item {m.group(1)}: answer: is type or work")
        if fields.get("calculator") not in (None, "yes", "no"):
            problems.append(f"item {m.group(1)}: calculator: is yes or no")
        if fields.get("answer") == "work" and not fields.get("keys"):
            problems.append(f"item {m.group(1)}: answer: work needs the working, as keys:")
        if fields.get("working") not in (None, "none"):
            problems.append(f"item {m.group(1)}: working: is none (a count or a concept), or left out")
        elif fields.get("working") == "none" and fields.get("answer") != "type":
            problems.append(f"item {m.group(1)}: working: none is for a typed answer; a worked item's keys are its working")
        if "was" in fields and not re.fullmatch(r"[A-Z][A-Z0-9]*( [A-Z][A-Z0-9]*)*", fields["was"]):
            problems.append(f"item {m.group(1)}: was: is the IDs this question replaces, a space between: '{fields['was']}'")
        if "operands" in fields and declared_operands(fields["operands"]) is None:
            problems.append(f"item {m.group(1)}: operands: is a list of numbers with commas between: "
                            f"'{fields['operands']}'")
        out.append((m.group(1), m.start(), fields, slips, problems))
    return out


def key_words(core):
    """The key tokens made of letters only that the core's vectors runner names (its tables' quoted names)."""
    with open(f"{core}/tests/vectors.c", encoding="utf-8") as f:
        return set(re.findall(r'"([A-Za-z]+)"', f.read()))


def before_the_core(vectors, items, words, pending):
    """What a run on the core would only say after minutes, and what a file's first unknown token hides behind it (geometry's
    vectors, 2026-12-28: 25 lessons red at their first run): a key token of letters that the runner doesn't know, and a
    computed typed answer with no working in any entry."""
    out = []
    for vid, (_, _, keys, *_), *_ in vectors:
        for tok in dict.fromkeys(keys.split()):
            if tok.isalpha() and tok not in words:
                out.append(f"{vid}: '{tok}' is no key token of the core's vectors runner")
    ids = {v[0].split("@")[0] for v in vectors}
    for iid, _, fields, _, _ in items:
        if fields.get("answer") == "type" and fields.get("working") != "none" and iid + "W" not in ids and not pending:
            out.append(f"item {iid}: a computed answer needs its working, vector {iid}W, made by the core "
                       f"(or working: none, for a count or a concept)")
    return out


def answer_of(parts, result):
    """A vector's answer, as an item judges it: ("exact", value) from its last result= expectation, or
    ("within", center, tol) from result#c,t; None when it has neither."""
    exps = parts[3].split()
    within = [e for e in exps if re.match(rf"^{result}#[^,]+,\S+$", e)]
    exact = [e for e in exps if e.startswith(f"{result}=")]
    try:
        if exact:
            return ("exact", Decimal(exact[-1].split("=", 1)[1]))
        if within:
            c, t = within[-1][2:].split(",", 1)
            return ("within", Decimal(c), Decimal(t))
    except InvalidOperation:
        return None
    return None
# A graph's texts as screen.c draws them (unit 033b; keyrun's GRAPH line): the trace readout, the window labels
# and the plotted form's note.
GRAPH_KINDS = ("readout", "xmin", "xmax", "ymin", "ymax", "note")
FRAC_SETTINGS = {"/C", "SF:7", "CF:7", "SF:8", "CF:8", "SF:9", "CF:9"}  # change the fraction display
# ```keys ID``` or ```keys ID after=PREV```: a continuation holds only the keys pressed after block
# PREV, which must be the block just before it (in the mode's view); its full keys are PREV's full
# keys and then its own. KEYS_BLOCK reads the view; KEYS_ANY reads the lesson as written, with
# mode= variants.
KEYS_BLOCK = re.compile(r"^[ \t]*```keys[ \t]+([^\s=]+)(?:[ \t]+after=(\S+))?[ \t]*\n(.*?)^[ \t]*```[ \t]*$", re.M | re.S)
KEYS_ANY = re.compile(r"^([ \t]*)```keys[ \t]+([^\s=]+)((?:[ \t]+[a-z]+=\S+)*)[ \t]*\n(.*?)^[ \t]*```[ \t]*$", re.M | re.S)
KEYS_FENCE = re.compile(r"^```keys[ \t]+[^\s=]+(?:[ \t]+(?:after|mode|entry|twin|fade)=\S+)*[ \t]*$")
SHOWS = re.compile(r"\b(shows?|showed|showing|shown|displays?|displayed|screen|reads|appears?)\b", re.I)
FENCE = re.compile(r"^[ \t]*(```|~~~)(.*)$", re.M)
# A used calculator: every variable A-Z holds 7, RAD, the stack full, lift enabled, LAST x 6.
DIRTY = " ".join(["RAD"] + [f"7 STO:{v}" for v in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"] + "9 ENTER 8 ENTER 7 ENTER 6 SQRT".split())
# What a lesson's setup presses after the display setting, and the vector token for it.
SETUP_EXTRA = {"BLUE →FRAC": "FDISP", "BLUE ∡MODE DEG": "DEG"}
DEVICE_WIDTH = "w=21"                           # the X line's width on the device (screen.c FMT_WIDTH)
MAX_EXPECT = 64                                # the runner keeps no more than this per vector
EM_DASH = ("—", "&mdash;", "&#8212;", "&#x2014;", "&#X2014;")
# The page's judge on the command line (tools/judge_test.c, built by `make tools`), for a lesson with no device;
# JUDGE_TEST names another build of it.
JUDGE_BIN = os.environ.get("JUDGE_TEST") or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                                         "build", "judge_test")


def front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, text[m.end():]


def read_vectors(path, nfields):
    """(id, fields, line) for each vector line; comments and blanks skipped."""
    out = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            s = line.rstrip("\n")
            if not s.strip() or s.lstrip().startswith("#"):
                continue
            parts = [p.strip() for p in s.split("|")]
            # A key vector's expectations are the rest of the line, as the firmware's runner reads them: a drawn
            # text may hold | (082: %XDRAWN=|Y_SIN(Z)|). Only there: a | in a description or a display vector
            # still miscounts the fields.
            if nfields == 4 and len(parts) > 4 and parts[2].startswith("MODE33"):
                parts = parts[:3] + ["|".join(s.split("|")[3:]).strip()]
            if len(parts) != nfields:
                raise ValueError(f"{path}:{n}: {len(parts)} fields, expected {nfields}")
            out.append((parts[0], parts, s))
    return out


# Voices (decision 71; docs/proposals/voices.md): a lesson may offer a story reading and a plain one of the same
# skeleton, `voices: story plain` in its front matter (the default first). Text inside <voice v="story">…</voice>
# or <voice v="plain">…</voice> belongs to that voice; everything outside is shared. A span holds prose only, so
# every voice has the same keys blocks, quotes, items and sections; check_voices proves it on the readings.
VOICES = ("story", "plain")
VOICE_SPAN = re.compile(r'<voice v="([^"]*)">(.*?)</voice>', re.S)
VOICE_HOLDS_NOT = (("```keys", "a keys block"), ("```item", "an item"), ("```why", "a why block"), ("<disp", "a <disp> quote"),
                   ("<mode", "a <mode> span"), ("<entry", "an <entry> span"), ("<voice", "a <voice> span"))
SKELETON = re.compile(r"^[ \t]*```(?:keys|item|why)\b.*?^[ \t]*```[ \t]*$|<disp\b[^>]*>.*?</disp>|^## [^\n]*$", re.M | re.S)
# ```why```: a "Why?" prompt under a worked example (decision 76, step 4): `ask:` the question, `because:` the reason
# the page reveals on request. The words are the non-author read's; the numbers are checked: every number in a why
# block is one its example shows (its keys, its prose, its quoted displays), so a reason cannot cite a number the
# core did not make.
WHY_BLOCK = re.compile(r"^[ \t]*```why[ \t]*\n(.*?)^[ \t]*```[ \t]*$", re.M | re.S)

# Maths (docs/proposals/maths-markup.md; TeX with primer #6738, everything typeset by Michael #6967): an inline span
# is $...$ on one line with TeX inside, a ```math fence holds one display equation, and a $ that is not maths is
# written \$. The page renders the TeX with KaTeX. check.py reads each span back to the plain text the lessons wrote
# before the markup (maths_text, over a closed list of commands), and every other check reads that text, so the
# markup changes nothing a check sees.
MATHS_FENCE = re.compile(r"^[ \t]*```math(?P<info>[^\n]*)\n(?P<tex>.*?)^[ \t]*```[ \t]*$", re.M | re.S)
MATHS_TAG = re.compile(r"</?(?:voice|mode|entry|disp|eq)\b[^>]*>")
# Numbered equations (T305, Michael's A224; docs/proposals/equations.md): a ```math fence may take an id and a name
# on its opening line, ```math derivative-from-average name="the speed at time a". The id is the author's, unique
# across every lesson, and never changes; the number shown is worked out, the equation's place among its lesson's
# numbered ones. <eq ref="id"> in prose refers to one; the page draws its number as a link. A fence may hold working
# set out step under step, one row a line inside \begin{aligned} ... \end{aligned}. Besides a matrix (T375), that
# is the only place & and \\ go.
EQ_ID = r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*"
MATHS_INFO = re.compile(rf'(?:[ \t]+(?P<id>{EQ_ID}))?(?:[ \t]+name="(?P<name>[^"]+)")?[ \t]*')
EQ_REF = re.compile(rf'<eq ref="({EQ_ID})">')
EQ_TAG = re.compile(r"</?eq\b[^>]*>")
MATHS_KEEP, MATHS_END = "", ""      # around a span's reading, so seen() strips no tag or id inside it
SUP_CHARS = "0123456789-+()nxytrkabcdeimhT"        # the letters the lessons write raised: eˣ, (eʳ)ᵗ, 1.04ᵀ (abacus #7274)
SUP_FORMS = "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺⁽⁾ⁿˣʸᵗʳᵏᵃᵇᶜᵈᵉⁱᵐʰᵀ"
SUP = str.maketrans(SUP_CHARS, SUP_FORMS)
# The closed list is data/maths-list.json (T305 step 3, docs/proposals/2026-12-13-maths-list.md), the one file this and
# primer's page both read, so a student's own entry on the sheet is held to the same list as the lessons. Its history:
# \% and \angle abacus #7218; \dots a sum's ellipsis; \dfrac{1}{2} reads as ½ (KaTeX refuses ½ itself; \dfrac as the
# page sets every fraction, primer #7286: \tfrac would be text-size, which abacus ruled too small); \operatorname's
# upright names abacus #7227; \sin and the rest KaTeX's own names (abacus #7263), and unlike other letter commands the
# space after one is kept: "sin x". The file also holds the characters a text may use, its bounds, and the reasons'
# codes. A refusal carries its code, which data/maths-cases.json and primer's gate compare; check.py prints its own
# fuller message.
MATHS_LIST_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "maths-list.json")
MATHS_READERS = {r"\frac": 2, r"\dfrac": 2, r"\sqrt": 1, r"\text": 1, r"\operatorname": 1}   # maths_text reads these
MATHS_DISPLAY_ONLY = {"environment": "aligned", "row": "\\\\", "align": "&"}
# A matrix (T375, abacus #24618): \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}, read as [[1, 2], [3, 4]]; 4 by 4 at
# most, the calculator's limit. It stands in a span, a one-line display or a student's entry, and never inside a group,
# another matrix or aligned rows. ^ may follow it.
MATHS_MATRIX = {"environment": "bmatrix", "row": "\\\\", "cell": "&", "rows": 4, "cols": 4}
MATHS_CODES = ("off-list", "char", "bare-percent", "bare-brace", "args", "sqrt-index", "vulgar", "operator", "text",
               "display-only", "aligned-shape", "matrix-shape", "fence-info", "length", "depth")
MATHS_KEY_NAMES = ("SIN", "COS", "TAN", "LOG", "LN", "ABS", "ASIN", "ACOS", "ATAN", "DET")   # keys: never in a span


def load_maths_list(path=MATHS_LIST_PATH):
    """Read the closed list into MATHS_COMMANDS (the symbols), MATHS_FUNCTIONS, MATHS_OPERATORS, MATHS_VULGAR,
    MATHS_TEXT, MATHS_CHARS and the bounds. A file whose group commands, display rules or reasons differ from what
    maths_text has readers and codes for is refused: the list may not name a command check.py cannot read."""
    global MATHS_COMMANDS, MATHS_FUNCTIONS, MATHS_OPERATORS, MATHS_VULGAR, MATHS_TEXT, MATHS_CHARS, MATHS_BYTES, \
        MATHS_DEPTH, MATHS_REASONS
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    for key, want in (("groups", MATHS_READERS), ("display_only", MATHS_DISPLAY_ONLY), ("matrix", MATHS_MATRIX)):
        if data.get(key) != want:
            raise SystemExit(f"{path}: its {key} {data.get(key)} are not the ones check.py reads ({want})")
    if sorted(data.get("reasons", {})) != sorted(MATHS_CODES):
        raise SystemExit(f"{path}: its reasons' codes {sorted(data.get('reasons', {}))} are not check.py's "
                         f"{sorted(MATHS_CODES)}")
    MATHS_COMMANDS = dict(data["symbols"])
    MATHS_FUNCTIONS = tuple(data["functions"])
    MATHS_OPERATORS = tuple(data["operators"])
    MATHS_VULGAR = {tuple(k.split("/")): v for k, v in data["vulgar"].items()}
    MATHS_TEXT = re.compile(data["text"])
    MATHS_CHARS = frozenset(data["chars"])
    MATHS_BYTES, MATHS_DEPTH = data["bounds"]["bytes"], data["bounds"]["depth"]
    MATHS_REASONS = dict(data["reasons"])


load_maths_list()


class MathsRefused(ValueError):
    """TeX the closed list refuses: the message is check.py's, the code is data/maths-list.json's reasons key."""

    def __init__(self, message, code):
        super().__init__(message)
        self.code = code


def maths_bounds(tex):
    """Refuse TeX longer than the list's bytes or with braces nested deeper than its depth, before it is read."""
    size = len(tex.encode("utf-8"))
    if size > MATHS_BYTES:
        raise MathsRefused(f"{size} bytes, past the list's {MATHS_BYTES}", "length")
    depth = deepest = 0
    for c in tex:
        depth += {"{": 1, "}": -1}.get(c, 0)
        deepest = max(deepest, depth)
    if deepest > MATHS_DEPTH:
        raise MathsRefused(f"braces nested {deepest} deep, past the list's {MATHS_DEPTH}", "depth")


def maths_group(tex, i):
    """(the text of the {...} group or the single character at i, the index after it)."""
    if i >= len(tex):
        raise MathsRefused("a command is missing its argument", "args")
    if tex[i] == "{":
        depth, j = 1, i + 1
        while depth:
            if j >= len(tex):
                raise MathsRefused("an unclosed {", "bare-brace")
            depth += {"{": 1, "}": -1}.get(tex[j], 0)
            j += 1
        return tex[i + 1:j - 1], j
    if tex[i] in "}\\":
        raise MathsRefused("a command is missing its argument", "args")
    return tex[i], i + 1


def maths_wrap(s):
    return s if re.fullmatch(r"[\w.]+", s) else f"({s})"


def maths_matrix(tex, i):
    """(the matrix's reading, the index after its \\end{bmatrix}), for the cells that start at i, after
    \\begin{bmatrix}. The text is read a token at a time: a {...} group is taken whole, so a & or a \\\\ inside one is
    the cell's own fault, and a \\\\ after the last row starts an empty row, which is refused (TeX would drop it)."""
    def shape(why):
        return MathsRefused(f"a matrix {why}", "matrix-shape")
    rows, cell = [[]], []

    def close():
        if "," in "".join(cell):
            raise shape("cell takes no comma, {,} or plain: [[1, 2]] is the reading of 1 & 2 (abacus #24628)")
        text = maths_text("".join(cell).strip(), top=False)
        if not text.strip():
            raise shape("has an empty cell, or a \\\\ or a & with nothing after it")
        rows[-1].append(text.strip())
        cell.clear()
    while i < len(tex):
        c = tex[i]
        if c == "{":
            body, j = maths_group(tex, i)
            cell.append(tex[i:j])
            i = j
        elif c == "&":
            close()
            i += 1
        elif c == "\\":
            m = re.match(r"\\([A-Za-z]+|.)", tex[i:], re.S)
            name = m.group(0) if m else c
            if name == r"\end":
                if not tex.startswith(r"\end{bmatrix}", i):
                    raise shape("ends with \\end{bmatrix}")
                close()
                wide = {len(r) for r in rows}
                if len(wide) != 1:
                    raise shape(f"has rows of different lengths: {[len(r) for r in rows]}")
                if len(rows) > MATHS_MATRIX["rows"] or wide.pop() > MATHS_MATRIX["cols"]:
                    raise shape(f"is at most {MATHS_MATRIX['rows']} by {MATHS_MATRIX['cols']}")
                return "[" + ", ".join("[" + ", ".join(r) + "]" for r in rows) + "]", i + len(r"\end{bmatrix}")
            if name == r"\begin" and tex.startswith(r"\begin{bmatrix}", i):
                raise shape("never goes inside another")
            if name == "\\\\":
                close()
                rows.append([])
            else:
                cell.append(name)
            i += len(name)
        else:
            cell.append(c)
            i += 1
    raise shape("has no \\end{bmatrix}")


def maths_text(tex, top=True):
    """A maths span's TeX read as the plain text the lessons write: ^2 as ², ^{r × t} as ^(r × t), ^{2.5} as ^2.5,
    \\frac{1}{4} as 1/4, \\frac{1 + 3}{4 + 8} as (1 + 3)/(4 + 8), \\sqrt{x} as √x, ' as ′, \\operatorname{LCM} as LCM
    (MATHS_OPERATORS only), and MATHS_COMMANDS as their symbols. A character on the list (MATHS_CHARS) is taken as
    written. A matrix reads as [[1, 2], [3, 4]], at the top of a text only: top is False inside a group or a cell.
    A command off the list, a character off it, a bare brace or a missing argument is refused
    (MathsRefused, with its code). A command is read as a tokenizer reads it: \\ and then either letters, the whole
    run of them one name (\\hrefx is not \\href), or one other character."""
    out, i = [], 0
    while i < len(tex):
        c = tex[i]
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+|.)", tex[i:], re.S)
            if not m:
                raise MathsRefused("a \\ at the end, with no command after it", "off-list")
            name = "\\" + m.group(1)
            i += len(m.group(0))
            if m.group(1) in MATHS_FUNCTIONS:
                out.append(m.group(1))              # sin, cos ...: the space after is kept, as the lessons write it
                continue
            if name == r"\dots" and name in MATHS_COMMANDS:
                out.append(MATHS_COMMANDS[name])    # and after the ellipsis: "… + 44"
                continue
            if m.group(1).isalpha() and i < len(tex) and tex[i] == " ":
                i += 1                              # TeX drops one space after a letter command
            if name == r"\frac":
                a, i = maths_group(tex, i)
                b, i = maths_group(tex, i)
                out.append(f"{maths_wrap(maths_text(a, False))}/{maths_wrap(maths_text(b, False))}")
            elif name == r"\sqrt":
                if tex[i:i + 1] == "[":
                    raise MathsRefused(r"\sqrt[n] is not on the list", "sqrt-index")
                a, i = maths_group(tex, i)
                out.append("√" + maths_wrap(maths_text(a, False)))
            elif name == r"\dfrac":
                a, i = maths_group(tex, i)
                b, i = maths_group(tex, i)
                if (a, b) not in MATHS_VULGAR:
                    raise MathsRefused(f"\\dfrac{{{a}}}{{{b}}} is not on the list: \\dfrac writes ½ ¼ ¾ only; a fraction is \\frac", "vulgar")
                out.append(MATHS_VULGAR[(a, b)])
            elif name == r"\text":
                a, i = maths_group(tex, i)          # words in a formula, sin A = \text{opposite} (abacus #7274)
                if not MATHS_TEXT.fullmatch(a):
                    raise MathsRefused(f"\\text{{{a}}} holds words only: letters and single spaces, no digit",
                                       "text")
                out.append(a)
            elif name == r"\operatorname":
                a, i = maths_group(tex, i)
                if a not in MATHS_OPERATORS:
                    raise MathsRefused(f"\\operatorname{{{a}}} is not on the list ({', '.join(MATHS_OPERATORS)})", "operator")
                out.append(a)
            elif name in MATHS_COMMANDS:
                out.append(MATHS_COMMANDS[name])
            elif name == "\\\\":
                raise MathsRefused(r"\\ (a new row) goes only between the rows of a ```math fence's \begin{aligned} "
                                   r"or of a matrix", "display-only")
            elif name in (r"\begin", r"\end"):
                a, i = maths_group(tex, i) if tex[i:i + 1] == "{" else (None, i)
                if a is None:
                    raise MathsRefused(f"{name} is missing its {{...}}", "args")
                if a == MATHS_DISPLAY_ONLY["environment"]:
                    raise MathsRefused(f"{name}: \\begin{{aligned}} and \\end{{aligned}} are a ```math fence's first and "
                                       f"last lines, and go nowhere else", "display-only")
                if a != MATHS_MATRIX["environment"]:
                    raise MathsRefused(f"{name}{{{a}}} is not on the list; a matrix is \\begin{{bmatrix}}", "off-list")
                if name == r"\end":
                    raise MathsRefused(r"a matrix's \end{bmatrix} with no \begin{bmatrix}", "matrix-shape")
                if not top:
                    raise MathsRefused("a matrix never goes inside a fraction, a root, a power or another matrix",
                                       "matrix-shape")
                a, i = maths_matrix(tex, i)
                out.append(a)
            else:
                raise MathsRefused(f"{name} is not on the list", "off-list")
        elif c == "^":
            a, i = maths_group(tex, i + 1)
            body = maths_text(a, False)
            plain = body.replace("−", "-")
            if plain and all(ch in SUP_CHARS for ch in plain):
                out.append(plain.translate(SUP))
            elif re.fullmatch(r"[\d.]+", body):
                out.append("^" + body)              # no superscript for the point: the lessons write 0.5^2.5
            else:
                out.append(f"^({body})")            # nor for letters: the lessons write e^(r × t)
        elif tex.startswith("''", i):
            out.append("″")
            i += 2
        elif c == "'":
            out.append("′")
            i += 1
        elif tex.startswith("{,}", i):
            out.append(",")                         # a thousands comma, 10{,}000: no space after it
            i += 3
        elif c in "{}":
            raise MathsRefused("a bare brace", "bare-brace")
        elif c == "%":
            raise MathsRefused(r"a bare % (TeX takes it as a comment and drops the rest of the span): write \%", "bare-percent")
        elif c == "&":
            raise MathsRefused(r"a & (it lines up the rows of a ```math fence's \begin{aligned}, or parts a matrix's cells, and "
                               r"goes nowhere else)", "display-only")
        elif c not in MATHS_CHARS:
            raise MathsRefused(f"the character {c} (U+{ord(c):04X}) is not on the list", "char")
        else:
            out.append(c)
            i += 1
    return "".join(out)


def maths_scan(text):
    """(the inline maths spans of a text, each (start, end, tex) with start at its opening $ and end after its
    closing $; the problems with its $ marks). A span opens at a $ and closes at the next $ on the same line; it is
    not empty and neither starts nor ends with a space. \\$ is a dollar, not a mark."""
    spans, out, at = [], [], 0
    for line in text.splitlines(keepends=True):
        marks = [m.start() for m in re.finditer(r"(?<!\\)\$", line)]
        if len(marks) % 2:
            out.append(f"a $ with no closing $ on its line: '{line.strip()[:80]}'")
            marks = marks[:-1]
        for a, b in zip(marks[::2], marks[1::2]):
            tex = line[a + 1:b]
            if not tex:
                out.append(f"an empty maths span ($$) in '{line.strip()[:80]}': display maths is a ```math fence")
            elif tex != tex.strip():
                out.append(f"a maths span that starts or ends with a space: '${tex}$'")
            else:
                spans.append((at + a, at + b + 1, tex))
        at += len(line)
    return spans, out


def maths_spans(text):
    """The inline maths spans of a text, each (start, end, tex): the page's `maths` question (primer)."""
    return maths_scan(text)[0]


def fence_info(info):
    """A ```math fence's opening line after `math`, as (id, name), both None for an unnumbered display (T305). A
    numbered equation has both; an id is lower-case letters and digits in words joined by hyphens."""
    m = MATHS_INFO.fullmatch(info)
    if not m:
        raise MathsRefused(f"the opening line '```math{info}': it takes an id (lower-case words joined by hyphens) "
                           f"and name=\"...\", or nothing", "fence-info")
    eid, name = m.group("id"), m.group("name")
    if eid and not name:
        raise MathsRefused(f"the numbered equation {eid} has no name=\"...\"; a numbered equation is named", "fence-info")
    if name and not eid:
        raise MathsRefused(f"name=\"{name}\" with no id: an unnumbered display has no name", "fence-info")
    return eid, name


def fence_rows(tex):
    """A ```math fence's TeX as its rows and whether they are aligned (T305): one equation on one line, or
    \\begin{aligned} on the first line, \\end{aligned} on the last, and one row a line between, each but the last
    ending in \\\\. The rows are returned without the \\\\."""
    if "$" in tex:
        raise MathsRefused("a ```math fence holds TeX with no $", "char")
    lines = [l.strip() for l in tex.splitlines() if l.strip()]
    if not lines:
        raise MathsRefused("an empty ```math fence", "aligned-shape")
    if lines[0] != r"\begin{aligned}":
        if len(lines) != 1:
            raise MathsRefused(f"a ```math fence holds one equation on one line, or one row a line inside "
                               f"\\begin{{aligned}} ... \\end{{aligned}}: {lines}", "aligned-shape")
        return lines, False
    if len(lines) < 3 or lines[-1] != r"\end{aligned}":
        raise MathsRefused(r"a \begin{aligned} needs its rows and then \end{aligned} on the fence's last line", "aligned-shape")
    rows = []
    for k, row in enumerate(lines[1:-1]):
        last = k == len(lines) - 3
        if r"\begin" in row or r"\end" in row:
            raise MathsRefused(f"an aligned display inside another, or a matrix in one (give each step its own display): "
                               f"'{row}'", "aligned-shape")
        if row.endswith("\\\\") == last:
            raise MathsRefused(f"each row but the last ends with \\\\, and the last has none: '{row}'", "aligned-shape")
        body = row if last else row[:-2].rstrip()
        if "\\\\" in body:
            raise MathsRefused(f"one row a line: a \\\\ inside the row '{row}'", "aligned-shape")
        rows.append(body)
    return rows, True


def fence_reading(tex):
    """Each row of a ```math fence read as plain text (maths_text; an aligned row's & marks where the rows line up,
    and reads as nothing). The whole fence is held to the list's bounds first."""
    maths_bounds(tex)
    rows, aligned = fence_rows(tex)
    return [maths_text(r.replace("&", "") if aligned else r) for r in rows]


def maths_entry(tex):
    """A student's own equation, as primer's sheet takes it (T305 step 3): a display, read as a ```math fence's body
    with no opening line, so the same list, bounds and aligned rows apply. Its rows' readings, or MathsRefused with
    the code data/maths-cases.json names."""
    return fence_reading(tex)


def maths_span_text(tex):
    """An inline span's reading, held to the list's bounds first."""
    maths_bounds(tex)
    return maths_text(tex)


def lesson_equations(body):
    """A lesson's numbered equations in order, as (id, number, name, tex): the number is its place among them."""
    out = []
    for m in MATHS_FENCE.finditer(body):
        try:
            eid, name = fence_info(m.group("info"))
        except MathsRefused:
            continue
        if eid:
            out.append((eid, len(out) + 1, name, m.group("tex").strip("\n")))
    return out


def tree_equations(mine=None, body=None):
    """{lesson folder: its numbered equations} over lessons/, with body read in place of the folder mine's lesson
    (a control's planted copy is what is checked)."""
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons")
    out = {}
    for d in sorted(os.listdir(root)):
        path = os.path.join(root, d, "lesson.md")
        if d == mine:
            out[d] = lesson_equations(body)
        elif os.path.exists(path):
            out[d] = lesson_equations(front_matter(open(path, encoding="utf-8").read())[1])
    if mine and mine not in out:
        out[mine] = lesson_equations(body)
    return out


def check_equations(body, meta, lesson_dir):
    """Problems with a lesson's numbered equations and its references to them (T305): an id used twice, here or in
    any lesson; an <eq> not in the form <eq ref="id">; a ref to no numbered equation in the lessons; and a ref where
    only prose, an item's prompt: or a why's because: may hold one."""
    out = []
    mine = hand_key(meta, lesson_dir)               # the lesson's folder in lessons/, found by its id
    tree = tree_equations(mine, body)
    here = tree[mine]
    where = {}
    for d, eqs in tree.items():
        for eid, *_ in eqs:
            where.setdefault(eid, []).append(d)
    for eid, *_ in here:
        others = [d for d in where.get(eid, []) if d != mine]
        if [e for e, *_ in here].count(eid) > 1:
            out.append(f"the equation id {eid} is used twice in the lesson; an id is unique across all the lessons")
        elif others:
            out.append(f"the equation id {eid} is used in {', '.join(others)} too; an id is unique across all the lessons")
    places = [(m.start(), m.end(), what) for pattern, what in
              ((re.compile(r"^#+ [^\n]*$", re.M), "a heading"), (KEYS_ANY, "a keys block"), (DISP_ANY, "a <disp> quote"),
               (MATHS_FENCE, "a ```math fence"), (WIDGET_FENCE_BLOCK, "a widget block"))
              for m in pattern.finditer(body)]
    for block, keep in ((ITEM_BLOCK, "prompt"), (WHY_BLOCK, "because")):
        for m in block.finditer(body):
            at = m.start(m.lastindex)
            for line in m.group(m.lastindex).splitlines(keepends=True):
                if line.split(":", 1)[0].strip() != keep:
                    places.append((at, at + len(line), f"an {'item' if keep == 'prompt' else 'why block'}'s field "
                                                       f"other than {keep}:"))
                at += len(line)
    for m in EQ_TAG.finditer(body):
        ref = EQ_REF.fullmatch(m.group(0))
        if not ref:
            out.append(f"'{m.group(0)}': a reference is <eq ref=\"id\">, with no closing tag")
            continue
        spot = next((what for s, e, what in places if s <= m.start() < e), None)
        if spot:
            out.append(f"{m.group(0)} in {spot}: a reference goes in prose, an item's prompt: or a why's because:")
        elif ref.group(1) not in where:
            out.append(f"{m.group(0)} refers to no numbered equation in the lessons")
    return out


KEY_ONLY_POWERS = {"yˣ", "ˣ√y", "10ˣ"}     # raised legends that are only ever keys in these lessons (abacus #7452)
PLAIN_LEGEND = re.compile(r"(?<![\w/√])(?:1/x|√x)(?!\w)")


def plain_powers(body, hand_key):
    """A Unicode power or a maths-reading legend left plain where a span may go (abacus #7445): refused unless it is
    a key-only legend (yˣ, ˣ√y, 10ˣ), beside "key" or "press", or recorded plain in tools/maths_hand.txt under
    hand_key. The places are the converter's own (zones, masks, tokens), and each is named by the converter's
    context, taken from check.py's reading of the text (spans read back), which is the text the decision was made
    on."""
    import maths_convert as mc        # (here, not at the top: maths_convert imports this module)
    read = maths_read(body)
    hand = mc.hand_decisions(hand_key)
    spans = [(m.start(), m.end()) for m in re.finditer(f"{MATHS_KEEP}.*?{MATHS_END}", read, re.S)]
    demark = lambda s: re.sub(f"[{MATHS_KEEP}{MATHS_END}]", "", s)
    masked = mc.mask(read)
    out = []
    for za, zb in mc.zones(read):
        found = [(m.start(), m.group(0).rstrip(".")) for m in mc.POWER_TOKEN.finditer(masked[za:zb])]
        found += [(m.start(), m.group(0)) for m in PLAIN_LEGEND.finditer(masked[za:zb])]
        for at, t in found:
            s, e = za + at, za + at + len(t)
            if any(a <= s < b for a, b in spans) or t in KEY_ONLY_POWERS:
                continue
            before, after = demark(read[:s]), demark(read[e:])
            if t in mc.MATHS_LEGENDS and (re.match(r"\s*keys?\b", after[:12])
                                          or re.search(r"\bpress(?:es|ed|ing)?\s+(?:the\s+)?$", before[-24:])):
                continue
            kind = "legend" if t in mc.MATHS_LEGENDS else "power"
            ctx = f"{kind}: …{before[-20:]}[{t}]{after[:12]}…".replace("\n", " ")
            if hand.get(ctx) == "plain":
                continue
            out.append(f"a plain {t} that is not a recorded key: '{ctx}'; write the maths as a span, or record the "
                       f"key plain in tools/maths_hand.txt")
    return out


def hand_key(meta, lesson_dir):
    """The name tools/maths_hand.txt files a lesson's decisions under: its folder in lessons/ (found by its id, so a
    control's copy reads the lesson's own decisions), or "placement-COURSE" for a placement file."""
    if meta.get("kind") == "placement":
        return f"placement-{meta.get('course', '')}"
    root = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lessons")
    lid = meta.get("id", "")
    return next((f for f in sorted(os.listdir(root)) if f == lid or f.startswith(f"{lid}-")),
                os.path.basename(os.path.normpath(lesson_dir)))


def plain_fences(body):
    """A fence with no kind after its ``` (T249, A226): the plain block a typed figure was drawn in. Michael: "These
    (and others) typed figures should be drawn like the new figures so they are easily interpreted." Every figure is a
    widget now, so a plain fence is refused, and a typed figure can't come back (abacus #22582)."""
    out, inside = [], False
    for n, line in enumerate(body.split("\n"), 1):
        m = re.match(r"^[ \t]*```(.*)$", line)
        if not m:
            continue
        if inside:
            if m.group(1).strip() == "":                   # only a bare ``` closes
                inside = False
        elif m.group(1).strip() == "":
            out.append(f"line {n} of the body opens a plain ``` fence: a figure is drawn as a ```widget (tools/WIDGETS), "
                       f"never typed")
            inside = True
        else:
            inside = True
    return out


def check_maths(body):
    """Problems with a lesson's maths: the $ marks; a span where maths may not go (a heading, a keys block, a <disp>
    quote, a tag, a ```math fence, an item's field other than prompt: and slip:); a span across a tag (a voice span's
    included); a span written before the word "key" (a key's name is plain: "the x² key"); a ```math fence that is not
    one line of TeX; and any TeX maths_text refuses."""
    spans, out = maths_scan(body)
    places = [(m.start(), m.end(), what) for pattern, what in
              ((re.compile(r"^#+ [^\n]*$", re.M), "a heading"), (KEYS_ANY, "a keys block"), (DISP_ANY, "a <disp> quote"),
               (MATHS_TAG, "a tag"), (MATHS_FENCE, "a ```math fence (it holds TeX without $)"))
              for m in pattern.finditer(body)]
    slips = []
    for m in ITEM_BLOCK.finditer(body):
        at = m.start(2)
        for line in m.group(2).splitlines(keepends=True):
            if line.split(":", 1)[0].strip() not in ("prompt", "slip"):
                places.append((at, at + len(line), "an item's field other than prompt and slip"))
            elif line.split(":", 1)[0].strip() == "slip":
                slips.append((at, at + len(line)))
            at += len(line)
    for a, b, tex in spans:
        where = next((what for s, e, what in places if s <= a < e), None)
        if where:
            out.append(f"a maths span in {where}: '${tex}$'")
            continue
        if "|" in tex and any(s <= a < e for s, e in slips):
            out.append(f"a | inside a maths span on a slip line: '${tex}$'; | separates a slip's fields, so write the "
                       f"absolute value in words there")
            continue
        if MATHS_TAG.search(tex):
            out.append(f"a maths span across a tag: '${tex}$'; a span lies wholly inside one <voice> span or outside them all")
            continue
        if re.match(r"\s*key", body[b:b + 6]):
            out.append(f"a maths span names a key: '${tex}$ key'; write a key's name plain, as in 'the x² key'")
        if r"\text" in tex and not re.search(rf"[=+−×÷<>≤≥≠±]|\\(?:{'|'.join(MATHS_FUNCTIONS)})\b",
                                             re.sub(r"\\text\{[^}]*\}", "", tex)):
            out.append(f"a \\text with no function, operator or relation beside it: '${tex}$'; words alone are prose")
        named = re.findall(rf"(?<![A-Za-z\\])({'|'.join(MATHS_KEY_NAMES)})(?![A-Za-z])", tex)
        if named:
            maths = {"ABS": "|x|", "ASIN": "\\sin^{-1}", "ACOS": "\\cos^{-1}", "ATAN": "\\tan^{-1}"}.get(
                named[0], "\\" + named[0].lower())
            out.append(f"a maths span holds the key name {named[0]}: '${tex}$'; a key's name is plain, and in maths "
                       f"the function is written {maths}")
        try:
            maths_span_text(tex)
        except MathsRefused as e:
            out.append(f"the maths span '${tex}$': {e}")
    # A half-span (abacus #7274, its maths_halfspan detector): an operator in the prose touching a span, as in
    # "eˣ = $3x$" or "$500 × 1.04$ᵀ = 1000", means part of one expression was left out of it. Tags are masked first
    # (a voice tag's < is not an operator); keys blocks, quotes and math fences are not prose. An absolute value's bar
    # touching a span, "|$x − 2$| = 5", is one too (abacus #7372); a table's cell, "| $x$ |", keeps its spaces.
    hidden = body
    for rx in (KEYS_ANY, DISP_ANY, MATHS_FENCE, MATHS_TAG):
        hidden = rx.sub(lambda m: "\x00" * len(m.group(0)), hidden)
    for a, b, tex in spans:
        left, right = hidden[max(0, a - 2):a], hidden[b:b + 2]
        if re.search(r"[=+−×÷<>≤≥≠±] ?\Z", left) or re.match(r" ?[=+−×÷<>≤≥≠±]", right) \
                or re.search(rf"[\w{SUP_FORMS}′)|]\Z", left) or re.match(rf"[{SUP_FORMS}(|]|(?!s\b)\w", right):
            # (a plural s is English: "how many $\frac{2}{10}$s make")
            out.append(f"a maths span touching more maths outside it: '{hidden[max(0, a - 12):a]}${tex}${hidden[b:b + 12]}'"
                       f"; put the whole expression in the span")
    # A display is the same in every voice (T305: a numbered equation's number may not depend on the reading). The
    # voice rules read the lesson after maths_read, where a fence is already its reading, so this is checked here.
    for m in VOICE_SPAN.finditer(body):
        if MATHS_FENCE.search(m.group(2)):
            out.append(f'<voice v="{m.group(1)}"> holds a ```math display; a display is shared by every voice')
    for m in MATHS_FENCE.finditer(body):
        lines = [l.strip() for l in m.group("tex").splitlines() if l.strip()]
        try:
            fence_info(m.group("info"))
            fence_reading(m.group("tex"))
        except MathsRefused as e:
            out.append(f"the ```math fence '{(lines or [''])[0]}': {e}")
    return out


def maths_read(body):
    """The lesson as every other check reads it: each maths span and ```math fence replaced by its reading (between
    MATHS_KEEP and MATHS_END), and \\$ by $. A span check_maths refused is left as written."""
    def fence(m):
        try:
            return "\n".join(MATHS_KEEP + row + MATHS_END for row in fence_reading(m.group("tex")))
        except MathsRefused:
            return m.group(0)
    body = MATHS_FENCE.sub(fence, body)
    for a, b, tex in reversed(maths_spans(body)):
        try:
            body = body[:a] + MATHS_KEEP + maths_span_text(tex) + MATHS_END + body[b:]
        except MathsRefused:
            pass
    return body.replace("\\$", "$")


def maths_plain(text):
    """A read text with the marks around each span's reading dropped: the text the lessons wrote before the markup."""
    return text.replace(MATHS_KEEP, "").replace(MATHS_END, "")


def numbers_in(text):
    """The numbers written in a text, as values, so 12 and 12.0000 are one number. Inside [ ] every comma parts
    two numbers, as in the screen's [[1,200],[3,4]] and [3.00,4.00] (abacus #24626); elsewhere a comma is a thousands
    comma before three digits (10,000), and any other parts two numbers."""
    out = set()
    text = re.sub(r"\[[^\[\]\n]*\]", lambda m: m.group(0).replace(",", ", "), text)
    for n in re.findall(r"\d{1,3}(?:,\d{3})+(?!\d)(?:\.\d+)?|\d+(?:\.\d+)?", text):
        try:
            out.add(Decimal(n.replace(",", "")))
        except InvalidOperation:
            pass
    return out


def lead_in(body, blocks, i):
    """The example's lead-in (abacus #6632): the prose paragraph directly above its first keys block, a run of its
    variants (mode= or entry=) taken as one block, or "" when that paragraph is a heading or another fence."""
    while i > 0 and blocks[i - 1].group(2) == blocks[i].group(2) and not body[blocks[i - 1].end():blocks[i].start()].strip():
        i -= 1
    paras = body[:blocks[i].start()].rstrip().split("\n\n")
    para = paras[-1]
    if re.search(r"^## ", para, re.M) or para.strip().endswith("```"):
        return ""
    # A display set inside a sentence (T305 step 4, abacus #23186): when the paragraph above the keys block starts
    # right after a ```math display, the lead-in also takes that display and the one prose paragraph directly before
    # it, as a student reads them: one sentence. One display and one paragraph only, never through a second display,
    # a heading or another block.
    if len(paras) >= 3 and is_display_para(paras[-2]) and is_prose_para(paras[-3]):
        return "\n\n".join(paras[-3:])
    return para


def is_display_para(para):
    """A ```math display as a paragraph: the fence as written, or, in a read lesson (maths_read), its rows, each a
    reading between MATHS_KEEP and MATHS_END."""
    p = para.strip()
    if p.startswith("```math") and p.endswith("```"):
        return True
    rows = [r.strip() for r in p.split("\n") if r.strip()]
    return bool(rows) and all(r.startswith(MATHS_KEEP) and r.endswith(MATHS_END) for r in rows)


def is_prose_para(para):
    """A paragraph of prose: not empty, not a heading, not a fence or block, and not a display."""
    p = para.strip()
    return bool(p) and not re.search(r"^#", p, re.M) and not p.startswith("```") and not p.endswith("```") \
        and not is_display_para(p)


def seen(text):
    """What a learner reads of a stretch of lesson: no keys fence's info line, no tag's attributes, and no lesson id
    (the page shows sys-01 as its title, abacus #5459). An ID such as L02, <disp v="S01"> or rpn-01 is not a number
    the example shows, nor one a why block names. A maths span's reading is lifted out first and put back whole, so
    "x < 2 ... >" is not taken for a tag nor "x-10" for a lesson id (docs/proposals/maths-markup.md §3)."""
    lifted = []

    def lift(m):
        lifted.append(m.group(1))
        return f"{len(lifted) - 1}"
    text = re.sub(f"{MATHS_KEEP}(.*?){MATHS_END}", lift, text, flags=re.S)
    text = re.sub(r"<[^>]*>", " ", re.sub(r"^[ \t]*```keys[^\n]*\n", "", text, flags=re.M))
    text = re.sub(r"\b[a-z]+-\d{2}[a-z]?\b", " ", text)
    return re.sub("(\\d+)", lambda m: " " + lifted[int(m.group(1))] + " ", text)


def check_why(body):
    """Problems with a lesson's why blocks: each holds ask: and because: and nothing else, sits under a worked example
    (the nearest keys block above it other than the setup, with no ## heading between), and names only numbers that
    example shows: its lead-in paragraph, its keys, and its prose and displays below (abacus #6632)."""
    out = []
    for m in WHY_BLOCK.finditer(body):
        fields, bad_lines = {}, []
        for raw in m.group(1).splitlines():
            line = raw.strip()
            if not line:
                continue
            k, sep, v = line.partition(":")
            if not sep or k.strip() not in ("ask", "because") or k.strip() in fields:
                bad_lines.append(line)
            else:
                fields[k.strip()] = v.strip()
        if bad_lines or not fields.get("ask") or not fields.get("because"):
            out.append(f"a why block needs one ask: and one because: line and nothing else: {bad_lines or sorted(fields)}")
            continue
        blocks = list(KEYS_ANY.finditer(body))
        above = [i for i, k in enumerate(blocks) if k.end() <= m.start() and k.group(2) != "setup"]
        if not above:
            out.append(f"a why block with no worked example above it: '{fields['ask']}'")
            continue
        last = blocks[above[-1]]
        example = body[last.start():m.start()]
        if re.search(r"^## ", example, re.M):
            out.append(f"a why block with a ## heading between it and its example ({last.group(2)}): '{fields['ask']}'")
            continue
        missing = sorted(numbers_in(seen(fields["ask"] + " " + fields["because"]))
                         - numbers_in(seen(example)) - numbers_in(seen(lead_in(body, blocks, above[-1]))))
        if missing:
            out.append(f"a why block under {last.group(2)} names {', '.join(str(x) for x in missing)}, which its "
                       f"example does not show")
    return out


# The fields of an item the learner never sees: its names, topics and working.
ITEM_HIDDEN = re.compile(r"^[ \t]*(topics|twin|answer|calculator|keys|working|operands|places)[ \t]*:")


def check_block_names(body, ids):
    """Problems: a block's or a vector's name (A01, FR2T1) in words the learner reads. The names are the author's:
    the page prints none of them, so "as L04 showed it" points at nothing (found by readers, 12-24, in four lessons).
    Read: the prose, a table, an item's prompt and hints, a why block. Not read: tags, maths, and the insides of
    every other fence (keys, widgets, programs)."""
    names = set(ids) | set(re.findall(r"^[ \t]*```(?:keys|item|widget)[ \t]+(\S+)", body, re.M)) - {"setup"}
    out, fence = [], None
    for raw in body.split("\n"):
        m = re.match(r"[ \t]*```(\w*)", raw)
        if m:
            fence = None if fence is not None else m.group(1)
            continue
        if fence not in (None, "item", "why") or (fence == "item" and ITEM_HIDDEN.match(raw)):
            continue
        # (a slip's name is the author's too: the page shows only its hint)
        line = re.sub(r"^[ \t]*slip:[^|]*\|[^|]*\|", "", raw) if fence == "item" else raw
        line = re.sub(f"<[^>]*>|{MATHS_KEEP}.*?{MATHS_END}", " ", line)
        for w in re.findall(r"(?<![A-Za-z0-9])[A-Z][A-Z0-9]*\d[A-Z0-9]*(?![A-Za-z0-9])", line):
            if w in names:
                out.append(f"the text names the block {w}, a name the page never shows: '{re.sub(f'[{MATHS_KEEP}{MATHS_END}]', '', raw).strip()[:80]}'")
    return out


def key_layout(core):
    """{face: {"gold": legend, "blue": legend, "letter": letter}} from the core's own keyboard layout file."""
    with open(os.path.join(core, "layout", "stu32-v0.json"), encoding="utf-8") as f:
        rows = json.load(f)["rows"]
    return {k["face"]: k for r in rows for k in r["keys"] if k["face"]}


def check_key_places(body, keys):
    """Problems: a sentence that says where a legend or a letter is, and is wrong. A key list finds a key by its legend, so
    no run sees "the comma (gold, then the 3 key)" when the comma is above the point key (a reader found it, 12-25).
    Read: "above the K key" and "(gold, then the K key)", where one of K's shifted legends (of that colour, if one is named)
    must stand in the same sentence; and "F is on the K key", where F must be K's letter."""
    # (every fence matched whole, so that a why block's end is never read as the start of the next)
    body = re.sub(r"(?ms)^[ \t]*```(\w*)(.*?)^[ \t]*```", lambda m: m[2] if m[1] in ("why", "item") else " ", body)
    text = " ".join(re.sub(f"<[^>]*>|[{MATHS_KEEP}{MATHS_END}]", " ", body).split())
    low = {f.lower(): k for f, k in keys.items()}       # "above the sin key" is the SIN key
    face = "|".join(map(re.escape, sorted(list(keys) + ["decimal point", "point"], key=len, reverse=True)))
    out = []
    for s in re.split(r"(?<=[.:?!])\s+(?=[(A-Z%∡→])", text):
        for m in re.finditer(rf"(?:\b(gold|blue)\b,? )?(?:above|then) (?:the )?({face})(?= key\b)", s, re.I):
            k = low["." if m[2].lower().endswith("point") else m[2].lower()]
            if m[0].lower().startswith("then") or re.search(r"\bpress $", s[:m.start()], re.I):
                continue                                # "then the 3 key", "Press blue, then the point key": a key to press, not a place
            want = [k.get(c) for c in ([m[1].lower()] if m[1] else ["gold", "blue"]) if k.get(c)]
            words = s.replace("comma", ",") if re.search(r"\bcomma\b", s) else re.sub(r",(?= |$)", " ", s)
            if not any(re.search(rf"(?<![\w→]){re.escape(w)}(?!\w)", words) for w in want):
                out.append(f"the text puts something {m[0]} key, where only {' and '.join(want) or 'nothing'} is printed: '{s[:90]}'")
        for m in re.finditer(rf"\b([A-Z]) (?:is )?\(?on (?:the )?({face})(?=[ ,.;:)]|$)", s):
            if m[2].isdigit() and s[:m.start()].endswith("Try "):
                continue                                # "Try R on 4": a program and a number
            if keys["." if m[2].endswith("point") else m[2]].get("letter") != m[1]:
                out.append(f"the text puts the letter {m[1]} on the {m[2]} key, and it isn't there: '{s[:90]}'")
    return out


def check_number_stops(body):
    """Problems: a sentence that ends in a number, and the next one begins with one: "x = 4/6 × 9. 4 × 9 = 36" reads as 9.4 × 9
    (abacus #33940), "you can't divide by 0. 5 ÷ 0" as 0.5 ÷ 0. A word between does it: "By hand, 4 × 9 = 36". Reads the lesson as
    written, before its maths is made plain: the prose, a why block, an item's prompt and its slips' hints."""
    body = re.sub(r"(?ms)^[ \t]*```(\w*)(.*?)^[ \t]*```", lambda m: m[2] if m[1] in ("why", "item") else "\n\n", body)
    body = re.sub(r"</voice>\s*<voice", "\n\n<voice", body)         # two voices side by side are never read one after the other
    body = re.sub(r"(?m)^(?=[ \t]*\||[a-z]+:|#|- )", "\n", body)     # a table's row, a field, a heading, a bullet: its own text
    lines, last = [], 0
    for line in body.split("\n"):                                    # a list's own number: 1, or one more than the last
        m = re.match(r"[ \t]*(\d+)\. ", line)
        if m and int(m[1]) in (1, last + 1):
            last, line = int(m[1]), "\n" + line[m.end():]
        lines.append(line)
    body = "\n".join(lines)
    out = []
    for para in re.split(r"\n[ \t]*\n", body):
        text = re.sub(r"\\frac|[$*`{}]", "", re.sub(r"<[^>]*>", "", " ".join(para.split())).replace("\\sqrt", "√"))
        for m in re.finditer(r"\d\. [(≈−-]*\d", text):
            out.append(f"a sentence ends in a number and the next begins with one, which reads as one decimal: "
                       f"'{text[max(0, m.start() - 25):m.end() + 20]}'")
    return out


SHIFTS = ("GOLD", "BLUE")                             # a shift and its key are one keystroke for fading
FADE_WORDS = {"×": ("multiply", "times", "multiplied"), "÷": ("divide", "divided"), "+": ("add", "plus", "added"),
              "−": ("subtract", "minus", "away", "subtracted"), "ENTER": ("enter",)}   # a key named in words


NUMBER_WORDS = {w: str(n) for n, w in enumerate(
    "_ _ two three four five six seven eight nine ten eleven twelve".split()) if w != "_"}
NUMBER_WORDS.update({"twice": "2", "thrice": "3"})


def operands(text):
    """The numbers of a text, sorted, as values: a twin and an item collide when these are equal (in any order)."""
    # (a full stop after a number ends its sentence: "crates of 12." names 12; only a point and a digit is a decimal;
    # a coefficient counts: "4n + 7" names 4 and 7; a power counts: "2⁵" names 2 and 5, as "2^{5}" does)
    text = re.sub(f"[{SUP_FORMS[:10]}]+", lambda m: " " + m.group().translate(str.maketrans(SUP_FORMS[:10], SUP_CHARS[:10])),
                  text)
    number = r"(?<![\w.])\d+(?:\.\d+)?(?!\d|\.\d)"
    # a problem written wholly in words reads its number words: "a coin tossed twice" names 2 (abacus #7418). Only
    # then: beside digits, "the two lines" and "two angles" name no operand, and reading them would blur a copy of
    # "47 and its supplement". "one" and "once" never count: they are as often "one of them" and "at once".
    if not re.search(number, text):
        text = re.sub(rf"\b({'|'.join(NUMBER_WORDS)})\b", lambda m: f" {NUMBER_WORDS[m.group(1).lower()]} ", text,
                      flags=re.I)
    return sorted(Decimal(n) for n in re.findall(number, text))


def declared_operands(text):
    """An item's `operands:` field, "2, 2, 3.5", as sorted values; None when it is not a list of numbers."""
    try:
        return sorted(Decimal(x.strip()) for x in text.split(","))
    except InvalidOperation:
        return None


def numeric_spans(prompt):
    """The maths spans of a read prompt that hold a number, a raised one included: "$f(x) = x^{2}$" reads x², whose
    2 is a number of the problem."""
    return [s for s in re.findall(f"{MATHS_KEEP}(.*?){MATHS_END}", prompt) if re.search(f"[0-9{SUP_FORMS[:10]}]", s)]


def problem_operands(prompt, declared=None):
    """A prompt's problem, as operands. A prompt with more than one numeric span declares its problem's numbers in
    `operands:` (abacus #7432): "Work out $37 × 24$ in parts: $37 × 4$, ..." is 24 and 37, its helper parts left
    out, and "For $d(t) = 2t^{2}$, how fast at $t = 3.5$?" is 2, 2 and 3.5, the input not left out. A prompt with
    one numeric span is that span; with none, all its numbers."""
    if declared is not None:
        return declared_operands(declared) or []
    spans = numeric_spans(prompt)
    return operands(spans[0]) if spans else operands(maths_plain(prompt))


def item_field(block_text, name):
    """One field of an item block's text, or None."""
    return next((l.split(":", 1)[1].strip() for l in block_text.splitlines() if l.strip().startswith(f"{name}:")), None)


# Twins the operand rules flag that are cousins, not copies (abacus #7432): "TWIN<TAB>PROBLEM<TAB>why", one pair a
# line. check.py passes only a listed pair, and refuses a listed pair that no longer collides. TWIN_HAND names
# another file in tools/ (a control's way to read its own pair, or none).
TWIN_HAND = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get("TWIN_HAND") or "twin_hand.txt")


def twin_hand():
    """{(twin, problem): why} from the hand file."""
    if not os.path.exists(TWIN_HAND):
        return {}
    out = {}
    for line in open(TWIN_HAND, encoding="utf-8"):
        if line.strip() and not line.startswith("#"):
            p = line.rstrip("\n").split("\t")
            if len(p) == 3:
                out[(p[0], p[1])] = p[2]
    return out


def unit_files(lesson_dir, lesson_id):
    """The lessons of the lesson's unit, as (lesson.md path, vectors.txt path): the unit found by the lesson's id in
    this repository's courses; the lesson itself read from lesson_dir (a control's planted copy is what is checked),
    its siblings from lessons/."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    folders = [d for d in os.listdir(os.path.join(root, "lessons")) if os.path.isdir(os.path.join(root, "lessons", d))]
    me = next((f for f in folders if f == lesson_id or f.startswith(f"{lesson_id}-")), None)
    unit = None
    for path in sorted(os.listdir(os.path.join(root, "courses"))):
        here, members = None, {}
        for line in open(os.path.join(root, "courses", path), encoding="utf-8"):
            p = [x.strip() for x in line.split("|")]
            if p[0] == "unit":
                here = p[1]
            elif p[0] == "lesson":
                members.setdefault(here, []).append(next((f for f in folders if f == p[1] or f.startswith(p[1] + "-")), None))
        for ds in members.values():
            if me in ds:
                unit = ds
    out = []
    for d in unit or [me]:
        base = lesson_dir if d == me or d is None else os.path.join(root, "lessons", d)
        out.append((os.path.join(base, "lesson.md"), os.path.join(base, "vectors.txt")))
    return out


def item_answer(vectors_text, iid):
    """An item's typed answer, from its vector (ID@alg's N=, else ID@rpn's or ID's X=), as a value, or None. A typed
    answer judged within a tolerance, X#c,t, is its centre c: SOLVE's 6 is 6 to the twin rules (RT1T1)."""
    for line in vectors_text.splitlines():
        p = [x.strip() for x in line.split("|")]
        if len(p) == 4 and p[0].split("@")[0] == iid:
            m = re.search(r"(?:^|\s)[NX]=(\S+)", p[3]) or re.search(r"(?:^|\s)[NX]#([^,\s]+),\S+", p[3])
            if m:
                try:
                    return Decimal(m.group(1))
                except InvalidOperation:
                    return None
    return None


def unit_checkpoint(lesson_dir, lesson_id):
    """The unit checkpoint's items (abacus #7333), as (ID, topics, typed answer): those under ## Checkpoint in any
    lesson of the unit."""
    out = []
    for md, vec in unit_files(lesson_dir, lesson_id):
        meta, body = front_matter(open(md, encoding="utf-8").read())
        cp = re.search(r"^## Checkpoint\n(.*?)(?=^## |\Z)", body, re.M | re.S)
        if not cp:
            continue
        vt = open(vec, encoding="utf-8").read() if os.path.exists(vec) else ""
        for m in ITEM_BLOCK.finditer(cp.group(1)):
            f = dict(re.findall(r"^[ \t]*(\w+):[ \t]*(.*)$", m.group(2), re.M))
            out.append((m.group(1), set(f.get("topics", "").split()), item_answer(vt, m.group(1))))
    return out


def unit_problems(lesson_dir, lesson_id):
    """Every problem a learner meets in the lesson's unit (abacus #7310): each item's prompt, as (ID, operands), and
    each Exercises line, as ("lesson exercise N", operands), over the lessons the course files put in its unit. The
    unit is found by the lesson's id in this repository's courses; the lesson itself is read from lesson_dir (a
    control's planted copy is what is checked), its siblings from lessons/."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    folders = [d for d in os.listdir(os.path.join(root, "lessons")) if os.path.isdir(os.path.join(root, "lessons", d))]
    me = next((f for f in folders if f == lesson_id or f.startswith(f"{lesson_id}-")), None)
    unit = None
    for path in sorted(os.listdir(os.path.join(root, "courses"))):
        here, members = None, {}
        for line in open(os.path.join(root, "courses", path), encoding="utf-8"):
            p = [x.strip() for x in line.split("|")]
            if p[0] == "unit":
                here = p[1]
            elif p[0] == "lesson":
                d = next((f for f in folders if f == p[1] or f.startswith(p[1] + "-")), None)
                members.setdefault(here, []).append(d)
        for u, ds in members.items():
            if me in ds:
                unit = ds
    out = []
    for d in unit or [me]:
        path = os.path.join(lesson_dir, "lesson.md") if d == me or d is None else os.path.join(root, "lessons", d, "lesson.md")
        meta, body = front_matter(open(path, encoding="utf-8").read())
        vec = os.path.join(os.path.dirname(path), "vectors.txt")
        vt = open(vec, encoding="utf-8").read() if os.path.exists(vec) else ""
        voices = lesson_voices(meta)[0]
        body = maths_read(body if voices == [None] else voice_view(body, voices[0]))   # the default reading
        for m in ITEM_BLOCK.finditer(body):
            prompt = next((l.split(":", 1)[1] for l in m.group(2).splitlines() if l.strip().startswith("prompt:")), "")
            if not re.search(r"^[ \t]*twin:", m.group(2), re.M):
                out.append((m.group(1), problem_operands(prompt, item_field(m.group(2), "operands")),
                            item_answer(vt, m.group(1))))
        # (a lesson with one exercise heads it "## Exercise" and leaves it unnumbered: it is exercise 1)
        ex = re.search(r"^## Exercises?\n(.*?)(?=^## |\Z)", body, re.M | re.S)
        items = re.findall(r"^(\d+)\. (.*?)(?=^\d+\. |\Z)", ex.group(1) if ex else "", re.M | re.S)
        if ex and not items and ex.group(1).strip():
            items = [("1", ex.group(1))]
        for n, item in items:
            # exercise N's answer is its Answers block's vector, E0N (the convention every lesson keeps)
            # (a tag's attributes are not the problem's numbers: <mode m="35s,STU"> names no 35)
            out.append((f"{meta.get('id', d)} exercise {n}", operands(re.sub(r"<[^>]*>", " ", maths_plain(item))),
                        item_answer(vt, f"E{int(n):02d}")))
    return out


def check_worked(body, unit=(), checkpoint=(), vectors_text=""):
    """Problems with a lesson's twins and faded blocks (docs/proposals/worked-examples.md, abacus #7299, primer
    #7300). A twin names an earlier keys block: an item with `twin:` (answer: type, calculator: no) after it and
    before the next block, or a keys block with `twin=` that has prose of its own (its prompt) after it; neither
    leaves its section, and neither works the example's own operands. `fade=N` hides a block's last N keystrokes:
    at least one and not all, not on the setup, never splitting a shift from its key, and never on a twin."""
    out = []
    blocks = list(KEYS_ANY.finditer(body))
    first, last = {}, {}
    for m in blocks:
        first.setdefault(m.group(2), m)
        last[m.group(2)] = m

    hand, hand_used, twin_ids = twin_hand(), set(), set()

    def collides(who, tid, ops, ans=None):
        """A twin whose operands are an item's or an exercise's in the unit hands the learner that answer; so does
        one whose numbers and answer, together, are another problem's (abacus #7350): a copy, a swap, or an inverse
        (57 giving 123 against 123 giving 57) all have the same number set. A pair in the hand file is a cousin,
        judged and recorded, and passes."""
        twin_ids.add(tid)
        for label, other, oans in unit:
            same_ops = other == ops and len(ops) >= 2
            same_set = ans is not None and oans is not None and sorted(ops + [ans]) == sorted(other + [oans])
            if (same_ops or same_set) and (tid, label) in hand:
                hand_used.add((tid, label))
                continue
            if same_ops:
                out.append(f"{who} works the same operands as {label} in its unit; a twin's numbers are its own")
                return
            if same_set:
                out.append(f"{who} has the same numbers, with its answer, as {label} in its unit (a copy, a swap or an "
                           f"inverse); a twin's numbers are its own")
                return

    def section_between(a, b):
        return bool(re.search(r"^## ", body[a:b], re.M))
    for m in blocks:
        bid, attrs, keys = m.group(2), dict(re.findall(r"([a-z]+)=(\S+)", m.group(3))), m.group(4)
        if "fade" in attrs:
            toks = keys.split()
            n = int(attrs["fade"]) if attrs["fade"].isdigit() else 0
            if "twin" in attrs:
                out.append(f"keys block {bid} is both twin= and fade=; a twin hides all its keys already")
            elif bid == "setup":
                out.append("the setup block may not be faded")
            elif not 1 <= n < len(toks):
                out.append(f"keys block {bid}: fade={attrs['fade']} must hide at least one keystroke and leave one shown "
                           f"(the block has {len(toks)})")
            elif toks[len(toks) - n - 1] in SHIFTS:
                out.append(f"keys block {bid}: fade={n} splits {toks[len(toks) - n - 1]} from its key; a shift and its "
                           f"key are one keystroke")
            else:
                # the paragraph just above may not spell the hidden keys out in order ("type 5 and multiply" over
                # a faded "5 ×", abacus #7321): each hidden key, by its legend or its word, in turn
                hidden = [t for t in toks[-n:] if t not in SHIFTS]
                para = maths_plain(body[:m.start()].rstrip().split("\n\n")[-1])
                words = re.findall(r"\d+(?:\.\d+)?|[A-Za-z]+|[^\s\w]", para)
                i = 0
                for w in words:
                    if i < len(hidden) and (w == hidden[i] or w.lower() in FADE_WORDS.get(hidden[i], ())):
                        i += 1
                if hidden and i == len(hidden):
                    out.append(f"keys block {bid}: the paragraph above names its faded keys ({' '.join(hidden)}) in "
                               f"order; give the reason, not the keys")
        if "twin" in attrs:
            ex = attrs["twin"]
            if ex not in first or first[ex].start() >= m.start():
                out.append(f"keys block {bid}: twin={ex} names no keys block before it")
                continue
            gap = body[last[ex].end():m.start()]
            if section_between(last[ex].end(), m.start()):
                out.append(f"keys block {bid}: twin of {ex} in another section; a twin follows its example")
            paras = [p for p in re.split(r"\n[ \t]*\n", KEYS_ANY.sub("", gap)) if re.sub(r"<[^>]*>|\s", "", p)]
            if len(paras) < 2:
                # the first paragraph after the example is the example's own ("X holds 4."); the twin's prompt is
                # a paragraph after it (primer #7300)
                out.append(f"keys block {bid}: twin of {ex} with no prose of its own before it; its prompt is a "
                           f"paragraph after the example's own lines")
            if operands(keys) == operands(last[ex].group(4)):
                out.append(f"keys block {bid}: twin of {ex} works the example's own operands; a twin has new numbers")
            collides(f"keys block {bid}", bid, operands(keys), item_answer(vectors_text, bid))
    for m in ITEM_BLOCK.finditer(body):
        iid, f = m.group(1), {}
        for line in m.group(2).splitlines():
            k, sep, v = line.strip().partition(":")
            if sep and k.strip() not in f:
                f[k.strip()] = v.strip()
        # Every item: a prompt with more than one numeric span declares its problem (abacus #7432), and what it
        # declares is the prompt's own: each declared number is one the whole prompt reads, as often as it is named.
        spans = numeric_spans(f.get("prompt", ""))
        if len(spans) > 1 and "operands" not in f:
            out.append(f"item {iid}: its prompt has {len(spans)} numeric spans; declare its problem's numbers with "
                       f"operands: (the problem's, not its helpers')")
        if "operands" in f and declared_operands(f["operands"]) is not None:
            whole = operands(maths_plain(f.get("prompt", "")))
            for n in declared_operands(f["operands"]):
                if n in whole:
                    whole.remove(n)
                else:
                    out.append(f"item {iid}: operands: names {n}, which its prompt does not (or not that often)")
                    break
        ex = f.get("twin")
        if ex is None:
            continue
        if ex not in first or first[ex].start() >= m.start():
            out.append(f"item {iid}: twin: {ex} names no keys block before it")
            continue
        later = [b for b in blocks if last[ex].end() <= b.start() < m.start() and b.group(2) != ex
                 and dict(re.findall(r"([a-z]+)=(\S+)", b.group(3))).get("after") != ex]   # (a continuation is the example's)
        if later or section_between(last[ex].end(), m.start()):
            out.append(f"item {iid}: twin of {ex} is not right after it (a keys block or a ## heading comes between)")
        if f.get("answer") != "type" or f.get("calculator") != "no":
            out.append(f"item {iid}: a twin item is answer: type and calculator: no (it leaves the device alone)")
        ops = problem_operands(f.get("prompt", ""), f.get("operands"))
        if ops == operands(last[ex].group(4)):
            out.append(f"item {iid}: twin of {ex} works the example's own operands; a twin has new numbers")
        collides(f"item {iid}", iid, ops, item_answer(vectors_text, iid))
        # an answer the unit checkpoint shares, on a topic it shares, passes the checkpoint by memory (abacus #7333)
        ans = item_answer(vectors_text, iid)
        for cid, ctopics, cans in checkpoint:
            if ans is not None and ans == cans and ctopics & set(f.get("topics", "").split()):
                out.append(f"item {iid}: twin's answer {ans} is checkpoint {cid}'s, on a topic they share; give the "
                           f"twin another answer")
    # a hand line for one of this lesson's twins that no longer collides is stale: the file holds judged cousins,
    # not standing exemptions
    for tid, label in sorted(set(hand) - hand_used):
        if tid in twin_ids:
            out.append(f"twin_hand.txt lists {tid} against {label}, which no longer collide; take the line out")
    return out


def lesson_voices(meta):
    """(the lesson's voices, the default first, or [None]; a problem or None)."""
    if "voices" not in meta:
        return [None], None
    vs = meta["voices"].split()
    if len(vs) < 2 or len(set(vs)) != len(vs) or any(v not in VOICES for v in vs):
        return [None], f"`voices: {meta['voices']}` must name two or more of {' '.join(VOICES)}, each once"
    return vs, None


def voice_view(body, voice):
    """The lesson as read in one voice: that voice's spans kept (their text), the others removed."""
    return VOICE_SPAN.sub(lambda m: m.group(2) if m.group(1) == voice else "", body)


def prose_numbers(text):
    """The numerals a reading writes in its prose (outside its keys blocks, items, quotes and headings), in order:
    a voice may reword a problem's setup, never its numbers (abacus #6550)."""
    return re.findall(r"\d+(?:[.,]\d+)*", SKELETON.sub(" ", text))


def check_voices(meta, body):
    """Problems with a lesson's voices: the spans as written, and the proof that every reading has the default's
    skeleton (keys blocks, items, quotes and ## headings, in order) and its prose's numbers."""
    voices, why = lesson_voices(meta)
    if why:
        return [why]
    spans = list(VOICE_SPAN.finditer(body))
    rest = VOICE_SPAN.sub("", body)
    out = []
    if "<voice" in rest or "</voice>" in rest:
        out.append('a <voice> tag not in the form <voice v="...">...</voice>')
    if voices == [None]:
        if spans:
            out.append("a <voice> span, but the front matter offers no `voices:`")
        return out
    for m in spans:
        v, inner = m.group(1), m.group(2)
        if v not in voices:
            out.append(f'<voice v="{v}">: {v} is not one of the lesson\'s voices ({" ".join(voices)})')
        for token, what in VOICE_HOLDS_NOT:
            if token in inner:
                out.append(f'<voice v="{v}"> holds {what}; a voice span holds prose only, so every voice has the same skeleton')
        if re.search(r"^## ", inner, re.M):
            out.append(f'<voice v="{v}"> holds a ## heading; sections are shared by every voice')
    for v in voices:
        if not any(m.group(1) == v for m in spans):
            out.append(f"`voices:` offers {v}, but no <voice v=\"{v}\"> span says anything in it")
    base = voice_view(body, voices[0])
    for v in voices[1:]:
        reading = voice_view(body, v)
        if SKELETON.findall(reading) != SKELETON.findall(base):
            out.append(f"the {v} reading's keys blocks, items, quotes or sections differ from the {voices[0]} reading's")
        a, b = prose_numbers(reading), prose_numbers(base)
        if a != b:
            i = next((k for k, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
            out.append(f"the {v} reading's prose has other numbers than the {voices[0]} reading's: at numeral "
                       f"{i + 1}, {a[i] if i < len(a) else 'none'} against {b[i] if i < len(b) else 'none'}")
    return out


def lesson_modes(meta):
    """The modes a lesson offers (all three unless its front matter lists fewer), and any problem."""
    modes = meta.get("modes", " ".join(ALL_MODES)).split()
    if not modes or any(m not in MODES for m in modes) or len(set(modes)) != len(modes):
        return ALL_MODES, f"front matter `modes: {meta.get('modes')}`: give some of 33s 35s STU, once each"
    if sorted(modes) != sorted(ALL_MODES) and not meta.get("modes_reason"):
        return modes, "front matter offers fewer than all three modes without a `modes_reason`"
    return [m for m in ALL_MODES if m in modes], None


def lesson_entries(meta, modes):
    """The entries a lesson offers, the default first, and any problem. A lesson with no `entries:`
    gives [None]: RPN, with no {entry} in its setup and no entry token in its vectors."""
    if "entries" not in meta:
        return [None], None
    entries = meta["entries"].split()
    if not entries or any(e not in ENTRIES for e in entries) or len(set(entries)) != len(entries):
        return [None], f"front matter `entries: {meta['entries']}`: give some of rpn alg, once each, the default first"
    if "alg" in entries and "STU" not in modes:
        return entries, ("front matter offers alg, but not STU mode: algebraic entry is STU mode's alone "
                         "(firmware 029 rule 2), so a lesson offering it offers STU")
    if "alg" in entries and modes != ["STU"] and "rpn" not in entries:
        return entries, ("front matter offers alg alone, but modes other than STU: in 33s and 35s mode the lesson is "
                         "RPN, so it offers rpn as well")
    return entries, None


def lesson_pairs(meta):
    """The (mode, entry) pairs a lesson is read and checked in, as the page offers them: each mode with each entry,
    except alg outside STU mode (firmware 029 rule 2), so a lesson in every mode may offer alg in STU (abacus
    #12198). Entry None is a lesson that offers no entries (RPN). A lesson with no device (`device: none`, T65) has
    no pairs: no mode, no entry and no student run."""
    if "device" in meta:
        return []
    modes = lesson_modes(meta)[0]
    return [(m, e) for m in modes for e in lesson_entries(meta, modes)[0] if not (e == "alg" and m != "STU")]


def mode_list(text):
    return [m.strip() for m in text.split(",") if m.strip()]


def scope_fit(modes, entries, mode, entry):
    """How a variant scoped to some modes and entries (None: any) fits (mode, entry): None if it does
    not apply there, else the number of axes it names, so that the narrower variant wins."""
    if modes is not None and mode not in modes:
        return None
    if entries is not None and (entry or "rpn") not in entries:
        return None
    return (modes is not None) + (entries is not None)


def pick(cands, mode, entry, what, problems):
    """The candidate that fits (mode, entry) most narrowly, from (modes, entries, item) triples; two
    that fit equally narrowly are a problem (appended once per pair, when problems is given)."""
    fits = [(scope_fit(ms, es, mode, entry), item) for ms, es, item in cands]
    fits = [(f, item) for f, item in fits if f is not None]
    if not fits:
        return None
    best = max(f for f, _ in fits)
    top = [item for f, item in fits if f == best]
    if len(top) > 1 and problems is not None:
        where = mode + (f" {entry}" if entry else "")
        problems.append(f"{what}: {len(top)} variants for {where}")
    return top[0]


def mode_view(body, mode, problems, entry=None):
    """The lesson as read in one mode and entry (None: a lesson that offers none): each block ID's
    variant for them (or its shared block), the <mode> and <entry> spans for them, the <disp> quotes
    for them in DISP's form. Problems with the variants and attributes as written are appended to
    problems (once, for the first mode and entry)."""
    report = problems is not None
    found = list(KEYS_ANY.finditer(body))
    # Group the blocks by ID, in order, and check the variants as written.
    groups, order = {}, []
    for i, m in enumerate(found):
        indent, bid, attrs, keys = m.group(1), m.group(2), m.group(3), m.group(4)
        a = dict(re.findall(r"([a-z]+)=(\S+)", attrs))
        for k in a:
            if k not in ("after", "mode", "entry", "twin", "fade") and report:
                problems.append(f"keys block {bid}: unknown attribute {k}=")
        ms = mode_list(a["mode"]) if "mode" in a else None
        es = mode_list(a["entry"]) if "entry" in a else None
        if report:
            for x in ms or []:
                if x not in MODES:
                    problems.append(f"keys block {bid}: mode={a['mode']} names {x}, not one of 33s 35s STU")
            for x in es or []:
                if x not in ENTRIES:
                    problems.append(f"keys block {bid}: entry={a['entry']} names {x}, not one of rpn alg")
            if "alg" in (es or []) and [x for x in ms or [] if x != "STU"]:
                problems.append(f"keys block {bid}: entry=alg in {a['mode']} mode, but algebraic entry is STU "
                                f"mode's alone")
        if bid not in groups:
            groups[bid] = []
            order.append(bid)
        elif report and found[i - 1].group(2) != bid:
            problems.append(f"keys block {bid}: its variants must follow it at once")
        groups[bid].append((m, ms, es, a.get("after"), indent, keys))
    if report:
        for bid, g in groups.items():
            shared = [x for x in g if x[1] is None and x[2] is None]
            if len(shared) > 1:
                problems.append(f"keys block {bid}: {len(shared)} shared blocks (no mode= or entry=)")
    # Rewrite: the chosen block in the plain form, every other block of the ID removed. Two variants
    # that fit this mode and entry equally narrowly are a problem here (the caller views each pair
    # the lesson offers).
    out, pos = [], 0
    for m in found:
        out.append(body[pos:m.start()])
        pos = m.end()
        bid = m.group(2)
        g = groups[bid]
        chosen = pick([(x[1], x[2], x) for x in g], mode, entry, f"keys block {bid}", problems)
        if chosen is None or chosen[0] is not m:
            continue
        after = chosen[3] or next((x[3] for x in g if x[1] is None and x[2] is None and x[3]), None)
        indent = chosen[4]
        head = f"{indent}```keys {bid}" + (f" after={after}" if after else "")
        keys_text = chosen[5]
        out.append(f"{head}\n{keys_text}{indent}```")
    out.append(body[pos:])
    view = "".join(out)
    # Spans: kept (their text) in their modes or entries, removed in the others. No span inside a
    # span of its own kind; a <mode> span may hold an <entry> span, and the reverse.

    def span_of(kind, attr, names, here):
        def span(m):
            ms = mode_list(m.group(1))
            if report:
                for x in ms:
                    if x not in names:
                        problems.append(f'<{kind} {attr}="{m.group(1)}">: {x} is not one of {" ".join(names)}')
                if f"<{kind}" in m.group(2):
                    problems.append(f"a <{kind}> span inside a <{kind}> span")
            return m.group(2) if here in ms else ""
        return span
    view = MODE_SPAN.sub(span_of("mode", "m", list(MODES), mode), view)
    view = ENTRY_SPAN.sub(span_of("entry", "e", ALL_ENTRIES, entry or "rpn"), view)
    if report and ("<mode" in view or "</mode>" in view):
        problems.append("a <mode> tag not in the form <mode m=\"...\">...</mode>")
    if report and ("<entry" in view or "</entry>" in view):
        problems.append("an <entry> tag not in the form <entry e=\"...\">...</entry>")

    # Quotes: those for this mode and entry, in DISP's form (v, then kind).
    def disp(m):
        a = dict(ATTR.findall(m.group(1)))
        if a.get("kind") == "widget":           # tools/widgets.py checks it, once per lesson; the page shows it
            return f'<disp v="{a.get("v", "")}" kind="widget" k="{a.get("k", "")}">{m.group(2)}</disp>'
        for k in a:
            if k not in ("v", "kind", "m", "e") and report:
                problems.append(f"<disp> with unknown attribute {k}=")
        for attr, names, here in (("m", MODES, mode), ("e", ENTRIES, entry or "rpn")):
            if attr in a:
                ms = mode_list(a[attr])
                if report:
                    for x in ms:
                        if x not in names:
                            problems.append(f'<disp v="{a.get("v")}" {attr}="{a[attr]}">: {x} is not one of {" ".join(names)}')
                if here not in ms:
                    return ""
        kind = f' kind="{a["kind"]}"' if "kind" in a else ""
        return f'<disp v="{a.get("v", "")}"{kind}>{m.group(2)}</disp>'
    return DISP_ANY.sub(disp, view)


def split_scope(text):
    """ID@33s,alg -> (ID, modes or None, entries or None, unknown names)."""
    base, _, sc = text.partition("@")
    names = mode_list(sc)
    ms = [x for x in names if x in MODES] or None
    es = [x for x in names if x in ENTRIES] or None
    return base, ms, es, [x for x in names if x not in MODES and x not in ENTRIES]


def vectors_for_mode(vectors, mode, problems=None, entry=None):
    """The vectors that apply in a mode and entry, by their plain ID: a vector ID@m1,e1 applies in
    the modes and entries it names (either axis left out: any) and replaces a broader one there."""
    by_base = {}
    for vid, parts, line in vectors:
        base, ms, es, unknown = split_scope(vid)
        if problems is not None:
            for x in unknown:
                problems.append(f"vector {vid}: {x} is not one of 33s 35s STU rpn alg")
            if "alg" in (es or []) and [x for x in ms or [] if x != "STU"]:
                problems.append(f"vector {vid}: alg in {','.join(ms)} mode, but algebraic entry is STU mode's alone")
        by_base.setdefault(base, []).append((ms, es, (base, parts, line)))
    out = []
    for base, cands in by_base.items():
        v = pick(cands, mode, entry, f"vector {base}", problems)
        if v is not None:
            out.append(v)
    return out


def variant(parts, mode, dirty, entry=None):
    """A vector line in a mode and entry, from a fresh or a used core: its first token, MODE33, set to
    the mode's, and the entry's token after it when the lesson offers entries (as its setup presses
    them, the entry right after the mode)."""
    toks = parts[2].split()
    toks[0] = MODES[mode]
    if entry:
        toks.insert(1, ENTRIES[entry])
    if dirty:
        toks = DIRTY.split() + toks
    return " | ".join(parts[:2] + [" ".join(toks)] + parts[3:])


def view_blocks(view):
    """(id, own keys, full keys, start, end, after) for each block of a view, and the problems with
    its chain (a continuation must follow its PREV at once)."""
    found = [(m.group(1), " ".join(m.group(3).split()), m.start(), m.end(), m.group(2))
             for m in KEYS_BLOCK.finditer(view)]
    out, full, problems = [], {}, []
    for i, (bid, keys, s0, e0, after) in enumerate(found):
        if after:
            prev = found[i - 1][0] if i > 0 else None
            if after != prev or prev == "setup":
                problems.append(f"keys block {bid} continues {after}, but the block just before it is {prev}")
                full[bid] = keys
            else:
                full[bid] = f"{full[prev]} {keys}"
        else:
            full[bid] = keys
        out.append((bid, keys, full[bid], s0, e0, after))
    return out, problems


def student_sequence(lesson_dir, mode, entry=None):
    """The keys a student presses working through a lesson in a mode and entry, as keyrun --sequence
    reads them: "setup<TAB>keys", then "ID<TAB>keys" for every block of the view in order. The
    learning page's gate calls this (primer #4513), so the page and the checker press the same keys.
    With no entry given, a lesson that offers entries is worked in its default (the first listed). A lesson without
    the calculator (no keys blocks, no setup) has no sequence: the empty string, nothing pressed (primer #12865)."""
    text = open(os.path.join(lesson_dir, "lesson.md"), encoding="utf-8").read()
    meta, body = front_matter(text)
    if not KEYS_ANY.search(body) and not meta.get("setup", "").strip():
        return ""
    if entry is None and meta.get("entries", "").split():
        entry = meta["entries"].split()[0]
    setup = " ".join(meta.get("setup", "").split()).replace("{mode}", mode)
    if entry:
        setup = setup.replace("{entry}", ENTRIES[entry])
    blocks, _ = view_blocks(mode_view(body, mode, None, entry))
    lines = [f"setup\t{setup}"] + [f"{bid}\t{own}" for bid, own, _, _, _, _ in blocks if bid != "setup"]
    return "\n".join(lines) + "\n"


class Lesson:
    def __init__(self, d, core):
        self.d = d.rstrip("/")
        self.name = os.path.basename(self.d)
        self.core = core
        self.fail = []
        self.notes = []

    def bad(self, msg):
        if msg not in self.fail:
            self.fail.append(msg)

    def run(self, *cmd, env=None):
        e = dict(os.environ)
        e.update(env or {})
        return subprocess.run(cmd, capture_output=True, text=True, env=e, encoding="utf-8")

    def keyed_x(self, setup, keys):
        """The X line keyrun prints after keys, from a fresh calculator given the setup: (kind, text)."""
        with tempfile.NamedTemporaryFile("w", suffix=".seq", delete=False, encoding="utf-8") as t:
            t.write(f"setup\t{setup}\nW\t{keys}\n")
        try:
            r = self.run(f"{self.core}/build/keyrun", "--sequence", t.name)
        finally:
            os.unlink(t.name)
        # STU's ≈ before X's number (unit 096), kept for the caller: "" for none, None if keyrun printed no XMARK
        self.xmark = next(("" if p[2] == "-" else p[2] for p in (l.split("\t") for l in r.stdout.splitlines())
                           if p[0] == "XMARK" and len(p) == 3 and p[1] == "W"), None)
        for line in r.stdout.splitlines():
            p = line.split("\t")
            if p[0] == "X" and len(p) == 4 and p[1] == "W":
                return p[2], p[3]
        return "none", (r.stdout + r.stderr).strip()[-200:]

    def widget_keyrun(self, body, meta, setup_t, digits):
        """T249 batch 1: each widget's function and readouts keyed on the calculator, in RPN and in algebraic entry,
        each from a fresh calculator (a message carries over to the next line, tutor #20494). The calculator's printed
        X must agree with Python within half a unit in the display's last place, and a shows: line must be that printed
        text exactly (abacus #20484, #20488). A stack widget replays a block in RPN only."""
        import math
        import exprs
        import widgets
        found = list(widgets.WIDGET.finditer(body))
        if not found or digits is None:
            return
        offers_alg = "alg" in lesson_entries(meta, meta.get("modes", "33s 35s STU").split())[0]
        st = " ".join(setup_t.split())
        keyed = 0

        def num(v):                                     # a number as a tree, a negative one typed with +/−
            return ("neg", ("num", -v, exprs.number_keys(-v))) if v < 0 else ("num", v, exprs.number_keys(v))
        for m in found:
            wid, name, text = m.group(1), m.group(2), m.group(3)
            params, shows, marks = {}, {}, {}
            for line in text.splitlines():
                k, _, v = line.strip().partition(":")
                if k.strip() in ("shows", "mark"):
                    sk, _, sv = v.partition("|")
                    (shows if k.strip() == "shows" else marks)[sk.strip()] = sv.strip()
                elif k.strip():
                    params[k.strip()] = v.strip()
            if name == "stack":
                if offers_alg:
                    self.bad(f"widget {wid}: a stack replays RPN only, and this lesson offers algebraic entry")
                continue
            unit = params.get("unit")
            checks = []                                     # (what, tree, shows key or None)
            if name in ("secant-tangent", "riemann"):
                f = exprs.parse(params["f"])
                if name == "secant-tangent":
                    a, h = float(params["a"]), float(params["h"])
                    lo, hi = a - abs(h), a + abs(h)
                    fa, fh = exprs.substitute(f, a), exprs.substitute(f, a + h)
                    checks.append(("the slope at the start h", ("/", ("-", fh, fa), ("num", h, exprs.number_keys(h))), "slope"))
                else:
                    lo, hi = float(params["a"]), float(params["b"])
                    n = int(float(params["n"]))
                    if n <= 60:                             # the total as one keyed sum; past 60 the page keys it
                        w = (hi - lo) / n
                        at = {"right": 1.0, "left": 0.0, "mid": 0.5}[params.get("side", "right")]
                        terms = [exprs.substitute(f, lo + (k + at) * w) for k in range(n)]
                        tot = terms[0]
                        for t in terms[1:]:
                            tot = ("+", tot, t)
                        checks.append(("the total at the start n", ("*", tot, ("num", w, exprs.number_keys(w))), "total"))
                for j in range(5):
                    x = round(lo + (hi - lo) * j / 4, 6)
                    checks.append((f"f at x = {x:g}", exprs.substitute(f, x), None))
            elif name == "unit-circle":
                ang = float(params["angle"])
                arg = ("num", ang, exprs.number_keys(ang)) if ang >= 0 else ("neg", ("num", -ang, exprs.number_keys(-ang)))
                checks += [("cos", ("fn", "cos", arg), "cos"), ("sin", ("fn", "sin", arg), "sin")]
            elif name == "two-points":                  # T249 batch 2: the slope and intercept, as L01 and L03 key them
                x1, y1, x2, y2 = (float(params[k]) for k in ("x1", "y1", "x2", "y2"))
                slope = ("/", ("-", num(y2), num(y1)), ("-", num(x2), num(x1)))
                checks += [("the slope", slope, "slope"),
                           ("the intercept", ("-", num(y1), ("*", slope, num(x1))), "intercept")]
                # dragged to x1's x, the run is 0: the page shows the calculator's message (abacus #21714)
                flat = ("/", ("-", num(y2), num(y1)), ("-", num(x1), num(x1)))
                checks.append(("the slope with x2 dragged to x1", flat, "DIVIDE BY 0"))
            elif name == "compounding":                 # every rung of the ladder; factor at the start rung, and e^rate
                rate, n0 = float(params["rate"]), float(params["n"])
                for n in widgets.load_widgets(os.path.join(os.path.dirname(os.path.abspath(__file__)), "WIDGETS")
                                              )["compounding"]["params"]["n"][1]:
                    tree = ("^", ("+", num(1.0), ("/", num(rate), num(float(n)))), num(float(n)))
                    checks.append((f"the factor at n = {n}", tree, "factor" if float(n) == n0 else None))
                checks.append(("e to the rate", ("fn", "exp", num(rate)), "limit"))
            elif name == "closing-in":                  # every row the taps add, f never at a itself
                f = exprs.parse(params["f"])
                rows = widgets.closing_rows(float(params["a"]), float(params["h"]), float(params["hmin"]),
                                            params.get("side", "both"))
                for j, x in enumerate(rows):
                    checks.append((f"f at the row x = {x:.12g}", exprs.substitute(f, round(x, 12)), "value" if j == 0 else None))
            else:
                continue
            for entry in ("rpn", "alg"):
                if "{entry}" in st:
                    setup = st.replace("{mode}", "STU").replace("{entry}", ENTRIES[entry])
                else:
                    setup = st.replace("{mode}", f"STU BLUE MODE {ENTRIES[entry]}")
                if unit:
                    setup += f" BLUE ∡MODE {'RAD' if unit == 'rad' else 'DEG'}"
                else:                                   # a function of x works in radians, as exprs.value does and
                    setup += " BLUE ∡MODE RAD"          # the page keys it (primer #20518)
                for what, tree, sk in checks:
                    if sk == "DIVIDE BY 0":
                        kind, got = self.keyed_x(setup, exprs.keys(tree, entry))
                        keyed += 1
                        if (kind, got) != ("message", "DIVIDE BY 0"):
                            self.bad(f"widget {wid}: {what} keyed in {entry} gives '{got}' ({kind}), not the message DIVIDE BY 0")
                        continue
                    want = exprs.value(tree, 0.0) if name != "unit-circle" else \
                        getattr(math, tree[1])(math.radians(float(params["angle"])) if unit != "rad" else float(params["angle"]))
                    kind, got = self.keyed_x(setup, exprs.keys(tree, entry))
                    keyed += 1
                    if kind != "value" or not exprs.agrees(got, want, digits):
                        self.bad(f"widget {wid}: {what} keyed in {entry} gives '{got}' ({kind}), Python {exprs.show(want, digits)}")
                    elif sk and sk in shows and shows[sk] != got:
                        self.bad(f"widget {wid}: shows {sk} '{shows[sk]}', but the calculator prints '{got}' ({entry})")
                    elif entry == "rpn" and sk and sk in shows and self.xmark != marks.get(sk, ""):
                        # T249 batch 2 (abacus #21719): the page draws the device's ≈ beside the readout, so the
                        # fence's mark: line must be the mark STU's home draws. It states STU in RPN, the reader's
                        # default: keyed in ALG, primer measured no XMARK at all (#21723), and primer's probe holds
                        # the page's mark to its core in whichever entry the page is in.
                        self.bad(f"widget {wid}: STU draws {repr(self.xmark) if self.xmark else 'no mark'} before {sk} "
                                 f"({entry}), the fence {'≈' if marks.get(sk) else 'no mark'}")
        if keyed:
            self.notes.append(f"widgets: {keyed} readouts keyed on the calculator, rpn and alg, agreeing with Python")

    def run_vectors(self, lines, env=None):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as t:
            t.write("\n".join(lines) + "\n")
        try:
            return self.run(f"{self.core}/build/vectors", t.name, env=env)
        finally:
            os.unlink(t.name)

    def check(self):
        lesson_md = os.path.join(self.d, "lesson.md")
        vec_path = os.path.join(self.d, "vectors.txt")
        fmt_path = os.path.join(self.d, "fmt-vectors.txt")
        for p in (lesson_md, vec_path):
            if not os.path.exists(p):
                self.bad(f"missing {p}")
        if self.fail:
            return
        text = open(lesson_md, encoding="utf-8").read()
        meta, body = front_matter(text)
        # Maths: the spans as written; then every check below reads each one as its plain text (maths_read).
        for p in check_maths(body):
            self.bad(p)
        for p in check_equations(body, meta, self.d):
            self.bad(p)
        for p in plain_powers(body, hand_key(meta, self.d)):
            self.bad(p)
        for p in plain_fences(body):
            self.bad(p)
        for p in check_number_stops(body):
            self.bad(p)
        body = maths_read(body)
        for p in check_block_names(body, {v[0].split("@")[0] for v in read_vectors(vec_path, 4)}):
            self.bad(p)
        for p in check_key_places(body, key_layout(self.core)):
            self.bad(p)
        # A lesson with no device (T65, the computer science course): its own checks, tools/nodevice.py, and the
        # voice rules every lesson keeps. None of the calculator's checks below applies to it.
        if "device" in meta:
            if meta["device"] != "none":
                self.bad(f"front matter `device: {meta['device']}`: the one device a lesson may name is none")
                return
            import nodevice
            probs, notes = nodevice.problems(self.d, meta, body, read_vectors(vec_path, 4), JUDGE_BIN)
            for p in probs:
                self.bad(p)
            self.notes += notes
            self.voice_rules(text, body)
            return
        # Voices: the spans and the same-skeleton proof first; then every check below reads the default voice,
        # which the proof shows has every other voice's examples, quotes and items.
        for p in check_voices(meta, body):
            self.bad(p)
        body_all = body
        voices = lesson_voices(meta)[0]
        if voices != [None]:
            body = voice_view(body, voices[0])
            self.notes.append(f"voices: {' '.join(voices)}, one skeleton")
        for p in check_worked(body, unit_problems(self.d, meta.get("id", "")), unit_checkpoint(self.d, meta.get("id", "")),
                              open(vec_path, encoding="utf-8").read() if os.path.exists(vec_path) else ""):
            self.bad(p)
        for p in check_why(body):
            self.bad(p)
        vectors = read_vectors(vec_path, 4)
        fmts = read_vectors(fmt_path, 6) if os.path.exists(fmt_path) else []

        # A check that checks nothing is not a pass.
        if not vectors:
            self.bad("vectors.txt has no vectors")
        ids = [v[0] for v in vectors]
        for dup in sorted({i for i in ids if ids.count(i) > 1}):
            self.bad(f"vector {dup} appears more than once")
        settings = set()
        for vid, parts, _ in vectors:
            exps = parts[3].split()
            if not exps:
                self.bad(f"{vid}: no expectation")
            if len(exps) > MAX_EXPECT:
                self.bad(f"{vid}: {len(exps)} expectations; the runner keeps {MAX_EXPECT}")
            toks = parts[2].split()
            # Every vector sets its mode and its display, so nothing depends on how the core began.
            if len(toks) < 2 or toks[0] != "MODE33" or not SETTING.match(toks[1]):
                self.bad(f"{vid}: keys must begin MODE33 and a display setting (FIXn, SCIn, ENGn, ALL)")
                continue
            settings.add(toks[1])
            if any(t in ("STU", "ALG", "RPN") or t.startswith("MODE") for t in toks[1:]):
                self.bad(f"{vid}: the mode is set only by the first key")
        modes, why = lesson_modes(meta)
        if why:
            self.bad(why)
        setup_t = " ".join(meta.get("setup", "").split())
        # A lesson with no calculator work has no keys blocks and no setup (Michael on card astro-no-calc, abacus
        # #12844; docs/courses/astronomy-shape.md), and keeps at least one item, the check its route map counts.
        # An item that offers the calculator (calculator: yes) needs the setup even with no keys blocks: the
        # placement file is that case.
        offered = any(re.search(r"^[ \t]*calculator:[ \t]*yes\b", m.group(2), re.M) for m in ITEM_BLOCK.finditer(body))
        no_calc = not KEYS_ANY.search(body) and not offered
        if not setup_t:
            if not no_calc:
                self.bad("front matter has no `setup:` keys (the mode and the display setting, as pressed)")
            elif not ITEM_BLOCK.search(body):
                self.bad("a lesson with no keys blocks keeps at least one item (the route map counts it done by them)")
            elif any(re.search(r"^[ \t]*keys:", m.group(2), re.M) for m in ITEM_BLOCK.finditer(body)):
                self.bad("an item with keys: in a lesson without the calculator: there is no setup to press them from")
        elif no_calc:
            self.bad("front matter has a `setup:` but the lesson has no keys blocks: a lesson without the calculator "
                     "drops the setup")
        elif setup_t.split().count("{mode}") != 1:
            self.bad("the setup must press MODE's soft key as {mode}, once (the page and the checker fill it in)")
        entries, why = lesson_entries(meta, lesson_modes(meta)[0])
        if why:
            self.bad(why)
        st = setup_t.split()
        if not setup_t:
            pass
        elif entries == [None]:
            if "{entry}" in st:
                self.bad("the setup presses {entry}, but the front matter offers no `entries:`")
        elif st.count("{entry}") != 1 or "{mode}" not in st:
            self.bad("the setup must press MODE's soft key as {entry}, once, right after {mode}")
        else:
            # The vectors set the entry right after the mode (variant), so the setup presses it there:
            # the same shift and MODE key again, then {entry}.
            i = st.index("{mode}")
            if i < 2 or st[i + 1:i + 4] != st[i - 2:i] + ["{entry}"]:
                self.bad(f"the setup must press the entry right after the mode, "
                         f"'{' '.join(st[max(i - 2, 0):i])} {{mode}} {' '.join(st[max(i - 2, 0):i])} {{entry}}'")
        for m in FENCE.finditer(body):
            line = m.group(0).strip()           # a fence may be indented (in a list item)
            if "key" in m.group(2).lower() and not KEYS_FENCE.match(line):
                self.bad(f"a fence that looks like keys but is not checked: '{line}'")
        # Widget blocks, drawn by the page (tools/widgets.py; primer #12391): checked once, in no mode or entry.
        if "```widget" in body or 'kind="widget"' in body:
            import widgets
            here = os.path.dirname(os.path.abspath(__file__))
            keys_ids = {k.group(2) for k in KEYS_ANY.finditer(body)}
            fix = re.match(r"FIX\s*(\d+)$", " ".join(meta.get("display", "").split()))
            wbad = widgets.problems(body, widgets.load_widgets(os.path.join(here, "WIDGETS")),
                                    widgets.load_stars(os.path.join(here, "..", "data", "stars.tsv")),
                                    other_ids=keys_ids, keys_ids=keys_ids, digits=int(fix.group(1)) if fix else None,
                                    modes=meta.get("modes", "33s 35s STU").split(),
                                    entries=lesson_entries(meta, meta.get("modes", "33s 35s STU").split())[0])
            for p in wbad:
                self.bad(p)
            if not wbad:
                self.widget_keyrun(body, meta, setup_t, int(fix.group(1)) if fix else None)
        problems = []
        for mode, entry in lesson_pairs(meta):
            mode_view(body, mode, problems, entry)
            vectors_for_mode(vectors, mode, problems, entry)
        for p in dict.fromkeys(problems):
            self.bad(p)
        for p in before_the_core(vectors, parse_items(body), key_words(self.core), meta.get("id") in WORKING_PENDING):
            self.bad(p)
        if self.fail:
            return

        # 2. The displays, once.
        if fmts:
            r = self.run(f"{self.core}/build/fmt_vectors", fmt_path)
            out = r.stdout.strip().splitlines()
            if r.returncode != 0 or not out:
                self.bad(f"display vectors:\n{r.stdout}{r.stderr}")
            else:
                self.notes.append("displays: " + out[-1].split(": ", 1)[-1])
        self.quoted = 0
        self.working_pending = set()
        for mode, entry in lesson_pairs(meta):
            self.check_mode(mode, entry, meta, body, vectors, fmts, settings, setup_t)
        self.notes.append(f"displays quoted: {self.quoted} (all modes)")
        if meta.get("id") in WORKING_PENDING:
            if self.working_pending:
                self.notes.append(f"{len(self.working_pending)} typed answers still without their working (WORKING_PENDING)")
            else:
                self.bad(f"{meta['id']} is in WORKING_PENDING, but every computed answer has its working: take it off")
        if no_calc:
            self.notes.append("no calculator work: no setup, no keys, its items judged in each mode and entry")
        else:
            self.notes.append("worked through in order in each mode" + (" and entry" if entries != [None] else ""))

        # 5. Voice, the front matter included.
        self.voice_rules(text, body_all)

    def voice_rules(self, text, body_all):
        """The rules every lesson keeps, with a device or without: no em-dash, no possessive lesson id."""
        dashes = sum(text.count(d) for d in EM_DASH)
        if dashes:
            self.bad(f"{dashes} em-dash(es) in lesson.md")
        # The page renders a lesson id in prose as its linked title (abacus #5459), so a possessive id
        # ("lim-02's ball") reads as "[Rates of change]'s ball" (primer #5463): name the thing, then the
        # lesson ("the ball from lim-02").
        for pid in sorted(set(re.findall(r"\b([a-z]+-\d{2}[a-z]?)['’]s\b", body_all))):     # straight or curly, in every voice
            self.bad(f"lesson id {pid} written as a possessive ({pid}'s): the page renders it as a title; "
                     f"write 'the … from {pid}'")

    def vectors_in_order(self, found, byid, md, entry, setup, mode):
        """Everything a block's vector names, judged by the firmware's own runner with the keys of every block before
        it pressed first (abacus #31183). The student run compares the stack and what the lesson quotes; a variable
        left wrong shows in neither: rpn-02's V06C put 50 in B while X still held its 30 (agy-xo #31173)."""
        blocks = [f for f in found if f[0] in byid]
        if not blocks:
            return
        extra = [tok for keys, tok in SETUP_EXTRA.items() if setup.endswith(keys)]
        done, prev, lines, bare = [], [], [], set()
        for bid, _, _, _, _, after in blocks:
            parts = variant(byid[bid][1], md, False, entry).split(" | ")
            toks = parts[2].split()
            n = 3 if entry else 2                       # the mode, the entry and the display setting: the setup's
            head = toks[:n] + extra
            if toks[n:n + len(extra)] == extra:
                n += len(extra)
            if after and toks[:len(prev)] != prev:
                self.bad(f"{bid} continues {after}, but its vector does not begin with {after}'s keys ({mode})")
                return
            done = (done or head) + toks[len(prev) if after else n:]
            prev = toks
            # Errors are counted below, block by block. The equations kept and the program's lines are totals that
            # rightly grow through a lesson.
            want = [e for e in parts[3].split() if e != "ERR" and not e.startswith(("%EQN=", "%LINES="))]
            if not want:
                bare.add(bid)
                want = ["X=0"]                          # the runner needs one; what it says of it is not read
            lines.append(" | ".join([bid, "in order", " ".join(done), " ".join(want)]))
        r = self.run_vectors(lines)
        out = r.stdout.splitlines()
        if not out or " vectors, " not in out[-1]:
            self.bad(f"the vectors in order did not run in {mode} mode:\n{r.stdout}{r.stderr}")
            return
        errors = {}
        for line in out[:-1]:
            m = re.match(r"FAIL ([^:]+): (?:(\d+) operation\(s\) returned an error|(.*))$", line)
            if not m:
                self.bad(f"the vectors in order say what this check cannot read ({mode}): {line}")
            elif m.group(2):
                errors[m.group(1)] = int(m.group(2))
            elif m.group(1) not in bare:
                self.bad(f"{m.group(1)}: working through in order, its vector fails: {m.group(3)} ({mode})")
        before = 0
        for bid, _, _, _, _, after in blocks:
            now = errors.get(bid, 0)
            meant = "ERR" in byid[bid][1][3].split()
            if now > before and not meant:
                self.bad(f"{bid}: working through in order, a key is refused that its vector does not expect ({mode})")
            if meant and not after and now == before:
                self.bad(f"{bid}: working through in order, the error its vector expects does not come ({mode})")
            before = now

    def check_mode(self, md, entry, meta, body, all_vectors, fmts, settings, setup_t):
        # md is the mode; `mode` names the mode and entry in messages ("33s", or "STU alg").
        mode = md if entry is None else f"{md} {entry}"
        view = mode_view(body, md, None, entry)
        vectors = vectors_for_mode(all_vectors, md, None, entry)
        ids = [v[0] for v in vectors]
        setup = setup_t.replace("{mode}", md).replace("{entry}", ENTRIES[entry] if entry else "")
        # An ALG result is ANS, shown in X's place; the stack is untouched (firmware 029 rule 6), so
        # its vectors expect N= where an RPN vector expects X=.
        result = "N" if entry == "alg" else "X"

        # 1. The maths, from a fresh core and from a used one.
        for dirty in (False, True):
            r = self.run_vectors([variant(v[1], md, dirty, entry) for v in vectors])
            where = f"{mode} mode, {'a used' if dirty else 'a fresh'} core"
            if r.returncode != 0:
                self.bad(f"vectors in {where}:\n{r.stdout}{r.stderr}")
            elif not dirty:
                last = (r.stdout.strip().splitlines() or ["(no output)"])[-1]
                self.notes.append(f"{mode}: {last.split(': ', 1)[-1]}")

        # 3. The printed keys against the vectors.
        found, chain_problems = view_blocks(view)
        for p in chain_problems:
            self.bad(f"{p} (in {mode})")
        blocks = [(bid, full, s0, e0) for bid, _, full, s0, e0, _ in found]
        own_keys = {bid: own for bid, own, _, _, _, _ in found}
        continued = {after for (_, _, _, _, _, after) in found if after}
        byid = {v[0]: v for v in vectors}
        shown, screen, screen_y, status, graph, drawn, xmark = set(), {}, {}, {}, {}, {}, {}

        def line_says(xline, yline, qkind, text, glass=None):
            # STU draws an STU-stamped equation in 2D (firmware 080): x keeps casim's text, and glass is
            # what is drawn, as text (keyrun's DRAWN line), or None when nothing is. A drawn quote reads
            # it; an equation quoted as its line is wrong wherever the glass draws, even when the two
            # texts agree: X^2 is the line's text and the drawn text, and the glass shows a raised 2.
            if qkind == "drawn":
                return glass is not None and glass == text
            # An expression in X (082) is drawn too: its line, '3×X^2-4', is not what the glass shows.
            if qkind in ("eqn", "value") and glass is not None:
                return False
            # A prompt for a variable (INPUT's or an equation's "X?") takes the Y line (screen.h);
            # STO's "STO _" takes X. Every other kind is the X line.
            if qkind == "prompt":
                return any(k == "prompt" and t.strip() == text for k, t in (xline, yline))
            # TABLE's selected row is on the X line: the variable's value, then the equation's,
            # spaced to the line's width; the prose writes them with single spaces between.
            if qkind == "row":
                return xline[0] == "value" and " ".join(xline[1].split()) == text
            # The algebraic line as typed sits in Y's place above its result (firmware 029, proposal 3),
            # an equation line to keyrun.
            if qkind == "line":
                return yline[0] == "eqn" and yline[1].strip() == text
            # Y's line as the stack shows it (082: an expression in Y is written on one line, in quotes).
            if qkind == "y":
                return yline[0] == "value" and yline[1].strip() == text
            return xline[0] == qkind and xline[1].strip() == text
        for bid, keys, _, _ in blocks:
            if bid == "setup":                  # the setup as printed for the student, {mode} and all
                if keys != setup_t:
                    self.bad(f"the setup block '{keys}' is not the front matter's setup '{setup_t}'")
                continue
            if bid not in byid:
                self.bad(f"keys block {bid} names no vector in {mode} mode")
                continue
            shown.add(bid)
            fd, trace = tempfile.mkstemp(suffix=".trace")
            os.close(fd)
            r = self.run_vectors([variant(byid[bid][1], md, False, entry)], env={"STU_TRACE": trace})
            if r.returncode != 0:
                os.unlink(trace)
                self.bad(f"{bid}: vector fails alone in {mode} mode:\n{r.stdout}")
                continue
            # A block the next one continues may stop at a prompt the continuation answers.
            cont = {"KEYRUN_OPEN_PROMPT": "1"} if bid in continued else {}
            k = self.run(f"{self.core}/build/keyrun", f"{setup} {keys}", trace, env=cont)
            os.unlink(trace)
            if k.returncode != 0:
                self.bad(f"{bid}: printed keys and vector disagree in {mode} mode: "
                         f"{k.stdout.strip()}{k.stderr.strip()}")
                continue
            xl = [l.split("\t") for l in k.stdout.splitlines() if l.startswith("X\t")]
            sl = [l.split("\t", 1)[1] for l in k.stdout.splitlines() if l.startswith("STATUS\t")]
            yl = [l.split("\t") for l in k.stdout.splitlines() if l.startswith("YL\t")]
            if xl and len(xl[0]) == 3:
                screen[bid] = (xl[0][1], xl[0][2])
                screen_y[bid] = (yl[0][1], yl[0][2]) if yl and len(yl[0]) == 3 else ("?", "")
                status[bid] = sl[0].split() if sl else []
                gl = [l.split("\t") for l in k.stdout.splitlines() if l.startswith("GRAPH\t")]
                graph[bid] = dict(zip(GRAPH_KINDS, gl[0][2:8])) if gl and len(gl[0]) == 8 else {}
                dl = [l.split("\t") for l in k.stdout.splitlines() if l.startswith("DRAWN\t")]
                drawn[bid] = dl[0][2] if dl and len(dl[0]) == 3 else None
                ml = [l.split("\t") for l in k.stdout.splitlines() if l.startswith("XMARK\t")]
                xmark[bid] = ml[0][1] if ml and len(ml[0]) == 2 and ml[0][1] != "-" else ""
        # 3b. Items (docs/lesson-format.md, Items): the answer and each slip are vectors of this view;
        # the working printed with an item presses to its answer's ops; each slip's value is not the
        # answer; and nothing shows the answer or a slip before the item asks it. The page reveals an
        # item's working after the attempt, so its vectors need no keys block.
        items = parse_items(view)
        quotes_at = [(q.group(1), q.start()) for q in DISP.finditer(view)]
        placement = meta.get("kind") == "placement"
        for iid, at, fields, slips, problems in items:
            for p in problems:
                self.bad(p)
            # A placement file's items each place a unit (graph.py checks the unit and its topics);
            # elsewhere an item places nothing.
            if placement and not re.fullmatch(r"\d+", fields.get("places", "")):
                self.bad(f"item {iid}: a placement item needs places: and a unit number")
            if not placement and "places" in fields:
                self.bad(f"item {iid}: places: is for placement files (front matter kind: placement)")
            if iid not in byid:
                self.bad(f"item {iid} names no vector in {mode} mode")
                continue
            want = answer_of(byid[iid][1], result)
            if want is None:
                self.bad(f"item {iid}: its vector has no {result}= or {result}# answer in {mode} mode")
                continue
            shown.add(iid)
            for sid, name, _ in slips:
                if sid not in byid:
                    self.bad(f"item {iid}: slip {sid} names no vector in {mode} mode")
                    continue
                shown.add(sid)
                got = answer_of(byid[sid][1], result)
                if got is None or got[0] != "exact":
                    self.bad(f"item {iid}: slip {sid} needs an exact {result}= value")
                    continue
                v = got[1]
                same = v == want[1] if want[0] == "exact" else abs(v - want[1]) <= want[2]
                if same:
                    self.bad(f"item {iid}: slip {sid} ({name}) gives the answer itself, {v} ({mode})")
            # A computed typed answer has its working on the core, vector <ID>W, whose answer is the typed
            # one: a wrong typed answer then fails here and not only in a reader's eye (abacus #6439).
            wid = iid + "W"
            working = []
            if fields.get("answer") == "type" and fields.get("working") != "none":
                if wid in byid:
                    working = [wid]
                    shown.add(wid)
                    got = answer_of(byid[wid][1], result)
                    if got is None:
                        same = False
                    elif want[0] == "exact":
                        same = got[0] == "exact" and got[1] == want[1]
                    else:
                        same = abs(got[1] - want[1]) <= want[2]
                    if not same:
                        self.bad(f"item {iid}: its working {wid} gives {got[1] if got else 'no answer'}, not the "
                                 f"typed answer {want[1]} ({mode})")
                elif meta.get("id") in WORKING_PENDING:
                    self.working_pending.add(iid)
                else:
                    self.bad(f"item {iid}: a computed answer needs its working, vector {wid}, made by the core "
                             f"(or working: none, for a count or a concept) ({mode})")
            elif fields.get("working") == "none" and wid in byid:
                self.bad(f"item {iid}: working: none, but vector {wid} is there as its working ({mode})")
            for name in [iid] + working + [s[0] for s in slips]:
                if any(b[0] == name and b[2] < at for b in blocks) or any(v == name and p < at for v, p in quotes_at):
                    self.bad(f"item {iid}: {name} is shown before the item asks it ({mode})")
            if fields.get("keys"):
                keys = " ".join(fields["keys"].split())
                fd, trace = tempfile.mkstemp(suffix=".trace")
                os.close(fd)
                r = self.run_vectors([variant(byid[iid][1], md, False, entry)], env={"STU_TRACE": trace})
                if r.returncode != 0:
                    os.unlink(trace)
                    self.bad(f"item {iid}: vector fails alone in {mode} mode:\n{r.stdout}")
                    continue
                k = self.run(f"{self.core}/build/keyrun", f"{setup} {keys}", trace)
                os.unlink(trace)
                if k.returncode != 0:
                    self.bad(f"item {iid}: its keys and vector disagree in {mode} mode: "
                             f"{k.stdout.strip()}{k.stderr.strip()}")
        for vid in ids:
            if vid not in shown:
                self.bad(f"vector {vid} is shown by no keys block in {mode} mode")
        self.notes.append(f"{mode} keys: {len(blocks)} blocks, {len(shown)} of {len(ids)} vectors shown"
                          + (f", {len(items)} items" if items else ""))

        # 4. Quoted displays: beside their example, on the device's screen, verified by the formatter.
        fmt_scoped = {}
        for fid, fparts, _ in fmts:
            base, ms, es, _ = split_scope(fid)
            fmt_scoped.setdefault(base, []).append((ms, es, fparts))

        def spelled(tok):                       # FIX4 -> "FIX 4", the display vectors' form
            m = SETTING.match(tok)
            return f"{m.group(1)} {m.group(2)}" if m.group(1) else "ALL"

        # Every vector starts at the setup's setting; a lesson may change it within an example
        # (rpn-03 does), and a quoted display is judged at the setting its own example ends in.
        if len(settings) > 1:
            self.bad(f"the vectors start at {len(settings)} display settings; the setup sets one")
        want = spelled(sorted(settings)[0]) if settings else ""
        if meta.get("display") and meta["display"] != want:
            self.bad(f"front matter `display: {meta['display']}`, but the vectors set {want}")

        def final_setting(toks):
            # FDISP toggles Fraction display on and off; choosing FIX, SCI, ENG or ALL turns it off
            # (unit 007). The maximum denominator and the format are left at their defaults, so a
            # vector that changes them cannot have its display judged here.
            setting, frac = None, False
            for t in toks:
                if SETTING.match(t):
                    setting, frac = spelled(t), False
                elif t == "FDISP":
                    frac = not frac
                elif t in FRAC_SETTINGS:
                    return None
            return "FRAC 4095 P" if frac else setting

        ends_at = {v[0]: final_setting(v[1][2].split()) for v in vectors}
        quotes = list(DISP.finditer(view))
        self.quoted += len(quotes)
        if view.count("<disp") - len(WIDGET_DISP.findall(view)) != len(quotes):
            self.bad(f"{view.count('<disp')} <disp tags, {len(quotes)} of the checked form <disp v=\"ID\">text</disp>")
        for q in quotes:
            vid, qkind, shown_text = q.group(1), q.group(2) or "value", q.group(3)
            before = [b for b in blocks if b[3] <= q.start() and b[0] != "setup"]
            if not before or before[-1][0] != vid:
                self.bad(f'<disp v="{vid}"> is not under its own example '
                         f'(it follows {before[-1][0] if before else "no example"}) in {mode} mode')
            if qkind == "status":
                # An annunciator (the fraction indicator, RAD, ...): a token of the status band.
                if shown_text not in status.get(vid, []):
                    self.bad(f"{vid}: the status band shows {status.get(vid, [])}, without '{shown_text}' ({mode})")
                continue
            if qkind in GRAPH_KINDS:
                got = graph.get(vid, {}).get(qkind)
                if got != shown_text:
                    self.bad(f"{vid}: the graph's {qkind} shows '{got if got is not None else '(no graph)'}', "
                             f"the prose '{shown_text}' ({mode})")
                continue
            if qkind != "value":
                # A VIEW's "B=49.75" is no value the formatter's vectors cover: the device's own
                # screen line is the check, kind and text both.
                kind, stext = screen.get(vid, ("?", ""))
                if not line_says((kind, stext), screen_y.get(vid, ("?", "")), qkind, shown_text, drawn.get(vid)):
                    where = "X line"
                    if qkind in ("line", "y"):          # the algebraic line, or Y: say what is there
                        kind, stext = screen_y.get(vid, ("?", ""))
                        where = "line above X"
                    elif qkind in ("eqn", "drawn") and drawn.get(vid) is not None:
                        kind, stext, where = "drawn", drawn[vid], "glass"
                    self.bad(f"{vid}: the device's {where} shows '{stext}' ({kind}), the prose '{shown_text}' ({qkind}) ({mode})")
                continue
            # A quote that differs by mode or entry (33s's real part against 35s's a i b) has its own
            # display vector, D-ID@mode (or @entry, or both), as a vector has ID@modes; the narrowest
            # that fits serves, else the one display vector D-ID.
            f = pick(fmt_scoped.get("D-" + vid, []), md, entry, f"display vector D-{vid}", None)
            if not f:
                self.bad(f'<disp v="{vid}"> has no display vector D-{vid}')
                continue
            # A fraction's text may end in its accuracy indicator (" v" below, " ^" above), which the
            # device draws in the status band, not on the X line: the prose quotes the X line, and
            # the status band must carry the matching arrow, or none when the fraction is exact.
            ftext, ind = f[5], ""
            if f[3].startswith("FRAC") and ftext.endswith((" v", " ^")):
                ftext, ind = ftext[:-2], ftext[-1]
            # Unit 096 (look A): STU's home draws ≈ before X's number when the value is rounded or the display
            # drops a nonzero digit of it, kept apart from X's text (screen.h xmark). A quote writes it as drawn,
            # "≈0.3333", and is judged on the mark (keyrun's XMARK line) and on the number after it.
            qmark = "≈" if shown_text.startswith("≈") else ""
            if qmark != xmark.get(vid, ""):
                self.bad(f"D-{vid}: the device draws {'≈' if xmark.get(vid) else 'no mark'} before X's number, "
                         f"the prose {'≈' if qmark else 'no mark'} ({mode})")
            shown_text = shown_text[len(qmark):]
            if ftext != shown_text:
                self.bad(f"D-{vid}: the prose shows '{shown_text}', the display vector '{f[5]}'")
            if f[3].startswith("FRAC"):
                arrows = [a for a in ("▼", "▲") if a in status.get(vid, [])]
                need = {"v": ["▼"], "^": ["▲"], "": []}[ind]
                if arrows != need:
                    self.bad(f"D-{vid}: the display vector's indicator is '{ind or 'none'}', the status band has {arrows or 'none'}")
            if f[3] != ends_at.get(vid, want):
                self.bad(f"D-{vid}: display vector at '{f[3]}', vector {vid} ends at '{ends_at.get(vid, want)}'")
            # The device formats X at 21 cells (firmware/screen.c FMT_WIDTH, "ours, v0"); the display
            # runner's default is 22, which agrees for short values only. The screen-line comparison
            # below is the backstop if FMT_WIDTH changes.
            if f[4] not in ("", DEVICE_WIDTH):
                self.bad(f"D-{vid}: display options '{f[4]}'; a quoted display uses the device's ('{DEVICE_WIDTH}' or none)")
            v = byid.get(vid)
            xs = re.findall(r"(?:^|\s)%s=(\S+)" % result, v[1][3]) if v else []
            if not xs or xs[-1] != f[2]:
                self.bad(f"D-{vid}: value {f[2]} is not vector {vid}'s exact {result} result ({xs[-1] if xs else 'none'})")
            kind, stext = screen.get(vid, ("?", ""))
            if kind != "value" or stext.strip() != shown_text:
                self.bad(f"D-{vid}: the device's X line shows '{stext}' ({kind}), the prose '{shown_text}' ({mode})")
        # A sentence that says what the screen shows, with a number in the display's own form
        # (FIX n places) outside a tag, is a display claim nothing checked. A number given as an
        # input ("a 7.25 item") is not a claim about the screen, so only such sentences count.
        m = SETTING.match(sorted(settings)[0]) if settings else None
        if m and m.group(1) == "FIX" and int(m.group(2)) > 0:
            # a widget fence's shows: lines are its readouts, keyed on the calculator by widget_keyrun (T249)
            prose = WIDGET_DISP.sub("", DISP.sub("", KEYS_BLOCK.sub("", WIDGET_FENCE_BLOCK.sub("", view))))
            fixed = re.compile(r"(?<![\d.])-?\d+\.\d{%d}(?!\d|\.\d)" % int(m.group(2)))
            for sentence in re.split(r"(?<=[.!?:])\s+", prose):
                if SHOWS.search(sentence):
                    for n in fixed.findall(sentence):
                        self.bad(f"'{n}' looks like a display at {want} but is not in a <disp> tag")

        # 6. A student working through: the setup once, then every block in lesson order on ONE
        # device, nothing reset between them. Each example above is judged from the setup; a student
        # carries whatever the last example left (a display setting, Fraction display, a number still
        # being typed), so every quoted display must also be what that student sees.
        seq = student_sequence(self.d, md, entry)
        if not seq:                             # a lesson without the calculator: nothing to press in order
            return
        with tempfile.NamedTemporaryFile("w", suffix=".seq", delete=False, encoding="utf-8") as t:
            t.write(seq)
        r = self.run(f"{self.core}/build/keyrun", "--sequence", t.name)
        os.unlink(t.name)
        seq_x, seq_y, seq_st, seq_val, seq_graph, seq_drawn, seq_expr = {}, {}, {}, {}, {}, {}, {}
        seq_mark = {}
        for l in r.stdout.splitlines():
            p = l.split("\t")
            if p[0] == "XMARK" and len(p) == 3:
                seq_mark[p[1]] = "" if p[2] == "-" else p[2]
            elif p[0] == "DRAWN" and len(p) == 3:
                seq_drawn[p[1]] = p[2]
            elif p[0] == "EXPR" and len(p) == 6:
                seq_expr[p[1]] = dict(zip("XYZT", p[2:6]))
            elif p[0] == "X" and len(p) == 4:
                seq_x[p[1]] = (p[2], p[3])
            elif p[0] == "YL" and len(p) == 4:
                seq_y[p[1]] = (p[2], p[3])
            elif p[0] == "STATUS" and len(p) == 3:
                seq_st[p[1]] = p[2].split()
            elif p[0] == "VAL" and len(p) == 6:
                seq_val[p[1]] = dict(zip("XYZT", p[2:6]))
            elif p[0] == "GRAPH" and len(p) == 8:
                seq_graph[p[1]] = dict(zip(GRAPH_KINDS, p[2:8]))
        if r.returncode != 0:
            self.bad(f"a student working through in {mode} mode cannot press the keys in order: {r.stdout.strip()}")
        # A block that starts typing while the block before it left a number open joins the two: 5 and then 0 is 50.
        for (pid, _, _, _, _, _), (bid, own, _, _, _, after) in zip(found, found[1:]):
            if not after and types_on(seq_x.get(pid, ("", "")), seq_y.get(pid, ("", "")), own):
                self.bad(f"{bid} starts by typing {own.split()[0]}, but {pid} ends with a number still open: "
                         f"worked in order, the two join ({mode})")
        self.vectors_in_order(found, byid, md, entry, setup, mode)
        # Every example's exact X, Y, Z and T expectations, not only the quoted displays: the
        # prose says "X holds 23" and "Y holds 2" too.
        for bid, _, _, _ in blocks:
            if bid not in byid or bid not in seq_val:
                continue
            for level, want_v in re.findall(r"(?:^|\s)([XYZT])=(\S+)", byid[bid][1][3]):
                got = seq_val[bid].get(level, "")
                if not level_same(got, want_v):
                    self.bad(f"{bid}: working through in order, {level} holds {got or '(not a real)'}, "
                             f"the vector says {want_v} ({mode})")
            # An expression (082) has no number: the vector names its text, and X's drawn form, as the firmware's
            # runner reads them (none for a number or for nothing drawn, blanks written _).
            for level, what, want_v in re.findall(r"(?:^|\s)%([XY])(EXPR|DRAWN)=(\S+)", byid[bid][1][3]):
                if what == "EXPR":
                    got = seq_expr.get(bid, {}).get(level, "none")
                else:
                    got = seq_drawn.get(bid, "none")
                got = got.replace(" ", "_")
                if got != want_v:
                    self.bad(f"{bid}: working through in order, {level}'s {'expression' if what == 'EXPR' else 'drawn form'} "
                             f"is {got}, the vector says {want_v} ({mode})")
        for q in quotes:
            vid, qkind, shown_text = q.group(1), q.group(2) or "value", q.group(3)
            if qkind == "status":
                if shown_text not in seq_st.get(vid, []):
                    self.bad(f"{vid}: working through in order, the status band shows {seq_st.get(vid, [])}, "
                             f"without '{shown_text}' ({mode})")
                continue
            if qkind in GRAPH_KINDS:
                got = seq_graph.get(vid, {}).get(qkind)
                if got != shown_text:
                    self.bad(f"{vid}: working through in order, the graph's {qkind} shows "
                             f"'{got if got is not None else '(no graph)'}', the prose '{shown_text}' ({mode})")
                continue
            if qkind == "value":
                # Unit 096: the mark as this student sees it (a carried display setting can change it).
                qmark = "≈" if shown_text.startswith("≈") else ""
                if qmark != seq_mark.get(vid, ""):
                    self.bad(f"{vid}: working through in order, the device draws "
                             f"{'≈' if seq_mark.get(vid) else 'no mark'} before X's number, "
                             f"the prose {'≈' if qmark else 'no mark'} ({mode})")
                shown_text = shown_text[len(qmark):]
            kind, stext = seq_x.get(vid, ("?", ""))
            if not line_says((kind, stext), seq_y.get(vid, ("?", "")), qkind, shown_text, seq_drawn.get(vid)):
                where = "X"
                if qkind in ("line", "y"):
                    kind, stext = seq_y.get(vid, ("?", ""))
                    where = "the line above X"
                elif qkind in ("eqn", "drawn", "value") and vid in seq_drawn:
                    kind, stext, where = "drawn", seq_drawn[vid], "the glass"
                self.bad(f"{vid}: working through in order, {where} shows '{stext}' ({kind}), the prose '{shown_text}' ({mode})")


def types_on(xline, yline, keys):
    """Would these keys go on typing the number (or the algebraic line) the screen still has open? xline and yline
    are keyrun's (kind, text) of X's line and the line above it."""
    first = keys.split()[0] if keys.split() else ""
    typing = first[:1] in tuple("0123456789.") or first in ("E", "+/−", "←")
    open_line = yline[0] == "eqn" and yline[1].endswith("_") and yline[1].strip() != "_"
    return typing and (xline[0] == "entry" or open_line)


def level_same(got, want):
    """One stack level as keyrun reports it against a vector's expectation, both as exact text. A complex value is
    its two parts joined by "i"; a vector is its elements in brackets, "[3,-4]" (T364). Each part or element must be
    equal by value, and the shapes must match, so a real never passes for a complex or a vector, nor a vector for
    one of another length."""
    gv, wv = got.startswith("["), want.startswith("[")
    if gv != wv:
        return False
    try:
        if wv:
            if not (got.endswith("]") and want.endswith("]")):
                return False
            gp, wp = got[1:-1].split(","), want[1:-1].split(",")
        else:
            gp, wp = got.split("i"), want.split("i")
        return len(gp) == len(wp) and all(Decimal(g) == Decimal(w) for g, w in zip(gp, wp))
    except InvalidOperation:
        return False


# level_same's cases, written by hand (got, want, same?): `check.py --selftest-levels`, in make controls.
LEVEL_CASES = [
    ("12", "12", True), ("12.0", "12", True), ("1.2E+1", "12", True), ("12", "13", False),
    ("", "12", False), ("3i4", "3i4", True), ("3i4", "3", False), ("3", "3i0", False), ("3i4", "3i5", False),
    ("[3,4]", "[3,4]", True), ("[3,-4]", "[3,-4]", True), ("[3.00,4]", "[3,4]", True), ("[5]", "[5]", True),
    ("[2,-3,6]", "[2,-3,6]", True), ("[3,4]", "[3,5]", False), ("[3,4]", "[4,3]", False),
    ("[3,4]", "[3,4,0]", False), ("[3,4,0]", "[3,4]", False), ("[5]", "5", False), ("5", "[5]", False),
    ("", "[3,4]", False), ("[3,4]", "3i4", False), ("[3,4", "[3,4]", False), ("[3,,4]", "[3,4]", False),
]


def selftest_levels():
    bad = [(g, w, s) for g, w, s in LEVEL_CASES if level_same(g, w) != s]
    for g, w, s in bad:
        print(f"level_same({g!r}, {w!r}) should be {s}")
    print(f"levels: {len(LEVEL_CASES) - len(bad)}/{len(LEVEL_CASES)} cases as written")
    return 1 if bad else 0


def main():
    if sys.argv[1:] == ["--selftest-levels"]:
        return selftest_levels()
    ap = argparse.ArgumentParser()
    ap.add_argument("--core", required=True)
    ap.add_argument("lessons", nargs="*")
    a = ap.parse_args()
    if not a.lessons:
        print("check: no lessons")
        return 1
    failed = 0
    for d in a.lessons:
        L = Lesson(d, a.core)
        try:
            L.check()
        except (ValueError, OSError) as e:
            L.bad(f"{type(e).__name__}: {e}")
        status = "FAIL" if L.fail else "ok"
        print(f"{status:4} {L.name}: " + "; ".join(L.notes))
        for f in L.fail:
            print("     " + f.replace("\n", "\n     "))
        failed += bool(L.fail)
    print(f"{len(a.lessons) - failed}/{len(a.lessons)} lessons pass")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
