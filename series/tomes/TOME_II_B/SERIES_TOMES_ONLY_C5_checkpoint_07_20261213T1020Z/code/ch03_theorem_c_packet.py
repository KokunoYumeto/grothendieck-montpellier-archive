#!/usr/bin/env python3
"""Freeze exact Chapter 3 Theorem C setup/statements, with no inherited proof."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import json

base = Path(__file__).resolve().parents[2]
source = base / "source/volumes/VOL_III_A_MOTIVES/papers/chow_relations/VOL_III_A_MOTIVES_papers_chow_relations.tex"
lines = source.read_text().splitlines()
ranges = [(55, 67), (1018, 1046)]
text = """# Chapter 3 Theorem C: exact setup and statement-only packet

This packet supplies statements and definitions only. It does not contain
the inherited proof of Theorem C. No conclusion of an audit or another
worker's derivation is supplied. The theorem is an additional canonical
main theorem and is distinct from the finite criterion A and bound B.

Exact occurrence: `E:VOL_III_A_MOTIVES_papers:thm-chow-quotient-albanese`,
inventory `IDX-07925`; canonical statement lines1033–1046. The mathematical
claim concerns a finite free quotient in every characteristic, a rational
degree-one Albanese torsor, and a section of sets determined by that quotient.
It does not assert an additive Chow splitting or finite-dimensional
representability of all zero-cycles.

Potential classical inputs may be consulted directly: rigidity and
multiplication isogenies of abelian varieties; the Albanese universal
property; finite étale transfer; O'Sullivan's symmetrically distinguished
cycle theorem (arXiv:0908.0626v1, Theorem6.2.5/Corollary6.2.6); the Chow
Fourier transform and its translation formula. These are input locators,
not an instruction to follow any particular proof. No source proof of the
present theorem should be read before the worker's first derivation is saved.

Exposure of packet preparer: prior Chapter1/2 proofs, the independent A/B
derivations and their comparisons, and the canonical C statement/setup.
An over-wide setup read additionally exposed the preceding canonical
Fermat example's proof lines990–1015. That exposure is unrelated to C but
must prevent a later false statement-blind claim for the Fermat example.
The inherited C proof beginning after1046 has not been opened.

"""
for first, last in ranges:
    excerpt = "\n".join(lines[first-1:last])
    assert "\\begin{proof}" not in excerpt and "\\end{proof}" not in excerpt
    text += f"## Exact source range {first}–{last}\n\n```latex\n{excerpt}\n```\n\n"
out = base / "TOME_II_B/records/research/CH03_THEOREM_C_STATEMENTS_ONLY.md"
out.write_text(text)
receipt = {"created_utc": datetime.now(timezone.utc).isoformat(),
           "packet": str(out.relative_to(base / "TOME_II_B")),
           "packet_sha256": sha256(out.read_bytes()).hexdigest(),
           "source": str(source.relative_to(base)),
           "source_sha256": sha256(source.read_bytes()).hexdigest(),
           "ranges": ranges, "inherited_C_proof_opened": False,
           "incidental_preceding_Fermat_exposure": "canonical990–1015 before packet save"}
(out.parent / "CH03_THEOREM_C_PACKET_RECEIPT.json").write_text(json.dumps(receipt,indent=2)+"\n")
print(json.dumps(receipt))
