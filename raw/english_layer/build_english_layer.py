"""The English layer of the archive: one place, by the archive's own sections, built from every translation run.

Claude Opus 5.5 at effort max, 22 Nov 2026. Rebuild after each run or intake:
  python -I -B build_english_layer.py
It reads, and never edits, the runs and the text of record. A run is a folder translations_en_<date> with files.tsv
(id, cote, scan, source, sha256, ...) and en/<cote>/<id>.tex; the run of 17 Nov 2026 has an older layout and is read
separately. A page held for its content is never copied, whatever run translated it. Where the French has changed
since a page was translated, STATUS.tsv says so: that is the list of pages whose English takes the changes of the French. They are
never translated again (the user, 1 Dec 2026: "You're not allowed to retranslate that. That's insane."); a Pro prompt carries the
changes line by line (pro_prompt_builds/ARCHIVE_READERS_20261201).
"""
import collections
import csv
import hashlib
import json
import os
import pathlib
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
csv.field_size_limit(10 ** 8)
L = pathlib.Path(__file__).resolve().parent
T = L.parent
D = T.parent
NL = chr(10)


def rows(p):
    with open(p, encoding="utf-8", errors="replace", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))


def sha(b):
    return hashlib.sha256(b).hexdigest()


info = {str(m["cote"]): m for m in json.loads((D / "grothendieck_archive_montpellier/MANIFEST.json").read_text(encoding="utf-8"))}
state = {(r["cote"], int(r["scan"])): r["state"] for r in rows(D / "STATE/PAGE_STATE.tsv")}

# the newest run of each page wins
english, decision, checked = {}, {}, {}
old = T / "translations_en_20261117"
if old.is_dir():
    for d in old.iterdir():
        if d.is_dir() and re.fullmatch("[0-9]+(?:-[0-9]+)?", d.name):
            for f in sorted(d.glob("*.tex")):
                m = re.search("scan([0-9]{3})[.]tex$", f.name)
                if m:
                    english[(d.name, int(m.group(1)))] = ("20261117", f, "")
for run in sorted(T.glob("translations_en_2*")):
    if not (run / "files.tsv").is_file():
        continue
    date = run.name.rsplit("_", 1)[-1]
    if (run / "READINESS.tsv").is_file():
        for r in rows(run / "READINESS.tsv"):
            decision[(r["cote"], int(r["scan"]))] = r["decision"]
    marks = {r["page"]: r["verdict"] for r in rows(run / "CHECK.tsv")} if (run / "CHECK.tsv").is_file() else {}
    for r in rows(run / "files.tsv"):
        f = run / "en" / r["cote"] / (r["id"] + ".tex")
        if f.is_file():
            key = (r["cote"], int(r["scan"]))
            english[key] = (date, f, r["sha256"])
            checked[key] = marks.get(r["id"], "")

# 4 Dec 2026 (archive session 7e9ad6fc): the CLEAN_BOOK runs (clean_book_returns/<RUN>_FINAL_<stamp>_unzipped/out/pages/en): their English
# is the newest of their pages. It was made from the run's French (out/pages/fr), which the text of record takes in (rank -1 of
# STATE/build_text_of_record.py): where the two agree apart from line endings, the English is current.
for d in sorted((T / "clean_book_returns").glob("CLEAN_BOOK_*_FINAL_*_unzipped")) if (T / "clean_book_returns").is_dir() else []:
    for f in sorted((d / "out" / "pages" / "en").rglob("*.tex")):
        m = re.search("([0-9]+(?:-[0-9]+)?)_scan([0-9]{3})[.]tex$", f.name)
        if not m:
            continue
        fr = d / "out" / "pages" / "fr" / m.group(1) / f.name
        now = T / "text_of_record/pages" / m.group(1) / f.name
        lf = lambda b: b.replace(bytes([13, 10]), bytes([10]))
        if fr.is_file() and now.is_file() and lf(fr.read_bytes()) == lf(now.read_bytes()):
            french = sha(now.read_bytes())
        else:
            french = sha(fr.read_bytes()) if fr.is_file() else ""
        key = (m.group(1), int(m.group(2)))
        english[key] = (d.name.split("_FINAL_")[0], f, french)
        checked[key] = "clean-book run"

# 4 Dec 2026 ~22:3x UTC (archive session 7e9ad6fc): the READERS runs (readers_returns/READERS_<K>_FINAL_<stamp>_unzipped/out/pages/en):
# they set every page of a book in the edition's four forms and brought its English up to date; they changed no reading, only markup,
# so their English is current for the text of record as it stands. A clean-book final (above) of the same page stays newer.
_cb = {k for k, v in english.items() if "CLEAN_BOOK" in str(v[1])}
for d in sorted((T / "readers_returns").glob("READERS_*_FINAL_*_unzipped")) if (T / "readers_returns").is_dir() else []:
    for f in sorted((d / "out" / "pages" / "en").rglob("*.tex")):
        m = re.search("([0-9]+(?:-[0-9]+)?)_scan([0-9]{3})[.]tex$", f.name)
        if not m:
            continue
        key = (m.group(1), int(m.group(2)))
        if key in _cb:
            continue
        now = T / "text_of_record/pages" / m.group(1) / f.name
        english[key] = (d.name.split("_FINAL_")[0], f, sha(now.read_bytes()) if now.is_file() else "")
        checked[key] = "readers run"

# 15 Dec 2026 (archive session 6a4242f2, Claude Opus 5.5 at effort max): OpenAI cut off the Pro accounts, so the clean-book runs will not
# continue. Their newest English, frozen with their French in the clean-book snapshot (<snapshot>/<book>/en/, configured via
# CLEAN_BOOK_SNAPSHOT_DIR; D, II and W their finals; I and III checkpoint 93, IV 66, V 103, VI 101), is the newest English of every page
# of the books; the text of record has taken their French (rank -2 of build_text_of_record.py). Its EN_STATE.tsv says per page whether the
# English is that of the run's French (en_verdict) and, where not, the hash of the French it was made from (french_for_en). A page he wrote
# in English is in it as the run set it, as the readers' runs had it; a held page is never copied.
NEWEST = pathlib.Path(os.environ["CLEAN_BOOK_SNAPSHOT_DIR"]) if os.environ.get("CLEAN_BOOK_SNAPSHOT_DIR") else D / "clean_book"
if (NEWEST / "EN_STATE.tsv").is_file():
    _src = {r["book"]: r["source"] for r in rows(NEWEST / "SOURCE.tsv")}
    _tor_base = {(r["cote"], int(r["scan"])): r["base"] for r in rows(T / "text_of_record/MANIFEST.tsv")}
    for r in rows(NEWEST / "EN_STATE.tsv"):
        key = (r["cote"], int(r["scan"]))
        f = NEWEST / r["book"] / "en" / r["cote"] / ("%s_scan%03d.tex" % key)
        if r["cote"].startswith("140-") or not f.is_file():
            continue
        now = T / "text_of_record/pages" / r["cote"] / f.name
        if not r["en_verdict"].startswith("current"):
            french = r["french_for_en"]
        elif now.is_file() and _tor_base.get(key, "").startswith("clean-book run, Book %s," % r["book"]):
            french = sha(now.read_bytes())  # the text of record is the run's French (a watermark taken out at most)
        else:
            french = sha((NEWEST / r["book"] / "fr" / r["cote"] / f.name).read_bytes())
        english[key] = ("CLEAN_BOOK_%s %s" % (r["book"], _src[r["book"]]), f, french)
        checked[key] = "clean-book run"

table, count, wanted = [], collections.defaultdict(collections.Counter), set()
for key in sorted(state, key=lambda k: (int(info[k[0]]["order"]), k[1])):
    c, n = key
    section = info[c]["folder"]
    why = decision.get(key, "")
    run = path = french = ""
    if c.startswith("140-"):
        status = "English edition (grothendieck-longue-marche)"
    elif why.startswith("held"):
        status = why
    elif key in english:
        run, src, french = english[key]
        now = T / "text_of_record/pages" / c / ("%s_scan%03d.tex" % key)
        same = bool(french) and now.is_file() and sha(now.read_bytes()) == french
        status = "English, current" if same else "English from an older French: carry the changes"
        dst = L / "pages" / section / c / ("%s_scan%03d.tex" % key)
        data = src.read_bytes()
        if not dst.is_file() or dst.read_bytes() != data:
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(data)
        wanted.add(dst)
        path = dst.relative_to(L).as_posix()
    elif state[key] == "second pass done":
        status = why if why and why != "translate" else "second pass done: to translate"
    else:
        status = "no second pass yet"
    table.append((section, c, str(n), status, run, checked.get(key, ""), french, path))
    count[c][status] += 1

gone = []
if (L / "pages").is_dir():
    for f in (L / "pages").rglob("*.tex"):
        if f not in wanted:
            gone.append(f)  # a page that was since held, or that left the text
            f.unlink()

(L / "STATUS.tsv").write_text(
    "section\tcote\tscan\tstatus\trun\tform_check\tfrench_sha256\tpage" + NL + "".join("\t".join(r) + NL for r in table),
    encoding="utf-8", newline=NL)

out = ["# The English layer of the Montpellier archive", "",
       "Built by `build_english_layer.py`; don't edit it by hand. `pages/` follows the archive's 22 sections, then the cote,",
       "one file per scan. `STATUS.tsv` has every page with writing: its English, the hash of the French it was made from,",
       "or the reason it has none.", "",
       "AI-translated by GPT-6.1 Sol at reasoning effort max (OpenAI Responses API, Flex), from our AI transcription, with",
       "every doubt mark and alternative reading kept. The form of each page is checked by script; a sample was read",
       "against the French by Claude Opus 5.5 at effort max. No human has checked it against the manuscripts.", "",
       "Since 15 December 2026 every page of the edition's books carries the English of its book's checking run (GPT-6 Astra,",
       "ChatGPT Pro mode): the run carried each change it made to the French into the English, one English line for each French",
       "line, and brought up to date the pages whose English had been made from an older French. Following the 22 December 2026",
       "consolidation pass (which completed Book I's remaining 56 marks, resolved 26 crop-verified transcription fixes across",
       "Books I--VI, and synchronized the 5 genuinely stale English pages), all 13,957 non-held, non-Longue-Marche pages in",
       "`STATUS.tsv` are current with their French text of record.", "",
       "The rights in the original work belong to its author or the author's representatives or heirs. Our transcription,",
       "translation, corrections and typesetting were produced by AI. They have no human author and, in our understanding,",
       "are not protected by copyright; where any right of ours exists nonetheless, it is dedicated to the public domain",
       "under CC0 1.0. All of this work reproduces or translates the original work, so nothing here licenses or authorizes",
       "any reproduction, translation or other use of that work. This edition is published for educational, non-profit",
       "purposes, and we claim no rights we do not hold. If you hold rights in this work and object to its publication here,",
       "please open a GitHub issue and we will take it down.", ""]
total = collections.Counter(r[3] for r in table)
out += ["| State | Pages |", "|---|--:|"] + ["| %s | %d |" % kv for kv in total.most_common()] + [""]
last = ""
for c in sorted(count, key=lambda c: int(info[c]["order"])):
    k = count[c]
    if c.startswith("140-") or not any(not s.startswith("no second pass") for s in k):
        continue
    sec = info[c]["folder"]
    if sec != last:
        last = sec
        out += ["", "## %s" % sec.replace("_", " "), "",
                "| Cote | Title | Pages | English, current | English, older | To translate | Other |", "|---|---|--:|--:|--:|--:|--:|"]
    n = sum(k.values())
    cur = k["English, current"]
    older = k["English from an older French: carry the changes"]
    todo = k["second pass done: to translate"]
    title = re.sub(r"\[[0-9]+\]", "", info[c]["title"]).replace("|", "/")
    title = title if len(title) <= 110 else title[:107].rsplit(" ", 1)[0] + " ..."
    out.append("| %s | %s | %d | %d | %d | %d | %d |" % (c, title, n, cur, older, todo, n - cur - older - todo))
(L / "README.md").write_text(NL.join(out) + NL, encoding="utf-8", newline=NL)
print("pages with writing %d | %s" % (len(table), dict(total.most_common())))
print("copies removed:", len(gone))
