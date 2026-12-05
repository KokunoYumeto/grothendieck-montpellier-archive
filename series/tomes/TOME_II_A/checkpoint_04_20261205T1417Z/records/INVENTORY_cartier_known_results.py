#!/usr/bin/env python3
"""Register statement-level classical inputs accepted in the Cartier chapter.

Locators and source scopes are taken from the current chapter and its accepted
source/referee records. This is coverage registration, not a second source audit.
"""
import csv
import hashlib
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
DATA = [
    ("ega-p-bases", "TomeAEGAIV1", "EGA IV, 0-IV 21.1.5–21.1.7, pp.155–156", "lem:c-trace-differential-basis",
     "For a characteristic-p map A→B with Λ=A B^p and B finite type over Λ, a differential basis dx_1,…,dx_n of Ω^1_B/A gives the Λ-basis x^α, 0≤α_i<p, of B; finite locally free differentials supply local p-bases in this finite-type setting.",
     "This is the exact finite-type input preceding the trace calculation; the coefficient ring Λ is retained."),
    ("relative-cartier", "TomeAKatz1970", "Katz 1970, Theorem 7.2, pp.200–202; §7.3 conventions", "thm:c-trace-cartier",
     "For a smooth morphism in characteristic p, relative Cartier identifies Ω^j_Xprime/S with the degree-j cohomology sheaf of F_*Ω^•_X/S, with the relative Frobenius twist on scalars.",
     "This supplies the cohomology-sheaf isomorphism used in the trace and conjugate-sequence arguments; ordinary cochains and their Cartier cohomology are distinguished."),
    ("de-rham-trace", "TomeAStacksCartier", "Stacks Project Lemma 50.19.5, Tag 0FW2", "eq:c-trace-lower-gysin",
     "The trace map on the de Rham complexes for relative Frobenius of a smooth pure n-dimensional morphism is zero in degrees below n and is surjective in degree n; its top component is Cartier.",
     "The chapter states the degree distinction explicitly at the lower-Gysin display."),
    ("finite-hom-counit", "TomeAStacksFiniteDuality", "Stacks Project §49.5, Tag 0FKW", "eq:c-trace-adjunction",
     "Finite duality identifies the dualizing module of a finite algebra with the appropriate Hom module; the trace counit is evaluation at 1.",
     "This is the adjunction convention used to fix the finite trace, including the nonsmooth cohomology map."),
    ("tate-ci-normalization", "TomeAStacksFiniteDuality", "Stacks Project Proposition 49.13.2, Tag 0FKD", "thm:c-trace-cartier",
     "For a finite flat relative complete intersection, the Tate/Koszul construction gives the duality isomorphism with its ordered-equation determinant convention.",
     "The chapter applies the complete-intersection normalization to T_i^p−t_i; its coefficient formula is then checked explicitly."),
    ("finite-ci-flatness", "TomeAStacksIntersection", "Stacks Project Lemma 49.12.2, Tag 0BWD", "subsec:c-trace-residues",
     "A quasi-finite algebra cut out by n equations in a smooth relative n-dimensional algebra is flat in the cited complete-intersection criterion; a finite such intersection is finite locally free.",
     "Exactly n equations and relative dimension n are stated before the residue construction."),
    ("normalized-verdier", "TomeANayakSastry2019", "Nayak–Sastry 2019, Proposition 4.2.2 pp.22–23 and Theorem 5.4.8 p.29", "thm:c-trace-cartier",
     "Over noetherian bases the unit coordinate-residue convention fixes Verdier's smooth duality isomorphism ω_f[n]≃f^!O_S.",
     "This fixes the unit and sign of the smooth duality identification used throughout the chapter."),
    ("smooth-finite-compatibility", "TomeANayakSastry2019", "Nayak–Sastry 2019, Propositions 9.1.10 pp.48–49 and 9.2.11(iv) pp.55–56", "thm:c-trace-cartier",
     "The finite complete-intersection trace and normalized smooth duality identifications are compatible through the cited residue/transitivity comparison.",
     "The opened body locators supply the normalization bridge between finite Hom duality and top-form Cartier."),
    ("proper-trace-base-change", "TomeASastry2004", "Sastry 2004, Remark 2.3.2 and equation (2.5), pp.738–739; Theorem 2.3.5(a)–(b), p.740", "prop:c-trace-derived-transpose",
     "For proper smooth maps of noetherian schemes, the normalized relative dualizing sheaves and proper traces commute with arbitrary base change, including nonflat Frobenius base change.",
     "The noetherian and proper smooth hypotheses are kept; this is the base-change input in the derived transpose."),
    ("proper-trace-residues", "TomeANayakSastry2019", "Nayak–Sastry 2019, diagram (4.1.5), p.22, and §5.1, p.24", "eq:c-trace-hodge-pairing",
     "Under the normalized proper duality trace, a class given by local principal parts along a section is evaluated by the corresponding local residue.",
     "This is the precise trace/residue compatibility used in the characteristic-two Čech square argument."),
    ("relative-perfect-duality", "TomeAStacksRelativeDuality", "Stacks Project Remark 48.12.6, Tag 0G81; Lemma 48.15.7, Tag 0BRT", "prop:c-trace-derived-transpose",
     "For a proper smooth pure n-dimensional morphism and a perfect complex M, evaluation followed by proper trace gives the relative duality between Rf_*M and Rf_*(M^∨⊗ω_f[n]).",
     "The chapter works first in the derived category; a perfect pairing on individual cohomology modules needs the separately stated base-change and local-freeness hypotheses."),
    ("curve-cohomology-base-change", "TomeAStacksHodge", "Stacks Project Lemmas 50.24.2–50.24.3, Tags 0G8H–0G8I", "thm:c-trace-curve-sequences",
     "For a proper smooth geometrically connected curve family over a noetherian characteristic-p base, on a constant-genus component the Hodge cohomology bundles are locally free and commute with arbitrary base change, with f_*O_X=O_S and R^1f_*ω_X/S≃O_S.",
     "These are the family hypotheses used before the Hodge and conjugate short exact sequences."),
    ("top-hodge-differential", "TomeAStacksTopDifferential", "Stacks Project Lemma 50.24.4, Tag 0G8J", "thm:c-trace-curve-sequences",
     "The top relative Hodge differential vanishes in the cited proper smooth setting; for curves, d:R^1f_*O_X→R^1f_*ω_X/S is zero.",
     "This is the non-fibrewise vanishing input needed over nonreduced bases."),
    ("de-rham-poincare-duality", "TomeAStacksDeRhamDuality", "Stacks Project Proposition 50.24.5, Tag 0G8K", "eq:c-trace-hodge-pairing",
     "Relative de Rham cup product followed by trace gives Poincaré duality for a proper smooth morphism in the cited setting.",
     "The chapter compares its explicit sign convention and curve pairing with this established duality."),
    ("curve-riemann-roch", "TomeAStacksRiemannRoch", "Stacks Project Lemma 53.5.2, Tag 0BS6", "prop:c-trace-theta-line",
     "For a smooth proper geometrically connected curve of genus g, deg ω=2g−2; hence a line Q with Q^⊗2≃ω has degree g−1.",
     "This supplies the degree calculation for the characteristic-two line on the Frobenius twist."),
    ("separable-smooth-points", "TomeAStacksSmoothPoints", "Stacks Project Lemma 33.25.6, Tag 056U", "prop:c-trace-imperfect-quantifier",
     "Closed points with finite separable residue field are dense on a nonempty smooth finite-type scheme over a field. In particular every such scheme over a separably closed field has a rational point.",
     "This is the established geometric input to the imperfect-field quantifier correction."),
    ("etale-local-sections", "TomeAStacksSmoothPoints", "Stacks Project Lemma 37.38.6, Tag 055U", "eq:c-trace-hodge-pairing",
     "Smooth morphisms admit sections étale locally at their points; applying this to (X×_S X) minus the diagonal produces two disjoint sections locally for the smooth curve family.",
     "The stated application constructs the two-section cover used in the Čech alternation argument."),
    ("positive-degree-ample", "TomeAStacksAmpleSections", "Stacks Project Lemma 33.44.14, Tag 0B5X", "eq:c-trace-hodge-pairing",
     "A line bundle on a proper curve is ample when its degree on each irreducible component is positive, in the hypotheses of the cited criterion.",
     "A section divisor has positive degree on the geometrically connected smooth fibres in the chapter."),
    ("fibrewise-ample-family", "TomeAStacksAmpleSections", "Stacks Project Lemma 37.50.3, Tag 0D2S", "eq:c-trace-hodge-pairing",
     "Ampleness on a fibre of a proper finitely presented family extends over a suitable open neighborhood of that base point, as in the cited relative ampleness criterion.",
     "Together with positive fibre degree this yields the relative ampleness used to make section complements affine locally on the base."),
    ("verschiebung", "TomeASGA3VIIA", "SGA 3, Exposé VII-A, §4.3", "eq:c-trace-picard-verschiebung",
     "For the commutative smooth group scheme in characteristic p, Verschiebung is compatible with relative Frobenius and their two composites are multiplication by p, with the appropriate twist.",
     "The chapter uses this defining relation and faithful flatness of smooth relative Frobenius to identify Picard pullback with Verschiebung."),
    ("restricted-p-operation", "TomeASGA3VIIA", "SGA 3, Exposé VII-A, §6.2", "eq:c-trace-restricted-p",
     "The restricted p-operation on the Lie algebra is given by the cited symmetric-infinitesimal-variable construction; for Picard Čech tangent classes the resulting operation is [a_ij]^[p]=[a_ij^p].",
     "The chapter writes out the transition-function computation in the cited construction's convention."),
    ("raynaud-quotient-pairing", "TomeARaynaud1982", "Raynaud 1982, §4.1 p.118; standing field hypotheses p.103", "prop:c-trace-quotient-pairing",
     "For a proper smooth connected curve over an algebraically closed characteristic-p field, Cartier descends the pairing (f,g)↦C(f dg) to the functions-modulo-constants quotient and gives its Serre self-duality.",
     "This is the geometric classical antecedent. The arbitrary coefficient-ring formula and its characteristic-two qualification are stated and checked explicitly in the chapter."),
    ("raynaud-theta-line", "TomeARaynaud1982", "Raynaud 1982, §4.1 p.118", "prop:c-trace-theta-line",
     "In characteristic two the rank-one quotient F_*O_X/O_Xprime on the Frobenius twist is canonically a square root of ω_Xprime for the proper smooth curve in Raynaud's setting.",
     "The twist is retained in the chapter; its imperfect-field discussion is separated from the algebraically closed source scope."),
    ("tong-relative-pairing", "TomeATong2010", "Tong 2010, §1.2.1 Proposition 1.2.1.1 p.526", "prop:c-trace-quotient-pairing",
     "For the proper smooth geometrically connected curve family of genus at least one over a locally noetherian characteristic-p base in Tong §1.2, the quotient Cartier pairing is nondegenerate. Its alternation adjective is restricted to odd p, as recorded in the separate current correction row.",
     "The nondegeneracy theorem and its Raynaud credit are retained while the characteristic-two adjective is corrected separately."),
    ("tong-relative-theta", "TomeATong2010", "Tong 2010, §1.2.2 p.527", "prop:c-trace-theta-line",
     "In characteristic two the relative quotient construction in Tong's smooth proper curve-family setting supplies the canonical square-root line on the relative Frobenius twist.",
     "This is the family version of the established theta-line construction, with the same Frobenius target convention."),
    ("mehta-srinivas-boundaries", "TomeAMehtaSrinivas1987", "Mehta–Srinivas 1987, proof of Lemma 1.1, pp.193–194", "prop:c-trace-higher-boundaries",
     "In the algebraically closed geometric setting of the cited proof, whose ambient lemma assumes trivial cotangent bundle, Cartier finite-flat duality pairs B_X^j perfectly with F_*Ω_X^(n−j)/Z_X^(n−j)≃B_X^(n−j+1).",
     "The displayed local duality is the established antecedent. The chapter separately proves its arbitrary coefficient-ring form, ranks and swap sign; it does not erase the source lemma's global hypotheses."),
    ("cartier-serre-transpose", "TomeASerreMexico1958", "Serre 1958 Mexico, §10 Proposition 9 p.40; curve assumptions p.36", "prop:c-trace-curve-transpose",
     "For a smooth complete irreducible curve over an algebraically closed field, Cartier on global one-forms is the transpose of Frobenius on H^1(O), in the source's semilinear pairing convention.",
     "Serre explicitly credits Cartier. The chapter fixes the twists and extends the formulation only under its stated family and duality hypotheses."),
    ("oda-fv-kernels", "TomeAOda1969", "Oda 1969, Definitions 5.3 and 5.6, Propositions 5.4 and 5.7, and paragraph after Definition 5.8, pp.120–124", "prop:c-trace-curve-transpose",
     "For smooth proper curves over a perfect field, the full de Rham Frobenius and Verschiebung satisfy the stated image/kernel relations; full H^1_dR Frobenius has rank g for a genus-g curve, whereas coherent H^1(O) Frobenius may have lower rank.",
     "These are the classical full-versus-coherent operator distinctions; the family formulation and signs are stated separately in the chapter."),
]


def main():
    path = OUT / "INVENTORY_CURRENT_ADDITIONS.jsonl"
    keep = [json.loads(s) for s in path.read_text().splitlines() if s.strip()] if path.exists() else []
    keep = [r for r in keep if not r["source_id"].startswith("KNOWN:CT9:")]
    register = []
    for short, key, locator, label, statement, reason in DATA:
        sid = "KNOWN:CT9:" + short
        row_id = "TA-K" + hashlib.sha256(sid.encode()).hexdigest()[:12]
        checks = {"source_audit": "records/CARTIER_SOURCE_CHECKS.md; records/EXTERNAL_CT9_ATTRIBUTION.md; records/CARTIER_REFEREE.md",
                  "current_scope": "Known input already stated and cited in accepted Cartier chapter; coordinator requested statement-level coverage",
                  "inventory_action": "Locator and scope registered; no source reopening or new proof review asserted by inventory agent"}
        keep.append({"row_id": row_id, "source": "literature", "source_id": sid, "kind": "known input", "statement": statement,
                     "place": "Cartier trace, exact-form duality and curve Frobenius / " + label, "printed_label": label,
                     "status": "known, cited", "checks": json.dumps(checks, ensure_ascii=False), "credited_to": locator,
                     "reason": reason, "source_recorded_status": "Published statement at the specified opened locator; exact scope recorded here",
                     "current_run_status": "known, cited; accepted chapter source audit retained", "source_location": locator,
                     "proof_location": locator, "source_run": "Published source; current Cartier source audit",
                     "source_labels": key, "source_sha256": hashlib.sha256(statement.encode()).hexdigest(),
                     "chapter_key": "12", "routing_status": "accepted current chapter placement", "routing_reason": reason})
        register.append({"inventory_row_id": row_id, "source_id": sid, "bib_key": key, "source_locator": locator,
                         "statement": statement, "printed_label": label, "statement_specific_use": reason,
                         "status": "known, cited", "verification_record": checks["source_audit"]})
    path.write_text("".join(json.dumps(r, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n" for r in keep))
    with (OUT / "INVENTORY_CARTIER_KNOWN_RESULTS.tsv").open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, fieldnames=list(register[0]), delimiter="\t")
        w.writeheader(); w.writerows(register)
    print(json.dumps({"known_statement_rows": len(register), "bibliography_keys": len({x["bib_key"] for x in register}), "new_current_rows_total": len(keep)}))


if __name__ == "__main__":
    main()
