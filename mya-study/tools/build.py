"""Build mya-study/index.html from the practice-problem markdown and flashcard files.

Usage:  python tools/build.py            (run from anywhere; paths are relative to mya-study/)

Each group needs a practice file (`**N.** stem`, four `- A.`..`- D.` options, then
`## Answer Key` with `**N. X.** explanation`) and a Quizlet flashcard file
(`term\\wd\\definition\\ww\\...`). Reference-dropdown content lives in tools/ref.json.

Groups may omit flashcards (cards=None). A file with `- A.` options is parsed as multiple
choice either way; open-ended groups (no options) use `**N.** stem` with no options, and
`**N.**` on its own line in the Answer Key followed by the worked solution. Math is KaTeX:
\\( inline \\) and $$ display $$ (single $ is left alone so dollar amounts stay plain text).
"""
import json, re, html, subprocess, datetime

def added_date(rel):
    """Date (YYYY-MM-DD) the practice file was first committed; today if not committed yet."""
    try:
        out = subprocess.run(["git", "log", "--follow", "--diff-filter=A", "--format=%as", "--", rel],
                             cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        out = []
    return out[-1] if out else datetime.date.today().isoformat()
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"

SUBJECTS = [("chem", "Chemistry"), ("psych", "Psychology"), ("chem2", "Chem Archive"), ("calc", "Calc")]
SUBJ = dict(SUBJECTS)
GROUPS = [
    # id (permanent, used in links #set=ID; never reuse or renumber), subject, slug, tab name, practice file, flashcard file, Quizlet URL
    (1, "chem", "7-8", "Lectures 7–8", "chem/Lectures_7-8_Practice_Problems.md", "chem/flashcards/Lectures_7-8_Flashcards.txt",
     "https://quizlet.com/1167794903/mya-chem-lectures-7-8-flash-cards/"),
    (2, "chem", "9-10", "Lectures 9–10", "chem/Lectures_9-10_Practice_Problems.md", "chem/flashcards/Lectures_9-10_Flashcards.txt",
     "https://quizlet.com/1226874419/mya-chem-lectures-9-10-flash-cards/"),
    (3, "chem", "11", "Lecture 11", "chem/Lecture_11_Practice_Problems.md", "chem/flashcards/Lecture_11_Flashcards.txt",
     "https://quizlet.com/1226999150/mya-chem-lecture-11-flash-cards/"),
    (4, "chem", "ch12", "Chapter 12", "chem/Chapter_12_Practice_Problems.md", "chem/flashcards/Chapter_12_Flashcards.txt",
     "https://quizlet.com/1227000035/mya-chem-chapter-12-flash-cards/"),
    (5, "chem", "ch13", "Chapter 13", "chem/Chapter_13_Practice_Problems.md", "chem/flashcards/Chapter_13_Flashcards.txt",
     "https://quizlet.com/1227000552/mya-chem-chapter-13-flash-cards/"),
    (6, "chem", "8-9", "Lectures 8–9", "chem/Lectures_8-9_Practice_Problems.md", "chem/flashcards/Lectures_8-9_Flashcards.txt",
     "https://quizlet.com/1227360162/mya-chem-lectures-8-9-flash-cards"),
    (7, "chem", "12-13", "Lectures 12–13", "chem/Lectures_12-13_Practice_Problems.md", None, None),
    (8, "chem", "14-15", "Lectures 14–15", "chem/Lectures_14-15_Practice_Problems.md", None, None),
    (9, "chem", "16-17", "Lectures 16–17", "chem/Lectures_16-17_Practice_Problems.md", None, None),
    (10, "chem", "12-17", "Lectures 12–17", "chem/Lectures_12-17_Practice_Exam.md", None, None),
    (11, "chem", "mixed", "Mixed Review", "chem/Chem_Mixed_Review_Exam.md", None, None),
    (12, "chem", "concept", "Concept Review", "chem/Chem_Concept_Review_Exam.md", None, None),
    (25, "chem", "final-l1-8", "Final Exam Review L1–8", "chem/Final_Exam_Review_L1-8_Practice_Exam.md", None, None),
    (26, "chem", "lec1", "Lecture 1", "chem/Lecture_1_Practice_Exam.md", None, None),
    (27, "chem", "lec2", "Lecture 2", "chem/Lecture_2_Practice_Exam.md", None, None),
    (28, "chem", "lec3", "Lecture 3", "chem/Lecture_3_Practice_Exam.md", None, None),
    (29, "chem", "lec4", "Lecture 4", "chem/Lecture_4_Practice_Exam.md", None, None),
    (30, "chem", "lec5", "Lecture 5", "chem/Lecture_5_Practice_Exam.md", None, None),
    (31, "chem", "lec6", "Lecture 6", "chem/Lecture_6_Practice_Exam.md", None, None),
    (32, "chem", "lec7", "Lecture 7", "chem/Lecture_7_Practice_Exam.md", None, None),
    (33, "chem", "lec8", "Lecture 8", "chem/Lecture_8_Practice_Exam.md", None, None),
    (34, "chem", "lec9", "Lecture 9", "chem/Lecture_9_Practice_Exam.md", None, None),
    (35, "chem", "lec10", "Lecture 10", "chem/Lecture_10_Practice_Exam.md", None, None),
    (36, "chem", "lec11", "Lecture 11", "chem/Lecture_11_Practice_Exam.md", None, None),
    (37, "chem", "lec12", "Lecture 12", "chem/Lecture_12_Practice_Exam.md", None, None),
    (38, "chem", "lec13", "Lecture 13", "chem/Lecture_13_Practice_Exam.md", None, None),
    (39, "chem", "lec14", "Lecture 14", "chem/Lecture_14_Practice_Exam.md", None, None),
    (40, "chem", "lec15", "Lecture 15", "chem/Lecture_15_Practice_Exam.md", None, None),
    (41, "chem", "lec16", "Lecture 16", "chem/Lecture_16_Practice_Exam.md", None, None),
    (42, "chem", "lec17", "Lecture 17", "chem/Lecture_17_Practice_Exam.md", None, None),
    (43, "chem", "lec18", "Lecture 18", "chem/Lecture_18_Practice_Exam.md", None, None),
    (44, "chem", "lec19", "Lecture 19", "chem/Lecture_19_Practice_Exam.md", None, None),
    (45, "chem", "lec20", "Lecture 20", "chem/Lecture_20_Practice_Exam.md", None, None),
    (46, "chem", "lec21", "Lecture 21", "chem/Lecture_21_Practice_Exam.md", None, None),
    (47, "chem", "lec22", "Lecture 22", "chem/Lecture_22_Practice_Exam.md", None, None),
    (13, "psych", "psych-3-5", "Chapters 3–5", "psych/Psych_Ch3-5_Practice_Exam.md", "psych/flashcards/Psych_Ch3-5_Flashcards.txt",
     "https://quizlet.com/1230928513/"),
    (14, "psych", "psych-social", "Social Psych", "psych/Psych_Social_Practice_Exam.md", None,
     "https://quizlet.com/1240926044/mya-social-psych-flash-cards"),
    (15, "psych", "psych-errors", "Errors in Thinking", "psych/Psych_Errors_in_Thinking_Practice_Exam.md",
     "psych/flashcards/Psych_Errors_in_Thinking_Flashcards.txt",
     "https://quizlet.com/1241458810/mya-psych-errors-in-thinking-flash-cards/"),
    (16, "psych", "psych-mixed", "Mixed Review", "psych/Psych_Mixed_Review_Practice_Exam.md",
     "psych/flashcards/Psych_Mixed_Review_Flashcards.txt", "https://quizlet.com/1243384032/mya-psych-mixed-12426-flash-cards/"),
    (23, "psych", "psych-full", "Full Review", "psych/Psych_Full_Review_Practice_Exam.md", None, None),
    (17, "chem2", "l12", "Lecture 12", "chem/Lecture_12_Practice_Problems.md", "chem/flashcards/Lecture_12_Flashcards.txt",
     "https://quizlet.com/1235720323/mya-chem-lecture-12-flash-cards"),
    (18, "chem2", "l13", "Lecture 13", "chem/Lecture_13_Practice_Problems.md", "chem/flashcards/Lecture_13_Flashcards.txt",
     "https://quizlet.com/1235720659/mya-chem-lecture-13-flash-cards"),
    (19, "chem2", "l14", "Lecture 14", "chem/Lecture_14_Practice_Problems.md", "chem/flashcards/Lecture_14_Flashcards.txt",
     "https://quizlet.com/1235720913/mya-chem-lecture-14-flash-cards"),
    (20, "chem2", "l15", "Lecture 15", "chem/Lecture_15_Practice_Problems.md", "chem/flashcards/Lecture_15_Flashcards.txt",
     "https://quizlet.com/1235721240/mya-chem-lecture-15-flash-cards"),
    (21, "calc", "opt", "Optimization", "calc/Optimization_Practice_Problems.md", None, None),
    (22, "calc", "rr", "Related Rates", "calc/Related_Rates_Practice_Problems.md", None, None),
    (24, "calc", "rr-opt-final", "Final: Rates + Opt", "calc/Final_Review_Related_Rates_Optimization_Practice_Problems.md", None, None),
]

# Built-in flashcard pages (tools/flashcards.html), one page per deck, linked from the owning set's exam page.
# Only the sets listed here get them. Deck id = page name cards/<id>.html and the localStorage key; never rename.
# Source: plain text, one card per line, "Term - definition" (the first " - " separates them).
DECKS = {
    "psych-full": [
        ("psych-full-personality", "Personality", "psych/flashcards/Psych_Full_Review_Personality_Flashcards.txt"),
        ("psych-full-errors", "Errors in Thinking", "psych/flashcards/Psych_Full_Review_Errors_Flashcards.txt"),
        ("psych-full-social", "Social Psychology", "psych/flashcards/Psych_Full_Review_Social_Flashcards.txt"),
        ("psych-full-disorders", "Disorders, Learning, Memory & Therapy", "psych/flashcards/Psych_Full_Review_Disorders_Flashcards.txt"),
    ],
}

# Combined decks: several DECKS sources joined in the order given (never shuffled), optionally filtered.
# They have no owning exam; they are listed in the launcher's Flashcards view and link back to it.
# (deck id, name, subtitle, subject, [source deck ids], keep: "cases-last" | "no-cases", date added)
FULL_REVIEW_PARTS = ["psych-full-errors", "psych-full-social", "psych-full-personality", "psych-full-disorders"]
FULL_REVIEW_TOPICS = "Errors in Thinking · Social Psychology · Personality · Disorders, Learning, Memory & Therapy"
COMBOS = [
    ("psych-full-all", "Full Review: all cards", FULL_REVIEW_TOPICS, "psych",
     FULL_REVIEW_PARTS, "cases-last", "2026-12-08"),
    ("psych-full-terms", "Full Review: no case studies", FULL_REVIEW_TOPICS, "psych",
     FULL_REVIEW_PARTS, "no-cases", "2026-12-08"),
]

# Case studies: a named study, experiment or real case. Terms with a year in them or the word "study" count,
# except the concepts below that only carry a citation; the named cases below count too.
CASE_NOT = {"Positive illusions (Taylor & Brown, 1988)", "Recognition heuristic (Goldstein & Gigerenzer, 2002)",
            "Generic parts technique (McCaffrey, 2012)"}
CASE_ALSO = {"Steve problem", "Flood vs. earthquake", "Disease problem", "Theater season tickets", "Lemon juice robber",
             "Milgram's variations", "Kitty Genovese", "Genain quadruplets", "Farmer from Song", "Ring of Gyges",
             "Pavlov's dogs", "Skinner box", "Corpus callosum finding", "Asch independence",
             "Reducing conformity in Asch", "Why wallets came back"}

def is_case(term):
    if term in CASE_NOT: return False
    return term in CASE_ALSO or bool(re.search(r"\b(1[89]|20)\d\d\b|\b[Ss]tudy\b", term))

def card_id(term):
    """Stable card id from the term, so stars and progress survive reordering and definition edits."""
    return re.sub(r"[^a-z0-9]+", "-", term.lower()).strip("-")

def parse_deck(path):
    cards = []
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        assert " - " in line, (path.name, i, "missing ' - ' separator")
        t, d = (x.strip() for x in line.split(" - ", 1))
        assert t and d, (path.name, i, "empty term or definition")
        cards.append({"id": card_id(t), "t": t, "d": d})
    ids = [c["id"] for c in cards]
    assert len(set(ids)) == len(ids), (path.name, "duplicate terms", sorted({x for x in ids if ids.count(x) > 1}))
    return cards

def theme_css(tpl):
    """The colour variables (light/dark) from the main page, so deck pages match it exactly."""
    m = re.search(r"<style>\n(:root\{.*?)\*\{box-sizing:border-box\}", tpl, re.S)
    assert m, "theme block not found in template.html"
    return m.group(1)

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", lambda m: f"<a class='figa' href='{m.group(2)}' target='_blank' rel='noopener'><img class='fig' src='{m.group(2)}' alt='{m.group(1)}' loading='lazy'></a>", s)
    return s

def block(lines):
    """Render a small markdown fragment: paragraphs, bullet lists, tables."""
    out, i = [], 0
    lines = [l.rstrip() for l in lines]
    while i < len(lines):
        l = lines[i]
        if not l.strip() or l.strip() == "---":
            i += 1; continue
        if l.lstrip().startswith("|"):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            t = "<table>"
            for r, row in enumerate(rows):
                tag = "th" if r == 0 else "td"
                t += "<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in row) + "</tr>"
            out.append(t + "</table>"); continue
        if re.match(r"\s*[-*] ", l):
            items = []
            while i < len(lines) and re.match(r"\s*[-*] ", lines[i]):
                items.append(inline(re.sub(r"^\s*[-*] ", "", lines[i]))); i += 1
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"); continue
        if l.startswith("#"):
            out.append(f"<p class='sub'>{inline(l.lstrip('#').strip())}</p>"); i += 1; continue
        para = []
        while i < len(lines) and lines[i].strip() and not lines[i].lstrip().startswith(("|", "- ", "* ", "#")):
            para.append(lines[i].strip()); i += 1
        out.append("<p>" + inline(" ".join(para)) + "</p>")
    return "".join(out)

MEMO = re.compile(r"^#+\s*Must Memorize", re.I)

def split_memo(text):
    """Lines after a '## Must Memorize' heading (placed after the answer key) become the end-of-set list."""
    m = next((i for i, l in enumerate(text) if MEMO.match(l)), None)
    return (text, []) if m is None else (text[:m], text[m + 1:])

QSTART = re.compile(r"^\*\*(\d+)\.\*\*\s*(.*)$")
OPT = re.compile(r"^\s*[-*]?\s*\(?([A-E])[.)]\s+(.*)$")
ANS = re.compile(r"^\*\*(\d+)\.\s*\(?([A-E])\)?[.:]?\*\*\s*(.*)$")

def parse(path):
    text, _ = split_memo(path.read_text(encoding="utf-8").splitlines())
    k = next(i for i, l in enumerate(text) if re.match(r"^#+\s*Answer Key", l))
    body, key = text[:k], text[k + 1:]
    sections, cur, q = [], None, None
    for l in body[1:]:
        m = QSTART.match(l)
        if l.startswith("## "):
            cur = {"title": l[3:].strip(), "qs": []}; sections.append(cur); q = None; continue
        if m:
            if cur is None:
                cur = {"title": "", "qs": []}; sections.append(cur)
            q = {"n": int(m.group(1)), "stem": [m.group(2)], "opts": {}}; cur["qs"].append(q); continue
        if q is None:
            continue
        om = OPT.match(l)
        if om:
            q["opts"][om.group(1)] = om.group(2).strip(); continue
        if not q["opts"]:
            q["stem"].append(l)
    answers, last = {}, None
    for l in key:
        m = ANS.match(l)
        if m:
            last = int(m.group(1)); answers[last] = [m.group(2), [m.group(3)]]
        elif last and l.strip() and not l.startswith("#"):
            answers[last][1].append(l)
    out, seen = [], set()
    for s in sections:
        m = re.search(r"\b(Chapter|Lecture)\s+(\d+)", s["title"])
        tag = (("Ch " if m.group(1) == "Chapter" else "L ") + m.group(2)) if m else ""
        qs = []
        for q in s["qs"]:
            L = "".join(sorted(q["opts"]))  # four (A-D) or five (A-E) options
            assert L in ("ABCD", "ABCDE"), (path.name, q["n"], L)
            assert q["n"] not in seen, (path.name, "duplicate number", q["n"]); seen.add(q["n"])
            a, exp = answers[q["n"]]
            qs.append({"n": q["n"], "stem": block(q["stem"]),
                       "opts": [[x, inline(q["opts"][x])] for x in L],
                       "ans": a, "exp": block(exp), "tag": tag})
        if qs: out.append({"title": s["title"], "qs": qs})
    assert set(answers) == seen, (path.name, "answer key mismatch", sorted(set(answers) ^ seen))
    if len({q["tag"] for sec in out for q in sec["qs"]}) < 2:
        for sec in out:
            for q in sec["qs"]: q["tag"] = ""
    return out

OANS = re.compile(r"^\*\*(\d+)\.\*\*\s*(.*)$")

def parse_open(path):
    """Open-ended set: stems with no options; the answer key holds a worked solution per question."""
    text, _ = split_memo(path.read_text(encoding="utf-8").splitlines())
    k = next(i for i, l in enumerate(text) if re.match(r"^#+\s*Answer Key", l))
    body, key = text[:k], text[k + 1:]
    sections, cur, q = [], None, None
    for l in body[1:]:
        m = QSTART.match(l)
        if l.startswith("## "):
            cur = {"title": l[3:].strip(), "qs": []}; sections.append(cur); q = None; continue
        if m:
            if cur is None:
                cur = {"title": "", "qs": []}; sections.append(cur)
            q = {"n": int(m.group(1)), "stem": [m.group(2)]}; cur["qs"].append(q); continue
        if q is not None:
            q["stem"].append(l)
    sols, last = {}, None
    for l in key:
        m = OANS.match(l)
        if m:
            last = int(m.group(1)); sols[last] = [m.group(2)]
        elif last:
            sols[last].append(l)
    out, seen = [], set()
    for s in sections:
        qs = []
        for q in s["qs"]:
            assert q["n"] not in seen, (path.name, "duplicate number", q["n"]); seen.add(q["n"])
            qs.append({"n": q["n"], "open": True, "stem": block(q["stem"]), "opts": [],
                       "ans": "R", "exp": block(sols[q["n"]]), "tag": ""})
        if qs: out.append({"title": s["title"], "qs": qs})
    assert set(sols) == seen, (path.name, "answer key mismatch", sorted(set(sols) ^ seen))
    return out

def main():
    ref = json.loads((TOOLS / "ref.json").read_text(encoding="utf-8"))
    data = []
    assert len({g[0] for g in GROUPS}) == len(GROUPS), "duplicate set id"
    for sid, subject, slug, name, exam, cards, quizlet in GROUPS:
        if not (ROOT / exam).exists() or (cards and not (ROOT / cards).exists()):
            print(f"SKIP {slug}: missing {exam if not (ROOT / exam).exists() else cards}"); continue
        mcq = bool(cards) or re.search(r"^\s*-\s*A\.\s", (ROOT / exam).read_text(encoding="utf-8"), re.M)
        secs = parse(ROOT / exam) if mcq else parse_open(ROOT / exam)
        n = sum(len(s["qs"]) for s in secs)
        ncards = 0
        if cards:
            card_text = (ROOT / cards).read_text(encoding="utf-8")
            ncards = len(card_text.split("\\ww\\"))
            assert card_text.count("\\wd\\") == ncards, (cards, "separator mismatch")
        decks = []
        for did, dname, dpath in DECKS.get(slug, []):
            decks.append({"id": did, "name": dname, "cards": parse_deck(ROOT / dpath), "href": f"cards/{did}.html", "path": dpath})
        memo = block(split_memo((ROOT / exam).read_text(encoding="utf-8").splitlines())[1])
        lines = (ROOT / exam).read_text(encoding="utf-8").splitlines()
        stop = next((i for i, l in enumerate(lines) if l.startswith("## ")), 0)
        pre = [l for l in lines[1:stop] if l.strip() or True]
        first = next((i for i, l in enumerate(pre) if l.strip()), None)
        # opt-in: a preamble that starts with a "**Summary**" line becomes the Lecture summary card
        summary = block(pre[first + 1:]) if first is not None and pre[first].strip() == "**Summary**" else ""
        r = ref.get(slug, {})
        data.append({"id": sid, "subject": subject, "slug": slug, "name": name, "title": r.get("subtitle", ""), "date": added_date(exam),
                     "intro": r.get("ref_html", ""), "sections": secs, **({"memo": memo} if memo else {}), **({"summary": summary} if summary else {}), "count": n, "cards": ncards, "quizlet": quizlet,
                     **({"decks": [{"name": d["name"], "href": d["href"], "count": len(d["cards"])} for d in decks]} if decks else {}),
                     "_decks": decks,
                     **({"open": True} if not mcq else {})})
        print(f"{subject:6} {slug:10} {n:3} questions {ncards:4} cards")
    tpl_main = (TOOLS / "template.html").read_text(encoding="utf-8")
    write_decks(data, tpl_main)
    browse = [{"id": d["id"], "name": d["name"], "sub": f"{g['name']} · {SUBJ[g['subject']]}", "subject": g["subject"],
               "count": len(d["cards"]), "href": d["href"], "date": added_date(d["path"]), "set": g["id"], "n": i % 6 + 1}
              for i, g in enumerate(data) for d in g["_decks"]]
    browse += write_combos(data, tpl_main)
    for g in data:
        del g["_decks"]
    present = {g["subject"] for g in data}
    payload = {"subjects": [{"id": i, "name": nm} for i, nm in SUBJECTS if i in present], "groups": data, "decks": browse}
    tpl = (TOOLS / "template.html").read_text(encoding="utf-8")
    assert tpl.count("/*__DATA__*/null") == 1
    (ROOT / "index.html").write_text(
        tpl.replace("/*__DATA__*/null", json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")), encoding="utf-8")
    print("wrote index.html")
    write_wiki(data, tpl)

def write_wiki(data, tpl_main):
    """wiki.html: help articles and the troubleshooting helper. Gets the theme and a short list of the sets."""
    tpl = (TOOLS / "wiki.html").read_text(encoding="utf-8")
    assert tpl.count("/*__SITE__*/null") == 1 and tpl.count("/*__THEME__*/") == 1
    names, order = dict(SUBJECTS), [i for i, _ in SUBJECTS]
    sets = [{"id": g["id"], "subjectName": names[g["subject"]], "name": g["name"], "title": g["title"], "count": g["count"],
             "quizlet": bool(g["quizlet"]), "decks": g.get("decks", []), "open": bool(g.get("open"))}
            for g in sorted(data, key=lambda g: order.index(g["subject"]))]
    site = json.dumps({"sets": sets}, ensure_ascii=False).replace("</", "<\\/")
    (ROOT / "wiki.html").write_text(tpl.replace("/*__THEME__*/", theme_css(tpl_main)).replace("/*__SITE__*/null", site), encoding="utf-8")
    print("wrote wiki.html")

def deck_tpl(tpl_main):
    tpl = (TOOLS / "flashcards.html").read_text(encoding="utf-8")
    assert tpl.count("/*__DECK__*/null") == 1 and tpl.count("/*__THEME__*/") == 1
    return tpl.replace("/*__THEME__*/", theme_css(tpl_main))

def write_deck_page(tpl, deck):
    out = ROOT / "cards"
    out.mkdir(exist_ok=True)
    (out / f"{deck['id']}.html").write_text(
        tpl.replace("/*__DECK__*/null", json.dumps(deck, ensure_ascii=False).replace("</", "<\\/")), encoding="utf-8")
    print(f"       deck {deck['id']:24} {len(deck['cards']):4} cards -> cards/{deck['id']}.html")

def write_combos(data, tpl_main):
    """Combined decks (COMBOS): returns their entries for the launcher's Flashcards view."""
    tpl, src = deck_tpl(tpl_main), {d["id"]: d for g in data for d in g["_decks"]}
    taken = {d["id"] for d in src.values()}
    out = []
    for k, (did, name, sub, subject, parts, keep, date) in enumerate(COMBOS):
        assert did not in taken, ("deck id reused", did); taken.add(did)
        assert keep in ("cases-last", "no-cases"), (did, keep)
        terms, cases = [], []
        for part in parts:
            topic = src[part]["name"]
            for card in src[part]["cards"]:
                entry = {**card, "d": f"{topic} · {card['d']}"}
                if is_case(card["t"]):
                    cases.append({**entry, "case": True})
                else:
                    terms.append(entry)
        cards = terms + cases if keep == "cases-last" else terms
        ids = [c["id"] for c in cards]
        assert len(set(ids)) == len(ids), (did, "duplicate terms", sorted({x for x in ids if ids.count(x) > 1}))
        n = (len(data) + k) % 6 + 1
        write_deck_page(tpl, {"id": did, "title": name, "setName": "Psych Full Review", "backName": "Flashcards", "back": "../index.html#cards",
                              "backLabel": "flashcards", "color": [f"var(--g{n})", f"var(--g{n}-soft)"], "cards": cards})
        out.append({"id": did, "name": name, "sub": sub, "subject": subject, "count": len(cards),
                    "href": f"cards/{did}.html", "date": date, "set": None, "n": n})
    return out

def write_decks(data, tpl_main):
    tpl = deck_tpl(tpl_main)
    for i, g in enumerate(data):
        for d in g["_decks"]:
            n = i % 6 + 1  # same accent colour the set has on the main page
            write_deck_page(tpl, {"id": d["id"], "title": d["name"], "setName": g["name"], "back": f"../index.html#set={g['id']}",
                                  "backLabel": "practice exam", "color": [f"var(--g{n})", f"var(--g{n}-soft)"], "cards": d["cards"]})

if __name__ == "__main__":
    main()
