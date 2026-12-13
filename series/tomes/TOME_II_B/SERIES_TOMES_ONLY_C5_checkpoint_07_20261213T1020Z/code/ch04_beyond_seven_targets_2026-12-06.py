#!/usr/bin/env python3
"""Append-only map of statements not discharged merely by the seven main targets."""
from pathlib import Path
import csv,datetime,hashlib,json,re
from collections import defaultdict,Counter
B=Path(__file__).resolve().parents[1]
W=B.parent
I=B/'records/CH04_STATEMENT_INTAKE_2026-12-05'
D=B/'records/CH04_SCOPE_ADJUDICATION_STAGE1_2026-12-05'
O=B/'records/CH04_BEYOND_SEVEN_TARGETS_2026-12-06'
def sha(s):return hashlib.sha256(s.encode() if isinstance(s,str) else s).hexdigest()
def fs(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def rows(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def jt(p,x):
    with p.open('x') as f:f.write(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def tt(p,x):
    with p.open('x',newline='') as f:
        z=csv.DictWriter(f,fieldnames=list(x[0]),delimiter='\t',lineterminator='\n');z.writeheader();z.writerows(x)

# Each key was individually read. Grouping is documentary, not an equality or
# implication assertion. All 59 exact ID/statement-hash groups remain separate.
C={
 'B-PA:divisor-hom':('earlier input','Chapter2; Chapter4 use','Integral product-Picard/Hom correspondence. S4 does not prove this identification or its signs.'),
 'B-PA:mixed-polarization':('additional local target','Chapter4; Chapter2 source','For a product eta of n-1 ample classes, the declared negative Picard map is a polarization. Keep sign, full mixed class and Picard/Albanese definitions.'),
 'B-PA:mixed-lefschetz':('additional local target','Chapter4','Mixed degree-one HL and a common rational divisorial inverse are separate from the denominator theorem S4.'),
 'E:RESEARCH_SA06:C.4b':('partly S4; additional clauses','Chapter4','S4 covers the full kernel exponent equivalence. Mixed-curve realization, normalized inverse divisor, and free ell-adic lattice index require distinct statements/events.'),
 'B-PA:denominator-examples':('partly existing S4 examples','Chapter4','Production covers [a], product denominators and nonreduced mu_p. Ordinary elliptic Frobenius as the actual isogeny example is a further specialization, not literally printed there.'),
 'B-PA:integral-tate-isogeny':('additional local target','Chapter4','Exact free Tate-lattice index ell^v_ell(degree) is not the least inverse denominator; it needs its own statement and excludes ell=characteristic in the usual Tate module.'),
 'B-PA:jacobian-realization':('earlier normalization input','Chapter2; Chapter4 use','Precise Jacobian action and Poincare minus signs remain a separate normalization claim.'),
 'E:RESEARCH_SA06:C.1b':('earlier transfer; separate negative theorem','Chapter4 from Chapter2','Very general quintic counterexample to literal cycle maps modulo algebraic equivalence; not modern cohomological B.'),
 'E:RESEARCH_SA06:C.1c':('earlier transfer; separate exact sequence','Chapter4 from Chapter2','Divisorial Lefschetz injection modulo algebraic equivalence and exact Griffiths cokernel. This worker previously saw its interleaved argument; no clean reproof provenance.'),
 'E:RESEARCH_SA06:C.1f':('earlier transfer; universal-range classification','Chapter4 from Chapter2','Tautological i=0 or2i=n versus counterexamples in every1<=i<n/2. Keep universal quantifier and cycle equivalence.'),
 'E:RESEARCH_SA06:C.1e':('earlier transfer; primitive negative control','Chapter4 from Chapter2','Whole modulo-algebraic primitive kernel zero on quintic timesP1 despite infinite cycle-class kernel. Stronger than zero cohomological primitive space.'),
 'B-CE:raw-intersection':('earlier transfer; sign control','Chapter4 from Chapter2','Exact raw self-intersection formula admits both signs before primitive normalization; not a standard-I counterexample.'),
 'B-LA:strings':('classical supporting input','Chapter4','Graded HL decomposition and conversion of classical/unit-step coefficients. S3 assumes the explicit strings; this is the link from general graded spaces.'),
 'B-LA:central-annihilators':('additional local target','Chapter4','Actual ring membership of extreme-degree projectors from joint kernel/spanning images and two-sided inverses. Not just existence in a full endomorphism algebra.'),
 'B-LA:degree-projectors':('additional local target','Chapter4','Homogeneous inverse maps inside E give all degree projectors, with paired-degree refinement when E is adjoint-stable.'),
 'B-LA:primitive-projectors':('additional local target','Chapter4','Degree-cutoff formula gives primitive and string projectors and normalized lowering; all cutoff and inverse hypotheses must be bound.'),
 'B-LA:universal-ring':('S3 plus existing multiplicity corollary','Chapter4','Explicit integral matrix-ring theorem is S3. Production multiplicity corollary covers the represented graded-space image once the standard string decomposition is supplied.'),
 'B-LA:integral-exterior':('additional normalization counterexample','Chapter4','Rank-four symplectic exterior factor2 is distinct from the existing length-two weighted-lowering counterexample; retain both mechanisms.'),
 'B-LA:ungraded-nonuniqueness':('additional normalization counterexample','Chapter4','Conjugation by1+cL preserves ungradedL but changes grading/lowering. Not covered by S3, which fixes the grading and both operators.'),
 'B-LA:top-counterexample':('additional finite-algebra counterexample','Chapter4','Same nonzero top cube does not imply the same HL behaviour; the algebra is outside Poincare/Gorenstein if its middle pairing is deficient.'),
 'B-LA:order-two':('additional local target','Chapter4','Full multiplication-table associativity iff four-variable alternation; PD iffQ perfect and HL iffphi perfect. Independent of quaternionic exterior targetS2.'),
 'B-LA:hyperplane-endpoints':('additional local target','Chapter4','Restriction/Gysin identities have actual middle-kernel endpoint corrections. S6 concludes maps of incidence varieties, not all operator identities.'),
 'B-LA:mixed-critical-correction':('additional local target','Chapter4','Different critical maps on odd-dimensional X timesY and even-dimensional X²; preserve powers and codimensions.'),
 'B-LA:critical-equivalence':('additional local target','Chapter4','Under B(Y), correctly typed critical product surjectivity impliesB(X); converse uses product stability. Not automatic fromS6.'),
 'E:SIGN_NEXT:prop:literal-critical-fails':('additional geometric negative control','Chapter4','Explicit P1 timesP1 andP2 examples refute the old unweighted Gysin/lift wording; separate from abstract linear-data failure.'),
 'B-LA:coates-labels':('historical dictionary with scope caution','Chapter4','Secure operational A/C matches must be distinguished from historically inferred B/D names where original definitions are absent. A dictionary is not a theorem implication.'),
 'B-LA:rational-inversion':('named classical algebraic input','Chapter4','Cayley-Hamilton inversion uses a rational characteristic polynomial and actual algebraic composite; not arbitrary inverse algebraicity.'),
 'B-LA:positive-splitting':('additional conditional local target','Chapter4; Chapter5','Positive rational adjoint trace on actual finite correspondence algebra removes radical and splits algebraic injections. Rational traces or purity alone do not suffice.'),
 'B-LA:jannsen':('named classical input','Chapter5; Chapter4','Numerical motives are semisimple; no homological/Chow promotion. Primary verification is separate from target proofs.'),
 'B-LA:incidence-detection':('supporting local S6 statement','Chapter4','Actual family-to-incidence morphism detected by H1 and all divisor tests, including rational Poincare multiplicity. Needs an explicit local proof/input event even if used insideS6.'),
 'E:IIIA_02_HEIGHTS:thm-height-hyperplane':('S6 target','Chapter4','S6 includes exact hyperplane ranges and smooth-axis fixed part with integral incidence object and inseparable descent conventions.'),
 'E:IIIA_04_SURFACES:thm-surface-criterion':('S1 target','Chapter4; Chapter11 boundary','S1 fixes the original finite field and coefficient prime; no automatic geometric finitely-generated-field consequence.'),
 'B-LA:hilbert-char2':('supporting local S1 statement','Chapter4','Finite-flat double cover and precise reduced/nonreduced exceptional-divisor pull/push identities inchar2 are separate geometric assertions.'),
 'B-LA:surface-pairing':('supporting local S1 statement','Chapter4','Exact Hilbert-square incidence form c(alpha.gamma)+2a²(alpha.h)(gamma.h), with c>0. S1 conclusion does not itself record this formula.'),
 'E:IIIA_04_SURFACES:cor-surface-all-divisors':('stronger extension beyond S1','Chapter11; Chapter4 corollary','All finite fields test surfaces iff geometric divisor Tate for all smooth proper varieties over every finitely generated field of characteristicp. Needs additional reduction inputs and exact quantifiers.'),
 'E:AXES:thm-axes-transfer':('S7 target','Chapter4','S7 is conditional ambient transfer with one density-half set, positive rational product polarizations, exact algebraic kernel and finite-field rank conventions.'),
 'B-LA:centre-gram':('supporting local S7 formula','Chapter4','S7 states positivity of the centre Gram matrix; the explicit normal-Chern polynomial and quantitative leading term are stronger local data.'),
 'B-LA:orthogonal-monodromy':('supporting local S7 statement','Chapter4; Chapter13','Fourth moment, reflection and rank>8 full orthogonal monodromy are separate input assertions; their route wording is source exposure, not a fresh derivation.'),
 'B-LA:torus-density':('supporting local S7 statement','Chapter4; Chapter13','Joint ambient-variable torus condition excludes all-degree multiplicative relations. Exact torus statement is more than the final selected-axis conclusion.'),
 'B-LA:density-parity':('supporting local S7 sharpness claim','Chapter4','Sharp density-half obstruction from determinant-negative component is a further necessity/sharpness assertion; S7 only asks existence of a half-density set.'),
 'B-LA:ambient-sign':('supporting local S7 sign comparison','Chapter4','Actual split injection does not alone identify sign. Relative lift/positive-spectrum ratio is a distinct mechanism with its hypotheses, not a formal rank argument.'),
 'B-LA:pair-tensors':('supporting local S7 tensor assertion','Chapter4','All even potential invariants have algebraic pair tensors with rational Gram model and rational represented coefficients; keep actual algebraicity and rational descent.'),
 'B-LA:ample-segment':('additional local target','Chapter4','Common smooth lift controls the whole real ample segment and nondegenerate represented-cycle forms. It is not generic polarization independence.'),
 'B-LA:quaternionic-cone':('S2 target','Chapter4','Exact admissible-prefix exterior quotient and mixed primitive form are S2; a general volume/apolar algebra is not a substitute.'),
 'B-LA:all-polarizations':('strictly stronger application beyond S7','Chapter4','All rational ample divisors, nonambient surface components and mixed real classes require separate geometric application beyond S2 plus product-onlyS7. Current001 adds all-polarization inverse algebraicity.'),
 'B-LA:apolar-warning':('additional explicit negative control','Chapter4','Specific apolar determinant has a positive zero, showing that an arbitrary volume polynomial need not support the exterior theorem. Distinct from S2 admissible geometry.'),
 'E:AXES:thm-axes-density':('additional input-specialization theorem','Chapter4; Chapter7/Chapter11 inputs','Applying contemporary CM-Hodge and transfer to arbitrary abelian ambient is a separate premise-verification step; S7 itself keeps ambient hypotheses conditional.'),
 'B-LA:elliptic-reconstruction':('additional classical specialization','Chapter4; Chapter7','Elliptic-product Tate spanning and Hodge type give independent classical ambient hypotheses. All-ample/mixed conclusion additionally requires the stronger polarization extension.'),
 'E:VOL_III_A_MOTIVES:cor-power-critical':('additional selected-fourfold consequence','Chapter4','Hyperplane inversion onB and weighted Segre-hyperplane maps onB² with exact Alg3/Alg5 degrees; not part ofS7 wording.'),
 'E:SIGN_NEXT:SN-10':('version-sensitive additional local target','Chapter4','Historical unlocated-witness row stays historical. Current001 supplies exact abelian retractions and weighted right inverse, which must receive its own event; no inference-based replacement of the earlier record.'),
 'B-LA:quadratic-signs':('additional finite-local sign control','Chapter4; Chapter7','Finite discriminant/Hasse data determine negative index modulo4, not full signature; low rank<=3 versus rank4 opposite signs remain separate.'),
 'B-LA:ahc-product-correction':('separate formulation-specific assertion','Chapter4; Chapter5','UnderB(X), X timesP1 satisfies the supplied unrestricted-domination AHC-II formulation. Do not equate this with stronger Hodge-type conjectures; full formulation needed.'),
 'WB-0001.009':('S5 and existing trace production','Chapter4; Chapter13','Exact signed compact-support trace remainder with actual Gysin kernel isS5; existing production includes a nonzero-kernel example.'),
 'B-LA:cm-ordinary':('external primary input','Chapter7; Chapter4 application','Contemporary ordinary rational CM-Hodge theorem is a named external input with exact version/primary receipt, not proved by anyS target.'),
 'B-LA:cm-origin':('external-input proof audit clause','Chapter7 source audit','Actual doubled Schwartz-form value at zero and normalizedq1 factors. This is a source-specific analytical input, not a new Chapter4 main theorem.'),
 'B-LA:cm-constant-term':('external-input proof audit clause','Chapter7 source audit','Probability-normalized anisotropic theta constant term equals Schwartz value atzero with a finite test function giving nonzero value. Keep analytic hypotheses and normalization.'),
 'B-LA:cm-rational-extraction':('external-input proof audit clause','Chapter7 source audit','Four rational algebraic Hom maps at one finite level yield balanced Hodge eigenline; exact geometric/analytic source hypotheses stay separate from formal motive algebra.')
}

def main():
    if O.exists():raise SystemExit('Append-only packet exists')
    cs=rows(I/'CANONICAL_SOURCE_OCCURRENCES.tsv');groups=defaultdict(list)
    for r in cs:groups[(r['id'],r['statement_sha256'])].append(r)
    assert len(groups)==59 and len({k[0] for k in groups})==57 and {k[0] for k in groups}==set(C)
    out=[];bindings=[]
    for num,((sid,h),rs) in enumerate(groups.items(),1):
        assert all(r['statement_only']==rs[0]['statement_only'] for r in rs)
        bucket,home,note=C[sid]
        if sid=='E:SIGN_NEXT:SN-10' and 'unlocated' in rs[0]['statement_only']:
            bucket='historical unresolved witness; preserve without replacing'
        out.append({'group_id':f'CAN{num:02d}','source_id':sid,'statement_sha256':h,
          'strongest_retained_statement':rs[0]['statement_only'],'target_coverage':bucket,
          'proposed_home':home,'scope_decision':note,'source_occurrences':len(rs),
          'exact_paths_and_rows':canon([{'path':r['source_file'],'logical_row':r['logical_row'],'occurrence_id':r['occurrence_id'],'source_sha256':r['source_file_sha256']} for r in rs]),
          'new_proof_or_admission':'none','future_event_rule':'Check this exact statement and hypotheses; bind every occurrence/version separately.'})
        bindings.append({'group_id':f'CAN{num:02d}','occurrences':rs})
    currentpath='source_updates/TOME_II_B_in_001/extracted/work/book/b_lefschetz_algebras.tex'
    formal=[r for r in rows(I/'FORMAL_STATEMENT_OCCURRENCES.tsv') if r['source_file']==currentpath and r['exact_statement']]
    assert len(formal)==17
    target={'prop-bl-universal':'S3 plus production multiplicity corollary','thm-bl-heights-h':'S6','thm-bl-surfaces':'S1','thm-bl-axis-transfer':'S7','thm-bl-quaternionic':'S2','prop-bl-actual-kernel':'S5'}
    extras={
      'prop-bl-degree-projectors':('Chapter4','All degree projectors belong to the graded operator ring containingL and homogeneous inverses of allHL powers; preserve adjoint-stable paired-degree refinement.'),
      'prop-bl-order-two':('Chapter4','With the exact multiplication table, associativity iff four-variable alternation; PD iffQ nondegenerate; xi-Lefschetz iffphi nondegenerate. Supply the table at228-244.'),
      'lem-bl-inversion':('Chapter4 known input','Algebraic compositevu invertible with rational characteristic polynomial has algebraic inverse; ifu isomorphism its inverse is algebraic.'),
      'thm-bl-jannsen':('Chapter5 known input; Chapter4 use','Rational numerical motives are abelian semisimple without standard conjectures. No homological or Chow strengthening.'),
      'lem-bl-incidence-detection':('Chapter4 local input forS6','Actual parameter-to-incidence maps are detected by the appropriate H1 tensor component/divisor tests; a cohomologically zero correspondence induces zero up to isogeny.'),
      'cor-bl-geometric-tate':('Chapter11 extension; Chapter4 corollary','All finite-field S1 assertions iff geometric divisor Tate on all smooth proper varieties over every finitely generated field of characteristicp.'),
      'lem-bl-ample-segment':('Chapter4','UnderD andHL/I forH0 plus a common smooth characteristic-zero lift ofY,H0,D, HL/I persist along the entire real segment.'),
      'cor-bl-all-ample':('Chapter4 stronger application','Under ambientI, every rational ample divisor on every selectedpower hasHL/I and algebraic inverse; all real mixedample products have mixedHL and positive primitive pairing.'),
      'prop-bl-elliptic':('Chapter4 specialization; Chapter7 inputs','For ambient elliptic products, classical results supply both ambient premises independently of contemporary CM input. Full all-ample/mixed conclusion additionally depends on its separate extension.'),
      'prop-bl-abelian-retractions':('Chapter4','Unit-step s=Lambda_A j_* andt=j*Lambda_A are algebraic with exact low/high degree retractions; B(Y), products, and even-dimensional weighted right inverse j*Lambda².'),
      'cor-bl-weighted-critical':('Chapter4','SelectedfourfoldB hasB on every smooth hyperplane; Segre Z inB² has restriction ontoAlg3 and weightedL j_*:Alg3Z ontoAlg5B².')}
    frows=[]
    for r in formal:
        labels=json.loads(r['labels'])
        primary=[lab for lab in labels if lab in target or lab in extras]
        assert len(primary)==1
        lab=primary[0]
        if lab in target:coverage=target[lab];home='Chapter4';strong='Exact target scope, subject to its independent proof event; no automatic admission here.'
        else:home,strong=extras[lab];coverage='Outside the seven target statements; separate local/input/application event'
        frows.append({'source_label':lab,'all_source_labels':r['labels'],'source_file':r['source_file'],'source_sha256':r['source_file_sha256'],
          'lines':r['line_start']+'-'+r['line_end'],'statement_sha256':r['statement_sha256'],
          'exact_statement':r['exact_statement'],'target_coverage':coverage,'proposed_home':home,
          'strongest_scope_to_check':strong,'new_proof_or_admission':'none'})
    assert sum(r['source_label'] in extras for r in frows)==11
    # Broader source statements are scope branches, not silently absorbed into core.
    bnd={r['row_id']:r for r in rows(D/'MASTER_BOUNDARY_OCCURRENCES.tsv')}
    branches=[
      ('CRITICAL','Chapter4',['IDX-06467','IDX-06460'],'Exact A0 iff restriction detection plus weighted Gysin condition, and weighted Gysin iff ordinaryG0 plusA0(W); corrected square-hyperplane reduction. No replacement ofW byY².'),
      ('PRIMITIVE_INCIDENCE','Chapter4',['IDX-05349','IDX-07261','IDX-07262'],'Universal numerical abelianI equivalent to signed primitive incidence ampleness, even with one fixed elliptic parameter; distinct relative geometric incidence/sign transfer packages with actual projectors and abelian targets.'),
      ('ALL_AMPLE','Chapter4',['IDX-07290','IDX-07291','IDX-07292','IDX-07871'],'Selected surface-square, unrestricted powers, mixed real forms and centred-surface sufficient conditions are stronger than product-onlyS7. Preserve different hypotheses and versions.'),
      ('RESIDUAL_TENSORS','Chapter4 / Chapter7',['IDX-07226','IDX-05338','IDX-08068'],'Quaternionic multiplicity-two and actual relative line/plane tensor packages; explicit cyclic/dyadic families have residual algebraicity alternatives and density1/4 or1/2. These are not the quaternionic exterior theoremS2.'),
      ('NONLIFTING','Chapter7; Chapter4 axes application',['IDX-07258'],'Positive algebraic primitive line may fail to lift on abstract models with exact ramification/initial-support conditions; no blanket arbitrary-ramification claim.'),
      ('FINITE_EQUIVALENCE','Chapter11 / Chapter2',['IDX-07683'],'Actual CH_Q=numerical and all-field constant-base-change equivalence assertion is substantially stronger thanB/D orS7 and needs its own input/proof.'),
      ('WEIGHT_MONODROMY','Chapter13',['IDX-07846','IDX-07847'],'Primitive restriction-image nondegeneracy under globally simple target spectrum plusmixedD, or targetI plusmixedD; no universal threefold conclusion.'),
      ('HEIGHT_DOMAINS','Chapter16',['IDX-07172','IDX-07173'],'Full incidence is indefinite while primitive incidence may be positive; exact ambient/axis height isometry and radical conditions on actualCHhom are notS6 incidence fixed-part statements.'),
      ('CORRESPONDENCE_RADICAL','Chapter4 / Chapter2',['IDX-07273'],'Dimension threshold for semisimplicity of the specific cycle operator algebra, with quartic-product radical despite primitive positivity; not Jannsen numerical semisimplicity.'),
      ('FERMAT','Chapter7; Chapter4 / Chapter11 examples',['IDX-07879'],'Explicit septic Tate cycles, finite-extension ranks and specialization dimensions remain separate arithmetic/geometric examples.')]
    br=[]
    for key,home,ids,statement in branches:
        br.append({'branch':key,'home':home,'strongest_retained_scope':statement,
                   'sources':[{'occurrence_id':oid,'source_id':bnd[oid]['source_id'],'declared_locator':bnd[oid]['statement_locator'],
                               'available_mapped_paths':bnd[oid]['statement_paths'],'unit_ids':json.loads(bnd[oid]['unit_ids']),
                               'raw_statement_sha256':bnd[oid]['source_statement_sha256']} for oid in ids],
                   'limit':'Use occurrence-level reviews for all hypotheses. A declared original locator with no mapped file is a retained witness limit, not a new source opening.'})
    O.mkdir()
    tt(O/'CANONICAL_TARGET_COVERAGE.tsv',out)
    jt(O/'CANONICAL_OCCURRENCE_BINDINGS.json',bindings)
    tt(O/'CURRENT001_FORMAL_TARGET_MAP.tsv',frows)
    jt(O/'BROADER_STATEMENT_BRANCHES.json',br)
    prod=[
      ('chapters/04_integral_operators.tex','a6388b0824befc485d1c88557301eb34aa2c61ab7aeae75b7823d5ae08b8448c',[[22,32],[101,114],[123,131]]),
      ('chapters/04_isogeny_denominators.tex','ee0981f0baf119c4dedae7677f9ace8ba2d5ecc3c2c31e36a128888b29048d10',[[21,36],[81,109]]),
      ('chapters/04_affine_trace.tex','039758e646726d2744fde7274e938c6112df93e1f9caa4770dd952e003b563f6',[[10,48],[121,136]])]
    exposures={'purpose':'Declaration-only coverage comparison, source-informed documentary worker.',
      'production_readings':[{'path':p,'sha256_at_read':h,'ranges_inclusive':rs} for p,h,rs in prod],
      'inline_argument_exposure':'The extractor also returned worked example04_isogeny_denominators.tex81-109 and04_affine_trace.tex121-136. Their inline derivations were read. This is explicitly source exposure; no clean independent proof status is claimed.',
      'proof_environment_bodies_read':False,
      'canonical_readings':'All59 exact canonical ID/statement-hash groups displayed in full. Some statement summaries contain route hints (moment/reflection, determinant division, theta extraction); these are source-informed exposure, not proof bodies or fresh derivations.',
      'current001_readings':'Eleven formal declarations outside the core targets and the universal-ring declaration were re-read from the frozen formal statement extraction, no following proofs.',
      'fresh_worker_packets_changed':False,'masters_changed':False,'production_changed':False}
    jt(O/'EXPOSURE_RECEIPT.json',exposures)
    md=['# Mathematical statements beyond the seven main targets','',
        'This is a documentary statement map. It supplies no new proof or admission. Exact per-occurrence bindings remain in the occurrence-scope freeze. Shared labels, logical consequences and use inside a main proof do not replace a checked statement event.','',
        '## Current authoritative source001','',
        'The current source is `source_updates/TOME_II_B_in_001/extracted/work/book/b_lefschetz_algebras.tex`, SHA-256 `24d95e3c38f486f5fcd770fbdeb3f6e135f8c1d4f33e24f8fff8d9750ae6cb90`. Six of its17 formal declarations are directly represented by S1, S2, S3, S5, S6 and S7; S4 comes from the earlier Picard/Albanese source. The other11 declarations are listed below.','',
        '| Source label | Lines | Strongest scope requiring its own check |','|---|---:|---|']
    for r in frows:
        if r['source_label'] in extras:md.append('| '+r['source_label']+' | '+r['lines']+' | '+r['strongest_scope_to_check']+' |')
    md += ['', '## Additional local obligations and source boundaries','',
       'The canonical table preserves all59 exact statement groups and all306 occurrences. Beyond the11 formal declarations, it retains actual primitive/string projector formulas, hyperplane endpoint identities, critical-map equivalences, mixed degree-one polarization and Tate-lattice index, literal cycle-Lefschetz counterexamples, integral exterior and ungraded controls, characteristic-two Hilbert-square identities, the exact surface-pairing formula, the centre Gram polynomial, full-monodromy and torus statements, pair-tensor rationality, sharp density, apolar and finite-local-sign countercontrols, and formulation-specific unrestricted domination. These may support S1-S7, but each exact statement remains a distinct verification obligation.','',
       'The seven targets do not themselves prove external inputs: Jannsen numerical semisimplicity; classical elliptic-product Tate/Hodge input; the contemporary CM-Hodge theorem; or its analytic and rational-extraction audit clauses. Earlier Chapter1/2 homes and checks remain preserved.','',
       '## Broader isolated source branches','']
    for x in br:
        md += ['### '+x['branch']+' — '+x['home'],'',x['strongest_retained_scope'],'']
        for s in x['sources']:
            md.append('- `'+s['occurrence_id']+'` / `'+s['source_id']+'`: `'+s['declared_locator']+'`; units '+', '.join(s['unit_ids'])+'.')
        md.append('')
    md += ['## Existing production and unresolved witnesses','',
       'S3 production already contains its multiplicity-space corollary and the weighted integral-lowering counterexample. S4 production contains the exact kernel exponent and examples distinguishing exponent, degree and geometric points. S5 production contains the actual Gysin-kernel trace statement and a nonzero-kernel example. The exact declarations were compared at the hashes in the exposure receipt; no proof or admission is inferred from this comparison.','',
       'All57 mathematical headings and two bibliography titles have availability decisions in the frozen occurrence packet.24 exact original files are available;35 exact mapped origins are not. No strongest mathematical statement is reconstructed from those headings alone. The availability check is not a claim that the available bodies or their proofs were read.','',
       'This map is not a standalone fresh-worker prompt. Before assigning an additional target, include its full definitions, coefficient conventions and inherited geometric hypotheses. No proof hints from this source-informed packet should be included in a fresh statement-only context.','']
    (O/'SUMMARY.md').write_text('\n'.join(md))
    receipt={'frozen_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'actor':'/root/blind_surface_final',
      'model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','reasoning_effort':'not separately exposed','human_check':False,
      'counts':{'canonical_exact_groups':59,'canonical_occurrences':306,'current001_formal_declarations':17,'direct_target_declarations':6,'additional_current001_declarations':11,'broader_branches':len(br)},
      'coverage_categories':dict(Counter(r['target_coverage'] for r in out)),
      'artifacts':{str(p.relative_to(B)):fs(p) for p in O.iterdir() if p.is_file()},
      'inputs':{str(p.relative_to(B)):fs(p) for p in [I/'CANONICAL_SOURCE_OCCURRENCES.tsv',I/'FORMAL_STATEMENT_OCCURRENCES.tsv',B/'records/CH04_OCCURRENCE_SCOPE_FREEZE_2026-12-06/RECEIPT.json']},
      'reproduction_script':{'path':str(Path(__file__).relative_to(B)),'sha256':fs(Path(__file__))},
      'admission':'none; exact checked statements and proof events must be bound per occurrence later',
      'reproduction_preflight_failure':'First run stopped before creating the output directory because three declarations include both theorem and equation labels. The corrected script selects the unique target/local declaration label and preserves all labels. No packet was overwritten.',
      'masters_modified':False,'production_modified':False,'prior_frozen_files_modified':False,
      'strict_surface_main_attempts_still_failed':True}
    jt(O/'RECEIPT.json',receipt)
    print(json.dumps({'receipt':str(O/'RECEIPT.json'),'sha256':fs(O/'RECEIPT.json'),'summary':str(O/'SUMMARY.md'),'counts':receipt['counts']},indent=2))

if __name__=='__main__':main()
