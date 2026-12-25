"""unit_vectors.py: writes a unit's vectors.txt and fmt-vectors.txt from the lessons' own keys blocks and a table of values worked out by
hand (docs/evidence/pre-algebra-unit-7.py holds one). A value never comes from the keys; make check runs the keys on the core and
compares. run(unit, examples, items) writes; `--check` on the command line compares and writes nothing."""
import glob
import os
import re
import sys
from decimal import ROUND_HALF_EVEN, ROUND_HALF_UP, Context, Decimal
from fractions import Fraction as F

C34 = Context(prec=34, rounding=ROUND_HALF_EVEN)
OPS = {"×": "*", "÷": "/", "−": "-", "+/−": "CHS", "▶": ">", "▲": "HUP", "√x": "SQRT", "1/x": "INV"}
OPENS = {"()": "(", "PCT": "%(", "PCTCHG": "%CHG(", "SQRT": "SQRT(", "INV": "INV("}     # each opens a bracket in the line
BLOCK = re.compile(r"^[ \t]*```keys (\S+)((?: [a-z]+=\S+)*)\n(.*?)^[ \t]*```", re.M | re.S)
QUOTE = re.compile(r'<disp v="(\w+)"(?: e="(\w+)")?(?: kind="message")?>([^<]*)</disp>')


def kept(x):
    """The number the calculator keeps: x at 34 significant digits, half even."""
    x = F(x)
    return C34.divide(Decimal(x.numerator), Decimal(x.denominator))


def shown(v, setting):
    """The display text: FIX rounds the size half up; FRAC gives the whole number and the fraction, the nearest bottom up to 4095."""
    if setting == "ALL":        # every digit; only for a number short enough to show whole
        assert len(num(v)) <= 20, v
        return num(v)
    if setting.startswith("FIX"):
        s = f"{abs(v).quantize(Decimal(1).scaleb(-int(setting[4:])), ROUND_HALF_UP):,f}"
        return ("-" if v < 0 and re.search("[1-9]", s) else "") + s
    q = F(v)
    near = q.limit_denominator(4095)
    w, r = divmod(near, 1)
    return (f"{w} {r.numerator}/{r.denominator}" if r else f"{w}") + ("" if near == q else " v" if q < near else " ^")


def tokens(keys):
    keys = " ".join(keys.split()).replace("BLUE →FRAC", "FDISP").replace("GOLD ,", ",")
    keys = keys.replace("GOLD %", "PCT").replace("BLUE %CHG", "PCTCHG")
    keys = re.sub(r"GOLD DISP FIX (\d)", r"FIX\1", keys)
    keys = re.sub(r"\b(STO|RCL) ([A-Z])\b", r"\1:\2", keys.replace("GOLD DISP ALL", "ALL"))
    return " ".join(OPS.get(k, k) for k in keys.split())


def line(toks):
    """The algebraic line as the core writes it: what was typed for the last ENTER, ANS first if it opens with a sign. HUP
    (▲) goes back one line, and ENTER there takes that line up again, for the next ENTER to work out."""
    runs, run, back = [], [], 0
    for t in toks.split():
        if t == "HUP":
            assert not run, "▲ with a line half typed"
            back += 1
        elif t == "ENTER" and back:
            run, back = list(runs[-back]), 0
        elif t == "ENTER":
            runs.append(run)
            run = []
        elif t.startswith("STO:"):      # the number before it is a line of its own
            runs.append(run)
            run = []
        elif not t.startswith("FIX") and t not in ("FDISP", "C", "ALL"):
            run.append(t)
    out, shut = [], 0
    for t in runs[-1]:
        if t == "CHS":
            out[-1] = "-" + out[-1]
        elif t in OPENS:
            out.append(OPENS[t])
            shut += 1
        elif t == ">":
            out.append(")")
            shut -= 1
        else:
            out.append({"*": "×", "/": "÷"}.get(t, t.removeprefix("RCL:")))
    return ("ANS" if out[0] in "×÷+-" else "") + "".join(out) + ")" * shut


def num(v):
    return f"{C34.normalize(kept(v)):f}"


def build(unit, lid, examples, items):
    d = glob.glob(f"lessons/{lid}-*/")[0].replace(os.sep, "/")
    text = open(d + "lesson.md", encoding="utf-8").read()
    start = "FIX2" if "\ndisplay: FIX 2\n" in text else "FIX4"
    title = re.search(r"^title: (.*)$", text, re.M).group(1)
    script = os.path.basename(sys.argv[0])
    vec = [f"# {lid} {title} ({unit}): ID@alg is the expression line (the result is ANS, N=; %LINE= the line as the",
           f"# core writes it), ID@rpn the stack. Written by docs/evidence/{script}, which works each value out by hand."]
    full, seen, disp, refused = {}, [], [], set()
    for bid, attrs, keys in BLOCK.findall(text):
        if bid == "setup":
            continue
        a = dict(x.split("=") for x in attrs.split())
        for e in ([a["entry"]] if "entry" in a else ["alg", "rpn"]):
            full[bid, e] = (full[a["after"], e] + " " if "after" in a else "") + tokens(keys)
        if bid not in seen:
            seen.append(bid)
    assert set(seen) == set(examples), (lid, set(seen) ^ set(examples))
    for bid in seen:
        note, v = examples[bid]
        k = full[bid, "alg"]
        quotes = [(e, q) for w, e, q in QUOTE.findall(text) if w == bid]
        assert quotes, (lid, bid, "is quoted nowhere")
        if isinstance(v, str):      # a message: the calculator gives no answer
            assert {q for e, q in quotes} == {v}, (lid, bid, quotes)
            vec += [f"{bid}@{e} | {note} | MODE33 {start} {full[bid, e]} | ERR" for e in ("alg", "rpn") if (bid, e) in full]
            refused |= {full[bid, e] for e in ("alg", "rpn") if (bid, e) in full}
            continue
        err = {e: "ERR " if any(full[bid, e].startswith(r + " ") for r in refused) else "" for e in ("alg", "rpn")}
        vec += [f"{bid}@alg | {note} | MODE33 {start} {k} | {err['alg']}N={num(v)} %LINE={line(k)}",
                f"{bid}@rpn | {note} | MODE33 {start} {full[bid, 'rpn']} | {err['rpn']}X={num(v)}"]
        setting = before = f"FIX {start[3]}"
        for t in k.split():
            if t.startswith("FIX"):
                setting = before = f"FIX {t[3:]}"
            elif t == "ALL":
                setting = before = t
            elif t == "FDISP":
                setting = before if setting.startswith("FRAC") else "FRAC 4095 P"
        want = shown(kept(v), setting)
        disp.append(f"D-{bid} | after {bid} | {num(v)} | {setting} | w=21 | {want}")
        for e, q in quotes:
            assert q.lstrip("≈") == want.rstrip(" v^"), (lid, bid, e, q, want)
    vec.append("# Items: each answer typed, its working, and the slips'.")
    ids = set(re.findall(r"```item (\S+)", text)) | set(re.findall(r"^slip: (\S+)", text, re.M))
    made = {i[0] for i in items}
    assert ids == {i for i in made if not i.endswith("W")}, (lid, ids ^ made)
    for iid, note, alg, rpn, v in items:
        end = "" if set(rpn) & set("+-*/") or "CHS" in rpn else " ENTER"
        vec += [f"{iid}@alg | {note} | MODE33 {start} {alg} ENTER | N={num(v)} %LINE={line(alg + ' ENTER')}",
                f"{iid}@rpn | {note} | MODE33 {start} {rpn}{end} | X={num(v)}"]
    fmt = [f"# {lid} display vectors: D-ID is what X shows after vector ID, the same in both entries (a trailing v is the arrow ▼)."] + disp
    return d, "\n".join(vec) + "\n", "\n".join(fmt) + "\n"


def run(unit, examples, items):
    sys.stdout.reconfigure(encoding="utf-8")
    bad = 0
    for lid in examples:
        if not glob.glob(f"lessons/{lid}-*/"):
            print("not here yet:", lid)
            continue
        d, vec, fmt = build(unit, lid, examples[lid], items[lid])
        for name, new in (("vectors.txt", vec), ("fmt-vectors.txt", fmt)):
            if "--check" in sys.argv:
                same = os.path.exists(d + name) and open(d + name, encoding="utf-8").read() == new
                bad += not same
                print("ok  " if same else "STALE", d + name)
            else:
                open(d + name, "w", encoding="utf-8", newline="\n").write(new)
                print("wrote", d + name, new.count("\n"), "lines")
    sys.exit(1 if bad else 0)
