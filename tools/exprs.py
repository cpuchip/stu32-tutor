#!/usr/bin/env python3
"""exprs.py [--selftest]: a widget's function of x (T249 batch 1; docs/lesson-format.md, Widgets).

The grammar, agreed with abacus (#20484, #20488) and primer (#20485), and the same in primer's page:

    expr   := sum
    sum    := term (("+" | "-") term)*
    term   := unary (("*" | "/") unary)*
    unary  := "-" unary | power                 -x^2 is -(x^2), as in Python
    power  := atom ("^" unary)?                 right-associative: 2^3^2 is 2^9; x^-1 is allowed
    atom   := number | "x" | "(" sum ")" | fn "(" sum ")"
    fn     := sin | cos | tan | sqrt | ln | exp

No implicit multiplication: 2x is refused, 2*x is not. parse() gives a tree; value() works it out in Python, the
oracle; keys() gives the keys that work it out on the calculator, in RPN or algebraic entry (the prototype on core
dac4d78, tutor #20494: ALG functions open their argument and ▶ closes it; +/− before a term negates it after any ^;
yˣ is right-associative in ALG). check.py keys them on keyrun and requires the calculator and Python to agree.
"""
import decimal
import math
import re
import sys

FUNCS = ("sin", "cos", "tan", "sqrt", "ln", "exp")
TOKEN = re.compile(r"\s*(?:(\d+(?:\.\d*)?|\.\d+)|(x)|(sin|cos|tan|sqrt|ln|exp)|([-+*/^()]))")
# The calculator's printed key names for each function and operation (the lessons' own names).
FN_KEY = {"sin": "SIN", "cos": "COS", "tan": "TAN", "sqrt": "√x", "ln": "LN", "exp": "eˣ"}
OP_KEY = {"+": "+", "-": "−", "*": "×", "/": "÷", "^": "yˣ"}
PREC = {"+": 1, "-": 1, "*": 2, "/": 2, "neg": 3, "^": 4}


class ExprError(ValueError):
    pass


def tokens(text):
    out, pos = [], 0
    text = text.strip()
    while pos < len(text):
        m = TOKEN.match(text, pos)
        if not m or m.end() == pos:
            raise ExprError(f"'{text[pos:]}' is not in the grammar")
        num, var, fn, op = m.groups()
        out.append(("num", num) if num else ("x", "x") if var else ("fn", fn) if fn else ("op", op))
        pos = m.end()
    for a, b in zip(out, out[1:]):
        # two operands side by side (2x, x(…), 2 sin(x)) would be implicit multiplication
        if a[0] in ("num", "x") and b[0] in ("num", "x", "fn") or a == ("op", ")") and b[0] in ("num", "x", "fn") \
                or a[0] in ("num", "x") and b == ("op", "("):
            raise ExprError("no implicit multiplication: write * between the two")
    return out


def parse(text):
    """The tree: ("num", float, text) | ("x",) | ("neg", t) | (op, l, r) | ("fn", name, t)."""
    toks = tokens(text)
    i = 0

    def peek():
        return toks[i] if i < len(toks) else (None, None)

    def take(kind=None, val=None):
        nonlocal i
        t = peek()
        if t[0] is None or kind and t[0] != kind or val and t[1] != val:
            raise ExprError(f"expected {val or kind} in '{text}'")
        i += 1
        return t

    def sum_():
        t = term()
        while peek() in (("op", "+"), ("op", "-")):
            op = take()[1]
            t = (op, t, term())
        return t

    def term():
        t = unary()
        while peek() in (("op", "*"), ("op", "/")):
            op = take()[1]
            t = (op, t, unary())
        return t

    def unary():
        if peek() == ("op", "-"):
            take()
            return ("neg", unary())
        return power()

    def power():
        b = atom()
        if peek() == ("op", "^"):
            take()
            return ("^", b, unary())
        return b

    def atom():
        t = peek()
        if t[0] == "num":
            take()
            return ("num", float(t[1]), t[1])
        if t[0] == "x":
            take()
            return ("x",)
        if t[0] == "fn":
            take()
            take("op", "(")
            e = sum_()
            take("op", ")")
            return ("fn", t[1], e)
        if t == ("op", "("):
            take()
            e = sum_()
            take("op", ")")
            return e
        raise ExprError(f"expected a number, x, a function or ( in '{text}'")

    tree = sum_()
    if i != len(toks):
        raise ExprError(f"'{text}' has more after a whole expression")
    return tree


def value(t, x):
    """The tree at x, in Python's floats; ExprError where it is undefined (a log of 0, a root of a negative)."""
    k = t[0]
    try:
        if k == "num":
            return t[1]
        if k == "x":
            return x
        if k == "neg":
            return -value(t[1], x)
        if k == "fn":
            v = value(t[2], x)
            if t[1] == "sqrt" and v < 0 or t[1] == "ln" and v <= 0:
                raise ExprError(f"{t[1]} of {v:g} is undefined")
            if t[1] == "tan" and abs(math.cos(v)) < 1e-12:
                raise ExprError(f"tan of {v:g} is undefined")
            return {"sin": math.sin, "cos": math.cos, "tan": math.tan, "sqrt": math.sqrt, "ln": math.log,
                    "exp": math.exp}[t[1]](v)
        a, b = value(t[1], x), value(t[2], x)
        if k == "+":
            return a + b
        if k == "-":
            return a - b
        if k == "*":
            return a * b
        if k == "/":
            if b == 0:
                raise ExprError("a division by 0")
            return a / b
        if k == "^":
            if a < 0 and b != int(b) or a == 0 and b < 0:
                raise ExprError(f"{a:g}^{b:g} is undefined")
            return a ** b
    except (OverflowError, ZeroDivisionError) as e:
        raise ExprError(str(e))
    raise ExprError(f"unknown node {k}")


def undefined_on(t, lo, hi, samples=200):
    """The first x in [lo, hi], of samples + 1 evenly spaced, where the tree is undefined, or None."""
    for j in range(samples + 1):
        x = lo + (hi - lo) * j / samples
        try:
            v = value(t, x)
            if not math.isfinite(v):
                return x
        except ExprError:
            return x
    return None


def number_keys(v):
    """A number as typed: its digits, then +/− if negative."""
    s = f"{abs(v):.12g}"
    if "e" in s and 1e-12 <= abs(v) < 1:
        # a small number in plain digits, every %.12g mantissa digit kept, as the page types it (primer #20518: hmin
        # 0.000001; abacus #20557: 1.23456789012e-5 is 0.0000123456789012, not cut at the 15th decimal)
        s = format(decimal.Decimal(s), "f")
    if "e" in s:
        raise ExprError(f"{v} is too large or small to type as plain digits")
    return s + (" +/−" if v < 0 else "")


def substitute(t, x):
    """The tree with x replaced by the number x."""
    if t[0] == "x":
        return ("neg", ("num", -x, number_keys(-x))) if x < 0 else ("num", x, number_keys(x))
    if t[0] in ("num",):
        return t
    if t[0] == "neg":
        return ("neg", substitute(t[1], x))
    if t[0] == "fn":
        return ("fn", t[1], substitute(t[2], x))
    return (t[0], substitute(t[1], x), substitute(t[2], x))


def keys(t, entry):
    """The calculator's keys for a tree with no x left in it (substitute first), in entry rpn or alg. RPN: postfix,
    ENTER between two typed numbers. ALG: infix, a function opens its argument and ▶ closes it, a group is () … ▶,
    +/− before a term negates it; ENTER at the end gives the result."""
    if entry == "rpn":
        out, typing = [], [False]

        def rpn(n):
            k = n[0]
            if k == "num":
                if typing[0]:
                    out.append("ENTER")
                out.append(n[2] if len(n) > 2 else number_keys(n[1]))
                typing[0] = True
            elif k == "x":
                raise ExprError("substitute x before keying")
            elif k == "neg":
                rpn(n[1])
                out.append("+/−")
            elif k == "fn":
                rpn(n[2])
                out.append(FN_KEY[n[1]])
                typing[0] = False
            else:
                rpn(n[1])
                rpn(n[2])
                out.append(OP_KEY[k])
                typing[0] = False
        rpn(t)
        return " ".join(out)
    if entry == "alg":
        def alg(n, parent=None, right=False):
            k = n[0]
            if k == "num":
                return n[2] if len(n) > 2 else number_keys(n[1])
            if k == "x":
                raise ExprError("substitute x before keying")
            if k == "fn":
                return f"{FN_KEY[n[1]]} {alg(n[2])} ▶"
            if k == "neg":
                s = f"+/− {alg(n[1], 'neg')}"
            else:
                s = f"{alg(n[1], k)} {OP_KEY[k]} {alg(n[2], k, True)}"
            p = PREC[k]
            if parent is not None:
                pp = PREC[parent]
                # a group where the child binds less tightly than its place needs, or would regroup at equal strength
                if p < pp or p == pp and (right and k != "^" or not right and k == "^"):
                    return f"() {s} ▶"
            return s
        return alg(t) + " ENTER"
    raise ExprError(f"entry is rpn or alg, not {entry}")


def show(v, digits):
    """v as FIX digits would read in Python, for the agreement check: within half a unit in the last place."""
    return f"{v:.{digits}f}"


def agrees(printed, v, digits):
    """The calculator's printed text read as a number agrees with v within half a unit in FIX digits' last place."""
    try:
        p = float(printed.replace("−", "-").replace("≈", ""))
    except ValueError:
        return False
    return abs(p - v) <= 0.5 * 10 ** -digits + 1e-12


def selftest():
    good = [("2*x^2", 3, 18.0), ("-x^2", 3, -9.0), ("2^3^2", 0, 512.0), ("x^-1", 4, 0.25), ("2-3-4", 0, -5.0),
            ("8/4/2", 0, 1.0), ("sqrt(x)+ln(exp(x))", 4, 6.0), ("-(x+1)*2", 1, -4.0), ("sin(x)^2+cos(x)^2", 0.7, 1.0)]
    bad = [("2x", "implicit multiplication"), ("x(2)", "implicit multiplication"), ("2 sin(x)", "implicit"),
           ("x^", "expected"), ("y+1", "not in the grammar"), ("(x+1", "expected")]
    ok = True
    for text, x, want in good:
        try:
            got = value(parse(text), x)
            hit = abs(got - want) < 1e-9
        except ExprError as e:
            got, hit = str(e), False
        print(f"{'ok  ' if hit else 'FAIL'} {text} at {x} is {want}" + ("" if hit else f": got {got}"))
        ok &= hit
    for text, why in bad:
        try:
            parse(text)
            msg, hit = "parsed", False
        except ExprError as e:
            msg = str(e)
            hit = why in msg
        print(f"{'ok  ' if hit else 'FAIL'} '{text}' refused" + (f"\n       -> {msg}" if hit else f": {msg}"))
        ok &= hit
    # the keys, as the prototype measured them on core dac4d78 (tutor #20494)
    for text, x, entry, want in [("2*x^2", 3, "rpn", "2 ENTER 3 ENTER 2 yˣ ×"),
                                 ("-x^2", 3, "alg", "+/− 3 yˣ 2 ENTER"), ("2^3^2", 0, "alg", "2 yˣ 3 yˣ 2 ENTER"),
                                 ("(2^3)^2", 0, "alg", "() 2 yˣ 3 ▶ yˣ 2 ENTER"), ("ln(x)", 2, "alg", "LN 2 ▶ ENTER"),
                                 ("2-(3-4)", 0, "alg", "2 − () 3 − 4 ▶ ENTER"), ("x^-1", 2, "rpn", "2 ENTER 1 +/− yˣ")]:
        got = keys(substitute(parse(text), x), entry)
        hit = got == want
        print(f"{'ok  ' if hit else 'FAIL'} {entry} keys for {text} at {x}: {want}" + ("" if hit else f", got {got}"))
        ok &= hit
    for printed, v, want in [("0.0000", 6.1e-17, True), ("-5.5790E-34", 6.1e-17, True), ("0.8660", math.cos(math.pi / 6), True),
                             ("0.8661", math.cos(math.pi / 6), False), ("-0.0000", 0.0, True)]:
        hit = agrees(printed, v, 4) == want
        print(f"{'ok  ' if hit else 'FAIL'} '{printed}' {'agrees' if want else 'does not agree'} with {v:.6g} at FIX 4")
        ok &= hit
    for v, want in [(0.000001, "0.000001"), (0.001, "0.001"), (-2.5, "2.5 +/−"), (1234.5, "1234.5"),
                    (1.23456789012e-5, "0.0000123456789012"), (5e-12, "0.000000000005")]:
        got = number_keys(v)
        hit = got == want
        print(f"{'ok  ' if hit else 'FAIL'} {v} is typed as {want}" + ("" if hit else f", got {got}"))
        ok &= hit
    u = undefined_on(parse("ln(x)"), 0, 3)
    hit = u == 0
    print(f"{'ok  ' if hit else 'FAIL'} ln(x) is undefined on [0, 3] at 0" + ("" if hit else f": got {u}"))
    ok &= hit
    print("exprs selftest", "passed" if ok else "FAILED")
    return ok


if __name__ == "__main__":
    sys.exit(0 if "--selftest" in sys.argv and selftest() else 1 if "--selftest" in sys.argv else 0)
