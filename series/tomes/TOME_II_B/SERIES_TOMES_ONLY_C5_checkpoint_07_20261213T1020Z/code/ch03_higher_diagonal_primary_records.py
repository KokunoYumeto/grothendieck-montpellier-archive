"""Reproduce the exact higher-modified-diagonal primary-scope records.

This program hashes supplied primary TeX and separately fetched originals.
It does not copy original papers into the returned TOME tree.
"""
from __future__ import annotations

import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
TOME = BASE / "TOME_II_B"
RECEIPT = "records/CH03_HIGHER_DIAGONAL_PRIMARY_RECEIPTS.json"


def sha(path: str) -> str:
    return hashlib.sha256((BASE / path).read_bytes()).hexdigest()


SOURCES = [
    {
        "source_id": "CH03-PRI-OGRADY2014-MODIFIED",
        "citation_key": "CH03-OGrady2014",
        "supplied_primary": "source/library/arXiv_1311.0757/1311.0757.tex",
        "pagination_primary": "tmp_sources/ch03_ogrady2014_published.pdf",
        "url": "https://ems.press/content/serial-article-files/39800",
        "version": "Supplied TeX dated 23 March2014; published2014 pagination checked",
        "read_scope": "TeX279-372: setup, conventions, product and blow-up statements;411-496: Proposition1.3 and entire local cohomological proof;1518-1565: Proposition4.7 and entire local Hilbert-square/cube proof plus ensuing limitation. Published PDF searched/read for numbering and pagination.",
        "locator": "Proposition0.2 p250; Proposition1.3 pp252-253; Proposition4.7 p269",
        "boundary": "Only actual rational-point marks in these assertions. No full audit of the long product/blow-up computations; product proof independently opened in the later Moonen--Yin primary. The Hilbert-square/cube result is separate from the later general-h claim.",
    },
    {
        "source_id": "CH03-PRI-MY2013-RELATIVE",
        "citation_key": "CH03-MoonenYin2013",
        "supplied_primary": "source/library/arXiv_1311.1185/QOGMD.tex",
        "pagination_primary": "tmp_sources/ch03_moonen_yin2013v1.pdf",
        "url": "https://arxiv.org/pdf/1311.1185v1",
        "version": "arXiv1311.1185v1,5November2013; supplied primary TeX",
        "read_scope": "Entire supplied short mathematical paper including relative-base convention, Theorem2, both lemmas, motivic setup and full proof; metadata checked on primary arXiv page.",
        "locator": "Section1 setup; Theorem2 p1; Sections4-8 proof pp1-2",
        "boundary": "Relative abelian scheme over S connected smooth finite-type over a Dedekind ring; section marking; integral torsion/rational vanishing. Book restricts positive relative dimension to agree with its nonempty-subset modified-diagonal convention.",
    },
    {
        "source_id": "CH03-PRI-MY2016-BOUNDS",
        "citation_key": "CH03-MoonenYin2016",
        "supplied_primary": "source/library/arXiv_1405.1646/ModDiag.tex",
        "pagination_primary": "tmp_sources/ch03_moonen_yin2014v1.pdf",
        "url": "https://arxiv.org/pdf/1405.1646v1",
        "version": "Supplied arXiv1405.1646v1; published2016 metadata verified on both author institutional pages",
        "read_scope": "TeX1-230 including arbitrary-field/Q/adequate-equivalence setup and Proposition3.4(i) propagation proof;316-457 including complete local proofs of Propositions3.10-3.11 and Theorems4.1-4.3. Exact theorem numbering and pagination in pinned PDF checked.",
        "locator": "Proposition3.4 p5; Propositions3.10-3.11 p8; Theorems4.1-4.3 pp9-11 (author preprint)",
        "boundary": "Actual k-valued marked points, not arbitrary degree-one cycles, for the sharper curve/abelian bounds. Gonality bound only modulo algebraic equivalence. The proof of4.1 ends with an overly broad H^(2e)(alb) injectivity phrase; only the nonzero ample top intersection is needed and the book uses that correct formulation.",
    },
    {
        "source_id": "CH03-PRI-VOISIN2015-EVENTUAL",
        "citation_key": "CH03-Voisin2015",
        "supplied_primary": "source/library/arXiv_1405.6957/1405.6957.tex",
        "pagination_primary": "tmp_sources/ch03_voisin2015_published.pdf",
        "url": "https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/smalldiagpublie.pdf",
        "version": "Supplied primary TeX; Geometry and Topology19(2015),3307-3343",
        "read_scope": "TeX48-345 introduction and exact statements;345-454 auxiliary-diagonal formulas and local deductions;553-702 full covering-curve proof, support moving lemma and CH0-trivial consequence;1278-1335 Hilbert statement/BV setup;1446-1575 entire final Hilbert deduction with universal-polynomial input. Published PDF numbering/pagination, Proposition5.6 dependency and Theorem5.12 statement/status read. No full-proof audit of all finite-cover branches or the universal-cycle sketch.",
        "locator": "Corollary1.6 and Theorem1.7 pp3309-3310; Theorem3.1 and proof pp3316-3318; separate Theorem5.1 p3330, Proposition5.6 p3332-3333, final deduction pp3334-3336, Theorem5.12 p3337",
        "boundary": "Eventual vanishing permits arbitrary degree-one rational zero-cycles; here stated over C. Direct covering-curve proof only needs Gamma^(1,m)=0 implies Gamma^m=0, so no unsupported extension of point-mark propagation is used. Section5 universal-cycle proof limitation is separate and explicitly retained.",
    },
    {
        "source_id": "CH03-PRI-VOISIN2026-CORRECTION",
        "citation_key": "CH03-Voisin2026Universal",
        "supplied_primary": None,
        "pagination_primary": "tmp_sources/ch03_voisin_universal2024v2.pdf",
        "additional_primary": "tmp_sources/ch03_voisin_universal_author.pdf",
        "url": "https://arxiv.org/pdf/2408.06893v2",
        "version": "arXiv2408.06893v2,13December2024; final issue Indag.Math.37(2026),376-398; DOI10.1016/j.indag.2024.12.002",
        "read_scope": "Introduction pp1-3 in author institutional PDF; pinned v2 p3 read separately, including full Conjecture1.8 and following correction. Current author and arXiv metadata opened. No new claim to auditing the full remaining paper.",
        "locator": "Conjecture1.8 and following paragraph, author preprint p3",
        "boundary": "An explicit author correction: the powers theorem announced in the2015paper remains incompletely proved, and the dependent Section5 proofs are incomplete. It does not retract the2015Section3 eventual-vanishing proof. This is a source-status fact, not a novelty or counterexample claim.",
    },
    {
        "source_id": "CH03-PRI-VIAL2017-DEPENDENCY",
        "citation_key": None,
        "supplied_primary": None,
        "pagination_primary": "tmp_sources/ch03_vial_motive2015_author.pdf",
        "url": "https://www.math.uni-bielefeld.de/~vial/MultCK.pdf",
        "version": "Author PDF7April2015; J.reine angew.Math.725(2017),235-247",
        "read_scope": "Introduction/Theorem1 and Section3 dependency, notably Proposition3.1 and surrounding text pp6-7 opened via author PDF.",
        "locator": "Section3, Proposition3.1 p6 (author PDF)",
        "boundary": "This route explicitly invokes Voisin2015Proposition5.6/Theorem5.12 and therefore is not counted as an independent replacement for the identified universal-cycle input. No blanket judgment on every theorem of Vial's paper.",
    },
    {
        "source_id": "CH03-PRI-NOY2021-MULTIPLICATIVE",
        "citation_key": "CH03-NegutOberdieckYin2021",
        "supplied_primary": None,
        "pagination_primary": "tmp_sources/ch03_negut_oberdieck_yin2021.pdf",
        "url": "https://faculty.bicmr.pku.edu.cn/~qizheng/files/MotDec.pdf",
        "version": "Author-hosted publication, DOI10.1515/crelle-2021-0015; J.reine angew.Math.778(2021),65-95; displayedPDF pages1-31",
        "read_scope": "Exact conventions, Theorems1.3-1.4 and Section1.4 pp2-6; Theorem2.3/local diagonal splitting proof p8; incidence/Nakajima setup and (2.20) pp9-10; complete Section3.2 proof pp12-14; Section4.1-4.6 through complete proof of commutator(4.13), pp16-21; Lemma4.12 h(1_n) computation p27; full Section4.9/Theorem1.4(i) deduction pp28-29, including correspondence-level splitting. Pages14 and29 additionally rendered and visually inspected. Incidental pages26-27 contain the tail of the unneeded refined-Lie-algebra proof. Classical cited Heisenberg/Chow-Lehn inputs are not claimed independently reproved.",
        "locator": "Theorems1.3-1.4 pp3-4; Section1.4 p4; (2.20)p10; Section3.2 pp12-14; Proposition4.3(4.13) pp19-21; proofTheorem1.4(i) pp28-29 (author-hosted publication)",
        "boundary": "Projective K3 over algebraically closed characteristic0, rational Chow motives. Even multiplicative grading and canonical unit identification give the particular Hilbert modified diagonal. No full tautological-ring injection or general Kimura finiteness follows.",
    },
]


def main() -> None:
    for item in SOURCES:
        for field in ["supplied_primary", "pagination_primary", "additional_primary"]:
            if item.get(field):
                item[field + "_sha256"] = sha(item[field])
    record = {
        "recorded_utc": datetime.now(timezone.utc).isoformat(),
        "worker": "/root/proof_structure",
        "exposure": "Known-source reading and exposed mathematical checking; no blind or independent-original-proof claim for any cited literature theorem. Previous A/B/C independent chronology remains in its separate records.",
        "sources": SOURCES,
        "chapters_snapshot": {
            "chapters/03_higher_modified_diagonals.tex": sha("TOME_II_B/chapters/03_higher_modified_diagonals.tex"),
        },
        "positive_replacement": "NOY2021 even multiplicative Chow--Kunneth decomposition, with canonical pi0=o_X times X from its explicit incidence formula, implies Gamma_(2h+1)(S^[h],o_X)=0 by degree. Detailed formal application is printed; this replaces the specific incomplete2015 proof route, not the general universal-cycle conjecture.",
    }
    (TOME / RECEIPT).write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    fields = ["source_id", "statement", "locator", "citation", "version", "primary_receipt", "reading_scope", "application", "status", "boundary"]
    statements = {
        "CH03-PRI-OGRADY2014-MODIFIED": "Modified-diagonal cohomological threshold m>dimX+Albanese-image-dimension; product formula; separate h=2,3 Hilbert-K3 antecedent.",
        "CH03-PRI-MY2013-RELATIVE": "Relative abelian-scheme modified diagonal is integral torsion at arity>=2g+1 with section mark.",
        "CH03-PRI-MY2016-BOUNDS": "Arbitrary-field Q-coefficient marked-point abelian/curve bounds, products/change of point, and l-adic cohomological threshold.",
        "CH03-PRI-VOISIN2015-EVENTUAL": "Eventual modified-diagonal vanishing for arbitrary degree-one Q zero-cycle; covering-curve bound (n+1)(g+1).",
        "CH03-PRI-VOISIN2026-CORRECTION": "Explicit author correction of incompletely proved universal-cycle-on-powers assertion and dependent2015Section5 proof route.",
        "CH03-PRI-VIAL2017-DEPENDENCY": "The earlier multiplicative-decomposition proof explicitly uses the same Voisin universal-cycle input; not an independent closure.",
        "CH03-PRI-NOY2021-MULTIPLICATIVE": "Explicit unconditional even multiplicative Chow--Kunneth decomposition of Hilbert schemes of K3 surfaces; correspondence-level proof and marked unit checked.",
    }
    with (TOME / "records/CH03_HIGHER_DIAGONAL_LITERATURE_PROPOSED.tsv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for item in SOURCES:
            writer.writerow({"source_id": item["source_id"], "statement": statements[item["source_id"]], "locator": item["locator"], "citation": item["citation_key"] or "Vial2017, dependency witness only", "version": item["version"], "primary_receipt": RECEIPT, "reading_scope": item["read_scope"], "application": "Chapter3 higher modified diagonals, exact known-source scope", "status": "verified exact opened scope; source-proof boundary retained" if "VIAL" in item["source_id"] or "CORRECTION" in item["source_id"] else "verified known input at the stated scope", "boundary": item["boundary"]})
    print(json.dumps({"receipt": RECEIPT, "sources": len(SOURCES), "chapter_sha256": record["chapters_snapshot"]["chapters/03_higher_modified_diagonals.tex"]}, indent=2))


if __name__ == "__main__":
    main()
