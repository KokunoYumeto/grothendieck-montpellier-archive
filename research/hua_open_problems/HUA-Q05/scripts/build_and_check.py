#!/usr/bin/env python3
"""Build PROOF_OR_REPORT.tex (2-pass pdflatex), lint TeX, verify PDF boxes and right edge, copy to records/."""

import hashlib
import os
import re
import shutil
import subprocess
from collections import Counter
import fitz
import pdfplumber

ROOT = r"HUA-Q05"
TEX = os.path.join(ROOT, "PROOF_OR_REPORT.tex")
PDF = os.path.join(ROOT, "PROOF_OR_REPORT.pdf")
LOG = os.path.join(ROOT, "PROOF_OR_REPORT.log")
RECORDS = os.path.join(ROOT, "records")

raw = open(TEX, "rb").read()
non_ascii = [(i, b) for i, b in enumerate(raw) if b >= 128]
print("Non-ASCII bytes in .tex:", len(non_ascii))
txt = raw.decode("ascii")

m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", txt, re.S)
print("Abstract word count:", len(m.group(1).split()))

bad_list = [
    "OpenProblems/", "GrothendieckArchivesProofs", "grothendieck-project",
    "his project", "Hua's project", "and contributors", "Commutator", "Lochak",
    "Folder16.lean", "remarkable", "crucial", "breakthrough", "groundbreaking",
    "significant", "important", "strongest", "beautiful", "elegant",
    "verified", "resolved", "sharply", "genuinely", "genuine", "stunning",
    "powerful", "deep", "major", "striking",
]
lint_hits = 0
for bad in bad_list:
    pat = (r"\b" + re.escape(bad) + r"\b") if bad.isalpha() else re.escape(bad)
    for hit in re.finditer(pat, txt, re.I):
        lint_hits += 1
        ln = txt[:hit.start()].count("\n") + 1
        ctx = txt[max(0, hit.start() - 40):hit.end() + 40].replace("\n", " ")
        print(f"LINT [{bad}] L{ln}: {ctx}")
print("Total banned/hype lint hits:", lint_hits)

for hit in re.finditer(r"\bchecked\b", txt, re.I):
    ln = txt[:hit.start()].count("\n") + 1
    ctx = txt[max(0, hit.start() - 40):hit.end() + 40].replace("\n", " ")
    print(f"CHECKED L{ln}: {ctx}")

# Check every \cite key has a \bibitem and vice versa
cited = set()
for m in re.finditer(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", txt):
    for k in m.group(1).split(","):
        cited.add(k.strip())
bibs = set(re.findall(r"\\bibitem\{([^}]+)\}", txt))
print("Cited keys:", len(cited), "Bibitems:", len(bibs))
print("Missing bibitems:", cited - bibs)
print("Uncited bibitems:", bibs - cited)

# 2-pass pdflatex
for p in [1, 2]:
    res = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "PROOF_OR_REPORT.tex"],
        cwd=ROOT,
        capture_output=True,
    )
    print(f"pdflatex pass {p}: rc={res.returncode}")
    if res.returncode != 0:
        print(res.stdout.decode("latin-1", errors="replace")[-2000:])
        raise SystemExit(1)

log_txt = open(LOG, encoding="latin-1", errors="ignore").read()
undef = re.findall(r"(LaTeX Warning:.*(?:undefined|multiply defined|Rerun).*)", log_txt)
print("Undefined/rerun warnings:", len(undef))
for u in undef:
    print(" ", u)

overfull = re.findall(r"(Overfull \\[hv]box \(([0-9.]+)pt too (?:wide|high)\).*?at lines? [0-9-]+)", log_txt)
print("Overfull boxes total:", len(overfull))
over2 = [(m[0], float(m[1])) for m in overfull if float(m[1]) > 2.0]
print("Overfull boxes > 2pt:", len(over2))
for o in over2:
    print(" ", o)

# pdfplumber right-edge check
with pdfplumber.open(PDF) as pdf:
    print("PDF pages:", len(pdf.pages))
    all_x1 = []
    page_lines = []
    for pi, page in enumerate(pdf.pages, 1):
        words = page.extract_words()
        lines_by_top = []
        for w in words:
            placed = False
            for grp in lines_by_top:
                if abs(grp[0]["top"] - w["top"]) < 3.0:
                    grp.append(w)
                    placed = True
                    break
            if not placed:
                lines_by_top.append([w])
        for grp in lines_by_top:
            x1 = max(w["x1"] for w in grp)
            txt_l = " ".join(w["text"] for w in sorted(grp, key=lambda z: z["x0"]))
            all_x1.append(round(x1, 1))
            page_lines.append((pi, x1, txt_l))
    long_x1 = [round(x) for x in all_x1 if x > 400]
    right_edge = Counter(long_x1).most_common(1)[0][0]
    bad_lines = [(pi, x1, x1 - right_edge, t) for (pi, x1, t) in page_lines if x1 > right_edge + 4.0]
    print(f"pdfplumber right edge: {right_edge}pt; lines > 4pt past right edge: {len(bad_lines)}")
    for b in bad_lines:
        print(f"  p.{b[0]} (+{b[2]:.2f}pt, x1={b[1]:.2f}): {b[3][:100]}")

# PyMuPDF right-edge check
doc = fitz.open(PDF)
fitz_x1 = []
fitz_lines = []
for pi, page in enumerate(doc, 1):
    for b in page.get_text("dict")["blocks"]:
        if b["type"] != 0:
            continue
        for ln in b["lines"]:
            x1 = ln["bbox"][2]
            t = "".join(sp["text"] for sp in ln["spans"]).strip()
            if t:
                fitz_x1.append(round(x1))
                fitz_lines.append((pi, x1, t))
f_edge = Counter([x for x in fitz_x1 if x > 400]).most_common(1)[0][0]
f_bad = [(pi, x1, x1 - f_edge, t) for (pi, x1, t) in fitz_lines if x1 > f_edge + 4.0]
print(f"PyMuPDF right edge: {f_edge}pt; lines > 4pt past right edge: {len(f_bad)}")
for b in f_bad:
    print(f"  p.{b[0]} (+{b[2]:.2f}pt, x1={b[1]:.2f}): {b[3][:100]}")

# Copy PDF and log into records/
os.makedirs(RECORDS, exist_ok=True)
shutil.copy2(PDF, os.path.join(RECORDS, "PROOF_OR_REPORT.pdf"))
shutil.copy2(LOG, os.path.join(RECORDS, "PROOF_OR_REPORT.log"))

tex_sha = hashlib.sha256(open(TEX, "rb").read()).hexdigest()
pdf_sha = hashlib.sha256(open(PDF, "rb").read()).hexdigest()
rec_pdf_sha = hashlib.sha256(open(os.path.join(RECORDS, "PROOF_OR_REPORT.pdf"), "rb").read()).hexdigest()
assert pdf_sha == rec_pdf_sha
print("TEX SHA-256:", tex_sha)
print("PDF SHA-256:", pdf_sha)
print("records/PROOF_OR_REPORT.pdf identical:", pdf_sha == rec_pdf_sha)
