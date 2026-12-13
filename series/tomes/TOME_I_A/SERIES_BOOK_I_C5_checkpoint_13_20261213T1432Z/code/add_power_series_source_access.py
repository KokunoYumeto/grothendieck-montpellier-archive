#!/usr/bin/env python3
"""Append only the power-series source passages actually read by /root/sources."""
import csv
import hashlib
from datetime import datetime, timezone
from pathlib import Path

target = Path("SERIES_BOOK_I/TOME_I_A/records/SOURCE_ACCESS.tsv")
with target.open() as handle:
    reader = csv.DictReader(handle, delimiter="\t")
    fields = reader.fieldnames
    rows = list(reader)
existing = {r["source_key"] for r in rows}
who = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root/sources"
now = datetime.now(timezone.utc).isoformat()


def add(key, authors, title, locator, place, scope, caveat, online=False):
    if key in existing:
        return
    sha = "" if online else hashlib.sha256(Path(place).read_bytes()).hexdigest()
    rows.append(dict(zip(fields, [key, authors, title, locator,
        "read primary indexed publication text online" if online else "read locally",
        place, sha, scope, caveat, who, now])))


algebra = "inputs/TOME_I_A/stacks/algebra.tex"
add("Stacks-formal-smooth-projective", "Stacks Project Authors", "The Stacks Project",
    "Tag 031J; pinned Proposition 10.138.8; algebra.tex lines 37985–38037", algebra,
    "Entire statement and printed proof", "Pinned supplied source; root also supplies direct square-zero proof")
add("Stacks-split-differential-sequence", "Stacks Project Authors", "The Stacks Project",
    "Tag 031K; pinned Lemma 10.138.9; algebra.tex lines 38039–38056", algebra,
    "Entire statement and printed proof", "Supporting extension of derivations, not the exponential witness")
add("Stacks-separable-formal-smooth", "Stacks Project Authors", "The Stacks Project",
    "Tags 0320–0321; pinned Lemmas 10.158.7–8; algebra.tex lines 44408–44468", algebra,
    "Both statements and complete printed proofs", "Only the separable and characteristic-zero implications are used in this review")
ega19 = "inputs/TOME_I_A/latex_sources/EGA_FR/source/ega4/ega0-19-fr.tex"
add("EGAIV1-topological-power-series", "Grothendieck; Dieudonné", "Éléments de géométrie algébrique IV, première partie",
    "0_IV 19.3.4 and 19.3.4.1, pp. 80–81; local lines 946–1014", ega19,
    "Statements and complete printed proofs", "Supplied French edition; no new collation to original print")
add("EGAIV1-Cohen-field-smoothness", "Grothendieck; Dieudonné", "Éléments de géométrie algébrique IV, première partie",
    "0_IV 19.6.1, pp. 100–101, and 19.6.5.1, p. 103; local lines 2821–2875 and 3001–3017", ega19,
    "Statements and complete printed proofs", "Supplied French edition; known final K-versus-tensor-product typo in 19.6.5.1 recorded; no new original-print collation")
add("EGAIV1-completed-power-series-differentials", "Grothendieck; Dieudonné", "Éléments de géométrie algébrique IV, première partie",
    "0_IV 21.9.3, p. 177; local lines 1836–1846",
    "inputs/TOME_I_A/latex_sources/EGA_FR/source/ega4/ega0-21-fr.tex",
    "Statement and complete short proof", "Preceding 21.9.2 proof only partially read; same-coefficient-field completed differentials only")
add("Groth-cote22-scan023", "Alexander Grothendieck", "Montpellier notes, cote 22",
    "scan 023, manuscript p. 22", "inputs/TOME_I_A/his_french/22/22_scan023.tex",
    "Complete mathematical sheet", "Supplied transcription; dimension inequality retained as transcribed, no original-scan collation")
add("Tanimoto1984-discrete-power-series", "Hiroshi Tanimoto", "Smoothness of Noetherian rings",
    "Nagoya Math. J. 95 (1984), 163–179; p. 164 convention and Proposition 1.2; p. 166 D-finite definition and Theorem 2.1; Theorem 3.2 and complete proof pp. 170–171",
    "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/718C986ACD986063EC09D57EF6C68A84/S002776300002105Xa.pdf/smoothness-of-noetherian-rings.pdf",
    "Primary PDF text at the named places; Theorem 3.2 complete printed proof read; web refs turn889425194view0 and turn709091181search3",
    "No locally held raw PDF hash or inspectable page-image bytes; screenshot reference placeholders not counted as image inspection", online=True)

with target.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
    writer.writeheader()
    writer.writerows(rows)
print(f"Recorded {len(rows)} actually inspected source places")
