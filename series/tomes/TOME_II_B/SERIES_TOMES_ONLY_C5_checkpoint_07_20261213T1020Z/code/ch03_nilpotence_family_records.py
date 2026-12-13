"""Reproduce the exact Jannsen/Voisin known-input records.

Run with --output-directory to stage during a deliverable freeze.
The immutable first-save receipt for the independent formal argument
is validated, never rewritten by this program.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--output-directory", type=Path)
    args = parser.parse_args()
    base = args.base.resolve()
    tome = base / "TOME_II_B"
    output = args.output_directory or tome / "records"
    output.mkdir(parents=True, exist_ok=True)
    freeze_path = tome / "records/research/CH03_CRITICAL_RETRACTION_FIRST_SAVE.json"
    frozen = json.loads(freeze_path.read_text())
    assert sha(tome / frozen["derivation"]) == frozen["sha256"]
    sources = [
        {
            "source_id": "CH03-PRI-JANNSEN-ALL-POWERS",
            "citation_key": "CH03-Jannsen2006",
            "external_author": "Uwe Jannsen; authorship verified in the primary title and institutional record",
            "path": "tmp_sources/ch03_jannsen2006_author.pdf",
            "url": "https://epub.uni-regensburg.de/556/1/05-2006.pdf",
            "version": "Regensburg preprint05/2006; one unnumbered cover followed by author pages1-25; published2007 metadata separately checked with Cambridge",
            "opened_scope": "Title/introduction including Theorem0.2 authorpp1-2; symmetric/alternating and Kimura definitionspp5-6; Theorem2.6 and Proposition2.7 statements p7; Lemma3.1 full statement/proof pp7-8; Theorem3.3 statement, Corollaries3.4-3.5 including local arguments p8; Corollary3.9 complete statement/proof p9; Lemmas3.13-3.14 and full local Theorem3.3 proof pp10-12. Adjacent material atpp10/13 was incidentally exposed, not promoted as a separate audit.",
            "exact_statement": "For smooth projective X and a fixed Weil theory, Kimura finite-dimensionality is equivalent to algebraic parity plus numerical-triviality ideals nilpotent on every X^r, and to algebraic parity plus those ideals elementwise nil on every X^r. Theorem0.2 gives the analogous homological-ideal formulation. No exponent uniform in r is asserted.",
            "locator": "Theorem0.2 p2; Proposition2.7 p7; Lemma3.1 pp7-8; Corollaries3.4-3.5 p8; Corollary3.9 p9; Theorem3.3 local proof pp11-12 (author preprint)",
            "boundary": "The introduction's J is homological; Section3 redefines J as numerical. The exact distinction is retained. The known nil-algebra and Kimura stability inputs are credited, not advertised as a fresh proof by this worker. Published2007 numbering was not checked and is not used.",
            "application": "CH03-F042 all-powers criterion; known prerequisites for F044; a short known Cayley--Hamilton proof outline",
            "primary_metadata": ["https://epub.uni-regensburg.de/556/", "https://www.cambridge.org/core/books/abs/algebraic-cycles-and-motives/on-finitedimensional-motives-and-murres-conjecture/0953405D5ADC70F21A926216788B8FCA"],
        },
        {
            "source_id": "CH03-PRI-VOISIN2014-CONDITIONAL-FAMILY",
            "citation_key": "CH03-Voisin2014",
            "external_author": "Claire Voisin; authorship verified in author-hosted published PDF and primary arXiv record",
            "path": "tmp_sources/ch03_voisin2014_published.pdf",
            "url": "https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/JDG-97-1-A8-Voisin.pdf",
            "version": "J.Differential Geometry97(1)(2014),149-175; published author-hosted PDF",
            "opened_scope": "Introduction pp149-153 including Theorem0.3/Remark0.8; Lemmas1.1-1.2 and complete Proposition1.3 proof pp154-155; Theorem3.1 context p165; Lemma3.4 statement/proof pp166-167; exact setup(17)-(18), Theorems3.5-3.6 pp167-168; complete Lemmas3.7-3.8 and Theorem3.6 local proof pp168-172; Theorem3.9 statement p172. No full Section2 Catanese construction proof audit.",
            "exact_statement": "Under smooth projective rationally connected X, rankE=dimX-2, detE=-K_X and the exact two-general-point smooth connected q=0 zero-surface condition, algebraicity of the Kuga--Satake correspondence for a general polarized K3 of the induced genus implies an actual rational Chow splitting of every smooth family member into an abelian motive. Theorem3.6 supplies Z' composed Z composed pi_tr=lambda pi_tr with lambda nonzero.",
            "locator": "Setup(17)-(18)/Theorem3.5 p167; Theorem3.6 p168; Lemmas3.7-3.8 and proof pp168-172; Proposition1.3 p155 with setup p154; Theorem3.9 p172",
            "boundary": "Conditional theorem, over C, rational Chow motives, every smooth member of the specified section family. General polarized-moduli algebraicity is a premise. The weaker wording of Theorem0.3 about CH0 actions is not substituted for the actual cycle-level algebraic-equivalence/nilpotence step of Proposition1.3. The Section3 formulation does not require adding the stronger global-generation/two-point-surjectivity wording from the introductory Theorem0.7. Entirely separate from the2015/2026 universal-cycle correction.",
            "application": "CH03-F045 exact conditional family theorem, with the actual Chow-retraction premise supplied geometrically",
            "primary_metadata": ["https://arxiv.org/abs/1210.3935"],
        },
    ]
    for source in sources:
        source["sha256"] = sha(base / source["path"])
    record = {
        "recorded_utc": datetime.now(timezone.utc).isoformat(),
        "worker": "/root/proof_structure",
        "formal_statement_first": frozen,
        "known_source_exposure": "Both new primary reads occurred only after the F043/F044 independent formal file was frozen. This chronology does not turn the known Jannsen/Voisin proofs into independent reproofs.",
        "supplied_primary_search": "Filename and exact-title searches over source/library and source/latex_sources found no full primary TeX for either paper. Unrelated generic Theorem3.9 matches were rejected. Official institutional/author PDFs were then opened.",
        "sources": sources,
        "chapter_snapshot": {"path": "chapters/03_nilpotence_kuga_satake.tex", "sha256": sha(tome / "chapters/03_nilpotence_kuga_satake.tex")},
        "layout_status": "Mathematical source review only; root owns compilation, integration and visual gate",
    }
    receipt_name = "CH03_NILPOTENCE_FAMILY_PRIMARY_RECEIPTS.json"
    (output / receipt_name).write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    fields = ["source_id", "statement", "locator", "citation", "version", "primary_receipt", "reading_scope", "application", "status", "boundary"]
    with (output / "CH03_NILPOTENCE_FAMILY_LITERATURE_PROPOSED.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for source in sources:
            writer.writerow({"source_id": source["source_id"], "statement": source["exact_statement"], "locator": source["locator"], "citation": source["citation_key"], "version": source["version"], "primary_receipt": "records/" + receipt_name, "reading_scope": source["opened_scope"], "application": source["application"], "status": "verified exact known-source scope; conditional hypothesis retained where applicable", "boundary": source["boundary"]})
    print(json.dumps({"receipt": str(output / receipt_name), "source_count": len(sources), "chapter_snapshot": record["chapter_snapshot"]}, indent=2))


if __name__ == "__main__":
    main()
