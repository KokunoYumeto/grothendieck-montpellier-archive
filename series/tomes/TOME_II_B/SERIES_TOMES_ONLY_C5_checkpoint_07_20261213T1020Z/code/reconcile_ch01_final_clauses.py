"""Record explicit dispositions after the final exposed Chapter 1 clause review.

This changes only the proposal-update packet; it does not admit inventory rows.
Each listed row was read in full.  There is no keyword-based status promotion.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "code/ch01_final_placement_updates.json"
updates = json.loads(PATH.read_text())
baseline = json.loads((ROOT / "records/CH01_PLACEMENT_INPUTS.json").read_text())["baseline_admissions"]


def set_rows(numbers, **decision):
    for number in numbers.split():
        rid = "IDX-" + number
        assert rid not in baseline, "Do not replace an existing explicit admission."
        updates.setdefault(rid, {}).update(decision)


set_rows(
    "02188 02653 02909",
    target="def:epsilon-graded-bivariant-monoid; prop:epsilon-monoid-kernel-calculus; ex:epsilon-exterior-monoid; sec:unfinished-bivariant-monoids",
    math_status="proved sufficient epsilon-monoid formulation with odd components and even pushforward shifts; historical wider formulation distinguished",
    decision_action="admit_qualified_with_formulation_residual",
    reason="A central terminal epsilon with epsilon squared equal to one supplies coherent graded commutation. The projection formula forces epsilon-equivariance; the parity involution is multiplicative on the whole graded monoid and commutes with even-shift pushes. Ordered convolution, units, action, signed interchange and transpose are proved without addition. The typed-zero exterior model verifies the actual product and graph exchanges, and its negative controls distinguish epsilon from the parity involution and expose loss of projection-formula coherence.",
    remaining_gap="No claim is made that unspecified degreewise involutions uniquely determine epsilon or that the historical blank axioms are recovered. Arbitrary odd pushforward shifts require separately coordinated projection, tensor and exchange conventions; this does not leave a proof gap in the stated even-shift theorem.",
    gate_ids="F-ODD-PUSH",
)

set_rows(
    "02195 02934 02935",
    target="cor:diagonal-coproduct; prop:finite-set-reconstruction; thm:special-bivariant-equivalence; cor:partition-diagonal-not-tensor; sec:degenerate-diagonal-formulation",
    math_status="finite-projective even-trace Frobenius package proved; wider degenerate-diagonal proposal explicitly retained as an unspecified formulation",
    decision_action="admit_qualified_with_formulation_residual",
    reason="The diagonal/coproduct statement covers finite projective algebras over a commutative ring with perfect even trace, and recovers the multiplication adjoint from its value at one. The final subsection expressly separates the wider source request. The partition system shows that fold pushforward need not lie in the singleton tensor-product image; imposing both finite contraction identities forces a finite dual basis and perfectness, hence does not describe genuinely degenerate gauges.",
    remaining_gap="A broader degenerate statement must specify the diagonal's ambient object, its replacement or contraction axioms, and its morphisms. The retained source supplies no completed quantifiers for that formulation; no precise asserted theorem is left without a proof.",
    gate_ids="F-DEGENERATE-DELTA",
)

set_rows(
    "02663",
    target="cor:diagonal-coproduct; prop:finite-set-reconstruction; thm:special-bivariant-equivalence",
    math_status="proved finite-projective commutative Frobenius diagonal and special-system reconstruction",
    decision_action="propose_admission",
    reason="The exact retained item asks for recovery in the special commutative Frobenius setting. The finite-projective coefficient-ring corollary identifies the diagonal and recovers the multiplication adjoint from its value at one; counits, coassociativity and symmetry follow by adjunction. The special finite-set reconstruction is separately proved. No additional degenerate-gauge theorem is asserted by this precise retained item.",
    remaining_gap="Ungraded commutative algebras are the trace-degree-zero case. The printed graded extension retains the even-trace premise; no arbitrary odd-trace finite-set convention is inferred.",
    gate_ids="",
)

set_rows(
    "02931",
    target="known:hua-special-target; thm:special-bivariant-equivalence; prop:finite-set-reconstruction",
    math_status="proved graded even-trace construction and verified cited ungraded tensor-power equivalence over an arbitrary field",
    decision_action="propose_admission",
    reason="The explicit paragraph following the ungraded special-target theorem states Hua Theorem 1.2(2): over any field, P maps to its nonempty finite tensor powers with fibrewise multiplication, product gauges and trace-adjoint pushforwards, inverse to singleton evaluation on special systems. Thus the original ungraded field scope is preserved. The chapter's separate full proof supplies the graded-commutative even-trace extension.",
    remaining_gap="No field-characteristic restriction is silently added to the ungraded result. This does not claim reconstruction of arbitrary degenerate systems, or a compiled Lean certificate.",
    gate_ids="",
    evidence_grade="full retained indexed statement plus opened pinned Hua Theorem 1.2(2) and its proof",
)

set_rows(
    "05403",
    target="known:hua-special-target; thm:special-bivariant-equivalence; ex:partition-singleton; cor:partition-diagonal-not-tensor",
    math_status="known arbitrary-source/special-target theorem placed at its exact ungraded scope; indexed faithfulness wording corrected to fullness",
    decision_action="propose_admission",
    reason="Hua Theorem 1.2(1), with its full opened proof, allows arbitrary source and special target over any field on nonempty finite sets. The printed statement now makes the pullback a unital algebra homomorphism and uses only target Kunneth inversion and target perfectness. The text correctly explains that Counterexample 1.4 obstructs extension of a singleton morphism: it refutes unrestricted fullness and reconstruction, not faithfulness alone. The indexed word faithfulness is retained verbatim in the original-statement column and explicitly corrected here.",
    remaining_gap="No Lean source was opened, compiled or certified. The separate wider diagonal-axiom proposal is expressly identified in sec:degenerate-diagonal-formulation and is not promoted to an unrestricted equivalence.",
    gate_ids="",
    evidence_grade="full indexed finding plus newly opened commit-pinned primary theorem and proof; its overstrong faithfulness phrase corrected",
)

set_rows(
    "03401",
    target="prop:abelian-additivity; known:dual-abelian-functor; eq:abelian-exterior",
    math_status="recovered editorial additive, dual-functor, faithful-H1 and exterior-algebra clauses all reconciled",
    decision_action="admit_recovered_editorial_scope",
    reason="The abelian-additivity proposition and exterior cohomology formula cover the additive and faithful H1 assertions. The cited paragraph known:dual-abelian-functor defines f^vee by pullback of algebraically trivial line bundles, proves reversal of composition and identities, and states natural biduality. The exact-ID lead does not include the separate zero-cycle quotient merely linked through an atomic items array.",
    remaining_gap="The original SA06-297 item body is absent. This admission concerns the actual exact-ID editorial lead; known:dual-abelian-functor is a cited classical statement, not a separately claimed new theorem.",
    gate_ids="D-ORIGINAL-BODY",
    evidence_grade="ID-only source index plus exact-ID inherited editorial lead; original item body absent",
)

set_rows(
    "02664 02936",
    target="thm:special-bivariant-equivalence",
    math_status="proved smooth-proper finite-power realization under the explicitly stipulated cohomological axioms",
    decision_action="propose_admission",
    reason="The theorem now expressly applies to every pure-dimensional smooth proper variety with the stated Kunneth, Poincare duality, trace and compatible push-pull axioms, with even trace dimension twice its dimension. Smooth projective varieties in a chosen Weil theory are a particular case. No H0 equals the coefficient field or connectedness premise is introduced.",
    remaining_gap="Pure dimension and the stipulated cohomological axioms remain explicit. No arbitrary mixed-dimensional or merely proper cohomology extension is inferred.",
    gate_ids="",
)

set_rows(
    "02667 02927",
    remaining_gap="The reviewed target-typing corollary uses B and correctly describes the current supplied page-036 text. No new facsimile judgment or reading flag is justified; the earlier phi_A alarm belongs to an older index/reading-note witness.",
)

set_rows(
    "03314",
    reason="The printed paragraph explicitly gives Cech H0(X,H^q(M))=0 for q>0. SGA4 V Proposition 3.1 makes the associated sheaf zero; the proof of Corollary 3.4 uses separatedness of the Cech-H0 presheaf to conclude it is zero (precise current citation pp.26-27). This is correctly separated from vanishing of the original higher-derived presheaf.",
)

# Exposed review of the final one-generator odd-trace obstruction.  The
# stronger negative statement is attached explicitly, without promoting any
# unrestricted alternative odd-shift convention to a proved theorem.
odd_bases = {
    "IDX-02183": (
        "prop:abstract-graded-kernel-signs; prop:ordinary-tensor-trace",
        "The even-shift theory proves associativity, graph actions, transpose and tensor interchange for every homogeneous kernel parity. The separate ordinary tensor-adjoint formula is valid for arbitrary trace parity.",
    ),
    "IDX-02898": (
        "prop:abstract-kernel-category; prop:abstract-graded-kernel-signs",
        "The ungraded and even-shift associativity proofs expand both parenthesizations to the same ordered fourfold integrand, using only the actual product exchanges, projection formula and functorial pushforward.",
    ),
    "IDX-02902": (
        "prop:abstract-kernel-graphs-tensor; prop:abstract-graded-kernel-signs",
        "The ungraded and even-shift external-kernel proofs separate product integrations and supply the precise homogeneous interchange sign, with the stipulated coherent tensor symmetry.",
    ),
}
negative_reason = " The final H=Lambda(x) odd-trace example proves that keeping ordinary scalar product traces, left-test adjoints, kernel-left action and unchanged later-left convolution yields parity as diagonal action and a nonzero associator. It also exposes the failed unsigned product square. The separate trace-symmetry obstruction assumes a field of characteristic different from two."
for rid in ("IDX-02183", "IDX-02188", "IDX-02653", "IDX-02898", "IDX-02902", "IDX-02909"):
    row = updates.setdefault(rid, {})
    if rid in odd_bases:
        target, reason = odd_bases[rid]
        row.update(
            target=target,
            reason=reason,
            math_status="proved exact even-shift scope; unchanged ordinary-trace odd extension refuted",
            remaining_gap="A different odd-shift theory must specify projection, tensor, symmetry and exchange conventions together. The counterexample does not rule out every such coherent alternative, and it is not claimed to satisfy the even-shift unsigned exchange axioms.",
            decision_action="admit_qualified_with_formulation_residual",
            gate_ids="F-ODD-PUSH",
        )
    row["target"] += "; ex:odd-trace-kernel-obstruction"
    row["reason"] += negative_reason
    if rid not in odd_bases:
        row["math_status"] += "; unchanged ordinary-trace odd extension refuted"

PATH.write_text(json.dumps(updates, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"path": str(PATH), "explicit_update_rows": len(updates)}, indent=2))
