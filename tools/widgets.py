#!/usr/bin/env python3
"""widgets.py [--selftest]: a lesson's widget blocks and the prose quotes from them (docs/lesson-format.md, Widgets;
docs/courses/astronomy-shape.md; the format agreed with primer, #12390 and #12391).

A widget block is drawn by the page, not run on the calculator:

    ```widget W01 sky-sphere
    lat: 40.7
    epoch: J2000
    shows: ra | 18h 37m
    ```

Its ID is the lesson's own (no keys block shares it); its name, parameters, epochs and shows keys are those
tools/WIDGETS lists; a star parameter names a star in data/stars.tsv. A quote `<disp v="W01" kind="widget" k="ra">`
must give the shows text for that key exactly. A widget block adds no vectors, is not in the student run, has no mode
or entry variants, and is neither tried nor an item. check.py calls problems(); --selftest plants each fault."""
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exprs  # noqa: E402  (T249 batch 1: a widget's function of x)

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
WIDGET = re.compile(r"^[ \t]*```widget[ \t]+(\S+)[ \t]+(\S+)[ \t]*\n(.*?)^[ \t]*```[ \t]*$", re.M | re.S)
WIDGET_FENCE = re.compile(r"^[ \t]*```widget\b.*$", re.M)
QUOTE = re.compile(r'<disp((?:\s+[a-z]+="[^"]*")*)\s*>(.*?)</disp>', re.S)
ATTR = re.compile(r'([a-z]+)="([^"]*)"')
DATE = re.compile(r"\d{4}-\d{2}-\d{2}$")


def load_widgets(path):
    """{name: {"params": {key: (type, args)}, "shows": set, "epochs": set}} from tools/WIDGETS:
    `name | param | key | number LO HI` or `one-of A B C` or `star`; `name | shows | key`; `name | epoch | J2000` or
    `date`. Text after a further | is a note for people."""
    out = {}
    for n, line in enumerate(open(path, encoding="utf-8").read().splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        f = [x.strip() for x in line.split("|")]
        name, kind = f[0], f[1] if len(f) > 1 else ""
        w = out.setdefault(name, {"params": {}, "shows": set(), "epochs": set()})
        if kind == "param" and len(f) >= 4:
            spec = f[3].split()
            w["params"][f[2]] = (spec[0], spec[1:])
        elif kind == "shows" and len(f) >= 3:
            w["shows"].add(f[2])
        elif kind == "epoch" and len(f) >= 3:
            w["epochs"].add(f[2])
        else:
            raise ValueError(f"{path}:{n}: expected name | param | key | spec, name | shows | key, or name | epoch | e")
    return out


def load_stars(path):
    """{HR: (name, ra_deg, dec_deg)} from data/stars.tsv (HR | name | RA J2000 deg | Dec J2000 deg | Vmag | source)."""
    out = {}
    for line in open(path, encoding="utf-8").read().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        f = [x.strip() for x in line.split("|")]
        out[f[0]] = (f[1], float(f[2]), float(f[3]))
    return out


def counter_rule(params, shows, ctx=None):
    """binary-counter (T249): places and start are whole numbers, start fits in that many places, and its shows:
    lines are what it shows at start: binary is start in that many places, value is start in tens (abacus #20320)."""
    out = []
    try:
        places, start = int(params.get("places", "")), int(params.get("start", ""))
    except ValueError:
        return ["places and start are whole numbers"]
    if not 0 <= start < 2 ** places:
        return [f"start {start} does not fit in {places} places (0 to {2 ** places - 1})"]
    want = {"binary": format(start, f"0{places}b"), "value": str(start)}
    for k, text in shows.items():
        if k in want and text != want[k]:
            out.append(f"shows {k} '{text}', but at start {start} in {places} places it shows '{want[k]}'")
    return out


def _num(params, *keys):
    return [float(params[k]) for k in keys]


def _shows(shows, want, digits):
    """Each shows: line against Python's value, within half a unit in the display's last place (T249 batch 1: the
    text itself is the calculator's, which check.py keys on keyrun)."""
    out = []
    for k, v in want.items():
        if k not in shows:
            continue
        if digits is None:
            out.append(f"shows {k}: the lesson has no FIX display to read it at")
        elif not exprs.agrees(shows[k], v, digits):
            out.append(f"shows {k} '{shows[k]}', but it works out to {exprs.show(v, digits)}")
    return out


def _fn(params, lo, hi):
    """The parsed f, or the problems with it: not in the grammar, or undefined somewhere on [lo, hi]. (None, []) when
    there is no f: line, which the type checks name."""
    if "f" not in params:
        return None, []
    try:
        f = exprs.parse(params["f"])
    except exprs.ExprError as e:
        return None, [f"f: {e}"]
    x = exprs.undefined_on(f, lo, hi)
    if x is not None:
        return None, [f"f is undefined at x = {x:g}, inside the drawn range {lo:g} to {hi:g}"]
    return f, []


def secant_rule(params, shows, ctx=None):
    """secant-tangent: |h| at least hmin, hmin above 0, f defined on [a - |h|, a + |h|] (h runs to either side), and
    shows slope is the secant's slope at the start h."""
    try:
        a, h, hmin = _num(params, "a", "h", "hmin")
    except (KeyError, ValueError):
        return []                                   # the type checks name what is missing or not a number
    if hmin <= 0 or abs(h) < hmin:
        return [f"h {h:g} is nearer 0 than hmin {hmin:g}, or hmin is not above 0"]
    f, bad = _fn(params, a - abs(h), a + abs(h))
    if f is None:
        return bad
    slope = (exprs.value(f, a + h) - exprs.value(f, a)) / h
    return _shows(shows, {"slope": slope}, (ctx or {}).get("digits"))


def riemann_sum(f, a, b, n, side):
    w = (b - a) / n
    at = {"right": 1.0, "left": 0.0, "mid": 0.5}[side]
    return sum(exprs.value(f, a + (k + at) * w) for k in range(n)) * w


def integral(f, a, b, digits):
    """The integral of f from a to b by tanh-sinh quadrature, the step halved until two levels differ by under a
    twentieth of a unit in the display's last place (abacus #20488), or None if it has not settled by level 10.

    Not Simpson: Simpson's error estimate |S(2n) - S(n)| / 15 assumes a smooth f, and for sqrt(x) on 0 to 1 it fell
    under that bound while the answer was still 2E-5 off (0.6666, not 2/3). tanh-sinh converges exponentially even
    with an end where the slope is infinite, so the difference between levels is a true bound on the error there.
    Its nodes never land on a or b."""
    c, d = (a + b) / 2, (b - a) / 2

    def level(h):
        s, k = 0.0, 0
        while True:
            t = k * h
            u = math.pi / 2 * math.sinh(t)
            if u > 350:                              # the weight is under 4E-304 by here, and cosh(u)^2 overflows
                break
            w = math.pi / 2 * math.cosh(t) / math.cosh(u) ** 2
            gap = 2 / (math.exp(2 * u) + 1)          # 1 - tanh(u), without cancelling
            if w < 1e-300 or gap == 0:
                break
            terms = [exprs.value(f, b - d * gap)] + ([exprs.value(f, a + d * gap)] if k else [])
            s += w * sum(terms)
            k += 1
        return d * h * s

    prev = None
    for n in range(10):
        cur = level(2.0 ** -n)
        if prev is not None and n >= 3 and abs(cur - prev) < 0.05 * 10 ** -digits:
            return cur
        prev = cur
    return None


def riemann_rule(params, shows, ctx=None):
    """riemann: a below b, n a whole number, f defined on [a, b]; shows total is the rectangles' sum at the start n,
    and shows integral is the integral, from a reference whose error is known to be below the display's last digit."""
    try:
        a, b, n = _num(params, "a", "b", "n")
    except (KeyError, ValueError):
        return []
    if not a < b:
        return [f"a {a:g} is not below b {b:g}"]
    if n != int(n):
        return [f"n {n:g} is not a whole number"]
    f, bad = _fn(params, a, b)
    if f is None:
        return bad
    digits = (ctx or {}).get("digits")
    want = {"total": riemann_sum(f, a, b, int(n), params.get("side", "right"))}
    if "integral" in shows and digits is not None:
        ref = integral(f, a, b, digits)
        if ref is None:
            return [f"the integral of {params['f']} from {a:g} to {b:g} has no reference that settles"]
        want["integral"] = ref
    return _shows(shows, want, digits)


def circle_rule(params, shows, ctx=None):
    """unit-circle: the angle in range for its unit (degrees -720 to 720, radians -12.5664 to 12.5664, abacus
    #20484), and shows cos and sin at that angle."""
    try:
        (angle,) = _num(params, "angle")
    except (KeyError, ValueError):
        return []
    unit = params.get("unit", "deg")
    top = 12.5664 if unit == "rad" else 720
    if abs(angle) > top:
        return [f"angle {angle:g} is outside -{top:g} to {top:g} for {unit}"]
    t = angle if unit == "rad" else math.radians(angle)
    return _shows(shows, {"cos": math.cos(t), "sin": math.sin(t)}, (ctx or {}).get("digits"))


# A widget whose parameters limit each other: its rule, given the block's parameters, its shows: lines and the
# lesson's context (the display's FIX digits), names what is wrong.
RULES = {"binary-counter": counter_rule, "secant-tangent": secant_rule, "riemann": riemann_rule,
         "unit-circle": circle_rule}


def problems(text, widgets, stars, other_ids=(), keys_ids=(), digits=None):
    """The problems with a lesson's widget blocks and its widget quotes. other_ids: the IDs a widget may not take (the
    keys blocks', or a no-device lesson's items'); keys_ids: the keys blocks a `block` parameter may name; digits: the
    lesson's FIX display, for the readouts (T249 batch 1)."""
    bad, blocks = [], {}
    found = list(WIDGET.finditer(text))
    if len(found) != len(WIDGET_FENCE.findall(text)):
        bad.append("a widget fence not in the form ```widget ID name ... ```")
    for m in found:
        wid, name, body = m.group(1), m.group(2), m.group(3)
        if wid in blocks or wid in other_ids:
            bad.append(f"widget {wid}: its ID is used twice in the lesson")
        if name not in widgets:
            bad.append(f"widget {wid}: '{name}' is not a widget in tools/WIDGETS")
            continue
        spec = widgets[name]
        params, shows = {}, {}
        for line in body.splitlines():
            if not line.strip():
                continue
            key, sep, val = line.strip().partition(":")
            key, val = key.strip(), val.strip()
            if not sep or not val:
                bad.append(f"widget {wid}: '{line.strip()}' is not a key: value line")
            elif key == "shows":
                sk, bar, stext = val.partition("|")
                sk, stext = sk.strip(), stext.strip()
                if not bar or not stext:
                    bad.append(f"widget {wid}: shows: needs a key, a |, and the text ('{val}')")
                elif sk not in spec["shows"]:
                    bad.append(f"widget {wid}: {name} shows no '{sk}'")
                elif sk in shows:
                    bad.append(f"widget {wid}: shows '{sk}' twice")
                else:
                    shows[sk] = stext
            elif key == "epoch" or key in spec["params"]:
                if key in params:
                    bad.append(f"widget {wid}: '{key}' given twice")
                params[key] = val
            else:
                bad.append(f"widget {wid}: {name} takes no parameter '{key}'")
        # An epoch only for a widget that lists one (the sky's); a widget with none takes none (T249).
        if not spec["epochs"]:
            if "epoch" in params:
                bad.append(f"widget {wid}: {name} takes no epoch")
        elif "epoch" not in params:
            bad.append(f"widget {wid}: no epoch: line (J2000, or a date for a widget that precesses)")
        elif not (params["epoch"] in spec["epochs"] or ("date" in spec["epochs"] and DATE.match(params["epoch"]))):
            bad.append(f"widget {wid}: {name} takes epoch {' or '.join(sorted(spec['epochs']))}, not '{params['epoch']}'")
        if name in RULES:
            bad += [f"widget {wid}: {p}" for p in RULES[name](params, shows, {"digits": digits})]
        for key, (typ, args) in spec["params"].items():
            if key not in params:
                bad.append(f"widget {wid}: no {key}: line")
                continue
            val = params[key]
            if typ == "number":
                try:
                    x = float(val)
                    ok = float(args[0]) <= x <= float(args[1])
                except ValueError:
                    ok = False
                if not ok:
                    bad.append(f"widget {wid}: {key} is '{val}', not a number from {args[0]} to {args[1]}")
            elif typ == "one-of" and val not in args:
                bad.append(f"widget {wid}: {key} is '{val}', not one of {' '.join(args)}")
            elif typ == "star" and val not in stars:
                bad.append(f"widget {wid}: star {val} is not in data/stars.tsv")
            elif typ == "block" and val not in keys_ids:
                bad.append(f"widget {wid}: {key} '{val}' is not a keys block in the lesson")
            elif typ == "expr":
                try:
                    exprs.parse(val)
                except exprs.ExprError as e:
                    bad.append(f"widget {wid}: {key}: {e}")
        blocks[wid] = shows
    for q in QUOTE.finditer(text):
        a = dict(ATTR.findall(q.group(1)))
        if a.get("kind") != "widget":
            continue
        wid, k = a.get("v", ""), a.get("k")
        if wid not in blocks:
            bad.append(f'<disp v="{wid}" kind="widget">: no widget block {wid} in the lesson')
        elif k is None:
            bad.append(f'<disp v="{wid}" kind="widget">: no k= naming the shows key it quotes')
        elif k not in blocks[wid]:
            bad.append(f'<disp v="{wid}" kind="widget" k="{k}">: the widget has no shows: line for {k}')
        elif q.group(2) != blocks[wid][k]:
            bad.append(f'<disp v="{wid}" kind="widget" k="{k}">: the prose quotes \'{q.group(2)}\', '
                       f"the widget shows '{blocks[wid][k]}'")
    return bad


def selftest():
    widgets = load_widgets(os.path.join(ROOT, "tools", "WIDGETS"))
    stars = load_stars(os.path.join(ROOT, "data", "stars.tsv"))
    good = ("```widget W01 sky-sphere\nlat: 40.7\nlst: 18.6\nstar: 7001\ngrids: radec\nepoch: J2000\n"
            "shows: ra | 18h 37m\nshows: dec | +39°\n```\n\nVega is at <disp v=\"W01\" kind=\"widget\" k=\"ra\">18h 37m</disp>.\n")
    plants = [
        ("an unknown widget name", good.replace("W01 sky-sphere", "W01 sky-globe"), "'sky-globe' is not a widget"),
        ("a parameter the widget does not take", good.replace("lat: 40.7\n", "lat: 40.7\nzoom: 2\n"), "takes no parameter 'zoom'"),
        ("no epoch line", good.replace("epoch: J2000\n", ""), "no epoch: line"),
        ("an epoch the widget does not take", good.replace("epoch: J2000", "epoch: B1950"), "takes epoch"),
        ("a quote that differs from shows", good.replace('k="ra">18h 37m<', 'k="ra">18h 36m<'), "the prose quotes '18h 36m'"),
        ("a quote of a key with no shows line", good.replace('k="ra">', 'k="alt">'), "no shows: line for alt"),
        ("a quote of no widget", good.replace('<disp v="W01" kind', '<disp v="W09" kind'), "no widget block W09"),
        ("a shows key the widget does not print", good.replace("shows: dec |", "shows: mag |"), "shows no 'mag'"),
        ("a star not in data/stars.tsv", good.replace("star: 7001", "star: 9999"), "star 9999 is not in data/stars.tsv"),
        ("a latitude out of range", good.replace("lat: 40.7", "lat: 140"), "not a number from -90 to 90"),
        ("a grids value not offered", good.replace("grids: radec", "grids: polar"), "not one of"),
        ("a missing parameter", good.replace("lst: 18.6\n", ""), "no lst: line"),
        ("a widget ID shared with a keys block", good, "used twice"),
    ]
    # binary-counter (T249): no epoch, and a start that fits its places; on a branch whose WIDGETS lists it
    counter = "```widget W02 binary-counter\nplaces: 3\nstart: 0\ntable: off\nshows: binary | 000\nshows: value | 0\n```\n"
    has_counter = "binary-counter" in widgets
    plants += [] if not has_counter else [
        ("an epoch given to a widget that takes none", counter.replace("table: off\n", "table: off\nepoch: J2000\n"),
         "binary-counter takes no epoch"),
        ("a counter start that does not fit its places", counter.replace("start: 0", "start: 8"),
         "start 8 does not fit in 3 places"),
        ("a counter with a fraction of a place", counter.replace("places: 3", "places: 2.5"),
         "places and start are whole numbers"),
        ("a counter's binary shows that is not its start", counter.replace("binary | 000", "binary | 001"),
         "shows binary '001', but at start 0 in 3 places it shows '000'"),
        ("a counter's value shows that is not its start", counter.replace("value | 0\n", "value | 1\n"),
         "shows value '1', but at start 0 in 3 places it shows '0'"),
        ("a counter's binary shows short of its places", counter.replace("binary | 000", "binary | 0"),
         "shows binary '0', but at start 0 in 3 places it shows '000'"),
    ]
    # T249 batch 1: a keys block to replay, a function of x, and readouts at the lesson's FIX 4
    stack = "```widget W03 stack\nkeys: S01\n```\n"
    secant = "```widget W04 secant-tangent\nf: 2*x^2\na: 1\nh: 1\nhmin: 0.001\nshows: slope | 6.0000\n```\n"
    riem = ("```widget W05 riemann\nf: x^2\na: 0\nb: 3\nn: 3\nside: right\nshows: total | 14.0000\n"
            "shows: integral | 9.0000\n```\n")
    circ = "```widget W06 unit-circle\nangle: 30\nunit: deg\nshows: cos | 0.8660\nshows: sin | 0.5000\n```\n"
    greens = [good, stack, secant, riem, circ,
              secant.replace("h: 1\n", "h: -1\n").replace("slope | 6.0000", "slope | 2.0000"),   # h from the other side
              circ.replace("angle: 30", "angle: 90").replace("cos | 0.8660", "cos | 0.0000").replace("sin | 0.5000", "sin | 1.0000"),
              circ.replace("angle: 30\nunit: deg", "angle: 1.5708\nunit: rad").replace("cos | 0.8660", "cos | -0.0000")
              .replace("sin | 0.5000", "sin | 1.0000")] + ([counter] if has_counter else [])
    plants += [
        ("a block that is not a keys block", stack.replace("keys: S01", "keys: S09"), "'S09' is not a keys block"),
        ("a function with implicit multiplication", secant.replace("f: 2*x^2", "f: 2x^2"), "no implicit multiplication"),
        ("a secant slope that is not the slope", secant.replace("slope | 6.0000", "slope | 6.0001"),
         "shows slope '6.0001', but it works out to 6.0000"),
        ("a start h nearer 0 than hmin", secant.replace("h: 1\n", "h: 0.0001\n"), "nearer 0 than hmin"),
        ("a function undefined inside the drawn range", secant.replace("f: 2*x^2\na: 1", "f: ln(x)\na: 0.5"),
         "f is undefined at x = "),
        ("a riemann total that is not the sum", riem.replace("total | 14.0000", "total | 13.0000"),
         "shows total '13.0000', but it works out to 14.0000"),
        ("left rectangles with the right ones' total", riem.replace("side: right", "side: left"),
         "shows total '14.0000', but it works out to 5.0000"),
        ("a riemann integral that is not the integral", riem.replace("integral | 9.0000", "integral | 9.0001"),
         "shows integral '9.0001', but it works out to 9.0000"),
        ("an interval the wrong way round", riem.replace("a: 0\nb: 3", "a: 3\nb: 0"), "a 3 is not below b 0"),
        ("a fraction of a rectangle", riem.replace("n: 3", "n: 2.5"), "n 2.5 is not a whole number"),
        ("a degree-sized angle in radians", circ.replace("unit: deg", "unit: rad"), "angle 30 is outside -12.5664 to 12.5664 for rad"),
        ("a sine that is not the sine", circ.replace("sin | 0.5000", "sin | 0.5001"), "shows sin '0.5001', but it works out to 0.5000"),
        ("a readout in a lesson with no FIX display", circ, "the lesson has no FIX display"),
    ]
    clean = [p for g in greens for p in problems(g, widgets, stars, keys_ids=("S01",), digits=4)]
    ok = not clean
    print(f"{'ok  ' if ok else 'FAIL'} the clean widgets pass" + ("" if ok else f": {clean}"))
    # the integral's reference: where Simpson with 2 intervals misses in the 4th place, the doubled one does not
    f = exprs.parse("sqrt(x)")
    coarse = 1 / 6 * (0 + 4 * math.sqrt(0.5) + 1)
    ref = integral(f, 0, 1, 4)
    hit = ref is not None and exprs.show(ref, 4) == "0.6667" and exprs.show(coarse, 4) != "0.6667"
    print(f"{'ok  ' if hit else 'FAIL'} the integral of sqrt(x) on 0 to 1 is 0.6667 (2/3) where Simpson with 2 intervals "
          f"gives {exprs.show(coarse, 4)}")
    ok &= hit
    red = 0
    for name, text, why in plants:
        got = problems(text, widgets, stars, other_ids=("W01",) if "keys block" in name else (), keys_ids=("S01",),
                       digits=None if "no FIX display" in name else 4)
        hit = [p for p in got if why in p]
        print(f"{'ok  ' if hit else 'FAIL'} {name}" + (f"\n       -> {hit[0]}" if hit else f": {got[:2]}"))
        red += bool(hit)
    print(f"{red}/{len(plants)} widget controls red as planted")
    return ok and red == len(plants)


if __name__ == "__main__":
    sys.exit(0 if "--selftest" in sys.argv and selftest() else 1 if "--selftest" in sys.argv else 0)
