#!/usr/bin/env python3
"""graph.py [--selftest] [--json]: the prerequisite graph's check (lessons/TOPICS, front matter `requires:`).

Refuses: a malformed or repeated topic; a topic whose lesson or ## heading is not there; a lesson
with no `requires:` line; a required slug that is not a topic; a lesson requiring a topic it teaches;
a lesson requiring a topic taught only in a mode section (lesson@modes) unless it offers only those
modes; and a cycle between lessons (A needs B when A requires a topic B teaches). Also the courses,
placement, lore, drawing tools, the review sections and item IDs (check_review), and each other lesson
linked once (check_links). --json prints the graph for the learning page; --selftest plants each fault and
checks it is refused."""
import collections
import glob
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))      # check.py's readings, for check_links
ALL_MODES = ("33s", "35s", "STU")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*$")


def front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    meta = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
    return meta


def load(root):
    """(topics text, {id: (meta, lesson text)})."""
    topics = open(os.path.join(root, "lessons", "TOPICS"), encoding="utf-8").read()
    lessons = {}
    for p in sorted(glob.glob(os.path.join(root, "lessons", "*", "lesson.md"))):
        text = open(p, encoding="utf-8").read()
        meta = front_matter(text)
        lessons[meta.get("id", p)] = (meta, text)
    return topics, lessons


def parse_topics(text, bad):
    """slug -> (title, lesson id, modes, heading)."""
    out = {}
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) != 4 or not all(parts):
            bad.append(f"TOPICS:{n}: expected 'slug | title | lesson | heading'")
            continue
        slug, title, where, heading = parts
        lid, _, modes = where.partition("@")
        if not SLUG.match(slug):
            bad.append(f"TOPICS:{n}: '{slug}' is not a slug (lower case, digits, hyphens)")
        elif slug in out:
            bad.append(f"TOPICS:{n}: '{slug}' is taught twice ({out[slug][1]} and {lid})")
        else:
            out[slug] = (title, lid, tuple(modes.split(",")) if modes else ALL_MODES, heading)
    return out


def alts(item):
    """A requires item's slugs: one topic, or alternatives `a|b`, any one of which meets it (abacus #12198: a lesson in
    two courses, whose chains teach the same thing under two topics)."""
    return item.split("|")


def all_needs(node):
    """Every lesson a lesson leans on: its needs, and each lesson of its any-of groups."""
    return node.get("needs", []) + [l for g in node.get("needs_any", []) for l in g]


def check(topics_text, lessons):
    """(problems, graph): graph is {id: {"requires": [...], "teaches": [...], "needs": [...]}}, plus "needs_any":
    [[lesson, ...], ...] for a lesson with an alternatives item (any one lesson of a group meets it)."""
    bad = []
    topics = parse_topics(topics_text, bad)
    teaches = {lid: [] for lid in lessons}
    for slug, (title, lid, modes, heading) in topics.items():
        if lid not in lessons:
            bad.append(f"topic {slug}: no lesson {lid}")
            continue
        text = lessons[lid][1]
        if heading == "-":                      # the opening: prose after the title, before the first ##
            body = re.sub(r"^---\n.*?\n---\n", "", text, count=1, flags=re.S)
            opening = re.split(r"^## ", body, maxsplit=1, flags=re.M)[0]
            if not [l for l in opening.splitlines() if l.strip() and not l.startswith("# ")]:
                bad.append(f"topic {slug}: {lid} has no opening before its first ## heading")
        elif not re.search(rf"^## {re.escape(heading)}[ \t]*$", text, re.M):
            bad.append(f"topic {slug}: {lid} has no section '## {heading}'")
        teaches[lid].append(slug)
    graph = {}
    for lid, (meta, _) in lessons.items():
        if "requires" not in meta:
            bad.append(f"{lid}: no requires: line in its front matter (empty is allowed)")
            continue
        req = meta["requires"].split()
        offered = tuple(meta.get("modes", " ".join(ALL_MODES)).split())
        needs, needs_any = set(), []
        for item in req:
            srcs, covered = set(), set()
            for slug in alts(item):
                if slug not in topics:
                    bad.append(f"{lid}: requires '{slug}', which is not a topic")
                    continue
                _, src, modes, _ = topics[slug]
                if src == lid:
                    bad.append(f"{lid}: requires '{slug}', which it teaches itself")
                    continue
                if "|" not in item and not set(offered) <= set(modes):
                    bad.append(f"{lid}: requires '{slug}', taught only in {','.join(modes)} mode, but offers {' '.join(offered)}")
                srcs.add(src)
                covered |= set(modes)
            if "|" in item and srcs and not set(offered) <= covered:
                # Alternatives together must cover every mode offered: each mode's learner meets one of them.
                bad.append(f"{lid}: requires '{item}', whose alternatives are taught only in {','.join(sorted(covered))} "
                           f"mode, but offers {' '.join(offered)}")
            if len(srcs) == 1:
                needs |= srcs
            elif srcs and sorted(srcs) not in needs_any:
                needs_any.append(sorted(srcs))
        # An item's topics (docs/lesson-format.md, Items) are where a miss links back: each must be a topic.
        for im in re.finditer(r"^[ \t]*```item[ \t]+(\S+)[ \t]*\n(.*?)^[ \t]*```", lessons[lid][1], re.M | re.S):
            tl = re.search(r"^[ \t]*topics:(.*)$", im.group(2), re.M)
            for slug in (tl.group(1).split() if tl else []):
                if slug not in topics:
                    bad.append(f"{lid}: item {im.group(1)} names topic '{slug}', which is not a topic")
        flat = [s for item in req for s in alts(item)]
        if len(set(flat)) != len(flat):
            bad.append(f"{lid}: requires a topic twice")
        graph[lid] = {"requires": req, "teaches": teaches[lid], "needs": sorted(needs)}
        if needs_any:
            graph[lid]["needs_any"] = needs_any
    # A cycle between lessons: depth first, reporting the path.
    state, stack = {}, []

    def visit(lid):
        state[lid] = 1
        stack.append(lid)
        for nxt in all_needs(graph.get(lid, {})):
            if state.get(nxt) == 1:
                cyc = stack[stack.index(nxt):] + [nxt]
                bad.append("a cycle: " + " needs ".join(cyc))
            elif nxt not in state:
                visit(nxt)
        stack.pop()
        state[lid] = 2
    for lid in sorted(graph):
        if lid not in state:
            visit(lid)
    for lid in lessons:
        if not teaches.get(lid):
            bad.append(f"{lid}: teaches no topic in TOPICS")
    return bad, {"topics": {s: {"title": t, "lesson": l, "modes": list(m), "heading": h}
                            for s, (t, l, m, h) in topics.items()}, "lessons": graph}


def selftest(topics_text, lessons):
    """Each planted fault must be refused, and for its own reason."""
    def with_req(lid, req):
        meta, text = lessons[lid]
        text = re.sub(r"^requires:.*$", f"requires: {req}", text, count=1, flags=re.M)
        return {**lessons, lid: ({**meta, "requires": req}, text)}
    first = next(iter(lessons))
    own = next(s for s, v in parse_topics(topics_text, []).items() if v[1] == first)
    plants = [
        ("an unknown slug", topics_text, with_req(first, "no-such-topic"), "which is not a topic"),
        ("a lesson requiring its own topic", topics_text, with_req(first, own), "which it teaches itself"),
        ("a heading not in its lesson",
         re.sub(rf"^({re.escape(own)} \|[^|]*\|[^|]*\|).*$", r"\1 No such heading", topics_text, count=1, flags=re.M),
         lessons, "has no section"),
        ("a topic taught twice", topics_text + f"\n{own} | again | {first} | Before you start\n", lessons, "is taught twice"),
        ("a missing requires: line", topics_text,
         {**lessons, first: ({k: v for k, v in lessons[first][0].items() if k != "requires"}, lessons[first][1])},
         "no requires: line"),
        ("an item naming a topic that is not one", topics_text,
         {**lessons, first: (lessons[first][0], lessons[first][1] + "\n```item Z99\nprompt: p\ntopics: no-such-topic\n"
                             "answer: type\ncalculator: no\n```\n")},
         "item Z99 names topic 'no-such-topic'"),
    ]
    # A cycle: the first lesson that needs another is made to be needed by it.
    g = check(topics_text, lessons)[1]["lessons"]
    a = next((l for l in g if g[l]["needs"]), None)
    if a:
        b = g[a]["needs"][0]
        a_topic = next(s for s, v in parse_topics(topics_text, []).items() if v[1] == a)
        plants.append(("a cycle between lessons", topics_text,
                       with_req(b, " ".join(lessons[b][0]["requires"].split() + [a_topic])), "a cycle"))
    # Alternatives (abacus #12198), on exp-01, which offers every mode and requires setup (rpn-01's).
    alt_lid = "exp-01"
    alt_req = lessons[alt_lid][0]["requires"]
    plants += [
        ("an alternative that is not a topic", topics_text,
         with_req(alt_lid, alt_req.replace("setup", "setup|no-such-topic", 1)), "requires 'no-such-topic'"),
        ("alternatives that together miss a mode the lesson offers", topics_text,
         with_req(alt_lid, alt_req.replace("setup", "solver-2x2|solver-keep", 1)),   # both sys-02@35s,STU
         "whose alternatives are taught only in 35s,STU mode"),
        ("a topic both required and an alternative", topics_text,
         with_req(alt_lid, alt_req.replace("setup", "setup|calc-setup", 1) + " calc-setup"), "requires a topic twice"),
    ]
    red = 0
    for name, t, ls, why in plants:
        problems = check(t, ls)[0]
        hit = [p for p in problems if why in p]
        print(f"{'ok  ' if hit else 'FAIL'} {name}" + (f"\n       -> {hit[0]}" if hit else f": {problems[:2]}"))
        red += bool(hit)
    print(f"{red}/{len(plants)} graph controls red as planted")
    # Harmless: setup or calc-setup, which between them cover every mode, is accepted, and the lesson's needs gain an
    # any-of group of the two teaching lessons.
    probs, g2 = check(topics_text, with_req(alt_lid, alt_req.replace("setup", "calc-setup|setup", 1)))
    mine = [p for p in probs if p.startswith(f"{alt_lid}:")]
    green = not mine and g2["lessons"][alt_lid].get("needs_any") == [["rpn-01", "start-01"]]
    print(f"{'ok  ' if green else 'FAIL'} {alt_lid} requiring calc-setup|setup is accepted, needs_any "
          f"{g2['lessons'][alt_lid].get('needs_any')}" + ("" if not mine else f": {mine[:2]}"))
    return red == len(plants) and green


ENTRIES = ("rpn", "alg")


def load_courses(root):
    """{file name: text} for courses/*.course."""
    return {os.path.basename(p): open(p, encoding="utf-8").read()
            for p in sorted(glob.glob(os.path.join(root, "courses", "*.course")))}


def check_courses(course_texts, graph):
    """(problems, courses). A course file: `course | id | title`, `entry | rpn alg` (offered, default first),
    `route | guided` or `route | open` (the map's default mode, routes ruled 2026-10-11, abacus #7153), any
    `prerequisite | course-id` lines (courses a learner is expected to have done first), a `subject | name` line
    (one of SUBJECTS, for the home page's headings; mathematics when there is none, primer #12155), then `unit | n |
    title` and `lesson | id` lines in order. Refused: a malformed line; an unknown or repeated lesson; an
    unknown prerequisite; a lesson requiring a topic taught later in the same course, by no lesson in any
    course, or by a lesson that is neither earlier in this course nor in one of its prerequisites (taken
    transitively): a learner who starts the course would meet the topic nowhere before it (abacus #5112)."""
    bad, courses, in_some = [], {}, set()
    parsed = []
    for name, text in course_texts.items():
        c = {"file": name, "id": None, "title": None, "entry": ["rpn"], "route": None, "prerequisites": [], "units": [],
             "subject": SUBJECTS[0]}
        for n, line in enumerate(text.splitlines(), 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            parts = [p.strip() for p in line.split("|")]
            kind, args = parts[0], parts[1:]
            if kind == "course" and len(args) == 2:
                c["id"], c["title"] = args
            elif kind == "entry" and len(args) == 1 and args[0].split() and all(e in ENTRIES for e in args[0].split()):
                c["entry"] = args[0].split()
            elif kind == "route" and len(args) == 1 and args[0] in ROUTES and not c["units"]:
                c["route"] = args[0]
            elif kind == "prerequisite" and len(args) == 1 and args[0] and not c["units"]:
                c["prerequisites"].append(args[0])
            elif kind == "subject" and len(args) == 1 and args[0] in SUBJECTS and not c["units"]:
                c["subject"] = args[0]
            elif kind == "unit" and len(args) == 2:
                c["units"].append({"n": args[0], "title": args[1], "lessons": []})
            elif kind == "lesson" and len(args) == 1 and c["units"]:
                c["units"][-1]["lessons"].append(args[0])
            else:
                bad.append(f"{name}:{n}: expected course | id | title, entry | rpn alg, route | guided or open, "
                           f"prerequisite | course-id or subject | {' or '.join(SUBJECTS)} (before the units), "
                           f"unit | n | title, or lesson | id")
        if not c["id"] or f"{c['id']}.course" != name:
            bad.append(f"{name}: its course line must name it ({name[:-7]})")
        if not c["route"]:
            bad.append(f"{name}: no route | guided or route | open line before its units (the map's default mode)")
        parsed.append(c)
        for u in c["units"]:
            in_some.update(u["lessons"])
    topics = graph["topics"]
    by_id = {c["id"]: c for c in parsed if c["id"]}
    for c in parsed:
        for p in c["prerequisites"]:
            if p not in by_id or p == c["id"]:
                bad.append(f"{c['file']}: prerequisite {p} is not another course")
    for c in parsed:
        order = [l for u in c["units"] for l in u["lessons"]]
        # The lessons of its prerequisites, taken transitively.
        before, todo, done = set(), list(c["prerequisites"]), {c["id"]}
        while todo:
            p = todo.pop()
            if p in done or p not in by_id:
                continue
            done.add(p)
            before.update(l for u in by_id[p]["units"] for l in u["lessons"])
            todo.extend(by_id[p]["prerequisites"])
        seen = set()
        for i, lid in enumerate(order):
            if lid not in graph["lessons"]:
                bad.append(f"{c['file']}: lesson {lid} is not a lesson")
                continue
            if lid in seen:
                bad.append(f"{c['file']}: lesson {lid} is listed twice")
            seen.add(lid)
            for slug in graph["lessons"][lid]["requires"]:
                if "|" in slug:
                    # Alternatives: met when one of them is taught earlier here or in a prerequisite course.
                    srcs = [topics.get(s, {}).get("lesson") for s in alts(slug)]
                    if not any(s is not None and ((s in order and order.index(s) < i) or s in before) for s in srcs):
                        bad.append(f"{c['file']}: {lid} requires '{slug}', and no alternative is taught earlier in "
                                   f"this course or in a prerequisite course")
                    continue
                src = topics.get(slug, {}).get("lesson")
                if src in order and order.index(src) > i:
                    bad.append(f"{c['file']}: {lid} requires '{slug}', taught later in the course by {src}")
                elif src is not None and src not in in_some:
                    bad.append(f"{c['file']}: {lid} requires '{slug}', taught by {src}, which is in no course")
                elif src is not None and src not in order and src not in before:
                    bad.append(f"{c['file']}: {lid} requires '{slug}', taught by {src}, which is neither earlier "
                               f"in this course nor in a prerequisite course")
        courses[c["id"]] = {k: c[k] for k in ("title", "subject", "entry", "route", "prerequisites", "units")}
    for lid in sorted(set(graph["lessons"]) - in_some):
        bad.append(f"{lid}: in no course")
    return bad, courses


ROUTES = ("guided", "open")
SUBJECTS = ("mathematics", "astronomy", "computer science")   # the first is a course file's subject when it names none


def route_data(lessons, graph):
    """For the routes map (abacus #7153, #7155): each unit's checkpoint (the lesson whose ## Checkpoint holds it, and
    its item ids; a unit passes when every one is right) and each lesson with no items of its own (no_items: true;
    done once the last keys block in its file is tried, abacus #7180). A unit with no checkpoint closes when each of
    its lessons is done (closes_on: lessons; abacus #7157): the standing rule for a course's unit 0, the calculator,
    and the interim rule for any other unit until its checkpoint is written. The passport stamps such a unit "lessons
    done", never "passed". Problems: a unit with checkpoint items in two lessons."""
    bad = []
    for cid, c in graph.get("courses", {}).items():
        for u in c["units"]:
            cps = []
            for lid in u["lessons"]:
                if lid not in lessons:
                    continue
                _, items = lesson_items(lessons[lid][1])
                ids = [i for i, _, under, _ in items if under == "Checkpoint"]
                if ids:
                    cps.append({"lesson": lid, "items": ids})
                if not items and lid in graph["lessons"]:
                    graph["lessons"][lid]["no_items"] = True
            if len(cps) > 1:
                bad.append(f"{cid} unit {u['n']}: checkpoint items in {len(cps)} lessons; a unit has one checkpoint")
            u["checkpoint"] = cps[0] if cps else None
            # A unit with no lessons yet is unwritten: shown as coming, never done or stamped (abacus #7160).
            u["closes_on"] = "checkpoint" if cps else "lessons" if u["lessons"] else "unwritten"
    return bad


def interim_units(graph):
    """The units closing on their lessons only because their checkpoint is not written yet (unit 0 is the calculator
    and closes on its lessons by rule): kept in the summary line so the gap stays in view (abacus #7157)."""
    return [f"{cid} {u['n']}" for cid, c in sorted(graph.get("courses", {}).items()) for u in c["units"]
            if u.get("closes_on") == "lessons" and u["n"] != "0" and u["lessons"]]


def selftest_routes(lessons, graph):
    """A unit's checkpoint items in two of its lessons are refused; the real data closes where expected."""
    g = json.loads(json.dumps(graph))
    clean = route_data(lessons, g)
    lin3 = lessons["lin-03"][1]
    cp = re.search(r"^## Checkpoint\n.*?(?=^## |\Z)", lin3, re.M | re.S)
    if not cp:
        print("FAIL lin-03 has no ## Checkpoint to copy")
        return False
    copy = re.sub(r"```item (CP\w+)", lambda m: "```item " + m.group(1) + "Z", cp.group(0))
    planted = {**lessons, "lin-02": (lessons["lin-02"][0], lessons["lin-02"][1].rstrip("\n") + "\n\n" + copy)}
    problems = route_data(planted, json.loads(json.dumps(graph)))
    hit = [x for x in problems if "unit 4: checkpoint items in 2 lessons" in x]
    print(f"{'ok  ' if hit else 'FAIL'} a unit's checkpoint split across two lessons" +
          (f"\n       -> {hit[0]}" if hit else f": {problems[:2]}"))
    units = {(cid, u["n"]): u for cid, c in g["courses"].items() for u in c["units"]}
    expect = (units[("algebra-to-calculus", "4")]["closes_on"] == "checkpoint"
              and units[("algebra-to-calculus", "0")]["closes_on"] == "lessons"
              and units[("pre-algebra", "6")]["closes_on"] == "checkpoint"
              and units[("pre-algebra", "10")]["closes_on"] == "checkpoint"
              and units[("computer-science", "2")]["closes_on"] == "unwritten"
              and all(u["closes_on"] == ("checkpoint" if u["checkpoint"] else "lessons" if u["lessons"] else "unwritten")
                      for u in units.values())
              and set(interim_units(g)) == {f"{c} {n}" for (c, n), u in units.items()
                                            if u["closes_on"] == "lessons" and n != "0"}
              and not any(x.endswith(" 0") for x in interim_units(g)))
    print(f"{'ok  ' if expect and not clean else 'FAIL'} the real units close on their checkpoint or their lessons, "
          f"unit 0 by rule and the rest listed: {interim_units(g)}; empty units unwritten" + (f": {clean[:2]}" if clean else ""))
    return bool(hit) and expect and not clean


def selftest_courses(course_texts, graph):
    """Each planted course fault must be refused, and for its own reason."""
    name = "algebra-to-calculus.course"
    t = course_texts[name]
    plants = [
        ("an unknown lesson in a course", t + "lesson | no-such-01\n", "is not a lesson"),
        ("a lesson listed twice", t + "lesson | rpn-01\n", "is listed twice"),
        ("a lesson before the one that teaches what it requires",
         t.replace("lesson | rpn-01\n", "").replace("lesson | rpn-02\n", "lesson | rpn-02\nlesson | rpn-01\n"),
         "taught later in the course"),
        ("a malformed line", t + "lessn | rpn-01\n", "expected course"),
        ("a lesson in no course", t.replace("lesson | int-01\n", ""), "int-01: in no course"),
        ("an unknown prerequisite", t.replace("entry | rpn\n", "entry | rpn\nprerequisite | no-such-course\n"),
         "prerequisite no-such-course is not another course"),
        ("a course with no route line", t.replace("route | open\n", ""), "no route | guided or route | open line"),
        ("a route that is neither guided nor open", t.replace("route | open\n", "route | roguelike\n"), "expected course"),
        ("a subject not in the list", t.replace("route | open\n", "route | open\nsubject | alchemy\n"), "expected course"),
        ("a subject line after the units", t + "subject | astronomy\n", "expected course"),
    ]
    # A second course listing a lesson whose requires the algebra course teaches: refused without the
    # prerequisite line, accepted with it.
    lone = "course | lone | Lone\nroute | open\nunit | 1 | One\nlesson | int-01\n"
    plants.append(("a lesson requiring what only another course teaches, that course not a prerequisite",
                   lone, "int-01 requires"))
    red = 0
    for pname, text, why in plants:
        texts = {**course_texts, "lone.course": text} if text is lone else {**course_texts, name: text}
        problems = check_courses(texts, graph)[0]
        hit = [p for p in problems if why in p]
        print(f"{'ok  ' if hit else 'FAIL'} {pname}" + (f"\n       -> {hit[0]}" if hit else f": {problems[:2]}"))
        red += bool(hit)
    print(f"{red}/{len(plants)} course controls red as planted")
    with_pre = lone.replace("unit | 1", "prerequisite | algebra-to-calculus\nunit | 1")
    still = [p for p in check_courses({**course_texts, "lone.course": with_pre}, graph)[0] if "lone.course" in p]
    green = not still
    print(f"{'ok  ' if green else 'FAIL'} the same course naming the algebra course as its prerequisite is accepted"
          + ("" if green else f": {still[:2]}"))
    # Alternatives (abacus #12198): exp-01 made to require only calc-setup|setup, listed in a second course. Refused
    # when neither alternative is in that course's chain; accepted with either chain as its prerequisite, and its
    # unit's gateway names the alternative that chain teaches.
    alt = {**graph, "lessons": {**graph["lessons"], "exp-01": {**graph["lessons"]["exp-01"],
                                                               "requires": ["calc-setup|setup"]}}}
    two = "course | lone | Lone\nroute | open\nunit | 1 | One\nlesson | exp-01\n"
    refused = [p for p in check_courses({**course_texts, "lone.course": two}, alt)[0]
               if "and no alternative is taught" in p]
    print(f"{'ok  ' if refused else 'FAIL'} a lesson whose alternatives are both outside the course's chain"
          + (f"\n       -> {refused[0]}" if refused else ""))
    gates_ok = True
    for pre, want in (("pre-algebra", ["calc-setup"]), ("algebra-to-calculus", ["setup"])):
        texts = {**course_texts, "lone.course": two.replace("unit | 1", f"prerequisite | {pre}\nunit | 1")}
        cbad, courses = check_courses(texts, alt)
        mine = [p for p in cbad if "lone.course" in p]
        g3 = {**alt, "courses": courses}
        check_placement({}, g3)
        gate = courses["lone"]["units"][0]["gateway"]
        ok = not mine and gate == want
        print(f"{'ok  ' if ok else 'FAIL'} with {pre} as its prerequisite it is accepted, gateway {gate}"
              + ("" if not mine else f": {mine[:2]}"))
        gates_ok = gates_ok and ok
    subj = {cid: c["subject"] for cid, c in check_courses(course_texts, graph)[1].items()}
    want = {cid: "astronomy" if cid.startswith("astronomy-") else "computer science" if cid == "computer-science"
            else "mathematics" for cid in subj}
    subj_ok = subj == want
    print(f"{'ok  ' if subj_ok else 'FAIL'} each course's subject as its file names it, mathematics by default: {subj}")
    return red == len(plants) and green and bool(refused) and gates_ok and subj_ok


def load_placement(root):
    """{dir name: lesson.md text} for placement/*/ (docs/lesson-format.md, Placement)."""
    return {os.path.basename(os.path.dirname(p)): open(p, encoding="utf-8").read()
            for p in sorted(glob.glob(os.path.join(root, "placement", "*", "lesson.md")))}


def check_placement(placement_texts, graph):
    """Problems, and each course's placement items and unit gateways added to graph["courses"]. An item
    `places: N` is evidence a learner can start unit N, so every topic it names is taught before unit N
    (in the course, or in a course it names as a prerequisite). Units from 2 on that have lessons need
    two items or more: unit 1 is where a learner who passes nothing starts, and unit 0 (the calculator)
    is taught to everyone. A unit's gateway is what its lessons require from before it."""
    bad = []
    courses, topics = graph["courses"], graph["topics"]
    for cid, c in courses.items():                  # the gateways, for the page's search
        unit_of = {l: i for i, u in enumerate(c["units"]) for l in u["lessons"]}
        chain, todo, done = set(unit_of), list(c["prerequisites"]), {cid}
        while todo:                                 # this course's lessons and its prerequisites', transitively
            p = todo.pop()
            if p in done or p not in courses:
                continue
            done.add(p)
            chain |= {l for u in courses[p]["units"] for l in u["lessons"]}
            todo.extend(courses[p]["prerequisites"])
        for i, u in enumerate(c["units"]):
            gate = set()
            for l in u["lessons"]:
                for item in graph["lessons"].get(l, {}).get("requires", []):
                    # Of an alternatives item, the gateway names the alternatives this course's chain teaches.
                    for slug in alts(item):
                        src = topics.get(slug, {}).get("lesson")
                        if "|" in item and src not in chain:
                            continue
                        if src not in unit_of or unit_of[src] < i:
                            gate.add(slug)
            u["gateway"] = sorted(gate)
    for name, text in placement_texts.items():
        meta = dict(re.findall(r"^(\w+):[ \t]*(.*)$", text.split("\n---", 1)[0], re.M))
        cid = meta.get("course")
        if meta.get("kind") != "placement" or cid not in courses:
            bad.append(f"placement/{name}: front matter needs kind: placement and course: a course id")
            continue
        c = courses[cid]
        unit_of = {l: i for i, u in enumerate(c["units"]) for l in u["lessons"]}
        index = {u["n"]: i for i, u in enumerate(c["units"])}
        items, count = [], {}
        for im in re.finditer(r"^[ \t]*```item[ \t]+(\S+)[ \t]*\n(.*?)^[ \t]*```", text, re.M | re.S):
            f = dict(re.findall(r"^[ \t]*(\w+):[ \t]*(.*)$", im.group(2), re.M))
            iid, n = im.group(1), f.get("places", "")
            if n not in index:
                bad.append(f"placement/{name}: item {iid} places unit '{n}', not a unit of {cid}")
                continue
            for slug in f.get("topics", "").split():
                src = topics.get(slug, {}).get("lesson")
                if slug not in topics:
                    bad.append(f"placement/{name}: item {iid} names topic '{slug}', which is not a topic")
                elif src in unit_of and unit_of[src] >= index[n]:
                    bad.append(f"placement/{name}: item {iid} places unit {n} but tests '{slug}', taught in "
                               f"unit {c['units'][unit_of[src]]['n']} by {src}")
                elif src not in unit_of and not any(src in [l for u in courses[p]["units"] for l in u["lessons"]]
                                                    for p in c.get("prerequisites", []) if p in courses):
                    bad.append(f"placement/{name}: item {iid} tests '{slug}', taught by {src}, outside {cid}")
            count[n] = count.get(n, 0) + 1
            items.append({"id": iid, "places": n, "topics": f.get("topics", "").split(),
                          "answer": f.get("answer"), "calculator": f.get("calculator"), "prompt": f.get("prompt")})
        for i, u in enumerate(c["units"]):
            if i >= 2 and u["lessons"] and count.get(u["n"], 0) < 2:
                bad.append(f"placement/{name}: unit {u['n']} has {count.get(u['n'], 0)} items; a unit with lessons needs 2")
        c["placement"] = items
    return bad


# The drawing tools a lesson can introduce (primer's docs/proposals/2026-10-09-geometry-drawing.md, 7681ae4):
# the site adds each to the learner's bar from its lesson on and never takes it away.
TOOLS = ("point", "straightedge", "compass", "ruler", "protractor")


def check_tools(lessons, graph):
    """Problems, and graph["tools"] ({tool: the lesson that introduces it}) and each lesson's "tools". A
    lesson that introduces drawing tools names them in its front matter, `tools: ruler protractor`, a space
    list. Refused: a name not in TOOLS, a tool named twice in one lesson, and a tool named by two lessons:
    only the lesson that introduces a tool names it (abacus #6095)."""
    bad, intro = [], {}
    for lid, (meta, _) in sorted(lessons.items()):
        named = meta.get("tools", "").split()
        if "tools" in meta and not named:
            bad.append(f"{lid}: an empty tools: line (leave it out when the lesson introduces no tool)")
        for t in sorted({t for t in named if named.count(t) > 1}):
            bad.append(f"{lid}: tools: names '{t}' twice")
        for t in dict.fromkeys(named):
            if t not in TOOLS:
                bad.append(f"{lid}: tools: '{t}' is not a drawing tool ({' '.join(TOOLS)})")
            elif t in intro:
                bad.append(f"tools: '{t}' is named by both {intro[t]} and {lid}; only the lesson that introduces it names it")
            else:
                intro[t] = lid
        if lid in graph["lessons"]:
            graph["lessons"][lid]["tools"] = list(dict.fromkeys(named))
    graph["tools"] = {t: intro.get(t) for t in TOOLS}
    return bad


def selftest_tools(lessons, graph):
    """Each planted tools: fault must be refused, and for its own reason."""
    have = check_tools(lessons, json.loads(json.dumps(graph)))
    if have:
        print(f"FAIL the clean lessons are refused: {have[:2]}")
        return False
    g0 = json.loads(json.dumps(graph))
    check_tools(lessons, g0)
    owner = next(((t, l) for t, l in g0["tools"].items() if l), None)
    other = sorted(l for l in lessons if l != (owner[1] if owner else None))[0]

    def with_tools(lid, value):
        meta, text = lessons[lid]
        return {**lessons, lid: ({**meta, "tools": value}, text)}
    plants = [
        ("a tool not in the list", with_tools(other, "set-square"), f"{other}: tools: 'set-square' is not a drawing tool"),
        ("a tool named twice in one lesson", with_tools(other, "compass compass"), f"{other}: tools: names 'compass' twice"),
        ("an empty tools: line", with_tools(other, ""), f"{other}: an empty tools: line"),
    ]
    if owner:
        plants.append(("a tool named by a second lesson", with_tools(other, owner[0]),
                       f"tools: '{owner[0]}' is named by both"))
    else:
        print("FAIL no lesson introduces a tool, so the second-lesson plant has nothing to copy")
    red = 0
    for pname, ls, why in plants:
        problems = check_tools(ls, json.loads(json.dumps(graph)))
        hit = [p for p in problems if why in p]
        print(f"{'ok  ' if hit else 'FAIL'} {pname}" + (f"\n       -> {hit[0]}" if hit else f": {problems[:2]}"))
        red += bool(hit)
    print(f"{red}/{len(plants)} tools controls red as planted")
    return bool(owner) and red == len(plants)


# The review sections (docs/lesson-format.md, Review sections; docs/proposals/learning-science-plan.md, step 0):
# a From-before set of retrieval items opens a lesson, and a Mixed review interleaves earlier topics near its end.
FROM_BEFORE, MIXED_REVIEW = "From before", "Mixed review"
TRY_FIRST = "Try it first"                          # the productive-failure trial (decision 81)
FROM_BEFORE_ITEMS, MIXED_REVIEW_ITEMS = 2, 4         # the pilot's sizes (abacus #6425)
ITEM = re.compile(r"^[ \t]*```item[ \t]+(\S+)[ \t]*\n(.*?)^[ \t]*```", re.M | re.S)
KEYS = re.compile(r"^[ \t]*```keys\b", re.M)


def prerequisites(graph):
    """{lesson: every lesson it needs, taken transitively}."""
    out = {}

    def reach(lid):
        if lid not in out:
            out[lid] = set()
            for d in all_needs(graph["lessons"].get(lid, {})):
                out[lid] |= {d} | reach(d)
        return out[lid]
    for lid in graph["lessons"]:
        reach(lid)
    return out


def lesson_items(text):
    """(headings [(position, title)], items [(id, position, the ## heading it sits under or None, fields)])."""
    heads = [(m.start(), m.group(1).strip()) for m in re.finditer(r"^## (.*)$", text, re.M)]
    items = []
    for im in ITEM.finditer(text):
        under = None
        for pos, h in heads:
            if pos < im.start():
                under = h
        items.append((im.group(1), im.start(), under, dict(re.findall(r"^[ \t]*(\w+):[ \t]*(.*)$", im.group(2), re.M))))
    return heads, items


def check_review(lessons, placement_texts, graph):
    """Problems. The student run (check 5) presses a lesson's keys blocks in order on one device with nothing
    reset, so an item followed by a keys block must leave the device alone: it sits in ## From before and is
    answer: type, calculator: no. ## From before comes before the first keys block, holds FROM_BEFORE_ITEMS
    items or more, and tests only topics taught by the lesson's prerequisites (transitively) outside unit 0,
    the calculator. ## Mixed review holds MIXED_REVIEW_ITEMS items or more, two of them on earlier lessons'
    topics, no two in a row sharing a topic, and comes before any ## Checkpoint. Each section appears at most
    once. An item's ID is its own across lessons and placement (the browser's review queue keys on it).
    ## Try it first (decision 81) opens a lesson with a problem before its teaching: at most once, before the
    first keys block, at least one item, each answer: type and calculator: no, and each on a topic the lesson
    itself teaches. An item before a keys block may sit there as well as in From before."""
    bad, owner = [], {}
    topics = graph["topics"]
    unit_of = {l: u["n"] for c in graph.get("courses", {}).values() for u in c["units"] for l in u["lessons"]}
    before = prerequisites(graph)

    def taught_by(slug):
        return topics.get(slug, {}).get("lesson")
    for lid, (meta, text) in sorted(lessons.items()):
        heads, items = lesson_items(text)
        names = [h for _, h in heads]
        at = {h: p for p, h in heads}
        for sec in (FROM_BEFORE, MIXED_REVIEW, TRY_FIRST):
            if names.count(sec) > 1:
                bad.append(f"{lid}: '## {sec}' appears {names.count(sec)} times; once at most")
        keys = [m.start() for m in KEYS.finditer(text)]
        if FROM_BEFORE in at and keys and keys[0] < at[FROM_BEFORE]:
            bad.append(f"{lid}: '## {FROM_BEFORE}' comes after a keys block; it opens the lesson, before the setup")
        if TRY_FIRST in at and keys and keys[0] < at[TRY_FIRST]:
            bad.append(f"{lid}: '## {TRY_FIRST}' comes after a keys block; its problem comes before the teaching")
        earlier = before.get(lid, set())
        for iid, pos, under, f in items:
            owner.setdefault(iid, []).append(lid)
            # (a twin item may sit between examples: check.py holds it to answer: type, calculator: no, step 5)
            if under not in (FROM_BEFORE, TRY_FIRST) and any(k > pos for k in keys) and "twin" not in f:
                bad.append(f"{lid}: item {iid} comes before a keys block but is not in '## {FROM_BEFORE}' or "
                           f"'## {TRY_FIRST}': the student run would meet the device as the learner left it")
        fb = [i for i in items if i[2] == FROM_BEFORE]
        mr = [i for i in items if i[2] == MIXED_REVIEW]
        for iid, _, _, f in fb:
            if f.get("answer") != "type" or f.get("calculator") != "no":
                bad.append(f"{lid}: From-before item {iid} must be answer: type and calculator: no, since it "
                           f"comes before the examples")
            for slug in f.get("topics", "").split():
                src = taught_by(slug)
                if src is None:
                    continue                                    # an unknown topic is refused by check()
                if src == lid:
                    bad.append(f"{lid}: From-before item {iid} tests '{slug}', which this lesson teaches")
                elif src not in earlier:
                    bad.append(f"{lid}: From-before item {iid} tests '{slug}', taught by {src}, which is not "
                               f"among its prerequisites")
                elif unit_of.get(src) == "0":
                    bad.append(f"{lid}: From-before item {iid} tests '{slug}', a calculator topic of unit 0 ({src})")
        tf = [i for i in items if i[2] == TRY_FIRST]
        for iid, _, _, f in tf:
            if f.get("answer") != "type" or f.get("calculator") != "no":
                bad.append(f"{lid}: Try-it-first item {iid} must be answer: type and calculator: no, since it "
                           f"comes before the examples")
            for slug in f.get("topics", "").split():
                src = taught_by(slug)
                if src is not None and src != lid:
                    bad.append(f"{lid}: Try-it-first item {iid} tests '{slug}', taught by {src}: its problem is on "
                               f"what this lesson teaches")
        if TRY_FIRST in at and not tf:
            bad.append(f"{lid}: '## {TRY_FIRST}' holds no item")
        if FROM_BEFORE in at and len(fb) < FROM_BEFORE_ITEMS:
            bad.append(f"{lid}: '## {FROM_BEFORE}' holds {len(fb)} of the {FROM_BEFORE_ITEMS} items it needs")
        if MIXED_REVIEW in at:
            if len(mr) < MIXED_REVIEW_ITEMS:
                bad.append(f"{lid}: '## {MIXED_REVIEW}' holds {len(mr)} of the {MIXED_REVIEW_ITEMS} items it needs")
            for (a, _, _, fa), (b, _, _, fb_) in zip(mr, mr[1:]):
                shared = sorted(set(fa.get("topics", "").split()) & set(fb_.get("topics", "").split()))
                if shared:
                    bad.append(f"{lid}: Mixed-review items {a} and {b} both test '{shared[0]}'; no two in a row "
                               f"share a topic")
            for iid, _, _, f in mr:
                for slug in f.get("topics", "").split():
                    src = taught_by(slug)
                    if src is not None and src != lid and src not in earlier:
                        bad.append(f"{lid}: Mixed-review item {iid} tests '{slug}', taught by {src}, which is neither "
                                   f"this lesson nor among its prerequisites")
            old = sum(1 for _, _, _, f in mr if any(taught_by(s) in earlier for s in f.get("topics", "").split()))
            if old < 2:
                bad.append(f"{lid}: '## {MIXED_REVIEW}' has {old} of the 2 items on earlier lessons' topics it needs")
            if "Checkpoint" in at and at[MIXED_REVIEW] > at["Checkpoint"]:
                bad.append(f"{lid}: '## {MIXED_REVIEW}' comes after '## Checkpoint'; it goes before it")
    for name, text in sorted(placement_texts.items()):
        for im in ITEM.finditer(text):
            owner.setdefault(im.group(1), []).append(f"placement/{name}")
    for iid, where in sorted(owner.items()):
        if len(where) > 1:
            bad.append(f"item {iid} is in {' and '.join(where)}; an item's ID is its own across the curriculum")
    return bad


def selftest_review(lessons, placement_texts, graph):
    """A From-before set and a Mixed review planted in a copy of one lesson must pass; each planted fault in
    them must be refused, and for its own reason."""
    lid = "poly-02"
    if lid not in lessons:
        print(f"FAIL no {lid} to plant review sections in")
        return False
    meta, text = lessons[lid]
    # The plants model a lesson without the sections, so the lesson's own come out first (poly-02 has had
    # them since 29bb6ae, and a second copy of each would refuse every plant for being twice).
    text = re.sub(rf"^## (?:{FROM_BEFORE}|{MIXED_REVIEW}|{TRY_FIRST})\n.*?(?=^## |\Z)", "", text, flags=re.M | re.S)
    if FROM_BEFORE in text or MIXED_REVIEW in text or TRY_FIRST in text:
        print(f"FAIL {lid}'s own review sections did not come out")
        return False
    lessons = {**lessons, lid: (meta, text)}
    topics = graph["topics"]
    unit_of = {l: u["n"] for c in graph["courses"].values() for u in c["units"] for l in u["lessons"]}
    earlier = prerequisites(graph)[lid]
    old = {}                                    # one earlier topic per earlier lesson outside unit 0
    for s, v in sorted(topics.items()):
        if v["lesson"] in earlier and unit_of.get(v["lesson"]) != "0":
            old.setdefault(v["lesson"], s)
    (o1, o2) = sorted(old.values())[:2]
    own = graph["lessons"][lid]["teaches"][0]
    calc = next(s for s, v in sorted(topics.items()) if unit_of.get(v["lesson"]) == "0" and v["lesson"] in earlier)
    later = next(s for s, v in sorted(topics.items()) if v["lesson"] not in earlier | {lid})

    def item(iid, topic, answer="type", calculator="no"):
        return f"```item {iid}\nprompt: p\ntopics: {topic}\nanswer: {answer}\ncalculator: {calculator}\n```\n\n"

    def fb(*its):
        return f"## {FROM_BEFORE}\n\n" + "".join(its)

    def mr(*its):
        return f"## {MIXED_REVIEW}\n\n" + "".join(its)

    def tf(*its):
        return f"## {TRY_FIRST}\n\n" + "".join(its)
    first_head = re.search(r"^## ", text, re.M).start()
    good_fb = fb(item("ZF1", o1), item("ZF2", o2))
    good_mr = mr(item("ZM1", o1), item("ZM2", own), item("ZM3", o2), item("ZM4", own))

    def lesson(head="", tail="", body=None):
        t = body if body is not None else text
        return {**lessons, lid: (meta, t[:first_head] + head + t[first_head:] + tail)}
    some_id = next((im.group(1) for t in placement_texts.values() for im in ITEM.finditer(t)), None)
    greens = [
        ("a From-before set and a Mixed review as the plan has them", lesson(good_fb, "\n" + good_mr)),
        ("a Try-it-first item on the lesson's own topic, after From before", lesson(good_fb + tf(item("ZT1", own)))),
        ("the same with each section's items reordered, no topic repeated in a row",
         lesson(fb(item("ZF2", o2), item("ZF1", o1)), "\n" + mr(item("ZM2", own), item("ZM1", o1),
                                                                 item("ZM4", own), item("ZM3", o2)))),
    ]
    plants = [
        ("a From-before item that uses the calculator", lesson(fb(item("ZF1", o1, calculator="yes"), item("ZF2", o2))),
         "From-before item ZF1 must be answer: type and calculator: no"),
        ("a From-before item worked on the calculator", lesson(fb(item("ZF1", o1, answer="work"), item("ZF2", o2))),
         "From-before item ZF1 must be answer: type"),
        ("a From-before item on a topic the lesson teaches", lesson(fb(item("ZF1", own), item("ZF2", o2))),
         f"From-before item ZF1 tests '{own}', which this lesson teaches"),
        ("a From-before item on a topic no prerequisite teaches", lesson(fb(item("ZF1", later), item("ZF2", o2))),
         f"From-before item ZF1 tests '{later}'"),
        ("a From-before item on a unit-0 calculator topic", lesson(fb(item("ZF1", calc), item("ZF2", o2))),
         f"From-before item ZF1 tests '{calc}', a calculator topic of unit 0"),
        ("a From-before set of one item", lesson(fb(item("ZF1", o1))), f"'## {FROM_BEFORE}' holds 1 of the"),
        ("a From-before set after the setup", lesson(tail="\n" + good_fb), f"'## {FROM_BEFORE}' comes after a keys block"),
        ("a section given twice", lesson(good_fb + good_fb.replace("ZF", "ZG")), f"'## {FROM_BEFORE}' appears 2 times"),
        ("two Mixed-review items in a row on one topic",
         lesson(tail="\n" + mr(item("ZM1", o1), item("ZM2", o1), item("ZM3", own), item("ZM4", o2))),
         "Mixed-review items ZM1 and ZM2 both test"),
        ("a Mixed review of three items", lesson(tail="\n" + mr(item("ZM1", o1), item("ZM2", own), item("ZM3", o2))),
         f"'## {MIXED_REVIEW}' holds 3 of the"),
        ("a Mixed-review item on a topic no prerequisite teaches",
         lesson(tail="\n" + mr(item("ZM1", o1), item("ZM2", own), item("ZM3", o2), item("ZM4", later))),
         f"Mixed-review item ZM4 tests '{later}'"),
        ("a Mixed review with one earlier topic",
         lesson(tail="\n" + mr(item("ZM1", o1), item("ZM2", own), item("ZM3", later), item("ZM4", own))),
         f"'## {MIXED_REVIEW}' has 1 of the 2 items on earlier"),
        ("a Mixed review after the Checkpoint", lesson(tail="\n## Checkpoint\n\nDone.\n\n" + good_mr),
         f"'## {MIXED_REVIEW}' comes after '## Checkpoint'"),
        ("a Mixed review before the examples", lesson(good_mr), "item ZM1 comes before a keys block"),
        # ## Try it first (decision 81): the three controls of the proposal, and its place before the teaching.
        ("a Try-it-first item on the calculator", lesson(good_fb + tf(item("ZT1", own, calculator="yes"))),
         "Try-it-first item ZT1 must be answer: type and calculator: no"),
        ("a second Try-it-first section", lesson(good_fb + tf(item("ZT1", own)) + tf(item("ZT2", own))),
         f"'## {TRY_FIRST}' appears 2 times"),
        ("a Try-it-first item on a topic another lesson teaches", lesson(good_fb + tf(item("ZT1", o1))),
         f"Try-it-first item ZT1 tests '{o1}', taught by"),
        ("a Try-it-first section after the setup", lesson(good_fb, "\n" + tf(item("ZT1", own))),
         f"'## {TRY_FIRST}' comes after a keys block"),
    ]
    if some_id:
        plants.append(("an item ID a placement item already has",
                       lesson(tail="\n" + good_mr.replace("ZM1", some_id)), f"item {some_id} is in"))
    else:
        print("FAIL no placement item to copy an ID from")
    ok = True
    for name, ls in greens:
        problems = check_review(ls, placement_texts, graph)
        print(f"{'ok  ' if not problems else 'FAIL'} {name} is accepted" + (f": {problems[:2]}" if problems else ""))
        ok = ok and not problems
    red = 0
    for name, ls, why in plants:
        problems = check_review(ls, placement_texts, graph)
        hit = [p for p in problems if why in p]
        print(f"{'ok  ' if hit else 'FAIL'} {name}" + (f"\n       -> {hit[0]}" if hit else f": {problems[:2]}"))
        red += bool(hit)
    print(f"{red}/{len(plants)} review controls red as planted")
    return ok and bool(some_id) and red == len(plants)


# Each other lesson linked once (decision 82). The page shows a lesson id in prose as that lesson's title, linked
# (abacus #5459), so a second mention of one id is a second link to it. Michael: "names it once then stops
# relinking. Unless we're building from a new previous work then that warrants a fresh link since it's different."
# A lesson on LINKS_PENDING has not had the voice pass yet (docs/proposals/voice-pass.md): its repeats are counted,
# not refused, and it comes off the list when it links each lesson once.
LINKS_PENDING = set()
CODE_FENCE = re.compile(r"^([ \t]*)```(\w*)[^\n]*\n(.*?)^\1```[ \t]*$", re.M | re.S)
# The page renders an item's prompt and a why block's ask and because through the same markdown as the prose, so an
# id there is a link too; a slip's hint is plain text, its id shown as the title unlinked (primer #6738).
LINKED_FIELDS = {"item": ("prompt",), "why": ("ask", "because")}


def linked_fields(m):
    keep = LINKED_FIELDS.get(m.group(2), ())
    return "\n" + "\n".join(line.split(":", 1)[1] for line in m.group(3).splitlines()
                             if line.strip().split(":", 1)[0] in keep) + "\n"


def link_readings(meta, text):
    """(name, text) for each reading a learner can have: voice x mode x entry, through check.py's own views, with
    fences, inline code, markdown links and tags taken out, but an item's prompt and a why block's fields kept (the
    page links an id in those)."""
    import check
    _, body = check.front_matter(text)
    voices = check.lesson_voices(meta)[0]
    for v in voices:
        vb = check.voice_view(body, v) if v else body
        for md, e in check.lesson_pairs(meta):
            view = check.mode_view(vb, md, None, e)
            view = CODE_FENCE.sub(linked_fields, view)
            view = re.sub(r"`[^`\n]*`|\[[^\]\n]*\]\([^)\n]*\)|<[^>]*>", " ", view)
            yield " ".join(x for x in (v, md, e) if x), view


def check_links(lessons, pending=None):
    """(problems, {lesson: repeats} for the pending lessons). A lesson id twice in one reading is refused."""
    pending = LINKS_PENDING if pending is None else pending
    ids = sorted(lessons, key=len, reverse=True)
    rx = re.compile(r"(?<![\w/.-])(" + "|".join(map(re.escape, ids)) + r")(?![\w-])")
    bad, counted = [], {}
    for lid in sorted(pending - set(lessons)):
        bad.append(f"LINKS_PENDING names {lid}, which is not a lesson")
    for lid, (meta, text) in sorted(lessons.items()):
        worst = {}
        for name, prose in link_readings(meta, text):
            for pid, n in collections.Counter(rx.findall(prose)).items():
                if n > 1 and n > worst.get(pid, (0, ""))[0]:
                    worst[pid] = (n, name)
        if lid in pending:
            if worst:
                counted[lid] = sum(n - 1 for n, _ in worst.values())
            else:
                bad.append(f"{lid} is in LINKS_PENDING, but links each lesson once: take it off")
            continue
        for pid, (n, name) in sorted(worst.items()):
            bad.append(f"{lid}: links {pid} {n} times in the {name} reading; link each other lesson once, at its "
                       f"first mention, then refer to it without its id (decision 82)")
    return bad, counted


def selftest_links(lessons):
    """Planted in copies of whole-01 (story and plain voices; STU, with alg and rpn entries) and rpn-01 (one voice,
    all three modes), each after the lesson's opening: each must pass or be refused as named."""
    if "whole-01" not in lessons or "rpn-01" not in lessons:
        print("FAIL no whole-01 or rpn-01 to plant links in")
        return False
    a, b = sorted(x for x in lessons if x not in ("whole-01", "rpn-01") and not any(
        x in lessons[y][1] for y in ("whole-01", "rpn-01")))[:2]

    def plant(lid, para, pending=frozenset()):
        meta, text = lessons[lid]
        at = text.index("\n## ") + 1
        return [x for x in check_links({**lessons, lid: (meta, text[:at] + para + "\n\n" + text[at:])},
                                       set(pending))[0] if x.startswith(lid)]
    item = "```item ZL1\nprompt: {p}\ntopics: x\nanswer: type\ncalculator: no\n{slip}```"
    w, r = "whole-01", "rpn-01"
    greens = [
        ("two different lessons, each named once", plant(w, f"The sum from {a}, and the stack from {b}.")),
        ("one lesson named once in each voice",
         plant(w, f'<voice v="story">The mill from {a}.</voice><voice v="plain">The sum from {a}.</voice>')),
        ("one lesson named once in each entry's text",
         plant(w, f'<entry e="alg">The keys from {a}.</entry><entry e="rpn">The stack from {a}.</entry>')),
        ("one lesson named once in each mode's text",
         plant(r, f'<mode m="33s,35s">The keys from {a}.</mode><mode m="STU">The menu from {a}.</mode>')),
        ("a lesson named in the prose and in a slip's hint, which is not a link",
         plant(w, f"The sum from {a}.\n\n" + item.format(p="p", slip=f"slip: ZL1A | d | As in {a}.\n"))),
    ]
    plants = [
        ("a planted repeat", plant(w, f"The sum from {a}, and again as {a} did."), f"whole-01: links {a} 2 times"),
        ("a repeat inside one voice span",
         plant(w, f'<voice v="story">From {a}, as {a} showed.</voice><voice v="plain">The sum.</voice>'),
         f"whole-01: links {a} 2 times in the story"),
        ("a repeat inside one entry's text", plant(w, f'<entry e="rpn">From {a}, as {a} showed.</entry>'),
         f"whole-01: links {a} 2 times in the story STU rpn"),
        ("a repeat inside one mode's text", plant(r, f'<mode m="35s">From {a}, as {a} showed.</mode>'),
         f"rpn-01: links {a} 2 times in the 35s"),
        ("a repeat between the prose and an item's prompt",
         plant(w, f"The sum from {a}.\n\n" + item.format(p=f"As in {a}, add.", slip="")), f"whole-01: links {a} 2 times"),
        ("a repeat between the prose and a why block",
         plant(w, f"The sum from {a}.\n\n```why\nask: Why?\nbecause: As {a} showed.\n```"),
         f"whole-01: links {a} 2 times"),
        ("a pending lesson that links each lesson once", plant(w, f"The sum from {a}.", {w}),
         "whole-01 is in LINKS_PENDING, but links each lesson once"),
    ]
    ok = True
    for name, problems in greens:
        print(f"{'ok  ' if not problems else 'FAIL'} {name} is accepted" + (f": {problems[:2]}" if problems else ""))
        ok = ok and not problems
    red = 0
    for name, problems, why in plants:
        hit = [x for x in problems if why in x]
        print(f"{'ok  ' if hit else 'FAIL'} {name}" + (f"\n       -> {hit[0]}" if hit else f": {problems[:2]}"))
        red += bool(hit)
    print(f"{red}/{len(plants)} link controls red as planted")
    return ok and red == len(plants)


VOICE_SPAN = re.compile(r'<voice v="([^"]*)">(.*?)</voice>', re.S)        # check.py's, for the plain voice's cast
LORE_KINDS = ("character", "place", "object", "age", "event")   # an event: a plot point, under the cast rule
LORE_VERBS = ("lives_in", "located_in", "works_with", "keeps", "made", "passes_to", "before")


def load_lore(root):
    """(entity lines, edge lines) from lore/ENTITIES and lore/EDGES, as (line number, fields)."""
    out = []
    for name in ("ENTITIES", "EDGES"):
        path = os.path.join(root, "lore", name)
        rows = []
        if os.path.exists(path):
            for n, line in enumerate(open(path, encoding="utf-8"), 1):
                if line.strip() and not line.lstrip().startswith("#"):
                    rows.append((n, [p.strip() for p in line.split("|")]))
        out.append(rows)
    return out


def check_lore(entities, edges, lessons, graph):
    """Problems, and graph["lore"] (lore/WORLD.md's files). A lesson's front matter names who appears
    in it: cast: (characters the story leans on) and walk-ons: (parts that stand alone), each a comma
    list. A cast: character's home lesson is the lesson itself or among its prerequisites, taken
    transitively, so every route to the lesson meets them first (abacus #5227); a walk-on's standing
    alone is the non-author read's to check. A cameo is an appearance outside the character's home
    course; --json gives each its home, for the page's link back."""
    bad, ents = [], {}
    for n, f in entities:
        if len(f) != 4 or not all(f):
            bad.append(f"lore/ENTITIES:{n}: expected 'kind | name | home | summary'")
            continue
        kind, name, home, summary = f
        if kind not in LORE_KINDS:
            bad.append(f"lore/ENTITIES:{n}: kind '{kind}' is not one of {' '.join(LORE_KINDS)}")
        if name in ents:
            bad.append(f"lore/ENTITIES:{n}: '{name}' is given twice")
        if home != "world" and home not in graph["lessons"]:
            bad.append(f"lore/ENTITIES:{n}: '{name}' lives in '{home}', which is not a lesson (or world)")
        ents[name] = {"kind": kind, "home": home, "summary": summary}
    rels = []
    for n, f in edges:
        if len(f) != 3 or not all(f):
            bad.append(f"lore/EDGES:{n}: expected 'from | verb | to'")
            continue
        a, verb, b = f
        if verb not in LORE_VERBS:
            bad.append(f"lore/EDGES:{n}: verb '{verb}' is not one of {' '.join(LORE_VERBS)}")
        for end in (a, b):
            if end not in ents:
                bad.append(f"lore/EDGES:{n}: '{end}' is not an entity")
        rels.append({"from": a, "verb": verb, "to": b})
    # Every lesson's prerequisites, transitively.
    before = {}

    def reach(lid, seen=None):
        if lid in before:
            return before[lid]
        out = set()
        for d in all_needs(graph["lessons"].get(lid, {})):
            out.add(d)
            out |= reach(d)
        before[lid] = out
        return out
    course_of = {l: cid for cid, c in graph.get("courses", {}).items() for u in c["units"] for l in u["lessons"]}
    appear, cameos = {}, []
    for lid, (meta, text) in lessons.items():
        cast = [x.strip() for x in meta.get("cast", "").split(",") if x.strip()]
        walk = [x.strip() for x in meta.get("walk-ons", "").split(",") if x.strip()]
        if not cast and not walk:
            continue
        appear[lid] = {"cast": cast, "walk_ons": walk}
        # With voices (docs/proposals/voices.md), the cast belongs to the story voice: the plain reading, the shared
        # text with the plain spans, names no one.
        if "plain" in meta.get("voices", "").split():
            plain = VOICE_SPAN.sub(lambda m: m.group(2) if m.group(1) == "plain" else "", text.split("\n---", 1)[-1])
            for who in cast + walk:
                if re.search(rf"\b{re.escape(who)}\b", plain):
                    bad.append(f"{lid}: the plain voice names '{who}'; the cast belongs to the story voice")
        for who in cast + walk:
            if who not in ents:
                bad.append(f"{lid}: '{who}' appears, but is not in lore/ENTITIES")
                continue
            home = ents[who]["home"]
            if who in cast:
                if home == "world":
                    bad.append(f"{lid}: '{who}' is cast:, but no lesson introduces them; make them a walk-on")
                elif home != lid and home not in reach(lid):
                    bad.append(f"{lid}: '{who}' is cast:, but their home {home} is not among its prerequisites")
            if home not in ("world", lid) and course_of.get(home) != course_of.get(lid):
                cameos.append({"lesson": lid, "name": who, "home": home, "home_course": course_of.get(home)})
    bad += check_doors(ents, lessons, graph, reach)
    graph["lore"] = {"entities": ents, "edges": rels, "appearances": appear, "cameos": cameos}
    return bad


def opening_story(text):
    """A lesson's opening (after the front matter and title, before its first ## heading), in its story voice."""
    body = text.split("\n---", 1)[-1]
    opening = re.split(r"^## ", body, maxsplit=1, flags=re.M)[0]
    return VOICE_SPAN.sub(lambda m: m.group(2) if m.group(1) == "story" else "", opening)


def check_doors(ents, lessons, graph, reach):
    """Rule 4 of lore/WORLD.md on every door (routes, ruled 2026-10-11, abacus #6967). A learner can enter a unit at
    its first lesson, or, on an open route, at a side door: a lesson whose prerequisites leave out an earlier lesson
    of its unit. Each such lesson with a story voice names where we are, a lore place or age, in its story opening,
    so a learner who starts there is not lost. --json marks each side door (side_door: true) for the map."""
    bad = []
    where = [n for n, e in ents.items() if e["kind"] in ("place", "age")]
    for cid, c in sorted(graph.get("courses", {}).items()):
        for u in c["units"]:
            ls = [l for l in u["lessons"] if l in lessons]
            for i, lid in enumerate(ls):
                left_out = [e for e in ls[:i] if e not in reach(lid)]
                if left_out:
                    graph["lessons"][lid]["side_door"] = True
                if (i and not left_out) or "story" not in lessons[lid][0].get("voices", "").split():
                    continue
                story = opening_story(lessons[lid][1])
                named = [n for n in where if re.search(r"(?i)\b" + re.escape(re.sub(r"^the ", "", n)) + r"\b", story)]
                if not named:
                    door = "its unit's first lesson" if not i else f"a side door, open before {', '.join(left_out)}"
                    bad.append(f"{lid}: a learner can start here ({door}), but its story opening names no lore place "
                               f"or age; say where we are (lore/WORLD.md rule 4)")
    return bad


def selftest_lore(entities, edges, lessons, graph):
    """Each planted lore fault must be refused, and for its own reason."""
    first = sorted(l for l in lessons if l != "start-01")[0]
    meta, text = lessons[first]
    plants = [
        ("an entity of no known kind", entities + [(99, ["dragon", "Zed", "world", "x"])], edges, lessons,
         "kind 'dragon'"),
        ("an edge with an unknown verb", entities, edges + [(99, ["Maren", "rules", "Thornwick"])], lessons,
         "verb 'rules'"),
        ("an edge to no entity", entities, edges + [(99, ["Maren", "lives_in", "Nowhere"])], lessons,
         "'Nowhere' is not an entity"),
        ("a cast name not in the lore", entities, edges, {**lessons, first: ({**meta, "cast": "Nobody"}, text)},
         "'Nobody' appears, but is not in lore/ENTITIES"),
        ("a cast character whose home is not on every route", entities, edges,
         {**lessons, "rpn-01": ({**lessons["rpn-01"][0], "cast": "Maren"}, lessons["rpn-01"][1])},
         "rpn-01: 'Maren' is cast:, but their home start-01 is not among its prerequisites"),
        ("a cast entity no lesson introduces", entities, edges,
         {**lessons, first: ({**meta, "cast": "Thornwick"}, text)}, "'Thornwick' is cast:, but no lesson introduces them"),
    ]
    # A plain voice that names its cast: whole-01 (story and plain since pre-algebra unit 1), with Tobin written
    # into one of its plain spans.
    anchor = '<voice v="plain">A store holds 742 loaves'
    if "whole-01" in lessons and lessons["whole-01"][1].count(anchor) == 1:
        wm, wt = lessons["whole-01"]
        plants.append(("a plain voice that names the cast", entities, edges,
                       {**lessons, "whole-01": (wm, wt.replace(anchor, '<voice v="plain">Tobin\'s store holds 742 loaves'))},
                       "whole-01: the plain voice names 'Tobin'"))
    else:
        print("FAIL no whole-01 plain span to plant the plain-voice fault in")
        return False
    # Routes (abacus #7120): an event under the cast rule, and rule 4 on every door. neg-01 opens unit 4 naming only
    # the mill; frac-03 is pre-algebra's one voiced side door (open before frac-02).
    ev = (98, ["event", "the mill wheel broke", "whole-02", "A plot point, planted"])
    late = next((l for l in sorted(lessons) if "whole-02" in graph_reach(graph, l)), None)
    plants.append(("an event leaned on before its home", entities + [ev], edges,
                   {**lessons, "whole-01": ({**lessons["whole-01"][0], "cast": "Hesk, Tobin, the mill wheel broke"},
                                            lessons["whole-01"][1])},
                   "whole-01: 'the mill wheel broke' is cast:, but their home whole-02 is not among its prerequisites"))
    nm, nt = lessons["neg-01"]
    pond = '<voice v="story">In winter, Hesk keeps a thermometer by the mill pond.</voice>'
    plants.append(("a unit's first lesson that says nowhere", entities, edges,
                   {**lessons, "neg-01": (nm, nt.replace(pond, '<voice v="story">In winter, Hesk keeps a thermometer by a pond.</voice>'))},
                   "neg-01: a learner can start here (its unit's first lesson)"))
    fm, ft = lessons["frac-03"]
    place3 = "a customer from across Thornwick buys"
    if ft.count(place3) != 1:
        print("FAIL frac-03's opening has no 'from across Thornwick' to take out")
        return False
    plants.append(("a side door that says nowhere", entities, edges,
                   {**lessons, "frac-03": (fm, ft.replace(place3, "a customer buys"))},
                   "frac-03: a learner can start here (a side door, open before frac-02)"))
    greens = [("an event leaned on after its home", entities + [ev], edges,
               {**lessons, late: ({**lessons[late][0], "cast": ", ".join(x for x in [lessons[late][0].get("cast", ""),
                                  "the mill wheel broke"] if x)}, lessons[late][1])} if late else lessons)]
    ok = bool(late)
    for gname, en, ed, ls in greens:
        problems = check_lore(en, ed, ls, json.loads(json.dumps(graph)))
        print(f"{'ok  ' if not problems else 'FAIL'} {gname} is accepted" + (f": {problems[:2]}" if problems else ""))
        ok = ok and not problems
    g2 = json.loads(json.dumps(graph))
    problems = check_lore(entities, edges, lessons, g2)
    plain_doors = sorted(l for l, v in g2["lessons"].items() if v.get("side_door") and "voices" not in lessons[l][0])
    quiet = not problems and "rpn-03" in plain_doors and g2["lessons"]["frac-03"].get("side_door")
    print(f"{'ok  ' if quiet else 'FAIL'} plain side doors are marked and left alone: {plain_doors}" +
          (f": {problems[:2]}" if problems else ""))
    ok = ok and quiet
    red = 0
    for pname, en, ed, ls, why in plants:
        problems = check_lore(en, ed, ls, json.loads(json.dumps(graph)))
        hit = [p for p in problems if why in p]
        print(f"{'ok  ' if hit else 'FAIL'} {pname}" + (f"\n       -> {hit[0]}" if hit else f": {problems[:2]}"))
        red += bool(hit)
    print(f"{red}/{len(plants)} lore controls red as planted")
    return ok and red == len(plants)


def graph_reach(graph, lid, seen=None):
    """A lesson's prerequisites, transitively (for the selftest's choice of a lesson after another)."""
    out = set()
    for d in all_needs(graph["lessons"].get(lid, {})):
        out.add(d)
        out |= graph_reach(graph, d)
    return out


def selftest_placement(placement_texts, graph):
    """Each planted placement fault must be refused, and for its own reason."""
    if "algebra-to-calculus" not in placement_texts:
        print("FAIL no placement/algebra-to-calculus to plant faults in")
        return False
    t = placement_texts["algebra-to-calculus"]
    plants = [
        ("an item testing what its own unit teaches", t.replace("topics: power-rule\n", "topics: integral\n", 1),
         "tests 'integral', taught in unit 12"),
        ("a unit left with one item", re.sub(r"```item U5B\n.*?```\n", "", t, count=1, flags=re.S),
         "unit 5 has 1 items"),
        ("an item placing a unit the course lacks", t.replace("places: 12\n", "places: 99\n", 1),
         "places unit '99', not a unit"),
    ]
    red = 0
    for pname, text, why in plants:
        g = json.loads(json.dumps(graph))
        problems = check_placement({"algebra-to-calculus": text}, g) if text != t else ["(the plant did not apply)"]
        hit = [p for p in problems if why in p]
        print(f"{'ok  ' if hit else 'FAIL'} {pname}" + (f"\n       -> {hit[0]}" if hit else f": {problems[:2]}"))
        red += bool(hit)
    print(f"{red}/{len(plants)} placement controls red as planted")
    return red == len(plants)


def main():
    topics_text, lessons = load(ROOT)
    if "--selftest" in sys.argv:
        ok = selftest(topics_text, lessons)
        g = check(topics_text, lessons)[1]
        ok = selftest_courses(load_courses(ROOT), g) and ok
        g["courses"] = check_courses(load_courses(ROOT), g)[1]
        ok = selftest_placement(load_placement(ROOT), g) and ok
        ok = selftest_lore(*load_lore(ROOT), lessons, g) and ok
        ok = selftest_tools(lessons, g) and ok
        ok = selftest_review(lessons, load_placement(ROOT), g) and ok
        ok = selftest_routes(lessons, g) and ok
        ok = selftest_links(lessons) and ok
        return 0 if ok else 1
    bad, graph = check(topics_text, lessons)
    cbad, graph["courses"] = check_courses(load_courses(ROOT), graph)
    bad += cbad
    bad += check_placement(load_placement(ROOT), graph)
    bad += check_lore(*load_lore(ROOT), lessons, graph)
    bad += check_tools(lessons, graph)
    bad += check_review(lessons, load_placement(ROOT), graph)
    bad += route_data(lessons, graph)
    lbad, pending = check_links(lessons)
    bad += lbad
    if "--json" in sys.argv:
        print(json.dumps(graph, ensure_ascii=False, indent=1))
    for b in bad:
        print(f"GRAPH {b}", file=sys.stderr)
    edges = sum(len(v["needs"]) for v in graph["lessons"].values())
    listed = sum(len(u["lessons"]) for c in graph["courses"].values() for u in c["units"])
    print(f"graph: {len(graph['topics'])} topics, {len(graph['lessons'])}/{len(lessons)} lessons, "
          f"{edges} lesson links, {len(graph['courses'])} courses ({listed} lessons listed), {len(bad)} problems; "
          f"{sum(pending.values())} repeated links in {len(pending)} lessons on LINKS_PENDING; "
          f"units closing on their lessons until their checkpoint is written: {', '.join(interim_units(graph)) or 'none'}",
          file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
