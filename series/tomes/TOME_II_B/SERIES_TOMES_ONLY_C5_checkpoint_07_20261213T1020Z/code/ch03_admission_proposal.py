#!/usr/bin/env python3
"""Prepare Chapter 3 occurrence decisions. Never modifies an admission master.

The manually specified part decisions are a review aid.  Each source occurrence,
manuscript clause and existing inventory row retains its own statement and reason.
An existing label is only a locator.  The evidence column records actual saved
work, including its exposure limits; it is not generated from label existence.
"""
import csv, hashlib, json, os, re, shutil
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

B = Path(__file__).resolve().parents[1]
R = B / 'records'
S = R / 'research'
NOW = datetime.now(timezone.utc).isoformat()
MODEL = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no model override'

def rows(p):
    with p.open() as f:
        return list(csv.DictReader(f, delimiter='\t'))

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'))

def uniq(xs):
    return list(dict.fromkeys(x for x in xs if x))

def split(x):
    return [v.strip() for v in x.split(';') if v.strip()]

masters = {r['row_id']: r for r in rows(B / 'INVENTORY.tsv')}
events = rows(B / 'CHECK_EVENTS.tsv')
inputs = {str(p.relative_to(B)): sha(p) for p in
          [B/'INVENTORY.tsv', B/'CHECK_EVENTS.tsv', B/'LIBRARY_LINKS.tsv']}
families = {int(r['family_id'][-3:]): r for r in rows(S/'CH03_FAMILY_SCOPE_PLAN.tsv')}
semantic = rows(S/'CH03_SEMANTIC_INDEX_CENSUS.tsv')
ideas = rows(S/'CH03_ALL_IDEA_OCCURRENCE_DECISIONS.tsv')
results = rows(S/'CH03_ALL_RESULT_OCCURRENCES.tsv')
leaves = rows(S/'CH03_MANUSCRIPT_CLAUSE_CENSUS.tsv')
transfers = rows(S/'CH03_TRANSFER_SEMANTIC_JOINS.tsv')
library = rows(S/'CH03_LIBRARY_SCOPE_PROPOSAL.tsv')
for fn in ['CH03_FAMILY_SCOPE_PLAN.tsv', 'CH03_SEMANTIC_INDEX_CENSUS.tsv',
           'CH03_ALL_IDEA_OCCURRENCE_DECISIONS.tsv', 'CH03_ALL_RESULT_OCCURRENCES.tsv',
           'CH03_MANUSCRIPT_CLAUSE_CENSUS.tsv', 'CH03_TRANSFER_SEMANTIC_JOINS.tsv',
           'CH03_LIBRARY_SCOPE_PROPOSAL.tsv']:
    inputs['records/research/'+fn] = sha(S/fn)

labels = {}
chapter_text = {}
for p in sorted((B/'chapters').glob('03*.tex')):
    t = p.read_text()
    chapter_text[str(p.relative_to(B))] = t
    inputs[str(p.relative_to(B))] = sha(p)
    for m in re.finditer(r'\\label\{([^}]+)\}', t):
        labels[m[1]] = f'{p.relative_to(B)}:{t[:m.start()].count(chr(10))+1}'

# Actual proof/review records, with the distinct methods and exposure chronology.
# No inferred second reviewer, human reviewer, model or setting is introduced.
GROUPS = {
 'AB': ( 'records/CH03_AB_ROOT_EXPOSED_REFEREE.md;records/CH03_THEOREM_A_BIVARIANT_COMPARISON.json;records/CH03_THEOREM_B_BIVARIANT_IMPORT_COMPARISON.json;records/CH03_AB_PRIMARY_RECEIPTS.json;records/CH03_AB_PREFERRED_LATEX_ADDENDUM.json;records/derivations/ch03_theorem_a_statement_first.md;records/derivations/ch03_theorem_b_statement_first.md;records/derivations/ch03_theorems_ab_comparison.md;records/derivations/ch03_theorem_b_crossworker_comparison.md',
   'Two same-model statement-first A/B derivations, followed by canonical comparison and exposed root prose review. Fixed covariant lifting, rational schematic orbit, full odd variables, two lift stages, marker-module elimination, degree/arity bookkeeping are retained. The presented-coefficient extension was previously exposed; it is not a new blind derivation.'),
 'graph': ('records/CH03_ROOT_GEOMETRIC_AND_EARLIER_REVIEW.json;records/CH03_GRAPH_PAIR_EXACT_CONTROLS.json;records/CH03_EXPLICIT_MATRIX_CONTROLS.json;records/CH03_MATRIX_FERMAT_SEPARATE_FIRST_SAVE.json;records/CH03_MATRIX_FERMAT_SEPARATE_COMPARISON.json;records/CH03_MATRIX_FERMAT_SEPARATE_CHECKS.json',
   'Root graph derivation and full ambient-cohomology matrix argument, with independent worker matrix freeze before its target proof comparison. Root had prior accidental matrix-proof exposure, expressly retained. Finite controls check formulas/ranks and do not compute Chow groups.'),
 'abelian': ('records/CH03_ABELIAN_EXPOSED_REFEREE.md;records/CH03_ROOT_GEOMETRIC_AND_EARLIER_REVIEW.json;records/CH03_GEOMETRIC_BIVARIANT_FIRST_SAVE.json;records/CH03_GEOMETRIC_BIVARIANT_COMPARISON.json;records/CH03_GEOMETRIC_BIVARIANT_PRIMARY_RECEIPTS.json',
   'Abelian marks retain the Pic0 polynomial-log scaling proof and the primitive Fourier-weight proof, together with torsion-translation inversion in arbitrary characteristic. Known O Sullivan/Mukai/GRR inputs are credited. Exposed referee covers the precise saved chapter hash, not every later textual edit.'),
 'C': ('records/CH03_ABELIAN_EXPOSED_REFEREE.md;records/CH03_QUOTIENT_ALBANESE_PRIMARY_RECEIPTS.json;records/derivations/ch03_quotient_albanese_statement_first.md;records/derivations/ch03_quotient_albanese_comparison.md;records/research/CH03_C_NORM_PRIMARY_RECEIPT.json;records/CH03_QUOTIENT_PROJECTIVITY_RECEIPT.md;records/CH03_QUOTIENT_ALBANESE_EXACT_CONTROLS.json',
   'Independent C freeze precedes comparison. Both exact invariant affine-sum descent and Picard norm/dual-invariant summand methods are printed. Rational torsor of actual marks only; no integral additive section or classification of arbitrary quotient marks.'),
 'geometric': ('records/CH03_GEOMETRIC_BIVARIANT_FIRST_SAVE.json;records/CH03_GEOMETRIC_BIVARIANT_COMPARISON.json;records/CH03_GEOMETRIC_BIVARIANT_PRIMARY_RECEIPTS.json;records/CH03_GEOMETRIC_PROSE_BIVARIANT_REFEREE.json;records/CH03_ROOT_GEOMETRIC_AND_EARLIER_REVIEW.json;records/CH03_PICARD_PROJECTOR_CONJUGATION_CHECKS.json',
   'Curve sufficiency retains Jacobian/polarization and odd-Kimura/partial-trace methods. The regular-surface proof retains direct determinant/partial trace and numerical-nilpotent-phantom elimination. The imported original Kimura2005 proof was unavailable; exact opened O Sullivan/Andre-Kahn inputs are used instead.'),
 'K3products': ('records/CH03_K3_PRODUCTS_BIVARIANT_REFEREE.json;records/CH03_ROOT_GEOMETRIC_AND_EARLIER_REVIEW.json;records/CH03_GEOMETRIC_BIVARIANT_PRIMARY_RECEIPTS.json;records/CH03_PRODUCT_PARITY_SPAN_CHECKS.json;records/CH03_PARITY_DERIVATION_CONTROL.json',
   'K3 sufficiency has narrow pairing and larger-ring restriction proofs, with distinct 45/46 and divisor-enlarged thresholds. Product parity retains both the three-dimensional endomorphism span and odd Frobenius derivation. All-power K3 vanishing is not proved by these equivalences.'),
 'even': ('records/CH03_EARLIER_PRIMARY_RECEIPTS.json;records/derivations/ch03_pure_even_statement_first.md;records/derivations/ch03_pure_even_primary_comparison.md;records/CH03_EARLIER_ROUTES_EXACT_CONTROLS.json;records/CH03_ROOT_GEOMETRIC_AND_EARLIER_REVIEW.json',
   'Distinct pure-even full-motive proof, frozen before its inherited proof comparison. Ordinary reductivity is restricted to the ordinary group. Finite-field parity is the known Katz-Messing theorem with characteristic-polynomial CRT, not Frobenius semisimplicity. Minimal rectangle uses exact C+ hypothesis.'),
 'mixed': ('records/CH03_PARITY_MIXED_BIVARIANT_FIRST_SAVE.json;records/CH03_PARITY_MIXED_BIVARIANT_COMPARISON_PRIMARY.json;records/CH03_PARITY_MIXED_FINAL_SECTION.json;records/CH03_PARITY_MIXED_BIVARIANT_CHECKS.json;records/CH03_ROOT_GEOMETRIC_AND_EARLIER_REVIEW.json',
   'Separate projective-injective mixed-tensor construction, external algebraic-parity cancellation and arbitrary-Weil-field rational contraction. Parent candidate/setup exposure is retained. Eighteen positive/five negative controls check the exact formal claims; broader supergroup semisimplicity is rejected.'),
 'Fermat': ('records/CH03_MATRIX_FERMAT_SEPARATE_FIRST_SAVE.json;records/CH03_MATRIX_FERMAT_SEPARATE_COMPARISON.json;records/CH03_MATRIX_FERMAT_SEPARATE_CHECKS.json;records/CH03_EXTRA_PRIMARY_RECEIPTS.json;records/CH03_ROOT_EXTRA_PRIMARY_RECEIPTS.json',
   'Exact non-torsion modified-diagonal theorem is known from Ellenberg-Logan-Srinivasan, with Bloch stronger Ceresa antecedent. The separate Bloch/Beauville pushforward calculation is retained; root accidental earlier proof exposure and worker separate freeze are explicit. Half antisymmetrization gives 3 Sigma; the full pushforward may have an even component.'),
 'higher': ('records/CH03_HIGHER_DIAGONAL_PRIMARY_RECEIPTS.json;records/CH03_HIGHER_DIAGONAL_SOURCE_STATUS.md',
   'Known O Grady/Moonen-Yin/Voisin results are cited at their exact point/zero-cycle, equivalence and field scopes. Voisin2015 Section5 universal-cycle proof limitation is retained; eventual vanishing in Section3 is unaffected. The Hilbert-K3 application uses NOY2021 multiplicative correspondences as a separate replacement.'),
 'nilpotence': ('records/CH03_NILPOTENCE_FAMILY_PRIMARY_RECEIPTS.json;records/derivations/ch03_critical_retraction_statement_first.md;records/derivations/ch03_critical_retraction_source_comparison.md;records/CH03_CRITICAL_RETRACTION_ROOT_PRECOMPARISON.json;records/CH03_CRITICAL_RETRACTION_EXACT_CONTROLS.json',
   'Separate worker and root formal critical-projector/retraction attempts; source comparison follows their recorded freezes. Critical partial trace zero does not prove projector zero. Nilpotence must occur in the projector tensor-power ring. Known Jannsen all-powers and Voisin conditional-family inputs are cited, not assigned own-source novelty.'),
 'Kummer': ('records/CH03_KUMMER_ROOT_FIRST_SAVE.json;records/CH03_KUMMER_PROSE_FIRST_SAVE.json;records/CH03_KUMMER_EXACT_CONTROLS.json;records/CH03_KUMMER_EXAMPLES_BIVARIANT_REFEREE.json;records/derivations/ch03_kummer_examples_bivariant_referee.md',
   'Product Kummer proof corrects both inverse errors by actual nilpotent inverses and retains odd-dimension and Schur-Cauchy exterior-five methods. Exposed referee accepted full207-line snapshot. Rosen-Shnidman product automorphism statement is false as written; factor-unit correction preserves the NS action. Gu theorem is known other-author input at full H2 rational-Hodge-isometry scope.'),
 'incidence': ('records/CH03_INCIDENCE_ROOT_FIRST_SAVE.json;records/CH03_INCIDENCE_BIVARIANT_FIRST_SAVE.json;records/CH03_INCIDENCE_BIVARIANT_CHECKS.json;records/CH03_INCIDENCE_CLASSICAL_PRIMARY_RECEIPT.json;records/CH03_INCIDENCE_COMPARISON_PRIMARY.json;records/derivations/ch03_incidence_bivariant_comparison.md',
   'Separate saved finite-operator derivations; DCM coefficient and elementary A1 normal-degree normalization; exact Chow exceptional elimination and cohomological read-off of already exact scalars. Finite six-operation retraction is at generic End_Hdg(T)=Q scope. Generic-to-special and rational lattice/isogeny extension remain separate until their own receipts.'),
 'literal': ('records/CH03_LITERAL_EXACT_CONTROLS.json;records/CH03_LITERAL_SCOPE_REVIEW.json',
   'Root literal derivation and exact finite controls; inventory exposed statement/proof comparison, not another blind reproof. Equality-locus scheme statement, three-matching eigenvalues, controlled sequence lengths, orbit counts and F19-square arithmetic are distinct clauses.'),
 'Young': ('records/CH03_LZ_YOUNG_NORMALIZATION_CHECK.json;records/derivations/ch03_lz_young_normalization_source_correction.md;records/CH03_AB_PRIMARY_RECEIPTS.json',
   'Exact group-algebra control y_(2,2)^2=12y_(2,2); the printed reciprocal row/column-factorial normalization is not idempotent. The unnormalized operator and tensor-kernel theorem are unaffected.'),
 'HuaSpink': ('records/CH03_EXTRA_PRIMARY_RECEIPTS.json;records/CH03_ROOT_EXTRA_PRIMARY_RECEIPTS.json;records/CH03_SPINK_BOUNDARY_CONTROL.json',
   'Six Hua ungraded commutative antecedents are separated from graded/geometric extensions. Spink fixed-m integer-linear relations in rational Chow are separated from complete tautological algebra; the no-relation boundary is G_(m+1)=0. No Lean compilation or full Spink combinatorial-proof audit is claimed.'),
 'editorial': ('records/research/CH03_N01_N14_CURRENT_AUDIT.tsv;records/research/CH03_N_DOCUMENTARY_MANIFEST.tsv;records/CH03_N_EDITORIAL_REPAIR_RECEIPT.json;records/research/CH03_MANUSCRIPT_CLAUSE_CENSUS.tsv',
   'N01-N14 and cancelled/blank fragments are documentary or editorial obligations. No missing archival continuation or external repository is invented; no mathematical proof event is inferred from a production repair.'),
 'pending': ('records/research/CH03_REMAINING_STATEMENTS_ONLY.tsv;records/CH03_OPENAI_OWNERSHIP_AND_F063_RECEIPT.json',
   'Retained source statement only or continuing research. Proposed OpenAI KS/Bloch claims are own-model obligations under SOURCE002, regardless of earlier origin=known or inherited PASS. Current proof/status is not promoted by this proposal.'),
 'quotlocal': ('records/research/CH03_QUOT_COEFFICIENT_FIRST_SAVE.json;records/derivations/ch03_quot_coefficient_statement_first.md;records/CH03_QUOT_MIDDLE_EXACT_CONTROLS.json;records/CH03_ROOT_POST08_REVIEW.json',
   'Definitions-first conditional middle-coefficient derivation, with the precomparison arithmetic typo correction explicitly pinned. Fourteen positive/six negative controls and root review accept the extracted length-two integral6 per weight order and12 total. Virtual class, localization, two-output universality and global Bloch claim are not thereby validated.')
}

# Actual intended labels. Missing labels are kept missing, never manufactured.
LABELS = {
 1:'ch:chow-relations',2:'cor:ch03-low-factor-tables',3:'lem:ch03-equality-loci;def:ch03-pointed-partitions',
 4:'prop:ch03-graph-product;lem:ch03-connected-excess-bundle;prop:ch03-chow-graph-reduction',5:'prop:ch03-coordinate-operations',
 6:'prop:ch03-contraction-matrix',7:'lem:ch03-modified-diagonal',8:'prop:ch03-projective-abelian-matrices',
 9:'lem:ch03-marked-augmentation;lem:ch03-modified-diagonal',10:'prop:ch03-pure-tensor-input',
 11:'lem:ch03-covariant-lifting',12:'thm:ch03-finite-criterion',13:'cor:ch03-finite-power',
 14:'lem:ch03-elimination-bound',15:'thm:ch03-uniform-bound',16:'cor:ch03-presented-coefficient-bound;rem:ch03-finite-bound-scope',
 17:'corr:ch03-young-normalization',18:'ex:ch03-controlled-sequence-values;ex:ch03-orbit-coordinate-counts',
 19:'prop:ch03-pairing-presentation',20:'prop:ch03-pairing-presentation;cor:ch03-pairing-dimensions',
 21:'ex:ch03-three-matching-gram',22:'known:ch03-distinguished-abelian',
 23:'known:ch03-distinguished-abelian;cor:ch03-hyperelliptic-marks;thm:ch03-curve-criterion',
 24:'thm:ch03-abelian-marks;lem:ch03-torsion-translations',25:'thm:ch03-curve-criterion',
 26:'cor:ch03-hyperelliptic-marks',27:'prop:ch03-products-parity',28:'prop:ch03-products-parity',
 29:'ex:ch03-fermat',30:'ex:ch03-fermat-character-control',31:'ex:ch03-fermat',
 32:'lem:ch03-seven-term-contractions',33:'lem:ch03-even-dimension-threshold',34:'thm:ch03-regular-surface-criterion;eq:ch03-projective-plane-determinant',
 35:'thm:ch03-k3-determinant',36:'thm:ch03-k3-determinant',37:'thm:ch03-k3-determinant',
 38:'cor:ch03-k3-transcendental',39:'cor:ch03-k3-stable-range',40:'thm:ch03-regular-surface-criterion;cor:ch03-k3-transcendental',
 41:'prop:ch03-product-kummer',42:'known:ch03-all-powers-nilpotence',43:'lem:ch03-critical-alternating-projector',
 44:'prop:ch03-chow-retraction-criterion',45:'known:ch03-voisin-conditional-kuga-satake',
 46:'known:ch03-moretti-hyperelliptic',47:'known:ch03-moretti-quadratic-points',48:'known:ch03-moretti-rational-incidence',
 49:'prop:ch03-integral-incidence-bound',50:'known:ch03-moretti-constant-cycle',51:'known:ch03-moretti-nodal-families',
 52:'eq:ch03-incidence-dcm;prop:ch03-incidence-normalization',53:'known:ch03-super-kummer-abelian-motive',
 54:'known:ch03-super-kummer-rational-criterion',55:'prop:ch03-incidence-normalization;ex:ch03-incidence-divisor-square',
 56:'lem:ch03-incidence-scalars;thm:ch03-incidence-nonvanishing',
 57:'',58:'',59:'',60:'',61:'',62:'',63:'',64:'thm:ch03-quotient-albanese;prop:ch03-picard-norm-invariants',
 65:'thm:ch03-pure-even-criterion',66:'thm:parity-assisted-finite-criterion',67:'thm:parity-assisted-weil-criterion',
 68:'prop:ch03-finite-field-parity',69:'lem:mixed-projective-tensors;lem:external-parity-cancellation',
 70:'prop:ch03-minimal-rectangle-kimura',71:'sec:ch03-parity-scope;rem:ch03-finite-bound-scope',
 72:'sec:ch03-unresolved;rem:ch03-finite-bound-scope',73:'prop:ch03-graph-product;prop:ch03-coordinate-operations',
 74:'',75:'',76:'cor:ch03-low-factor-tables;prop:ch03-coordinate-operations',
 77:'known:ch03-spink-relations;corr:ch03-spink-boundary',78:'known:ch03-modified-cohomology-threshold;known:ch03-modified-products-marks',
 79:'known:ch03-moonen-yin-bounds',80:'known:ch03-voisin-eventual-vanishing;known:ch03-hilbert-k3-modified-diagonal;rem:ch03-universal-cycle-proof-status'
}
GROUP_BY_FAMILY = {}
for group, ns in {
 'AB':[9,10,11,12,13,14,15,16,71,72], 'graph':[2,3,4,5,6,7,8,19,20],
 'abelian':[22,24], 'C':[64], 'geometric':[23,25,26,32,33,34,35,36,40],
 'K3products':[27,28,37,38,39], 'even':[65,68,70], 'mixed':[66,67,69],
 'Fermat':[29,31], 'higher':[78,79,80], 'nilpotence':[42,43,44,45], 'Kummer':[41],
 'incidence':[52,55,56], 'literal':[18,21,30], 'Young':[17], 'HuaSpink':[73,77],
 'editorial':[1,74,75,76], 'pending':list(range(46,52))+[53,54]+list(range(57,63)), 'quotlocal':[63]
}.items():
    for n in ns: GROUP_BY_FAMILY[n] = group

KNOWN = {10,22,26,29,35,36,40,42,45,52,68,70,73,78,79,80}
PENDING = set(range(46,52))|{53,54}|set(range(57,64))
SCOPE_STATUS = {}
for n, f in families.items():
    if n in PENDING:
        status = 'pending current review and placement; inherited source status/checks retained. '+f['retained_scope']
    elif n in KNOWN:
        status = 'known, cited at the exact opened other-author source scope. '+f['retained_scope']
    else:
        status = 'proved at the following hypotheses and scope: '+f['retained_scope']
    SCOPE_STATUS[n] = status
SCOPE_STATUS.update({
 1:'definition placed: rational point-and-diagonal Chow algebra and its specified Weil cycle map; no theorem check inferred from notation.',
 2:'proved cohomological low-factor product and spanning formulas in positive dimension; the universal-basis assertion is false (P1 control); arbitrary Chow validity requires the two stated normalizations.',
 3:'definition and scheme-level equality-locus lemma proved for separated finite-type schemes with rational marks; m=|R|-1-1_(J nonempty), with compatible propagated marks; class multiplication remains a separate excess calculation.',
 17:'false source normalization; proved y_(2,2)^2=12y_(2,2), with the unnormalized Young-operator theorem unchanged.',
 28:'false inference that all-power point/diagonal injectivity supplies parity inside the narrow generated category; proved E×P1 counterexample and algebraic external parity.',
 31:'known, cited: exact Fermat modified-diagonal non-torsion theorem of Ellenberg-Logan-Srinivasan; the distinct saved Bloch/Beauville pushforward calculation is proved with the odd-part qualification.',
 37:'proved equivalence of narrow all-power injectivity, the 46-factor determinant, exterior23 h2 and Kimura finiteness; the assertion of these equivalent vanishings for every K3 remains open.',
 38:'proved equivalence with exterior^(23-rho)t2 and its 2(23-rho)-factor larger-ring determinant; no general vanishing or Picard-rank shortcut proved.',
 43:'proved conditional nilpotence obstruction: the critical alternating projector has zero realization/partial trace, and vanishes if composition-nilpotent in its own tensor-power endomorphism ring; no unconditional critical vanishing.',
 44:'proved actual Chow-retraction criterion under a nonzero scalar composite and a nilpotent Chow error; homological splitting alone is insufficient.',
 53:'pending current review of the full Floccari-Fu9.7 projective super-Kummer statement; finite generic six-operation repair is proved, but the complete family specialization is a distinct unfinished review gate.',
 54:'pending current review of Floccari-Fu9.8 at the exact rational quadratic embedding and b>0,b=3 mod4 scope; lattice/isogeny passage remains distinct from the finite generic repair.',
 55:'false universal intermediate source coefficient/support-map assertions; corrected incidence normalization Z^tZ=-2Delta and raw-support cusp obstruction proved, with divisor-square test -8degD²; no refutation of Floccari-Fu main theorem.',
 56:'proved finite corrected six-operation nonvanishing and Chow retraction at generic End_Hdg(T)=Q scope, retaining all six tests and both exceptional eliminations; full family and rational-lattice extensions remain pending separately.',
 57:'pending full own-source proof review: OpenAI proposed conditional Kuga-Satake recovery, not an other-author known theorem; exact primitive rank21/full orthogonal-group and initial algebraic-input premises retained.',
 58:'pending full own-source proof review: OpenAI proposed component specialization/change-of-data theorem; no very-general-to-every-member promotion from inherited PASS.',
 59:'pending full own-source proof review: proposed global conditional Kuga-Satake consequence; the very-general existence premise in every component remains explicit.',
 60:'open current-validation gate for proposed own-source pg=q=0 Bloch theorem; no established general CH0 theorem is inferred from the manuscript.',
 61:'open current-validation gate for proposed own-source pg=0 integral Albanese isomorphism; no established general Albanese theorem is inferred from the manuscript.',
 62:'pending conditional consequences of the proposed own-source zero-cycle theorem; finite-dimensionality/pure-Tate/Hilbert-power claims not admitted unconditionally.',
 63:'proved conditional extracted length-two Hilbert integral6 per weight order and12 total, with fourteen positive/six negative controls; exact low-K-squared table completion and the full determinant-fixed virtual/localization/universality mechanism remain pending; no proposed global Bloch theorem is established.',
 71:'proved precise logical scope of the three distinct finite criteria, with their own field/parity/effectivity hypotheses; Chow decidability and unrestricted classification remain open.',
 72:'proved zero-dimensional point case and finite-generation limitations; universal all-power K3 vanishing and unrestricted evaluation/classification remain open.',
 74:'previously admitted Chapter1 mathematical scope retained unchanged; Chapter3 reuse is documentary, not a second admission.',
 75:'editorial/documentary instructions implemented at their exact individual dispositions; no mathematical proof status created.',
 76:'blank heading, cancellation and unfinished fragment documented; no missing theorem or cancelled extraordinary-pullback claim reconstructed.',
 77:'known, cited fixed-m padded-cycle linear relation theorem; the literal no-relations boundary in the source is false and corrected to G_(m+1)=0; no full tautological-algebra claim.'
})

part_rows = []
for n, f in families.items():
    ls = [x for x in split(LABELS[n]) if x in labels]
    missing = [x for x in split(LABELS[n]) if x not in labels]
    refs, methods = GROUPS[GROUP_BY_FAMILY[n]]
    part_rows.append(dict(family_id=f['family_id'], exact_scope=f['retained_scope'],
      mathematical_status=SCOPE_STATUS[n], actual_labels=';'.join(ls),
      actual_locators=';'.join(labels[x] for x in ls), missing_intended_labels=';'.join(missing),
      proof_or_primary_receipts=refs, distinct_methods_and_limits=methods,
      chapter_admission='proposed only; root exact occurrence review, final build and layout gate required'))
parts = {int(x['family_id'][-3:]): x for x in part_rows}

def pnums(s):
    return [int(x[-3:]) for x in split(s)]

def part_labels(ns):
    return uniq(x for n in ns for x in split(parts[n]['actual_labels']))

def part_receipts(ns):
    return uniq(x for n in ns for x in split(parts[n]['proof_or_primary_receipts']))

def status_for(ns):
    return ' | '.join(f'{families[n]["title"]}: {SCOPE_STATUS[n]}' for n in ns)

def remaining(ns):
    out = []
    for n in ns:
        if n in PENDING or n in {37,38,43,44,56,71,72,76}:
            out.append(f'{families[n]["family_id"]}: {SCOPE_STATUS[n]}')
        if parts[n]['missing_intended_labels']:
            out.append('Unprinted intended label(s): '+parts[n]['missing_intended_labels'])
    return ' | '.join(out)

index_out, amendments = [], []
for s in semantic:
    rid = s['row_id']; old = masters[rid]; ns = pnums(s['scope_families']); ls=part_labels(ns)
    prior_only = ns == [74]
    is_n = rid in {f'IDX-{i:05d}' for i in range(6468,6482)}
    primary = old['printed_label'] if prior_only else (ls[0] if ls else 'not printed')
    status = old['status'] if prior_only else status_for(ns)
    if is_n:
        num = int(rid[-5:])-6467
        audit = next(x for x in rows(S/'CH03_N01_N14_CURRENT_AUDIT.tsv') if x.get('note_id', x.get('id','')) == f'N{num:02d}')
        status = 'editorial/documentary obligation handled: '+audit['current_disposition']+'. '+audit['exact_reason']
        primary = 'not printed' if num in [11,12] else (ls[0] if ls else 'not printed')
    exact_reason = (s['individual_scope_reason']+' Current decision is for this exact source statement; source witness limit: '+
       s['source_witness_limit']+'. '+status+' All reviewed mathematical destinations: '+(';'.join(ls) or 'none yet')+
       '. Evidence: '+';'.join(part_receipts(ns))+'. '+
       ' Distinct retained methods: '+' | '.join(uniq(parts[n]['distinct_methods_and_limits'] for n in ns))+
       '. No source statement or inherited check is replaced. SOURCE002 ownership annotation remains in the previous reason.')
    r=dict(row_id=rid,source_id=old['source_id'],original_statement_sha256=hashlib.sha256(old['statement'].encode()).hexdigest(),
      exact_statement=old['statement'],source_statement_locator=s['statement_locator'],scope_parts=s['scope_families'],
      proposed_status=status,primary_printed_label=primary,all_reviewed_labels=';'.join(ls),
      exact_current_locators=';'.join(labels[x] for x in ls),source_witness_limit=s['source_witness_limit'],
      row_specific_reason=exact_reason,remaining_scope=remaining(ns),
      proof_primary_receipts=';'.join(part_receipts(ns)),
      disposition='retain prior Chapter1 admission; add cross-reference only' if prior_only else 'proposed; no master mutation')
    index_out.append(r)
    if not prior_only:
        new_reason = old['reason']+'\n[Chapter3 proposed occurrence decision '+NOW+'] '+exact_reason
        amendments.append(dict(row_id=rid,expected_before_record_sha256=hashlib.sha256(canonical(old).encode()).hexdigest(),
          preserve_fields=['row_id','source','source_id','kind','statement','checks'],
          set={'place':'Chapter 3: Chow relations and finite criteria' if not is_n else 'Chapter 3 editorial/documentary records',
               'printed_label':primary,'status':status,'reason':new_reason},
          all_labels_annex='records/CH03_INDEX_ADMISSION_PROPOSAL.tsv',
          proposed_only=True,mathematical_approval='not yet granted for this concrete proposal'))

idea_out=[]
for s in ideas:
    ns=pnums(s['scope_families']);ls=part_labels(ns)
    idea_out.append({**s,'proposed_mathematical_status':status_for(ns),'actual_labels':';'.join(ls),
      'actual_locators':';'.join(labels[x] for x in ls),'proof_primary_receipts':';'.join(part_receipts(ns)),
      'exact_example_disposition':'The recorded example remains a separate clause: '+s['example']+
          '. Its scope is reviewed in the named part and destination; no proof is inferred from identical aggregate bytes.',
      'remaining_scope':remaining(ns),'admission_proposal':'occurrence retained individually; root exact review required'})

# Result occurrences are never collapsed across source versions.  Literal same-ID
# statement identity is reported separately from semantic mathematical coverage.
result_out=[]
for s in results:
    ns=pnums(s['scope_families']);ls=part_labels(ns)
    joins=[r['row_id'] for r in index_out if set(ns)&set(pnums(r['scope_parts']))]
    result_out.append({**s,'proposed_mathematical_status':status_for(ns),'actual_labels':';'.join(ls),
      'actual_locators':';'.join(labels[x] for x in ls),'scope_related_master_rows':';'.join(joins),
      'join_limit':'Scope-related rows are not automatic exact-identity merges; the occurrence statement remains intact.',
      'proof_primary_receipts':';'.join(part_receipts(ns)),'remaining_scope':remaining(ns),
      'admission_proposal':'individual source occurrence; no inherited PASS promoted'})

LEAF_LABELS={
 1:'cor:ch03-low-factor-tables',2:'cor:ch03-low-factor-tables',3:'cor:ch03-low-factor-tables',4:'cor:ch03-low-factor-tables',
 5:'cor:ch03-low-factor-tables;prop:ch03-contraction-matrix',6:'cor:ch03-low-factor-tables',7:'cor:ch03-low-factor-tables;prop:ch03-contraction-matrix',
 8:'def:ch03-pointed-partitions',9:'cor:ch03-low-factor-tables;prop:ch03-contraction-matrix',
 10:'lem:ch03-equality-loci;def:ch03-pointed-partitions',11:'lem:ch03-equality-loci',12:'prop:ch03-graph-product',
 13:'lem:ch03-equality-loci',14:'prop:ch03-graph-product',15:'prop:ch03-graph-product',16:'lem:ch03-equality-loci',
 17:'lem:ch03-equality-loci',18:'prop:ch03-graph-product',19:'prop:ch03-graph-product',20:'prop:ch03-graph-product',
 21:'prop:ch03-graph-product',22:'lem:ch03-connected-excess-bundle',23:'prop:ch03-coordinate-operations',
 24:'prop:ch03-coordinate-operations',25:'prop:ch03-coordinate-operations',26:'prop:ch03-coordinate-operations',
 27:'prop:ch03-coordinate-operations',28:'prop:ch03-coordinate-operations',29:'def:ch03-pointed-partitions;prop:ch03-coordinate-operations',
 30:'prop:ch03-coordinate-operations'}
LEAF_STATUS={
 1:'proved span and square-zero identity for positive dimension; zero-dimensional case separately stated',
 2:'proved all listed cohomological products; Chow version conditional on explicit normalizations',
 3:'false typed ambient expression corrected; historical text preserved',
 4:'false two-factor third-index entry corrected; historical text preserved',
 5:'false universal-basis assertion refuted by P1; spanning statement proved; actual kernel supplied',
 6:'proved every displayed three-factor product, with positive-dimension and Chow-premise qualifications',
 7:'proved spanning list of sizes1,6,7,1; false universal-dimension interpretation excluded',
 8:'proved subset-generator count and index convention when printed; no independence inferred',
 9:'blank source heading documented; subsequent matrix theorem is an editorial mathematical completion, not recovered source text',
 10:'definition placed with explicitly adjoined empty block and conversion to ordinary pointed partitions',
 11:'proved scheme equality-locus/product and dimension formula, for the more general printed separated finite-type scheme scope',
 12:'proved top-class product zero; not an empty-intersection assertion for same marked point',
 13:'proved compatible generated-partition intersection as a scheme; incompatible distinct marks give empty scheme',
 14:'proved repeated joined mark class-product zero in positive dimension, distinct from locus compatibility',
 15:'proved full componentwise joined-partition factorization, beyond the coarse-join special case',
 16:'proved unmarked connected equality locus is the small diagonal; excess multiplicity separately proved',
 17:'proved corrected block-count/dimension convention; empty block does not contribute a free factor',
 18:'proved connected-join inequality and nonnegative excess',19:'proved tree/transverse multiplicity-one case; source OK annotation preserved',
 20:'proved excess-one Euler coefficient; source question-mark/ink ambiguity remains documentary',
 21:'proved higher-excess vanishing in positive dimension; arbitrary Chow marks not inferred',
 22:'source linear diagrams retained as sketches; exact excess-bundle calculation supplies the rigorous smooth geometric argument',
 23:'proved closure under external products on disjoint factors; distinct from products of two varieties theorem',
 24:'proved specified coordinate pullback closure; cancelled extraordinary functor not restored',
 25:'proved deleting a marked coordinate integrates its normalized point to1',
 26:'proved corrected target diagonal and singleton-unmarked-zero endpoint; source index ambiguity retained',
 27:'cancelled source assertion documented; no unrestricted extraordinary-pullback theorem claimed',
 28:'proved correspondence-composition closure by Chapter1 composition plus these exact coordinate/product operations',
 29:'definition and generation with factor placement/permutations established; deleted symbol not reconstructed',
 30:'unfinished fragment documented; no additional identity reconstructed'}
leaf_out=[]
for s in leaves:
    n=int(s['clause_id'][-3:]);ls=[x for x in split(LEAF_LABELS[n])if x in labels]
    leaf_out.append({**s,'proposed_status':LEAF_STATUS[n],'actual_labels':';'.join(ls),
      'actual_locators':';'.join(labels[x]for x in ls),
      'individual_reason':f"Exact paired clause {s['scan']}:{s['paired_lines']}: {s['source_clause']} Decision: {LEAF_STATUS[n]}. {s['scope_and_correction']}",
      'evidence':'records/CH03_ROOT_GEOMETRIC_AND_EARLIER_REVIEW.json;records/CH03_LITERAL_SCOPE_REVIEW.json;records/research/CH03_MANUSCRIPT_CENSUS_RECEIPT.json',
      'admission':'proposed only; no original text, cancellation or source uncertainty removed'})

transfer_out=[]
for s in transfers:
    ns=pnums(s['scope_families']);ids=re.findall(r'(?:IDX-\d{5}|IDEA-[0-9a-f]{16}|ADD-[0-9a-f]{16})',s['original_inventory_rows'])
    transfer_out.append({**s,'exact_master_rows_parsed':';'.join(ids),'actual_labels':';'.join(part_labels(ns)),
      'current_clause_disposition':status_for(ns),'remaining_scope':remaining(ns),
      'admission':'proposal only; all original transfer rows retained'})

library_out=[]
index_by_id={r['row_id']:r for r in index_out}
for s in library:
    r=index_by_id[s['row_id']];lab=r['primary_printed_label']
    library_out.append({**s,'primary_proposed_label':lab,'all_scope_labels':r['all_reviewed_labels'],
      'current_label_locator':labels.get(lab,''),'proposed_backlink_number':s['surviving_library_number'],
      'alias_decision':'Exact supplied cleanup chain retained; source EID and survivor both recorded; no number inferred from prose.',
      'theorem_number':'pending final aux after root integration','page':'pending final aux after root integration',
      'admission':'proposal only; final printed macro and aux check required'})

# Every printed formal statement is kept separately.  Examples/remarks can
# contain proof prose, so their full body is retained as a current artifact,
# never presented as a statement-first source packet.
formal=[]
rx=re.compile(r'\\begin\{(theorem|proposition|lemma|corollary|definition|example|remark|correction)\}(.*?)\\end\{\1\}',re.S)
for fn,t in chapter_text.items():
    for m in rx.finditer(t):
        ls=re.findall(r'\\label\{([^}]+)\}',m[2]); lab=ls[0]if ls else ''
        if not lab:continue
        linked=[r['row_id'] for r in index_out if lab in split(r['all_reviewed_labels'])]
        fs=[n for n in parts if lab in split(parts[n]['actual_labels'])]
        formal.append(dict(label=lab,kind=m[1],current_body=m[2].strip(),source_file=fn,
          lines=f'{t[:m.start()].count(chr(10))+1}-{t[:m.end()].count(chr(10))+1}',
          body_sha256=hashlib.sha256(m[2].encode()).hexdigest(),source_sha256=inputs[fn],
          existing_scope_related_rows=';'.join(linked),scope_parts=';'.join(f'CH03-F{n:03d}'for n in fs),
          proposed_status=status_for(fs) if fs else 'requires separate exact current-statement/known-input decision; no inferred proof status',
          proof_primary_receipts=';'.join(part_receipts(fs)),
          new_row_gate='No new row proposed solely from a label; exact known/own auxiliary identity review is recorded separately.',
          source_exposure='current prose read/censused; not a new statement-first packet'))

method_rows=[]
for g,(refs,method)in GROUPS.items():
    files=[];missing=[]
    for x in split(refs):
        if(B/x).exists(): files.append({'path':x,'sha256':sha(B/x)})
        else:missing.append(x)
    method_rows.append(dict(evidence_group=g,scope_families=';'.join(f'CH03-F{n:03d}'for n in GROUP_BY_FAMILY if GROUP_BY_FAMILY[n]==g),
      actual_records_json=canonical(files),missing_records=';'.join(missing),
      distinct_methods_and_exposure=method,actor_settings=MODEL,
      status='documentary evidence index; no automatic mathematical event'))

outfiles={}
def emit_tsv(name, data):
    assert data, name
    p=R/name
    if p.exists():
        hist=R/'HISTORY_CH03_ADMISSION_PROPOSALS'/NOW.replace(':','').replace('+','_')
        hist.mkdir(parents=True,exist_ok=True);shutil.copy2(p,hist/name)
    tmp=p.with_suffix(p.suffix+'.tmp')
    with tmp.open('w',newline='')as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
    os.replace(tmp,p);outfiles[name]=sha(p)

for name,data in [
 ('CH03_SCOPE_PART_DECISIONS.tsv',part_rows),('CH03_INDEX_ADMISSION_PROPOSAL.tsv',index_out),
 ('CH03_IDEA_ADMISSION_PROPOSAL.tsv',idea_out),('CH03_RESULT_ADMISSION_PROPOSAL.tsv',result_out),
 ('CH03_LEAF_ADMISSION_PROPOSAL.tsv',leaf_out),('CH03_TRANSFER_ADMISSION_PROPOSAL.tsv',transfer_out),
 ('CH03_LIBRARY_BACKLINKS_PROPOSED.tsv',library_out),('CH03_CURRENT_STATEMENT_CENSUS.tsv',formal),
 ('CH03_METHODS_AND_EVIDENCE.tsv',method_rows)]:emit_tsv(name,data)

p=R/'CH03_AMENDMENTS_PROPOSED.jsonl'
if p.exists():
    hist=R/'HISTORY_CH03_ADMISSION_PROPOSALS'/NOW.replace(':','').replace('+','_');hist.mkdir(parents=True,exist_ok=True);shutil.copy2(p,hist/p.name)
tmp=p.with_suffix('.jsonl.tmp');tmp.write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n'for x in amendments));os.replace(tmp,p);outfiles[p.name]=sha(p)

assert len(semantic)==139 and len(ideas)==51 and len(results)==184 and len(leaves)==30 and len(transfers)==72
assert len(set(x['row_id']for x in index_out))==139
assert all(x['primary_printed_label']=='not printed'or';'not in x['primary_printed_label']for x in index_out)
for fn,h in inputs.items():
    # Chapter files may change while this read-only proposal is prepared; retain
    # the exact snapshot and report drift, without silently pretending equivalence.
    if fn in ['INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv']:assert sha(B/fn)==h, 'Master changed during proposal: '+fn
drift={fn:{'read_sha256':h,'current_sha256':sha(B/fn)}for fn,h in inputs.items()if sha(B/fn)!=h}
receipt=dict(saved_utc=NOW,actor='/root/inventory',settings=MODEL,
 input_hashes=inputs,output_hashes=outfiles,concurrent_input_drift=drift,
 counts=dict(scope_parts=80,existing_inventory_rows=139,proposed_amendments=len(amendments),
  retained_idea_occurrences=51,literal_idea_ids=17,retained_result_occurrences=184,literal_result_ids=66,
  paired_manuscript_clauses=30,chapter1_transfer_rows=72,library_alias_rows=len(library_out),current_formal_statements=len(formal)),
 source001_statement_change_within_repeated_exact_ids=0,
 unresolved_scope_parts=[f'CH03-F{n:03d}'for n in sorted(PENDING)],
 mathematical_admissions=0,master_mutations=False,event_mutations=False,
 boundaries=['This is an occurrence-level proposal, not a chapter admission.',
 'Known atom additions and exact current auxiliary-result additions are prepared in separate tables; this first packet is not the final concrete apply plan.',
 'No source statement, inherited check, historical ownership annotation or prior admitted Chapter1 status is overwritten.',
 'Only one primary printed label is proposed per inventory row; all additional labels remain in annex/reason.',
 'No theorem or page number is inferred before the final root aux/build.'])
p=R/'CH03_ADMISSION_PROPOSAL_RECEIPT.json';p.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt['counts'],ensure_ascii=False));print('receipt_sha256',sha(p))
