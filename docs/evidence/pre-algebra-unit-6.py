"""pre-algebra-unit-6.py: writes vectors.txt and fmt-vectors.txt for dec-01, dec-02, rate-01 and mean-01 (run it from the
repository's root; `--check` compares and writes nothing). The keys come from each lesson's own keys blocks, so the oracle is the
VALUE beside each ID: worked out here in exact fractions from the hand method the lesson teaches, never from the keys. make check
then runs the keys on the core and compares them with it. Items have no keys on the page, so theirs are written out below."""
import glob
import os
import re
import sys
from decimal import ROUND_HALF_EVEN, ROUND_HALF_UP, Context, Decimal
from fractions import Fraction as F

sys.stdout.reconfigure(encoding="utf-8")
C34 = Context(prec=34, rounding=ROUND_HALF_EVEN)


def kept(x):
    """The number the calculator keeps: x at 34 significant digits, half even."""
    x = F(x)
    return C34.divide(Decimal(x.numerator), Decimal(x.denominator))


def shown(v, setting):
    """The display text: FIX rounds the size half up (measured on the core, 26 numbers and four ways in); FRAC gives the whole
    number and the fraction, exact, or the nearest bottom up to 4095 with the arrow."""
    if setting.startswith("FIX"):
        s = f"{abs(v).quantize(Decimal(1).scaleb(-int(setting[4:])), ROUND_HALF_UP):,f}"
        return ("-" if v < 0 and re.search("[1-9]", s) else "") + s
    q = F(v)
    near = q.limit_denominator(4095)
    w, r = divmod(near, 1)
    arrow = "" if near == q else " v" if q < near else " ^"
    return (f"{w} {r.numerator}/{r.denominator}" if r else f"{w}") + arrow


third = F(kept(F(1, 3)))
# ID: (note, the value by hand)
EXAMPLES = {
    "dec-01": {
        "A01": ("2.4 kg less 2.35 kg, in hundredths", F(240 - 235, 100)), "B01": ("the two bags together", F(235 + 240, 100)),
        "B02": ("six bags of 24 tenths", F(24 * 6, 10)), "C01": ("2.35 is 2 and 7/20", 2 + F(7, 20)),
        "C02": ("fraction display off again", 2 + F(7, 20)), "D01": ("3/8: 3 tenths, 7 hundredths, 5 thousandths", F(3, 10) + F(7, 100) + F(5, 1000)),
        "E01": ("exercise 1: 0.45 is 9/20", F(9, 20)), "E01B": ("and fraction display off", F(9, 20)), "E02": ("exercise 2: 13/20", F(65, 100)),
        "E03": ("exercise 3: 0.56 less 0.506, in thousandths", F(560 - 506, 1000)), "E04": ("exercise 4: 17 tenths times 5", F(85, 10))},
    "dec-02": {
        "A01": ("1/3 at FIX 2", F(1, 3)), "A02": ("2/3 at FIX 2", F(2, 3)), "A03": ("halfway: 0.125", F(1, 8)), "A04": ("the carry: 3.996", F(3996, 1000)),
        "B01": ("1.449 at FIX 1", F(1449, 1000)), "C01": ("-2.5 at FIX 0", F(-5, 2)), "D01": ("0.125 at FIX 2", F(1, 8)), "D02": ("times 8 is exactly 1", F(1)),
        "D03": ("the rounded 0.13 times 8", F(13 * 8, 100)), "D04": ("3 times the 34 threes kept for 1/3", 3 * third), "D05": ("0.33 times 3", F(99, 100)),
        "D06": ("1/3 with fraction display: a hair below", F(1, 3)), "D07": ("0.33 is exactly 33/100", F(33, 100)), "D08": ("back to FIX 4", F(33, 100)),
        "E01": ("exercise 1: 5/6", F(5, 6)), "E02": ("exercise 2: 2.0951 to two places", F(20951, 10000)), "E02B": ("and to one place", F(20951, 10000)),
        "E03": ("exercise 3: -0.75 to one place", F(-3, 4)), "E04": ("exercise 4: 0.67 times 3", F(201, 100)), "E05": ("back to FIX 4", F(201, 100))},
    "rate-01": {
        "A01": ("8 to 20 is 2 to 5", F(2, 5)), "A02": ("the same as a decimal", F(2, 5)), "B01": ("water for 35 cups of flour: 7 times 2", F(7 * 2)),
        "C01": ("30 coins for 12 kg", 2 + F(6, 12)), "C02": ("46 coins for 20 kg", 2 + F(6, 20)), "C03": ("kilograms for one coin, the first sack", F(2, 5)),
        "C04": ("and the second", F(10, 23)), "D01": ("45 kg in 6 minutes, for one minute", 7 + F(3, 6)), "D02": ("in 8 minutes: 75 tenths times 8", F(600, 10)),
        "E01": ("exercise 1: 18 to 24 is 3 to 4", F(3, 4)), "E01B": ("and fraction display off", F(3, 4)), "E02": ("exercise 2: 33 coins for 15 kg", 2 + F(3, 15)),
        "E02B": ("and 18 coins for 8 kg", 2 + F(2, 8)), "E03": ("exercise 3: 45 tenths times 10", F(450, 10))},
    "mean-01": {
        "A01": ("the four days together", F(26)), "A02": ("shared among 4 days", 6 + F(2, 4)), "A03": ("the slip: only the 9 divided", 17 + 2 + F(1, 4)),
        "B01": ("five days, one of them 0", 5 + F(1, 5)), "C01": ("one big day: 46 among 4", 11 + F(2, 4)), "D01": ("the total for 6 days: 65 tenths times 6", F(390, 10)),
        "D02": ("the missing day: 35 less 27", F(35 - 27)), "E01": ("exercise 1: 56 among 4", F(14)), "E02": ("exercise 2: 4.5 + 3 + 7.5 among 5", F(15, 5)),
        "E03": ("exercise 3: 32 less 21", F(32 - 21))},
}
# ID: (note, ALG tokens, RPN tokens, the value by hand)
ITEMS = {
    "dec-01": [
        ("DC1F1", "from before: the 2 in 5280, typed", "200", "200", 200), ("DC1F1W", "its working: 2 hundreds", "2 * 100", "2 ENTER 100 *", 200),
        ("DC1F1A", "slip: the digit itself", "2", "2", 2),
        ("DC1F2", "from before: the bottom of 14/20 in simplest form, typed", "10", "10", 10), ("DC1F2W", "its working: 20 / 2", "20 / 2", "20 ENTER 2 /", 10),
        ("DC1F2A", "slip: the top, 14 / 2", "14 / 2", "14 ENTER 2 /", 7),
        ("DC1T1", "twin of A01: 3.7 is more than 3.65, typed", "3.7", "3.7", F(37, 10)), ("DC1T1A", "slip: the longer one", "3.65", "3.65", F(365, 100)),
        ("DC1T2", "twin of D01: 5/8, typed", "0.625", "0.625", F(6, 10) + F(2, 100) + F(5, 1000)), ("DC1T2W", "its working: 5 / 8", "5 / 8", "5 ENTER 8 /", F(5, 8)),
        ("DC1T2A", "slip: 8 / 5", "8 / 5", "8 ENTER 5 /", F(16, 10)), ("DC1T2B", "slip: the digits after a point", "0.58", "0.58", F(58, 100)),
        ("DC1M1", "mixed review: 3/20, typed", "0.15", "0.15", F(15, 100)), ("DC1M1W", "its working: 3 / 20", "3 / 20", "3 ENTER 20 /", F(3, 20)),
        ("DC1M1A", "slip: 3 tenths", "3 / 10", "3 ENTER 10 /", F(3, 10)),
        ("DC1M2", "mixed review: 43 x 7, typed", "301", "301", 301), ("DC1M2W", "its working: 280 + 21", "43 * 7", "43 ENTER 7 *", 280 + 21),
        ("DC1M2A", "slip: 4 x 7 + 3 x 7", "4 * 7 + 3 * 7", "4 ENTER 7 * 3 ENTER 7 * +", 49),
        ("DC1M3", "mixed review: 1.25 + 0.7, typed", "1.95", "1.95", F(125 + 70, 100)), ("DC1M3W", "its working", "1.25 + 0.7", "1.25 ENTER 0.7 +", F(195, 100)),
        ("DC1M3A", "slip: the 7 under the 5, 1.25 + 0.07", "1.25 + 0.07", "1.25 ENTER 0.07 +", F(125 + 7, 100)),
        ("DC1M4", "mixed review: the LCM of 6 and 10, typed", "30", "30", 30), ("DC1M4W", "its working: 2 x 3 x 5", "2 * 3 * 5", "2 ENTER 3 * 5 *", 30),
        ("DC1M4A", "slip: 6 x 10", "6 * 10", "6 ENTER 10 *", 60)],
    "dec-02": [
        ("DC2F1", "from before: 7268 to the nearest hundred, typed", "7300", "7300", 7300), ("DC2F1W", "its working: 73 hundreds", "73 * 100", "73 ENTER 100 *", 7300),
        ("DC2F1A", "slip: cut off, 72 hundreds", "72 * 100", "72 ENTER 100 *", 7200),
        ("DC2F2", "from before: 0.29 is less than 0.3, typed", "0.29", "0.29", F(29, 100)), ("DC2F2A", "slip: the shorter one", "0.3", "0.3", F(3, 10)),
        ("DC2T1", "twin of B01: 6.348 to one place, typed", "6.3", "6.3", F(63, 10)), ("DC2T1A", "slip: rounded twice", "6.4", "6.4", F(64, 10)),
        ("DC2T1B", "slip: two places", "6.35", "6.35", F(635, 100)),
        ("DC2M1", "mixed review: 7.962 to one place, typed", "8.0", "8.0", 8), ("DC2M1A", "slip: cut off", "7.9", "7.9", F(79, 10)),
        ("DC2M2", "mixed review: 1/2 + 1/5, typed", "0.7", "0.7", F(7, 10)), ("DC2M2W", "its working", "1 / 2 + 1 / 5", "1 ENTER 2 / 1 ENTER 5 / +", F(5 + 2, 10)),
        ("DC2M2A", "slip: multiplied", "1 / 2 * 1 / 5", "1 ENTER 2 / 1 ENTER 5 / *", F(1, 10)),
        ("DC2M3", "mixed review: -6.5 to a whole number, typed", "7 CHS", "7 CHS", -7), ("DC2M3A", "slip: toward zero", "6 CHS", "6 CHS", -6),
        ("DC2M4", "mixed review: the top of 0.36 in simplest form, typed", "9", "9", 9), ("DC2M4W", "its working: 36 / 4", "36 / 4", "36 ENTER 4 /", 9),
        ("DC2M4A", "slip: halved once", "36 / 2", "36 ENTER 2 /", 18)],
    "rate-01": [
        ("RA1F1", "from before: the top of 16/24 in simplest form, typed", "2", "2", 2), ("RA1F1W", "its working: 16 / 8", "16 / 8", "16 ENTER 8 /", 2),
        ("RA1F1A", "slip: divided by 4 only", "16 / 4", "16 ENTER 4 /", 4),
        ("RA1F2", "from before: 9/4, typed", "2.25", "2.25", 2 + F(25, 100)), ("RA1F2W", "its working: 9 / 4", "9 / 4", "9 ENTER 4 /", F(9, 4)),
        ("RA1F2A", "slip: the remainder as a tenth, 2 + 0.1", "2 + 0.1", "2 ENTER 0.1 +", F(21, 10)),
        ("RA1T1", "twin of A01: 9 to 12 is 3 to 4, typed", "4", "4", 4), ("RA1T1W", "its working: 12 / 3", "12 / 3", "12 ENTER 3 /", 4),
        ("RA1T1A", "slip: 9 to 21, everything", "9 + 12 ENTER / 3", "9 ENTER 12 + 3 /", 7),
        ("RA1T2", "twin of B01: water for 45 cups of flour, typed", "18", "18", 9 * 2), ("RA1T2W", "its working: 45 / 5 x 2", "45 / 5 * 2", "45 ENTER 5 / 2 *", 18),
        ("RA1T2A", "slip: 40 added to both", "2 + 40", "2 ENTER 40 +", 42), ("RA1T2B", "slip: turned round", "45 / 2 * 5", "45 ENTER 2 / 5 *", F(225, 2)),
        ("RA1T3", "twin of C02: 20 coins for 16 kg, typed", "1.25", "1.25", 1 + F(25, 100)), ("RA1T3W", "its working: 20 / 16", "20 / 16", "20 ENTER 16 /", F(5, 4)),
        ("RA1T3A", "slip: kilograms per coin", "16 / 20", "16 ENTER 20 /", F(8, 10)),
        ("RA1M1", "mixed review: 13 coins for 5 kg, typed", "2.6", "2.6", 2 + F(6, 10)), ("RA1M1W", "its working: 13 / 5", "13 / 5", "13 ENTER 5 /", F(13, 5)),
        ("RA1M1A", "slip: took away", "13 - 5", "13 ENTER 5 -", 8),
        ("RA1M2", "mixed review: 2.347 to two places, typed", "2.35", "2.35", F(235, 100)), ("RA1M2A", "slip: cut off", "2.34", "2.34", F(234, 100)),
        ("RA1M3", "mixed review: blue for 28 white, typed", "21", "21", 21), ("RA1M3W", "its working: 28 / 4 x 3", "28 / 4 * 3", "28 ENTER 4 / 3 *", 7 * 3),
        ("RA1M3A", "slip: 24 added to both", "3 + 24", "3 ENTER 24 +", 27),
        ("RA1M4", "mixed review: 7/8, typed", "0.875", "0.875", F(875, 1000)), ("RA1M4W", "its working: 7 / 8", "7 / 8", "7 ENTER 8 /", F(7, 8)),
        ("RA1M4A", "slip: the digits after a point", "0.78", "0.78", F(78, 100))],
    "mean-01": [
        ("MN1F1", "from before: 20 + 12 / 4, typed", "23", "23", 23), ("MN1F1W", "its working", "20 + 12 / 4", "20 ENTER 12 ENTER 4 / +", 20 + 3),
        ("MN1F1A", "slip: added first", "20 + 12 ENTER / 4", "20 ENTER 12 + 4 /", 8),
        ("MN1F2", "from before: 4x = 34, typed", "8.5", "8.5", F(85, 10)), ("MN1F2W", "its working: 34 / 4", "34 / 4", "34 ENTER 4 /", F(17, 2)),
        ("MN1F2A", "slip: took away 4", "34 - 4", "34 ENTER 4 -", 30),
        ("MN1T1", "twin of A02: the mean of 5, 11, 2, 8, 9, typed", "7", "7", 7), ("MN1T1W", "its working: 35 / 5", "5 + 11 + 2 + 8 + 9 ENTER / 5", "5 ENTER 11 + 2 + 8 + 9 + 5 /", F(35, 5)),
        ("MN1T1A", "slip: only the 9 divided", "5 + 11 + 2 + 8 + 9 / 5", "5 ENTER 11 + 2 + 8 + 9 ENTER 5 / +", 26 + F(9, 5)),
        ("MN1T1B", "slip: divided by 4", "5 + 11 + 2 + 8 + 9 ENTER / 4", "5 ENTER 11 + 2 + 8 + 9 + 4 /", F(35, 4)),
        ("MN1M1", "mixed review: 5 numbers with mean 6.4, typed", "32", "32", 32), ("MN1M1W", "its working: 5 x 6.4", "5 * 6.4", "5 ENTER 6.4 *", F(320, 10)),
        ("MN1M1A", "slip: divided again", "6.4 / 5", "6.4 ENTER 5 /", F(128, 100)),
        ("MN1M2", "mixed review: 9 coins for 6 kg, typed", "1.5", "1.5", F(3, 2)), ("MN1M2W", "its working: 9 / 6", "9 / 6", "9 ENTER 6 /", F(9, 6)),
        ("MN1M2A", "slip: took away", "9 - 6", "9 ENTER 6 -", 3),
        ("MN1M3", "mixed review: the mean of 10, 0, 2, typed", "4", "4", 4), ("MN1M3W", "its working: 12 / 3", "10 + 0 + 2 ENTER / 3", "10 ENTER 0 + 2 + 3 /", F(12, 3)),
        ("MN1M3A", "slip: the 0 left out", "10 + 2 ENTER / 2", "10 ENTER 2 + 2 /", 6),
        ("MN1M4", "mixed review: -3.45 to one place, typed", "3.5 CHS", "3.5 CHS", F(-35, 10)), ("MN1M4A", "slip: toward zero", "3.4 CHS", "3.4 CHS", F(-34, 10)),
        ("CPP6A", "checkpoint: the bottom of 0.24 in simplest form, typed", "25", "25", 25), ("CPP6AW", "its working: 100 / 4", "100 / 4", "100 ENTER 4 /", F(100, 4)),
        ("CPP6A1", "slip: not simplified", "100", "100", 100), ("CPP6A2", "slip: halved once", "100 / 2", "100 ENTER 2 /", 50),
        ("CPP6B", "checkpoint: 3.0849 to two places, typed", "3.08", "3.08", F(308, 100)), ("CPP6B1", "slip: rounded twice", "3.09", "3.09", F(309, 100)),
        ("CPP6B2", "slip: one place", "3.1", "3.1", F(31, 10)),
        ("CPP6C", "checkpoint: 32 coins for 20 kg, typed", "1.6", "1.6", F(16, 10)), ("CPP6CW", "its working: 32 / 20", "32 / 20", "32 ENTER 20 /", F(32, 20)),
        ("CPP6C1", "slip: kilograms per coin", "20 / 32", "20 ENTER 32 /", F(5, 8)),
        ("CPP6E", "checkpoint: the mean of 7, 0, 16, 13, typed", "9", "9", 9), ("CPP6EW", "its working: 36 / 4", "7 + 0 + 16 + 13 ENTER / 4", "7 ENTER 0 + 16 + 13 + 4 /", F(36, 4)),
        ("CPP6E1", "slip: the 0 left out", "7 + 16 + 13 ENTER / 3", "7 ENTER 16 + 13 + 3 /", 12), ("CPP6E2", "slip: only the 13 divided", "7 + 0 + 16 + 13 / 4", "7 ENTER 0 + 16 + 13 ENTER 4 / +", 23 + F(13, 4))],
}
OPS = {"×": "*", "÷": "/", "−": "-", "+/−": "CHS"}
BLOCK = re.compile(r"^[ \t]*```keys (\S+)((?: [a-z]+=\S+)*)\n(.*?)^[ \t]*```", re.M | re.S)
QUOTE = re.compile(r'<disp v="(\w+)"(?: e="(\w+)")?>([^<]*)</disp>')


def tokens(keys):
    keys = " ".join(keys.split()).replace("BLUE →FRAC", "FDISP")
    keys = re.sub(r"GOLD DISP FIX (\d)", r"FIX\1", keys)
    return " ".join(OPS.get(k, k) for k in keys.split())


def line(toks):
    """The algebraic line as the core writes it: what was typed since the last ENTER but one, ANS first if it opens with a sign."""
    runs, run = [], []
    for t in toks.split():
        if t == "ENTER":
            runs.append(run)
            run = []
        elif not t.startswith("FIX") and t != "FDISP":
            run.append(t)
    out = []
    for t in runs[-1]:
        if t == "CHS":
            out[-1] = "-" + out[-1]
        else:
            out.append({"*": "×", "/": "÷"}.get(t, t))
    return ("ANS" if out[0] in "×÷+-" else "") + "".join(out)


def num(v):
    return f"{C34.normalize(kept(v)):f}"


def build(lid):
    d = glob.glob(f"lessons/{lid}-*/")[0].replace(os.sep, "/")
    text = open(d + "lesson.md", encoding="utf-8").read()
    start = "FIX2" if "\ndisplay: FIX 2\n" in text else "FIX4"
    title = re.search(r"^title: (.*)$", text, re.M).group(1)
    vec = [f"# {lid} {title} (pre-algebra unit 6): ID@alg is the expression line (the result is ANS, N=; %LINE= the line as the",
           "# core writes it), ID@rpn the stack. Written by docs/evidence/pre-algebra-unit-6.py, which works each value out by hand."]
    full, seen, disp = {}, [], []
    for bid, attrs, keys in BLOCK.findall(text):
        if bid == "setup":
            continue
        a = dict(x.split("=") for x in attrs.split())
        for e in ([a["entry"]] if "entry" in a else ["alg", "rpn"]):
            full[bid, e] = (full[a["after"], e] + " " if "after" in a else "") + tokens(keys)
        if bid not in seen:
            seen.append(bid)
    assert set(seen) == set(EXAMPLES[lid]), (lid, set(seen) ^ set(EXAMPLES[lid]))
    for bid in seen:
        note, v = EXAMPLES[lid][bid]
        k = full[bid, "alg"]
        vec += [f"{bid}@alg | {note} | MODE33 {start} {k} | N={num(v)} %LINE={line(k)}",
                f"{bid}@rpn | {note} | MODE33 {start} {full[bid, 'rpn']} | X={num(v)}"]
        setting = f"FIX {start[3]}"
        before = setting
        for t in k.split():
            if t.startswith("FIX"):
                setting = before = f"FIX {t[3:]}"
            elif t == "FDISP":
                setting = before if setting.startswith("FRAC") else "FRAC 4095 P"
        want = shown(kept(v), setting)
        disp.append(f"D-{bid} | after {bid} | {num(v)} | {setting} | w=21 | {want}")
        quotes = [(e, q) for w, e, q in QUOTE.findall(text) if w == bid]
        assert quotes, (lid, bid, "is quoted nowhere")
        for e, q in quotes:
            assert q.lstrip("≈") == want.rstrip(" v^"), (lid, bid, e, q, want)
    vec.append("# Items: each answer typed, its working, and the slips'.")
    ids = set(re.findall(r"```item (\S+)", text)) | set(re.findall(r"^slip: (\S+)", text, re.M))
    made = {i[0] for i in ITEMS[lid]}
    assert ids == {i for i in made if not i.endswith("W")}, (lid, ids ^ made)
    for iid, note, alg, rpn, v in ITEMS[lid]:
        vec += [f"{iid}@alg | {note} | MODE33 {start} {alg} ENTER | N={num(v)} %LINE={line(alg + ' ENTER')}",
                f"{iid}@rpn | {note} | MODE33 {start} {rpn}{'' if set(rpn) & set('+-*/') or 'CHS' in rpn else ' ENTER'} | X={num(v)}"]
    fmt = [f"# {lid} display vectors: D-ID is what X shows after vector ID, the same in both entries (a trailing v is the arrow ▼)."] + disp
    return d, "\n".join(vec) + "\n", "\n".join(fmt) + "\n"


bad = 0
for lid in EXAMPLES:
    if not glob.glob(f"lessons/{lid}-*/"):
        print("not here yet:", lid)
        continue
    d, vec, fmt = build(lid)
    for name, new in (("vectors.txt", vec), ("fmt-vectors.txt", fmt)):
        if "--check" in sys.argv:
            same = os.path.exists(d + name) and open(d + name, encoding="utf-8").read() == new
            bad += not same
            print("ok  " if same else "STALE", d + name)
        else:
            open(d + name, "w", encoding="utf-8", newline="\n").write(new)
            print("wrote", d + name, new.count("\n"), "lines")
sys.exit(1 if bad else 0)
