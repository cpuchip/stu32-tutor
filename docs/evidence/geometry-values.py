"""The geometry lessons' vectors (units 2 to 9), each worked out here from its own keys and its own line with 60 digits, never with the core:
every X=, N=, X# and N# must be this value, an = exactly, or for a value of 34 digits to its
last few digits (the core rounds at each step), and a # within its tolerance. Run from the repository's root:
python -I docs/evidence/geometry-values.py [--want]  (--want prints what a rounded = should say instead)
"""
import re
import sys
from decimal import Decimal as D, getcontext

sys.stdout.reconfigure(encoding="utf-8")
getcontext().prec = 60
PI = D("3.14159265358979323846264338327950288419716939937510582097494459")
OPS = {"+": lambda a, b: a + b, "-": lambda a, b: a - b, "*": lambda a, b: a * b, "/": lambda a, b: a / b}


def rpn(keys):
    """X after the keys: a stack, LAST X, and ENTER's lifted copy, which the next number replaces."""
    st, last, lift = [], D(0), True
    for k in keys:
        if k == "ENTER":
            st.append(st[-1]); lift = False
            continue
        if re.fullmatch(r"\d*\.?\d+", k) or k in ("PI", "LASTX"):
            v = PI if k == "PI" else last if k == "LASTX" else D(k)
            if not lift:
                st.pop()
            st.append(v)
        elif k in OPS:
            b, a = st.pop(), st.pop(); last = b
            st.append(OPS[k](a, b))
        elif k == "SQRT":
            last = st[-1]; st.append(st.pop().sqrt())
        elif k == "CHS":
            st.append(-st.pop())
        else:
            raise ValueError(k)
        lift = True
    return st[-1]


def value(line, ans):
    """A line as the calculator shows it, worked with this script's digits."""
    py = re.sub(r"\d*\.?\d+", lambda m: f"D('{m[0]}')", line).replace("×", "*").replace("÷", "/").replace("π", "PI").replace("ANS", "ANS_")
    return eval(py, {"D": D, "PI": PI, "ANS_": ans, "SQRT": lambda x: x.sqrt()})


def alg(keys):
    """N after the keys on the algebraic line: each ENTER works out what stands there; a line that begins with an operation goes on from ANS."""
    ans, line, shown = D(0), "", ""
    sign = {"*": "×", "/": "÷", "LASTX": "ANS", "PI": "π"}
    opened = 0
    for k in keys:
        if k == "ENTER":
            shown = line + ")" * opened
            ans, line, opened = value(shown, ans), "", 0
        elif k == "SQRT":
            line += "SQRT("; opened += 1
        elif k == "()":
            line += "("; opened += 1
        elif k == ">":
            line += ")"; opened -= 1
        elif k == "CHS":
            m = re.search(r"\d*\.?\d+$", line)
            line = line[:m.start()] + "-" + m[0] if m else line + "-"
        else:
            line += ("ANS" if not line and k in OPS else "") + sign.get(k, k)
    return ans, shown


bad = n = 0
dirs = [m[1] for m in re.finditer(r"^lesson \| (\S+)", open("courses/geometry.course", encoding="utf-8").read(), re.M)]
import glob
for lid in dirs:
    for path in glob.glob(f"lessons/{lid}-*/vectors.txt"):
        for l in open(path, encoding="utf-8"):
            if l.startswith("#") or "|" not in l:
                continue
            vid, _, keys, exp = [p.strip() for p in l.split("|", 3)]
            keys = [k for k in keys.split() if k not in ("MODE33", "FIX4")]
            if any(not re.fullmatch(r"\d*\.?\d+|[-+*/>]|\(\)|CHS|ENTER|LASTX|PI|SQRT", k) for k in keys):
                print(f"{lid} {vid}: not worked here: {' '.join(keys)}")
                continue
            got, shown = alg(keys) if vid.endswith("@alg") else (rpn(keys), None)
            m = re.match(r"[XN](=|#)([-\d.]+)(?:,(\S+))?", exp)
            n += 1
            getcontext().prec = 34; full = +got; getcontext().prec = 60
            ok = (got == D(m[2]) or len(m[2]) > 30 and abs(full - D(m[2])) <= abs(full) * D("2E-33")) if m[1] == "=" else abs(got - D(m[2])) <= D(m[3])
            line = re.search(r"%LINE=(\S+)", exp)
            if line and shown is not None and line[1] != shown:
                ok = False; print(f"{lid} {vid}: the line is {line[1]}, worked here {shown}")
            if not ok:
                bad += 1
                getcontext().prec = 34; r = +got; getcontext().prec = 60
                print(f"{lid} {vid}: {m[0]}, worked here {r}" + ("" if abs(got - D(m[2])) <= D("0.00005") else "   NOT A ROUNDING"))
print(f"{n} vectors, {bad} not as worked here")
sys.exit(bool(bad))
