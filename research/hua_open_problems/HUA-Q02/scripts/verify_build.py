#!/usr/bin/env python3
"""Reproducible 2-pass pdflatex build, standing-rule lint, and pdfplumber audit for HUA-Q02."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter
import pdfplumber

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEX_PATH = os.path.join(ROOT, "PROOF_OR_REPORT.tex")
PDF_PATH = os.path.join(ROOT, "PROOF_OR_REPORT.pdf")
LOG_PATH = os.path.join(ROOT, "PROOF_OR_REPORT.log")
REC_DIR = os.path.join(ROOT, "records")

FORBIDDEN_PROSE = [
    "his project",
    "hua's project",
    "commutator project",
    "and contributors",
    "openproblems",
    "etalecohomology",
    "grothendieck-project",
    "grothendieckarchivesproofs",
    "paper_a",
    "research_sa12",
    "tome_i_a",
    "checkpoint",
    "lochak",
    "remarkable",
    "breakthrough",
    "groundbreaking",
    "salvage",
    "debunk",
]

CLOSED_LEVELS = {
    "proved here (complete proof in this note)",
    "refuted here (counterexample with its proof in this note)",
    "settled by the cited work (opened at the locator; its statement matches)",
    "bears on it (opened at the locator; does not settle it)",
    "read for statements and citations, steps not checked",
    "open (the obstruction stated exactly)",
}

EXACT_WHO = "Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q02"


def sha256_file(path: str) -> str:
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main() -> int:
    os.makedirs(REC_DIR, exist_ok=True)
    for pass_no in (1, 2):
        proc = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "PROOF_OR_REPORT.tex"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            print(f"pdflatex pass {pass_no} failed:\n{proc.stdout[-2000:]}")
            return 1

    shutil.copy2(PDF_PATH, os.path.join(REC_DIR, "PROOF_OR_REPORT.pdf"))
    shutil.copy2(LOG_PATH, os.path.join(REC_DIR, "PROOF_OR_REPORT.log"))

    log = open(LOG_PATH, encoding="utf-8", errors="replace").read()
    undef = re.findall(r"Warning:.*(?:undefined|Citation|Reference|multiply-defined).*", log)
    overfull_h = [float(x) for x in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log) if float(x) > 2.0]
    overfull_v = [float(x) for x in re.findall(r"Overfull \\vbox \(([0-9.]+)pt too high\)", log) if float(x) > 2.0]
    assert not undef, f"Undefined refs/cites: {undef}"
    assert not overfull_h and not overfull_v, f"Overfull > 2pt: h={overfull_h}, v={overfull_v}"

    tex = open(TEX_PATH, encoding="utf-8").read()
    assert all(ord(c) <= 127 for c in tex), "Non-ASCII character in PROOF_OR_REPORT.tex"
    assert "$" not in tex, "Stray dollar sign in PROOF_OR_REPORT.tex"
    for term in FORBIDDEN_PROSE:
        assert term not in tex.lower(), f"Forbidden prose hit: {term}"

    cites = {k.strip() for m in re.finditer(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", tex) for k in m.group(1).split(",")}
    bibs = set(re.findall(r"\\bibitem\{([^}]+)\}", tex))
    assert cites == bibs, f"Cite/bib mismatch: missing={cites - bibs}, uncited={bibs - cites}"

    with pdfplumber.open(PDF_PATH) as pdf:
        all_x1 = []
        lines_all = []
        for pi, page in enumerate(pdf.pages):
            by_y = {}
            for w in page.extract_words():
                by_y.setdefault(round(w["top"] / 2.0) * 2.0, []).append(w)
            for y, ws in by_y.items():
                x1 = max(w["x1"] for w in ws)
                all_x1.append(round(x1, 0))
                lines_all.append((pi + 1, y, x1))
        mode_edge = Counter(x for x in all_x1 if x > 450).most_common(1)[0][0]
        protruding = [row for row in lines_all if row[2] > mode_edge + 4.0]
        assert not protruding, f"Lines > 4pt past right edge ({mode_edge}pt): {protruding}"

    # Verify CHECK_EVENTS.tsv closed outcomes and exact who string
    ce_lines = open(os.path.join(ROOT, "CHECK_EVENTS.tsv"), encoding="utf-8").read().splitlines()
    for row in ce_lines[1:]:
        cols = row.split("\t")
        assert len(cols) == 6, f"Bad CHECK_EVENTS row: {row}"
        assert cols[2] == EXACT_WHO, f"Bad who string: {cols[2]}"
        assert cols[4] in CLOSED_LEVELS, f"Non-closed outcome: {cols[4]}"

    # Verify OUTCOME_SUMMARY.json and PROOFREAD.md hashes match current files
    pdf_sha = sha256_file(PDF_PATH)
    rec_sha = sha256_file(os.path.join(REC_DIR, "PROOF_OR_REPORT.pdf"))
    tex_sha = sha256_file(TEX_PATH)
    assert pdf_sha == rec_sha, "records/PROOF_OR_REPORT.pdf hash mismatch"

    summary = json.load(open(os.path.join(ROOT, "OUTCOME_SUMMARY.json"), encoding="utf-8"))
    assert summary["outcome_level"] in CLOSED_LEVELS
    assert summary["pdf_sha256"] == pdf_sha, f"OUTCOME_SUMMARY pdf_sha256 mismatch: {summary['pdf_sha256']} != {pdf_sha}"

    proofread = open(os.path.join(ROOT, "PROOFREAD.md"), encoding="utf-8").read()
    assert f"Text: {tex_sha}" in proofread, f"PROOFREAD.md hash mismatch vs {tex_sha}"
    assert "Verdict: matches" in proofread, "PROOFREAD.md missing Verdict: matches"

    print(f"ALL CHECKS PASSED. pages={len(pdf.pages)} tex_sha256={tex_sha} pdf_sha256={pdf_sha}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
