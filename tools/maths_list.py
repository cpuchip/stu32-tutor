#!/usr/bin/env python3
"""The closed list of TeX (data/maths-list.json) against its oracle (data/maths-cases.json): T305 step 3,
docs/proposals/2026-12-13-maths-list.md.

    python3 tools/maths_list.py --check      # check.py's reader judged by every case, and every entry covered
    python3 tools/maths_list.py --selftest   # the planted faults, each red for its own reason

check.py reads a student's own entry as a display (check.maths_entry). A case is ok with each row's plain reading,
or refused with the reason's code. primer's page is judged by the same table (the verdict and the code), so the two
readers agree because each agrees with the table; neither writes an answer into it."""
import argparse
import copy
import json
import os
import re
import sys
import tempfile
from decimal import Decimal

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import check  # noqa: E402

CASES_PATH = os.path.join(ROOT, "data", "maths-cases.json")
# numbers_in's reading (T375), by hand: a comma is a thousands comma only before three digits.
NUMBER_CASES = (("10,000 and 2.5", ("10000", "2.5")), ("[[1,2],[3,4]]", ("1", "2", "3", "4")),
                ("[3.00,4.00]", ("3", "4")), ("[[1, 2], [−3, 1/2]]", ("1", "2", "3")), ("1,234,567.5", ("1234567.5",)),
                ("[[12,34]]", ("12", "34")), ("12.0000", ("12",)), ("[[1,200],[3,4]]", ("1", "200", "3", "4")),
                ("[[100,200],[300,400]]", ("100", "200", "300", "400")), ("[100,250]", ("100", "250")),
                ("[100,250] of 10,000", ("100", "250", "10000")), ("[ 3 GOLD , 4 and 10,000", ("3", "4", "10000")), ("1,2345", ("1", "2345")))
ENTRY_CODES = tuple(c for c in check.MATHS_CODES if c != "fence-info")   # an entry has no ```math opening line


def run_case(case):
    """(verdict, what): ("ok", the rows' readings) or ("refused", the code)."""
    try:
        return "ok", check.maths_entry(case["tex"])
    except check.MathsRefused as e:
        return "refused", e.code


def judge(cases):
    """The cases check.py's reader disagrees with, each as a line."""
    out = []
    for c in cases:
        verdict, what = run_case(c)
        want = ("ok", c["plain"]) if "plain" in c else ("refused", c["refused"])
        if (verdict, what) != want:
            out.append(f"'{c['tex'][:40]}': the table says {want[0]} {want[1]!r}, check.py gives {verdict} {what!r}")
    return out


def coverage(data, cases):
    """Entries of the list no case exercises, and codes no case expects."""
    ok_tex = " ".join(c["tex"] for c in cases if "plain" in c)
    out = [f"the symbol {s} is in no ok case" for s in data["symbols"] if s not in ok_tex]
    out += [f"the function \\{f} is in no ok case" for f in data["functions"] if "\\" + f not in ok_tex]
    out += [f"the operator {o} is in no ok case" for o in data["operators"] if "{" + o + "}" not in ok_tex]
    out += [f"the pair \\dfrac{{{k.split('/')[0]}}}{{{k.split('/')[1]}}} is in no ok case" for k in data["vulgar"]
            if "\\dfrac{%s}{%s}" % tuple(k.split("/")) not in ok_tex]
    if "\\begin{" + data["matrix"]["environment"] + "}" not in ok_tex:
        out.append("the matrix is in no ok case")
    codes = {c["refused"] for c in cases if "refused" in c}
    out += [f"the code {k} is in no refused case" for k in ENTRY_CODES if k not in codes]
    out += [f"a case expects {k}, which the list's reasons do not have" for k in codes if k not in data["reasons"]]
    return out


def load_cases(path=CASES_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)["cases"]


def run_check():
    with open(check.MATHS_LIST_PATH, encoding="utf-8") as f:
        data = json.load(f)
    cases = load_cases()
    problems = judge(cases) + coverage(data, cases)
    for p in problems:
        print("FAIL", p)
    print(f"maths list: {len(cases) - len(judge(cases))}/{len(cases)} cases as the table says "
          f"({sum('refused' in c for c in cases)} refused), every entry and code covered"
          if not problems else f"maths list: {len(problems)} problem(s)")
    return 1 if problems else 0


def with_list(data, fn):
    """fn() with check.py reading a scratch copy of the list holding data; the real list is read back after."""
    fd, path = tempfile.mkstemp(suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        try:
            check.load_maths_list(path)
        except SystemExit as e:
            return f"refused to load: {e}"
        return fn()
    finally:
        os.unlink(path)
        check.load_maths_list()


def with_reader(name, reader, fn):
    """fn() with one of check.py's readers replaced: a planted reader, which the cases must catch."""
    real = getattr(check, name)
    setattr(check, name, reader(real))
    try:
        return fn()
    finally:
        setattr(check, name, real)


def drops_last_row(real):
    """TeX's own way: a \\\\ just before \\end{bmatrix} is dropped (abacus #24618)."""
    def reader(tex, i):
        short = tex[:i] + re.sub(r"\\\\\s*(\\end\{bmatrix\})", r"\1", tex[i:])
        text, j = real(short, i)
        return text, j + len(tex) - len(short)
    return reader


def number_problems():
    return [f"numbers_in({t!r}) is {sorted(check.numbers_in(t))}, by hand {want}" for t, want in NUMBER_CASES
            if check.numbers_in(t) != {Decimal(w) for w in want}]


def lesson_problems(folder):
    body = open(os.path.join(ROOT, "lessons", folder, "lesson.md"), encoding="utf-8").read()
    return check.check_maths(body)


def selftest():
    with open(check.MATHS_LIST_PATH, encoding="utf-8") as f:
        real = json.load(f)
    cases = load_cases()
    plants = []

    d = copy.deepcopy(real)
    del d["symbols"]["\\times"]
    plants.append(("\\times taken out of the list", d, lambda: lesson_problems("bin-01-counting-in-two-symbols"),
                   "\\times is not on the list"))
    d = copy.deepcopy(real)
    d["symbols"]["\\color"] = ""
    plants.append(("\\color put on the list", d, lambda: judge(cases), "'x \\color y': the table says refused"))
    d = copy.deepcopy(real)
    d["chars"] = d["chars"].replace("θ", "")
    plants.append(("θ taken out of the characters", d, lambda: lesson_problems("trig-03-the-unit-circle"),
                   "the character θ (U+03B8) is not on the list"))
    d = copy.deepcopy(real)
    d["bounds"]["bytes"] = 100
    plants.append(("the length bound lowered to 100 bytes", d, lambda: lesson_problems("der-01-the-derivative"),
                   "past the list's 100"))
    d = copy.deepcopy(real)
    d["groups"]["\\overline"] = 1
    plants.append(("a group command check.py has no reader for", d, lambda: [], "refused to load"))
    d = copy.deepcopy(real)
    del d["reasons"]["char"]
    plants.append(("a reason's code taken out", d, lambda: [], "refused to load"))
    d = copy.deepcopy(real)
    d["functions"].remove("ln")
    plants.append(("\\ln taken out of the functions", d, lambda: judge(cases), "'\\ln x': the table says ok"))

    d = copy.deepcopy(real)
    d["matrix"]["rows"] = 5
    plants.append(("the matrix let past 4 rows in the list alone", d, lambda: [], "refused to load"))
    d = copy.deepcopy(real)
    d["chars"] = d["chars"].replace("λ", "")
    plants.append(("λ taken out of the characters", d, lambda: judge(cases), "'λ^{2} − 4λ + 3 = 0': the table says ok"))
    plants.append(("a reader that drops the empty row after a last \\\\, as TeX does", real,
                   lambda: with_reader("maths_matrix", drops_last_row, lambda: judge(cases)),
                   "the table says refused 'matrix-shape', check.py gives ok ['[[1, 2], [3, 4]]']"))
    plants.append(("a reader that takes a matrix inside a fraction", real,
                   lambda: with_reader("maths_text", lambda f: lambda tex, top=True: f(tex, True), lambda: judge(cases)),
                   "'\\frac{\\begin{bmatrix} 1 \\end{bmatrix}}{2': the table says refused"))
    plants.append(("a number reader that drops every comma", real,
                   lambda: with_reader("numbers_in", lambda f: lambda t: f(t.replace(",", "")), number_problems),
                   "numbers_in('[[1,2],[3,4]]')"))

    red = 0
    for name, data, fn, want in plants:
        got = with_list(data, fn)
        text = got if isinstance(got, str) else "\n".join(got)
        if want in text:
            red += 1
            print(f"ok   {name}")
        else:
            print(f"FAIL {name}: wanted '{want}', got {text[:200]!r}")

    # The table itself, planted: a case's expected answer changed must be caught, and an entry with no case.
    bad = copy.deepcopy(cases)
    next(c for c in bad if c["tex"] == "50%")["refused"] = "char"
    caught = any("'50%'" in p for p in judge(bad))
    print(("ok   " if caught else "FAIL ") + "a case's code changed in the table")
    red += caught
    bad = [c for c in cases if "\\angle" not in c["tex"]]
    caught = any("\\angle" in p for p in coverage(real, bad))
    print(("ok   " if caught else "FAIL ") + "the only \\angle case taken out")
    red += caught

    total = len(plants) + 2
    clean = judge(cases) + coverage(real, cases) + number_problems()
    print(f"{red}/{total} maths-list controls red as planted" + ("" if not clean else f"; the clean list FAILS: {clean[:3]}"))
    return 0 if red == total and not clean else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        sys.exit(selftest())
    sys.exit(run_check())


if __name__ == "__main__":
    main()
