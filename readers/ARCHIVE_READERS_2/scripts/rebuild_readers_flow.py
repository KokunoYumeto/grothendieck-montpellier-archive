"""Rebuild a finished archive readers run's books so that they read as books (2 Dec 2026, session 7e9ad6fc, Claude Opus 5.5 at effort max;
the user, ~19:2x UTC, on AR34_EN_reading: "only 20% of the book is filled with anything that resembles real text as opposed to white
space"; on AR34_EN_full: "Manuscript and reading text, and then just this ... it's not producing anything that will ever be read").
Two changes to the run's own sources, nothing else:
  1. no new page at every scan: the scans flow, each still marked and linked in the margin (part 2: the \\clearpage before each \\ARat in
     the masters; parts 4 and 5: the \\clearpage in the scan macro of style.tex);
  2. the full editions without the apparatus after each scan: every entry repeated a mark the full text shows inline (struck,
     <inserted>, the alternatives); the masters and the records keep all of it.
Copies the run's final (without PDFs, logs, review images) to rebuild_<RUN>/, applies the changes, compiles every book twice with LuaLaTeX
(N at a time) and counts its log (overfull boxes over 2 pt, missing characters).
   python -I -B rebuild_readers_flow.py RUN FINAL_DIR [--jobs 6] [--books AR34_EN_reading,...]"""
import argparse
import concurrent.futures as cf
import pathlib
import re
import shutil
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8")
BS = chr(92)
HERE = pathlib.Path(__file__).resolve().parent
EXTRA = pathlib.Path("C:/Users/user/Documents/reports_20261201/archive_macro_standard/texmf_extra")
ap = argparse.ArgumentParser()
ap.add_argument("run")
ap.add_argument("final")
ap.add_argument("--jobs", type=int, default=6)
ap.add_argument("--books")
a = ap.parse_args()
FIN, W = pathlib.Path(a.final), HERE / ("rebuild_" + a.run)
if W.exists():
    shutil.rmtree(W)
shutil.copytree(FIN, W, ignore=shutil.ignore_patterns("qa_bundle", "qa", "audit", "logs", "review", "records", "english_new", "*.pdf", "*.log"))
for f in EXTRA.glob("*.*"):
    shutil.copy(f, W / f.name)
style = W / "style.tex"
s = style.read_text(encoding="utf-8")
changes = []
# 1. the scans flow
for old in (BS + "par" + BS + "ARflushnotes" + BS + "clearpage" + BS + "gdef" + BS + "ARcote",
            BS + "par" + BS + "ARflushnotes" + BS + "clearpage" + BS + "normalmarginpar",
            BS + "ARflushnotes" + BS + "ARflushpages" + BS + "clearpage" + BS + "ARcote"):     # part 3's \ARpage (checkpoint 02)
    if old in s:
        s = s.replace(old, old.replace(BS + "clearpage", BS + "medskip"))
        changes.append("style.tex: no page break in the scan macro")
n_master = 0
# part 2's edition files are standalone copies of the master's text (they do not \input it): every AR*.tex is edited
for m in sorted(W.glob("AR*.tex")):
    t = m.read_text(encoding="utf-8")
    k = t.count(BS + "clearpage" + BS + "ARat{")
    if k:
        m.write_text(t.replace(BS + "clearpage" + BS + "ARat{", BS + "par" + BS + "medskip" + BS + "ARat{"), encoding="utf-8")
        n_master += k
if n_master:
    changes.append("masters and books: %d page breaks before a scan removed" % n_master)
# 2. no apparatus: the environment swallows its body
s += ("\n% rebuild_readers_flow.py (2 Dec 2026): the apparatus after each scan is not printed; every entry repeated a mark the full text\n"
      "% shows inline. The masters and the records keep it.\n" + BS + "RenewDocumentEnvironment{ARapparatus}{+b}{}{}\n"
      "% part 3's register after each scan, where a run defines it\n" + BS + "ifcsname ARregister" + BS + "endcsname" + BS +
      "RenewDocumentEnvironment{ARregister}{+b}{}{}" + BS + "fi\n")
changes.append("style.tex: the apparatus is not printed")
style.write_text(s, encoding="utf-8")
print(a.run, "|", "; ".join(changes), flush=True)
books = sorted(p.stem for p in W.glob("AR*.tex") if not p.stem.endswith("_master") and re.search(r"_(EN|FR)_\w+$", p.stem))
if a.books:
    books = [b for b in books if b in a.books.split(",")]


def build(book):
    t0 = time.time()
    for _ in range(2):
        r = subprocess.run(["lualatex", "-interaction=nonstopmode", "-halt-on-error", book + ".tex"], cwd=W, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=3600)
    log = (W / (book + ".log")).read_text(encoding="utf-8", errors="replace") if (W / (book + ".log")).exists() else ""
    err = next((l for l in log.split("\n") if l.startswith("!")), "")
    over = [float(x) for x in re.findall(r"Overfull " + re.escape(BS) + r"[hv]box \(([\d.]+)pt too (?:wide|high)", log)]
    miss = len(re.findall(r"Missing character", log))
    m = re.search(r"Output written on .*?\((\d+) pages", log)
    return book, (W / (book + ".pdf")).exists() and not err, err[:100], len([x for x in over if x > 2]), max(over or [0]), miss, \
        int(m.group(1)) if m else 0, round(time.time() - t0)


rows = []
with cf.ThreadPoolExecutor(max_workers=a.jobs) as ex:
    for row in ex.map(build, books):
        rows.append(row)
        print("%-24s %s | over 2pt %d (max %.2f) | missing %d | pages %d | %ds %s" % (row[0], "ok" if row[1] else "FAIL", row[3], row[4], row[5],
                                                                                      row[6], row[7], row[2]), flush=True)
(W / "REBUILD_REPORT.tsv").write_text("book\tok\terror\tover_2pt\tmax_over\tmissing\tpages\tseconds\n" +
                                      "".join("\t".join(str(x) for x in r) + "\n" for r in rows), encoding="utf-8")
print("%s: %d books, %d compile; over 2 pt %d; missing characters %d; pages %d" % (
    a.run, len(rows), sum(r[1] for r in rows), sum(r[3] for r in rows), sum(r[5] for r in rows), sum(r[6] for r in rows)))
