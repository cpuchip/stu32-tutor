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
import decimal
import itertools
import math
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exprs  # noqa: E402  (T249 batch 1: a widget's function of x)

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
WIDGET = re.compile(r"^[ \t]*```widget[ \t]+(\S+)[ \t]+(\S+)[ \t]*\n(.*?)^[ \t]*```[ \t]*$", re.M | re.S)
WIDGET_FENCE = re.compile(r"^[ \t]*```widget\b.*$", re.M)
QUOTE = re.compile(r'<disp((?:\s+[a-z]+="[^"]*")*)\s*>(.*?)</disp>', re.S)
ATTR = re.compile(r'([a-z]+)="([^"]*)"')
DATE = re.compile(r"\d{4}-\d{2}-\d{2}$")
MODE_SPAN = re.compile(r'<mode m="([^"]*)">(.*?)</mode>', re.S)    # as check.py's


def load_widgets(path):
    """{name: {"params": {key: (type, args)}, "shows": set, "epochs": set}} from tools/WIDGETS:
    `name | param | key | number LO HI` or `one-of A B C` or `star`; `name | shows | key`; `name | epoch | J2000` or
    `date`; `name | control | key | number LO HI` or `one-of A B C` (T249, A222: what the reader moves). Text after a
    further | is a note for people."""
    out = {}
    for n, line in enumerate(open(path, encoding="utf-8").read().splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        f = [x.strip() for x in line.split("|")]
        name, kind = f[0], f[1] if len(f) > 1 else ""
        w = out.setdefault(name, {"params": {}, "shows": set(), "epochs": set(), "controls": {}})
        if kind == "param" and len(f) >= 4:
            spec = f[3].split()
            w["params"][f[2]] = (spec[0], spec[1:])
        elif kind == "shows" and len(f) >= 3:
            w["shows"].add(f[2])
        elif kind == "epoch" and len(f) >= 3:
            w["epochs"].add(f[2])
        elif kind == "control" and len(f) >= 4 and f[3].split()[0] in ("number", "one-of"):
            spec = f[3].split()
            w["controls"][f[2]] = (spec[0], spec[1:])
        else:
            raise ValueError(f"{path}:{n}: expected name | param | key | spec, name | shows | key, name | epoch | e, "
                             f"or name | control | key | number LO HI or one-of A B C")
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


def _whole(params, *keys):
    """The parameters as whole numbers, or None if one is missing or not whole (the type checks name a missing one)."""
    try:
        vals = [float(params[k]) for k in keys]
    except (KeyError, ValueError):
        return None
    return [int(v) for v in vals] if all(v == int(v) for v in vals) else None


def signed(n):
    """A whole number with the lesson's minus sign (U+2212), as a widget with no calculator prints it."""
    return f"−{-n}" if n < 0 else str(n)


def _exact(shows, want):
    """Each shows: line against the exact text a widget with no calculator prints (T249 batch 2)."""
    return [f"shows {k} '{shows[k]}', but it shows '{v}'" for k, v in want.items() if k in shows and shows[k] != v]


def tens_rule(params, shows, ctx=None):
    """tens-counter (T249 batch 2): places and start whole, start fits in that many places, and shows digits is start
    with zeros in front."""
    v = _whole(params, "places", "start")
    if v is None:
        return ["places and start are whole numbers"]
    places, start = v
    if not 0 <= start < 10 ** places:
        return [f"start {start} does not fit in {places} places (0 to {10 ** places - 1})"]
    return _exact(shows, {"digits": format(start, f"0{places}d")})


def line_rule(params, shows, ctx=None):
    """number-line (T249 batch 2): whole numbers, lo below hi by at most 24 steps (a phone's width), a step that is
    not 0, start and end on the line; end is start plus step (add) or start minus step (take). op none (A226): the line
    and its numbers only, so no start, no step and no shows."""
    if params.get("op") == "none":
        v = _whole(params, "lo", "hi")
        if v is None:
            return ["lo and hi are whole numbers"]
        out = [f"op none draws no marker, so it takes no {k}" for k in ("start", "step") if k in params]
        out += [f"op none prints no readout, so it takes no shows {k}" for k in shows]
        if not v[0] < v[1] <= v[0] + 24:
            out.append(f"the line {v[0]} to {v[1]} is not lo below hi by at most 24 steps")
        return out
    v = _whole(params, "lo", "hi", "start", "step")
    if v is None:
        return ["lo, hi, start and step are whole numbers"]
    lo, hi, start, step = v
    end = start + step if params.get("op") == "add" else start - step
    if not lo < hi <= lo + 24:
        return [f"the line {lo} to {hi} is not lo below hi by at most 24 steps"]
    if step == 0:
        return ["step is 0, so the marker does not move"]
    off = [f"{k} {x}" for k, x in (("start", start), ("end", end)) if not lo <= x <= hi]
    if off:
        return [f"{' and '.join(off)} off the line {lo} to {hi}"]
    return _exact(shows, {"end": signed(end)})


def points_rule(params, shows, ctx=None):
    """two-points (T249 batch 2): whole-number points with x1 != x2 at the start; rise and run exact, slope and
    intercept within half a unit of the display (their text is the calculator's, keyed by check.py)."""
    v = _whole(params, "x1", "y1", "x2", "y2")
    if v is None:
        return ["x1, y1, x2 and y2 are whole numbers"]
    x1, y1, x2, y2 = v
    if x1 == x2:
        return [f"x1 and x2 are both {x1}: the line starts straight up, with no slope (the learner may drag there)"]
    out = _exact(shows, {"rise": str(y2 - y1), "run": str(x2 - x1)})    # a hyphen, as the slope beside them (primer #21717)
    m = (y2 - y1) / (x2 - x1)
    return out + _shows(shows, {"slope": m, "intercept": y1 - m * x1}, (ctx or {}).get("digits"))


def pies_rule(params, shows, ctx=None):
    """fraction-pies (T249 batch 2): whole numbers, top at most bottom; shows cut is top × by over bottom × by."""
    v = _whole(params, "top", "bottom", "by")
    if v is None:
        return ["top, bottom and by are whole numbers"]
    top, bottom, by = v
    if top > bottom:
        return [f"top {top} is more than bottom {bottom}: more pieces shaded than the pie has"]
    return _exact(shows, {"cut": f"{top * by}/{bottom * by}"})


def compounding_rule(params, shows, ctx=None):
    """compounding (T249 batch 2): shows factor is (1 + rate/n)^n and limit is e^rate, at the lesson's display."""
    try:
        rate, n = _num(params, "rate", "n")
    except (KeyError, ValueError):
        return []
    return _shows(shows, {"factor": (1 + rate / n) ** n, "limit": math.exp(rate)}, (ctx or {}).get("digits"))


def closing_rows(a, h, hmin, side):
    """The x of each row, in the order the taps add them: h, h/10, ... down to hmin, from above, below or both."""
    out, d = [], h
    while d >= hmin * (1 - 1e-9):
        out += [a + d] * (side in ("above", "both")) + [a - d] * (side in ("below", "both"))
        d /= 10
    return out


def closing_rule(params, shows, ctx=None):
    """closing-in (T249 batch 2): hmin above 0 and at most h (the ranges allow 7 distances at most, a tap each), f
    defined at every row; shows value is f at the first row. f is never worked out at a itself."""
    try:
        a, h, hmin = _num(params, "a", "h", "hmin")
    except (KeyError, ValueError):
        return []
    if not 0 < hmin <= h:
        return [f"hmin {hmin:g} is not above 0 and at most h {h:g}"]
    try:
        f = exprs.parse(params["f"])
    except (KeyError, exprs.ExprError):
        return []                                   # the type checks name it
    rows = closing_rows(a, h, hmin, params.get("side", "both"))
    for x in rows:
        if exprs.undefined_on(f, x, x, samples=1) is not None:
            return [f"f is undefined at the row x = {x:g}"]
    return _shows(shows, {"value": exprs.value(f, rows[0])}, (ctx or {}).get("digits"))


def deg(n):
    """A whole number of degrees, as a batch 3 figure labels it."""
    return f"{n}°"


def protractor_rule(params, shows, ctx=None):
    """protractor (T249 batch 3): a whole angle; shows angle on the scale that starts at 0 on the first arm, other on
    the other scale (the two add to 180), and kind: acute below 90, right at 90, obtuse above."""
    v = _whole(params, "angle")
    if v is None:
        return ["angle is a whole number of degrees"]
    return _exact(shows, protractor_state({"angle": v[0], "flip": "off"})[0])


def names_only(params):
    """A figure drawn with marks: names (T249, A226): letters and side names, no number printed."""
    return params.get("marks") == "names"


def no_shows(shows):
    """A names-only figure prints no number, so it has no readout a lesson may quote (abacus #22582)."""
    return [f"marks: names prints no number, so it takes no shows {k}" for k in shows]


def crossing_rule(params, shows, ctx=None):
    """crossing (T249 batch 3): two lines crossing, b whole; a and c, on a straight line with b, are 180 − b, and d,
    opposite b, is b (angle-02's names, going round). Names only (A226): no shows, and b is not 90, where all four
    angles are equal and angle-02's crossing, "not at a right angle", loses its point (abacus #22582)."""
    v = _whole(params, "b")
    if v is None:
        return ["b is a whole number of degrees"]
    (b,) = v
    if names_only(params):
        return no_shows(shows) + (["b 90 with marks: names: all four angles are equal, and the lesson's lines cross "
                                   "\"not at a right angle\""] if b == 90 else [])
    return _exact(shows, {"a": deg(180 - b), "b": deg(b), "c": deg(180 - b), "d": deg(b)})


def transversal_rule(params, shows, ctx=None):
    """transversal (T249 batch 3): q whole; q, s, u and w are q, and p, r, t and v are 180 − q (parallel-01's names,
    p q r s round the first crossing and t u v w in the same places at the second). Names only (A226): no shows, and q
    is not 90, where all eight angles are equal."""
    v = _whole(params, "q")
    if v is None:
        return ["q is a whole number of degrees"]
    (q,) = v
    if names_only(params):
        return no_shows(shows) + (["q 90 with marks: names: all eight angles are equal"] if q == 90 else [])
    return _exact(shows, {k: deg(q if k in "qsuw" else 180 - q) for k in "pqrstuvw"})


def triangle_rule(params, shows, ctx=None):
    """right-triangle (T249 batch 3): the angle at the foot a whole number of degrees; shows angle is it (A222).
    Names only (A226): no shows; angle still sets the drawing."""
    v = _whole(params, "angle")
    if v is None:
        return [] if "angle" not in params else ["angle is a whole number of degrees"]
    if names_only(params):
        return no_shows(shows)
    return _exact(shows, {"angle": deg(v[0])})


def polar_rule(params, shows, ctx=None):
    """polar-point (T249 batch 3): a whole-number point that is not O; atan's dashed twin (−x, −y) only for a point
    left of the y axis, where ATAN's angle points away from it (trig-04, lines 111-112). Names only (A226): no shows,
    no twin and no drag."""
    v = _whole(params, "x", "y")
    if v is None:
        return ["x and y are whole numbers"]
    x, y = v
    if x == 0 and y == 0:
        return ["the point is O itself, which has no angle"]
    if names_only(params):
        return no_shows(shows) + [f"marks: names is a still with no twin, so it takes {k}: {want}, not "
                                  f"{params.get(k)!r}" for k, want in (("twin", "none"), ("drag", "off"))
                                  if params.get(k) != want]
    if params.get("twin") == "atan" and x >= 0 and params.get("drag") != "on":
        return [f"twin atan at x = {x}: ATAN's angle points at the point itself right of the y axis, so there is no twin"]
    return _exact(shows, {"point": point_text(x, y)})


def tree_rule(params, shows, ctx=None):
    """choice-tree (T249 batch 3): 1 to 4 steps, one name per count, at most 48 ends (a phone's column, primer
    #22079); shows ends is the counts multiplied."""
    counts, names = params.get("counts", "").split(), params.get("names", "").split()
    if not all(c.isdigit() for c in counts):
        return []                                   # the type check names it
    if not 1 <= len(counts) <= 4:
        return [f"{len(counts)} steps: a tree has 1 to 4"]
    if len(names) != len(counts):
        return [f"{len(names)} names for {len(counts)} counts: one name per step"]
    ends = math.prod(int(c) for c in counts)
    if ends > 48:
        return [f"{ends} ends: at most 48 fit a phone's column"]
    return _exact(shows, {"ends": str(ends)})


DICE = {"double-six": lambda a, b: a == b == 6, "even-first": lambda a, b: a % 2 == 0,
        **{f"sum-{n}": (lambda n: lambda a, b: a + b == n)(n) for n in range(2, 13)}}


def dice_cells(event):
    """The marked cells (first die, second die) of the 6 by 6 grid for an event."""
    return [(a, b) for a in range(1, 7) for b in range(1, 7) if DICE[event](a, b)]


def dice_rule(params, shows, ctx=None):
    """dice-grid (T249 batch 3): shows count is the event's marked cells out of 36."""
    if params.get("event") not in DICE:
        return []                                   # the type check names it
    return _exact(shows, {"count": f"{len(dice_cells(params['event']))} of 36"})


def split_rule(params, shows, ctx=None):
    """split-angle (T249, A226): a line from a point on a straight line (whole 180) or from the corner of a right angle
    (whole 90); angle, against the right-hand base, is whole and below whole, and other is whole − angle. The text is
    held here; the picture is read a second way by primer's probe, which measures the drawn arm from the drawing's own
    coordinates against angle, within 1° (abacus #22582)."""
    if params.get("whole") not in ("90", "180"):
        return []                                   # the type check names it
    v = _whole(params, "angle")
    if v is None:
        return ["angle is a whole number of degrees"]
    (a,), whole = v, int(params["whole"])
    if not 1 <= a < whole:
        return [f"angle {a} is not below whole {whole}: the arm would lie on or past the far line"]
    return _exact(shows, {"angle": deg(a), "other": deg(whole - a)})


def factor_splits(n):
    """The factor tree of n as factor-tree draws it: each composite splits into its smallest prime and the rest, until
    every leaf is prime. [(84, 2, 42), (42, 2, 21), (21, 3, 7)]."""
    out = []
    while True:
        p = next((d for d in range(2, math.isqrt(n) + 1) if n % d == 0), None)
        if p is None:
            return out
        out.append((n, p, n // p))
        n //= p


def trial_division(n):
    """n's prime factors, smallest first, by trial division: a second reading of the tree's leaves."""
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    return out + ([n] if n > 1 else [])


def factor_rule(params, shows, ctx=None):
    """factor-tree (T249, A226): n whole and not prime; shows primes is the tree's leaves, smallest first, as
    2 × 2 × 3 × 7. The leaves are read a second way, by trial division, and their product must be n."""
    v = _whole(params, "n")
    if v is None:
        return ["n is a whole number"]
    (n,) = v
    splits = factor_splits(n)
    if not splits:
        return [f"n {n} is prime: its tree is the one leaf, with nothing to split"]
    leaves = [p for _, p, _ in splits] + [splits[-1][2]]
    if leaves != trial_division(n) or math.prod(leaves) != n:
        return [f"the tree of {n} ends in {leaves}, but trial division gives {trial_division(n)}"]
    return _exact(shows, {"primes": " × ".join(map(str, leaves))})


def point_text(x, y):
    """A polar point's coordinates as trig-04 writes them, with its minus (U+2212): (−3, 4)."""
    return f"({signed(x)}, {signed(y)})"


# grid (pre-algebra unit 10, abacus #32419): points and straight lines on two axes.
def grid_points(text):
    """[(letter or "", across, up)] from `A 3 2, B -4 1, . 0 5`, or None if it is not in that form."""
    out = []
    for part in text.split(","):
        m = re.fullmatch(r"\s*([A-Z]|\.) (-?\d+) (-?\d+)\s*", part)
        if not m:
            return None
        out.append((m.group(1).strip("."), int(m.group(2)), int(m.group(3))))
    return out


def grid_lines(text):
    """[(a, b)] for y = a x + b from `4 6, 2 14`, or None if it is not in that form."""
    out = []
    for part in text.split(","):
        m = re.fullmatch(r"\s*(-?\d+) (-?\d+)\s*", part)
        if not m:
            return None
        out.append((int(m.group(1)), int(m.group(2))))
    return out


def grid_meet(lines):
    """Where two lines meet, exactly, or None if they never do (or are one line drawn twice)."""
    (a, b), (c, d) = lines
    if a == c:
        return None
    x = Fraction(d - b, a - c)
    return x, a * x + b


def grid_number(q):
    """A coordinate as the lesson writes it: a whole number, or one with one decimal place; None if it needs more."""
    q = Fraction(q)
    if (q * 10).denominator != 1:
        return None
    size = abs(q)
    text = str(size.numerator) if size.denominator == 1 else f"{size.numerator // size.denominator}.{int(size * 10) % 10}"
    return ("−" if q < 0 else "") + text


def grid_whole_points(line, box, skip=None):
    """The points of a line inside the grid whose two numbers are whole, left to right, without the one to be skipped."""
    a, b = line
    xlo, xhi, ylo, yhi = box
    return [(x, a * x + b) for x in range(xlo, xhi + 1) if ylo <= a * x + b <= yhi and (x, a * x + b) != skip]


def turn(p, q, r):
    """Twice the area of p, q, r, above 0 where the way p, q, r turns left, and 0 where they stand on one line."""
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


def grid_outline(pts):
    """What is wrong with points joined in their order and back to the first (geometry unit 4, abacus #36473): each is a real corner,
    and no side meets another except at the corner they share. Exact, in whole numbers."""
    n = len(pts)
    if n < 3:
        return ["join: on takes three points or more"]
    if any(turn(pts[i - 1], pts[i], pts[(i + 1) % n]) == 0 for i in range(n)):
        return ["join: on, and a point that is no corner: it stands on one line with the two beside it"]
    on = lambda p, q, r: turn(p, q, r) == 0 and min(p[0], q[0]) <= r[0] <= max(p[0], q[0]) and min(p[1], q[1]) <= r[1] <= max(p[1], q[1])
    for i in range(n):
        for j in range(i + 2, n - (i == 0)):
            a, b, c, d = pts[i], pts[i + 1], pts[j], pts[(j + 1) % n]
            if turn(a, b, c) * turn(a, b, d) < 0 and turn(c, d, a) * turn(c, d, b) < 0 or on(a, b, c) or on(a, b, d) or on(c, d, a) or on(c, d, b):
                return ["join: on, and two of its sides meet away from their corners"]
    return []


def grid_cuts(text):
    """[((x, y), (x, y))] from `7 0 7 5, 0 5 7 5`, or None if it is not in that form."""
    out = []
    for part in text.split(","):
        m = re.fullmatch(r"\s*(-?\d+) (-?\d+) (-?\d+) (-?\d+)\s*", part)
        if not m:
            return None
        v = [int(t) for t in m.groups()]
        out.append(((v[0], v[1]), (v[2], v[3])))
    return out


def grid_cut_rule(pts, cuts):
    """What is wrong with the dashed lines that cut a joined figure: each runs from its edge to its edge, through its inside, and no two meet
    except at an end. Exact, in whole numbers and halves."""
    n, out = len(pts), []
    sides = [(pts[i], pts[(i + 1) % n]) for i in range(n)]
    on = lambda p, q, r: turn(p, q, r) == 0 and min(p[0], q[0]) <= r[0] <= max(p[0], q[0]) and min(p[1], q[1]) <= r[1] <= max(p[1], q[1])
    across = lambda a, b, c, d: turn(a, b, c) * turn(a, b, d) < 0 and turn(c, d, a) * turn(c, d, b) < 0
    for a, b in cuts:
        mid = (Fraction(a[0] + b[0], 2), Fraction(a[1] + b[1], 2))
        odd = sum((p[1] > mid[1]) != (q[1] > mid[1]) and mid[0] < p[0] + Fraction(q[0] - p[0]) * (mid[1] - p[1]) / (q[1] - p[1]) for p, q in sides) % 2
        if a == b or not all(any(on(p, q, e) for p, q in sides) for e in (a, b)):
            out.append(f"cuts: the line from {point_text(*a)} to {point_text(*b)} doesn't run from edge to edge")
        elif not odd or any(on(p, q, mid) or across(a, b, p, q) for p, q in sides) or any(p not in (a, b) and on(a, b, p) for p in pts):
            out.append(f"cuts: the line from {point_text(*a)} to {point_text(*b)} doesn't stay inside the figure")
    if any(across(*s, *t) or s in (t, t[::-1]) for k, s in enumerate(cuts) for t in cuts[k + 1:]):
        out.append("cuts: two of the lines cross, or are one")
    return out


def grid_way(x, y, xstep, ystep):
    """Where a point to be read off lies, as an eye counts it: grid lines from the origin, never the pair and never a sign."""
    ways = [f"{abs(n) // step} {way[n < 0]}" for n, step, way in ((x, xstep, ("to the right", "to the left")), (y, ystep, ("up", "down"))) if n]
    return " and ".join(ways) or "none"


def grid_text(params):
    """The words for a reader who can't see the figure (abacus #32419 b): the axes, the points and the lines. What the
    drawing leaves for the reader to find (a pair with labels: names, a meeting place with meet: hidden) is not in them; a
    point with labels: names is placed by its grid lines, or its question couldn't be answered without sight."""
    box = _whole(params, "xlo", "xhi", "ylo", "yhi")
    pts, lines = grid_points(params["points"]) if "points" in params else [], grid_lines(params["lines"]) if "lines" in params else []
    steps = _whole(params, "xstep", "ystep")
    every = ["" if n == 1 else f", a grid line every {n}" for n in steps]      # "3 up" says nothing without it (abacus #32436)
    out = [f"A grid. Across: {params['across']}, from {signed(box[0])} to {signed(box[1])}{every[0]}. "
           f"Up: {params['up']}, from {signed(box[2])} to {signed(box[3])}{every[1]}."]
    if params.get("drag") == "on":
        out.append(f"One point you can move, now at {point_text(*pts[0][1:])}.")
    elif params.get("labels") == "names":
        out += [f"Point {n} is marked. Grid lines from the origin: {grid_way(x, y, *steps)}." for n, x, y in pts]
    else:
        out += [f"Point {n} is at {point_text(x, y)}." for n, x, y in pts if n]
        bare = [point_text(x, y) for n, x, y in pts if not n]
        if bare:
            out.append(f"{'A dot' if len(bare) == 1 else 'Dots'} at {', '.join(bare)}.")
    if params.get("join") == "on":
        out.append("They are joined in this order, and the last to the first.")
    for a, b in grid_cuts(params["cuts"]) if "cuts" in params else []:
        out.append(f"A dashed line cuts the figure from {point_text(*a)} to {point_text(*b)}.")
    if params.get("steps") == "on":
        out += [f"Dashed steps from {p[0]} to {q[0]}: {grid_way(q[1] - p[1], q[2] - p[2], 1, 1)}." for p, q in zip(pts, pts[1:])]
    meet = grid_meet(lines) if len(lines) == 2 else None
    for i, line in enumerate(lines):
        ends = grid_whole_points(line, box, meet)
        out.append(f"A {'dashed' if i else 'solid'} straight line, {params['names'].split()[i]}, through "
                   f"{point_text(*ends[0])} and {point_text(*ends[-1])}.")
    if params.get("meet") == "shown":
        out.append(f"The lines meet at ({grid_number(meet[0])}, {grid_number(meet[1])}).")
    return " ".join(out)


def grid_rule(params, shows, ctx=None):
    """grid (pre-algebra unit 10, abacus #32419): axes in whole steps that cross at 0, at most 16 steps each way (a phone's
    width); every point on the grid; each line with two whole points the words can name; two lines that are different, and
    a meeting place that is printed only where the fence says so. A dragged point stands alone on a grid that holds its
    whole reach."""
    v = _whole(params, "xlo", "xhi", "xstep", "ylo", "yhi", "ystep")
    if v is None:
        return ["the ends and steps of both axes are whole numbers"]
    out = []
    for name, lo, hi, step in (("across", *v[:3]), ("up", *v[3:])):
        if not lo <= 0 <= hi or lo == hi or step < 1:
            out.append(f"the axis {name} runs {lo} to {hi} by {step}: it holds 0, and has a length and a step")
        elif lo % step or hi % step:
            out.append(f"the axis {name} runs {lo} to {hi}, which are not whole steps of {step} from 0")
        elif (hi - lo) // step > 16:
            out.append(f"the axis {name} has {(hi - lo) // step} steps: at most 16")
    pts = grid_points(params["points"]) if "points" in params else []
    lines = grid_lines(params["lines"]) if "lines" in params else []
    if out or pts is None or lines is None:         # a points or lines line in another form is named by its type
        return out
    box = (v[0], v[1], v[3], v[4])
    inside = lambda x, y: box[0] <= x <= box[1] and box[2] <= y <= box[3]
    if not pts and not lines:
        out.append("a grid with no points and no lines")
    if len(pts) > 7 or len(lines) > 2:
        out.append(f"{len(pts)} points and {len(lines)} lines: at most 7 and 2")
    for key, there, what in (("labels", bool(pts), "points"), ("names", bool(lines), "lines"), ("meet", len(lines) == 2, "two lines")):
        if there != (key in params):
            out.append(f"{key}: is given exactly when there are {what}")
    out += [f"point {n or '(a dot)'} {point_text(x, y)} is off the grid" for n, x, y in pts if not inside(x, y)]
    letters = [n for n, x, y in pts if n]
    if len(set(letters)) < len(letters) or len({p[1:] for p in pts}) < len(pts):
        out.append("two points with the same letter or in the same place")
    if params.get("labels") == "names" and len(letters) < len(pts):
        out.append("labels: names, and a point with no letter")
    if params.get("labels") == "names":     # a pair left to read must be readable: both numbers on grid lines (primer #32426)
        out += [f"labels: names, and {n} {point_text(x, y)} lies between the grid's lines, where nobody can read it"
                for n, x, y in pts if n and v[2] > 0 and v[5] > 0 and (x % v[2] or y % v[5])]
    if "cuts" in params:
        cuts = grid_cuts(params["cuts"])
        if cuts is None or len(cuts) > 3:
            out.append("cuts: is one to three lines, each as x y x y in whole numbers")
        elif params.get("join") != "on" or params.get("labels") == "names":
            out.append("cuts: goes with join: on, and not with labels: names, whose words give no pair")
        else:
            out += grid_cut_rule([p[1:] for p in pts], cuts)
    if params.get("steps") == "on":
        if len(pts) < 2 or len(letters) < len(pts) or params.get("labels") != "pairs" or params.get("join") == "on" or params.get("drag") == "on":
            out.append("steps: on takes two lettered points or more with labels: pairs, and no join and no drag")
        elif any(p[1] == q[1] or p[2] == q[2] for p, q in zip(pts, pts[1:])):
            out.append("steps: on, and two neighbours lie level or upright, so there is no triangle")
    if params.get("join") == "on":
        out += grid_outline([p[1:] for p in pts])
        if lines or params.get("drag") == "on":
            out.append("join: on stands without lines and without drag: on")
        if 0 < sum(1 for p in pts if p[0]) < len(pts):      # the words list lettered points first, so a mix would lose the order
            out.append("join: on, and only some of the points have a letter")
    if params.get("labels") == "dots" and letters:
        out.append(f"labels: dots prints no letter, so {letters[0]} would be lost")
    if lines and "names" in params and len(set(params["names"].split())) != len(lines):
        out.append(f"names: is one word for each line, all different ({params['names']!r} for {len(lines)})")
    meet = None
    if len(lines) == 2:
        if lines[0] == lines[1]:
            out.append("the two lines are one line")
        meet = grid_meet(lines)
        if params.get("meet") == "shown":
            if meet is None or not inside(*meet):
                out.append("meet: shown, and the lines meet nowhere on the grid")
            elif None in (grid_number(meet[0]), grid_number(meet[1])):
                out.append("meet: shown, at a place that needs more than one decimal")
        elif meet and meet in [p[1:] for p in pts]:        # whatever its label: a letter marks the spot too (primer #32426)
            out.append("meet: hidden, and a point gives the meeting place away")
    out += [f"the line {a} {b} has fewer than two whole points on the grid that the words can name" for a, b in lines
            if len(grid_whole_points((a, b), box, meet)) < 2]
    if params.get("labels") == "names":     # the words name each line's two ends with their pairs (primer #32938)
        ends = {e for l in lines for e in (lambda w: w[:1] + w[-1:])(grid_whole_points(l, box, meet))}
        out += [f"labels: names, and the words give {n} away: {point_text(x, y)} is where they end a line" for n, x, y in pts if (x, y) in ends]
    if params.get("drag") == "on":
        if params.get("labels") != "pairs":                 # its words say where the point is as it moves (primer #32426)
            out.append(f"drag: on takes labels: pairs, not {params.get('labels')!r}")
        if len(pts) != 1 or lines:
            out.append("drag: on moves one point, alone on its grid")
        elif not all(-6 <= c <= 6 for c in pts[0][1:]):
            out.append(f"the point opens at {point_text(*pts[0][1:])}, outside its controls' reach (-6 to 6)")
        if v[2] != 1 or v[5] != 1 or not (inside(-6, -6) and inside(6, 6)):
            out.append("drag: on needs a grid of steps of 1 that holds -6 to 6 both ways")
    want = {}
    if params.get("drag") == "on" and pts:
        want["point"] = point_text(*pts[0][1:])
    if params.get("meet") == "shown" and meet:
        want["meet"] = f"({grid_number(meet[0])}, {grid_number(meet[1])})"
    out += [f"it prints no {k}, so it takes no shows {k}" for k in shows if k not in want]
    return out + _exact(shows, want)


# triangle (geometry unit 2, abacus #36349): a triangle from two whole angles.
def corner_text(params):
    """The words for a reader who can't see a triangle: its corners, its angles as marked, and what else is drawn. With
    marks: names they give no number."""
    (a, b), named = _whole(params, "a", "b"), names_only(params)
    at = [f"{n} {'marked ' + n.lower() if named else deg(v)}" for n, v in (("A", a), ("B", b), ("C", 180 - a - b))]
    out = [f"A triangle with the corner A at the bottom left, B at the bottom right and C at the top. Its angles: at "
           + ", at ".join(at[:2] if params.get("with") == "halved" else at) + "."]
    if a == b == 60:
        out.append("All three sides carry the same stroke: they are equal.")
    elif a == b:
        out.append("The sides AC and BC carry the same stroke: they are equal.")
    has = params.get("with")
    if has == "parallel":
        out.append("A line through C is parallel to AB. The angle between it and CA is " + ("marked a" if named else deg(a)) +
                   ", and the angle between it and CB is " + ("marked b" if named else deg(b)) + ".")
    elif has == "outside":
        out.append("The side AC is carried on past C as a dashed line. The angle between that line and CB, outside the triangle, "
                   "is marked exterior" + ("." if named else f", {deg(a + b)}."))
    elif has == "halved":
        out.append("A line from C to the point M on AB cuts the angle at C into two equal halves, each with the same small arc and stroke.")
    if params.get("move") == "on":
        out.append("You can move C.")
    return " ".join(out)


def corner_rule(params, shows, ctx=None):
    """triangle (geometry unit 2, abacus #36349): whole angles at A and B, at least 10 degrees left for C; a still whose
    equal angles are at A and B, where the strokes are drawn; the halving line only between equal sides; numbers and
    nothing else drawn on the one that moves. names prints no number."""
    v = _whole(params, "a", "b")
    if v is None:
        return ["a and b are whole numbers of degrees"]
    a, b = v
    c, has, moves = 180 - a - b, params.get("with"), params.get("move") == "on"
    if c < 10:
        return [f"angles of {a} and {b} leave {c} for C: at least 10"]
    out = []
    if moves and (names_only(params) or has != "nothing"):
        out.append("move: on takes marks: numbers and with: nothing")
    if moves and c < 30:
        out.append(f"it opens with {c} at C, which its controls never reach: at least 30")
    if not moves and a != b and c in (a, b):
        out.append(f"the angles at A and C or at B and C are equal ({a}, {b}, {c}), and the strokes mark only A's and B's: "
                   "turn the triangle round")
    if has == "halved" and a != b:
        out.append(f"with: halved and angles of {a} and {b}: the lesson's line halves C between equal sides")
    if has == "halved" and a == b == 60:
        out.append("with: halved at 60 and 60: AB's stroke would stand on the halving line's foot")
    if has == "halved" and not names_only(params):
        out.append("with: halved takes marks: names, so that no number has to stand for a half or for the whole")
    if names_only(params):
        return out + no_shows(shows)
    if "out" in shows and has != "outside":
        out.append("shows out without with: outside")
    return out + _exact(shows, {"a": deg(a), "b": deg(b), "c": deg(c), "out": deg(a + b)})


# swing (geometry unit 2, tri-02, abacus #36349): what comes from A, and an arc round B.
def swing_meets(frm, base, left, right):
    """How many places they cross, or None where they only touch, or so nearly that a drawing couldn't tell."""
    if frm == "arc":
        if left + right == base or abs(left - right) == base:
            return None                             # they close flat, on the line of AB
        return 2 if abs(left - right) < base < left + right else 0
    near = base * math.sin(math.radians(left))      # B's distance from the ray's line
    if left < 90 and abs(right - near) < base / 50 or right == base:
        return None
    return 1 if right > base else 2 if left < 90 and right > near else 0


def swing_text(params):
    """The words for a reader who can't see it, the crossings counted and not placed."""
    base, left, right = _whole(params, "base", "left", "right")
    n, arcs = swing_meets(params["from"], base, left, right), params["from"] == "arc"
    first = f"An arc of {left} centimetres swings round A" if arcs else f"A ray leaves A at {left}° to AB"
    where = " They don't cross." if n == 0 else " They cross once." if n == 1 else \
        " They cross twice, once above AB and once below it." if arcs else " They cross twice, both times above AB."
    return f"A segment AB, {base} centimetres long. {first}, and an arc of {right} centimetres swings round B.{where}"


def swing_rule(params, shows, ctx=None):
    """swing: whole lengths and degrees; no figure whose arcs or ray only touch, since a drawing can't show it."""
    v = _whole(params, "base", "left", "right")
    if v is None:
        return ["base, left and right are whole numbers"]
    if params.get("from") not in ("arc", "ray"):
        return []                                   # the type check names it
    if params["from"] == "arc" and v[1] > 20:
        return [f"an arc of {v[1]}: at most 20 centimetres"]
    n = swing_meets(params["from"], *v)
    if n is None:
        return [f"{params['from']} {v[1]} and an arc of {v[2]} on {v[0]} only touch, or nearly: a drawing can't show whether they cross"]
    return _exact(shows, {"meets": str(n)})


# four-triangles and right-squares (geometry unit 3, pyth-01, abacus #36393).
def four_places(a, b, slid):
    """The four triangles' corners in the square from (0, 0) to (a + b, a + b), the right angle's corner first, after so many slides."""
    s = a + b
    start = [[(0, 0), (a, 0), (0, b)], [(s, s), (b, s), (s, a)], [(0, s), (0, b), (b, s)], [(s, 0), (a, 0), (s, a)]]
    slides = [(0, 0), (-b, -a), (a, 0), (0, b)]     # the first stays; the second goes first, and clears the way for the other two
    return [[(x + dx, y + dy) if 0 < k <= slid else (x, y) for x, y in t] for k, (t, (dx, dy)) in enumerate(zip(start, slides))]


def twice_area(t):
    (ax, ay), (bx, by), (cx, cy) = t
    return abs((bx - ax) * (cy - ay) - (cx - ax) * (by - ay))


def lie_apart(s, t):
    """Whether two triangles share no area: some side of one has all of the other on its far side."""
    for p, q in ((s, t), (t, s)):
        for k in range(3):
            (ax, ay), (bx, by), (cx, cy) = p[k], p[(k + 1) % 3], p[(k + 2) % 3]
            side = lambda x, y: (bx - ax) * (y - ay) - (by - ay) * (x - ax)
            if all(side(x, y) * side(cx, cy) <= 0 for x, y in q):
                return True
    return False


def four_text(params):
    """The words for a reader who can't see the four triangles."""
    (a, b, slid), named = _whole(params, "a", "b", "slid"), names_only(params)
    sides = "a and b" if named else f"{a} and {b}"
    where = ["One lies in each corner. They leave a tilted square free in the middle" + (", and its side is c." if named else "."),
             "The top right one has slid across to the one at the bottom left, and the two make a rectangle.",
             "Two have slid: the top right one to the bottom left, and the top left one to the right.",
             "Three have slid, and now they lie in pairs, as two rectangles. They leave two squares free" +
             (", one with the side a and one with the side b." if named else f", one with the side {a} and one with the side {b}.")][slid]
    end = " You can slide the triangles." if params.get("move") == "on" else ""
    return f"A large square, its side {sides} end to end, holds four equal right triangles with the short sides {sides}. {where}{end}"


def four_rule(params, shows, ctx=None):
    v = _whole(params, "a", "b", "slid")
    if v is None:
        return ["a, b and slid are whole numbers"]
    a, b, slid = v
    out = []
    if a == b and names_only(params):
        out.append("a and b are equal: with letters, draw the triangle with two different short sides")
    if params.get("move") == "on" and (names_only(params) or slid):
        out.append("move: on takes marks: numbers and slid: 0")
    if names_only(params):
        return out + no_shows(shows)
    return out + _exact(shows, {"left": str((a + b) ** 2 - 2 * a * b)})


def squares_text(params):
    """The words for a reader who can't see the three squares."""
    (a, b), named = _whole(params, "a", "b"), names_only(params)
    if named:
        return "A right triangle with the short sides a and b and the hypotenuse c. On each side stands a square."
    return (f"A right triangle with the short sides {a} and {b}. On each side stands a square, with its area written in it: {a * a}, {b * b}, "
            f"and {a * a + b * b} on the hypotenuse.")


def squares_rule(params, shows, ctx=None):
    v = _whole(params, "a", "b")
    if v is None:
        return ["a and b are whole numbers"]
    if names_only(params):
        return no_shows(shows)
    a, b = v
    return _exact(shows, {"first": str(a * a), "second": str(b * b), "long": str(a * a + b * b)})


# cut-slide and slide-top (geometry unit 4, area-02, abacus #36473). Every corner is a whole number, or the exact half of one.
def cut_pieces(base, height, lean, strips, step):
    """The pieces of a parallelogram, two for each strip from the bottom up: the triangle cut off at its left end, and the rest. step 0:
    cut, and still in place; 1: every triangle has slid to its strip's right end; 2: the strips lie straight above each other."""
    high, over, out = height // strips, lean // strips, []
    for i in range(strips):
        x, y = 0 if step == 2 else i * over, i * high
        t = [(x, y), (x + over, y), (x + over, y + high)]
        rest = [(x + over, y), (x + base, y), (x + base + over, y + high), (x + over, y + high)]
        out += [[(p + base, q) for p, q in t] if step else t, rest]
    return out


def inside_area(pts):
    """The area inside a figure from its corners, going round, exact."""
    return abs(sum(Fraction(a[0]) * b[1] - Fraction(b[0]) * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2


def no_overlap(p, q):
    """Whether two figures without a dent share no area: some side of one has all of the other on its far side."""
    for s, t in ((p, q), (q, p)):
        for k in range(len(s)):
            a, b = s[k], s[(k + 1) % len(s)]
            own = next(v for v in (turn(a, b, c) for c in s) if v)
            if all(turn(a, b, c) * own <= 0 for c in t):
                return True
    return False


def half_text(q):
    """A whole number, or one and a half, as 45 or 22.5."""
    q = Fraction(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator // 2}.5"


def cut_text(params):
    """The words for a reader who can't see the pieces."""
    (base, height, lean, n, step), named = _whole(params, "base", "height", "lean", "strips", "step"), names_only(params)
    size = "the base b and the height h" if named else f"the base {base} and the height {height}"
    flat = lambda high: "with the base b" if named else f"{base} long and {high} high"
    out = [f"A parallelogram with {size}. Its top leans over to the right" + ("." if named else f" by {lean}.")]
    if n > 1:
        out.append(f"It is sliced into {n} flat strips of the same height.")
    where = "in each strip" if n > 1 else "at the left end"
    out.append(["In each strip, a cut straight down from its top left corner takes off a right triangle at the left end." if n > 1 else
                "A cut straight down from the top left corner takes off a right triangle at the left end.",
                f"The right triangle {where} has slid to the right end. " + (f"Each strip is a rectangle now, {flat(height // n)}, and they lie like stairs."
                                                                          if n > 1 else f"The pieces make a rectangle now, with {size}."),
                f"The right triangles have slid to the right end, and the strips lie straight above each other. The pieces make a rectangle now, with {size}."][step])
    return " ".join(out) + (" You can move the pieces." if params.get("move") == "on" else "")


def cut_rule(params, shows, ctx=None):
    v = _whole(params, "base", "height", "lean", "strips", "step")
    if v is None:
        return ["base, height, lean, strips and step are whole numbers"]
    base, height, lean, n, step = v
    out = []
    if height % n or lean % n:
        out.append(f"{n} strips of a height of {height} that lean {lean}: each strip's height and lean are whole numbers")
    elif lean // n >= base:
        out.append(f"each strip leans {lean // n}, and its base is {base}: a cut straight down misses the base")
    if base + lean > 16:
        out.append(f"it is {base + lean} wide: at most 16")
    if step == 2 and n == 1:
        out.append("step: 2 puts strips above each other, and there is only one")
    if params.get("move") == "on" and (names_only(params) or step):
        out.append("move: on takes marks: numbers and step: 0")
    return out + (no_shows(shows) if names_only(params) else _exact(shows, {"area": str(base * height)}))


def top_corners(kind, base, height, top):
    """The corners of the figure on the base from (0, 0) to (base, 0), whose top starts top to the right of the base's left end."""
    return [(0, 0), (base, 0)] + ([(top, height)] if kind == "triangle" else [(top + base, height), (top, height)])


def top_text(params):
    """The words for a reader who can't see the figure and the line its top moves on."""
    (base, height, top), named, tri = _whole(params, "base", "height", "top"), names_only(params), params["kind"] == "triangle"
    way = "straight above the base's left end" if top == 0 else f"to the {'right' if top > 0 else 'left'} of the base's left end"
    out = [f"A {params['kind']} on a base" + (" b." if named else f" of {base}."),
           f"Its top {'corner' if tri else 'side'} lies on a line parallel to the base, " + ("the height h above it." if named else f"{height} above it.")]
    if named:
        out.append(f"The {'corner' if tri else 'left end of that side'} is {way}.")
    else:
        out.append(f"The {'corner' if tri else 'left end of that side'} is {'' if top == 0 else str(abs(top)) + ' '}{way}.")
    if not 0 <= top <= base:
        out.append("The height stands outside the figure, on the base's line carried on.")
    if params.get("copy") == "on":
        out.append("A copy, turned half round, lies against its right side, and the two make a parallelogram.")
    return " ".join(out) + (" You can move the top along its line." if params.get("move") == "on" else "")


def top_rule(params, shows, ctx=None):
    v = _whole(params, "base", "height", "top")
    if v is None:
        return ["base, height and top are whole numbers"]
    base, height, top = v
    tri, out = params.get("kind") == "triangle", []
    if params.get("copy") == "on" and not tri:
        out.append("copy: on is a triangle's")
    if params.get("move") == "on" and (names_only(params) or params.get("copy") == "on"):
        out.append("move: on takes marks: numbers and copy: off")
    if params.get("move") == "on" and height < 3:
        out.append(f"height: {height} is too low for its number: the picture is as wide as all places of the top together, so move: on takes a height of 3 or more")
    if names_only(params):
        return out + no_shows(shows)
    return out + _exact(shows, {"area": half_text(Fraction(base * height, 2 if tri else 1))})


# circle-angle and polygon-circle (geometry unit 5, abacus #36524).
def rim_text(params):
    """The words for a reader who can't see the circle and the angle at its edge."""
    (c, at), named, has = _whole(params, "centre", "at"), names_only(params), params.get("with")
    ends = "A at the left and B at the right end of a diameter" if c == 180 else "A at the bottom left and B at the bottom right"
    out = [f"A circle with the centre O. On it are the points {ends}, and C on the far side.",
           "C is at the top." if at == 0 else "C is to the left of the top." if named and at < 0 else "C is to the right of the top." if named else
           f"C is {deg(abs(at))} round to the {'right' if at > 0 else 'left'} of the top.",
           "C is joined to A and to B" + ("." if named else f", and the angle there is {deg(c // 2)}.")]
    if has == "centre":
        out.append("O is joined to A and to B" + (", and the angle between them is marked." if named else f", and the angle between them is {deg(c)}."))
    elif has == "inside":
        out.append("P lies in the middle of AC, inside the circle, and is joined to B. The angle at P between PA and PB is marked, and so is the one at C.")
    elif has == "split":
        half = c // 2
        out.append("A dashed line runs from C through O and on." if -at != half else "O lies on the side CB.")
        out.append("OA, OB and OC carry the same stroke: they are equal.")
        if -at == half:
            out.append("The angle at A is marked a, and the angle at C is marked a as well.")
        elif -at < half:
            out.append("The angle at A, between AC and AO, is marked a, and so is the one at C between CA and the dashed line. The angle at B, between BC "
                       "and BO, is marked b, and so is the one at C between the dashed line and CB.")
        else:
            out.append("O lies outside the triangle ABC. The angle at A, between AC and AO, is marked a, and so is the one at C between CA and the dashed "
                       "line, which has CB inside it. The angle at B, between BC and BO, is marked b, and so is the one at C between CB and the dashed line.")
    return " ".join(out) + (" You can move C along the circle." if params.get("move") == "on" else "")


def rim_rule(params, shows, ctx=None):
    v = _whole(params, "centre", "at")
    if v is None:
        return ["centre and at are whole numbers"]
    (c, at), has, out = v, params.get("with"), []
    if c % 2:
        out.append(f"centre is {c}: an even number, so that its half is a whole number of degrees")
    if abs(at) > 170 - c // 2:
        out.append(f"C at {at} stands on A or B or nearer than 10 degrees: at most {170 - c // 2} to either side")
    if params.get("move") == "on" and names_only(params):
        out.append("move: on takes marks: numbers")
    if has in ("split", "inside") and not names_only(params):
        out.append(f"with: {has} takes marks: names")
    if has == "inside" and at > c // 2 - 25:
        out.append(f"with: inside and C at {at}: AC runs through O or close by, and P would lie on O; at most {c // 2 - 25}")
    if has == "split":
        if at > 0 or 0 < abs(-at - c // 2) < 20 or (c == 180 and -at > 70):
            out.append(f"with: split and C at {at}: at the top or left of it, and with O on the side CB or well off it, or the angles are too thin to mark")
    if names_only(params):
        return out + no_shows(shows)
    if "centre" in shows and has != "centre":
        out.append("shows centre without with: centre")
    return out + _exact(shows, {"edge": deg(c // 2), "centre": deg(c)})


def enlarge_size(params):
    """The large rectangle's width and height: both of the small one's times the amount, or both and the amount more."""
    w, h, k = (Fraction(params[x]) for x in ("wide", "high", "amount"))
    return (w * k, h * k) if params["by"] == "times" else (w + k, h + k)


def enlarge_text(params):
    """The words for a reader who can't see the two rectangles in one corner."""
    w, h = params["wide"], params["high"]
    big = [half_text(v) for v in enlarge_size(params)]
    first = f"A rectangle on a grid, {w} wide and {h} high. A dashed line runs from its bottom left corner through its opposite corner and on. "
    if params["by"] == "times" and Fraction(params["amount"]) == 1:
        out = first + "The second rectangle covers it exactly."
    else:
        on = enlarge_size(params)[0] * int(h) == enlarge_size(params)[1] * int(w)
        out = (first + f"A larger rectangle stands on the same bottom left corner, {big[0]} wide and {big[1]} high. "
               + ("Its opposite corner lies on the dashed line." if on else "Its opposite corner lies beside the dashed line."))
    return out + (" You can change the amount, and choose whether it is multiplied or added." if params.get("move") == "on" else "")


def enlarge_rule(params, shows, ctx=None):
    v = _whole(params, "wide", "high")
    if v is None:
        return ["wide and high are whole numbers"]
    out, big = [], enlarge_size(params)
    if max(big) > 16:
        out.append(f"the large rectangle is {half_text(big[0])} by {half_text(big[1])}: at most 16 each way")
    if params.get("move") == "on" and 4 * max(v) > 16:
        out.append("with move: on both sides go up to 4 times: at most 4 wide and 4 high")
    return out + _exact(shows, {"wide": half_text(big[0]), "high": half_text(big[1])})


def cut_lengths(params):
    """AD, DB, AE and EC, with DE parallel to BC."""
    ab, ac, ad = (int(params[x]) for x in ("ab", "ac", "ad"))
    ae = Fraction(ac * ad, ab)
    return {"ad": half_text(Fraction(ad)), "db": half_text(Fraction(ab - ad)), "ae": half_text(ae), "ec": half_text(ac - ae)}


def parallel_text(params):
    """The words for a reader who can't see the triangle and the line parallel to its side."""
    named, has, n = names_only(params), params.get("with"), cut_lengths(params)
    out = ["A triangle ABC, with A at the bottom left, C at the bottom right and B at the top. D is on the side AB and E on the side AC. "
           "The line DE is parallel to BC, and both carry the same arrow."]
    if not named:
        out.append(f"AD is {n['ad']} long and DB is {n['db']}. AE is {n['ae']} and EC is {n['ec']}.")
    if has == "areas":
        out.append("The lines DC and EB are drawn as well. The triangles ADE, DBE and DEC are tinted differently.")
    return " ".join(out) + (" You can move D along AB, and E goes with it." if params.get("move") == "on" else "")


def parallel_cut_rule(params, shows, ctx=None):
    v = _whole(params, "ab", "ac", "ad")
    if v is None:
        return ["ab, ac and ad are whole numbers"]
    (ab, ac, ad), out = v, []
    if not 0 < ad < ab:
        out.append(f"D lies on AB, between its ends: ad is 1 to {ab - 1}")
    if 2 * ac % ab:
        out.append(f"with AB {ab} and AC {ac} the parts of AC aren't whole or halves wherever D stands: twice AC is a multiple of AB")
    if not Fraction(3, 5) <= Fraction(ac, ab) <= 2:
        out.append("AC is between 0.6 and 2 times AB, or the triangle is too thin to read")
    if params.get("move") == "on" and names_only(params):
        out.append("move: on takes marks: numbers")
    if params.get("with") == "areas" and not names_only(params):
        out.append("with: areas takes marks: names")
    return out + (no_shows(shows) if names_only(params) or out else _exact(shows, cut_lengths(params)))


def water_text(params):
    """The words for a reader who can't see how a width across the water is found from one bank."""
    ab, bc, cd = params["ab"], params["bc"], params["cd"]
    out = ("Seen from above. Across the top runs the water, and P is a post on its far bank. A, B and C stand in a row on the near bank, A straight opposite P. "
           "D is below C, away from the water. There is a right angle at A and one at C. The line from P to D runs through B. "
           "So there are two triangles, ABP over the water and CBD on the land.")
    return out + ("" if names_only(params) else f" AB is {ab} long, BC is {bc} and CD is {cd}. The width AP has a question mark.")


def water_rule(params, shows, ctx=None):
    v = _whole(params, "ab", "bc", "cd")
    if v is None:
        return ["ab, bc and cd are whole numbers"]
    ab, bc, cd = v
    out = [] if Fraction(1, 2) <= Fraction(bc, ab) <= 2 and Fraction(1, 2) <= Fraction(cd, bc) <= 2 else ["BC is between half of AB and twice AB, and CD the same to BC, or a triangle is too thin to read"]
    return out + (no_shows(shows) if names_only(params) else [f"over-water doesn't give the width away, so it takes no shows {k}" for k in shows])


def tiles_text(params):
    """The words for a reader who can't see the triangle made of small ones."""
    k = int(params["times"])
    if k == 1:
        out = "One small triangle."
    else:
        up, down = k * (k + 1) // 2, k * (k - 1) // 2
        out = (f"A large triangle made of small ones, all congruent, in {k} rows. Each side of the large one is {k} sides of a small one long. "
               f"{up} of them stand the same way as the large one, and {down} {'is' if down == 1 else 'are'} turned half round. Together they are {k * k}.")
    return out + (" You can change how many times as long the sides are." if params.get("move") == "on" else "")


def _pairs(pts):
    """Places as the page prints them, in their order: (4, 1), (7, 5). Whole numbers, or one decimal for a half."""
    return ", ".join(f"({grid_number(x)}, {grid_number(y)})" for x, y in pts)


GAP_LARGER = 8          # how many times too wide the switch draws the gap


def grown_pieces(st):
    """The four pieces, always in the same order and each as its corners, turning to the left: two triangles and two trapezoids, in the square of 8 by 8 or the rectangle of 13 by 5."""
    if st["laid"] == "square":
        return [[(0, 5), (8, 5), (8, 8)], [(8, 8), (0, 8), (0, 5)], [(0, 0), (5, 0), (3, 5), (0, 5)], [(8, 5), (3, 5), (5, 0), (8, 0)]]
    times = GAP_LARGER if st["gap"] == "larger" else 1
    straight = Fraction(5 * 8, 13)                                   # how high the line from corner to corner stands at 8 across
    low = straight - (straight - 3) * times
    three, four = [(0, 0), (8, 0), (8, low)], [(8, 0), (13, 0), (13, 5), (8, low)]
    return [q for p in (three, four) for q in (p, [(13 - x, 5 - y) for x, y in p])]


def grown_text(params):
    """The words for a reader who can't see the four pieces."""
    if params["laid"] == "square":
        out = "A square of 8 by 8 little squares, cut into four pieces: two triangles, 8 long and 3 high, and two pieces with four corners, 5 high, 5 wide at one end and 3 at the other. "
    else:
        out = "The same four pieces laid as a rectangle, 13 long and 5 high. A triangle and a piece with four corners lie below the line from corner to corner, the other two above it. "
        out += ("Between the lower and the upper pieces is a long thin gap from corner to corner. It is drawn wider than it is: not to scale. " if params["gap"] == "larger"
                else "They seem to fit without a gap. ")
    out += "8 × 8 = 64." if params["laid"] == "square" else "5 × 13 = 65."
    return out + (" You can lay the pieces the other way, and show the gap larger." if params.get("move") == "on" else "")


def grown_rule(params, shows, ctx=None):
    if params.get("laid") == "square" and params.get("gap") == "larger":
        return ["the square has no gap to show larger"]
    return _exact(shows, {"area": "64" if params.get("laid") == "square" else "65"})


def two_lines_meet(st):
    """The angle at C of the triangle that the two lines make with AB, and that place C with A at (0, 0) and B at (1, 0); 0 and None if they are parallel."""
    left, right = int(st["left"]), int(st["right"])
    if left == right:
        return 0, None
    a, b = math.radians(left), math.radians(right)
    far = math.sin(b) / math.sin(b - a)
    return abs(left - right), (far * math.cos(a), far * math.sin(a))


def two_lines_text(params):
    """The words for a reader who can't see the line across and the two lines that it crosses."""
    left, right = int(params["left"]), int(params["right"])
    angle, at = two_lines_meet(params)
    out = f"A level line crosses two others, at A on the left and at B on the right. At each crossing the angle above the level line and to its right is marked: {left}° at A and {right}° at B. "
    out += "The two lines never meet." if at is None else f"The two lines meet {'above' if at[1] > 0 else 'below'} the level line, and the triangle's angle there is {angle}°" + (", outside the picture." if abs(at[1]) > 2 or not -1 <= at[0] <= 2 else ".")
    return out + (" You can turn the line at B." if params.get("move") == "on" else "")


def two_lines_rule(params, shows, ctx=None):
    if _whole(params, "left", "right") is None:
        return ["left and right are whole degrees"]
    angle, at = two_lines_meet(params)
    return _exact(shows, {"meet": "never" if at is None else f"{angle}°"})


def house_ways(st):
    """The houses, and how far the place P is from each."""
    return [(n, math.hypot(int(st["x"]) - x, int(st["y"]) - y)) for n, x, y in grid_points(st["points"])]


def middle_lines(points):
    """For AB, and with a third house for AC and BC too: the middle, and the direction at a right angle to the side."""
    at = {n: (x, y) for n, x, y in points}
    out = []
    for a, b in (("A", "B"), ("A", "C"), ("B", "C")):
        if a in at and b in at:
            (ax, ay), (bx, by) = at[a], at[b]
            out.append((a, b, (Fraction(ax + bx, 2), Fraction(ay + by, 2)), (ay - by, bx - ax)))
    return out


def middle_line_text(params):
    """The words for a reader who can't see the houses, the place P and the middle lines."""
    x, y, pts = int(params["x"]), int(params["y"]), grid_points(params["points"])
    houses = [f"{n} {point_text(a, b)}" for n, a, b in pts]
    out = f"A grid from 0 to 10, across and up. Houses stand at {', '.join(houses[:-1])} and {houses[-1]}. A place P is at {point_text(x, y)}. "
    out += "Its distances are: " + ", ".join(f"{d:.2f} to {n}" for n, d in house_ways(params)) + "."
    if params["lines"] == "yes":
        many = len(pts) == 3
        out += (" The middle lines of AB, AC and BC are drawn dashed, each through the middle of its side and at a right angle to it. They meet at one point."
                if many else " The middle line of AB is drawn dashed, through the middle of AB and at a right angle to it.")
        on = [a + b for a, b, m, d in middle_lines(pts) if (x - m[0]) * d[1] == (y - m[1]) * d[0]]
        out += (" P lies on all three of them." if len(on) == 3 else f" P lies on the one of {on[0]}." if many else " P lies on it.") if on else " P lies on none of them." if many else " P doesn't lie on it."
    return out + (" You can move P, and show or hide the dashed lines." if params.get("move") == "on" else "")


def middle_line_rule(params, shows, ctx=None):
    pts = grid_points(params["points"]) if "points" in params else None
    if pts is None:
        return []
    at = [p[1:] for p in pts]
    if [p[0] for p in pts] not in (list("AB"), list("ABC")):
        return ["points: is two houses, A and B, or three, A, B and C"]
    if any(not 0 <= n <= 10 for p in at for n in p) or len(set(at)) < len(at):
        return ["a house off the grid, or two in one place"]
    if len(at) == 3 and turn(*at) == 0:
        return ["three houses on one line: their middle lines never meet"]
    return _exact(shows, {"p" + n.lower(): f"{d:.2f}" for n, d in house_ways(params)})


CIRCLE_PLACES = (45, 160, 275, 110, 355, 225)       # degrees from the right, to the left; the first n of them, not evenly spaced, no three lines in one place


def circle_parts(n):
    """The points on the circle, the crossings inside, and the parts, counted from the drawing itself: corners, edges and Euler's rule."""
    pts = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in CIRCLE_PLACES[:n]]
    lines = list(itertools.combinations(range(n), 2))
    inside, on = [], {q: 0 for q in lines}
    for p, q in itertools.combinations(lines, 2):
        if len({*p, *q}) < 4:
            continue
        (ax, ay), (bx, by), (cx, cy), (dx, dy) = pts[p[0]], pts[p[1]], pts[q[0]], pts[q[1]]
        d = (bx - ax) * (dy - cy) - (by - ay) * (dx - cx)
        if abs(d) < 1e-9:
            continue
        s, t = ((cx - ax) * (dy - cy) - (cy - ay) * (dx - cx)) / d, ((cx - ax) * (by - ay) - (cy - ay) * (bx - ax)) / d
        if 0 < s < 1 and 0 < t < 1:
            inside.append((ax + s * (bx - ax), ay + s * (by - ay)))
            on[p] += 1
            on[q] += 1
    edges = n + sum(k + 1 for k in on.values())
    return pts, inside, edges - (n + len(inside)) + 1


def parts_text(params):
    """The words for a reader who can't see the circle with its points and their lines."""
    n = int(params["points"])
    out = f"A circle with {n} points on it, not evenly spaced. Every point is joined to every other by a straight line. The lines cut the circle into {circle_parts(n)[2]} parts."
    return out + (" You can choose from 2 to 6 points." if params.get("move") == "on" else "")


def parts_rule(params, shows, ctx=None):
    v = _whole(params, "points")
    return [] if v is None or not 2 <= v[0] <= 6 else _exact(shows, {"parts": str(circle_parts(v[0])[2])})


def middles_corners(st):
    """The four corners of middles; C stands where its two controls put it."""
    pts = [p[1:] for p in grid_points(st["points"])]
    return pts[:2] + [(int(st.get("x", pts[2][0])), int(st.get("y", pts[2][1])))] + pts[3:]


def middles_of(pts):
    return [(Fraction(p[0] + q[0], 2), Fraction(p[1] + q[1], 2)) for p, q in zip(pts, pts[1:] + pts[:1])]


def middles_text(params):
    """The words for a reader who can't see the figure with four corners and the one that its middles make."""
    pts = middles_corners(params)
    out = (f"A grid from 0 to 10, across and up. A figure with the corners A {point_text(*pts[0])}, B {point_text(*pts[1])}, C {point_text(*pts[2])} and D {point_text(*pts[3])}. "
           f"The middles of its sides AB, BC, CD and DA are {_pairs(middles_of(pts))}. They are joined in this order, and they make a parallelogram.")
    return out + (" You can move the corner C." if params.get("move") == "on" else "")


def middles_rule(params, shows, ctx=None):
    pts = grid_points(params["points"]) if "points" in params else None
    if pts is None:
        return []
    if [p[0] for p in pts] != list("ABCD"):
        return ["points: is four corners, A, B, C and D in this order"]
    at = [p[1:] for p in pts]
    if any(not 0 <= n <= 10 for p in at for n in p) or len(set(at)) < 4:
        return ["a corner off the grid, or two in one place"]
    return grid_outline(at) + _exact(shows, {"middles": _pairs(middles_of(at))})


def shore_ways(st):
    """From A to the shore and on to B, as two lengths."""
    a, b, across, at = (int(st[k]) for k in ("a", "b", "across", "at"))
    return math.hypot(at, a), math.hypot(across - at, b)


def shore_text(params):
    """The words for a reader who can't see the two places, the shore and the way."""
    a, b, across, at = (int(params[k]) for k in ("a", "b", "across", "at"))
    p, q = shore_ways(params)
    out = (f"A grid. The shore is the x axis, and the land is above it. A is at (0, {a}) and B at ({across}, {b}). A way goes from A to the shore at ({at}, 0), and from there to B. "
           f"The first part is {p:.2f} long and the second {q:.2f}, together {p + q:.2f}.")
    if params["folded"] == "yes":
        straight = a * (across - at) == b * at
        out += (f" B is also folded over the shore, to B' ({across}, −{b}). A dashed line goes from the shore on to B', as long as the second part. "
                + ("The way from A to B' is straight." if straight else "The way from A to B' has a bend at the shore."))
    return out + (" You can move the place at the shore, and fold B over." if params.get("move") == "on" else "")


def shore_rule(params, shows, ctx=None):
    v = _whole(params, "a", "b", "across", "at")
    if v is None:
        return ["a, b, across and at are whole numbers"]
    if v[3] > v[2]:
        return [f"at {v[3]}: beyond B, which is {v[2]} across"]
    return _exact(shows, {"way": f"{sum(shore_ways(params)):.2f}"})


def image_of(name, st):
    """Where slide, fold and turn put the corners of a figure."""
    pts = [p[1:] for p in grid_points(st["points"])]
    if name == "slide":
        return [(x + int(st["across"]), y + int(st["up"])) for x, y in pts]
    if name == "fold":
        k = int(st["at"])
        return [(y, x) if st["line"] == "diagonal" else (2 * k - x, y) if st["line"] == "upright" else (x, 2 * k - y) for x, y in pts]
    cx, cy = int(st["x"]), int(st["y"])
    out = [(x - cx, y - cy) for x, y in pts]
    for _ in range(int(st["quarters"])):
        out = [(-y, x) for x, y in out]
    return [(x + cx, y + cy) for x, y in out]


def off_grid(pts):
    return any(abs(n) > 8 for p in pts for n in p)


def image_text(name):
    """The words for a reader who can't see a figure and its image after a slide, a fold or a turn."""
    def text(params):
        pts, img = grid_points(params["points"]), image_of(name, params)
        named = lambda ps, mark="": ", ".join(f"{p[0]}{mark} {point_text(*q)}" for p, q in zip(pts, ps))
        out = f"A grid from −8 to 8, across and up. A figure with the corners {named([p[1:] for p in pts])}. "
        if name == "slide":
            a, u = int(params["across"]), int(params["up"])
            ways = [f"{abs(n)} {w[n < 0]}" for n, w in ((a, ("to the right", "to the left")), (u, ("up", "down"))) if n]
            out += f"Every point slides {' and '.join(ways)}. " if ways else "It hasn't moved. "
        elif name == "fold":
            k = signed(int(params["at"]))
            out += "It is folded over the dashed line " + {"upright": f"x = {k}", "level": f"y = {k}", "diagonal": "y = x"}[params["line"]] + ". "
        else:
            q = int(params["quarters"])
            out += (f"It is turned about the point {point_text(int(params['x']), int(params['y']))}, " + {1: "a quarter turn to the left. ", 2: "a half turn. ", 3: "three quarter turns to the left, as far as one to the right. "}[q]) if q else f"It can turn about the point {point_text(int(params['x']), int(params['y']))}, and it hasn't moved. "
        out += f"Its image has the corners {named(img, chr(39))}."
        return out + ({"slide": " You can slide it on.", "fold": " You can move the line.", "turn": " You can turn it, a quarter at a time."}[name] if params.get("move") == "on" else "")
    return text


def image_rule(name):
    def rule(params, shows, ctx=None):
        pts = grid_points(params["points"]) if "points" in params else None
        need = {"slide": ("across", "up"), "fold": ("at",), "turn": ("x", "y", "quarters")}[name]
        if pts is None or _whole(params, *need) is None or name == "fold" and "line" not in params:
            return []
        at = [p[1:] for p in pts]
        if not 3 <= len(pts) <= 6 or "" in [p[0] for p in pts] or len({p[0] for p in pts}) < len(pts):
            return ["points: is three to six corners, each with its own letter"]
        out = grid_outline(at)
        if off_grid(at) or off_grid(image_of(name, params)):
            out.append("the figure or its image leaves the grid from −8 to 8")
        if name == "fold" and params["line"] == "diagonal" and (int(params["at"]) or params.get("move") == "on"):
            out.append("line: diagonal is y = x, a still with at: 0")
        return out + _exact(shows, {"image": _pairs(image_of(name, params))})
    return rule


def layers_text(params):
    """The words for a reader who can't see the box and its cubes."""
    long, wide, high, up = (int(params[k]) for k in ("long", "wide", "high", "up"))
    some = "no layer of cubes yet" if up == 0 else "one layer of cubes" if up == 1 else f"{up} layers of cubes"
    out = (f"A box of glass, {long} long, {wide} wide and {high} high, seen from the front and a little from above. On its floor there is room for "
           f"{long} by {wide} cubes with sides of 1. There {'are' if up > 1 else 'is'} {some} in it, {long * wide * up} cubes together.")
    return out + (" You can put layers in and take them out." if params.get("move") == "on" else "")


def layers_rule(params, shows, ctx=None):
    v = _whole(params, "long", "wide", "high", "up")
    if v is None:
        return ["long, wide, high and up are whole numbers"]
    if v[3] > v[2]:
        return [f"up {v[3]}: more layers than the box is high, {v[2]}"]
    return _exact(shows, {"count": str(v[0] * v[1] * v[3])})


def unrolled_pieces(params):
    """The flat pieces, width by height; a circle is ("disc", radius). A length round the tin is a number times π."""
    if params["solid"] == "tin":
        r, h = float(params["radius"]), float(params["high"])
        return [("disc", r), ("disc", r), ("side", 2 * math.pi * r, h)]
    a, b, c = (float(params[k]) for k in ("long", "wide", "high"))
    return [("side", a, b)] * 2 + [("side", a, c)] * 2 + [("side", b, c)] * 2


def unrolled_text(params):
    """The words for a reader who can't see the solid and its surface laid out flat."""
    named, laid = names_only(params), params["open"] == "yes"
    if params["solid"] == "tin":
        size = "with the radius r and the height h" if named else f"with a radius of {params['radius']} and a height of {params['high']}"
        way = "2 × π × r" if named else f"2 × π × {params['radius']}"
        out = (f"A tin {size}, laid out flat. Its side is a rectangle. It is as long as the way round the tin, {way}, and as high as the tin. Above it lies the lid and below it the floor, two equal circles."
               if laid else f"A tin {size}, closed. A dashed line runs straight up its side. That is where it can be cut.")
    else:
        size = "a long, b wide and c high" if named else f"{params['long']} long, {params['wide']} wide and {params['high']} high"
        out = (f"A box, {size}, laid out flat. It is made of six rectangles, and there are two of each kind: floor and lid, front and back, left and right."
               if laid else f"A box, {size}, closed. The edges that you can't see are dashed.")
    return out + (" You can open it and close it." if params.get("move") == "on" else "")


def unrolled_rule(params, shows, ctx=None):
    keys = ("radius", "high") if params.get("solid") == "tin" else ("long", "wide", "high")
    other = [k for k in ("radius", "long", "wide") if k in params and k not in keys]
    if other:
        return [f"solid: {params.get('solid')} takes no {other[0]}"]
    if any(k not in params for k in keys):
        return []       # needed() makes the missing one a finding
    v = [float(params[k]) for k in keys]
    out = [] if max(v) <= 4 * min(v) else ["one length is more than 4 times another, too thin to read"]
    return out + [f"unrolled gives no area away, so it takes no shows {k}" for k in shows]


# The cube from (0, 0, 0) to (1, 1, 1), and the three pyramids with their tip at (0, 0, 0): each stands on a face that doesn't meet it.
THIRDS = {"right": [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], "back": [(0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)], "top": [(0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]}


def thirds_text(params):
    """The words for a reader who can't see the cube and its three pyramids. No number but how many there are."""
    if params["apart"] == "no":
        out = ("A cube, made of three pyramids in three tints. All three have their tip in the same corner of the cube, in front at the bottom left. "
               "Each stands on one of the three faces that don't meet that corner: the one on the right, the one at the back and the one on top.")
    else:
        out = ("The three pyramids of the cube, moved apart. They are equal. Each has a square for its base, and its tip stands straight above a corner of that square, as high as the square is wide.")
    return out + (" You can move them apart and together." if params.get("move") == "on" else "")


def half_ball_text(params):
    """The words for a reader who can't see the half ball, the cylinder with the cone cut out, and their two slices."""
    r, x, named = int(params["radius"]), int(params["at"]), names_only(params)
    out = ("Two solids stand on one table, equally high. On the left is half a ball, its flat side down. On the right is a cylinder, as wide as the half ball, and a cone is cut out of it. "
           "The cone's tip is in the middle of the floor, and at the top it is as wide as the cylinder. A flat cut goes through both at the same height, and under each solid you see its slice from above: a disc on the left and a ring on the right.")
    if named:
        return out + " The radius is marked r, and the height of the cut x. In the half ball, x, the radius of the disc and a radius r make a right triangle. In the cylinder the cone is x wide at the cut, from its middle to its edge, and the cylinder is r wide."
    out += f" The radius is {r}, and the cut is at the height {x}. The ring has the outer radius {r} and the inner radius {x}. Disc and ring are both {r * r - x * x} times π large."
    return out + (" You can move the cut up and down." if params.get("move") == "on" else "")


def half_ball_rule(params, shows, ctx=None):
    v = _whole(params, "radius", "at")
    if v is None:
        return ["radius and at are whole numbers"]
    if v[1] > v[0]:
        return [f"at {v[1]}: above the top, the radius is {v[0]}"]
    if names_only(params):
        return no_shows(shows) + (["marks: names is a still, move: off"] if params.get("move") == "on" else []) + ([] if 0 < v[1] < v[0] else ["marks: names needs a cut between floor and top"])
    return _exact(shows, {"slice": str(v[0] ** 2 - v[1] ** 2)})


def cubes_text(params):
    """The words for a reader who can't see the cube made of small ones."""
    k = int(params["times"])
    out = "One small cube." if k == 1 else (f"A large cube made of small ones. Each side of the large one is {k} sides of a small one long. There are {k} layers with {k * k} small cubes in each, together {k ** 3}.")
    return out + (" You can change how many times as long the sides are." if params.get("move") == "on" else "")


def three_text(params):
    """The words for a reader who can't see the right triangle and the height on its hypotenuse."""
    p, q, named, has = params["left"], params["right"], names_only(params), params.get("with")
    out = ["A right triangle ABC lies on its hypotenuse AB, with the right angle at C, at the top. The height from C meets AB at H, at a right angle.",
           "The part AH is marked p, HB is marked q, and the height is marked h." if named else f"AH is {p} long, and HB is {q}."]
    if has == "angles":
        out.append("The angle at A and the angle at C on B's side are marked alike. The angle at B and the angle at C on A's side are marked alike, in another way.")
    elif has == "circle":
        out.append("A half circle over AB goes through C. The middle of AB is its centre.")
    return " ".join(out)


def three_rule(params, shows, ctx=None):
    v = _whole(params, "left", "right")
    if v is None:
        return ["left and right are whole numbers"]
    p, q = v
    out = [f"parts of {p} and {q}: at most 9 times each other, or a triangle is too thin to read"] if max(p, q) > 9 * min(p, q) else []
    return out + (no_shows(shows) if names_only(params) else [f"three-triangles prints only the two parts it was given, so it takes no shows {k}" for k in shows])


def tangent_text(params):
    """The words for a reader who can't see the circle and the lines that touch it."""
    r, d, has = int(params["radius"]), int(params["distance"]), params.get("with")
    if has == "why":
        return ("A circle with the centre O, and a line that touches it at T. OT is a radius, and there is a right angle at T. Q is another point of the line. "
                "It lies outside the circle, and a dashed line joins it to O.")
    if has == "both":
        return ("A circle with the centre O, and a point P outside it. Two lines from P touch the circle, one at S and one at T. OS, OT and OP are drawn, "
                "with a right angle at S and one at T. PS and PT carry the same stroke: they are equal.")
    return ("A circle with the centre O, and a point P outside it. A line from P touches the circle at T. OT and OP are drawn, with a right angle at T."
            + ("" if names_only(params) else f" OT is {r} long, and OP is {d}."))


def tangent_rule(params, shows, ctx=None):
    v = _whole(params, "radius", "distance")
    if v is None:
        return ["radius and distance are whole numbers"]
    (r, d), out = v, []
    if not 1.2 * r <= d <= 3 * r:
        out.append(f"a point {d} from the centre of a circle of radius {r}: between 1.2 and 3 times the radius, or the figure can't be read")
    if params.get("with") != "one" and not names_only(params):
        out.append(f"with: {params.get('with')} takes marks: names")
    return out + (no_shows(shows) if names_only(params) else [f"tangent prints the two lengths it was given, so it takes no shows {k}" for k in shows])


POLE = 1.35     # how far the pole's top is from O, with the Earth's radius as 1: long enough to see, and its ray still meets the ground at 40


def pole_text(params):
    """The words for a reader who can't see the Earth, the pole and the sun's rays."""
    a, named = int(params["angle"]), names_only(params)
    return ("A circle for the Earth, with its centre O. The sun's rays come from the right, all parallel. S is on the edge, straight to the right of O: a ray "
            "that falls on S points at O. A is farther up on the edge. A pole stands upright there, and a dashed line carries it on down to O. One ray passes "
            "the pole's top and reaches the ground beyond it. "
            + ("The angle at the pole's top, between the pole and that ray, is marked a, and so is the angle at O, between OS and OA." if named else
               f"The angle at the pole's top, between the pole and that ray, is {deg(a)}, and the angle at O, between OS and OA, is {deg(a)} as well.")
            + (" You can move A along the edge." if params.get("move") == "on" else ""))


def pole_rule(params, shows, ctx=None):
    v = _whole(params, "angle")
    if v is None:
        return ["angle is a whole number"]
    out = ["move: on takes marks: numbers"] if params.get("move") == "on" and names_only(params) else []
    return out + (no_shows(shows) if names_only(params) else _exact(shows, {"angle": deg(v[0])}))


def polygon_ways(n):
    """Half of the way round the polygon of n sides inside a circle of radius 1, and round the one outside: from the hexagon by
    halving its arcs, as circ-01 does it, each new side the hypotenuse over half of the old one and what the radius has beyond it."""
    with decimal.localcontext() as c:
        c.prec, side, k = 40, decimal.Decimal(1), 6
        while True:
            height = (1 - side * side / 4).sqrt()
            if k == n:
                return tuple(str(v.quantize(decimal.Decimal("0.0001"))) for v in (n * side / 2, n * side / 2 / height))
            side, k = (side * side / 4 + (1 - height) ** 2).sqrt(), 2 * k


def polygon_text(params):
    n, named, has = int(params["sides"]), names_only(params), params.get("with")
    if has == "step":
        return ("Part of a circle with the centre O. A and B are neighbouring corners of the hexagon inside it, and M is the middle of the side AB. The line OM "
                "stands at a right angle to AB and is carried on to the point P on the circle. A dashed line joins A and P: the first side of the polygon "
                "with 12 sides.")
    out = [f"A circle of radius 1, and inside it a polygon with {n} equal sides, its corners on the circle."]
    if has == "spokes":
        out.append(f"Lines from the centre to the corners cut it into {n} triangles.")
    if has == "both":
        out.append(f"Outside it is another one with {n} equal sides, and each side touches the circle.")
    if not named:
        out.append(f"Half of the way round the inner one is {polygon_ways(n)[0]}" + (f", and round the outer one {polygon_ways(n)[1]}." if has == "both" else "."))
    return " ".join(out) + (" You can change the number of sides." if params.get("move") == "on" else "")


def polygon_rule(params, shows, ctx=None):
    if params.get("sides") not in ("6", "12", "24", "48", "96"):
        return ["sides is one of 6, 12, 24, 48 and 96"]
    has, out = params.get("with"), []
    if params.get("move") == "on" and names_only(params):
        out.append("move: on takes marks: numbers")
    if has == "step" and (params["sides"] != "6" or not names_only(params)):
        out.append("with: step takes sides: 6 and marks: names")
    if names_only(params):
        return out + no_shows(shows)
    if "outside" in shows and has != "both":
        out.append("shows outside without with: both")
    return out + _exact(shows, dict(zip(("inside", "outside"), polygon_ways(int(params["sides"])))))


def slices_text(params):
    """The words for a reader who can't see the slices. No number but how many there are."""
    n = int(params["count"])
    out = f"A circle cut into {n} equal slices from its centre, {n // 2} of them light and {n // 2} dark in turn. A slice's side is the radius r."
    if params.get("step") == "1":
        out = (f"The {n} slices of a circle lie side by side, the light ones with the point up and the dark ones with the point down. A slice's side is the "
               "radius r. Each long edge is made of half of the circle's edge, in " + f"{n // 2} curved pieces.")
    return out + (" You can change the number of slices, and lay them out or back." if params.get("move") == "on" else "")


# T249, the first six controls (A222; docs/proposals/2026-12-11-figures-controls.md, abacus #22253). Each widget with
# control rows has a state function: given its parameters with the controls' values laid over them, (its readouts,
# what its drawing must show). walk() calls it at every state the controls reach and holds each readout exact, and
# each widget's facts to a second reading of its own; --states exports the states for primer's probe.
def protractor_state(st):
    a = int(st["angle"])
    kind = "acute" if a < 90 else "right" if a == 90 else "obtuse" if a < 180 else "straight"
    return ({"angle": deg(a), "other": deg(180 - a), "kind": kind},
            {"square": a == 90, "zero": "second" if st.get("flip") == "on" else "first"})


def arms_state(st):
    return {}, {"angle": int(st["angle"]), "longer": st.get("arm", "first"), "names": ["vertex", "arm", "arm", "A", "B", "C"]}


def crossing_state(st):
    b = int(st["b"])
    return {"a": deg(180 - b), "b": deg(b), "c": deg(180 - b), "d": deg(b)}, {"alike": [["a", "c"], ["b", "d"]]}


def triangle_state(st):
    a, frm = int(st["angle"]), st.get("from", "a")
    up, ground = ("opposite", "adjacent") if frm == "a" else ("adjacent", "opposite")
    return ({"angle": deg(a)}, {"marked": frm.upper(), "upright": up, "ground": ground, "long": "hypotenuse",
                                "B": "B", "hyp": f"{st.get('hyp')} {st.get('unit')}"})


def polar_state(st):
    x, y = int(st["x"]), int(st["y"])
    return {"point": point_text(x, y)}, {"twin": st.get("twin") == "atan" and x < 0}


def dice_state(st):
    cells = dice_cells(st["event"])
    return {"count": f"{len(cells)} of 36"}, {"cells": [list(c) for c in cells]}


def grid_state(st):
    x, y = int(st["x"]), int(st["y"])
    return {"point": point_text(x, y)}, {"across": x, "up": y}


def corner_state(st):
    a, b = int(st["a"]), int(st["b"])
    return ({"a": deg(a), "b": deg(b), "c": deg(180 - a - b)},
            {"strokes": ["AB", "AC", "BC"] if a == b == 60 else ["AC", "BC"] if a == b else []})


def four_state(st):
    a, b, slid = int(st["a"]), int(st["b"]), int(st["slid"])
    return {"left": str((a + b) ** 2 - 2 * a * b)}, {"triangles": four_places(a, b, slid)}


def cut_state(st):
    v = [int(st[k]) for k in ("base", "height", "lean", "strips", "step")]
    return {"area": str(v[0] * v[1])}, {"pieces": cut_pieces(*v)}


def top_state(st):
    base, height, top = (int(st[k]) for k in ("base", "height", "top"))
    return ({"area": half_text(Fraction(base * height, 2 if st["kind"] == "triangle" else 1))},
            {"corners": top_corners(st["kind"], base, height, top), "foot": top, "outside": not 0 <= top <= base})


def rim_state(st):
    c, at = int(st["centre"]), int(st["at"])
    return {"edge": deg(c // 2), "centre": deg(c)}, {"A": c // 2 - 180, "B": 180 - c // 2, "C": at}


def enlarge_state(st):
    big = enlarge_size(st)
    return {"wide": half_text(big[0]), "high": half_text(big[1])}, {"small": (int(st["wide"]), int(st["high"])), "large": big}


def parallel_state(st):
    ab, ac, ad = int(st["ab"]), int(st["ac"]), int(st["ad"])
    return cut_lengths(st), {"D": Fraction(ad, ab), "E": Fraction(ad, ab)}


def tiles_state(st):
    k = int(st["times"])
    return {"count": str(k * k)}, {"rows": [2 * r + 1 for r in range(k)], "side": k}


def pole_state(st):
    a = int(st["angle"])
    return {"angle": deg(a)}, {"A": a, "pole": POLE, "ray": 180}


def polygon_state(st):
    return dict(zip(("inside", "outside"), polygon_ways(int(st["sides"])))), {"corners": int(st["sides"])}


def middles_state(st):
    pts = middles_corners(st)
    return {"middles": _pairs(middles_of(pts))}, {"corners": pts, "inner": middles_of(pts)}


def grown_state(st):
    return {"area": "64" if st["laid"] == "square" else "65"}, {"pieces": grown_pieces(st), "note": st["gap"] == "larger"}


def two_lines_state(st):
    angle, at = two_lines_meet(st)
    return {"meet": "never" if at is None else f"{angle}°"}, {"at": at}


def middle_line_state(st):
    return ({"p" + n.lower(): f"{d:.2f}" for n, d in house_ways(st)},
            {"lines": middle_lines(grid_points(st["points"])) if st["lines"] == "yes" else []})


def parts_state(st):
    pts, inside, parts = circle_parts(int(st["points"]))
    return {"parts": str(parts)}, {"points": pts, "inside": inside}


def shore_state(st):
    p, q = shore_ways(st)
    return {"way": f"{p + q:.2f}"}, {"parts": (p, q), "folded": (int(st["across"]), -int(st["b"])) if st["folded"] == "yes" else None}


def image_state(name):
    return lambda st: ({"image": _pairs(image_of(name, st))}, {"image": image_of(name, st)})


def layers_state(st):
    long, wide, up = (int(st[k]) for k in ("long", "wide", "up"))
    return {"count": str(long * wide * up)}, {"cubes": [(x, y, z) for z in range(up) for y in range(wide) for x in range(long)]}


def unrolled_state(st):
    return {}, {"pieces": unrolled_pieces(st) if st["open"] == "yes" else []}


def thirds_state(st):
    return {}, {"tip": (0, 0, 0), "bases": dict(THIRDS)}


def half_ball_state(st):
    r, x = int(st["radius"]), int(st["at"])
    return {"slice": str(r * r - x * x)}, {"disc": math.sqrt(max(0, r * r - x * x)), "outer": r, "inner": x}


def cubes_state(st):
    k = int(st["times"])
    return {"count": str(k ** 3)}, {"layers": [k * k] * k}


def slices_state(st):
    n, laid = int(st["count"]), st["step"] == "1"
    return {}, {"up": n // 2, "down": n // 2, "turn": 360 / n, "long": n // 2 if laid else 0}


STATES = {"grown-square": grown_state, "two-lines": two_lines_state, "middle-line": middle_line_state, "circle-parts": parts_state, "middles": middles_state, "shore": shore_state, "slide": image_state("slide"), "fold": image_state("fold"), "turn": image_state("turn"), "layers": layers_state, "unrolled": unrolled_state, "three-pyramids": thirds_state, "half-ball": half_ball_state, "cubes": cubes_state, "enlarge": enlarge_state, "parallel-cut": parallel_state, "tiles": tiles_state, "pole-shadow": pole_state, "slices": slices_state, "circle-angle": rim_state, "polygon-circle": polygon_state, "cut-slide": cut_state, "slide-top": top_state, "four-triangles": four_state, "triangle": corner_state, "grid": grid_state, "protractor": protractor_state, "angle-arms": arms_state, "crossing": crossing_state,
          "right-triangle": triangle_state, "polar-point": polar_state, "dice-grid": dice_state}
# The states the controls never stop on: polar-point's O, which has no angle, a triangle with less than 30 at C, and a single strip
# put above others.
NEVER = {"grown-square": lambda st: st["laid"] == "square" and st["gap"] == "larger",
         "parallel-cut": lambda st: int(st["ad"]) >= int(st["ab"]),
         "polar-point": lambda st: int(st["x"]) == 0 and int(st["y"]) == 0,
         "triangle": lambda st: int(st["a"]) + int(st["b"]) > 150,
         "circle-angle": lambda st: abs(int(st["at"])) > 170 - int(st["centre"]) // 2,
         "cut-slide": lambda st: int(st["strips"]) == 1 and int(st["step"]) == 2,
         "middles": lambda st: len(set(middles_corners(st))) < 4,
         "shore": lambda st: int(st["at"]) > int(st["across"]),
         "slide": lambda st: off_grid(image_of("slide", st)),
         "fold": lambda st: off_grid(image_of("fold", st)),
         "layers": lambda st: int(st["up"]) > int(st["high"]),
         "half-ball": lambda st: int(st["at"]) > int(st["radius"])}
EXACT = re.compile(r"(?:3\.\d{4}|−?\d+°|\d+(?:\.5)?|\d+ of 36|\d+\.\d\d|\((?:−?\d+(?:\.5)?), (?:−?\d+(?:\.5)?)\)(?:, \((?:−?\d+(?:\.5)?), (?:−?\d+(?:\.5)?)\))*|acute|right|obtuse|straight|never)")


def controlled(name, params):
    """Whether a fence's controls apply: polar-point's and grid's only with drag: on (its still points stay still), triangle's,
    four-triangles', cut-slide's, slide-top's and the circle figures' only with move: on, and none on a names-only figure (A226: a still, with no number to read)."""
    if name in ("triangle", "four-triangles", "cut-slide", "slide-top", "circle-angle", "polygon-circle", "slices", "pole-shadow", "enlarge", "parallel-cut", "tiles", "layers", "unrolled", "three-pyramids", "half-ball", "cubes", "middles", "shore", "slide", "fold", "turn", "circle-parts", "middle-line", "two-lines", "grown-square"):
        return params.get("move") == "on"
    return (name not in ("polar-point", "grid") or params.get("drag") == "on") and params.get("marks") != "names"


def needed(name, params, key):
    """Whether a fence must give a parameter: every one WIDGETS lists, except number-line's start and step with op none,
    and right-triangle's hyp and unit with marks: names, where nothing printed uses them (A226; primer #22583)."""
    if name == "number-line" and params.get("op") == "none" and key in ("start", "step"):
        return False
    if name == "right-triangle" and params.get("marks") == "names" and key in ("hyp", "unit"):
        return False
    if name == "grid" and key in ("points", "labels", "lines", "names", "meet", "join", "cuts", "steps"):       # grid_rule says when each is due
        return False
    if name == "unrolled" and key in ("radius", "long", "wide"):       # the tin has a radius, the box a length and a width
        return (key == "radius") == (params.get("solid") == "tin")
    return True


def reach(controls, params, never=None):
    """Every state the controls reach from a fence's parameters, as a dict of parameters with the controls' values
    laid over them; never names the states the controls skip."""
    states = [dict(params)]
    for key, (typ, args) in controls.items():
        vals = [str(v) for v in range(int(args[0]), int(args[1]) + 1)] if typ == "number" else list(args)
        states = [{**s, key: v} for s in states for v in vals]
    return [s for s in states if not (never and never(s))]


def second_reading(name, st, shows, drawn):
    """Each widget's facts read a second way, from the state alone (abacus #22253's plants in this layer)."""
    out = []
    num = lambda t: int(t.replace("−", "-").rstrip("°")) if re.fullmatch(r"−?\d+°", t or "") else None
    if name == "protractor":
        a = int(st["angle"])
        if not 1 <= a <= 180:
            out.append(f"the drag reaches {a}: it runs 1 to 180, and the lesson has no angle of 0")
        if num(shows.get("angle")) != a or num(shows.get("other")) is None or num(shows["angle"]) + num(shows["other"]) != 180:
            out.append(f"at {a}: the two scales read {shows.get('angle')!r} and {shows.get('other')!r}, which do not add to 180")
        if a == 180 and shows.get("other") != "0°":
            out.append(f"at 180 the other scale reads {shows.get('other')!r}: it is 0°, its own end")
        want = {89: "acute", 90: "right", 91: "obtuse", 179: "obtuse", 180: "straight"}.get(a)
        if want and shows.get("kind") != want:
            out.append(f"at {a} the kind is {shows.get('kind')!r}: it is {want}")
        if drawn.get("square") != (a == 90):
            out.append(f"at {a} the corner square is {'drawn' if drawn.get('square') else 'not drawn'}")
    elif name == "angle-arms":
        if not 1 <= int(st["angle"]) <= 179 or drawn.get("angle") != int(st["angle"]):
            out.append(f"at {st['angle']} (arm {st.get('arm')} longer) the drawn angle is {drawn.get('angle')}")
        if shows:
            out.append(f"angle-arms prints {shows}: it prints no number")
    elif name == "crossing":
        b = int(st["b"])
        if not 1 <= b <= 179:
            out.append(f"the turn reaches b = {b}: it runs 1 to 179")
        a, bb, c, d = (num(shows.get(k)) for k in "abcd")
        if None in (a, bb, c, d) or bb != b or a + bb != 180 or a != c or bb != d:
            out.append(f"at b = {b}: a, b, c, d read {[shows.get(k) for k in 'abcd']}")
    elif name == "right-triangle":
        if re.search(r"\d", str(drawn.get("B"))) or any(re.search(r"\d", str(v)) for k, v in shows.items() if k != "angle"):
            out.append(f"at {st['angle']} from {st.get('from')}: B carries a number ({drawn.get('B')!r}); it is named only")
        if {drawn.get("upright"), drawn.get("ground")} != {"opposite", "adjacent"} or \
                (drawn.get("upright") == "opposite") != (st.get("from") == "a"):
            out.append(f"from {st.get('from')}: the upright side is named {drawn.get('upright')!r}")
    elif name == "polar-point":
        x, y = int(st["x"]), int(st["y"])
        if x == 0 and y == 0:
            out.append("a state at O: the drag never stops on O, which has no angle")
        if "-" in shows.get("point", ""):
            out.append(f"at ({x}, {y}) the point reads {shows.get('point')!r}: its minus is the lesson's −, not a hyphen")
        if drawn.get("twin") != (st.get("twin") == "atan" and x < 0):
            out.append(f"at ({x}, {y}) the twin is {'drawn' if drawn.get('twin') else 'not drawn'}: it is drawn exactly "
                       f"left of the y axis")
    elif name == "grid":
        x, y = int(st["x"]), int(st["y"])
        read = re.fullmatch(r"\((−?\d+), (−?\d+)\)", shows.get("point", ""))
        if not read or [int(t.replace("−", "-")) for t in read.groups()] != [x, y]:
            out.append(f"at {x} across and {y} up the point reads {shows.get('point')!r}: across first, then up, with "
                       f"the lesson's −")
        if (drawn.get("across"), drawn.get("up")) != (x, y):
            out.append(f"at {x} across and {y} up the point is drawn at {drawn.get('across')} across and {drawn.get('up')} up")
    elif name == "triangle":
        a, b = int(st["a"]), int(st["b"])
        read = [num(shows.get(k)) for k in "abc"]
        if a + b > 150:
            out.append(f"at {a} and {b} C has {180 - a - b}: the controls leave it at least 30")
        if None in read or read[:2] != [a, b] or sum(read) != 180:
            out.append(f"at {a} and {b} the angles read {[shows.get(k) for k in 'abc']}, which are not {a}, {b} and the rest of 180")
        want = [] if a != b else ["AC", "BC"] if a != 60 else ["AB", "AC", "BC"]
        if drawn.get("strokes") != want:
            out.append(f"at {a} and {b} the strokes stand on {drawn.get('strokes')}: they belong on {want}")
    elif name == "four-triangles":
        a, b, four = int(st["a"]), int(st["b"]), drawn.get("triangles") or []
        legs = lambda t: sorted((x - t[0][0]) ** 2 + (y - t[0][1]) ** 2 for x, y in t[1:])
        if len(four) != 4 or any(twice_area(t) != a * b or legs(t) != sorted((a * a, b * b)) for t in four):
            out.append(f"after {st['slid']} slides they are not four right triangles with short sides {a} and {b}")
        elif any(not 0 <= v <= a + b for t in four for p in t for v in p):
            out.append(f"after {st['slid']} slides a triangle lies outside the square")
        elif not all(lie_apart(s, t) for k, s in enumerate(four) for t in four[k + 1:]):
            out.append(f"after {st['slid']} slides two triangles lie on each other")
        if shows.get("left") != str(a * a + b * b):
            out.append(f"after {st['slid']} slides {shows.get('left')} is left free: a² + b² is {a * a + b * b}")
    elif name == "cut-slide":
        base, height, n, step, pieces = int(st["base"]), int(st["height"]), int(st["strips"]), int(st["step"]), drawn.get("pieces") or []
        if sum(inside_area(p) for p in pieces) != base * height or shows.get("area") != str(base * height):
            out.append(f"at step {step} the pieces hold {sum(inside_area(p) for p in pieces)}, and it reads {shows.get('area')}: {base} by {height}")
        if not all(no_overlap(p, q) for k, p in enumerate(pieces) for q in pieces[k + 1:]):
            out.append(f"at step {step} two pieces lie on each other")
        xs, ys = [x for p in pieces for x, y in p], [y for p in pieces for x, y in p]
        if step == (1 if n == 1 else 2) and (max(xs) - min(xs), max(ys) - min(ys)) != (base, height):
            out.append(f"at the last step the pieces don't make a rectangle of {base} by {height}")
    elif name == "slide-top":
        base, height, pts = int(st["base"]), int(st["height"]), drawn.get("corners") or []
        if shows.get("area") != half_text(inside_area(pts)):
            out.append(f"with the top at {st['top']} it reads {shows.get('area')!r}, and the corners hold {half_text(inside_area(pts))}")
        if {y for x, y in pts} != {0, height} or pts[:2] != [(0, 0), (base, 0)]:
            out.append(f"with the top at {st['top']} the base or the height has changed")
        if drawn.get("outside") != (drawn.get("foot") < 0 or drawn.get("foot") > base):
            out.append(f"with the top at {st['top']} the height is said to stand on the wrong side")
    elif name == "circle-angle":
        p = {k: (math.sin(math.radians(drawn[k])), math.cos(math.radians(drawn[k]))) for k in "ABC"}
        if drawn["C"] != int(st["at"]) or not drawn["A"] < drawn["C"] < drawn["B"]:
            out.append(f"with C at {st['at']} it is drawn at {drawn['C']}, off the far side or elsewhere")
            return out
        wide = lambda o: math.degrees(math.acos(max(-1, min(1, sum((p["A"][i] - o[i]) * (p["B"][i] - o[i]) for i in (0, 1)) / math.dist(p["A"], o) / math.dist(p["B"], o)))))
        for key, o, who in (("edge", p["C"], "C"), ("centre", (0, 0), "O")):
            if num(shows.get(key)) is None or abs(num(shows[key]) - wide(o)) > 1e-6:
                out.append(f"with C at {st['at']} the angle at {who} reads {shows.get(key)!r}, and the points make {wide(o):.4f}")
    elif name == "enlarge":
        (w, h), (x, y), k = drawn["small"], drawn["large"], Fraction(st["amount"])
        if (shows.get("wide"), shows.get("high")) != (half_text(x), half_text(y)):
            out.append(f"{st['by']} {k} reads {shows.get('wide')} by {shows.get('high')}, and it is drawn {half_text(x)} by {half_text(y)}")
        if (x / w, y / h) != (k, k) if st["by"] == "times" else (x - w, y - h) != (k, k):
            out.append(f"{st['by']} {k} makes {w} by {h} into {half_text(x)} by {half_text(y)}")
    elif name == "parallel-cut":
        ab, ac = int(st["ab"]), int(st["ac"])
        A, C, B = (0.0, 0.0), (float(ac), 0.0), (ab * math.cos(math.radians(55)), ab * math.sin(math.radians(55)))
        on = lambda end, share: (end[0] * float(share), end[1] * float(share))
        D, E = on(B, drawn["D"]), on(C, drawn["E"])
        area = lambda a, b, c: abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / 2
        if abs((E[0] - D[0]) * (C[1] - B[1]) - (E[1] - D[1]) * (C[0] - B[0])) > 1e-9:
            out.append(f"with D at {st['ad']} the line DE isn't parallel to BC")
        elif abs(area(D, B, E) - area(D, E, C)) > 1e-9:
            out.append(f"with D at {st['ad']} the triangles DBE and DEC aren't equally large")
        for key, length in (("ad", math.dist(A, D)), ("db", math.dist(D, B)), ("ae", math.dist(A, E)), ("ec", math.dist(E, C))):
            if not re.fullmatch(r"\d+(?:\.5)?", shows.get(key) or "") or abs(float(shows[key]) - length) > 1e-9:
                out.append(f"with D at {st['ad']} {key.upper()} reads {shows.get(key)!r}, and the points make {length:.4f}")
    elif name == "grown-square":
        size = lambda p: abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / Fraction(2)
        def sides(p):
            """The squares of the sides, turning to the left from the shortest: a piece that was turned over runs the other way."""
            if sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p))) < 0:
                p = p[::-1]
            s = [(p[i][0] - p[(i + 1) % len(p)][0]) ** 2 + (p[i][1] - p[(i + 1) % len(p)][1]) ** 2 for i in range(len(p))]
            return s[s.index(min(s)):] + s[:s.index(min(s))]
        whole, pieces = Fraction(shows.get("area") or 0), drawn["pieces"]
        if whole != max(x for p in pieces for x, y in p) * max(y for p in pieces for x, y in p):
            out.append(f"{shows.get('area')} isn't the area of the outline")
        if st["gap"] == "true":
            if [sides(p) for p in pieces] != [[9, 73, 64]] * 2 + [[9, 25, 25, 29]] * 2:
                out.append("a piece has other sides than the ones cut from the square")
            if sum(map(size, pieces)) != 64 or whole - 64 != (st["laid"] == "rectangle"):
                out.append(f"the pieces make {sum(map(size, pieces))}, and the outline {whole}")
        elif whole - sum(map(size, pieces)) != GAP_LARGER:
            out.append(f"the gap isn't drawn {GAP_LARGER} times as wide")
        if drawn["note"] != (st["gap"] == "larger"):
            out.append("the picture must say that it isn't to scale when the gap is larger, and only then")
    elif name == "two-lines":
        (ux, uy), (vx, vy) = [(math.cos(math.radians(int(st[k]))), math.sin(math.radians(int(st[k])))) for k in ("left", "right")]
        cross, at = ux * vy - uy * vx, drawn["at"]
        if (at is None) != (abs(cross) < 1e-12) or (shows.get("meet") == "never") != (at is None):
            out.append(f"with {st['left']}° and {st['right']}° it's wrong whether the lines meet")
        elif at is not None:
            if abs(at[0] * uy - at[1] * ux) > 1e-7 or abs((at[0] - 1) * vy - at[1] * vx) > 1e-7:
                out.append(f"with {st['left']}° and {st['right']}° the meeting place isn't on both lines")
            if (at[1] > 0) != (int(st["left"]) < int(st["right"])):
                out.append("the lines meet on the wrong side")
            pa, pb = (-at[0], -at[1]), (1 - at[0], -at[1])
            corner = math.degrees(math.atan2(abs(pa[0] * pb[1] - pa[1] * pb[0]), pa[0] * pb[0] + pa[1] * pb[1]))
            if shows.get("meet") != f"{round(corner)}°":
                out.append(f"with {st['left']}° and {st['right']}° the triangle's angle at C is {corner:.4f}°, not {shows.get('meet')}")
    elif name == "middle-line":
        at, p = {n: (x, y) for n, x, y in grid_points(st["points"])}, (int(st["x"]), int(st["y"]))
        sq = {n: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 for n, q in at.items()}
        for n in at:
            if shows.get("p" + n.lower()) != f"{math.sqrt(sq[n]):.2f}":
                out.append(f"with P at {p} the way to {n} reads {shows.get('p' + n.lower())}, not {math.sqrt(sq[n]):.2f}")
        if len(drawn["lines"]) != (0 if st["lines"] == "no" else len(at) * (len(at) - 1) // 2):
            out.append("a middle line is missing, or one too many is drawn")
        for a, b, m, d in drawn["lines"]:
            far = [(m[0] + k * d[0], m[1] + k * d[1]) for k in (0, 1, -2)]
            if any((q[0] - at[a][0]) ** 2 + (q[1] - at[a][1]) ** 2 != (q[0] - at[b][0]) ** 2 + (q[1] - at[b][1]) ** 2 for q in far):
                out.append(f"the middle line of {a}{b} has a point that isn't equally far from both")
            if ((p[0] - m[0]) * d[1] == (p[1] - m[1]) * d[0]) != (sq[a] == sq[b]):
                out.append(f"with P at {p} the line of {a}{b} and the two distances don't agree")
    elif name == "circle-parts":
        n, ins = int(st["points"]), drawn["inside"]
        if len(drawn["points"]) != n or len(ins) != math.comb(n, 4):
            out.append(f"with {n} points {len(ins)} crossings are drawn: no three lines meet, so there are {math.comb(n, 4)}")
        if shows.get("parts") != str(1 + math.comb(n, 2) + math.comb(n, 4)):
            out.append(f"with {n} points it reads {shows.get('parts')} parts, and each line and each crossing adds one to 1")
        if any(math.dist(p, q) < 0.15 for p, q in itertools.combinations(drawn["points"] + ins, 2)):
            out.append(f"with {n} points two places lie too close to count between them")
    elif name == "middles":
        m, pts = drawn["inner"], drawn["corners"]
        if any(m[0][i] + m[2][i] != m[1][i] + m[3][i] for i in (0, 1)):
            out.append("the middles make no parallelogram: its diagonals don't halve each other")
        if any(sum(q[i] for q in m) * 4 != sum(p[i] for p in pts) * 4 for i in (0, 1)) or shows.get("middles") != _pairs(m):
            out.append("the middles printed aren't the middles of the four sides")
    elif name == "shore":
        a, b, across, at = (int(st[k]) for k in ("a", "b", "across", "at"))
        way, straight = sum(drawn["parts"]), math.hypot(across, a + b)
        if way < straight - 1e-9 or shows.get("way") != f"{way:.2f}":
            out.append(f"with the place at {at} the way reads {shows.get('way')}, and no way is shorter than {straight:.4f}")
        if (abs(way - straight) < 1e-9) != (a * (across - at) == b * at):
            out.append(f"with the place at {at} the way and its bend don't agree")
        if (drawn["folded"] is not None) != (st["folded"] == "yes") or drawn["folded"] and abs(math.dist((at, 0), drawn["folded"]) - drawn["parts"][1]) > 1e-9:
            out.append("B folded over isn't as far from the shore's place as B")
    elif name in ("slide", "fold", "turn"):
        pts, img = [p[1:] for p in grid_points(st["points"])], drawn["image"]
        if off_grid(img):
            out.append(f"{name}: the image leaves the grid")
        if any(math.dist(p, q) != math.dist(r, s) for p, r in zip(pts, img) for q, s in zip(pts, img)):
            out.append(f"{name}: a side of the image has another length")
        way = [turn(*pts[:3]), turn(*img[:3])]
        if (way[0] == way[1]) != (name != "fold") or abs(way[0]) != abs(way[1]):
            out.append(f"{name}: the image runs round the wrong way")
        if name == "slide" and {(s[0] - p[0], s[1] - p[1]) for p, s in zip(pts, img)} != {(int(st["across"]), int(st["up"]))}:
            out.append("slide: the corners didn't all go the same way")
        if name == "fold":
            ends = {"upright": ((int(st["at"]), 0), (int(st["at"]), 1)), "level": ((0, int(st["at"])), (1, int(st["at"]))), "diagonal": ((0, 0), (1, 1))}[st["line"]]
            if any(math.dist(p, e) != math.dist(s, e) for p, s in zip(pts, img) for e in ends):
                out.append("fold: a corner and its image aren't equally far from the line")
        if name == "turn":
            c, q = (int(st["x"]), int(st["y"])), int(st["quarters"])
            for p, s in zip(pts, img):
                u, v = (p[0] - c[0], p[1] - c[1]), (s[0] - c[0], s[1] - c[1])
                n = u[0] ** 2 + u[1] ** 2
                if (u[0] * v[0] + u[1] * v[1], u[0] * v[1] - u[1] * v[0]) != ((n, 0), (0, n), (-n, 0), (0, -n))[q]:
                    out.append(f"turn: {q} quarters to the left don't bring {point_text(*p)} to {point_text(*s)}")
                    break
        if shows.get("image") != _pairs(img):
            out.append(f"{name}: the image drawn and the one printed differ")
    elif name == "layers":
        cubes, box = drawn["cubes"], [int(st[k]) for k in ("long", "wide", "up")]
        if len(set(cubes)) != box[0] * box[1] * box[2] or any(not 0 <= c[i] < box[i] for c in cubes for i in range(3)):
            out.append(f"{box[2]} layers of {box[0]} by {box[1]} are drawn with {len(set(cubes))} cubes, or with one outside")
        if shows.get("count") != str(len(cubes)):
            out.append(f"{len(cubes)} cubes are drawn, and it reads {shows.get('count')}")
    elif name == "unrolled":
        flat = sum(math.pi * p[1] ** 2 if p[0] == "disc" else p[1] * p[2] for p in drawn["pieces"])
        if st["solid"] == "tin":
            r, h = float(st["radius"]), float(st["high"])
            whole = 2 * math.pi * r * (r + h)
        else:
            a, b, c = (float(st[k]) for k in ("long", "wide", "high"))
            whole = 2 * (a * b + b * c + a * c)
        if st["open"] == "yes" and abs(flat - whole) > 1e-9:
            out.append(f"the {st['solid']} laid out flat has the area {flat:.4f}, and closed it has {whole:.4f}")
    elif name == "three-pyramids":
        def volume(tip, base):
            """A pyramid on a flat base with four corners, as two with three: a sixth of a determinant each."""
            v = [[p[i] - tip[i] for i in range(3)] for p in base]
            det = lambda a, b, c: abs(a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]))
            return Fraction(det(v[0], v[1], v[2]) + det(v[0], v[2], v[3]), 6)
        parts = {k: volume(drawn["tip"], b) for k, b in drawn["bases"].items()}
        if sorted(parts.values()) != [Fraction(1, 3)] * 3 or len({frozenset(b) for b in drawn["bases"].values()}) != 3:
            out.append("the three pyramids aren't a third of the cube each: " + ", ".join(f"{k} {v}" for k, v in parts.items()))
    elif name == "half-ball":
        disc, ring = drawn["disc"] ** 2, drawn["outer"] ** 2 - drawn["inner"] ** 2
        if abs(disc - ring) > 1e-9 or drawn["inner"] != int(st["at"]) or drawn["outer"] != int(st["radius"]):
            out.append(f"with the cut at {st['at']} the disc is {disc:.4f} times π and the ring {ring:.4f}")
        if shows.get("slice") != str(round(ring)):
            out.append(f"with the cut at {st['at']} it reads {shows.get('slice')}, and the ring is {ring:.4f}")
    elif name == "cubes":
        k = int(st["times"])
        if drawn["layers"] != [k * k] * k or shows.get("count") != str(sum(drawn["layers"])):
            out.append(f"{k} times as long reads {shows.get('count')} cubes, and {sum(drawn['layers'])} are drawn: {k ** 3}")
    elif name == "tiles":
        k = int(st["times"])
        if drawn["side"] != k or len(drawn["rows"]) != k:
            out.append(f"{k} times as long is drawn with {len(drawn['rows'])} rows and sides of {drawn['side']}")
        if shows.get("count") != str(sum(drawn["rows"])) or sum(drawn["rows"]) != k * k:
            out.append(f"{k} times as long reads {shows.get('count')} triangles, and {sum(drawn['rows'])} are drawn: {k * k}")
    elif name == "pole-shadow":
        foot, top = ((r * math.cos(math.radians(drawn["A"])), r * math.sin(math.radians(drawn["A"]))) for r in (1, drawn["pole"]))
        ray = math.cos(math.radians(drawn["ray"])), math.sin(math.radians(drawn["ray"]))
        between = lambda u, v: math.degrees(math.acos(max(-1, min(1, (u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))))
        for who, angle in (("the pole's top", between((-top[0], -top[1]), ray)), ("O", between((1, 0), foot))):
            if num(shows.get("angle")) is None or abs(num(shows["angle"]) - angle) > 1e-6:
                out.append(f"with A at {st['angle']} the angle at {who} reads {shows.get('angle')!r}, and the points make {angle:.4f}")
        if not foot[1] < top[1] < 1:
            out.append(f"with A at {st['angle']} the ray past the pole's top misses the ground")
    elif name == "slices":
        n = int(st["count"])
        if drawn.get("up") != drawn.get("down") or drawn["up"] + drawn["down"] != n or drawn.get("turn") * n != 360:
            out.append(f"{n} slices are drawn as {drawn.get('up')} and {drawn.get('down')} of {drawn.get('turn')} degrees")
        if drawn.get("long") != (n / 2 if int(st["step"]) else 0):
            out.append(f"at step {st['step']} a long edge holds {drawn.get('long')} pieces of the circle's edge")
    elif name == "polygon-circle":
        n = int(st["sides"])
        want = (f"{n * math.sin(math.pi / n):.4f}", f"{n * math.tan(math.pi / n):.4f}")
        if (shows.get("inside"), shows.get("outside")) != want or drawn.get("corners") != n:
            out.append(f"with {n} sides it reads {shows.get('inside')} and {shows.get('outside')}, and has {drawn.get('corners')} corners: {want[0]} and {want[1]}")
    elif name == "dice-grid":
        e = st["event"]
        n = {"double-six": 1, "even-first": 18}.get(e) or (6 - abs(int(e[4:]) - 7) if e.startswith("sum-") else None)
        if shows.get("count") != f"{n} of 36":
            out.append(f"{e} reads {shows.get('count')!r}: it is {n} of 36")
    return out


def walk(name, params, controls, states_fn=None, never=None):
    """The problems at every state a fence's controls reach (A222): a readout that is not exact, or a fact its second
    reading refuses. states_fn and never stand in for the widget's own, so --selftest can plant a fault in either."""
    fn = states_fn or STATES[name]
    out = []
    for st in reach(controls, params, never if never is not None else NEVER.get(name)):
        shows, drawn = fn(st)
        bad = [f"{k} {v!r}" for k, v in shows.items() if not EXACT.fullmatch(v)]
        if bad:
            out.append(f"at {', '.join(f'{k} {st[k]}' for k in controls)}: {', '.join(bad)} is not exact")
        out += second_reading(name, st, shows, drawn)
    return out


def states_json(states):
    """--states as text. A drawing may be worked out in Fractions, and JSON has no such number: it goes out as a decimal one. Anything else JSON can't carry is refused."""
    import json

    def plain(x):
        if isinstance(x, Fraction):
            return float(x)
        raise TypeError(f"{type(x).__name__} in a widget's states: JSON can't carry it")
    return json.dumps(states, ensure_ascii=False, indent=1, default=plain)


def states_selftest():
    """--states runs to its end over every fence in lessons/, as primer's checks call it (primer #36963: a Fraction in one figure stopped it for all)."""
    import json
    import subprocess
    run = subprocess.run([sys.executable, os.path.abspath(__file__), "--states"], capture_output=True, text=True, encoding="utf-8")
    try:
        n = len(json.loads(run.stdout)) if run.returncode == 0 else 0
    except ValueError:
        n = 0
    ok = n > 0 and n == len(export_states())
    print(f"{'ok  ' if ok else 'FAIL'} --states runs to its end: {n} fences" + ("" if ok else f", exit {run.returncode}: {run.stderr.strip().splitlines()[-1:]}"))
    hit = json.loads(states_json([{"at": Fraction(7, 2)}])) == [{"at": 3.5}]
    print(f"{'ok  ' if hit else 'FAIL'} a Fraction in a drawing goes out as a number")
    try:
        states_json([{"at": {1, 2}}])
        red = False
    except TypeError:
        red = True
    print(f"{'ok  ' if red else 'FAIL'} a drawing with something JSON can't carry is refused")
    return ok and hit and red


def export_states(root=ROOT):
    """--states: every fence in lessons/ whose controls apply, with every state they reach, its readouts and its
    drawing's facts, for primer's probe (A222)."""
    widgets = load_widgets(os.path.join(root, "tools", "WIDGETS"))
    out = []
    for d in sorted(os.listdir(os.path.join(root, "lessons"))):
        path = os.path.join(root, "lessons", d, "lesson.md")
        if not os.path.exists(path):
            continue
        for m in WIDGET.finditer(open(path, encoding="utf-8").read()):
            wid, name, body = m.groups()
            controls = widgets.get(name, {}).get("controls")
            params = dict((k.strip(), v.strip()) for k, _, v in (l.partition(":") for l in body.splitlines() if ":" in l)
                          if k.strip() not in ("shows", "mark"))
            if not controls or not controlled(name, params):
                continue
            states = [{"state": {k: st[k] for k in controls}, "shows": shows, "drawn": drawn}
                      for st in reach(controls, params, NEVER.get(name)) for shows, drawn in [STATES[name](st)]]
            out.append({"lesson": d, "id": wid, "widget": name, "params": params, "states": states})
    return out


TEXTS = {"grown-square": grown_text, "two-lines": two_lines_text, "middle-line": middle_line_text, "circle-parts": parts_text, "middles": middles_text, "shore": shore_text, "slide": image_text("slide"), "fold": image_text("fold"), "turn": image_text("turn"), "layers": layers_text, "unrolled": unrolled_text, "three-pyramids": thirds_text, "half-ball": half_ball_text, "cubes": cubes_text, "grid": grid_text, "triangle": corner_text, "swing": swing_text, "four-triangles": four_text, "right-squares": squares_text, "cut-slide": cut_text, "slide-top": top_text, "circle-angle": rim_text, "slices": slices_text, "pole-shadow": pole_text, "tangent": tangent_text, "enlarge": enlarge_text, "parallel-cut": parallel_text, "tiles": tiles_text, "over-water": water_text, "three-triangles": three_text, "polygon-circle": polygon_text}


def export_texts(root=ROOT):
    """--texts: every grid, triangle, swing, four-triangles, right-squares, cut-slide, slide-top, circle-angle, polygon-circle, slices, pole-shadow, tangent, enlarge, parallel-cut, tiles, over-water, three-triangles, layers, unrolled, three-pyramids, half-ball, cubes, middles, shore, slide, fold and turn in lessons/ with the words its page must give, word for word, for primer's probe (abacus #32419)."""
    out = []
    for d in sorted(os.listdir(os.path.join(root, "lessons"))):
        path = os.path.join(root, "lessons", d, "lesson.md")
        for wid, name, body in WIDGET.findall(open(path, encoding="utf-8").read()) if os.path.exists(path) else []:
            if name in TEXTS:
                params = {k.strip(): v.strip() for k, _, v in (l.partition(":") for l in body.splitlines()) if k.strip() != "shows"}
                out.append({"lesson": d, "id": wid, "widget": name, "params": params, "text": TEXTS[name](params)})
    return out


# A widget whose parameters limit each other: its rule, given the block's parameters, its shows: lines and the
# lesson's context (the display's FIX digits), names what is wrong.
RULES = {"grown-square": grown_rule, "two-lines": two_lines_rule, "middle-line": middle_line_rule, "circle-parts": parts_rule, "middles": middles_rule, "shore": shore_rule, "slide": image_rule("slide"), "fold": image_rule("fold"), "turn": image_rule("turn"), "layers": layers_rule, "unrolled": unrolled_rule, "half-ball": half_ball_rule, "binary-counter": counter_rule,
         "three-pyramids": lambda params, shows, ctx=None: no_shows(shows), "cubes": lambda params, shows, ctx=None: _exact(shows, {"count": str(int(params["times"]) ** 3)}), "secant-tangent": secant_rule, "riemann": riemann_rule,
         "unit-circle": circle_rule, "tens-counter": tens_rule, "number-line": line_rule, "two-points": points_rule,
         "fraction-pies": pies_rule, "compounding": compounding_rule, "closing-in": closing_rule,
         "protractor": protractor_rule, "crossing": crossing_rule, "transversal": transversal_rule,
         "right-triangle": triangle_rule, "polar-point": polar_rule, "choice-tree": tree_rule, "dice-grid": dice_rule,
         "split-angle": split_rule, "factor-tree": factor_rule, "grid": grid_rule, "triangle": corner_rule,
         "swing": swing_rule, "four-triangles": four_rule, "right-squares": squares_rule, "cut-slide": cut_rule, "slide-top": top_rule, "circle-angle": rim_rule, "pole-shadow": pole_rule, "tangent": tangent_rule, "enlarge": enlarge_rule, "parallel-cut": parallel_cut_rule, "over-water": water_rule, "three-triangles": three_rule,
         "tiles": lambda params, shows, ctx=None: _exact(shows, {"count": str(int(params["times"]) ** 2)}), "polygon-circle": polygon_rule}
# The widgets whose readouts are the calculator's own text, keyed by check.py's widget_keyrun: only they take a
# mark: line, and check.py holds each readout's XMARK on keyrun to the fence's mark (none when it has no line).
KEYED = ("secant-tangent", "riemann", "unit-circle", "two-points", "compounding", "closing-in")


def problems(text, widgets, stars, other_ids=(), keys_ids=(), digits=None, modes=("33s", "35s", "STU"),
             entries=("rpn",)):
    """The problems with a lesson's widget blocks and its widget quotes. other_ids: the IDs a widget may not take (the
    keys blocks', or a no-device lesson's items'); keys_ids: the keys blocks a `block` parameter may name; digits: the
    lesson's FIX display, for the readouts (T249 batch 1); modes and entries: the lesson's, for a marked readout's
    quotes (batch 2)."""
    bad, blocks, marks_of = [], {}, {}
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
        params, shows, marks = {}, {}, {}
        for line in body.splitlines():
            if not line.strip():
                continue
            key, sep, val = line.strip().partition(":")
            key, val = key.strip(), val.strip()
            if not sep or not val:
                bad.append(f"widget {wid}: '{line.strip()}' is not a key: value line")
            elif key == "mark":                     # T249 batch 2 (abacus #21719): the ≈ STU draws before a readout
                mk, bar, mtext = (x.strip() for x in val.partition("|"))
                if name not in KEYED:
                    bad.append(f"widget {wid}: {name}'s readouts are not the calculator's, so it takes no mark: line")
                elif not bar or mtext != "≈":
                    bad.append(f"widget {wid}: mark: is a shows key, a |, and ≈ ('{val}')")
                elif mk in marks:
                    bad.append(f"widget {wid}: mark '{mk}' twice")
                else:
                    marks[mk] = mtext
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
        for mk in marks:
            if mk not in shows:
                bad.append(f"widget {wid}: mark '{mk}' has no shows: line")
        if name in RULES:
            bad += [f"widget {wid}: {p}" for p in RULES[name](params, shows, {"digits": digits})]
        # The controls (A222): a fence opens inside its controls' reach, and every state they reach is walked. A
        # control-only key (protractor's flip) is no parameter, so a fence that writes one is refused above.
        if spec.get("controls") and controlled(name, params):
            outside = [k for k, (typ, args) in spec["controls"].items() if k in params and not (
                spec["params"].get(k, ("",))[0] == "one-of" and params[k] not in spec["params"][k][1]) and not (
                (typ == "number" and re.fullmatch(r"-?\d+", params[k]) and int(args[0]) <= int(params[k]) <= int(args[1]))
                or (typ == "one-of" and params[k] in args))]
            for k in outside:
                bad.append(f"widget {wid}: {k} '{params[k]}' is outside its control's reach "
                           f"({' '.join(spec['controls'][k][1])}): the control opens on the lesson's numbers")
            if not outside and name in STATES and all(k in params or not needed(name, params, k) for k in spec["params"]):
                found = walk(name, params, spec["controls"])
                bad += [f"widget {wid}: {p}" for p in found[:5]]
        for key, (typ, args) in spec["params"].items():
            if key not in params:
                if needed(name, params, key):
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
            elif typ == "numbers" and not all(x.isdigit() and int(args[0]) <= int(x) <= int(args[1])
                                              for x in val.split()):
                bad.append(f"widget {wid}: {key} is '{val}', not whole numbers from {args[0]} to {args[1]}")
            elif typ == "words" and not all(re.fullmatch(r"[a-z]+", x) for x in val.split()):
                bad.append(f"widget {wid}: {key} is '{val}', not lower-case words")
            elif typ == "points" and grid_points(val) is None:
                bad.append(f"widget {wid}: {key} is '{val}', not points in the form A 3 2, B -4 1 (a dot for no letter)")
            elif typ == "cuts" and grid_cuts(val) is None:
                bad.append(f"widget {wid}: {key} is '{val}', not cuts in the form 7 0 7 5 (from x y to x y)")
            elif typ == "lines" and grid_lines(val) is None:
                bad.append(f"widget {wid}: {key} is '{val}', not lines in the form 4 6, 2 14 (a and b of y = a x + b)")
            elif typ not in ("number", "one-of", "star", "block", "expr", "numbers", "words", "points", "lines", "cuts"):
                bad.append(f"widget {wid}: {key}'s type '{typ}' in tools/WIDGETS is not one widgets.py checks")
        blocks[wid] = shows
        marks_of[wid] = marks
    # The <mode> spans around each quote: a marked readout (batch 2) is quoted bare where STU is not among the modes,
    # and as ≈ and the text where STU is the only one, as a keys display is (abacus #21719).
    spans = [(m.start(), m.end(), set(x.strip() for x in m.group(1).split(","))) for m in MODE_SPAN.finditer(text)]
    for q in QUOTE.finditer(text):
        a = dict(ATTR.findall(q.group(1)))
        if a.get("kind") != "widget":
            continue
        wid, k = a.get("v", ""), a.get("k")
        tag = f'<disp v="{wid}" kind="widget" k="{k}">'
        if wid not in blocks:
            bad.append(f'<disp v="{wid}" kind="widget">: no widget block {wid} in the lesson')
        elif k is None:
            bad.append(f'<disp v="{wid}" kind="widget">: no k= naming the shows key it quotes')
        elif k not in blocks[wid]:
            bad.append(f'{tag}: the widget has no shows: line for {k}')
        elif k not in marks_of.get(wid, {}):
            if q.group(2) != blocks[wid][k]:
                bad.append(f"{tag}: the prose quotes '{q.group(2)}', the widget shows '{blocks[wid][k]}'")
        else:
            here = next((s for b, e, s in spans if b <= q.start() < e), set(modes)) & set(modes)
            if "alg" in entries:
                bad.append(f"{tag}: a marked readout in a lesson with algebraic entry, where ALG draws no mark (#21723)")
            elif q.group(2) == "≈" + blocks[wid][k]:
                if here != {"STU"}:
                    bad.append(f"{tag}: the prose quotes ≈ where the modes are {' '.join(sorted(here))}: only STU "
                               f"draws it, so put the quote in <mode m=\"STU\">")
            elif q.group(2) == blocks[wid][k]:
                if "STU" in here:
                    bad.append(f"{tag}: STU draws ≈ before {k}, and the prose quotes it bare there: quote it as "
                               f"≈{blocks[wid][k]} in <mode m=\"STU\">")
            else:
                bad.append(f"{tag}: the prose quotes '{q.group(2)}', the widget shows '{blocks[wid][k]}'")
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
    # T249 batch 2: three with no calculator (exact text) and three with one (FIX 4, keyed by check.py)
    tens = "```widget W07 tens-counter\nplaces: 4\nstart: 5000\nshows: digits | 5000\n```\n"
    nline = "```widget W08 number-line\nlo: -8\nhi: 6\nstart: 5\nop: add\nstep: -8\nshows: end | −3\n```\n"
    pts = ("```widget W09 two-points\nx1: 3\ny1: 9\nx2: 5\ny2: 13\nshows: rise | 4\nshows: run | 2\n"
           "shows: slope | 2.0000\nshows: intercept | 3.0000\n```\n")
    pies = "```widget W10 fraction-pies\ntop: 1\nbottom: 2\nby: 2\nshows: cut | 2/4\n```\n"
    comp = "```widget W11 compounding\nrate: 1\nn: 12\nshows: factor | 2.6130\nshows: limit | 2.7183\n```\n"
    close = ("```widget W12 closing-in\nf: (x^2-1)/(x-1)\na: 1\nh: 0.1\nhmin: 0.000001\nside: both\n"
             "shows: value | 2.1000\n```\n")
    b2 = all(n in widgets for n in ("tens-counter", "number-line", "two-points", "fraction-pies", "compounding",
                                    "closing-in"))
    greens += [] if not b2 else [
        tens, nline, pts, pies, comp, close,
        tens.replace("start: 5000", "start: 374").replace("digits | 5000", "digits | 0374"),
        nline.replace("lo: -8\nhi: 6\nstart: 5\nop: add", "lo: -6\nhi: 4\nstart: -4\nop: take")
        .replace("step: -8", "step: -6").replace("end | −3", "end | 2"),
        pts.replace("x1: 3\ny1: 9\nx2: 5\ny2: 13", "x1: 0\ny1: 10\nx2: 5\ny2: 0").replace("rise | 4", "rise | -10")
        .replace("run | 2", "run | 5").replace("slope | 2.0000", "slope | -2.0000").replace("intercept | 3.0000", "intercept | 10.0000"),
        comp.replace("rate: 1\nn: 12", "rate: 0.06\nn: 365").replace("factor | 2.6130", "factor | 1.0618")
        .replace("limit | 2.7183", "limit | 1.0618"),
        close.replace("side: both", "side: below").replace("value | 2.1000", "value | 1.9000"),
    ]
    plants += [] if not b2 else [
        ("a tens-counter start that does not fit its places", tens.replace("start: 5000", "start: 10000"),
         "start 10000 does not fit in 4 places"),
        ("a tens-counter with a fraction of a place", tens.replace("places: 4", "places: 2.5"),
         "places and start are whole numbers"),
        ("a tens-counter's digits without the zeros in front", tens.replace("start: 5000", "start: 374")
         .replace("digits | 5000", "digits | 374"), "shows digits '374', but it shows '0374'"),
        ("a number line's end that took where it added", nline.replace("end | −3", "end | 13"),
         "shows end '13', but it shows '−3'"),
        ("a number line's end with a hyphen for the minus", nline.replace("end | −3", "end | -3"),
         "shows end '-3', but it shows '−3'"),
        ("a number line whose end is off the line", nline.replace("op: add", "op: take"), "end 13 off the line -8 to 6"),
        ("a number line whose start is off the line", nline.replace("start: 5", "start: 7"), "start 7 off the line"),
        ("a number line too long for a phone", nline.replace("lo: -8", "lo: -20"), "at most 24 steps"),
        ("a number line step of 0", nline.replace("step: -8", "step: 0"), "step is 0"),
        ("a number line on a fraction", nline.replace("start: 5", "start: 4.5"), "are whole numbers"),
        ("two points with the same x at the start", pts.replace("x2: 5", "x2: 3"), "x1 and x2 are both 3"),
        ("a slope that is run over rise", pts.replace("slope | 2.0000", "slope | 0.5000"),
         "shows slope '0.5000', but it works out to 2.0000"),
        ("a rise taken the other way round", pts.replace("rise | 4", "rise | -4"), "shows rise '-4', but it shows '4'"),
        ("a rise with the lesson's minus where the slope beside it has a hyphen",
         pts.replace("x1: 3\ny1: 9\nx2: 5\ny2: 13", "x1: 0\ny1: 10\nx2: 5\ny2: 0").replace("rise | 4", "rise | −10")
         .replace("run | 2", "run | 5").replace("slope | 2.0000", "slope | -2.0000")
         .replace("intercept | 3.0000", "intercept | 10.0000"), "shows rise '−10', but it shows '-10'"),
        ("an intercept that is y1", pts.replace("intercept | 3.0000", "intercept | 9.0000"),
         "shows intercept '9.0000', but it works out to 3.0000"),
        ("more pieces shaded than the pie has", pies.replace("top: 1", "top: 3"), "top 3 is more than bottom 2"),
        ("a cut that cut only the bottom", pies.replace("cut | 2/4", "cut | 1/4"), "shows cut '1/4', but it shows '2/4'"),
        ("a factor at another rung of the ladder", comp.replace("n: 12", "n: 365"),
         "shows factor '2.6130', but it works out to 2.7146"),
        ("a limit that is not e to the rate", comp.replace("limit | 2.7183", "limit | 2.7182"),
         "shows limit '2.7182', but it works out to 2.7183"),
        ("an n off the ladder", comp.replace("n: 12", "n: 100"), "not one of"),
        ("an hmin above h", close.replace("hmin: 0.000001", "hmin: 0.5"), "is not above 0 and at most h"),
        ("a value from below where the rows start above", close.replace("value | 2.1000", "value | 1.9000"),
         "shows value '1.9000', but it works out to 2.1000"),
        ("a row where f has no value", close.replace("f: (x^2-1)/(x-1)\na: 1", "f: ln(x)\na: 0"),
         "f is undefined at the row x = -0.1"),
        ("a mark on a widget with no calculator", tens.replace("shows: digits", "mark: digits | ≈\nshows: digits"),
         "takes no mark: line"),
        ("a mark that is not ≈", comp.replace("shows: factor", "mark: factor | ~\nshows: factor"), "a |, and ≈"),
        ("a mark for a readout with no shows line", comp.replace("shows: limit | 2.7183\n", "mark: limit | ≈\n"),
         "mark 'limit' has no shows: line"),
        ("a mark given twice", comp.replace("shows: factor", "mark: factor | ≈\nmark: factor | ≈\nshows: factor"),
         "mark 'factor' twice"),
    ]
    greens += [] if not b2 else [comp.replace("shows: factor", "mark: factor | ≈\nshows: factor")]
    # a marked readout's quotes: bare outside STU, ≈ in STU only (abacus #21719)
    mcirc = circ.replace("shows: cos", "mark: cos | ≈\nshows: cos")
    split = ('At 30 degrees P is <mode m="33s,35s"><disp v="W06" kind="widget" k="cos">0.8660</disp></mode>'
             '<mode m="STU"><disp v="W06" kind="widget" k="cos">≈0.8660</disp></mode> across.\n')
    greens += [] if not b2 else [mcirc + split]
    plants += [] if not b2 else [
        ("a marked readout quoted bare where STU is among the modes", mcirc + 'P is <disp v="W06" kind="widget" k="cos">0.8660</disp>.\n',
         "STU draws ≈ before cos, and the prose quotes it bare there"),
        ("a marked readout quoted with ≈ in the 33s mode", mcirc + split.replace('m="33s,35s"><disp v="W06" kind="widget" k="cos">0.8660',
         'm="33s,35s"><disp v="W06" kind="widget" k="cos">≈0.8660'), "the prose quotes ≈ where the modes are 33s 35s"),
        ("an unmarked readout quoted with ≈", circ + split, "the prose quotes '≈0.8660', the widget shows '0.8660'"),
    ]
    # T249 batch 3: still pictures, no calculator, exact text (abacus #22080's plants in this layer)
    prot = "```widget W13 protractor\nangle: 50\nshows: angle | 50°\nshows: other | 130°\nshows: kind | acute\n```\n"
    cross = ("```widget W14 crossing\nmarks: numbers\nb: 70\nshows: a | 110°\nshows: b | 70°\nshows: c | 110°\n"
             "shows: d | 70°\n```\n")
    trans = ("```widget W15 transversal\nmarks: numbers\nq: 65\n" + "".join(
        f"shows: {k} | {'65' if k in 'qsuw' else '115'}°\n" for k in "pqrstuvw") + "```\n")
    tri = "```widget W16 right-triangle\nmarks: numbers\nhyp: 5\nangle: 70\nunit: m\nfrom: a\n```\n"
    par = "```widget W17 parallax\np: 0.3136\n```\n"
    polar = "```widget W18 polar-point\nmarks: numbers\nx: 3\ny: 4\ntwin: none\ndrag: off\n```\n"
    tree = "```widget W19 choice-tree\ncounts: 3 4 2\nnames: shirt trousers shoes\nshows: ends | 24\n```\n"
    dice = "```widget W20 dice-grid\nevent: double-six\nshows: count | 1 of 36\n```\n"
    b3 = all(n in widgets for n in ("protractor", "crossing", "transversal", "right-triangle", "parallax",
                                    "polar-point", "choice-tree", "dice-grid"))
    greens += [] if not b3 else [
        prot, cross, trans, tri, par, polar, tree, dice,
        prot.replace("angle: 50", "angle: 90").replace("angle | 50°", "angle | 90°").replace("other | 130°", "other | 90°")
        .replace("kind | acute", "kind | right"),
        polar.replace("x: 3", "x: -3").replace("twin: none", "twin: atan"),
        dice.replace("double-six", "even-first").replace("1 of 36", "18 of 36"),
        dice.replace("double-six", "sum-7").replace("1 of 36", "6 of 36"),
        tree.replace("counts: 3 4 2\nnames: shirt trousers shoes", "counts: 6 4 2\nnames: shirt trousers shoes")
        .replace("ends | 24", "ends | 48"),
    ]
    plants += [] if not b3 else [
        ("a protractor angle that is not whole", prot.replace("angle: 50", "angle: 50.5"), "angle is a whole number of degrees"),
        ("a protractor angle of 0", prot.replace("angle: 50", "angle: 0"), "not a number from 1 to 179"),
        ("a protractor read on its other scale", prot.replace("angle | 50°", "angle | 130°"),
         "shows angle '130°', but it shows '50°'"),
        ("a protractor's other scale that does not add to 180", prot.replace("other | 130°", "other | 310°"),
         "shows other '310°', but it shows '130°'"),
        ("an angle of 89 named right", prot.replace("angle: 50", "angle: 89").replace("angle | 50°", "angle | 89°")
         .replace("other | 130°", "other | 91°").replace("kind | acute", "kind | right"),
         "shows kind 'right', but it shows 'acute'"),
        ("an angle of 90 named acute", prot.replace("angle: 50", "angle: 90").replace("angle | 50°", "angle | 90°")
         .replace("other | 130°", "other | 90°"), "shows kind 'acute', but it shows 'right'"),
        ("an angle of 91 named right", prot.replace("angle: 50", "angle: 91").replace("angle | 50°", "angle | 91°")
         .replace("other | 130°", "other | 89°").replace("kind | acute", "kind | right"),
         "shows kind 'right', but it shows 'obtuse'"),
        ("a crossing's a and b swapped", cross.replace("a | 110°\nshows: b | 70°", "a | 70°\nshows: b | 110°"),
         "shows a '70°', but it shows '110°'"),
        ("a crossing whose d is a's", cross.replace("d | 70°", "d | 110°"), "shows d '110°', but it shows '70°'"),
        ("a crossing's angle in radians", cross.replace("b: 70", "b: 1.2217"), "b is a whole number of degrees"),
        ("a crossing's angle of 180", cross.replace("b: 70", "b: 180"), "not a number from 1 to 179"),
        ("a transversal's two groups swapped", trans.replace("p | 115°", "p | 65°").replace("q | 65°", "q | 115°"),
         "shows p '65°', but it shows '115°'"),
        ("a transversal with an alternate angle that is not equal", trans.replace("u | 65°", "u | 115°"),
         "shows u '115°', but it shows '65°'"),
        ("a transversal's q that is not whole", trans.replace("q: 65", "q: 65.5"), "q is a whole number of degrees"),
        ("a right triangle's angle too steep to label", tri.replace("angle: 70", "angle: 89"), "not a number from 15 to 75"),
        ("a right triangle's angle that is not whole", tri.replace("angle: 70", "angle: 70.5"),
         "angle is a whole number of degrees"),
        ("a right triangle's unit not offered", tri.replace("unit: m", "unit: in"), "not one of m cm km"),
        ("a parallax angle of 0", par.replace("p: 0.3136", "p: 0"), "not a number from 0.0001 to 10"),
        ("a polar point at O", polar.replace("x: 3\ny: 4", "x: 0\ny: 0"), "the point is O itself"),
        ("a polar point off the whole numbers", polar.replace("x: 3", "x: 2.5"), "x and y are whole numbers"),
        ("an ATAN twin for a point right of the y axis", polar.replace("twin: none", "twin: atan"),
         "twin atan at x = 3"),
        ("a tree's counts and names of different lengths", tree.replace("names: shirt trousers shoes", "names: shirt trousers"),
         "2 names for 3 counts"),
        ("a tree with 49 ends", tree.replace("counts: 3 4 2\nnames: shirt trousers shoes", "counts: 7 7\nnames: shirt hat")
         .replace("ends | 24", "ends | 49"), "not whole numbers from 1 to 6"),
        ("a tree with more ends than a phone's column", tree.replace("counts: 3 4 2", "counts: 6 3 3")
         .replace("ends | 24", "ends | 54"), "54 ends: at most 48"),
        ("a tree with five steps", tree.replace("counts: 3 4 2\nnames: shirt trousers shoes",
                                                "counts: 2 2 2 2 2\nnames: a b c d e").replace("ends | 24", "ends | 32"),
         "5 steps: a tree has 1 to 4"),
        ("a tree whose ends are added, not multiplied", tree.replace("ends | 24", "ends | 9"),
         "shows ends '9', but it shows '24'"),
        ("a tree's name with a capital", tree.replace("names: shirt", "names: Shirt"), "not lower-case words"),
        ("a double six counted as both orders", dice.replace("1 of 36", "2 of 36"), "shows count '2 of 36', but it shows '1 of 36'"),
        ("an even first die counted as a sixth", dice.replace("double-six", "even-first").replace("1 of 36", "6 of 36"),
         "shows count '6 of 36', but it shows '18 of 36'"),
        ("a sum of seven counted as one way", dice.replace("double-six", "sum-7"),
         "shows count '1 of 36', but it shows '6 of 36'"),
        ("a dice event not offered", dice.replace("double-six", "any-six"), "not one of"),
    ]
    # T249, the first six controls (A222; abacus #22253's plants): fences that open a control, and faults in the
    # fence, then faults planted in a state function or a reach, each of which walk() must refuse.
    arms = "```widget W21 angle-arms\nangle: 40\n```\n"
    drag = "```widget W22 polar-point\nmarks: numbers\nx: 3\ny: 4\ntwin: atan\ndrag: on\nshows: point | (3, 4)\n```\n"
    ctl = all(widgets.get(n, {}).get("controls") for n in STATES)
    greens += [] if not ctl else [
        arms, drag, tri.replace("unit: m\n", "unit: m\nshows: angle | 70°\n"), tri.replace("from: a", "from: b"),
        drag.replace("x: 3", "x: -3").replace("(3, 4)", "(−3, 4)"), polar.replace("twin: none", "twin: none\nshows: point | (3, 4)"),
        dice.replace("double-six", "sum-2"),
    ]
    plants += [] if not ctl else [
        ("a fence that writes a control's own state", prot.replace("angle: 50\n", "angle: 50\nflip: on\n"),
         "takes no parameter 'flip'"),
        ("a dragged point that opens outside the drag", drag.replace("x: 3", "x: 9").replace("(3, 4)", "(9, 4)"),
         "x '9' is outside its control's reach"),
        ("a point quoted with a hyphen for its minus", drag.replace("x: 3", "x: -3").replace("(3, 4)", "(-3, 4)"),
         "shows point '(-3, 4)', but it shows '(−3, 4)'"),
        ("an angle-arms angle of 180", arms.replace("angle: 40", "angle: 180"), "not a number from 1 to 179"),
        ("a right triangle that shows B's angle as A's", tri.replace("unit: m\n", "unit: m\nshows: angle | 20°\n"),
         "shows angle '20°', but it shows '70°'"),
        ("a right triangle measured from a corner it has not", tri.replace("from: a", "from: c"), "not one of a b"),
    ]
    # T249 after A226: the typed figures drawn (docs/proposals/2026-12-12-typed-figures.md; abacus #22582, primer #22583)
    split = ("```widget W23 split-angle\nwhole: 180\nangle: 70\nbase: coast road\narm: lane\nshows: angle | 70°\n"
             "shows: other | 110°\n```\n")
    corner = split.replace("W23", "W24").replace("whole: 180\nangle: 70\nbase: coast road\narm: lane", "whole: 90\nangle: 35\n"
             "base: wall\narm: path").replace("angle | 70°", "angle | 35°").replace("other | 110°", "other | 55°")
    ftree = "```widget W25 factor-tree\nn: 84\nshows: primes | 2 × 2 × 3 × 7\n```\n"
    nline = "```widget W26 number-line\nlo: -8\nhi: 5\nop: none\n```\n"
    names = lambda fence, cut: fence.replace("marks: numbers", "marks: names").split("shows:")[0].rstrip("\n") + "\n```\n" \
        if cut else fence.replace("marks: numbers", "marks: names")
    typed = all(n in widgets for n in ("split-angle", "factor-tree")) and "marks" in widgets.get("crossing", {}).get("params", {})
    greens += [] if not typed else [
        split, corner, ftree, nline, ftree.replace("n: 84", "n: 512").replace("2 × 2 × 3 × 7", " × ".join(["2"] * 9)),
        names(cross, True), names(trans, True).replace("q: 65", "q: 60"),
        names(tri, False).replace("hyp: 5\n", "").replace("unit: m\n", ""), names(polar, False),
    ]
    plants += [] if not typed else [
        ("a split angle as wide as its straight line", split.replace("angle: 70", "angle: 180"), "angle 180 is not below whole 180"),
        ("a split angle of 90 in a right angle", corner.replace("angle: 35", "angle: 90"), "angle 90 is not below whole 90"),
        ("a corner's other angle taken from 180", corner.replace("other | 55°", "other | 145°"),
         "shows other '145°', but it shows '55°'"),
        ("a split angle whole that is no angle pair", split.replace("whole: 180", "whole: 360"), "not one of 90 180"),
        ("a base line's name with a capital", split.replace("base: coast road", "base: Coast road"), "not lower-case words"),
        ("a factor tree of a prime", ftree.replace("n: 84", "n: 97"), "n 97 is prime"),
        ("a factor tree whose leaves miss a 2", ftree.replace("2 × 2 × 3 × 7", "2 × 3 × 7"),
         "shows primes '2 × 3 × 7', but it shows '2 × 2 × 3 × 7'"),
        ("a factor tree of 1000, off its range", ftree.replace("n: 84", "n: 1000"), "not a number from 4 to 999"),
        ("a names-only crossing at a right angle", names(cross, True).replace("b: 70", "b: 90"),
         "b 90 with marks: names"),
        ("a names-only crossing that prints a number", names(cross, False), "marks: names prints no number"),
        ("a names-only transversal square across", names(trans, True).replace("q: 65", "q: 90"), "q 90 with marks: names"),
        ("a names-only triangle that prints its angle", names(tri, False).replace("from: a\n", "from: a\nshows: angle | 70°\n"),
         "marks: names prints no number"),
        ("a names-only point that drags", names(polar, False).replace("drag: off", "drag: on"),
         "takes drag: off, not 'on'"),
        ("a names-only point with ATAN's twin", names(polar, False).replace("x: 3", "x: -3").replace("twin: none", "twin: atan"),
         "takes twin: none, not 'atan'"),
        ("a quote of a names-only figure", names(cross, True) + '\nb is <disp v="W14" kind="widget" k="b">70°</disp>.\n',
         "the widget has no shows: line for b"),
        ("a bare number line with a marker's start", nline.replace("op: none", "op: none\nstart: 2"),
         "op none draws no marker, so it takes no start"),
        ("a bare number line that prints a readout", nline.replace("op: none", "op: none\nshows: end | 2"),
         "op none prints no readout"),
        ("a numbered triangle with no hypotenuse", tri.replace("hyp: 5\n", ""), "no hyp: line"),
        ("a crossing with no marks line", cross.replace("marks: numbers\n", ""), "no marks: line"),
    ]
    # grid (pre-algebra unit 10, abacus #32419)
    town = ("```widget W27 grid\nacross: x\nxlo: -6\nxhi: 6\nxstep: 1\nup: y\nylo: -6\nyhi: 6\nystep: 1\n"
            "points: A 3 2, B -4 1, C 0 4\nlabels: pairs\ndrag: off\n```\n")
    move = town.replace("A 3 2, B -4 1, C 0 4", "P 3 2").replace("drag: off", "drag: on\nshows: point | (3, 2)")
    square = town.replace("ylo: -6\nyhi: 6", "ylo: 0\nyhi: 9").replace("A 3 2, B -4 1, C 0 4\nlabels: pairs",
                                                                     ". -3 9, . -2 4, . -1 1, . 0 0, . 1 1, . 2 4, . 3 9\nlabels: dots")
    price = ("```widget W28 grid\nacross: kilometres\nxlo: 0\nxhi: 6\nxstep: 1\nup: coins\nylo: 0\nyhi: 30\nystep: 2\n"
             "lines: 4 6, 2 14\nnames: first second\nmeet: shown\ndrag: off\nshows: meet | (4, 22)\n```\n")
    tri = ("```widget W23 triangle\na: 62\nb: 71\nmarks: numbers\nwith: nothing\nmove: on\nshows: a | 62°\nshows: b | 71°\n"
           "shows: c | 47°\n```\n")
    out_ = tri.replace("with: nothing\nmove: on", "with: outside\nmove: off").replace("shows: c | 47°", "shows: out | 133°")
    named_ = "```widget W24 triangle\na: 62\nb: 71\nmarks: names\nwith: parallel\nmove: off\n```\n"
    cut = named_.replace("a: 62\nb: 71", "a: 70\nb: 70").replace("parallel", "halved")
    sss = "```widget W25 swing\nfrom: arc\nbase: 8\nleft: 6\nright: 7\nshows: meets | 2\n```\n"
    ssa = sss.replace("from: arc", "from: ray").replace("left: 6", "left: 30").replace("right: 7", "right: 5")
    four = "```widget W26 four-triangles\na: 5\nb: 12\nslid: 0\nmarks: numbers\nmove: on\nshows: left | 169\n```\n"
    fnames = "```widget W27 four-triangles\na: 5\nb: 12\nslid: 3\nmarks: names\nmove: off\n```\n"
    three = "```widget W28 right-squares\na: 3\nb: 4\nmarks: numbers\nshows: first | 9\nshows: second | 16\nshows: long | 25\n```\n"
    if "four-triangles" in widgets:
        greens += [four, fnames, fnames.replace("slid: 3", "slid: 0"), three, three.replace("marks: numbers\nshows: first | 9\nshows: second | 16\nshows: long | 25", "marks: names")]
        plants += [
            ("the whole large square taken for what is left", four.replace("| 169", "| 289"), "shows left '289', but it shows '169'"),
            ("four slides", fnames.replace("slid: 3", "slid: 4"), "slid"),
            ("half a slide", fnames.replace("slid: 3", "slid: 1.5"), "are whole numbers"),
            ("the four triangles that move with names only", fnames.replace("move: off", "move: on"), "move: on takes marks: numbers"),
            ("a names-only square that prints its area", fnames.replace("move: off\n", "move: off\nshows: left | 169\n"), "marks: names prints no number"),
            ("letters on two equal short sides", fnames.replace("b: 12", "b: 5"), "two different short sides"),
            ("the square on the hypotenuse from the sides added", three.replace("long | 25", "long | 49"), "shows long '49', but it shows '25'"),
        ]
    slide = "```widget W28 cut-slide\nbase: 9\nheight: 5\nlean: 3\nstrips: 1\nstep: 0\nmarks: numbers\nmove: on\nshows: area | 45\n```\n"
    flat3 = slide.replace("base: 9", "base: 4").replace("height: 5", "height: 6").replace("lean: 3", "lean: 9").replace("strips: 1", "strips: 3").replace("| 45", "| 24")
    top = "```widget W29 slide-top\nkind: triangle\nbase: 9\nheight: 5\ntop: 2\ncopy: off\nmarks: numbers\nmove: on\nshows: area | 22.5\n```\n"
    twins = top.replace("copy: off", "copy: on").replace("marks: numbers", "marks: names").replace("move: on\nshows: area | 22.5", "move: off")
    if "cut-slide" in widgets:
        greens += [slide, flat3, flat3.replace("step: 0", "step: 2").replace("move: on", "move: off"),
                   slide.replace("marks: numbers", "marks: names").replace("move: on\nshows: area | 45", "move: off")]
        plants += [
            ("a parallelogram's area from its slanted side", slide.replace("| 45", "| 54"), "shows area '54', but it shows '45'"),
            ("a parallelogram that leans past its base in one strip", slide.replace("base: 9", "base: 4").replace("lean: 3", "lean: 9").replace("| 45", "| 20"), "misses the base"),
            ("strips of a height that isn't whole", flat3.replace("height: 6", "height: 5").replace("| 24", "| 20"), "are whole numbers"),
            ("one strip put above others", slide.replace("step: 0", "step: 2").replace("move: on", "move: off"), "there is only one"),
            ("pieces that move with names only", slide.replace("marks: numbers", "marks: names").replace("shows: area | 45\n", ""), "move: on takes marks: numbers"),
            ("a parallelogram too wide for a phone", slide.replace("base: 9", "base: 12").replace("lean: 3", "lean: 5").replace("| 45", "| 60"), "17 wide"),
        ]
    rim = "```widget W30 circle-angle\ncentre: 100\nat: -30\nwith: centre\nmarks: numbers\nmove: on\nshows: edge | 50°\nshows: centre | 100°\n```\n"
    why = "```widget W31 circle-angle\ncentre: 100\nat: 0\nwith: split\nmarks: names\nmove: off\n```\n"
    poly = "```widget W32 polygon-circle\nsides: 12\nwith: both\nmarks: numbers\nmove: on\nshows: inside | 3.1058\nshows: outside | 3.2154\n```\n"
    first = "```widget W33 polygon-circle\nsides: 6\nwith: step\nmarks: names\nmove: off\n```\n"
    if "circle-angle" in widgets:
        greens += [rim, why, why.replace("at: 0", "at: -50"), why.replace("at: 0", "at: -90"), rim.replace("centre: 100", "centre: 180").replace("| 50°", "| 90°").replace("| 100°", "| 180°")]
        plants += [
            ("an angle at the edge as large as the one at the centre", rim.replace("| 50°", "| 100°"), "shows edge '100°', but it shows '50°'"),
            ("the angle at the centre halved", rim.replace("| 100°", "| 50°"), "shows centre '50°', but it shows '100°'"),
            ("an odd angle at the centre", rim.replace("centre: 100", "centre: 101"), "an even number"),
            ("a point of the circle that stands on A", rim.replace("at: -30", "at: -130"), "at most 120"),
            ("the angle at the centre quoted and not drawn", rim.replace("with: centre", "with: nothing"), "without with: centre"),
            ("the circle's reason with numbers", why.replace("marks: names", "marks: numbers"), "with: split takes marks: names"),
            ("the circle's reason with O almost on a side", why.replace("at: 0", "at: -40"), "too thin to mark"),
            ("a names-only circle that prints its angle", why.replace("move: off\n", "move: off\nshows: edge | 50°\n"), "marks: names prints no number"),
        ]
    if "circle-angle" in widgets:
        greens += [why.replace("with: split", "with: inside")]
        plants += [("a ship inside the circle with numbers", why.replace("with: split", "with: inside").replace("marks: names", "marks: numbers"), "with: inside takes marks: names"),
                   ("a ship inside that lies on the centre", why.replace("with: split", "with: inside").replace("at: 0", "at: 50"), "P would lie on O")]
    touch = "```widget W36 tangent\nradius: 5\ndistance: 13\nwith: one\nmarks: numbers\n```\n"
    if "tangent" in widgets:
        greens += [touch, touch.replace("with: one", "with: both").replace("numbers", "names"), touch.replace("with: one", "with: why").replace("numbers", "names")]
        plants += [
            ("a tangent from a point inside the circle", touch.replace("distance: 13", "distance: 4"), "between 1.2 and 3 times"),
            ("a tangent that gives its length away", touch.replace("marks: numbers\n", "marks: numbers\nshows: length | 12\n"), "shows no 'length'"),
            ("two tangents with numbers", touch.replace("with: one", "with: both"), "with: both takes marks: names"),
        ]
    big = "```widget W37 enlarge\nwide: 2\nhigh: 3\nby: times\namount: 1.5\nmove: on\nshows: wide | 3\nshows: high | 4.5\n```\n"
    cutp = "```widget W38 parallel-cut\nab: 10\nac: 15\nad: 4\nwith: nothing\nmarks: numbers\nmove: on\nshows: db | 6\nshows: ae | 6\nshows: ec | 9\n```\n"
    why6 = "```widget W39 parallel-cut\nab: 8\nac: 12\nad: 3\nwith: areas\nmarks: names\nmove: off\n```\n"
    tile = "```widget W40 tiles\ntimes: 3\nmove: on\nshows: count | 9\n```\n"
    three = "```widget W41 three-triangles\nleft: 9\nright: 16\nwith: angles\nmarks: names\n```\n"
    water = "```widget W42 over-water\nab: 24\nbc: 15\ncd: 18\nmarks: numbers\n```\n"
    mid = "```widget W48 middles\npoints: A 0 0, B 8 2, C 6 8, D 2 6\nmove: on\nshows: middles | (4, 1), (7, 5), (4, 7), (1, 3)\n```\n"
    shore = "```widget W49 shore\na: 3\nacross: 12\nb: 6\nat: 4\nfolded: yes\nmove: on\nshows: way | 15.00\n```\n"
    flag = "points: A 1 1, B 1 5, C 3 4"
    slide = f"```widget W50 slide\n{flag}\nacross: 4\nup: -2\nmove: on\nshows: image | (5, −1), (5, 3), (7, 2)\n```\n"
    fold = f"```widget W51 fold\n{flag}\nline: upright\nat: 0\nmove: on\nshows: image | (−1, 1), (−1, 5), (−3, 4)\n```\n"
    turned = f"```widget W52 turn\n{flag}\nx: 0\ny: 0\nquarters: 1\nmove: on\nshows: image | (−1, 1), (−5, 1), (−4, 3)\n```\n"
    parts = "```widget W53 circle-parts\npoints: 6\nmove: on\nshows: parts | 31\n```\n"
    well = "```widget W54 middle-line\npoints: A 0 0, B 8 0, C 2 6\nx: 4\ny: 2\nlines: yes\nmove: on\nshows: pa | 4.47\nshows: pb | 4.47\nshows: pc | 4.47\n```\n"
    lean = "```widget W55 two-lines\nleft: 61\nright: 64\nmove: on\nshows: meet | 3°\n```\n"
    foil = "```widget W56 grown-square\nlaid: rectangle\ngap: true\nmove: on\nshows: area | 65\n```\n"
    if "grown-square" in widgets:
        greens += [foil, foil.replace("true", "larger"), foil.replace("rectangle", "square").replace("65", "64")]
        plants += [("a square with a gap", foil.replace("rectangle", "square").replace("true", "larger").replace("65", "64"), "has no gap to show larger"),
                   ("the square's area for the rectangle", foil.replace("65", "64"), "shows area '64', but it shows '65'")]
    if "two-lines" in widgets:
        greens += [lean, lean.replace("64", "61").replace("3°", "never"), lean.replace("64", "170").replace("3°", "109°"), lean.replace("64", "10").replace("3°", "51°")]
        plants += [("parallel lines that meet", lean.replace("64", "61"), "shows meet '3°', but it shows 'never'"),
                   ("both angles taken into the triangle", lean.replace("3°", "55°"), "shows meet '55°', but it shows '3°'"),
                   ("the smaller angle between the lines for the triangle's", lean.replace("64", "170").replace("3°", "71°"), "shows meet '71°', but it shows '109°'"),
                   ("a line that lies on the line across", lean.replace("64", "180"), "not a number from 10 to 170")]
    if "middle-line" in widgets:
        greens += [well, well.replace(", C 2 6", "").replace("shows: pc | 4.47\n", "").replace("lines: yes", "lines: no")]
        plants += [("three houses on one line", well.replace("C 2 6", "C 4 0"), "their middle lines never meet"),
                   ("two houses in one place", well.replace("B 8 0", "B 0 0"), "two in one place"),
                   ("a house without its letter", well.replace("C 2 6", "D 2 6"), "is two houses"),
                   ("the two steps added", well.replace("shows: pa | 4.47", "shows: pa | 6.00"), "shows pa '6.00', but it shows '4.47'")]
    if "circle-parts" in widgets:
        greens += [parts, parts.replace("6", "4").replace("31", "8")]
        plants += [("six points, and the doubling goes on", parts.replace("31", "32"), "shows parts '32', but it shows '31'"),
                   ("seven points", parts.replace("points: 6", "points: 7"), "not a number from 2 to 6")]
    if "middles" in widgets:
        diag = fold.replace("upright", "diagonal").replace("move: on", "move: off").replace("(−1, 1), (−1, 5), (−3, 4)", "(1, 1), (5, 1), (4, 3)")
        greens += [mid, shore, shore.replace("yes", "no"), slide, fold, diag, turned, turned.replace("quarters: 1", "quarters: 2").replace("(−1, 1), (−5, 1), (−4, 3)", "(−1, −1), (−1, −5), (−3, −4)")]
        plants += [
            ("three corners and a letter too few", mid.replace(", D 2 6", ""), "is four corners"),
            ("the corners for the middles", mid.replace("| (4, 1), (7, 5)", "| (8, 2), (7, 5)"), "shows middles"),
            ("a place at the shore beyond B", shore.replace("at: 4", "at: 13"), "beyond B"),
            ("the way as the crow flies", shore.replace("| 15.00", "| 12.37"), "shows way '12.37', but it shows '15.00'"),
            ("a slide off the grid", slide.replace("up: -2", "up: -8").replace("shows: image | (5, −1), (5, 3), (7, 2)\n", "").replace("across: 4", "across: 7"), "leaves the grid"),
            ("a slide with across and up swapped", slide.replace("| (5, −1), (5, 3), (7, 2)", "| (−1, 5), (−1, 9), (1, 8)"), "shows image"),
            ("a figure that crosses itself", slide.replace("C 3 4", "C 3 4, D 0 3, E 4 2"), "meet away from their corners"),
            ("a fold over the wrong axis", fold.replace("| (−1, 1), (−1, 5), (−3, 4)", "| (1, −1), (1, −5), (3, −4)"), "shows image"),
            ("the line y = x, moved", diag.replace("at: 0", "at: 2").replace("shows: image | (1, 1), (5, 1), (4, 3)\n", ""), "line: diagonal is y = x"),
            ("a quarter turn without its minus sign", turned.replace("| (−1, 1), (−5, 1), (−4, 3)", "| (1, 1), (5, 1), (4, 3)"), "shows image"),
            ("a quarter turn to the right", turned.replace("| (−1, 1), (−5, 1), (−4, 3)", "| (1, −1), (5, −1), (4, −3)"), "shows image"),
        ]
    lay = "```widget W43 layers\nlong: 5\nwide: 3\nhigh: 4\nup: 2\nmove: on\nshows: count | 30\n```\n"
    tin = "```widget W44 unrolled\nsolid: tin\nradius: 3.7\nhigh: 10.8\nopen: no\nmarks: numbers\nmove: on\n```\n"
    thirds = "```widget W45 three-pyramids\napart: no\nmove: on\n```\n"
    ball = "```widget W46 half-ball\nradius: 5\nat: 3\nmarks: numbers\nmove: on\nshows: slice | 16\n```\n"
    cube = "```widget W47 cubes\ntimes: 3\nmove: on\nshows: count | 27\n```\n"
    if "layers" in widgets:
        greens += [lay, tin, tin.replace("solid: tin\nradius: 3.7\nhigh: 10.8", "solid: box\nlong: 5\nwide: 4\nhigh: 3").replace("numbers", "names"), thirds, ball,
                   ball.replace("numbers\nmove: on\nshows: slice | 16", "names\nmove: off"), cube]
        plants += [
            ("a box counted by adding its sides", lay.replace("| 30", "| 10"), "shows count '10', but it shows '30'"),
            ("more layers than the box is high", lay.replace("up: 2", "up: 6"), "more layers than the box is high"),
            ("a tin with a length and a width", tin.replace("radius: 3.7", "radius: 3.7\nlong: 5"), "solid: tin takes no long"),
            ("a box without its width", tin.replace("solid: tin\nradius: 3.7", "solid: box\nlong: 12"), "no wide: line"),
            ("a label that gives its area away", tin.replace("move: on\n", "move: on\nshows: area | 251.1\n"), "shows no 'area'"),
            ("a slice as wide as the ball at every height", ball.replace("| 16", "| 25"), "shows slice '25', but it shows '16'"),
            ("a cut above the ball", ball.replace("at: 3", "at: 7"), "above the top"),
            ("the letters on a figure that moves", ball.replace("numbers", "names").replace("shows: slice | 16\n", ""), "marks: names is a still"),
            ("three times as long, nine cubes", cube.replace("| 27", "| 9"), "shows count '9', but it shows '27'"),
        ]
    if "over-water" in widgets:
        greens += [water, water.replace("numbers", "names")]
        plants += [("a width across the water that is given away", water.replace("marks: numbers\n", "marks: numbers\nshows: ap | 28.8\n"), "shows no 'ap'"),
                   ("a triangle on the land too thin to see", water.replace("bc: 15", "bc: 5"), "too thin to read")]
    if "enlarge" in widgets:
        greens += [big, big.replace("by: times", "by: plus").replace("| 3\n", "| 3.5\n"), cutp, why6, tile, three, three.replace("with: angles", "with: circle").replace("names", "numbers")]
        plants += [
            ("the same length added and called an enlargement", big.replace("| 4.5", "| 3.5"), "shows high '3.5', but it shows '4.5'"),
            ("a rectangle that grows off the grid", big.replace("wide: 2", "wide: 5").replace("| 3\n", "| 7.5\n"), "at most 4 wide"),
            ("the part of AC that is longer by as much as DB", cutp.replace("ec | 9", "ec | 8"), "shows ec '8', but it shows '9'"),
            ("D beyond B", cutp.replace("ad: 4", "ad: 12"), "between its ends"),
            ("a side cut into sevenths", cutp.replace("ab: 10", "ab: 14").replace("ac: 15", "ac: 10"), "aren't whole or halves"),
            ("the areas with numbers beside them", why6.replace("marks: names", "marks: numbers"), "with: areas takes marks: names"),
            ("three times as long, three triangles", tile.replace("| 9", "| 3"), "shows count '3', but it shows '9'"),
            ("a height that is given away", three.replace("marks: names\n", "marks: numbers\nshows: height | 12\n"), "shows no 'height'"),
            ("a part too short to see", three.replace("left: 9", "left: 1"), "too thin to read"),
        ]
    pie = "```widget W34 slices\ncount: 12\nstep: 0\nmove: on\n```\n"
    if "slices" in widgets:
        greens += [pie, pie.replace("count: 12", "count: 48").replace("step: 0", "step: 1").replace("move: on", "move: off")]
        plants += [
            ("slices that give their area away", pie.replace("move: on\n", "move: on\nshows: area | 78.5\n"), "shows no 'area'"),
            ("a circle in 7 slices", pie.replace("count: 12", "count: 7"), "count"),
        ]
    pole = "```widget W35 pole-shadow\nangle: 30\nmarks: numbers\nmove: on\nshows: angle | 30°\n```\n"
    if "pole-shadow" in widgets:
        greens += [pole, pole.replace("marks: numbers", "marks: names").replace("move: on\nshows: angle | 30°", "move: off")]
        plants += [
            ("the angle at the ground for the one at the pole's top", pole.replace("| 30°", "| 60°"), "shows angle '60°', but it shows '30°'"),
            ("a pole whose ray misses the Earth", pole.replace("angle: 30", "angle: 70").replace("| 30°", "| 70°"), "angle"),
            ("a names-only pole that moves", pole.replace("marks: numbers", "marks: names").replace("shows: angle | 30°\n", ""), "move: on takes marks: numbers"),
        ]
    if "polygon-circle" in widgets:
        greens += [poly, first, first.replace("with: step", "with: spokes"), poly.replace("sides: 12", "sides: 96").replace("3.1058", "3.1410").replace("3.2154", "3.1427"), poly.replace("both", "inside").replace("shows: outside | 3.2154\n", "")]
        plants += [
            ("the inner and the outer polygon swapped", poly.replace("3.1058", "3.2154", 1), "shows inside '3.2154', but it shows '3.1058'"),
            ("the outer way round quoted and not drawn", poly.replace("with: both", "with: inside"), "without with: both"),
            ("the outer way round quoted with spokes", poly.replace("with: both", "with: spokes"), "without with: both"),
            ("a polygon with 10 sides", poly.replace("sides: 12", "sides: 10"), "sides"),
            ("the first doubling with 12 sides", first.replace("sides: 6", "sides: 12"), "takes sides: 6"),
        ]
    if "slide-top" in widgets:
        greens += [top, twins, top.replace("height: 5", "height: 3").replace("22.5", "13.5"), top.replace("top: 2", "top: -3"), top.replace("kind: triangle", "kind: parallelogram").replace("22.5", "45")]
        plants += [
            ("a triangle's area with the half forgotten", top.replace("| 22.5", "| 45"), "shows area '45', but it shows '22.5'"),
            ("a parallelogram with a turned copy", top.replace("kind: triangle", "kind: parallelogram").replace("copy: off", "copy: on").replace("move: on", "move: off").replace("22.5", "45"), "is a triangle's"),
            ("a moving top on a figure too low for its number", top.replace("height: 5", "height: 2").replace("22.5", "9"), "move: on takes a height of 3 or more"),
            ("a turned copy that moves", top.replace("copy: off", "copy: on"), "copy: off"),
            ("a names-only figure on a base that prints its area", twins.replace("move: off\n", "move: off\nshows: area | 22.5\n"), "marks: names prints no number"),
        ]
    if "swing" in widgets:
        greens += [sss, ssa, sss.replace("base: 8", "base: 14").replace("| 2", "| 0"), ssa.replace("right: 5", "right: 9").replace("| 2", "| 1"),
                   ssa.replace("right: 5", "right: 3").replace("| 2", "| 0"), ssa.replace("left: 30", "left: 110").replace("| 2", "| 0")]
        plants += [
            ("two sides that don't reach, said to meet", sss.replace("base: 8", "base: 14"), "shows meets '2', but it shows '0'"),
            ("the second triangle overlooked", ssa.replace("| 2", "| 1"), "shows meets '1', but it shows '2'"),
            ("three sides that close flat", sss.replace("base: 8", "base: 13"), "only touch"),
            ("an arc that only touches the ray", ssa.replace("right: 5", "right: 4"), "only touch"),
            ("an arc longer than the figure", sss.replace("left: 6", "left: 30"), "at most 20 centimetres"),
            ("a side that is not whole", sss.replace("right: 7", "right: 7.5"), "are whole numbers"),
        ]
    if "triangle" in widgets:
        greens += [tri, out_, named_, cut, named_.replace("parallel", "outside")]
        plants += [
            ("a triangle's third angle from a full turn", tri.replace("c | 47°", "c | 227°"), "shows c '227°', but it shows '47°'"),
            ("a triangle's exterior angle that is the inside one", out_.replace("133°", "47°"), "shows out '47°', but it shows '133°'"),
            ("two angles that leave nothing for C", out_.replace("b: 71", "b: 118"), "leave 0 for C"),
            ("a triangle's angle that is not whole", tri.replace("a: 62", "a: 62.5"), "a and b are whole numbers"),
            ("a triangle that moves with names only", named_.replace("move: off", "move: on"), "move: on takes marks: numbers"),
            ("a triangle that opens where its controls don't reach", tri.replace("a: 62", "a: 85").replace("b: 71", "b: 75"), "which its controls never reach"),
            ("a names-only triangle that prints a number", named_.replace("move: off\n", "move: off\nshows: c | 47°\n"), "marks: names prints no number"),
            ("equal angles where no stroke is drawn", named_.replace("b: 71", "b: 56"), "turn the triangle round"),
            ("a halving line in a triangle with three equal sides", cut.replace("a: 70\nb: 70", "a: 60\nb: 60"), "the halving line's foot"),
            ("a halving line with numbers", cut.replace("marks: names", "marks: numbers"), "takes marks: names"),
            ("a halving line between unequal sides", cut.replace("b: 70", "b: 60"), "halves C between equal sides"),
            ("an exterior angle that is not drawn", out_.replace("with: outside", "with: nothing"), "shows out without with: outside"),
            ("a triangle with no marks line", tri.replace("marks: numbers\n", ""), "no marks: line"),
        ]
    half = price.replace("ystep: 2", "ystep: 5").replace("4 6, 2 14", "2 1, 0 6").replace("(4, 22)", "(2.5, 6)")
    hide = price.replace("meet: shown", "meet: hidden").replace("shows: meet | (4, 22)\n", "")
    never = hide.replace("4 6, 2 14", "2 3, 2 5")
    has_grid = "grid" in widgets
    greens += [] if not has_grid else [town, move, square, price, half, hide, never, town.replace("labels: pairs", "labels: names"),
                                       price.replace("lines: 4 6, 2 14\nnames: first second\nmeet: shown", "lines: 4 6\nnames: price")
                                       .replace("shows: meet | (4, 22)\n", "")]
    plants += [] if not has_grid else [
        ("a grid's point with no second number", town.replace("A 3 2", "A 3"), "not points in the form"),
        ("a grid's point off the whole numbers", town.replace("A 3 2", "A 3.5 2"), "not points in the form"),
        ("a grid's point off the grid", town.replace("A 3 2", "A 7 2"), "point A (7, 2) is off the grid"),
        ("two points with one letter", town.replace("B -4 1", "A -4 1"), "the same letter"),
        ("two points in one place", town.replace("B -4 1", "B 3 2"), "in the same place"),
        ("eight points", square.replace(". 3 9", ". 3 9, . 5 5"), "8 points"),
        ("a letter that dots would lose", square.replace(". 0 0", "O 0 0"), "O would be lost"),
        ("a named point with no letter", town.replace("labels: pairs", "labels: names").replace("C 0 4", ". 0 4"), "a point with no letter"),
        ("points with no labels line", town.replace("labels: pairs\n", ""), "labels: is given exactly when there are points"),
        ("an axis that misses 0", town.replace("xlo: -6", "xlo: 1"), "not a number from -100 to 0"),
        ("an axis of no length", town.replace("ylo: -6\nyhi: 6", "ylo: 0\nyhi: 0"), "it holds 0, and has a length"),
        ("an axis that ends between its steps", price.replace("yhi: 30\nystep: 2", "yhi: 30\nystep: 4"), "not whole steps of 4"),
        ("an axis too fine for a phone", price.replace("ystep: 2", "ystep: 1"), "has 30 steps: at most 16"),
        ("a step that is not whole", price.replace("ystep: 2", "ystep: 2.5"), "are whole numbers"),
        ("an axis's name with a capital", price.replace("up: coins", "up: Coins"), "not lower-case words"),
        ("a grid with nothing on it", town.replace("points: A 3 2, B -4 1, C 0 4\nlabels: pairs\n", ""), "no points and no lines"),
        ("a line with a fraction in its rule", price.replace("4 6, 2 14", "4 6, 2.5 14"), "not lines in the form"),
        ("three lines", price.replace("4 6, 2 14", "4 6, 2 14, 0 6"), "3 lines: at most 7 and 2"),
        ("a line off the grid", price.replace("4 6, 2 14", "4 6, 2 40"), "the line 2 40 has fewer than two whole points"),
        ("one name for two lines", price.replace("names: first second", "names: first"), "one word for each line"),
        ("one line drawn twice", hide.replace("4 6, 2 14", "4 6, 4 6"), "the two lines are one line"),
        ("two lines that say nothing of their meeting", hide.replace("meet: hidden\n", ""), "meet: is given exactly when there are two lines"),
        ("a meeting place shown for lines that never meet", price.replace("4 6, 2 14", "2 3, 2 5"), "meet nowhere on the grid"),
        ("a meeting place with its two numbers changed round", price.replace("(4, 22)", "(22, 4)"),
         "shows meet '(22, 4)', but it shows '(4, 22)'"),
        ("a meeting place in thirds", price.replace("4 6, 2 14", "3 6, 0 10"), "more than one decimal"),
        ("a hidden meeting place in a shows line", hide.replace("drag: off", "drag: off\nshows: meet | (4, 22)"), "it prints no meet"),
        ("a hidden meeting place given away by a point", hide.replace("lines:", "points: M 4 22\nlabels: pairs\nlines:"), "gives the meeting place away"),
        ("a hidden meeting place marked by a letter", hide.replace("lines:", "points: M 4 22\nlabels: names\nlines:"), "gives the meeting place away"),
        ("a point to read where the words end a line", hide.replace("lines:", "points: E 0 6\nlabels: names\nlines:"), "the words give E away"),
        ("a point to read that lies between the grid's lines", price.replace("lines: 4 6, 2 14\nnames: first second\nmeet: shown", "points: A 3 7\nlabels: names")
         .replace("shows: meet | (4, 22)\n", ""), "lies between the grid's lines"),
        ("a dragged point whose pair is hidden", move.replace("labels: pairs", "labels: names"), "drag: on takes labels: pairs"),
        ("a still grid that shows a moving point", town.replace("drag: off", "drag: off\nshows: point | (3, 2)"), "it prints no point"),
        ("a dragged point with company", move.replace("P 3 2", "P 3 2, Q 1 1"), "alone on its grid"),
        ("a dragged point that opens outside its reach", move.replace("xhi: 6", "xhi: 8").replace("P 3 2", "P 7 2").replace("(3, 2)", "(7, 2)"),
         "outside its controls' reach"),
        ("a dragged point on a grid smaller than its reach", move.replace("xhi: 6", "xhi: 5"), "holds -6 to 6 both ways"),
        ("a dragged point's pair the wrong way round", move.replace("point | (3, 2)", "point | (2, 3)"),
         "shows point '(2, 3)', but it shows '(3, 2)'"),
    ]
    ell = town.replace("A 3 2, B -4 1, C 0 4", ". 0 0, . 6 0, . 6 2, . 3 2, . 3 5, . 0 5").replace("labels: pairs", "labels: dots\njoin: on")
    three = town.replace("labels: pairs", "labels: names\njoin: on")
    stairs = town.replace("A 3 2, B -4 1, C 0 4", "A -5 -4, B -4 -2, C 1 4").replace("labels: pairs", "labels: pairs\nsteps: on")
    if has_grid:
        greens += [stairs, ell, ell.replace("join: on", "join: on\ncuts: 3 0 3 2"), ell.replace("join: on", "join: on\ncuts: 0 0 3 2, 0 5 3 2"), three, three.replace("labels: names", "labels: pairs"), town.replace("labels: pairs", "labels: pairs\njoin: off")]
        plants += [
            ("steps to a point on the same level", stairs.replace("C 1 4", "C 1 -2"), "no triangle"),
            ("steps with no pairs", stairs.replace("labels: pairs", "labels: names"), "with labels: pairs"),
            ("steps on a joined figure", stairs.replace("steps: on", "steps: on\njoin: on"), "no join"),
            ("a cut that ends inside the figure", ell.replace("join: on", "join: on\ncuts: 3 0 3 1"), "from edge to edge"),
            ("a cut that leaves the figure", ell.replace("join: on", "join: on\ncuts: 6 2 3 5"), "stay inside the figure"),
            ("a cut along a side", ell.replace("join: on", "join: on\ncuts: 0 0 3 0"), "stay inside the figure"),
            ("two cuts that cross", ell.replace("join: on", "join: on\ncuts: 0 0 3 2, 0 2 3 0"), "two of the lines cross"),
            ("a cut with three numbers", ell.replace("join: on", "join: on\ncuts: 3 0 3"), "not cuts"),
            ("a cut without a joined figure", ell.replace("join: on", "cuts: 3 0 3 2"), "goes with join: on"),
            ("two points joined", three.replace("A 3 2, B -4 1, C 0 4", "A 3 2, B -4 1"), "takes three points or more"),
            ("a joined point that is no corner", ell.replace(". 6 0,", ". 3 0, . 6 0,"), "a point that is no corner"),
            ("a joined figure that crosses itself", ell.replace(". 0 0, . 6 0, . 6 2, . 3 2, . 3 5, . 0 5", ". 0 0, . 5 5, . 5 0, . 0 4"), "meet away from their corners"),
            ("a joined corner that touches another side", ell.replace(". 0 0, . 6 0, . 6 2, . 3 2, . 3 5, . 0 5", ". 0 0, . 6 0, . 6 6, . 3 0, . 0 6"), "meet away from their corners"),
            ("a joined point that can be dragged", move.replace("labels: pairs", "labels: pairs\njoin: on"), "without drag: on"),
            ("a joined figure with a letter missing", ell.replace(". 0 0,", "A 0 0,").replace("labels: dots", "labels: pairs"), "only some of the points have a letter"),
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
    # which die is first: (first, second), the first across the grid. The count can't tell a transposed grid (18 of 36
    # either way), so the cells are pinned here, and a probe that reads cells against dice_cells can't be fooled by a
    # transposed oracle (abacus #22108).
    cells = dice_cells("even-first")
    hit = (2, 1) in cells and (1, 2) not in cells
    print(f"{'ok  ' if hit else 'FAIL'} even-first marks (2, 1), the first die even, and not (1, 2)")
    ok &= hit
    if has_grid:            # the words of a grid: whole, and silent about what the reader is to find
        words = lambda f: grid_text({k.strip(): v.strip() for k, _, v in (l.partition(":") for l in WIDGET.search(f).group(3).splitlines())
                                     if k.strip() != "shows"})
        tells = lambda t: corner_text({k.strip(): v.strip() for k, _, v in (l.partition(":") for l in t.splitlines()[1:-1])
                                       if k.strip() != "shows"})
        told = [
            (words(town), "A grid. Across: x, from −6 to 6. Up: y, from −6 to 6. Point A is at (3, 2). Point B is at (−4, 1). "
                          "Point C is at (0, 4)."),
            (words(price), "A grid. Across: kilometres, from 0 to 6. Up: coins, from 0 to 30, a grid line every 2. A solid straight line, first, through "
                           "(0, 6) and (6, 30). A dashed straight line, second, through (0, 14) and (6, 26). The lines meet at (4, 22)."),
            (words(half)[-28:], "The lines meet at (2.5, 6)."),
            (words(stairs), "Dashed steps from A to B: 1 to the right and 2 up. Dashed steps from B to C: 5 to the right and 6 up."),
            (words(ell.replace("join: on", "join: on\ncuts: 3 0 3 2")), "and the last to the first. A dashed line cuts the figure from (3, 0) to (3, 2)."),
            (words(ell), "Dots at (0, 0), (6, 0), (6, 2), (3, 2), (3, 5), (0, 5). They are joined in this order, and the last to the first."),
            (swing_text({"from": "ray", "base": "8", "left": "30", "right": "5"}), "A ray leaves A at 30° to AB, and an arc of 5 centimetres "
                                                                                   "swings round B. They cross twice, both times above AB."),
            (four_text({"a": "5", "b": "12", "slid": "0", "marks": "numbers", "move": "on"}),
             "with the short sides 5 and 12. One lies in each corner. They leave a tilted square free in the middle. You can slide the triangles."),
            (squares_text({"a": "3", "b": "4", "marks": "numbers"}), "its area written in it: 9, 16, and 25 on the hypotenuse."),
            (cut_text({"base": "9", "height": "5", "lean": "3", "strips": "1", "step": "0", "marks": "numbers", "move": "on"}),
             "A parallelogram with the base 9 and the height 5. Its top leans over to the right by 3. A cut straight down from the top left corner "
             "takes off a right triangle at the left end. You can move the pieces."),
            (cut_text({"base": "4", "height": "6", "lean": "9", "strips": "3", "step": "1", "marks": "numbers", "move": "off"}),
             "It is sliced into 3 flat strips of the same height. The right triangle in each strip has slid to the right end. Each strip is a rectangle now, "
             "4 long and 2 high, and they lie like stairs."),
            (rim_text({"centre": "100", "at": "-30", "with": "centre", "marks": "numbers", "move": "on"}),
             "A circle with the centre O. On it are the points A at the bottom left and B at the bottom right, and C on the far side. C is 30° round to the left "
             "of the top. C is joined to A and to B, and the angle there is 50°. O is joined to A and to B, and the angle between them is 100°. You can move C "
             "along the circle."),
            (polygon_text({"sides": "6", "with": "spokes", "marks": "names", "move": "off"}),
             "A circle of radius 1, and inside it a polygon with 6 equal sides, its corners on the circle. Lines from the centre to the corners cut it into 6 triangles."),
            (enlarge_text({"wide": "2", "high": "3", "by": "times", "amount": "1.5", "move": "off"}),
             "A rectangle on a grid, 2 wide and 3 high. A dashed line runs from its bottom left corner through its opposite corner and on. A larger rectangle "
             "stands on the same bottom left corner, 3 wide and 4.5 high. Its opposite corner lies on the dashed line."),
            (parallel_text({"ab": "10", "ac": "15", "ad": "4", "with": "nothing", "marks": "numbers", "move": "off"}),
             "A triangle ABC, with A at the bottom left, C at the bottom right and B at the top. D is on the side AB and E on the side AC. The line DE is parallel "
             "to BC, and both carry the same arrow. AD is 4 long and DB is 6. AE is 6 and EC is 9."),
            (water_text({"ab": "24", "bc": "15", "cd": "18", "marks": "numbers"}),
             "Seen from above. Across the top runs the water, and P is a post on its far bank. A, B and C stand in a row on the near bank, A straight opposite P. D "
             "is below C, away from the water. There is a right angle at A and one at C. The line from P to D runs through B. So there are two triangles, ABP "
             "over the water and CBD on the land. AB is 24 long, BC is 15 and CD is 18. The width AP has a question mark."),
            (half_ball_text({"radius": "5", "at": "3", "marks": "names", "move": "off"}),
             "Two solids stand on one table, equally high. On the left is half a ball, its flat side down. On the right is a cylinder, as wide as the half ball, and a cone is cut out of it. "
             "The cone's tip is in the middle of the floor, and at the top it is as wide as the cylinder. A flat cut goes through both at the same height, and under each solid you see its "
             "slice from above: a disc on the left and a ring on the right. The radius is marked r, and the height of the cut x. In the half ball, x, the radius of the disc and a radius r "
             "make a right triangle. In the cylinder the cone is x wide at the cut, from its middle to its edge, and the cylinder is r wide."),
            (unrolled_text({"solid": "tin", "radius": "3.7", "high": "10.8", "open": "yes", "marks": "numbers", "move": "off"}),
             "A tin with a radius of 3.7 and a height of 10.8, laid out flat. Its side is a rectangle. It is as long as the way round the tin, 2 × π × 3.7, and as high as the tin. "
             "Above it lies the lid and below it the floor, two equal circles."),
            (tiles_text({"times": "3", "move": "off"}),
             "A large triangle made of small ones, all congruent, in 3 rows. Each side of the large one is 3 sides of a small one long. 6 of them stand the same "
             "way as the large one, and 3 are turned half round. Together they are 9."),
            (three_text({"left": "9", "right": "16", "with": "circle", "marks": "numbers"}),
             "A right triangle ABC lies on its hypotenuse AB, with the right angle at C, at the top. The height from C meets AB at H, at a right angle. AH is 9 "
             "long, and HB is 16. A half circle over AB goes through C. The middle of AB is its centre."),
            (tangent_text({"radius": "5", "distance": "13", "with": "one", "marks": "numbers"}),
             "A circle with the centre O, and a point P outside it. A line from P touches the circle at T. OT and OP are drawn, with a right angle at T. OT is 5 "
             "long, and OP is 13."),
            (rim_text({"centre": "84", "at": "0", "with": "inside", "marks": "names", "move": "off"}),
             "A circle with the centre O. On it are the points A at the bottom left and B at the bottom right, and C on the far side. C is at the top. "
             "C is joined to A and to B. P lies in the middle of AC, inside the circle, and is joined to B. The angle at P between PA and PB is marked, and "
             "so is the one at C."),
            (pole_text({"angle": "30", "marks": "names", "move": "off"}),
             "A circle for the Earth, with its centre O. The sun's rays come from the right, all parallel. S is on the edge, straight to the right of O: a ray that "
             "falls on S points at O. A is farther up on the edge. A pole stands upright there, and a dashed line carries it on down to O. One ray passes the "
             "pole's top and reaches the ground beyond it. The angle at the pole's top, between the pole and that ray, is marked a, and so is the angle at O, "
             "between OS and OA."),
            (slices_text({"count": "12", "step": "1", "move": "off"}),
             "The 12 slices of a circle lie side by side, the light ones with the point up and the dark ones with the point down. A slice's side is the radius r. "
             "Each long edge is made of half of the circle's edge, in 6 curved pieces."),
            (polygon_text({"sides": "12", "with": "both", "marks": "numbers", "move": "off"}),
             "A circle of radius 1, and inside it a polygon with 12 equal sides, its corners on the circle. Outside it is another one with 12 equal sides, and each "
             "side touches the circle. Half of the way round the inner one is 3.1058, and round the outer one 3.2154."),
            (top_text({"kind": "triangle", "base": "9", "height": "5", "top": "-3", "copy": "off", "marks": "numbers", "move": "on"}),
             "A triangle on a base of 9. Its top corner lies on a line parallel to the base, 5 above it. The corner is 3 to the left of the base's left end. "
             "The height stands outside the figure, on the base's line carried on. You can move the top along its line."),
            (tells(tri), "at A 62°, at B 71°, at C 47°. You can move C."),
            (tells(cut), "at A marked a, at B marked b. The sides AC and BC carry the same stroke: they are equal. "
                         "A line from C to the point M on AB cuts the angle at C into two equal halves, each with the same small arc and stroke."),
            (tells(out_), "is marked exterior, 133°.")]
        hit = all(a.endswith(b) for a, b in told)
        print(f"{'ok  ' if hit else 'FAIL'} a grid's words" + ("" if hit else f": {[a for a, b in told if not a.endswith(b)]}"))
        ok &= hit
        hit = not re.search(r"\d", tells(named_) + tells(named_.replace("parallel", "outside")))
        print(f"{'ok  ' if hit else 'FAIL'} a names-only triangle's words give no number")
        ok &= hit
        named, ends = words(town.replace("labels: pairs", "labels: names")), words(hide.replace("xhi: 6", "xhi: 4"))
        hit = "(" not in named and "Point B is marked. Grid lines from the origin: 4 to the left and 1 up." in named and "origin: 4 up." in named and "(4, 22)" not in ends and "(3, 18)" in ends and "meet" not in ends
        print(f"{'ok  ' if hit else 'FAIL'} a grid's words give away no pair and no meeting place left to find, also where a "
              f"line ends at it" + ("" if hit else f": {named} / {ends}"))
        ok &= hit
    red = 0
    for name, text, why in plants:
        got = problems(text, widgets, stars, other_ids=("W01",) if "keys block" in name else (), keys_ids=("S01",),
                       digits=None if "no FIX display" in name else 4)
        hit = [p for p in got if why in p]
        print(f"{'ok  ' if hit else 'FAIL'} {name}" + (f"\n       -> {hit[0]}" if hit else f": {got[:2]}"))
        red += bool(hit)
    print(f"{red}/{len(plants)} widget controls red as planted")
    good_all = red == len(plants)
    if ctl:
        ok &= walk_selftest(widgets)
    return ok and good_all


def walk_selftest(widgets):
    """The controls' walk (A222): the reach is what WIDGETS says, its ends and boundaries are in it, and each fault
    planted in a state function or a reach is refused (abacus #22253)."""
    c = {n: widgets[n]["controls"] for n in STATES}
    P = {"protractor": {"angle": "50"}, "angle-arms": {"angle": "40"}, "crossing": {"b": "70"},
         "right-triangle": {"hyp": "5", "angle": "70", "unit": "m", "from": "a"},
         "polar-point": {"x": "3", "y": "4", "twin": "atan", "drag": "on"}, "dice-grid": {"event": "double-six"},
         "grid": {"points": "P 3 2", "drag": "on"}, "triangle": {"a": "62", "b": "71", "move": "on"}, "four-triangles": {"a": "5", "b": "12", "move": "on"},
         "cut-slide": {"base": "4", "height": "6", "lean": "9", "strips": "3", "move": "on"}, "slide-top": {"kind": "triangle", "base": "9", "height": "5", "copy": "off", "move": "on"},
         "circle-angle": {"centre": "100", "with": "centre", "move": "on"}, "polygon-circle": {"with": "both", "move": "on"}, "slices": {"move": "on"}, "pole-shadow": {"move": "on"}, "enlarge": {"wide": "2", "high": "3", "move": "on"}, "tiles": {"move": "on"},
         "grown-square": {"move": "on"}, "two-lines": {"left": "61", "move": "on"}, "middle-line": {"points": "A 0 0, B 8 0, C 2 6", "move": "on"}, "circle-parts": {"move": "on"}, "middles": {"points": "A 0 0, B 8 2, C 6 8, D 2 6", "move": "on"}, "shore": {"a": "3", "across": "12", "b": "6", "move": "on"},
         "slide": {"points": "A 1 1, B 1 5, C 3 4", "move": "on"}, "fold": {"points": "A 1 1, B 1 5, C 3 4", "line": "upright", "move": "on"}, "turn": {"points": "A 1 1, B 1 5, C 3 4", "x": "0", "y": "0", "move": "on"},
         "layers": {"long": "4", "wide": "3", "high": "5", "move": "on"}, "unrolled": {"solid": "tin", "radius": "3.7", "high": "10.8", "move": "on"}, "three-pyramids": {"move": "on"},
         "half-ball": {"radius": "5", "marks": "numbers", "move": "on"}, "cubes": {"move": "on"},
         "parallel-cut": {"ab": "10", "ac": "15", "with": "nothing", "marks": "numbers", "move": "on"}}
    ok = True
    sizes = {n: len(reach(c[n], P[n], NEVER.get(n))) for n in STATES}
    want = {"protractor": 360, "angle-arms": 358, "crossing": 179, "right-triangle": 122, "polar-point": 168, "dice-grid": 13,
            "grid": 169, "triangle": 2136, "four-triangles": 4, "cut-slide": 3, "slide-top": 16, "circle-angle": 241, "polygon-circle": 5, "slices": 8, "pole-shadow": 31, "enlarge": 14, "tiles": 5, "parallel-cut": 9, "circle-parts": 5, "middle-line": 242, "two-lines": 161, "grown-square": 3, "middles": 118, "shore": 26, "slide": 195, "fold": 7, "turn": 4, "layers": 6, "unrolled": 2, "three-pyramids": 2, "half-ball": 6, "cubes": 4}
    hit = sizes == want
    print(f"{'ok  ' if hit else 'FAIL'} the reach: {sizes}" + ("" if hit else f", not {want}"))
    ok &= hit
    pr = reach(c["polar-point"], P["polar-point"], NEVER["polar-point"])
    ends = ({"180", "1"} <= {s["angle"] for s in reach(c["protractor"], P["protractor"])}
            and "0" not in {s["angle"] for s in reach(c["protractor"], P["protractor"])}
            and all(any(s["x"] == x and s["y"] == y for s in pr) for x, y in (("-4", "0"), ("0", "2"), ("-6", "-6"), ("6", "6")))
            and not any(s["x"] == "0" and s["y"] == "0" for s in pr))
    print(f"{'ok  ' if ends else 'FAIL'} the ends: the protractor reaches 1 and 180 and not 0; the point reaches (−4, 0) "
          f"and (0, 2) (TR4M3, CP7C), both corners, and never O")
    ok &= ends
    clean = [p for n in STATES for p in walk(n, P[n], c[n])]
    hit = not clean
    print(f"{'ok  ' if hit else 'FAIL'} every state of the thirty-two walks clean" + ("" if hit else f": {clean[:3]}"))
    ok &= hit
    at180 = protractor_state({"angle": "180", "flip": "off"})[0]
    hit = at180 == {"angle": "180°", "other": "0°", "kind": "straight"}
    print(f"{'ok  ' if hit else 'FAIL'} the protractor at 180: {at180}")
    ok &= hit

    def mut(fn, when, change, part=0):
        def g(st):
            out = [dict(x) for x in fn(st)]
            if when(st):
                out[part].update(change(st))
            return tuple(out)
        return g
    A = lambda st: int(st["angle"])
    walks = [
        ("a protractor reading that is not exact", "protractor", None,
         mut(protractor_state, lambda st: A(st) == 50, lambda st: {"angle": "50.5°"}), None, "'50.5°' is not exact"),
        ("89 named right", "protractor", None, mut(protractor_state, lambda st: A(st) == 89, lambda st: {"kind": "right"}),
         None, "at 89 the kind is 'right'"),
        ("90 named acute", "protractor", None, mut(protractor_state, lambda st: A(st) == 90, lambda st: {"kind": "acute"}),
         None, "at 90 the kind is 'acute'"),
        ("91 named right", "protractor", None, mut(protractor_state, lambda st: A(st) == 91, lambda st: {"kind": "right"}),
         None, "at 91 the kind is 'right'"),
        ("179 named straight", "protractor", None,
         mut(protractor_state, lambda st: A(st) == 179, lambda st: {"kind": "straight"}), None, "at 179 the kind is 'straight'"),
        ("180 named obtuse", "protractor", None,
         mut(protractor_state, lambda st: A(st) == 180, lambda st: {"kind": "obtuse"}), None, "at 180 the kind is 'obtuse'"),
        ("the other scale blank at 180", "protractor", None,
         mut(protractor_state, lambda st: A(st) == 180, lambda st: {"other": ""}), None, "at 180 the other scale reads ''"),
        ("the corner square at 89", "protractor", None,
         mut(protractor_state, lambda st: A(st) == 89, lambda st: {"square": True}, 1), None, "at 89 the corner square is drawn"),
        ("a protractor drag that reaches 0", "protractor", {**c["protractor"], "angle": ("number", ["0", "180"])}, None,
         None, "the drag reaches 0"),
        ("an arm made longer that turns the angle", "angle-arms", None,
         mut(arms_state, lambda st: st["arm"] == "second", lambda st: {"angle": A(st) + 1}, 1), None, "the drawn angle is"),
        ("a crossing that turns to 0", "crossing", {"b": ("number", ["0", "179"])}, None, None, "the turn reaches b = 0"),
        ("a crossing whose d is a", "crossing", None,
         mut(crossing_state, lambda st: st["b"] == "30", lambda st: {"d": "150°"}), None, "at b = 30"),
        ("B given a number", "right-triangle", None,
         mut(triangle_state, lambda st: st["from"] == "b", lambda st: {"B": f"B {90 - A(st)}°"}, 1), None, "B carries a number"),
        ("opposite and adjacent that do not swap", "right-triangle", None,
         mut(triangle_state, lambda st: st["from"] == "b", lambda st: {"upright": "opposite", "ground": "adjacent"}, 1),
         None, "from b: the upright side is named 'opposite'"),
        ("a drag that stops on O", "polar-point", None, None, lambda st: False, "a state at O"),
        ("a twin on the y axis", "polar-point", None,
         mut(polar_state, lambda st: st["x"] == "0", lambda st: {"twin": True}, 1), None, "the twin is drawn"),
        ("a point with a hyphen for its minus", "polar-point", None,
         mut(polar_state, lambda st: st["x"] == "-2", lambda st: {"point": f"(-2, {signed(int(st['y']))})"}), None,
         "not a hyphen"),
        ("a grid's point read up first, then across", "grid", None,
         mut(grid_state, lambda st: True, lambda st: {"point": point_text(int(st["y"]), int(st["x"]))}), None, "across first, then up"),
        ("a grid's point drawn on the wrong side", "grid", None,
         mut(grid_state, lambda st: int(st["x"]) < 0, lambda st: {"across": -int(st["x"])}, 1), None, "the point is drawn at"),
        ("a grid's point with a hyphen for its minus", "grid", None,
         mut(grid_state, lambda st: st["x"] == "-2", lambda st: {"point": f"(-2, {signed(int(st['y']))})"}), None, "is not exact"),
        ("the top left triangle slid first, onto the next one", "four-triangles", None,
         mut(four_state, lambda st: st["slid"] == "1", lambda st: {"triangles": [four_places(5, 12, 0)[0], four_places(5, 12, 0)[1], four_places(5, 12, 3)[2], four_places(5, 12, 0)[3]]}, 1),
         None, "two triangles lie on each other"),
        ("a triangle pushed out of the square", "four-triangles", None,
         mut(four_state, lambda st: st["slid"] == "3", lambda st: {"triangles": four_places(5, 12, 0)[:3] + [[(x, y - 12) for x, y in four_places(5, 12, 0)[3]]]}, 1),
         None, "lies outside the square"),
        ("less left free after a slide", "four-triangles", None, mut(four_state, lambda st: st["slid"] == "2", lambda st: {"left": "144"}), None, "is left free"),
        ("a triangle cut off and slid one step too far", "cut-slide", None,
         mut(cut_state, lambda st: st["step"] == "1", lambda st: {"pieces": [[(x + 1, y) for x, y in p] if k == 0 else p for k, p in enumerate(cut_pieces(4, 6, 9, 3, 0))]}, 1), None, "lie on each other"),
        ("strips that still lie like stairs at the end", "cut-slide", None,
         mut(cut_state, lambda st: st["step"] == "2", lambda st: {"pieces": cut_pieces(4, 6, 9, 3, 1)}, 1), None, "don't make a rectangle"),
        ("an area that grows as the pieces move", "cut-slide", None, mut(cut_state, lambda st: st["step"] == "2", lambda st: {"area": "33"}), None, "it reads 33"),
        ("an area that shrinks as the top moves out", "slide-top", None, mut(top_state, lambda st: st["top"] == "-4", lambda st: {"area": "20"}), None, "the corners hold 22.5"),
        ("a top that sinks as it moves", "slide-top", None,
         mut(top_state, lambda st: st["top"] == "10", lambda st: {"corners": top_corners("triangle", 9, 4, 10)}, 1), None, "the base or the height has changed"),
        ("a height that falls outside, said to stand inside", "slide-top", None,
         mut(top_state, lambda st: st["top"] == "10", lambda st: {"outside": False}, 1), None, "on the wrong side"),
        ("an angle at the edge that grows as C moves", "circle-angle", None, mut(rim_state, lambda st: st["at"] == "60", lambda st: {"edge": "51°"}), None, "the points make 50.0000"),
        ("a point that leaves the circle's far side", "circle-angle", None, mut(rim_state, lambda st: st["at"] == "120", lambda st: {"C": 140}, 1), None, "off the far side"),
        ("a circle whose C reaches A", "circle-angle", None, None, lambda st: False, "off the far side"),
        ("a pole that doesn't stand upright on the angle it shows", "pole-shadow", None, mut(pole_state, lambda st: st["angle"] == "20", lambda st: {"A": 25}, 1), None, "the points make 25.0000"),
        ("rays that aren't parallel to the one at S", "pole-shadow", None, mut(pole_state, lambda st: st["angle"] == "35", lambda st: {"ray": 190}, 1), None, "the angle at the pole's top"),
        ("a pole so long that its ray misses the ground", "pole-shadow", None, mut(pole_state, lambda st: st["angle"] == "40", lambda st: {"pole": 1.6}, 1), None, "misses the ground"),
        ("a rectangle that adds where it says times", "enlarge", None, mut(enlarge_state, lambda st: st["by"] == "times" and st["amount"] == "2", lambda st: {"large": (Fraction(4), Fraction(5))}, 1), None, "makes 2 by 3 into 4 by 5"),
        ("a line DE that turns as D moves", "parallel-cut", None, mut(parallel_state, lambda st: st["ad"] == "7", lambda st: {"E": Fraction(6, 10)}, 1), None, "isn't parallel"),
        ("a part of AC read off AB", "parallel-cut", None, mut(parallel_state, lambda st: st["ad"] == "4", lambda st: {"ec": "8"}), None, "EC reads '8'"),
        ("a D that reaches B", "parallel-cut", None, None, lambda st: False, "DB reads"),
        ("pieces that were stretched to fit", "grown-square", None, mut(grown_state, lambda st: st["laid"] == "rectangle" and st["gap"] == "true", lambda st: {"pieces": [[(0, 0), (8, 0), (8, Fraction(40, 13))]] + grown_pieces(st)[1:]}, 1), None, "has other sides than the ones cut"),
        ("two pieces that changed places in the list", "grown-square", None, mut(grown_state, lambda st: st["laid"] == "rectangle" and st["gap"] == "true", lambda st: {"pieces": [grown_pieces(st)[i] for i in (0, 2, 1, 3)]}, 1), None, "has other sides than the ones cut"),
        ("a piece turned over", "grown-square", None, mut(grown_state, lambda st: st["laid"] == "square", lambda st: {"pieces": [[(8 - x, y) for x, y in p] for p in grown_pieces(st)]}, 1), None, "has other sides than the ones cut"),
        ("a larger gap without its note", "grown-square", None, mut(grown_state, lambda st: st["gap"] == "larger", lambda st: {"note": False}, 1), None, "must say that it isn't to scale"),
        ("parallel lines that still meet", "two-lines", None, mut(two_lines_state, lambda st: st["right"] == "61", lambda st: {"meet": "0°"}), None, "wrong whether the lines meet"),
        ("the neighbour left out", "two-lines", None, mut(two_lines_state, lambda st: st["right"] == "100", lambda st: {"meet": "19°"}), None, "angle at C is 39.0000°"),
        ("the smaller angle at C", "two-lines", None, mut(two_lines_state, lambda st: st["right"] == "170", lambda st: {"meet": "71°"}), None, "angle at C is 109.0000°"),
        ("a meeting place beside the line", "two-lines", None, mut(two_lines_state, lambda st: st["right"] == "64", lambda st: {"at": (5.0, 9.5)}, 1), None, "isn't on both lines"),
        ("a middle line through the middle, but slanting", "middle-line", None, mut(middle_line_state, lambda st: st["lines"] == "yes" and st["x"] == "4" and st["y"] == "2", lambda st: {"lines": [("A", "B", (4, 0), (1, 8))] + middle_lines(grid_points(st["points"]))[1:]}, 1), None, "isn't equally far from both"),
        ("a distance to the wrong house", "middle-line", None, mut(middle_line_state, lambda st: st["x"] == "0" and st["y"] == "0", lambda st: {"pb": "0.00"}), None, "the way to B reads 0.00"),
        ("six points evenly spaced", "circle-parts", None, mut(parts_state, lambda st: st["points"] == "6", lambda st: {"inside": circle_parts(6)[1][:13]}, 1), None, "so there are 15"),
        ("a doubling at six points", "circle-parts", None, mut(parts_state, lambda st: st["points"] == "6", lambda st: {"parts": "32"}), None, "reads 32 parts"),
        ("a middle that lies on a corner", "middles", None, mut(middles_state, lambda st: st["x"] == "3" and st["y"] == "4", lambda st: {"inner": [(0, 0)] + middles_of(middles_corners(st))[1:]}, 1), None, "make no parallelogram"),
        ("a way shorter than the straight one", "shore", None, mut(shore_state, lambda st: st["at"] == "4", lambda st: {"parts": (5.0, 9.0)}, 1), None, "no way is shorter than 15.0000"),
        ("B folded over to the wrong height", "shore", None, mut(shore_state, lambda st: st["folded"] == "yes" and st["at"] == "2", lambda st: {"folded": (12, -3)}, 1), None, "isn't as far from the shore"),
        ("a corner left behind by the slide", "slide", None, mut(image_state("slide"), lambda st: st["across"] == "2" and st["up"] == "1", lambda st: {"image": [(1, 1)] + image_of("slide", st)[1:]}, 1), None, "has another length"),
        ("a slide off the grid", "slide", None, None, lambda st: False, "the image leaves the grid"),
        ("a slide where a fold belongs", "fold", None, mut(image_state("fold"), lambda st: st["at"] == "0", lambda st: {"image": [(-2, 1), (-2, 5), (0, 4)]}, 1), None, "runs round the wrong way"),
        ("a turn to the right", "turn", None, mut(image_state("turn"), lambda st: st["quarters"] == "1", lambda st: {"image": [(1, -1), (5, -1), (4, -3)]}, 1), None, "quarters to the left don't bring"),
        ("a layer with a cube missing", "layers", None, mut(layers_state, lambda st: st["up"] == "2", lambda st: {"cubes": [(x, y, z) for z in range(2) for y in range(3) for x in range(4)][:-1]}, 1), None, "drawn with 23 cubes"),
        ("a label as long as the tin is wide", "unrolled", None, mut(unrolled_state, lambda st: st["open"] == "yes", lambda st: {"pieces": [("disc", 3.7), ("disc", 3.7), ("side", 7.4, 10.8)]}, 1), None, "laid out flat has the area"),
        ("a pyramid whose base stands on the tip", "three-pyramids", None, mut(thirds_state, lambda st: st["apart"] == "yes", lambda st: {"bases": {**THIRDS, "top": [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]}}, 1), None, "aren't a third of the cube each"),
        ("a disc as wide as the cut is low", "half-ball", None, mut(half_ball_state, lambda st: st["at"] == "2", lambda st: {"disc": 3.0}, 1), None, "the disc is 9.0000 times π"),
        ("a cut that rises above the ball", "half-ball", None, None, lambda st: False, "the disc is 0.0000 times π and the ring -"),
        ("a cube four times as long with sixteen small ones", "cubes", None, mut(cubes_state, lambda st: st["times"] == "4", lambda st: {"count": "16"}), None, "reads 16 cubes"),
        ("a row of small triangles left out", "tiles", None, mut(tiles_state, lambda st: st["times"] == "4", lambda st: {"rows": [1, 3, 5]}, 1), None, "drawn with 3 rows"),
        ("sixteen small triangles read as eight", "tiles", None, mut(tiles_state, lambda st: st["times"] == "4", lambda st: {"count": "8"}), None, "reads 8 triangles"),
        ("slices laid out with a long edge from the whole circle", "slices", None, mut(slices_state, lambda st: st["count"] == "24" and st["step"] == "1", lambda st: {"long": 24}, 1), None, "holds 24 pieces"),
        ("more slices with the point up than down", "slices", None, mut(slices_state, lambda st: st["count"] == "6", lambda st: {"up": 4}, 1), None, "drawn as 4 and 3"),
        ("polygons whose ways round are swapped", "polygon-circle", None,
         mut(polygon_state, lambda st: st["sides"] == "48", lambda st: {"inside": "3.1461", "outside": "3.1394"}), None, "3.1394 and 3.1461"),
        ("a polygon with too few corners", "polygon-circle", None, mut(polygon_state, lambda st: st["sides"] == "24", lambda st: {"corners": 12}, 1), None, "has 12 corners"),
        ("a triangle whose angles add to 181", "triangle", None,
         mut(corner_state, lambda st: st["a"] == "50", lambda st: {"c": deg(131 - int(st["b"]))}), None, "the rest of 180"),
        ("a triangle that closes to nothing at C", "triangle", None, None, lambda st: False, "the controls leave it at least 30"),
        ("strokes on two sides that are not equal", "triangle", None,
         mut(corner_state, lambda st: st["a"] == "50" and st["b"] == "51", lambda st: {"strokes": ["AC", "BC"]}, 1), None, "the strokes stand on"),
        ("an equilateral triangle with two strokes", "triangle", None,
         mut(corner_state, lambda st: st["a"] == st["b"] == "60", lambda st: {"strokes": ["AC", "BC"]}, 1), None, "the strokes stand on"),
        ("a sum of 8 counted one short", "dice-grid", None,
         mut(dice_state, lambda st: st["event"] == "sum-8", lambda st: {"count": "4 of 36"}), None,
         "sum-8 reads '4 of 36': it is 5 of 36"),
    ]
    red = 0
    for desc, n, ctrl, fn, never, why in walks:
        got = walk(n, P[n], ctrl or c[n], fn, never)
        hit = [p for p in got if why in p]
        print(f"{'ok  ' if hit else 'FAIL'} {desc}" + (f"\n       -> {hit[0]}" if hit else f": {got[:2]}"))
        red += bool(hit)
    print(f"{red}/{len(walks)} control walks red as planted")
    return states_selftest() and ok and red == len(walks)


if __name__ == "__main__":
    if "--texts" in sys.argv:
        import json
        sys.stdout.reconfigure(encoding="utf-8")
        print(json.dumps(export_texts(), ensure_ascii=False, indent=1))
        sys.exit(0)
    if "--states" in sys.argv:
        import json
        sys.stdout.reconfigure(encoding="utf-8")
        print(states_json(export_states()))
        sys.exit(0)
    sys.exit(0 if "--selftest" in sys.argv and selftest() else 1 if "--selftest" in sys.argv else 0)
