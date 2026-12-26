#!/usr/bin/env python3
"""accepted.py [--rev REV] [--list] [--selftest]: which accepted lessons may be published from REV (default HEAD; "." is
the working tree).

Reads lessons/ACCEPTED at REV. A lesson is publishable when its lesson.md, vectors.txt and
fmt-vectors.txt at REV equal those at the last commit its line names (the accepted commit, or the
last change abacus has seen), the front matter's status, requires and tools lines aside (tools: by
abacus #6101: site metadata that graph.py checks). --ids says
whether every question of an accepted version is still there, or named by a was: line, or retired. --selftest plants changes in a copy of a lesson. --list prints the publishable ids,
one a line, for the site's build; otherwise each lesson is reported. Exit 1 if any listed lesson is
held back or unknown, 0 if all are publishable."""
import argparse
import re
import subprocess
import sys

FILES = ("lesson.md", "vectors.txt", "fmt-vectors.txt")


def git(*args, ok=(0,)):
    r = subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8")
    if r.returncode not in ok:
        raise SystemExit(f"accepted: git {' '.join(args)}: {r.stderr.strip()}")
    return r


_batch = None


def show(rev, path):
    """The file at rev (the working tree for "."), or None if it is not there. Every read at a rev goes through one
    `git cat-file --batch` (primer #13012): a git show each was about 430 processes a run, and on a box where a
    process start costs 0.1-0.6 s the list took 46-109 s."""
    global _batch
    if rev == ".":
        try:
            return open(path, encoding="utf-8").read()  # as git stores it: LF
        except FileNotFoundError:
            return None
    if _batch is None:
        _batch = subprocess.Popen(["git", "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    _batch.stdin.write(f"{rev}:{path}\n".encode("utf-8"))
    _batch.stdin.flush()
    head = _batch.stdout.readline().split()
    if not head:
        raise SystemExit(f"accepted: git cat-file --batch ended at {rev}:{path}")
    if head[-1] in (b"missing", b"ambiguous"):  # "<rev>:<path> missing": git show's 128
        return None
    if len(head) != 3:
        raise SystemExit(f"accepted: git cat-file --batch said {b' '.join(head)!r} for {rev}:{path}")
    data = _batch.stdout.read(int(head[2]) + 1)[:-1]
    if head[1] != b"blob":
        return None
    # As git show read with text=True gave it: universal newlines.
    return data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")


BOOKKEEPING = ("status:", "requires:", "tools:")


def sans_status(text):
    """The text with the front matter's status, requires and tools lines removed: the lesson's
    bookkeeping, which may change without abacus (its accuracy read covers the prose, keys and values).
    Only those lines, and only in the front matter: any other change still holds the lesson."""
    if text is None:
        return None
    m = re.match(r"^---\n(.*?\n)---\n", text, re.S)
    if not m:
        return text
    head = "".join(l for l in m.group(1).splitlines(True) if not l.startswith(BOOKKEEPING))
    return "---\n" + head + "---\n" + text[m.end():]


def lesson_dirs(rev):
    """id -> lessons/<dir> or placement/<dir> at rev, read from each one's front matter. A placement
    check is accepted and held like a lesson (abacus #5355)."""
    out = {}
    paths = []
    for top in ("lessons/", "placement/"):
        found = git("ls-files", top).stdout.split() if rev == "." else \
            git("ls-tree", "--name-only", rev, top).stdout.split()
        if rev == ".":
            found = sorted({"/".join(p.split("/")[:2]) for p in found if p.count("/") >= 2})
        paths += found
    for path in paths:
        text = show(rev, f"{path}/lesson.md")
        m = text and re.search(r"^id:\s*(\S+)", text, re.M)
        if m:
            out[m.group(1)] = path
    return out


def read_list(rev):
    text = show(rev, "lessons/ACCEPTED")
    if text is None:
        raise SystemExit(f"accepted: no lessons/ACCEPTED at {rev}")
    rows = []
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) != 4 or not re.fullmatch(r"#\d+", parts[1]) or not re.fullmatch(r"[0-9a-f]{7,40}", parts[2]):
            raise SystemExit(f"accepted: lessons/ACCEPTED:{n}: expected 'id | #msg | commit | [#msg @ commit, ...]'")
        seen = re.findall(r"(#\d+)\s*@\s*([0-9a-f]{7,40})", parts[3])
        if parts[3] and len(seen) != len([s for s in parts[3].split(",") if s.strip()]):
            raise SystemExit(f"accepted: lessons/ACCEPTED:{n}: later changes must read '#msg @ commit'")
        rows.append((parts[0], parts[1], parts[2], seen))
    return rows


ITEM = re.compile(r"^[ \t]*```item[ \t]+(\S+)[ \t]*\n(.*?)^[ \t]*```[ \t]*$", re.M | re.S)
RETIRED = "lessons/RETIRED_ITEMS"


def item_ids(text):
    """id -> the IDs its was: line names, for each item of a lesson."""
    out = {}
    for m in ITEM.finditer(text or ""):
        was = re.search(r"^[ \t]*was:(.*)$", m.group(2), re.M)
        out[m.group(1)] = tuple(was.group(1).split()) if was else ()
    return out


def ids_problems(now, then, retired):
    """now: lesson -> item_ids today; then: lesson -> the IDs of all its accepted versions; retired: ID -> reason.
    The page counts a lesson as done when every question it asks has been answered under its ID, so an ID that goes away
    without a word opens the lesson again for a learner who had finished it (primer #32890, abacus #32894)."""
    bad, asked, heir = [], {i for ids in now.values() for i in ids}, {}
    for lid, ids in sorted(now.items()):
        for i, was in ((i, w) for i, olds in ids.items() for w in olds):
            if was in asked:
                bad.append(f"{lid}: {i} was {was}, but {was} is still asked")
            elif was not in then.get(lid, ()):
                bad.append(f"{lid}: {i} was {was}, which no accepted version of the lesson asks")
            elif was in heir:
                bad.append(f"{lid}: {i} and {heir[was]} both say was: {was}")
            heir.setdefault(was, i)
    for lid, old in sorted(then.items()):
        for i in sorted(old - set(now.get(lid, {}))):
            if i in asked:
                bad.append(f"{lid}: {i} is another lesson's question now")
            elif i not in heir and i not in retired:
                bad.append(f"{lid}: {i} was asked in an accepted version and is gone: no was: line names {i}, and "
                           f"{RETIRED} doesn't name it")
    for i in sorted(retired):
        if i in asked or i in heir:
            bad.append(f"{RETIRED}: {i} is retired, but it is asked or named by a was: line")
    return bad


def read_retired(text):
    out = {}
    for n, line in enumerate((text or "").splitlines(), 1):
        if line.strip() and not line.startswith("#"):
            i, sep, why = (p.strip() for p in line.partition("|"))
            if not sep or not i or not why:
                raise SystemExit(f"accepted: {RETIRED}:{n}: expected 'ID | reason'")
            out[i] = why
    return out


def check_ids(rev):
    """Lessons only: a placement check keeps a unit, not its answers."""
    dirs = {lid: d for lid, d in lesson_dirs(rev).items() if d.startswith("lessons/")}
    now = {lid: item_ids(show(rev, f"{d}/lesson.md")) for lid, d in dirs.items()}
    then, versions = {}, 0
    for lid, _, commit, seen in read_list(rev):
        if lid.startswith("place-"):
            continue
        for c in [commit] + [s[1] for s in seen]:
            text = lid in dirs and show(c, f"{dirs[lid]}/lesson.md")
            if not text:
                raise SystemExit(f"accepted: {lid} at {c}, named in lessons/ACCEPTED, can't be read here")
            then.setdefault(lid, set()).update(item_ids(text))
            versions += 1
    bad = ids_problems(now, then, read_retired(show(rev, RETIRED)))
    for b in bad:
        print(f"IDS  {b}")
    print(f"question IDs: {sum(map(len, now.values()))} asked, {versions} accepted versions read, {len(bad)} problems")
    return 1 if bad or not versions else 0


def ids_selftest():
    now, then = {"a": {"A1": (), "A3": ("A2",)}, "b": {"B1": ()}}, {"a": {"A1", "A2"}, "b": {"B1"}}
    twice = {**then, "a": {"A1", "A2", "A3"}}
    plants = [
        ("a question replaced under a was: line passes", now, then, {}, None),
        ("a question retired with its reason passes", now, {**then, "b": {"B1", "B2"}}, {"B2": "a reason"}, None),
        ("a question replaced a second time, both old IDs named, passes", {**now, "a": {"A1": (), "A4": ("A3", "A2")}}, twice, {}, None),
        ("a question replaced a second time, only the newer ID named", {**now, "a": {"A1": (), "A4": ("A3",)}}, twice, {},
         "A2 was asked in an accepted version and is gone"),
        ("a question gone without a word", {**now, "a": {"A1": (), "A3": ()}}, then, {}, "A2 was asked in an accepted version and is gone"),
        ("a was: naming a question still asked", {**now, "b": {"B1": (), "B2": ("A1",)}}, then, {}, "A1 is still asked"),
        ("a was: naming an ID the lesson never had", {**now, "b": {"B1": (), "B2": ("B9",)}}, then, {}, "which no accepted version"),
        ("two questions naming one old ID", {**now, "a": {"A1": (), "A3": ("A2",), "A4": ("A2",)}}, then, {}, "both say was: A2"),
        ("a retired question that is still asked", now, then, {"A1": "a reason"}, "A1 is retired, but"),
        ("a question moved to another lesson", {"a": {"A1": (), "A3": ("A2",)}, "b": {}, "c": {"B1": ()}}, then, {}, "another lesson's question"),
    ]
    good = 0
    for name, n, t, r, why in plants:
        got = ids_problems(n, t, r)
        hit = not got if why is None else len(got) == 1 and why in got[0]
        print(f"{'ok  ' if hit else 'FAIL'} {name}" + ("" if hit else f": {got}"))
        good += hit
    print(f"{good}/{len(plants)} question ID controls as planted")
    return good == len(plants)


def selftest():
    """Each planted change must hold the lesson or pass it, as named; a plant that does not change the
    text is an error, not a pass."""
    text = open("lessons/angle-01-points-lines-and-angles/lesson.md", encoding="utf-8").read()
    word = "A point marks a place and has no size."
    tools = re.search(r"^tools:.*$", text, re.M).group(0)
    retool = text.replace(tools, "tools: point straightedge ruler", 1)
    plants = [
        ("a tools: edit alone passes", retool, False),
        ("a status: edit alone passes", re.sub(r"^status:.*$", "status: planted", text, count=1, flags=re.M), False),
        ("a tools: edit beside a changed word of prose holds",
         retool.replace(word, "A point marks a place and has no width.", 1), True),
        ("a tools: line added in the prose, outside the front matter, holds",
         text.replace("\n## Angles\n", "\ntools: compass\n## Angles\n", 1), True),
        ("a changed front matter line that is not bookkeeping holds",
         text.replace("display: FIX 4\n", "display: FIX 2\n", 1), True),
    ]
    red = 0
    for name, planted, hold in plants:
        if planted == text:
            print(f"FAIL {name}: the plant did not apply")
            continue
        held = sans_status(planted) != sans_status(text)
        print(f"{'ok  ' if held == hold else 'FAIL'} {name}")
        red += held == hold
    print(f"{red}/{len(plants)} acceptance controls as planted")
    return 0 if ids_selftest() and red == len(plants) else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rev", default="HEAD")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--ids", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.ids:
        return check_ids(a.rev)
    dirs = lesson_dirs(a.rev)
    rows = read_list(a.rev)
    good, bad = [], []
    for lid, msg, commit, seen in rows:
        if lid not in dirs:
            bad.append(f"{lid}: no such lesson at {a.rev}")
            continue
        last = seen[-1][1] if seen else commit
        d = dirs[lid]
        changed = [f for f in FILES if sans_status(show(last, f"{d}/{f}")) != sans_status(show(a.rev, f"{d}/{f}"))]
        if changed:
            bad.append(f"{lid}: held back, {', '.join(changed)} changed since {last} (abacus has not seen it)")
        else:
            good.append(lid)
    for lid in sorted(set(dirs) - {r[0] for r in rows}):
        print(f"not accepted: {lid}", file=sys.stderr)
    if a.list:
        print("\n".join(good))
    else:
        for lid in good:
            print(f"ok   {lid}")
    for b in bad:
        print(f"HELD {b}", file=sys.stderr)
    print(f"{len(good)}/{len(rows)} accepted lessons publishable at {a.rev}", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
