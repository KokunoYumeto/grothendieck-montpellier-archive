#!/usr/bin/env python3
"""Record only source passages actually inspected by /root/sources.

This supplements SOURCE_ACCESS.tsv; it does not mark entire papers as checked.
Run from the shared workspace root after reading the named passages.
"""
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
add("Stacks-Schanuel", "Stacks Project Authors", "The Stacks Project", "Tag 00O3; pinned Lemma 10.109.1", algebra,
    "Entire statement and both proofs, including the block-triangular matrices", "The countable tower iteration is not asserted in this source")
add("Stacks-Nakayama", "Stacks Project Authors", "The Stacks Project", "Tag 00DV; pinned Lemma 10.20.1", algebra,
    "Entire statement and proof, especially nilpotent-ideal parts (9)–(12)", "Pinned source; no new check of Matsumura's original source")
add("Stacks-CRT", "Stacks Project Authors", "The Stacks Project", "Tag 00DT; pinned Lemma 10.15.4", algebra,
    "Statement and Chinese-remainder proof", "Used with finitely many maximal ideals")
add("Stacks-Jacobson-units", "Stacks Project Authors", "The Stacks Project", "Tag 0AME; pinned Lemma 10.19.1", algebra,
    "Entire statement and proof", "Supports invertibility of lifted determinant; tuple transitivity is a displayed deduction")
add("Stacks-finite-completion", "Stacks Project Authors", "The Stacks Project", "Tag 0315; pinned Lemma 10.96.1", algebra,
    "Entire statement and proof", "Only surjectivity is stated for arbitrary finite modules")
add("BhattAlgebraization-preprint", "Bhargav Bhatt", "Algebraization and Tannaka duality", "Lemmas 4.2 and 4.11; arXiv v1 printed pp. 16 and 18; labels lem:perfcomplexnilpext and lem:vectcont",
    "inputs/TOME_I_A/library/arXiv_1404.7483/algebraisejets-2.tex",
    "Both statements and complete printed proofs", "Lemma 4.11 first proof sentence has a missing connective restriction; direct proof valid; corrected in published version")
for scan, loc in [(93, "manuscript p. 92"), (97, "manuscript p. 96"), (98, "manuscript p. 97")]:
    add(f"Groth-cote37-scan{scan:03}", "Alexander Grothendieck", "Montpellier correspondence, cote 37", f"scan {scan:03}, {loc}",
        f"inputs/TOME_I_A/his_french/37/37_scan{scan:03}.tex",
        "Complete supplied mathematical sheet", "Transcription read; no original-scan collation; ambiguous or corrected handwriting remains attributed to the transcription")
add("HuaCote37-public", "Michel Hua", "Grothendieck Montpellier. Énoncés des lectures modernisées démontrés", "Hexagon 2611.00125v3, §15, pp. 94–95, Lemmas 15.1 and 15.3, Theorems 15.2 and 15.4",
    "https://hexagonmath.org/pdf/2611.00125v3",
    "Definitions, four named results and their complete printed proofs; web refs turn914388288view1 and turn856588488view2",
    "Formal code not rerun. Raw-byte download returned HTTP 403, so no local PDF hash is claimed", online=True)
add("BhattAlgebraization-published-4.11", "Bhargav Bhatt", "Algebraization and Tannaka duality", "Cambridge Journal of Mathematics 4 (2016), p. 433, Lemma 4.11",
    "https://www.intlpress.com/site/pub/files/_fulltext/journals/cjm/2016/0004/0004/CJM-2016-0004-0004-a001.pdf#page=31",
    "Publisher's indexed page including the connective restriction, circularity notice and direct proof; web ref turn175507657search22",
    "Direct publisher-PDF open errored; only the full indexed page was inspected, no raw PDF hash available", online=True)

with target.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
    writer.writeheader()
    writer.writerows(rows)
print(f"Recorded {len(rows)} actually inspected source places")
