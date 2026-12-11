#!/usr/bin/env python3
"""equations.py [--check] [--selftest]: every numbered equation in the lessons, as data/equations.json (T305,
Michael's A224; docs/proposals/equations.md §3.4).

One row per numbered ```math fence, in lesson order within each lesson:

    {"id": "derivative-from-average", "lesson": "der-01", "folder": "der-01-the-derivative",
     "courses": ["algebra-to-calculus"], "number": 2, "label": "der-01.2", "name": "...",
     "tex": "...", "plain": ["..."]}

number is the equation's place among its lesson's numbered ones, shown as (2) in its own lesson and as label,
(der-01.2), anywhere else. plain is each row read back as check.py reads it (maths_text). primer's page draws the
numbers, links and listings from this file, and its gate checks the page against it both ways.

With no argument it writes the file. --check fails if the file is not what the lessons give (make check runs it);
--selftest plants a stale file and a renumbering and requires --check to refuse each."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "data", "equations.json")


def courses_of(root=ROOT):
    """{lesson id: [course ids]} from courses/*.course, in the order the files list them."""
    out = {}
    for path in sorted(os.listdir(os.path.join(root, "courses"))):
        cid = None
        for line in open(os.path.join(root, "courses", path), encoding="utf-8"):
            p = [x.strip() for x in line.split("|")]
            if p[0] == "course":
                cid = p[1]
            elif p[0] == "lesson" and cid:
                out.setdefault(p[1], []).append(cid)
    return out


def rows(root=ROOT):
    """The export's rows, lesson folder by folder."""
    cs = courses_of(root)
    out = []
    for folder in sorted(os.listdir(os.path.join(root, "lessons"))):
        path = os.path.join(root, "lessons", folder, "lesson.md")
        if not os.path.exists(path):
            continue
        meta, body = check.front_matter(open(path, encoding="utf-8").read())
        lid = meta.get("id", folder)
        for eid, n, name, tex in check.lesson_equations(body):
            out.append({"id": eid, "lesson": lid, "folder": folder, "courses": cs.get(lid, []), "number": n,
                        "label": f"{lid}.{n}", "name": name, "tex": tex, "plain": check.fence_reading(tex)})
    return out


def text(rs):
    return json.dumps(rs, ensure_ascii=False, indent=1) + "\n"


def stale(want, have):
    """Why the file is not what the lessons give, or None."""
    if have is None:
        return "data/equations.json is missing: run tools/equations.py"
    if have == want:
        return None
    w, h = json.loads(want), json.loads(have)
    wi, hi = {r["id"]: r for r in w}, {r["id"]: r for r in h}
    for eid in wi:
        if eid not in hi:
            return f"data/equations.json lacks {eid} ({wi[eid]['label']}): run tools/equations.py"
        if wi[eid] != hi[eid]:
            k = next(k for k in wi[eid] if wi[eid][k] != hi[eid].get(k))
            return f"data/equations.json's {eid} has {k} {hi[eid].get(k)!r}, the lessons give {wi[eid][k]!r}: run tools/equations.py"
    for eid in hi:
        if eid not in wi:
            return f"data/equations.json has {eid}, which no lesson numbers now: run tools/equations.py"
    return "data/equations.json's order or layout is not what tools/equations.py writes: run it"


def selftest():
    want = text(rows())
    ok = stale(want, want) is None
    print(f"{'ok  ' if ok else 'FAIL'} the lessons' own export is current")
    fake = [{"id": "planted-one", "lesson": "x-01", "folder": "x-01", "courses": [], "number": 1, "label": "x-01.1",
             "name": "a", "tex": "1 = 1", "plain": ["1 = 1"]},
            {"id": "planted-two", "lesson": "x-01", "folder": "x-01", "courses": [], "number": 2, "label": "x-01.2",
             "name": "b", "tex": "2 = 2", "plain": ["2 = 2"]}]
    renum = [dict(fake[0], number=2, label="x-01.2"), dict(fake[1], number=1, label="x-01.1")]
    plants = [("a missing file", text(fake), None, "is missing"),
              ("an equation the file lacks", text(fake), text(fake[:1]), "lacks planted-two"),
              ("an equation no lesson numbers now", text(fake[:1]), text(fake), "which no lesson numbers now"),
              ("two equations renumbered", text(fake), text(renum), "has number 2, the lessons give 1"),
              ("a name changed in the lesson", text(fake), text([dict(fake[0], name="z"), fake[1]]), "has name 'z'")]
    red = 0
    for name, w, h, why in plants:
        got = stale(w, h) or ""
        hit = why in got
        print(f"{'ok  ' if hit else 'FAIL'} {name}" + (f"\n       -> {got}" if hit else f": {got!r}"))
        red += hit
    print(f"{red}/{len(plants)} equations controls red as planted")
    return ok and red == len(plants)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    want = text(rows())
    if "--check" in sys.argv:
        have = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else None
        why = stale(want, have)
        n = len(json.loads(want))
        print(f"equations: {n} numbered" + (f"; {why}" if why else ", data/equations.json current"))
        return 1 if why else 0
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(want)
    print(f"equations: {len(json.loads(want))} numbered, written to data/equations.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
