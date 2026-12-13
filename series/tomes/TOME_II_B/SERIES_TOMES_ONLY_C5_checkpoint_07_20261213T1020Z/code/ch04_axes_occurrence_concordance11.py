#!/usr/bin/env python3
"""S7 source/statement comparison, not a new independent proof or admission.

All positive matches require an exact retained statement hash or an exact
unit/hash pair. A repeated source ID is deliberately insufficient. Existing
source tables, production files, checks and freezes are read, never mutated.
The adverse controls below exercise both version-sensitive negative cases
and preservation of repeated identical formal occurrences.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOME = ROOT / "TOME_II_B"
RECORDS = TOME / "records"
OUT = RECORDS / "derivations/CH04_S7_INTEGRATION11_2026-12-06"
IDENTITY = ("GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not "
            "separately exposed. TOME_II_B; same-model work; no human verification.")
PHASE = "Source/statement comparison and production handoff; no new independent reproof."

INPUTS = {
    "canonical": "CH04_BEYOND_SEVEN_TARGETS_2026-12-06/CANONICAL_TARGET_COVERAGE.tsv",
    "canonical_bindings": "CH04_BEYOND_SEVEN_TARGETS_2026-12-06/CANONICAL_OCCURRENCE_BINDINGS.json",
    "canonical_statements": "CH04_STATEMENT_INTAKE_2026-12-05/EXACT_CANONICAL_STATEMENT_GROUPS.tsv",
    "formal": "CH04_STATEMENT_INTAKE_2026-12-05/FORMAL_STATEMENT_OCCURRENCES.tsv",
    "formal_current": "CH04_BEYOND_SEVEN_TARGETS_2026-12-06/CURRENT001_FORMAL_TARGET_MAP.tsv",
    "master_core": "CH04_STATEMENT_INTAKE_2026-12-05/MASTER_CORE_OCCURRENCES.tsv",
    "scope_bindings": "CH04_OCCURRENCE_SCOPE_FREEZE_2026-12-06/OCCURRENCE_BINDINGS.json",
    "units": "CH04_SCOPE_ADJUDICATION_STAGE1_2026-12-05/STATEMENT_UNITS.tsv",
    "unit_occurrences": "CH04_SCOPE_ADJUDICATION_STAGE1_2026-12-05/UNIT_OCCURRENCES.tsv",
    "incoming": "CH04_INCOMING_TRANSFER_ADJUDICATION_2026-12-05.tsv",
    "incoming_raw": "CH04_STATEMENT_INTAKE_2026-12-05/TRANSFER_OCCURRENCES.tsv",
    "source001_joins": "CH04_STATEMENT_INTAKE_2026-12-05/SOURCE001_EXACT_OCCURRENCE_JOINS.tsv",
    "ideas": "CH04_STATEMENT_INTAKE_2026-12-05/IDEA_OCCURRENCE_METADATA.tsv",
    "source_ledger": "derivations/CH04_S7_axes_source_ledger09_2026-12-06.json",
    "literature": "derivations/CH04_S7_axes_literature_fragment_2026-12-06.md",
    "bibliography": "derivations/CH04_S7_axes_new_bibliography_2026-12-06.bib",
    "classical_credit": "derivations/CH04_S7_axes_classical_credit_revision10_2026-12-06.md",
    "classical_credit_freeze": "derivations/CH04_S7_AXES_CLASSICAL_CREDIT_FREEZE10_2026-12-06.json",
    "standalone_target": "CH04_S7_AXES_TRANSFER_STANDALONE_TARGET_2026-12-05.md",
}
PRODUCTION = {
    "chapters/04_axes_geometry.tex": "aedfe1d4d56e5676b3914442b043f7ca6f4711b3538056210006a7883cc0ab4a",
    "chapters/04_axes_monodromy.tex": "61b1edfcfccd9c9373d657fa98c0456f4555bde87df9285ff818dff238ed0a5a",
    "chapters/04_axes_transfer.tex": "84514d7578a33219b6ee5ba9163acaf52184b8898d71e518108a8cc88c60e9c1",
}

FAMILIES = {
    "transfer": {
        "labels": ["thm:ch04-selected-axes", "lem:ch04-axes-lefschetz-all-powers",
                   "prop:ch04-axes-density-and-spectrum", "thm:ch04-axes-hodge-transfer",
                   "thm:ch04-axes-tate-transfer"],
        "covered": "S7-A, S7-B and S7-C, with separate ambient hypotheses, one all-prime density-half set, actual rational algebraic kernel, positive rational product polarizations, and finite-field numerical rank/pole order.",
    },
    "gram": {
        "labels": ["prop:ch04-axes-gram-polynomial", "eq:ch04-axes-raw-gram",
                   "eq:ch04-axes-raw-diagonal", "lem:ch04-axes-abelian-lowering"],
        "covered": "Exact raw normal-Chern polynomial, signed positive leading term and a uniform-in-ell bound from the same rational algebraic inverse; old P_i=(-1)^r q_i and old G_ij=Q_ij.",
    },
    "monodromy": {
        "labels": ["prop:ch04-axes-moment-full-orthogonal", "prop:ch04-axes-coherent-full-orthogonal",
                   "subsec:ch04-axes-picard-lefschetz", "prop:ch04-axes-blowup-vanishing",
                   "rem:ch04-axes-characteristic-two-normal-form"],
        "covered": "Full O on the residual system: distinct coherent/crystalline exclusion and four-point fourth-moment proofs; rank greater than eight and a verified all-characteristic reflection.",
    },
    "torus": {
        "labels": ["lem:ch04-axes-maximal-torus-open", "prop:ch04-axes-density-and-spectrum"],
        "covered": "Joint ambient-residual maximal-torus selection, exact norm Dirichlet density one half, algebraic multiplicative balance in every tensor degree and every ell.",
    },
    "parity": {
        "labels": ["prop:ch04-axes-blowup-vanishing", "eq:ch04-axes-residual-rank",
                   "rem:ch04-axes-negative-component", "prop:ch04-axes-density-and-spectrum"],
        "covered": "Even residual rank and the determinant-negative potential-Tate obstruction. Sharpness for full Tate plus minimal algebraic kernel retains its Tate-spanning hypothesis.",
    },
    "ambient": {
        "labels": ["lem:ch04-axes-lefschetz-all-powers", "prop:ch04-axes-positive-string-comparison",
                   "prop:ch04-axes-common-family", "lem:ch04-axes-common-operators",
                   "prop:ch04-axes-positive-ratio", "thm:ch04-axes-tate-transfer"],
        "covered": "Algebraic ambient projections; direct positive string multiplier; distinct finite-type common-family positive-ratio proof; separate ambient Tate splitting, in the printed axis setup.",
    },
    "pairs": {
        "labels": ["prop:ch04-axes-positive-diagrams", "rem:ch04-axes-cm-trace-model",
                   "thm:ch04-axes-hodge-transfer", "thm:ch04-axes-tate-transfer"],
        "covered": "Actual rational algebraic reciprocal-pair tensors, positive rational Gram form, odd vanishing and rational algebraic coefficient extraction by dual diagrams.",
    },
    "geometry": {
        "labels": ["lem:ch04-axes-geometric-open", "prop:ch04-axes-gram-polynomial"],
        "covered": "Constrained jets, smooth axes and original Lefschetz pencils for every sufficiently large integer, in the S7 abelian setup.",
    },
    "none": {"labels": [], "covered": "No S7 admission proposed for this separate statement."},
}

# The seven exact canonical retained statements; IDs alone are never matched.
CORE = {
    "CAN36": ("797065bfb2180c44c16636c670fafde451bd60d5fb0cd4cbf8cd72f64db61f29", "transfer"),
    "CAN37": ("210fc3cb3c1c13bf12291c494c4a92bf1e597e0c4ce9ec51a90e8bae7b1a6a3c", "gram"),
    "CAN38": ("b13a430b46d18a4da31bcd83ae26736e24121c3bdbd28ee3537671b669b48cc7", "monodromy"),
    "CAN39": ("9db96c4088be1bca0d6816a0c03b6b9e39fa28a2df4db9b4ef787a26f6fa00ac", "torus"),
    "CAN40": ("2bd9b84187ffab36d8149c5058fdb17f3f1160eac4d5968830576064d3cfcaac", "parity"),
    "CAN41": ("c7c65fa5e552ad1de636e13e8001f98a30107939736fa78a0500341b15c24f4f", "ambient"),
    "CAN42": ("e182ca37392a6beec1d2f59058caa1b4f1018ac2e4d1d8448b5e2eff7887afc6", "pairs"),
}
FORMAL_HASH = "25b604c0536fc04391328cb85b0769685fb809abcae022eea500031af2958ad3"
MASTER_HASH = "dc96c131afe6542985e1dfe346bf4b3a2f4ec8026c1b8e125fc12b014d83235f"

# Exact pure statements read during this comparison (including pre-compaction
# reads), with the original statement's stronger or distinct clauses retained.
UNIT_SPECS = {
    "U0869": ("98d931197661e04f81f36255ea8c166520314d6f6d7e226b13318049317d5a4b", "transfer", "full_retained_S7_statement", "The reference to the geometric setting of thm-axes-density does not import that theorem's unconditional ambient hypotheses or all-ample assertions."),
    "U0870": ("8a3d93373cac5ef3fdc611c927831cd9379d0a8529ec8c120a2e39242381f30c", "gram", "full_retained_S7_statement", "Preserve the exact raw/signed convention and the same setup."),
    "U0871": ("9b176b505e72953ae0539ce8f2019daedb005fb14e6bf59808f8431656ce3df4", "monodromy", "full_retained_S7_statement", "Both proofs remain separate; the characteristic-two normal-form assertion is not promoted."),
    "U0872": ("f306c1bdb49dcc9ae930da7ed0df131c4553425c5964b54b0324ccb2f58f9b00", "torus", "full_retained_S7_statement", "The old ambient tensor square is the image of the normalized H1 torus used in production; see the report's exact notation and torus comparison."),
    "U0873": ("62f54a742437a16b1a3901a8f127e8290a96e614682aebf6db1e4770d5179995", "ambient", "specialization_only", "The isolated source says any two ample divisors of the same class in an arbitrary abelian variety. Production is stated for the Fpbar axis setup and the fixed (t,t) class. The broader equal-class and field wording is retained, not silently reduced."),
    "U0874": ("5d93b1549a0c95554674bd126905a77e24c3de86d99dcff6900b21d895f3dbaa", "pairs", "full_retained_S7_statement", "Old residual W is production E=V(r), not production's forced W. On an even tensor power the raw and signed residual forms have the same tensor sign."),
    "U0587": ("b19679a8facd09b94d4ca8524f9789ed310fd68c1bddc91fe0640bf843ccd688", "gram", "full_retained_S7_statement", "Read as the exact Gram lemma in its retained S7 context."),
    "U0588": ("2988b4e6c51129c5fcfab277e846dda82cfc3b91066cd1a5764ba656ab8957ed", "monodromy", "full_retained_S7_statement", "Read as the monodromy lemma in its retained S7 context."),
    "U0594": ("4489d1fde30ccd914a63b89253bd1acd06e4f8155aded4280b139422d3d45bab", "torus", "full_retained_S7_statement", "Joint torus statement with the old ambient tensor system, via the torus image comparison."),
    "U0598": ("2c1f1ae34b0e5ab5d25e4d05e73c1e1c67fa1a68da7027699aac2bcce1c6c178", "pairs", "full_retained_S7_statement", "Actual rational classes and positive pair-tensor Gram form are retained."),
    "U0779": ("9a1b101a0cdf328bbbb0552d47493e016d6d4f02a83d63d5c675c0fb251d7443", "ambient", "specialization_only", "Whitespace-distinct original occurrence of the broad equal-class ambient lemma; same limitation as U0873."),
    "U0780": ("c0d491d5e36094daac2a612309de5ca60e6a36109e506663251cf2fa438a1f84", "gram", "full_retained_S7_statement", "Whitespace-distinct original Gram statement; no merger of occurrence provenance."),
    "U0782": ("285de8fac015718c4c12769fb3c698164076349f6c6d738e519b0e4732c9c19b", "ambient", "specialization_only", "This version explicitly says Fpbar, but still quantifies over any smooth pair of equal-class ample divisors. Production explicitly treats the fixed (t,t) setup."),
    "U0619": ("7f37225a2ece6c3ddf9b1c0b397e6ada28d67110ef52dc229a19c8e93e5fb134", "transfer", "clause_only", "S7 covers the conditional product conclusions and unbounded middle rank. The r=2 all-rational-ample conclusion and the assertion that the axes are nonabelian are not printed as S7 results; the entire original row is not discharged."),
    "U1052": ("f42544e8a6e2440d7cd38c9a6c6e5daa9f3ffa798f7732b2d28464a017161ad1", "pairs", "specialization_only", "The source states an abstract balanced-simple-weights lemma for an arbitrary algebraic even middle block. Production prints its selected-axis instance and its complete mechanism, not the unrestricted abstract statement."),
    "U0005": ("73e01b186806c251212b7c28255299b1d2fb61ff384c2ecb3ab228b828497af7", "gram", "specialization_only", "Original arbitrary algebraically closed field, no parity condition, and explicit S_i threshold are broader than the printed S7 setup and existential bound. Preserve the inherited witness-tail limit."),
    "U0019": ("806b1e92d5990a3f408781e85e1163dba61a63bba88a8ef918728d1ed16e976f", "monodromy", "specialization_only", "The odd-characteristic source omits the parity restriction and gives its own general setup. Production proves full O in the stated S7 setup; no blanket admission of the broader row."),
    "U0740": ("e65540bf12195dbe2c7d3953c2723c0a592e86d7da68f4728c34ff78ab1f71b1", "gram", "specialization_only", "Exact normal-Chern calculation is covered in S7. The source's explicit S_i bound and inherited contextual quantifiers remain a separate scope check."),
    "U0697": ("37424bf7fecb624fc5facb7b2a84306c694bde1b00fd8575d88c394295dd1e99", "geometry", "specialization_only", "Source allows any smooth connected projective sixfold and one or two surfaces; S7's geometry is the abelian specialization."),
    "U1036": ("baf86031bc662d8eb4f65cd0e2a8b10c0280539b254c9e956f17befb2cf5bcbf", "gram", "clause_only", "The equivariant 2nu-centre source also asserts a regular G-representation. Gram positivity overlaps; no equivariant representation conclusion is supplied by S7."),
    "U0033": ("8d091536a90fcedf809be0faa186e2220369083b3c711e2fe5e33295ded6ccc1", "transfer", "specialization_only", "Specific supersingular elliptic model, field conditions, numerical rank 3600t^6-166, and unconditional ambient inputs require their separate witnesses. S7 supplies conditional transfer only."),
    "U0759": ("ff028d4fad682516419969262ee3f64539ad63338197778c7758342e10b84584", "transfer", "clause_only", "Specific prime/construction hypotheses and the all-ample single-fourfold clause remain separate; only the conditional product-transfer mechanism is matched."),
    "U0760": ("76644853ae55e86e5dd688e66c239002cf9041891fc209b9e915f35a67bce847", "pairs", "specialization_only", "The pairwise spectral hypothesis is weaker than S7's all-degree maximal-torus condition. The square theorem for every point satisfying that weaker hypothesis, its hyperplane assertions, and endomorphism-algebra conclusion are not discharged."),
    "U0802": ("4e42b7e84bd1f0de1ca93e600cc65a5987efb61f8b6a7c61a0ad70257d269154", "none", "outside_S7", "Numerical-homological equality plus one polarization on an arbitrary fourfold implies all-ample positivity: a separate assertion, not S7's positive-product theorem."),
    "U0868": ("2f70369499ec3a5fe6315df2fb91e3ebe8363f882c7b1df3c8ccf057b39b0912", "transfer", "clause_only", "Geometry, selection and conditional transfer overlap. Unconditional ambient conjectures, arbitrary rational ample and mixed real classes, and a claim about the full set of good points require separate arguments."),
    "U0034": ("4de6e23a73b4ba4b655f4b02cbcc03ebc67ccd15ea6e3648fbf62f9627d12df1", "none", "outside_S7", "All ample classes on the single selected fourfold; the source itself distinguishes powers with only product polarizations."),
    "U0694": ("15d15cfee36fa4c76338160d4530947ddf890704f0daa6003d1d9d1c35eab4cc", "none", "outside_S7", "All ample classes under a pairwise spectral condition: not the positive-product S7 conclusion."),
    "U0781": ("159a79f9c29770cc28f0b602673ee47ea6ae9f05219955558875ffd0fc3a3a30", "none", "outside_S7", "A common lift retaining two ample classes and changing the polarization is distinct from S7's unmarked-pair lift with its fixed product-polarization comparison."),
    "U0174": ("9bbdea2e7b30bdb3a1c74fe33b0e1fa8d08fcffc896f60950c12e46ac5ce0cc2", "none", "outside_S7", "Exact critical product-to-B equivalences and all flag/polarization quantifiers remain separate. Only an isolated summary was read; the original witness-tail limit is preserved."),
    "U0186": ("ad5f33756ec614b7928d745ba673e318d32f9d39b20b981e82928c777a78bff0", "none", "outside_S7", "Degree-correct critical A-prime/A-double-prime reconstruction is not an S7 transfer theorem; original witness-tail limit persists."),
    "U0691": ("a23719a0bb161dd9bdf9350fde7947dd0f6a322e1923fd3a925bc1897c171fd7", "none", "outside_S7", "Distinct formal linear-data obstruction to dropping weighted Gysin. It is not a geometric counterexample to a standard conjecture."),
    "U0692": ("e393660772d4a159fd6d1d4eed2bf6bec5c3fa71d58a570cec33a7b112496397", "none", "outside_S7", "Exact equivalences A0 iff R0 and weighted Gysin, and weighted Gysin iff ordinary Gysin and A0(W), require their own factorization proof and scope."),
    "U0054": ("d43fb36fbfb9fb5ae6af8a169a197f0ba08f911862cfa085a0478d56216aeb76", "none", "outside_S7", "Primitive signed incidence polarization on odd-dimensional varieties of geometric abelian type, with additional named conditional inputs, is not even-cycle product positivity."),
    "U0058": ("ba2c837259018f1a94ce6d49a5416fda420addf9f9f87b7ab7f56a378e944416", "none", "outside_S7", "Good reduction, finite-kernel specialization and the no-incidence-jump condition concern actual primitive incidence abelian varieties; separate boundary branches remain."),
    "U0582": ("3b3d9bd72d6ff21db46a5f473020a0a26893916a4e5101ae0c8dd224f28dd415", "none", "outside_S7", "Actual ample signed self-incidence divisor on an abelian parameter under CM Hodge: the odd-degree incidence normalization is additional."),
    "U0734": ("9200a8029fbed62bb06c19311514f8161cc2a3a25b4f62d16d5a5ad487a1f9d0", "none", "outside_S7", "Odd primitive tensor with an arbitrary abelian parameter J and Hodge hypotheses on J times A; not S7's powers of one ambient X."),
    "U0735": ("9cec92fd550fabe325261f047b50fef5a43a79911c9fdd1cb68202e68528c678", "none", "outside_S7", "Separate notation/version of odd comparison, retained rather than merged with U0734."),
    "U0747": ("7d8d791c4de153314daf78176813be98c7ffe8915483d5fd70f19915d39abc48", "none", "outside_S7", "Explicit full-incidence indefinite planes on E times P1 times P1 and E^3, distinguishing full and primitive forms; independent controls, not refutations of primitive positivity."),
    "U0763": ("5847322412aadb5dd5397b6fb207899fadf4dbf9a3dddc0ea50b33ae97a35ec6", "none", "outside_S7", "Fermat-product primitive incidence polarization and its all-ample subclasses require separate geometric applications."),
    "U0764": ("f79f93312faa0b7f39c07b23763ef211518b2d8bf334d9897ca813a9267ef5c9", "none", "outside_S7", "Relative odd primitive projector/injection into abelian schemes and the actual normalized incidence divisor, including characteristic two, are additional hypotheses and conclusion."),
    "U0765": ("4fda908dda010655e2deff9a036e4051bf70012a4771da0fd1edfd8c3344be3c", "none", "outside_S7", "General relative geometric-form transfer permits a generic cohomological kernel and assumes injectivity only on special algebraic classes. S7's specific common-family split injection does not state this general theorem."),
    "U1101": ("e4c97e58a5e1fb4618e8aad36a3559c63b4eb40820598b81db0f03389b968a76", "none", "outside_S7", "The test deriving an even Hodge inequality from primitive incidence on E times V is a separate implication, not supplied by S7."),
}

OLD_LABELS = {
    "thm-bl-axis-transfer": ["thm:ch04-selected-axes", "thm:ch04-axes-hodge-transfer", "thm:ch04-axes-tate-transfer"],
    "eq-bl-parity": ["eq:ch04-axes-prescribed-parity"],
    "eq-bl-centres": ["eq:ch04-axes-forced-classes"],
    "eq-bl-centre-gram": ["eq:ch04-axes-raw-gram", "eq:ch04-axes-raw-diagonal"],
    "eq-bl-variable-dimension": ["eq:ch04-axes-residual-rank"],
    "eq-bl-axis-inverse": ["eq:ch04-axes-inverse-lefschetz"],
    "eq-bl-ambient-projector": ["lem:ch04-axes-lefschetz-all-powers"],
    "eq-bl-positive-ratio": ["prop:ch04-axes-positive-ratio", "eq:ch04-axes-ratio-second-form"],
    "eq-bl-cm-trace": ["rem:ch04-axes-cm-trace-model"],
}


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def read(name):
    p = RECORDS / INPUTS[name]
    if p.suffix == ".tsv":
        return list(csv.DictReader(p.open(encoding="utf-8", newline=""), delimiter="\t"))
    if p.suffix == ".json":
        return json.loads(p.read_text(encoding="utf-8"))
    return p.read_text(encoding="utf-8")


def jdump(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True)


def decision(family="none", coverage="not_assigned_in_this_comparison", limit="", evidence="metadata only"):
    return {"family": family, "coverage": coverage, "destination_labels": FAMILIES[family]["labels"],
            "covered_clause": FAMILIES[family]["covered"], "retained_limit_or_extra": limit,
            "review_exposure": evidence,
            "mathematical_admission": "none; proposed production coverage remains subject to root review"}


def main():
    if OUT.exists():
        raise SystemExit("Immutable output directory already exists; choose a new revision.")
    snapshots = {str(RECORDS / v): sha((RECORDS / v).read_bytes()) for v in INPUTS.values()}
    for rel, expected in PRODUCTION.items():
        p = TOME / rel
        actual = sha(p.read_bytes())
        assert actual == expected, (rel, expected, actual)
        snapshots[str(p)] = actual

    units = {r["unit_id"]: r for r in read("units")}
    for u, spec in UNIT_SPECS.items():
        assert units[u]["statement_sha256"] == spec[0], (u, units[u]["statement_sha256"], spec[0])
        assert sha(units[u]["statement_only"].encode()) == spec[0], (u, "pure-text hash mismatch")
    unit_links = defaultdict(list)
    for link in read("unit_occurrences"):
        unit_links[link["occurrence_id"]].append(link)

    can = {r["group_id"]: r for r in read("canonical")}
    core_by_hash = {h: (g, fam) for g, (h, fam) in CORE.items()}
    for g, (h, fam) in CORE.items():
        assert can[g]["statement_sha256"] == h

    labels = {}
    results = []
    citations = set()
    references = set()
    for rel in PRODUCTION:
        txt = (TOME / rel).read_text()
        lines = txt.splitlines()
        for c in re.findall(r"\\cite\w*(?:\[[^]]*\])*\s*\{([^}]+)\}", txt):
            citations.update(k.strip() for k in c.split(","))
        references.update(re.findall(r"\\(?:eqref|ref)\{([^}]+)\}", txt))
        for i, line in enumerate(lines, 1):
            for lab in re.findall(r"\\label\{([^}]+)\}", line):
                assert lab not in labels, (lab, "duplicate production label")
                labels[lab] = {"file": rel, "line": i}
        for m in re.finditer(r"\\begin\{(theorem|proposition|lemma|remark|corollary)\}(?:\[([^\]]*)\])?", txt):
            end = txt.find("\\end{" + m.group(1) + "}", m.end())
            assert end >= 0
            body = txt[m.start():end + len("\\end{" + m.group(1) + "}")]
            labs = re.findall(r"\\label\{([^}]+)\}", body)
            results.append({"environment": m.group(1), "title": m.group(2) or "", "labels": labs,
                            "file": rel, "line_start": txt.count("\n", 0, m.start()) + 1,
                            "line_end": txt.count("\n", 0, end) + 1,
                            "statement_sha256": sha(body.encode()), "statement": body,
                            "printed_number": "pending root integration and typesetting"})
    for f in FAMILIES.values():
        for lab in f["labels"]:
            assert lab in labels, lab
    for labs in OLD_LABELS.values():
        assert all(lab in labels for lab in labs)
    expected_citations = {"BCE-SGA4XVI", "CH03-BlochEGAIV31966", "CH03-Kunnemann1993",
                          "CH04-Chin2004", "CH04-DAddezio2020", "CH04-DeligneWeilII",
                          "CH04-EGAIV4", "CH04-Katz2004Moments", "CH04-MazurMessing1974",
                          "CH04-Oda1969", "CH04-Olsson2011", "CH04-Oort2014Lifting",
                          "CH04-SGA5VII", "CH04-SGA7II", "CH04-deCataldoMigliorini2005"}
    assert citations == expected_citations, ("citation census", citations ^ expected_citations)

    rows = []
    selected_full_records = []

    def add(pool, oid, original, d, *, source_id="", statement_hash="", locator="", inherited=None, links=None):
        idx = len(rows) + 1
        r = {"concordance_row": idx, "pool": pool, "occurrence_id": oid,
             "source_id": source_id, "statement_sha256": statement_hash,
             "source_locator": locator, "original_record_sha256": sha(jdump(original).encode()),
             "unit_ids": [x["unit_id"] for x in (links or [])], **d,
             "production_locators": {lab: labels[lab] for lab in d["destination_labels"]},
             "inherited_hashes": {k: v for k, v in original.items()
                                  if "sha256" in k and any(w in k for w in ["status", "check", "step", "original"])},
             "inherited_scope": inherited or {}}
        rows.append(r)
        if d["coverage"] != "not_assigned_in_this_comparison":
            selected_full_records.append({"concordance_row": idx, "original_record": original,
                                          "exact_unit_links": links or [], "comparison": d})

    def from_links(links):
        matched = []
        for link in links:
            u = link["unit_id"]
            if u in UNIT_SPECS:
                h, fam, cov, note = UNIT_SPECS[u]
                assert link["statement_sha256"] == h, (u, "link hash mismatch")
                matched.append((u, decision(fam, cov, note, "exact retained pure statement read; not its original proof")))
        if not matched:
            return decision(limit="No S7 destination assigned. Prior scope, ownership and witness limits are preserved; absence of a match is not a new mathematical exclusion proof.")
        if len(matched) == 1:
            return matched[0][1]
        # Multi-unit rows can never inherit a full-row decision from one unit.
        labs = list(dict.fromkeys(l for _, d in matched for l in d["destination_labels"]))
        d = decision(coverage="clause_only", limit="Multiple pure units: preserve each mapped clause and every unmapped clause.", evidence="exact listed pure units only")
        d["destination_labels"] = labs
        d["covered_clause"] = " | ".join(u + ": " + z["covered_clause"] for u, z in matched)
        d["retained_limit_or_extra"] += " " + " | ".join(u + ": " + z["retained_limit_or_extra"] for u, z in matched)
        return d

    # All canonical source occurrences, including version-sensitive exclusions.
    for group in read("canonical_bindings"):
        g = group["group_id"]
        cr = can[g]
        for original in group["occurrences"]:
            h = original["statement_sha256"]
            assert h == cr["statement_sha256"]
            if g in CORE:
                assert h == CORE[g][0]
                d = decision(CORE[g][1], "full_retained_S7_statement",
                             "Exact short retained statement; original source-version occurrence and inherited checks remain separate.",
                             "exact retained short statement and prior authorized inherited S7 proof comparison")
            else:
                d = decision(coverage="outside_S7", limit=cr["scope_decision"],
                             evidence="existing canonical scope statement/summary; no new proof review")
            add("canonical", original["occurrence_id"], original, d, source_id=original["id"],
                statement_hash=h, locator=original["source_file"] + ":" + original["logical_row"],
                inherited={"group_id": g, "target_coverage": cr["target_coverage"], "home": cr["proposed_home"]})

    formal = read("formal")
    for original in formal:
        h = original["statement_sha256"]
        if h == FORMAL_HASH:
            d = decision("transfer", "full_extracted_theorem_body",
                         "Identical theorem body in eight versions. Coverage is under the exact standalone S7 setup; surrounding setup/proofs of all historical versions were not newly read.",
                         "common exact theorem body read; version records individually preserved")
        else:
            d = decision(limit="Other formal statement; retained as an adjacent/other-target occurrence, with no S7 destination inferred from its name.")
        add("formal", original["statement_occurrence_id"], original, d,
            source_id=original["labels"], statement_hash=h,
            locator=original["source_file"] + ":" + original["line_start"] + "-" + original["line_end"],
            inherited={"version": original["version"], "quarantine": original["quarantine"]})

    for original in read("master_core"):
        oid = original["row_id"]
        links = unit_links[oid]
        if oid == "IDX-07884":
            assert original["source_statement_sha256"] == MASTER_HASH
            d = decision("transfer", "full_retained_S7_statement",
                         "Conditional transfer only; referring to the geometric setting does not discharge the ambient conjectures or add all-ample scope.", "complete retained formal statement read")
        elif oid == "IDEA-e98a5e048484a59c":
            d = decision(coverage="history_only", limit="Mixed statement/proof witness is withheld. Preserve the original idea and checks; method-family identity is not whole-witness admission.", evidence="locator and hashes only")
        else:
            d = from_links(links)
        add("master_core", oid, original, d, source_id=original["source_id"],
            statement_hash=original["source_statement_sha256"], locator=original["statement_locator"], links=links)

    for pool, bindings in read("scope_bindings").items():
        for binding in bindings:
            original = binding["original_occurrence"]
            links = binding["exact_unit_links"]
            sc = binding["scope_row"]
            d = from_links(links)
            add(pool, binding["occurrence_id"], original, d, source_id=sc["source_id"],
                statement_hash=sc["raw_or_structural_statement_sha256"],
                locator=sc["original_metadata_locator"], inherited=sc, links=links)

    incoming_raw = {r["occurrence_id"]: r for r in read("incoming_raw")}
    for original in read("incoming"):
        oid = original["occurrence_id"]
        d = decision(coverage="outside_S7", limit="S7 concerns realized rational algebraic classes in the stated axes. This incoming statement retains its exact separate family, equivalence relation, integral denominator, field, or historical-witness gate. " + original["individual_scope_reason"],
                     evidence="existing incoming adjudication and metadata; not a new proof of its full original witness")
        add("incoming_ch01_ch02", oid, {"adjudication": original, "original_transfer": incoming_raw[oid]}, d,
            source_id=original["source_id"], statement_hash=original["original_source_statement_sha256"],
            locator=original["source_table"] + ":" + original["logical_row"],
            inherited={"home": original["mathematical_home"], "history_and_ownership": original["history_and_ownership"],
                       "original_row_sha256": original["original_row_sha256"],
                       "witness_limit": original["inherited_witness_limit"]})

    for original in read("source001_joins"):
        h = original["statement_sha256"]
        if h in core_by_hash:
            g, fam = core_by_hash[h]
            d = decision(fam, "full_retained_S7_statement", "Exact statement-hash join; retain this join-table occurrence in addition to its canonical occurrence.", "exact retained statement matched, inherited proof slice already authorized")
        elif original["source_id"] == "B-LA:axes-transfer":
            d = decision(coverage="history_only", limit="Idea-version join retained; its mixed method wording is not admitted from the theorem-family ID.", evidence="metadata only")
        else:
            d = decision(limit="No exact S7 statement-hash match; prior join and scope remain unchanged.")
        add("source001_join", "SOURCE001-JOIN-" + original["join_table_row"], original, d,
            source_id=original["source_id"], statement_hash=h,
            locator=original["source_file"] + ":" + original["source_line"],
            inherited={"master_row_ids": original["master_row_ids"], "join_methods": original["join_methods"],
                       "version_state": original["version_state"]})

    for original in read("ideas"):
        if original["id"] != "B-LA:axes-transfer":
            continue
        d = decision(coverage="history_only", limit="Actual idea text withheld by intake; all source/version/idea/example hashes remain attached.", evidence="metadata only")
        add("idea_metadata", original["occurrence_id"], original, d, source_id=original["id"],
            statement_hash=original["idea_text_sha256"], locator=original["source_file"] + ":" + original["logical_row"])

    # Adverse controls derived directly from the matching rule and definitions.
    controls = []
    for a, b in [("CAN45", "CAN58"), ("CAN50", "CAN59")]:
        assert can[a]["source_id"] == can[b]["source_id"]
        assert can[a]["statement_sha256"] != can[b]["statement_sha256"]
        assert can[a]["statement_sha256"] not in core_by_hash
        assert can[b]["statement_sha256"] not in core_by_hash
        controls.append({"test": "same_id_distinct_versions_not_merged", "groups": [a, b], "passed": True})
    forms = [r for r in rows if r["pool"] == "formal" and r["statement_sha256"] == FORMAL_HASH]
    assert len(forms) == 8 and len({r["occurrence_id"] for r in forms}) == 8
    controls.append({"test": "eight_equal_statement_occurrences_preserved", "count": 8, "passed": True})
    h = CORE["CAN36"][0]
    altered = h[:-1] + ("0" if h[-1] != "0" else "1")
    assert altered not in core_by_hash
    controls.append({"test": "one_digit_hash_change_fails_closed", "passed": True})
    assert not from_links([{"unit_id": "UNREVIEWED", "statement_sha256": h}])["destination_labels"]
    controls.append({"test": "unknown_unit_cannot_borrow_known_hash", "passed": True})
    assert len({(r["pool"], r["occurrence_id"]) for r in rows}) == len(rows)
    controls.append({"test": "all_pool_occurrence_pairs_unique", "passed": True})
    assert sum(r["pool"] == "canonical" and r["inherited_scope"]["group_id"] in CORE for r in rows) == 42
    assert sum(r["pool"] == "incoming_ch01_ch02" for r in rows) == 86
    controls.append({"test": "core_42_and_incoming_86_preserved", "passed": True})

    # No broad claimed admission is generated from a mere alias, summary or
    # occurrence count. Every surviving source file is also hash-guarded below.
    now = datetime.now(timezone.utc).isoformat()
    packet = {
        "identity": IDENTITY, "phase": PHASE, "created_utc": now,
        "status": "Proposed integration/concordance only; no master changes and no compile.",
        "input_hashes": snapshots, "production_candidates": PRODUCTION,
        "production_order": list(PRODUCTION), "families": FAMILIES,
        "core_groups": {g: can[g] for g in CORE},
        "reviewed_units": {u: {"source": units[u], "comparison": UNIT_SPECS[u]} for u in UNIT_SPECS},
        "all_canonical_scope_rows": list(can.values()),
        "current001_formal_scope_map": read("formal_current"),
        "old_label_destinations": OLD_LABELS,
        "production_label_locations": labels,
        "external_references": sorted(references - labels.keys()),
        "citation_keys": sorted(citations),
        "occurrence_count": len(rows), "counts_by_pool": dict(Counter(r["pool"] for r in rows)),
        "counts_by_coverage": dict(Counter(r["coverage"] for r in rows)),
        "selected_original_records": selected_full_records,
        "adverse_controls": controls,
        "no_independent_proof_claim": True,
        "new_source_openings_this_concordance": "No new external primary opening. The previously frozen source ledger and revision-10 Kunnemann check are retained. Current001 labels were reread only in the already authorized 975-1364 slice.",
        "review_bounds": "The explicitly listed pure units and core short statements were read. Other rows are retained by inventory metadata, inherited root scope and exact locators; they are not newly proof-reviewed. Some broad terminal outputs were truncated and are not represented as full reading.",
        "history_policy": "No original status/check/proof hash is overwritten. No all-ample, critical-equivalence, primitive-incidence, general lifting, equivariant or special-spectrum statement is promoted by S7 family identity.",
        "primary_ledger": read("source_ledger"),
    }
    OUT.mkdir(parents=True)
    (OUT / "INTEGRATION_PACKET.json").write_text(json.dumps(packet, ensure_ascii=False, indent=2) + "\n")
    (OUT / "PRODUCTION_RESULTS.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    columns = list(rows[0])
    for filename, subset in [
        ("OCCURRENCE_CONCORDANCE.tsv", rows),
        ("S7_DESTINATIONS.tsv", [r for r in rows if r["destination_labels"]]),
        ("ADJACENT_AND_UNASSIGNED.tsv", [r for r in rows if not r["destination_labels"] or r["coverage"] in ["clause_only", "specialization_only"]]),
    ]:
        with (OUT / filename).open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=columns, delimiter="\t", lineterminator="\n")
            w.writeheader()
            for r in subset:
                w.writerow({k: jdump(v) if isinstance(v, (list, dict)) else v for k, v in r.items()})
    (OUT / "ADVERSE_CONTROLS.json").write_text(json.dumps(controls, ensure_ascii=False, indent=2) + "\n")
    for p, h in snapshots.items():
        assert sha(Path(p).read_bytes()) == h, (p, "input changed during generation")
    print(json.dumps({"directory": str(OUT), "utc": now, "counts_by_pool": packet["counts_by_pool"],
                      "counts_by_coverage": packet["counts_by_coverage"], "occurrences": len(rows),
                      "reviewed_units": len(UNIT_SPECS), "production_results": len(results),
                      "external_references": packet["external_references"], "controls": controls}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
