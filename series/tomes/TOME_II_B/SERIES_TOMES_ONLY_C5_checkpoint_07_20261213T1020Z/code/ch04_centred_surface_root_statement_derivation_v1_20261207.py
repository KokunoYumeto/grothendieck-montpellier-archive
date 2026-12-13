#!/usr/bin/env python3
"""Freeze the root's target-statement derivation before reading its inherited proof."""
import csv
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path('/workspace/scratch/5bf771930fc0/TOME_II_B')
REC = ROOT / 'records/CH04_CENTRED_SURFACE_ROOT_FIRST_TARGET_DERIVATION_V1_20261207'
BODY = r'''# Centred surface markings: root target-statement derivation

## Exposure and scope

We have read the exact inventory statement IDX-07871, source label thm-axes-centred-surface-markings, but have not opened its inherited proof for this target. We already know and have checked the public all-ample theorem and its ambient/middle-factor setup; that substantial background exposure is explicit. The original small-multiplicity graph proof near the marked criterion was also read earlier. This is a target-first derivation with exposed accepted background, not an unexposed whole-subject restart. The finite-field CM-centre and real-model arguments have now been independently proved and source-exposed elsewhere. No new geometric scope is inferred from a failed common-model test.

The requested Hodge-sign conclusion for every listed rational ample D is already a consequence of the accepted stronger theorem thm:ch04-axes-all-ample, including arbitrary supersingular multiplicity and selected surface axes with prescribed curves. Its use of MilneHTS2026, or alternatively the exact separate ambient-Hodge premise, must remain explicit. This implication does not by itself preserve the distinct centred-surface construction, so we derive the structural content separately before comparison.

## 1. Algebraic ambient projection and negative kernel

Let i:B→X be the selected smooth surface in the abelian fourfold, with [B]=t²h² and h_B=i*h. On H²(B), put

    P = i* (t²L_h²)^(-1) i_*.

Here i_* raises degree by four; L_h²:H²(X)→H⁶(X) is an isomorphism. Its inverse is induced by a rational algebraic correspondence on an abelian variety. The projection formula gives i_*i*=t²L_h², hence P²=P, im P=i*H²(X), and ker P=ker i_*. Both P and 1−P preserve rational algebraic classes. Thus every rational divisor class on B has a unique decomposition into an ambient divisor and an algebraic Gysin-kernel component v.

If v lies in that kernel and a∈H²(X), then ∫_B v i*a=∫_X(i_*v)a=0. In particular v is orthogonal to h_B. The surface Hodge index theorem makes the algebraic kernel negative definite for the intersection pairing. Consequently d(v)=sqrt(−∫v²/∫h_B²) is a real number and is zero exactly when v=0 in the numerical algebraic space. The statement should consistently use the rational algebraic realization/numerical identification already justified in this selected setting.

## 2. Why cross divisors remain ambient

Weak Lefschetz identifies H¹(X) with H¹(B). The map Alb(B)→X induced by i is therefore an isogeny: its rational prime-to-p Tate module is an isomorphism, which forces finite kernel and full-dimensional image. Rational cross-divisor classes on a product of smooth projective varieties come from homomorphisms between the Albanese and Picard varieties, via Poincaré bundles. Isogenies identify those Hom groups after tensoring with Q. Hence every cross divisor on B^m is the restriction of a rational cross divisor on X^m. Decomposing each diagonal divisor by P then gives

    D = D_amb|_(B^m) + Σ_i v_i,

with v_i in the algebraic Gysin kernel on its own factor. Injectivity of the ambient degree-two restriction and the Künneth decomposition make this decomposition unique. For public use, the precise classical Picard-product source or the already accepted algebraic-divisor-lift lemma must be bound explicitly; this note supplies the mathematical argument, not an invented locator.

## 3. Multiplication identities for the new directions

For v∈ker i_*, weak Lefschetz makes every degree-one class a restriction. For x,y∈H¹(B), write them as restrictions and compute ∫_B vxy=0 by the projection formula. Poincaré duality between H³(B) and H¹(B) then gives vx=0. Likewise v i*a=0 in H⁴(B) for every ambient degree-two class a. Two kernel classes multiply to their scalar intersection number times the top class. Thus the extra directions interact with the ambient ring only through the unit and the top pairing; on powers they act factorwise. These identities are the structural reason for adding independent negative middle directions in the established all-ample model.

## 4. The centred norm and the further nef condition

Write a=∫_B h_B². For v≠0 and d=sqrt(−v²/a), the two real classes

    e_+ = (h_B+v/d)/2,     e_- = (h_B−v/d)/2

satisfy e_+²=e_-²=0 and ∫e_+e_-=a/2. Therefore w=d h_B+v=2d e_+ lies on the forward isotropic boundary of this two-dimensional intersection space. For v=0 set w=0. The proposed sufficient hypothesis gives the exact decomposition

    D = (D_amb−Σ_i d_i H_i)|_(B^m) + Σ_i w_i.

The first summand is the restriction of an ambient real nef class. The equations for each w_i are established above. They do NOT alone prove that w_i is a geometrically nef divisor on B: the positive cone of a surface must not be identified with its nef cone. A direct formal-model proof of this alternative must instead justify the semipositive operator realization and the passage from geometric ampleness of D to the required nondegenerate quotient/primitive positivity. We do not silently make that inference here.

For the Hodge-sign conclusion itself there is no remaining implication gap: the accepted stronger all-ample theorem applies to D irrespective of this extra sufficient hypothesis. The independently useful centred-nef mechanism remains a distinct source-comparison task, and a successful comparison must retain its actual proof rather than erase it with the stronger theorem.

## 5. Other clauses and their proof boundaries

The no-supersingular-factor case admits a common degree-one model through the now-proved CM-centre lemma. In the arbitrary case the stated common-model premise is precisely the real polarized criterion already established. The small-multiplicity cube admits the graph-phase argument: after fixing phases on a spanning tree of the triangle, one remaining quaternion is contained in a complex subalgebra; zero edges are handled by a spanning forest. This argument was already exposed in the inherited neighbouring proof and is not claimed as a new independent discovery here. The square assertion is also covered by the accepted unrestricted all-ample theorem; its distinct fourfold signature proof remains to be compared and retained at its own source scope.

## Disposition at this freeze

We have a complete algebraic projection, negative-kernel decomposition, cross-divisor argument and multiplication identities, with the classical Picard-product locator still to bind. All stated Hodge-sign consequences follow at the exact accepted all-ample scope. We have derived the centred norm and boundary identities but have not claimed a stand-alone direct proof of the formal centred-nef route. No inventory row, public theorem, event history or chapter status is changed by this note. The next comparison must preserve any distinct valid inherited method and explicitly repair any gap it actually finds.
'''


def main():
    assert not REC.exists()
    csv.field_size_limit(3000000)
    with (ROOT / 'INVENTORY.tsv').open(newline='') as f:
        row = next(r for r in csv.DictReader(f, delimiter='\t') if r['row_id'] == 'IDX-07871')
    REC.mkdir()
    path = REC / 'ROOT_TARGET_STATEMENT_DERIVATION_V1.md'
    path.write_text(BODY)
    receipt = {
        'actual_first_physical_freeze_utc': datetime.now(timezone.utc).isoformat(),
        'root_identity': 'GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B',
        'target': {k: row[k] for k in ['row_id', 'source_id', 'statement', 'status', 'printed_label']},
        'proof_note': {'bytes': path.stat().st_size, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()},
        'target_inherited_proof_opened': False,
        'prior_background_exposure': 'Accepted current all-ample theorem and its model; earlier inherited neighbouring small-multiplicity graph argument; later exposed CM-centre and quaternionic-model work.',
        'direct_centred_nef_formal_model_route_complete': False,
        'stronger_accepted_theorem_covers_sign_conclusions': True,
        'classical_picard_product_locator_pending': True,
        'canonical_master_or_public_admission': False,
    }
    (REC / 'FIRST_TARGET_DERIVATION_RECEIPT_V1.json').write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + '\n')
    print(json.dumps({'actual_first_physical_freeze_utc': receipt['actual_first_physical_freeze_utc'], 'proof_note': receipt['proof_note']}))


if __name__ == '__main__':
    main()
