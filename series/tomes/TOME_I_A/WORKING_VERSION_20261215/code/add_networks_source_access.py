#!/usr/bin/env python3
"""Append exact network-reconstruction source places read by /root/sources."""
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


add("Ferrand2004-localizations", "Daniel Ferrand", "On the inverse limit of localizations",
    "February 2004, all three pages; Proposition 3 p. 3 and final introductory paragraph p. 1",
    "https://perso.imj-prg.fr/daniel-ferrand/wp-content/uploads/ferrand-pub/inv.lim.6.pdf",
    "Complete primary text and all printed proofs; web ref turn784731221view0",
    "Raw PDF bytes not held locally; no checksum or independent page-image collation", online=True)
for scan in range(2, 8):
    add(f"Groth-cote42-scan{scan:03}", "Alexander Grothendieck", "Réseaux d'anneaux locaux",
        f"cote 42, scan {scan:03}, folio {scan-1}",
        f"inputs/TOME_I_A/his_french/42/42_scan{scan:03}.tex",
        "Complete supplied mathematical sheet",
        "Transcription read; no new handwritten-scan collation; uncertain letters and crossed-out text remain distinguished")
algebra = "inputs/TOME_I_A/stacks/algebra.tex"
add("Stacks-associated-detection", "Stacks Project Authors", "The Stacks Project",
    "Tags 00LC, 0311, 02M3, 0587, 0310, 05BZ; pinned 10.63.5, 10.63.19, 10.63.3, 10.63.7, 10.63.15–16", algebra,
    "Statements and complete printed proofs for finite associated-prime detection, submodules, nonzero modules and localization",
    "Not every earlier dependency in the full section was reread")
add("Stacks-reduced-generic-detection", "Stacks Project Authors", "The Stacks Project",
    "Tags 00EU and 00EW; pinned Lemmas 10.25.1–2; algebra.tex lines 4542–4588", algebra,
    "Both statements and complete printed proofs", "Finitely many minimal primes follow from the separate Noetherian-topology hypothesis")
add("Stacks-localization-neighborhood", "Stacks Project Authors", "The Stacks Project",
    "Tag 0BX1; pinned Lemma 10.31.9; algebra.tex lines 6186–6218", algebra,
    "Statement and printed proof in all three cases", "Source notes some omitted details in reduced case; generic-field injection supplies those details in current derivation")
add("Stacks-Noetherian-openness", "Stacks Project Authors", "The Stacks Project",
    "Tags 0541 and 0542; pinned Lemmas 5.16.5 and 5.19.10; topology.tex lines 2982–3000 and 3797–3821",
    "inputs/TOME_I_A/stacks/topology.tex",
    "Both statements and complete printed proofs", "Used in predecessor continuity proof; frozen proof gives a direct closure argument")
add("HuaCote42-public", "Michel Hua", "Énoncés des notes de travail de Grothendieck démontrés en Lean 4, et questions ouvertes",
    "Hexagon 2611.00125v3, §32, printed pp. 154–159, PDF indices 153–158",
    "https://hexagonmath.org/pdf/2611.00125v3",
    "Core sheaf, denominator, separated-network and separated-sheaf statements and all proofs printed there; arbitrary-base remark; web refs turn165799578view0, turn167498231view0, turn912074899view1–2",
    "Lemma 32.1 proof is not reproduced in source; formal code not run; raw PDF not held; current cover title differs from inherited bibliography title", online=True)

with target.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
    writer.writeheader()
    writer.writerows(rows)
print(f"Recorded {len(rows)} actually inspected source places")
