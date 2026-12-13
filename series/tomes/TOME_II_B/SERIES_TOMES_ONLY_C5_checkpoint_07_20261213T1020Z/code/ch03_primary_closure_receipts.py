#!/usr/bin/env python3
"""Save derived source receipts, never copied primary texts, for Chapter 3."""
from __future__ import annotations
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json

BASE = Path(__file__).resolve().parents[2]
OUT = BASE / "TOME_II_B"


def sha(path):
    return hashlib.sha256((BASE / path).read_bytes()).hexdigest()


def source(identifier, citation, path, url, locators, scope, reading, **extra):
    return {"id": identifier, "citation": citation, "path_outside_deliverable": path,
            "sha256": sha(path), "url": url, "locators": locators,
            "used_scope": scope, "actual_reading": reading, **extra}


def main():
    now = datetime.now(timezone.utc).isoformat()
    entries = [
        source("CH03-C-OSULLIVAN", "O'Sullivan, P. (2011). Algebraic cycles on an abelian variety. Journal für die reine und angewandte Mathematik, 654, 1–81.",
               "source/library/arXiv_0908.0626/0908.0626.tex", "https://arxiv.org/abs/0908.0626v1",
               "Definition6.2.1, arXivpp64–65; Theorem6.2.5/Corollary6.2.6,pp70–71; §6 ambient hypotheses p63.",
               "Distinguished rational cycles form a Chow subtheory and identify with numerical cycles; geometric base has arbitrary characteristic, coefficient field has characteristic0.",
               "Preferred supplied LaTeX: intro110–170; coefficient conventions540–590; definition9430–9537; full local theorem/corollary proofs10390–10727; subsequent remarks10725–10835. PDF exact numbered pages read after the LaTeX.",
               downloaded_pdf="tmp_sources/osullivan2011v1.pdf", downloaded_pdf_sha256=sha("tmp_sources/osullivan2011v1.pdf"),
               boundary="No whole-paper or foundational Kimura splitting reproof is claimed."),
        source("CH03-C-MUKAI", "Mukai, S. (1981). Duality between D(X) and D(X-hat) with its application to Picard sheaves. Nagoya Mathematical Journal, 81, 153–175. https://doi.org/10.1017/S002776300001922X",
               "tmp_sources/mukai1981.pdf", "https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BDBEBAC584BE15236C2D62C383A34245/S002776300001922Xa.pdf/duality-between-d-x-and-with-its-application-to-picard-sheaves.pdf",
               "Base convention p154; Theorem2.2 p156; translation/tensor exchange(3.1)p158.",
               "Fourier-Mukai equivalence and translation exchange over an arbitrary algebraically closed field, used on rational K0 to prove torsion translations act trivially on Chow.",
               "Relevant text pp154–158 read; complete local Theorem2.2 proof and the derivation of(3.1)read. Rendered p156 and p158 inspected because extracted formulas were missing.",
               boundary="The theorem imports a Poincare direct-image computation from Mumford§13; that original proof is not freshly audited here."),
        source("CH03-C-FUVIAL", "Fu, L., & Vial, C. (2020). Distinguished cycles on varieties with motive of abelian type and the Section Property. Journal of Algebraic Geometry, 29, 53–107. https://doi.org/10.1090/jag/729",
               "tmp_sources/fu_vial2019_distinguished.pdf", "https://www.math.uni-bielefeld.de/~vial/Distinguished%20cycles.pdf",
               "Author version22July2019: conventions p7; Theorem1.8/Definitions1.10–1.11/Theorem1.12 pp9–10; Propositions4.9–4.12 pp26–28.",
               "Torsion-structure origin independence and finite quotient marking; arbitrary algebraically closed field in these sections.",
               "Listed statements and the complete displayed local proofs of4.9–4.12 read. §1.3 explicitly refers the original torsion-structure proofs to Fu–Tian–Vial Lemma6.7 and Proposition6.9; those originals were not freshly read.",
               publication_metadata_url="https://doi.org/10.1090/jag/729",
               boundary="Does not literally state the full rational Albanese parametrization of admissible actual-point markings used in C; that is the checked formal deduction."),
        source("CH03-C-BEAUVILLE-COMPARISON", "Beauville, A. (1983). Quelques remarques sur la transformation de Fourier dans l'anneau de Chow d'une variété abélienne. In Algebraic geometry (Tokyo/Kyoto, 1982), Lecture Notes in Mathematics1016,238–260.",
               "tmp_sources/beauville1983_fourier.pdf", "https://math.univ-cotedazur.fr/u/beauvill/pubs/fourier.pdf",
               "§1 p239; Proposition3(i) and proof pp243–244.",
               "Fourier inversion/Chern-character passage at the explicitly complex scope of this exposition.",
               "Opening conventions, Proposition3 and its complete displayed local proof read.",
               boundary="Not sufficient by itself for the arbitrary-characteristic premise of C; no error in the original is alleged."),
        source("CH03-C-CHERN", "The Stacks Project Authors. Proposition42.57.1, Tag0FEW: Chow groups and K-groups revisited.",
               "tmp_sources/ch03_stacks_0FEW.html", "https://stacks.math.columbia.edu/tag/0FEW",
               "Tag0FEW, Proposition42.57.1; current official page opened5December2026.",
               "Rational K0/Chow isomorphism for regular smooth projective A, with ambient scheme Y=A.",
               "Full statement and displayed proof read on official page.",
               boundary="Only the regular identity-immersion case is needed. No GRR pushforward assertion is imported from this proposition."),
        source("CH03-C-DESCENT", "The Stacks Project Authors. Lemma35.13.7, Tag023Q: Fpqc coverings are universal effective epimorphisms.",
               "tmp_sources/ch03_stacks_023Q.html", "https://stacks.math.columbia.edu/tag/023Q",
               "Tag023Q, Lemma35.13.7; additionally Tag02W0,Lemma35.35.11 and surrounding §35.35 were opened.",
               "An invariant morphism A->B descends through the finite étale G-torsor A->X.",
               "Full statement and both displayed proofs reread; same basic input was already opened for Chapter2."),
        source("CH03-C-PUSHPULL", "The Stacks Project Authors. Lemma42.15.2, Tag02RH: finite locally free push-pull.",
               "tmp_sources/ch03_stacks_02RH.html", "https://stacks.math.columbia.edu/tag/02RH",
               "Tag02RH, Lemma42.15.2.",
               "On cycles f_*f^*=degree(f), hence on Chow; for the m-th power cover the degree is N^m.",
               "Full statement and displayed proof read."),
        source("CH03-C-MILNE", "Milne, J. S. (2008). Abelian Varieties, version2.00.",
               "source/library/Milne2008/Milne2008.txt", "https://www.jmilne.org/math/CourseNotes/AV.pdf",
               "I Corollary1.2 p9; I Theorem7.2 p33.",
               "Affine-linear form of variety morphisms of abelian varieties; multiplication isogenies for every positive integer.",
               "Supplied source text920–1080 and3850–3945 read, including complete local proofs; field-characteristic restrictions checked.",
               boundary="Hash is the supplied2008 text, not the current PDF at a mutable URL. Existing Chapter1/2 version receipts remain authoritative.")
    ]
    packet = {
        "saved_utc": now, "worker": "/root/proof_structure",
        "chronology": "All fresh C primary openings and inherited/root comparisons occurred after the unchanged C first-save derivation.",
        "first_save_receipt": "records/research/CH03_THEOREM_C_FIRST_SAVE.json",
        "first_save_sha256": "dec0ed21d74e6141cf96793579629f682315f6cbe143d537ddba533aca54aa06",
        "comparison": "records/derivations/ch03_quotient_albanese_comparison.md",
        "comparison_sha256": sha("TOME_II_B/records/derivations/ch03_quotient_albanese_comparison.md"),
        "known_albanese_input_reused": {
            "receipt": "records/CH02_RELATIVE_PICARD_QUASIINVERSE_PRIMARY_RECEIPT.json",
            "locator": "Kleiman2005 Remark5.25 p51; Spieß–Szamuely§3 p4",
            "scope": "Ordinary pointed Albanese universal property; named teammate's actual opening is reused, not relabelled as this worker's fresh reading."
        },
        "sources": entries,
        "exact_controls": "records/CH03_QUOTIENT_ALBANESE_EXACT_CONTROLS.json",
        "controls_sha256": sha("TOME_II_B/records/CH03_QUOTIENT_ALBANESE_EXACT_CONTROLS.json"),
        "mathematical_status": "Exact C statement proved; known quotient mechanism credited; no broader classification or integral/additive section claimed.",
        "source_originals_included_in_deliverable": False,
    }
    (OUT / "records/CH03_QUOTIENT_ALBANESE_PRIMARY_RECEIPTS.json").write_text(json.dumps(packet, ensure_ascii=False, indent=2) + "\n")

    preferred = {
        "saved_utc": now, "worker": "/root/proof_structure",
        "preserves_earlier_receipt": "records/CH03_AB_PRIMARY_RECEIPTS.json",
        "chronology": "The earlier source/latex_sources filename search was negative. Supplied primary TeX was subsequently located under source/library and the exact local passages were read. The earlier PDF-first chronology is not overwritten.",
        "sources": [
            source("CH03-PRI-BK2003-TEX", "Brundan, J., & Kujawa, J. (2003). A new proof of the Mullineux conjecture. Journal of Algebraic Combinatorics,18(1),13–39.",
                   "source/library/arXiv_math_0210108/math_0210108.tex", "https://arxiv.org/abs/math/0210108v1",
                   "§2 coefficient convention; §5 equation(5.2), Lemma5.1, Theorem5.2. Authorpp2,13–15.",
                   "Exact coefficient algebra/signed-permutation commutant equality, valid in the quoted char!=2 scope and applied atQ.",
                   "Supplied TeX174–235 and1032–1279, including full Lemma5.1 proof1168–1207 and Theorem5.2 proof1236–1277."),
            source("CH03-PRI-HKN2006-TEX", "Hemmer, D. J., Kujawa, J., & Nakano, D. K. (2006). Representation type of Schur superalgebras. Journal of Group Theory,9(3),283–306.",
                   "source/library/arXiv_math_0411390/math_0411390.tex", "https://arxiv.org/abs/math/0411390v1",
                   "Theorem1.3.1(a)(i), authorp3; characteristic-zero branch of Theorem4.2.6(a),authorp12.",
                   "Semisimplicity in characteristic0. Rational descent in A is separately proved; source is stated over an algebraically closed field.",
                   "Supplied TeX261–288,477–550,891–922, including the complete local characteristic-zero proof branch.")
        ],
        "berele_regev_provenance_limit": {
            "citation": "Berele, A., & Regev, A. (1987). Hook Young diagrams with applications to combinatorics and to representations of Lie superalgebras. Advances in Mathematics,64(2),118–175. DOI10.1016/0001-8708(87)90007-7.",
            "requested_original_locator": "Theorem3.20, as cited by Lehrer–Zhang2021",
            "actual_status": "Original proof not opened: ScienceDirect PDF retrieval failed; author institution lists access as restricted; INSPIRE API record244583 has no document URL. Metadata verified at author-institution repositories.",
            "opened_exact_mathematical_source": "Lehrer–Zhang2021 Theorem2.3/Corollary2.4,pp57–58, are the exact primary restatement used. Their proof attributes the hook result to Berele–Regev. No mathematical uncertainty or original-proof-read claim is substituted for this provenance limit.",
            "supplied_search": "No Berele/Regev/hook filename found under source/library or source/latex_sources; LZ source TeX also not located."
        },
        "source_originals_included_in_deliverable": False
    }
    (OUT / "records/CH03_AB_PREFERRED_LATEX_ADDENDUM.json").write_text(json.dumps(preferred, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"saved_utc": now, "c_sources": len(entries), "ab_preferred_sources": 2}))


if __name__ == "__main__":
    main()
