"""The index of the fix-pass returns: INDEX.tsv (one row a page), RUNS.tsv (one row a run) and README.md (a table by notebook).
Reads the run folders beside it (MANIFEST.tsv, pages/<cote>_scanNNN.tex, pages/<cote>_scanNNN/out, records) and, for whose
reading was taken at each place, engine/work/split/ALL_DECISIONS.tsv (from the texts, not from the letters).
   python -I -B build_index.py"""
import collections
import csv
import datetime
import hashlib
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = pathlib.Path(__file__).resolve().parent
ENG = pathlib.Path("C:/Users/user/Documents/reports_20261128_astra_lessons/engine")
TOR = HERE.parent / "text_of_record"
TAB = chr(9)
ASTRA = "GPT-6.2 Astra at reasoning effort max"
SOL = "GPT-6.2 Sol at reasoning effort max"


def tsv(p):
    return list(csv.DictReader(open(p, encoding="utf-8", newline=""), delimiter=TAB, quoting=csv.QUOTE_NONE)) if p.exists() else []


def lines(p):
    return [l for l in p.read_text(encoding="utf-8", errors="replace").split("\n") if l.strip()] if p.exists() else []


dec = collections.defaultdict(collections.Counter)
conf = collections.defaultdict(collections.Counter)
for r in tsv(ENG / "work/split/ALL_DECISIONS.tsv"):
    k = (r["run"], re.sub(r"^[A-Za-z0-9]+_", "", r["page"]))
    dec[k][r["who"]] += 1
    conf[k][r["confidence"]] += 1
filed = {}
for r in tsv(ENG / "returns/FILED_20261201.tsv"):
    filed[r["run"]] = r
rows, runs = [], []
for d in sorted(p for p in HERE.iterdir() if p.is_dir() and (p / "MANIFEST.tsv").exists()):
    run = d.name
    sol = run.startswith(("FIXS", "W"))
    model = SOL if sol else ASTRA
    f = filed.get(run, {})
    route = "local Codex" if "local Codex" in f.get("model", "") else "ChatGPT Work, over the web"
    back = f.get("final ZIP written (UTC)", "")
    m_ = re.search(r"(20[0-9]{6})T([0-9]{2})([0-9]{2})Z", back) or re.search(r"(20[0-9]{6})T([0-9]{2})([0-9]{2})Z", f.get("filed in", ""))
    if m_:
        back = "%s-%s-%s %s:%s" % (m_.group(1)[:4], m_.group(1)[4:6], m_.group(1)[6:], m_.group(2), m_.group(3))
    if run == "FIXW01":
        back = "2026-11-30 14:22"
    n = collections.Counter()
    man = {}
    for r in tsv(d / "MANIFEST.tsv"):
        man[r["page"]] = r
    for key in sorted(man, key=lambda k: (k.split("_scan")[0], int(k.split("_scan")[1]))):
        cote, scan = key.split("_scan")
        tex = d / "pages" / (key + ".tex")
        o = d / "pages" / key / "out"
        ch = tsv(o / "changes.tsv")
        changed = sum(1 for c in ch if " ".join((c.get("before") or "").split()) != " ".join((c.get("after") or "").split()))
        opn = sum(1 for c in ch if (c.get("choice") or "").strip() == "open")
        fl = max(0, len(lines(o / "flags.tsv")) - 1)
        k = (run, "%s_%s" % (cote, scan))
        who = dec.get(k, {})
        cf = conf.get(k, {})
        sha = hashlib.sha256(tex.read_bytes()).hexdigest()[:16] if tex.exists() else ""
        tor = TOR / "pages" / cote / ("%s_scan%s.tex" % (cote, scan))
        same = "same" if tor.exists() and tex.exists() and tor.read_text(encoding="utf-8").replace("\r\n", "\n") == tex.read_text(encoding="utf-8").replace("\r\n", "\n") else "differs"
        mod_ = man[key].get("model") or model
        run_ = man[key].get("run") or run
        if run.startswith("SPLIT"):
            back = (man[key].get("filed_utc") or "")[:16]
            route = "local Codex"
        rows.append([cote, scan, run_ if run.startswith("SPLIT") else run, mod_, route, back, len(ch), changed, who.get("ours", 0), who.get("the other", 0),
                     who.get("own", 0), who.get("own, the same as ours", 0), opn, cf.get("high", 0), cf.get("medium", 0), cf.get("low", 0), fl, sha, same,
                     "%s/pages/%s.tex" % (run, key)])
        n["pages"] += 1
        n["places"] += len(ch)
        n["changed"] += changed
        n["open"] += opn
        n["flags"] += fl
    cotes = sorted({k.split("_scan")[0] for k in man})
    runs.append([run, model, route, back, " ".join(cotes), n["pages"], n["places"], n["changed"], n["open"], n["flags"]])
rows.sort(key=lambda r: (re.sub(r"\D.*", "", r[0]).zfill(4), r[0], int(r[1]), r[2]))
head = ["cote", "scan", "run", "model and effort", "route", "returned (UTC)", "places decided", "places changed", "our text kept", "the other project's reading taken",
        "own reading", "own reading, same as ours", "left open", "confidence high", "medium", "low", "flags (cannot hold by the sense)", "sha256 of the page (16)",
        "against the text of record of %s" % datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y"), "file"]
with open(HERE / "INDEX.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=TAB, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
with open(HERE / "RUNS.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter=TAB, lineterminator="\n")
    w.writerow(["run", "model and effort", "route", "returned (UTC)", "cotes", "pages", "places decided", "places changed", "left open", "flags"])
    w.writerows(runs)
by = collections.defaultdict(collections.Counter)
for r in rows:
    b = by[r[0]]
    b["pages"] += 1
    b["places"] += r[6]
    b["changed"] += r[7]
    b["open"] += r[12]
    b["flags"] += r[16]
    b[r[2]] += 0
tb = ["| Notebook (cote) | Scans | Pages | Places decided | Text changed | Left open | Runs |", "|---|---|---|---|---|---|---|"]
for c in sorted(by, key=lambda x: (re.sub(r"\D.*", "", x).zfill(4), x)):
    sc = [int(r[1]) for r in rows if r[0] == c]
    tb.append("| %s | %d–%d | %d | %s | %s | %s | %s |" % (c, min(sc), max(sc), by[c]["pages"], format(by[c]["places"], ","), format(by[c]["changed"], ","),
                                                        format(by[c]["open"], ","), ", ".join(sorted({x for r in rows if r[0] == c for x in re.findall(r"(?:FIX[ABSW]|QA|MT|WT|M|W)[0-9][0-9A-Za-z]*(?:_[0-9]+)?", r[2])}))))
tot = [sum(r[i] for r in rows) for i in (6, 7, 12, 16)]
readme = """# The fix pass: first readings with their doubtful places decided on the ink

Grothendieck's manuscripts, Université de Montpellier. Each page here started as a first reading of the page (our text of
record). A script listed the places where that reading may be wrong: what it marks as doubtful, what is struck or written in,
every formula with a small raised or lowered mark, rare words, and where another reading of the page differs. A model looked at
each listed place on the scan, at the scan's own resolution, and decided it; a script set the decisions into the text. The rest
of the page is the first reading as it was.

%s pages, %s places decided, at %s of them the text was changed, %s left open with a doubt mark, %s flagged because the ink's
reading cannot hold by the mathematics or the grammar. Run by %s, over the web (ChatGPT Work) except where the table of
runs says local Codex. Transcribed and corrected by AI; a page is not checked by a person unless its check events say so.

Where another transcription of the page exists (Michel Hua's Commutator project), it was one of the readings compared, as a
witness, without saying whose it is; `INDEX.tsv` counts the places at which its reading is the one the ink shows.

%s

- `INDEX.tsv`: one row a page: notebook, scan, run, model and effort, how many places were decided and how, the page's checksum,
  its file.
- `RUNS.tsv`: one row a run.
- `<RUN>/pages/<cote>_scanNNN.tex`: the corrected page. `<RUN>/pages/<cote>_scanNNN/out/changes.tsv`: every place with the text
  before and after and what decided it; `flags.tsv`, `OPEN_DECISIONS.md`, `CHECK_EVENTS.tsv` beside it;
  `records/HOW_THE_RUN_WORKED.md`: what the run looked at.

Rights: the rights in the original work belong to its author or the author's representatives or heirs. Our transcription and
corrections were produced by AI. They have no human author and, in our understanding, are not protected by copyright; where any
right of ours exists nonetheless, it is dedicated to the public domain under CC0 1.0. All of this reproduces the original work,
so nothing here licenses or authorizes any reproduction, translation or other use of that work. This edition is published for
educational, non-profit purposes. If you hold rights in this work and object to its publication here, please open a GitHub
issue and we will take it down.
""" % (format(len(rows), ","), format(tot[0], ","), format(tot[1], ","), format(tot[2], ","), format(tot[3], ","),
       " and ".join(sorted({r[3] for r in rows})), "\n".join(tb))
(HERE / "README.md").write_text(readme, encoding="utf-8", newline="\n")
print(len(rows), "pages,", len(runs), "runs; places", tot)
print("\n".join(tb))
print(collections.Counter(r[18] for r in rows))
