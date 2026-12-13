#!/usr/bin/env python3
"""Freeze bounded root reviews without rewriting any earlier proof or master."""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
REC = ROOT / "records"
NOW = datetime.now(timezone.utc).isoformat()
MODEL = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no human check"

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def item(rel, expected=None):
    p = ROOT / rel
    result = {"path": rel, "sha256": sha(p), "bytes": p.stat().st_size}
    if expected is not None:
        assert result["sha256"] == expected, (rel, result["sha256"], expected)
    return result

def save(name, value):
    p = REC / name
    assert not p.exists(), p
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
    return item("records/" + name)

original = json.loads((REC / "CH03_BLIND_KS_NEW_METHOD_CONTROLS.json").read_text())
rerun = json.loads((REC / "CH03_BLIND_KS_NEW_METHOD_CONTROLS_ROOT_RERUN.json").read_text())
assert original["groups"] == rerun["groups"]
assert original["program_sha256"] == rerun["program_sha256"]
assert original["counts"] == rerun["counts"] == {"positive": 16, "negative": 11, "total": 27}
assert original["all_expected_outcomes_verified"] and rerun["all_expected_outcomes_verified"]
ks = save("CH03_BLIND_KS_SUPPLEMENT_ROOT_COMPARISON.json", {
    "created_utc": NOW, "reader": "/root", "model": MODEL,
    "read_scope": {
        "supplement": "All 879 lines, in three bounded readings 1–286, 287–568, 569–879 before this record; opening independently revisited afterward.",
        "control_program": "All 591 lines in bounded readings 1–260 and 261–591; rerun unmodified; mathematical output compared exactly.",
        "chronology": "Root wrote the separate before-new-supplement derivation after exposure to the worker's first derivation and a high-level volume identity. This comparison is not called blind. The worker's original statement-only freeze is preserved separately."
    },
    "inputs": [
        item("records/derivations/ch03_blind_ks_full_clifford_supplement.tex", "3806720da08ae7b72fbcfed92bc2c9622bf28d60a90579b3cabda712d2696c5b"),
        item("records/derivations/ch03_ks_saturation_root_before_new_supplement.md", "dade8200066719a023613d5e09e1e09524ed0eba0a35b42a55e4d880c2008473"),
        item("code/ch03_blind_ks_new_method_controls.py", "9e3aa8cb83cfa5ff0eeee54159159b807765050366360cb952ab9478436fcc1a"),
        item("records/CH03_BLIND_KS_NEW_METHOD_CONTROLS.json", "525365dcea02e790ddabe79a32198a4572a089bda4e8b51442ff43c9f21e1172"),
        item("records/CH03_BLIND_KS_NEW_METHOD_CONTROLS_ROOT_RERUN.json", "3b20bc55b323d7214b9664604bab9c375f574cadbf3f33bef543ba16b618a078")
    ],
    "mathematical_comparison": {
        "odd_real": "Anticommuting coefficient matrices have nonzero scalar squares; anticommuting a dependence with each matrix isolates its coefficient. Two-sided full multiplicity actions therefore prescribe all copies independently.",
        "even_real": "Full regular Clifford module contains all chirality tuples; one-factor transitions have multiplicity one, and nonisotropic multiplication is invertible, so no required block vanishes.",
        "cm": "The full GL centers distinguish exterior-degree tuples; the adjacent wedge and contraction transitions include relative dimension one. Replacing U by SU would not justify this argument.",
        "second_method": "An auxiliary even-dimensional full Clifford algebra gives A tensor A-op = End(A). Invariant volume conjugation isolates each real factor, or CM degree idempotents isolate adjacent blocks. Finite amplification descends the result.",
        "amplification": "The matrix-unit proof works for every nonzero auxiliary matrix, including noninvertible rank-one matrices; zero fails.",
        "forms": "Complex polynomial square root is equivariant; the connected fiber product removes the sign ambiguity. A rational invertible intertwiner exists by a nonempty rational determinant open. This proves an isomorphism of full weight-one Hodge modules, not necessarily of rational Clifford algebras.",
        "cycles": "The two-slot action requires the polarization-conjugated dual on the second slot. Primitive-to-transcendental compression R and S obey R gamma_V(x) S = gamma_T(x). An explicit algebraic transcendental projector and ordered H1 tensor H1 projector are requested in a separate addendum to obtain the pure full cohomology class."
    },
    "controls": {"counts": rerun["counts"], "groups_equal": True, "program_hash_equal": True,
        "only_differing_metadata": [k for k in original if original[k] != rerun[k]],
        "scope": "Exact finite mechanism controls, not proofs in all dimensions or an independent root program."},
    "decision": "No internal mathematical gap found in the two saturation methods or full-form comparison at the written scope. Retain both methods. Keep classical Clifford/exterior facts as cited known inputs in production, preserving the complete independent derivation in records.",
    "remaining": ["Separate surface-cover and global-family addendum", "Explicit pure transcendental cycle projectors", "Production integration and both-edition LuaLaTeX/visual checks"],
    "master_mutation": False
})

surface = save("CH03_BLIND_SURFACE_PRIMARY_AUDIT_ROOT_READ.json", {
    "created_utc": NOW, "reader": "/root", "model": MODEL,
    "inputs": [
        item("code/ch03_blind_surface_local_obstruction_primary_audit.md", "c798e3f1b4db1e0a6baa72283b69269db78c76f20485dcf2e764bcf8fef0ba98"),
        item("code/ch03_blind_surface_local_obstruction_primary_audit_receipt_2026-12-05.json", "c19943a0959896ebb367d3ffc19983d7302985ecf233bdd92d58300c87cee414")
    ],
    "read_scope": "All 555 lines of the audit in bounded sections 1–205, 206–410, 411–555; receipt core/exposure/artifact sections read. Individual source files are attributed to the worker's actual openings, not claimed as new root primary readings.",
    "root_comparison": [
        "Finite-free elimination with EGA IV 11.3.7 proves the flat-sheaf locus over arbitrary bases; properness promotes a fiber neighborhood to a base neighborhood.",
        "FGA's locally noetherian test-base restriction is expressly retained and extended by EGA IV 11.2.6–11.2.7 descent.",
        "The family square-zero loop/supertrace calculation supplies a distinct map-level proof of determinant trace beyond the pointwise STV proposition; quotient versus kernel sign is recorded.",
        "Cofactor maps are compatible with bases, stabilization and homotopy; finite-flat residual duals give the required Ext0/Ext1 vanishings without removing noetherian hypotheses from a duality theorem.",
        "Projective Quot supplies the equivariant Grassmannian embedding and two-term global presentation required in original BF/GP formulations.",
        "The fixed morphism is invariant obstruction to invariant restricted cotangent to actual fixed cotangent; no false equality of those cotangent complexes is asserted.",
        "The derived determinant square gives a compatible relative triangle and checks Manolache's hypotheses; its target uses arrow-Quot obstruction theory."
    ],
    "decision": "Targeted local applicability gates are closed at the stated finite-presentation and base-flat scope. These are substantive auxiliaries, not a successful strict main-theorem reproof.",
    "next": "Separate pre-comparison reconstruction and exposed audit of the global diagonal coefficient; preserve all original failures and freezes.",
    "master_mutation": False
})

bloch = save("CH03_SECOND_BLIND_BLOCH_ROOT_READ.json", {
    "created_utc": NOW, "reader": "/root", "model": MODEL,
    "inputs": [
        item("records/derivations/ch03_bloch_second_blind_first_derivation.md", "a9a6997333b76d82f7a10838e6d95eb3bfb7ec3541ffa3b77f88d9c7da8bc10a"),
        item("records/derivations/ch03_bloch_second_blind_exposure_receipt.json", "6a0206148665f03dcbdf85e6dc368425f1a34f5fbacbc223d46f5a1c75168ec8"),
        item("records/derivations/ch03_bloch_second_blind_postseal_verification.md", "e11a9f588ad55269af3ff47dc68343cd0547e9387049d5fb82e80b9270c6fd27"),
        item("records/derivations/ch03_bloch_second_blind_postseal_exposure_addendum.json", "833c999294d904290359618b785a6da822b5bda0679ddd7bfaf6847906557120")
    ],
    "read_scope": "Complete first derivation, complete post-seal primary verification, original exposure receipt, post-seal exposure addendum, and final manifest.",
    "outcome": "Unsuccessful strict statement-only reconstruction of either unrestricted surface conclusion. The rational homologically trivial residual idempotent and its identity action on degree-zero cycles are correctly derived; its nilpotence/vanishing is not proved.",
    "controls": "Exact mathematical P2/projective-bundle and elliptic ruled double-cover controls, not a numerical computation; no false computational certificate attributed.",
    "exposure": "Only A and B before sealing. Post-seal broad queries showed AI/project and Guletskii abstract snippets; none of those proofs was read by this worker.",
    "qualification": "A failed independent reconstruction is neither a counterexample nor a located gap in a different candidate proof. The two notions remain separate.",
    "master_mutation": False
})

for path, para in [
    (ROOT / "records/HOW_THE_RUN_WORKED.md", "\n\n## Post-checkpoint-11 root review, " + NOW + "\n\nThe full Clifford supplement was read and its exact finite controls rerun: 16 positive and 11 negative controls agree in every mathematical field. Its multiplicity-space and invariant-Clifford proofs are distinct and will both be retained; classical representation facts will be cited at exact opened locators. The separate surface local-primary audit closes the finite-presentation, nonreduced-base, trace, fixed-morphism and relative-pullback applicability gates. A second strictly statement-only surface attempt remains unsuccessful, at the residual projector. A new proposed-proof literature lead, Guletskii 2512.12451v1, was opened; a separate root diagnostic tests its p.15 passage from a balanced correspondence to one generic point. No failure is relabelled as a success.\n"),
    (ROOT / "DECISIVE_STEPS.md", "\n\n## Full Clifford saturation: second independent method and root rerun\n\nThe decisive real-odd step is linear independence of the nonzero-square anticommuting multiplicity matrices. Replacing one by a repeated matrix halves the tested two-sided span; deleting right actions also fails. The alternative Clifford-bimodule method isolates factors by invariant volumes and the correct parity sign: the opposite sign fails every tested basis identity, while replacing SO factors by O factors removes the necessary volume invariants. Nonzero rank-one amplification preserves saturation; zero amplification does not. Exact root rerun: 16 positive, 11 negative, all expected outcomes. See the dated root-comparison receipt for program hashes and exposure limits.\n"),
    (ROOT / "REPORT.md", "\n\n### Post-checkpoint-11 proof reviews\n\nThe full Clifford saturation supplement and all 27 exact mechanism controls have passed root comparison and an unchanged-program rerun; both distinct proof methods are retained for integration. The later local surface obstruction-theory audit supplies the missing precise applicability arguments for arbitrary base-flat finite-presentation families and actual fixed/relative obstruction morphisms. The second strict statement-only surface main-theorem attempt failed at the same substantive residual-projector gate; it is recorded as unsuccessful. This does not by itself identify an error in the separately checked candidate argument. Chapter 3 is not yet admitted and the global surface draft is still not an input of either edition.\n")
]:
    with path.open("a") as f:
        f.write(para)

print(json.dumps({"created_utc": NOW, "records": [ks, surface, bloch]}, indent=2))
