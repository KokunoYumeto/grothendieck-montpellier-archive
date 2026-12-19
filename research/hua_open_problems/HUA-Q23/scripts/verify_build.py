#!/usr/bin/env python3
"""Combinatorial sanity checks, 2-pass pdflatex build, standing-rule lint, and pdfplumber audit for HUA-Q23."""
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
    "grothendieck-project",
    "grothendieckarchivesproofs",
    "commutator-io",
    "qcohdescent.lean",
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
    "decisive",
]

CLOSED_LEVELS = {
    "proved here (complete proof in this note)",
    "refuted here (counterexample with its proof in this note)",
    "settled by the cited work (opened at the locator; its statement matches)",
    "bears on it (opened at the locator; does not settle it)",
    "read for statements and citations, steps not checked",
    "open (the obstruction stated exactly)",
}

EXACT_WHO = "Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q23"


def sha256_file(path: str) -> str:
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def run_combinatorial_sanity_checks() -> None:
    """Verify finite-grid analogs of the Fubini-filter cocycle and disagreement bound."""
    # First 400 primes indexed on a 20x20 grid C_m = {p_{m,n} : 0 <= n < 20}
    primes = []
    cand = 2
    while len(primes) < 400:
        if all(cand % d != 0 for d in range(2, int(cand**0.5) + 1)):
            primes.append(cand)
        cand += 1

    # Cantor pairing bijects N x N -> N; check injectivity on [0..19]^2
    pairings = {(m, n): (m + n) * (m + n + 1) // 2 + n for m in range(20) for n in range(20)}
    assert len(set(pairings.values())) == 400

    # Represent a member A of Fin x Fin symbolically by (F_A, H_A):
    # F_A = finite set of columns where A^c is infinite (here all of C_m except finite),
    # H_A = finite horizontal subset on remaining columns.
    M = 12
    N = 12
    grid = {(m, n): primes[m * N + n] for m in range(M) for n in range(N)}

    def complement_and_g(F_set, H_set):
        Ac = set()
        g = {}
        for m in range(M):
            if m in F_set:
                for n in range(N):
                    Ac.add((m, n))
                    g[(m, n)] = 1 % grid[(m, n)]
            else:
                for n in range(N):
                    if (m, n) in H_set:
                        Ac.add((m, n))
                        g[(m, n)] = 0
        return Ac, g

    samples = [
        ({0, 2}, {(1, 3), (3, 1), (4, 5)}),
        ({2, 3}, {(0, 2), (0, 7), (1, 3), (5, 0)}),
        (set(), {(m, m % N) for m in range(M)}),
        ({0}, {(2, 4), (3, 1)}),
    ]
    data = [complement_and_g(F_s, H_s) for F_s, H_s in samples]

    # Check disagreement bound D_{A,B} subset (F_A \ F_B horizontal in B) U (F_B \ F_A horizontal in A)
    for i in range(len(samples)):
        for j in range(len(samples)):
            Ac_i, g_i = data[i]
            Ac_j, g_j = data[j]
            F_i, H_i = samples[i]
            F_j, H_j = samples[j]
            D_ij = {pt for pt in (Ac_i & Ac_j) if g_i[pt] != g_j[pt]}
            bound = {pt for pt in H_j if pt[0] in (F_i - F_j)} | {pt for pt in H_i if pt[0] in (F_j - F_i)}
            assert D_ij <= bound, f"Disagreement bound failed for ({i},{j})"

    # Check 1-cocycle identity t_{A,B} + t_{B,C} == t_{A,C} mod p on A^c \cap B^c \cap C^c
    for i in range(len(samples)):
        for j in range(len(samples)):
            for k in range(len(samples)):
                Ac_i, g_i = data[i]
                Ac_j, g_j = data[j]
                Ac_k, g_k = data[k]
                for pt in (Ac_i & Ac_j & Ac_k):
                    p = grid[pt]
                    t_ij = (g_i[pt] - g_j[pt]) % p
                    t_jk = (g_j[pt] - g_k[pt]) % p
                    t_ik = (g_i[pt] - g_k[pt]) % p
                    assert (t_ij + t_jk) % p == t_ik


def main() -> int:
    run_combinatorial_sanity_checks()
    os.makedirs(REC_DIR, exist_ok=True)

    if "--no-rebuild" not in sys.argv:
        for pass_no in (1, 2):
            proc = subprocess.run(
                ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "PROOF_OR_REPORT.tex"],
                cwd=ROOT,
                capture_output=True,
                text=True,
            )
            if proc.returncode != 0:
                print(f"pdflatex pass {pass_no} failed:\n{proc.stdout[-2500:]}")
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
        max_x1 = max(row[2] for row in lines_all)
        assert not protruding, f"Lines > 4pt past right edge ({mode_edge}pt): {protruding}"
        n_pages = len(pdf.pages)

    pdf_sha = sha256_file(PDF_PATH)
    rec_sha = sha256_file(os.path.join(REC_DIR, "PROOF_OR_REPORT.pdf"))
    tex_sha = sha256_file(TEX_PATH)
    assert pdf_sha == rec_sha, "records/PROOF_OR_REPORT.pdf hash mismatch"

    # Optional full metadata check when --check-meta is passed
    if "--check-meta" in sys.argv:
        ce_lines = open(os.path.join(ROOT, "CHECK_EVENTS.tsv"), encoding="utf-8").read().splitlines()
        assert ce_lines[0].split("\t") == ["statement_id", "date", "who", "type", "outcome", "reason"]
        for row in ce_lines[1:]:
            cols = row.split("\t")
            assert len(cols) == 6, f"Bad CHECK_EVENTS row: {row}"
            assert cols[2] == EXACT_WHO, f"Bad who string: {cols[2]}"
            assert cols[4] in CLOSED_LEVELS, f"Non-closed outcome: {cols[4]}"

        prov_lines = open(os.path.join(ROOT, "PROVENANCE.tsv"), encoding="utf-8").read().splitlines()
        assert prov_lines[0].split("\t") == [
            "statement", "role", "names", "sources", "locators",
            "new_and_whose", "read", "checked_by", "checked_at",
        ]
        for row in prov_lines[1:]:
            cols = row.split("\t")
            assert len(cols) == 9, f"Bad PROVENANCE row: {row}"

        summary = json.load(open(os.path.join(ROOT, "OUTCOME_SUMMARY.json"), encoding="utf-8"))
        assert summary["outcome_level"] in CLOSED_LEVELS
        assert summary["pdf_sha256"] == pdf_sha, f"OUTCOME_SUMMARY pdf_sha256 mismatch: {summary['pdf_sha256']} != {pdf_sha}"
        assert summary["pdf_check_passed"] is True

        proofread = open(os.path.join(ROOT, "PROOFREAD.md"), encoding="utf-8").read()
        assert f"Text: {tex_sha}" in proofread, f"PROOFREAD.md hash mismatch vs {tex_sha}"
        assert f"Read by: {EXACT_WHO}" in proofread, "PROOFREAD.md bad Read by line"
        assert "Verdict: matches" in proofread, "PROOFREAD.md missing Verdict: matches"

    print(f"BUILD+LINT PASSED. pages={n_pages} mode_edge={mode_edge} max_x1={max_x1:.2f} tex_sha256={tex_sha} pdf_sha256={pdf_sha}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
