#!/usr/bin/env python3
"""Prepare, but never apply, the source-specific Chapter 2 admission packet.

No mutation of INVENTORY.tsv, CHECK_EVENTS.tsv, or INVENTORY_AMENDMENTS.jsonl.
The named semantic decisions below precede the mechanical label/event joins.
Label existence and prior P/R/L/D placement codes are not proof tests.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from ch02_mathematical_statuses import row_math_status

ROOT = Path('/workspace/scratch/5bf771930fc0')
TOME = ROOT / 'TOME_II_B'
parser = argparse.ArgumentParser()
parser.add_argument('--output', type=Path, default=ROOT/'tmp_work_cp06/inventory')
args = parser.parse_args()
OUT = args.output
REC = OUT/'records'
REC.mkdir(parents=True, exist_ok=True)
NOW = datetime.now(timezone.utc).isoformat()
ACTOR = ('GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; '
         'TOME_II_B/inventory; same inherited configuration as recorded in DECISIVE_STEPS.md; '
         'source/receipt reconciliation, not an additional independent mathematical proof')

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def table(p):
    with Path(p).open(newline='', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
def split(s): return [x.strip() for x in s.split(';') if x.strip()]
def unique(xs): return list(dict.fromkeys(x for x in xs if x))
def dump(name, rows, fields=None):
    p=REC/name
    if fields is None: fields=list(rows[0]) if rows else []
    with p.open('w', newline='', encoding='utf-8') as f:
        w=csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)
    return p
def jdump(name, obj):
    p=REC/name; p.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n'); return p
def jsonline(p, rows):
    p.write_text(''.join(json.dumps(r, ensure_ascii=False)+'\n' for r in rows))

inputs = ['INVENTORY.tsv','CHECK_EVENTS.tsv','records/INVENTORY_AMENDMENTS.jsonl',
 'records/CH02_OCCURRENCE_JOINS.tsv','records/CH02_SOURCE_MAP.tsv',
 'records/CH02_ATOMIC_INTEGRATION_PLAN.tsv','records/STATEMENTS_ONLY_CH02.tsv',
 'records/CH02_LEAF_CLAUSE_ADMISSION_PLAN.tsv','records/CH02_LEAF_INDEX_CLAUSE_PLAN.tsv',
 'records/CH02_LEAF_INDEX_ADMISSION_PLAN.tsv','records/CH02_CURRENT_KNOWN_RESULT_CROSSWALK.tsv',
 'records/CH02_LATER_CHAPTER_TRANSFERS.tsv','records/CH02_LEAF_LATER_CHAPTER_TRANSFERS.tsv',
 'records/SOURCE_RECORDS/ideas.jsonl','records/CH02_CURRENT_PRINTED_LIBRARY_MAP.tsv',
 'records/CH02_GENERAL_P_MAPS_COVERAGE.tsv','records/CH02_EXPOSED_REFEREE.md',
 'records/INVENTORY_NEW_FINDINGS_CANDIDATES.tsv',
 'records/CH02_GROUND_BOUNDED_RECTANGLE_REFEREE.md',
 'records/CH02_NUMERICAL_RECTANGLES_EXPOSED_REFEREE.json',
 'records/CH02_CLEMENS_BOUNDED_TAIL_EXPOSED_REFEREE.json',
 'records/CH02_INVERSE_SUBSECTION_EXPOSED_REFEREE.json',
 'records/CH02_TAIL_SCOPE_CLOSURE.json',
 'records/SOURCE001_DOCUMENTARY_INTEGRATION_RECEIPT.json']
input_hashes={p:sha(TOME/p) for p in inputs}
input_hashes['code/ch02_mathematical_statuses.py']=sha(TOME/'code/ch02_mathematical_statuses.py')
if (TOME/'records/CH02_H1_INTEGRATION.json').exists():
    for p in ['records/CH02_H1_INTEGRATION.json','records/CH02_H1_PRIMARY_RECEIPT.json','records/derivations/ch02_generating_curve_h1_derivation.md','records/CH02_H1_EXPOSED_REFEREE.json']:
        input_hashes[p]=sha(TOME/p)
if (TOME/'records/CH02_ORDINARY_DEFECT_PRODUCT_COMPARISON.json').exists():
    for p in ['records/CH02_ORDINARY_DEFECT_PRODUCT_COMPARISON.json','records/derivations/ch02_ordinary_defect_product_derivation.md']:
        input_hashes[p]=sha(TOME/p)
master_rows=table(TOME/'INVENTORY.tsv'); master={r['row_id']:r for r in master_rows}
events=table(TOME/'CHECK_EVENTS.tsv'); event_by_id={r['event_id']:r for r in events}
assert len(master)==len(master_rows) and len(event_by_id)==len(events)
events_by_label=defaultdict(list)
for e in events:
    if e['event_id'].startswith('TOME-II-B-CH02-'):
        events_by_label[e['statement_id']].append(e['event_id'])
event_sig=defaultdict(list)
for e in events:
    event_sig[tuple(e[k] for k in ('statement_id','date','who','type','outcome'))].append(e['event_id'])

chapters=sorted((TOME/'chapters').glob('02*.tex'))
chapter_hashes={str(p.relative_to(TOME)):sha(p) for p in chapters}
labels={}
for p in chapters:
    for m in re.finditer(r'\\label\{([^}]+)\}',p.read_text()):
        labels[m[1]]=f'{p.relative_to(TOME)}:{p.read_text()[:m.start()].count(chr(10))+1}'
def actual_labels(vals): return unique(x for x in vals if x in labels)
def event_ids(vals): return unique(e for l in vals for e in events_by_label.get(l,[]))
def event_records(ids): return unique(v.strip() for e in ids for v in event_by_id[e]['record'].split(';') if v.strip())

families=table(TOME/'records/CH02_ATOMIC_INTEGRATION_PLAN.tsv')
fam={r['atomic_family_id']:dict(r) for r in families}

# These are mathematical scope decisions, not consequences of the later joins.
overrides={
 4:('prop:albanese-rectangle;prop:ordinary-chow-rectangles','proved current reconstruction plus credited Mumford/Roitman inputs',
    'The quotient rectangle is distinct from ordinary rational Chow. All three canonical 435.9 clauses are printed: six universal formulations, the specified complex generic rectangle of infinite order, and all-primary finite-field vanishing. No arbitrary-X converse is inferred.'),
 6:('prop:pointgroup-algebraic-multiple;ex:integral-point-division;ex:ordinary-frobenius-duality;prop:supersingular-pointgroup-duality;lem:divisible-domain-multiplier;prop:algebraic-multiple-family-category;prop:algebraic-multiple-inverses;prop:inverse-nilpotence-scope',
    'proved restricted formulations; broader inverse question retained as an explicit gap',
    'Actual Albanese-respecting homomorphisms form the stated category; arbitrary set-map saturation fails. Rational fractions require torsion annihilation. Prime-to-p descent, ordinary Frobenius obstruction and supersingular positive case are distinct. Abelian/polynomial/nilpotent numerical-split inverse cases do not prove the arbitrary higher-P bijection claim.'),
 9:('known:regular-family-torsor;known:two-quadrics-rationality','known results precisely cited at separate primary scopes',
    'ACMV 2026 v2 gives the regular-homomorphism family torsor, components, Baer addition and pushout from canonical Albanese. Benoist–Wittenberg corrected author v5 gives the two-quadrics line criterion over arbitrary fields, including imperfect characteristic two. The alternate ACMV proof retains its separate perfect/odd-imperfect scope.'),
 13:('eq:morphic-walker-ordinary;prop:morphic-albanese-detection','known Walker inputs with a checked finite-target distinction',
     'Full morphic IMHS functoriality and right-exactness are separated from the finite coniveau Jacobian. The finite target is an abelian variety and maps by a finite isogeny to the ordinary algebraic intermediate Jacobian. The inherited left-exact wording is corrected; no finite target is substituted for the full morphic target.'),
 19:('thm:effective-albanese-sixfold;lem:generic-albanese-family-test;cor:effective-elliptic-cylinder','proved specified effective family, generic-value test and complete elliptic-cylinder assertion',
     'The marked-point theorem keeps every embedding and a dominant model admitting arbitrary witness coefficients. Canonical 401.5 is now separately stated: the rational Lawson cylinder is injective, while both finite Walker and ordinary abelian family maps vanish. Its contraction equation alone was not the full statement.'),
 35:('prop:bounded-cycle-consequences;prop:finite-family-numerical-consequences;sec:cycle-equivalence-unresolved','proved specified implications; deleted and undefined arrows remain explicit gaps',
     'A fixed effective translate and finite numerical classes give bounded cycles; bounded filtered K lifts give the factorial realization and finite numerical classes. The finite-type relative-cycle/connected-stratum premise gives a finite kernel modulo algebraic equivalence and an integral numerical lattice. No bounded-cycle/bounded-K equivalence is inferred without the missing integral K-equivalence definition and a bounded lifting proof; K3 refutes the universal Chow-class premise only.'),
 37:('known:numerical-divisor-criterion','known theorem precisely cited',
     'Supplied SGA6 XIII 4.6 at proper-scheme scope; numerical triviality, usual tau, and the Euler test for EVERY coherent sheaf are equivalent for line bundles. The one-sheaf test and all-cycle extension are excluded.'),
 38:('prop:numerical-tau-obstruction','known Bloch example with proved product propagation',
     'Bloch 1984 Theorem 4.1 supplies the specified Fermat-quartic class over Qbar. Projective-factor left inverses and algebraically closed specialization give all n>=3, 2<=i<=n-1 in characteristic zero. The primary earlier arithmetic proof has only its recorded reading scope.'),
 39:('prop:ordinary-chow-rectangles','proved finite-field consequence using separately credited all-primary input',
     'Over Fbar_p algebraically trivial Chow classes are torsion, so usual tau equals Chow torsion. For CH0, Roitman prime-to-p and Milne 1982 characteristic-primary input give the all-primary Albanese conclusion. No general numerical-equality theorem for all cycles is asserted.'),
 40:('known:clemens-quintic;eq:algebraic-homological-griffiths','known very-general result and proved kernel exact sequence',
     'Clemens 1983 Theorem 0.2 and printed equation 0.1 give infinite rational Griffiths rank for a very general complex quintic. The algebraic quotient, Griffiths kernel and rational cohomological image are distinguished; neither specified coefficients nor a Qbar example follows from this citation.'),
}
methods={
 5:'Both inherited tau-invariance methods are retained: torsion image in the quotient and the separate algebraically-trivial/positive-multiple argument. Curve/Jacobian realization and isogeny quasiinverse supply one positive multiplier, not canonical division.',
 11:'Both methods are retained: uniform specialization of the entire witnessed torsion relation along a regular flag, and the distinct characteristic-zero Abel–Jacobi route via Bloch Proposition3.7. The lattice/Q_l/Z_l/next-degree torsion distinction is explicit.',
 14:'General abelian-family detection was checked after source comparison; the separately saved fixed-elliptic proof does not supply blind provenance for the general theorem.',
 19:'Specified geometric-generic model, smooth-base Lawson survival, generic-point spread with arbitrary auxiliary coefficients, and separate effective elliptic contraction/finite-target conclusion.',
 22:'Two torsion-lifting arguments are retained: curve choice preserving a finite étale cover and the component argument for the finite flat cover with norm/transfer. Both include p-power n.',
 26:'Two integral surface-section arguments are retained: high-power vanishing with SGA2 Picard comparison, and the relative Poincare-bundle comparison. They preserve the actual Albanese isomorphism, including p-primary kernel.',
 29:'Both printed fixed-target converse methods and the separate generic-value spread argument are retained; source comparison exposure and the root generic-point contribution remain distinct.',
 32:'Two distinct existence methods are retained: the short lift of a nonzero finite Walker-comparison kernel point through the surjective regular Walker map, and the specified72-coefficient/parity/Schoen/Suzuki construction with exact order two. The individual all-intermediate-codimension propagation has its own integral projective-factor left inverse.',
 35:'Finite-type relative-cycle strata are padded to the connected-family setting before the finite-kernel deduction. This conditional method does not restore the cancelled bounded-K converse.',
 9:'The Benoist–Wittenberg known geometric/torsor proof and the alternate ACMV construction are retained with their different field scopes.',
}
later_ids={f'CH02-A{i:02}' for i in list(range(41,58))}
family_decisions=[]
for fid,r in fam.items():
    n=int(fid[-2:]); targets=r['target_labels'];status=r['mathematical_status'];scope=r['remaining_scope_and_gate']
    if n in overrides:targets,status,scope=overrides[n]
    target=actual_labels(split(targets))
    if n==32 and 'cor:ordinary-defect-all-intermediate' in labels:
        target=unique(target+['cor:ordinary-defect-all-intermediate'])
        scope+=' The separate all-intermediate individual defect propagation is explicitly printed for d>=4 and3<=i<=d-1, with exact order two and the integral projective-factor left inverse.'
    if fid in later_ids: decision='later';target=[]
    elif n in (58,59):decision='documentary'
    elif n in (6,35):decision='proved_partial_with_gap'
    elif n in (8,9,10,13,37,40):decision='known_or_known_with_formal_bridge'
    elif n==1:decision='definition'
    else:decision='proved_at_stated_scope'
    d={**r,'current_target_labels':';'.join(target),'current_target_locators':';'.join(labels[x] for x in target),
       'admission_decision':decision,'current_scope_judgment':scope,'current_mathematical_basis':status,
       'distinct_methods_and_exposure':methods.get(n,'Use the exact original method and exposure scopes in the linked derivation, comparison and referee records; this reconciliation adds no new proof independence.'),
       'existing_current_event_ids':';'.join(event_ids(target)),
       'current_event_records':';'.join(event_records(event_ids(target))),
       'approval_state':'PROPOSED; root mathematical admission not yet authorized'}
    family_decisions.append(d);fam[fid]=d
dump('CH02_ADMISSION_FAMILY_DECISIONS.tsv',family_decisions)

leaves=table(TOME/'records/CH02_LEAF_CLAUSE_ADMISSION_PLAN.tsv')
leaf_links=table(TOME/'records/CH02_LEAF_INDEX_CLAUSE_PLAN.tsv')
leaf_rollup=table(TOME/'records/CH02_LEAF_INDEX_ADMISSION_PLAN.tsv')
gate_records={
 '035':['records/derivations/ch02_geometric_inverse_gate_derivation.md','records/derivations/ch02_geometric_inverse_numeric_diagnostic.md','records/derivations/ch02_geometric_inverse_gate_comparison.md','records/CH02_INVERSE_SUBSECTION_EXPOSED_REFEREE.json'],
 '042':['records/CH02_LEAF_FRAGMENT_UPDATE.md'],
 '066':['records/derivations/ch02_bounded_pencil_source_comparison.md','records/CH02_CLEMENS_BOUNDED_TAIL_EXPOSED_REFEREE.json','records/CH02_TAIL_SCOPE_CLOSURE.json'],
 '069':['records/derivations/ch02_bounded_pencil_source_comparison.md','records/CH02_TAIL_SCOPE_CLOSURE.json','records/SOURCE001_DOCUMENTARY_INTEGRATION_RECEIPT.json'],
 '083':['records/CH02_GROUND_BOUNDED_RECTANGLE_REFEREE.md','records/CH02_TAIL_SCOPE_CLOSURE.json'],
 '084':['records/derivations/ch02_rectangle_converse_before_new_audit.md','records/derivations/ch02_rectangle_motivic_route_and_char0_reduction.md','records/CH02_GROUND_BOUNDED_RECTANGLE_REFEREE.md'],
}
negative_leaves={'020','022','037','038','044','063','081'}
known_leaves={'074','080'}
leaf_decisions=[];ld={}
for r in leaves:
    num=r['clause_id'][-3:];state=r['proposal_state']; ls=actual_labels(split(r['current_anchor_labels']))
    if state=='L': disposition='later_pending'; ls=[]
    elif state=='D':disposition='documentary_only'
    elif state=='R':disposition='proved_partial_with_explicit_gap'
    elif num in negative_leaves:disposition='source_question_answered_or_claim_corrected_negatively'
    elif num in known_leaves:disposition='known_input_and_precisely_limited_consequence'
    else:disposition='proved_or_defined_at_exact_clause_scope'
    if num=='042':
        if 'known:generating-curve-hone' in labels:
            disposition='known_input_and_precisely_limited_consequence';state='P'
            ls=unique(ls+['known:generating-curve-hone'])
            r=dict(r)
            r['observed_current_scope']='A pointed smooth projective connected curve generating an abelian variety gives a surjective Jacobian map and injective integral H1: Z_l étale for l invertible, and integral Betti over C. Root has inserted and checked the exact known consequence, with the original known-source exposure disclosed.'
            r['remaining_clause_or_limit']='No finite-coefficient injection or point-surjectivity C(k) to A(k) is asserted. Multiplication by l on an elliptic curve is the negative control. The final exposed referee accepted the exact integral scope; layout remains a separate gate.'
            r['proposal_state']='P'
            gate_records['042']=['records/derivations/ch02_generating_curve_h1_derivation.md','records/CH02_H1_PRIMARY_RECEIPT.json','records/CH02_H1_INTEGRATION.json','records/CH02_H1_EXPOSED_REFEREE.json']
        else: disposition='pending_single_generating_curve_H1_clause';state='R'
    ids=event_ids(ls)
    d={**r,'admission_decision':disposition,'admission_labels':';'.join(ls),
       'existing_current_event_ids':';'.join(ids),'saved_proof_referee_records':';'.join(event_records(ids)),
       'gap_attempt_records':';'.join(gate_records.get(num,[])),
       'specific_mathematical_judgment':r['observed_current_scope']+' Scope limit: '+r['remaining_clause_or_limit'],
       'admission_state':'PROPOSED; no master mutation; no proof pass inferred from the old '+state+' placement code'}
    leaf_decisions.append(d);ld[r['clause_id']]=d
dump('CH02_ADMISSION_LEAF_DECISIONS.tsv',leaf_decisions)

source=table(TOME/'records/CH02_SOURCE_MAP.tsv');sm={r['map_id']:r for r in source}
occ=table(TOME/'records/CH02_OCCURRENCE_JOINS.tsv')
idea_records=[json.loads(s) for s in (TOME/'records/SOURCE_RECORDS/ideas.jsonl').read_text().splitlines()]
idea_ids={r['source_id'] for r in occ if r['record_role']=='draft_idea_record'}
ideas=[r for r in idea_records if r['source_idea_id'] in idea_ids]
assert len(ideas)==20
idea_by_id=defaultdict(list)
for r in ideas:idea_by_id[r['source_idea_id']].append(r)

# Each contribution records a particular source witness, never an identity inferred
# from a related-reference list. Existing row contents are never overwritten here.
contrib=defaultdict(list); new_rows=[]; new_ids=set(); occurrence_destinations=[]
def add_new(row):
    assert row['row_id'] not in master and row['row_id'] not in new_ids,row['row_id']
    new_ids.add(row['row_id']);new_rows.append(row)
def short_id(prefix,s): return prefix+hashlib.sha256(s.encode()).hexdigest()[:16]
def inherited_events_for(r):
    a=[];unmatched=[]
    for q in json.loads(sm[r['map_id']]['inherited_check_events_json'] or '[]'):
        sig=tuple(str(q.get(k,'')) for k in ('statement_id','date','who','type','outcome'))
        found=event_sig.get(sig,[])
        a.extend(found)
        if not found:unmatched.append(q)
    return unique(a),unmatched
def overall_decision(parts):
    ds=[r['decision'] for r in parts]
    if all(d in ('later','later_pending') for d in ds):return 'later_pending'
    if any('pending_single' in d for d in ds):return 'partial_pending_H1_clause'
    if any(d in ('later','later_pending','mixed_current_and_later') for d in ds):return 'partial_current_and_later'
    if any('gap' in d for d in ds):return 'partial_with_explicit_gap'
    if all(d=='documentary_only' or d=='documentary' for d in ds):return 'documentary_only'
    if any(d=='source_question_answered_or_claim_corrected_negatively' for d in ds):return 'corrected_or_negative_at_exact_source_scope'
    return 'available_statement_scope_placed'
def part(pid,decision,ls,scope,evidence='',witness='',home='Chapter 2'):
    return {'part_id':pid,'decision':decision,'labels':actual_labels(ls),'scope':scope,
            'evidence':evidence,'witness_limit':witness,'home':home,
            'current_event_ids':event_ids(actual_labels(ls))}

occ_decisions=[]
# Narrow per-occurrence anchors keep a whole family proof from being assigned to
# a smaller source statement merely because it shares a family identifier.
specific_targets={
 'CH02-R-01':'prop:albanese-correspondence-ideal','CH02-R-02':'prop:albanese-rectangle',
 'CH02-R-03':'prop:ordinary-chow-rectangles;prop:finite-family-numerical-consequences',
 'CH02-R-04':'prop:ordinary-chow-rectangles','CH02-R-05':'prop:albanese-parameter-multiplier',
 'CH02-R-06':'lem:divisible-domain-multiplier;prop:algebraic-multiple-family-category',
 'CH02-R-07':'ex:integral-point-division','CH02-R-08':'prop:pointgroup-algebraic-multiple;ex:ordinary-frobenius-duality;prop:supersingular-pointgroup-duality',
 'CH02-R-09':'prop:integral-family-transpose','CH02-R-10':'known:regular-representative-dimension',
 'CH02-R-11':'known:regular-representative-dimension','CH02-R-12':'ex:zero-fibres-nonzero-family',
 'CH02-R-13':'known:regular-family-torsor','CH02-R-14':'known:regular-family-torsor','CH02-R-15':'known:two-quadrics-rationality',
 'CH02-R-16':'eq:bloch-torsion-class;lem:bloch-kills-albanese-ideal',
 'CH02-R-17':'lem:bloch-kills-albanese-ideal','CH02-R-18':'thm:integral-albanese-cylinder',
 'CH02-R-19':'ex:rationalized-albanese-cylinder','CH02-R-20':'eq:morphic-walker-ordinary',
 'CH02-R-21':'prop:morphic-albanese-detection','CH02-R-22':'prop:effective-lawson-survival',
 'CH02-R-23':'thm:albanese-sixfold-family','CH02-R-24':'prop:integral-family-transpose',
 'CH02-R-25':'ex:albanese-numerical-factor','CH02-R-26':'prop:bounded-k-classes',
 'CH02-R-27':'eq:integral-leading-chern;cor:leading-k-surface',
 'CH02-R-28':'prop:bounded-cycle-consequences;sec:cycle-equivalence-unresolved',
 'CH02-R-29':'prop:rational-base-pencil','CH02-R-30':'known:numerical-divisor-criterion',
 'CH02-R-31':'prop:numerical-tau-obstruction','CH02-R-32':'prop:numerical-tau-obstruction',
 'CH02-R-33':'prop:ordinary-chow-rectangles','CH02-R-34':'known:clemens-quintic',
 'CH02-D01':'eq:albanese-quotient-definition','CH02-D02':'eq:albanese-family-evaluation',
 'CH02-D03':'eq:albanese-quotient-definition','CH02-D04':'prop:albanese-correspondence-ideal',
 'CH02-D05':'prop:albanese-correspondence-ideal;ex:albanese-numerical-factor',
 'CH02-D06':'prop:albanese-rectangle','CH02-D07':'prop:albanese-parameter-multiplier',
 'CH02-D08':'prop:algebraic-multiple-family-category;prop:pointgroup-algebraic-multiple',
 'CH02-D09':'prop:pointgroup-algebraic-multiple','CH02-D10':'prop:integral-family-transpose',
 'CH02-D11':'known:regular-representative-dimension','CH02-D12':'known:regular-representative-dimension',
 'CH02-D13':'known:regular-representative-dimension','CH02-D14':'known:regular-family-torsor',
 'CH02-D15':'known:two-quadrics-rationality','CH02-D16':'thm:integral-albanese-cylinder',
 'CH02-D18':'eq:bloch-torsion-class','CH02-D19':'eq:morphic-walker-ordinary',
 'CH02-D20':'prop:morphic-albanese-detection','CH02-D21':'prop:morphic-albanese-detection',
 'CH02-D22':'thm:fixed-target-family-converse;thm:albanese-fourfold-even-degree',
 'CH02-D23':'thm:effective-albanese-sixfold','CH02-D24':'thm:effective-albanese-sixfold;lem:generic-albanese-family-test',
 'CH02-D25':'prop:bounded-k-classes','CH02-D27':'eq:integral-leading-chern',
 'CH02-D28':'prop:bounded-cycle-consequences;prop:finite-family-numerical-consequences',
 'CH02-D30':'eq:albanese-quotient-definition;known:numerical-divisor-criterion',
 'CH02-D31':'eq:algebraic-homological-griffiths',
}
known_source_maps={'CH02-R-03','CH02-R-10','CH02-R-11','CH02-R-13','CH02-R-14','CH02-R-15','CH02-R-16','CH02-R-20','CH02-R-27','CH02-R-30','CH02-R-34','CH02-SA-C-1a'}
for r in occ:
    fids=split(r['atomic_family_ids']); fs=[fam[f] for f in fids]
    decision=('later' if fs and all(f['admission_decision']=='later' for f in fs)
              else 'mixed_current_and_later' if any(f['admission_decision']=='later' for f in fs)
              else 'proved_partial_with_gap' if any('gap' in f['admission_decision'] for f in fs)
              else 'documentary' if all(f['admission_decision']=='documentary' for f in fs)
              else 'available_statement_scope_placed')
    ls=unique(l for f in fs for l in split(f['current_target_labels']))
    if r['map_id'] in specific_targets:ls=actual_labels(split(specific_targets[r['map_id']]))
    if r['map_id'] in known_source_maps:decision='known_primary'
    if r['map_id'] in {'CH02-R-06','CH02-R-07','CH02-R-08','CH02-D08','CH02-D09','CH02-I-03'}:
        # The inverse question belongs to another clause in the same broad family.
        decision='available_statement_scope_placed'
    scopes=' | '.join(f['atomic_family_id']+': '+f['current_scope_judgment'] for f in fs)
    # These occurrences are narrower than their family union; preserve their own gates.
    if r['map_id']=='CH02-D17':
        decision=ld['CH02-LEAF-042']['admission_decision'];ls=split(ld['CH02-LEAF-042']['admission_labels']);scopes=ld['CH02-LEAF-042']['specific_mathematical_judgment']
    if r['map_id']=='CH02-D26':
        decision='proved_partial_with_gap';ls=['sec:cycle-equivalence-unresolved'];scopes=ld['CH02-LEAF-069']['specific_mathematical_judgment']
    if r['map_id']=='CH02-D35':
        decision='later';ls=[];scopes='The withdrawn Kunneth-projector equivalence remains a Chapter4 documentary/conditional obligation; no converse is admitted.'
    if r['map_id']=='CH02-D38':
        decision='documentary';ls=[];scopes='Reused printed backs are accounted for in the leaf audit and group-scheme/affine appendices; no additional cycle theorem is asserted.'
    if r['map_id']=='CH02-D29':
        decision='available_statement_scope_placed';ls=['prop:rational-base-pencil','sec:cycle-equivalence-unresolved'];scopes=ld['CH02-LEAF-077']['specific_mathematical_judgment']+' '+ld['CH02-LEAF-079']['specific_mathematical_judgment']
    if r['map_id']=='CH02-R-35':
        decision='mixed_current_and_later';ls=['known:clemens-quintic']
        scopes='The explicit infinite-Griffiths-rank subclause is the credited Clemens theorem in Chapter2. The complete A/A-prime/A-double-prime maps, affine localization and group decompositions remain pending at Chapter4; this current premise is not their proof.'
    if r['map_id']=='CH02-SA-E-3h':
        if 'cor:ordinary-defect-all-intermediate' in labels:
            ls=unique(ls+['cor:ordinary-defect-all-intermediate'])
            scopes+=' The separate all-intermediate propagation now has its own corollary: X4 times P^(d-4), z h^(i-3), 3<=i<=d-1; the complementary power d-i-1 gives a left inverse, so exact order two and ordinary-AJ zero survive. This is an individual class, not a nonzero torsion-valued whole family.'
        else:
            decision='proved_partial_with_gap'
            scopes+=' Additional exact source subclause still pending printed placement: every d>=4 and 3<=i<=d-1 admits the individual ordinary-AJ/non-N obstruction. Endpoint stabilization in the fourfold theorem alone is not the full range. Root has approved preparing the separate product-propagation corollary; no missing proof body is reconstructed here.'
    if r['map_id'] in {'CH02-SA-E-3c','CH02-SA-E-3k'}:
        scopes+=' The source wording about the unqualified integral Lead E4 is read as the comparison of individual equivalence relations. The finite individual Walker-kernel example does not by itself refute or establish a whole-family zero-cylinder converse; the corrected fixed-target theorem makes that distinction.'
    dest=split(r['direct_inventory_rows'])
    for rr in json.loads(r['exact_alias_rows_json']).values():dest+=rr
    if r['record_role']=='draft_idea_record':dest += [q['row_id'] for q in idea_by_id[r['source_id']]]
    dest=unique(dest)
    inherited,unmatched=inherited_events_for(r)
    if not dest:
        rid=short_id('CH02-SRC-',r['map_id']+'|'+r['source_id']);dest=[rid]
        statement=r['scope_text']
        packet_ids=split(r['statement_packet_ids'])
        statement+='\nSource witness: '+r['readable_locator']+'\nHypotheses: '+sm[r['map_id']]['hypotheses_and_scope']
        add_new({'row_id':rid,'source':'chapter2_source_occurrence','source_id':r['source_id'],
          'kind':r['record_role'],'statement':statement,'place':'PENDING proposal review',
          'printed_label':'not printed','status':'pending root review of the Chapter2 admission proposal',
          'checks':json.dumps({'exact_inherited_source_status':sm[r['map_id']]['inherited_status'],
            'exact_inherited_source_events':json.loads(sm[r['map_id']]['inherited_check_events_json'] or '[]'),
            'certain_existing_inherited_event_ids':inherited,
            'unjoined_exact_source_events_retained':unmatched},ensure_ascii=False),
          'credited_to':'Exact source attribution retained in '+r['readable_locator']+'; no priority determination is made by this occurrence row.',
          'reason':'Additional nonindexed source occurrence. It is not counted as a distinct theorem or deduplicated against merely related statements. '+r['scope_completeness']})
    exact_scope='Exact source occurrence '+r['source_id']+' at '+r['readable_locator']+': '+r['scope_text']+'\nSource-specific disposition: '+scopes
    p=part(r['map_id'],decision,ls,exact_scope,r['evidence'],r['scope_completeness']+'; '+r['source_body_availability'],r['mathematical_homes'])
    for rid in dest:
        assert rid in master or rid in new_ids,rid
        contrib[rid].append(p)
    d={**r,'admission_decision':decision,'admission_labels':';'.join(actual_labels(ls)),
       'statement_specific_judgment':scopes,'destination_inventory_rows':';'.join(dest),
       'existing_current_event_ids':';'.join(p['current_event_ids']),
       'exact_existing_inherited_event_ids':';'.join(inherited),
       'unjoined_inherited_records_json':json.dumps(unmatched,ensure_ascii=False),
       'admission_state':'PROPOSED; exact related-row lists are not identity joins'}
    occ_decisions.append(d)
dump('CH02_ADMISSION_CANONICAL_DECISIONS.tsv',occ_decisions)

for r in leaf_rollup:
    for cid in split(r['clause_ids']):
        d=ld[cid]
        leaf_row_decision=d['admission_decision']
        if r['row_id'] in {'IDX-03523','IDX-02345'}:
            leaf_row_decision='source_question_answered_or_claim_corrected_negatively'
        p=part(cid,leaf_row_decision,split(d['admission_labels']),
          d['specific_mathematical_judgment']+(' Exact-row override: '+r['exact_row_scope_override'] if r['exact_row_scope_override'] else ''),
          d['saved_proof_referee_records']+';'+d['gap_attempt_records'],
          r['witness_grade']+(' Exact-ID editorial locator: '+r['alternate_lead_locator'] if r['alternate_lead_locator'] else ''),
          d['mathematical_home'])
        contrib[r['row_id']].append(p)

# Known-input atoms remain distinct even when they share one displayed theorem.
known=table(TOME/'records/CH02_CURRENT_KNOWN_RESULT_CROSSWALK.tsv')
if 'known:generating-curve-hone' in labels:
    h=json.loads((TOME/'records/CH02_H1_PRIMARY_RECEIPT.json').read_text())
    known.append({'known_atom_id':'CH02-KNOWN:generating-curve-integral-h1','kind':'known consequence',
      'statement_and_hypotheses':'A pointed morphism from a smooth projective connected generating curve C to an abelian variety A over algebraically closed k induces an injective map H1_et(A,Z_l) to H1_et(C,Z_l) for l different from char(k); integral Betti injection also holds over C.',
      'current_anchor_labels':'known:generating-curve-hone','current_label_lines':labels['known:generating-curve-hone'],
      'citation_keys':'MilneAV','exact_primary_locator':'; '.join(h['exact_locators']),
      'primary_receipt_ids':'records/CH02_H1_PRIMARY_RECEIPT.json;records/CH02_H1_INTEGRATION.json;records/CH02_H1_EXPOSED_REFEREE.json',
      'primary_urls':h['url'],'source_sha256':h['sha256'],
      'actual_opening_scope':'Root opened physical PDF pages '+','.join(map(str,h['opened_physical_pages']))+' at '+h['opened_at_utc']+'. '+h['incidental_exposure'],
      'credit':h['source']+'; classical consequence of Jacobian realization and complete reducibility',
      'qualification':'q s=[m] and torsion-free H1 prove injection; the Abel map identifies first cohomology. No finite-coefficient injection or surjectivity of C(k) onto A(k). The short saved consequence discloses known-source exposure; no novelty claim.',
      'existing_inventory_row':'','proposed_action':'add distinct known-consequence row after root review',
      'primary_match_status':'known consequence assembled from exact opened primary statements',
      'mathematical_admission':'not applied; existing root check retained; exposed referee accepted at exact integral scope',
      'chapter_snapshot_sha256':sha(TOME/'chapters/02_generating_curve_hone.tex')})
if 'cor:ordinary-defect-all-intermediate' in labels:
    h=json.loads((TOME/'records/CH02_ORDINARY_DEFECT_PRODUCT_COMPARISON.json').read_text())
    q=h['known_source']
    known.append({'known_atom_id':'CH02-KNOWN:os-nontrivial-walker-comparison-kernel','kind':'known theorem',
      'statement_and_hypotheses':'Ottem–Suzuki provide a smooth projective complex fourfold whose Walker comparison isogeny has nonzero kernel; the Walker map is surjective and regular. A nonzero kernel point therefore lifts to an ordinary-Abel–Jacobi-trivial algebraic cycle that is not in N.',
      'current_anchor_labels':'thm:albanese-fourfold-even-degree;cor:ordinary-defect-all-intermediate',
      'current_label_lines':labels['thm:albanese-fourfold-even-degree']+';'+labels['cor:ordinary-defect-all-intermediate'],
      'citation_keys':'BCE-OttemSuzuki2020','exact_primary_locator':q['locator'],
      'primary_receipt_ids':'records/CH02_ORDINARY_DEFECT_PRODUCT_COMPARISON.json',
      'primary_urls':q['url'],'source_sha256':q['sha256'],
      'actual_opening_scope':'Root freshly opened author pages9–11. '+q['use'],
      'credit':q['citation'],
      'qualification':'The short finite-kernel lift proves existence; it does not prescribe coefficients or exact order two. Those belong to the separate specified construction. No full degeneration proof is newly certified.',
      'existing_inventory_row':'','proposed_action':'add distinct exact known-input row after root review',
      'primary_match_status':'matched opened primary at recorded scope',
      'mathematical_admission':'not applied; root known-input and current consequence event retained',
      'chapter_snapshot_sha256':sha(TOME/'chapters/02_cycle_equivalence.tex')})
known_decisions=[]
for r in known:
    rid=r['existing_inventory_row'] or short_id('LIT-CH02-',r['known_atom_id'])
    ls=actual_labels(split(r['current_anchor_labels']))
    assert ls,(r['known_atom_id'],r['current_anchor_labels'])
    formal=r['primary_match_status']!='matched opened primary at recorded scope'
    verdict=('formal bridge from explicitly opened inputs; not a separately opened primary theorem' if formal
             else 'known result precisely credited; primary statement matched at the exact recorded reading scope')
    proofscope=r['actual_opening_scope']+' Qualification: '+r['qualification']
    if rid not in master:
        add_new({'row_id':rid,'source':'literature' if not formal else 'current_formal_bridge',
          'source_id':r['known_atom_id'],'kind':r['kind'],'statement':r['statement_and_hypotheses'],
          'place':'Chapter 2: cycle equivalence','printed_label':';'.join(ls),'status':verdict,
          'checks':json.dumps({'primary_receipt_ids':split(r['primary_receipt_ids']),
            'exact_primary_locator':r['exact_primary_locator'],'primary_urls':r['primary_urls'],
            'source_sha256':r['source_sha256'],'actual_opening_scope':r['actual_opening_scope'],
            'current_run_events':event_ids(ls),'additional_proof_check':'none created by this source reconciliation'},ensure_ascii=False),
          'credited_to':r['credit']+'; '+r['exact_primary_locator'],
          'reason':r['known_atom_id']+': '+proofscope+' Source citations: '+r['citation_keys']})
    contrib[rid].append(part(r['known_atom_id'],'known_formal_bridge' if formal else 'known_primary',ls,
      r['statement_and_hypotheses']+' '+proofscope,r['primary_receipt_ids'],'No full-primary-proof audit beyond the explicit opening scope.', 'Chapter 2; retain any earlier chapter occurrence'))
    known_decisions.append({**r,'destination_inventory_row':rid,'admission_decision':verdict,
      'existing_current_event_ids':';'.join(event_ids(ls)),
      'admission_state':'PROPOSED; literature matching is separate from current mathematical reproof'})
dump('CH02_ADMISSION_KNOWN_DECISIONS.tsv',known_decisions)

# Current printed statements are independently addressable provenance records.
# This is an occurrence census, not a novelty count. Classical theorem environments
# are covered by the separate known-input atoms above.
current_statements=[]
for path in chapters:
    text=path.read_text()
    for m in re.finditer(r'\\begin\{(theorem|proposition|lemma|corollary|example)\}',text):
        end=text.find('\\end{'+m[1]+'}',m.end())
        assert end>=0
        block=text[m.start():end+len('\\end{'+m[1]+'}')]
        labs=re.findall(r'\\label\{([^}]+)\}',block)
        if not labs or labs[0].startswith('known:'):continue
        label=labs[0]
        current_statements.append((label,m[1],block,f'{path.relative_to(TOME)}:{text[:m.start()].count(chr(10))+1}'))
# Named unnumbered examples/equations are individually preserved as current assertions.
paragraph_labels=['ex:integral-point-division','ex:rationalized-albanese-cylinder',
 'ex:albanese-numerical-factor','ex:ordinary-frobenius-duality',
 'eq:algebraic-homological-griffiths','eq:abelian-parameter-square-subgroup']
for label in paragraph_labels:
    found=[]
    for p in chapters:
        text=p.read_text();i=text.find('\\label{'+label+'}')
        if i<0:continue
        start=text.rfind('\n\n',0,i)+2;end=text.find('\n\n',i)
        if end<0:end=len(text)
        # Preserve a contextual paragraph as a locator-bound excerpt, not a newly
        # reconstructed source theorem with extra implicit hypotheses.
        found.append((label,'named current assertion',text[start:end],labels[label]))
    assert len(found)==1,label
    current_statements+=found
current_decisions=[]
for label,kind,statement,locator in current_statements:
    ids=event_ids([label]);assert ids,('missing actual event',label)
    rid=short_id('CUR-CH02-',label)
    exact_sources=[r['map_id'] for r in occ_decisions if label in split(r['admission_labels'])]
    add_new({'row_id':rid,'source':'current_statement','source_id':label,'kind':kind,
      'statement':statement+'\nCurrent statement locator: '+locator,
      'place':'Chapter 2: cycle equivalence','printed_label':label,
      'status':'current printed statement at the scope of the exact saved proof/referee events; no priority claim',
      'checks':json.dumps({'current_run_events':ids,'event_record_paths':event_records(ids),
        'provenance':'The events retain their original authors, dates, methods and exposure; this inventory row is not another proof event.'},ensure_ascii=False),
      'credited_to':'Current reconstruction and corrections credited to the named authors/workers in the exact proof records; imported known theorems have separate literature rows.',
      'reason':'Current statement occurrence retained separately from its source witnesses. '+
        'Exact saved event outcomes: '+' | '.join(event_by_id[e]['outcome'] for e in ids)})
    contrib[rid].append(part('CURRENT:'+label,'proved_current_statement',[label],
      ' | '.join(event_by_id[e]['outcome'] for e in ids),';'.join(event_records(ids)),
      'Current statement only; source identity and missing original-body limitations remain in the separate occurrence rows.'))
    current_decisions.append({'row_id':rid,'label':label,'kind':kind,'statement':statement,
      'locator':locator,'existing_event_ids':';'.join(ids),'source_occurrence_links':';'.join(exact_sources),
      'novelty_status':'not adjudicated; this is a current-statement occurrence, not a count of new mathematics'})
dump('CH02_ADMISSION_CURRENT_STATEMENTS.tsv',current_decisions)

allrows={**master,**{r['row_id']:r for r in new_rows}}
amendments=[];row_decisions=[];event_joins=[]
known_by_id={r['known_atom_id']:r for r in known}
primary_credit_parts={
 'CH02-R-03':['mumford-zero-cycle-unboundedness'],
 'CH02-R-10':['miniversal-cycle'],'CH02-R-11':['regular-representative-dimension'],
 'CH02-R-13':['regular-family-torsor'],'CH02-R-14':['torsor-component-descent'],
 'CH02-R-15':['two-quadrics-line-rationality'],'CH02-R-16':['bloch-torsion-map','bloch-specialization','roitman-prime-to-characteristic'],
 'CH02-R-20':['walker-isogeny'],'CH02-R-27':['integral-leading-chern'],
 'CH02-R-30':['numerical-divisor-equivalences'],'CH02-R-34':['clemens-quintic-aj-rank'],
 'CH02-SA-C-1a':['clemens-quintic-aj-rank'],
 'CH02-LEAF-080':['numerical-divisor-equivalences'],
}
def specific_credit(row,parts,editorial):
    atoms=[]
    for p in parts:
        if p['part_id'] in known_by_id:atoms.append(known_by_id[p['part_id']])
        for suffix in primary_credit_parts.get(p['part_id'],[]):atoms.append(known_by_id['CH02-KNOWN:'+suffix])
    if row['row_id']=='IDX-00517':atoms.append(known_by_id['CH02-KNOWN:roitman-characteristic-primary'])
    if row['row_id']=='IDX-03358':atoms.append(known_by_id['CH02-KNOWN:roitman-prime-to-characteristic'])
    exact=unique(a['credit']+'; '+a['exact_primary_locator'] for a in atoms)
    previous=row['credited_to']
    if exact:
        return ' | '.join(exact)+'. Source occurrence and current deductions are distinguished in the per-clause records; original attribution retained in prior-credit metadata.'
    if row['source'] in ('literature','current_formal_bridge','current_statement'):return previous
    if editorial:
        return 'Inherited exact-ID editorial witness concerning Grothendieck manuscript material; the original item body is absent. Current proofs/corrections are credited to the named contributors in the exact current events; imported known theorems have individual literature rows. No priority claim.'
    if any(p['part_id'].startswith('CH02-LEAF-') for p in parts):
        return 'Grothendieck manuscript source at the exact cote/leaf locators in the clause census; current reconstructions, corrections or explicit gaps are separately credited in the saved events. Imported known results retain their individual literature rows; no priority adjudication.'
    return previous+' Current source-specific proof and exposure credits: '+', '.join(unique(e for p in parts for e in p['current_event_ids']))+'. No distinct-result or novelty claim is inferred from this occurrence row.'
def old_checks(r):
    # Preserve the exact old string, including all nested historical metadata.
    return r['checks']
for rid,parts in sorted(contrib.items()):
    row=allrows[rid];decision=overall_decision(parts)
    ls=unique(l for p in parts for l in p['labels'])
    # Existing Ch1 literature occurrences remain intact; all source records retain
    # exact statement/source/kind columns, previous reason, and checks.
    oldlabels=split(row['printed_label']) if row['printed_label']!='not printed' else []
    alllabels=unique(oldlabels+ls)
    residual=[p for p in parts if 'gap' in p['decision'] or 'pending_single' in p['decision']]
    later=[p for p in parts if p['decision'] in ('later','later_pending','mixed_current_and_later')]
    editorial=any('editorial' in p['witness_limit'] for p in parts)
    original_missing=any('original' in p['witness_limit'] and ('absent' in p['witness_limit'] or 'unavailable' in p['witness_limit']) for p in parts)
    if decision=='later_pending':status='pending at exact later mathematical home; no Chapter2 admission'
    elif decision=='documentary_only':status='documentary disposition recorded; no theorem or proof pass asserted'
    elif decision=='partial_pending_H1_clause':status='partial Chapter2 placement; generating-curve H1 clause pending root insertion and review'
    elif decision=='partial_current_and_later' or later:status='available Chapter2 clauses placed at exact proved/known scope; distinct later clauses remain pending'
    elif residual:status='specified Chapter2 clauses proved or credited; general assertions retained as explicit unresolved gaps'
    elif any(p['decision'] in ('known_primary','known_input_and_precisely_limited_consequence') for p in parts):status='known result or exact known consequence precisely cited; primary input scope matched; no additional full proof audit inferred'
    elif any(p['decision']=='known_formal_bridge' for p in parts):status='standard formal bridge from explicitly opened inputs; not a separate primary theorem audit'
    elif decision=='corrected_or_negative_at_exact_source_scope':status='source assertion/question corrected or resolved negatively at exact stated scope; no stronger claim admitted'
    else:status='available source statement clauses placed and checked at exact recorded scope; inherited checks retained'
    if editorial:status+='; exact-ID editorial witness only, original item body absent'
    elif original_missing:status+='; original full source body unavailable, surviving witness scope only'
    status, mathematical_status_parts=row_math_status(row,parts,known_by_id,
        {r['map_id']:r for r in occ_decisions},ld,primary_credit_parts)
    status_categories=unique(s.split(':',1)[0].split(';',1)[0].split(' ',1)[0].strip(',') for s in mathematical_status_parts)
    if any('pending current review' in s.lower() for s in mathematical_status_parts) and 'pending' not in status_categories:status_categories.append('pending')
    ids=unique(e for p in parts for e in p['current_event_ids'])
    reason='\n[Chapter2 proposed admission '+NOW+']\n'+'\n'.join(
      p['part_id']+': '+p['scope']+' Witness limit: '+(p['witness_limit'] or 'no additional limit in this record')+
      ' Decision: '+p['decision']+'. Evidence: '+p['evidence'] for p in parts)
    homes=unique(p['home'] for p in parts)
    place='; '.join(homes)
    if rid in master and row['source']=='literature' and row['place'] not in place:place=row['place']+'; '+place
    values={'place':place,'printed_label':';'.join(alllabels) or 'not printed','status':status,
      'checks':json.dumps({'retained_previous_checks':old_checks(row),'current_run_events':ids,
        'retained_previous_credit':row['credited_to'],
        'proposal_record':'records/CH02_ADMISSION_ROW_DECISIONS.tsv#'+rid,
        'no_new_proof_event':'Only the cited existing events support mathematical claims; reconciliation and placement are not reproof.'},ensure_ascii=False),
      'reason':row['reason']+reason,'credited_to':specific_credit(row,parts,editorial)}
    if rid not in master:
        row.update(values)
    else:
        amendments.append({'row_id':rid,'set':values,
          'operation':'PROPOSED Chapter2 source-specific admission; do not apply before root approval',
          'preserved_statement_sha256':hashlib.sha256(row['statement'].encode()).hexdigest(),
          'before_row_sha256':hashlib.sha256(json.dumps(row,ensure_ascii=False,sort_keys=True).encode()).hexdigest(),
          'part_ids':[p['part_id'] for p in parts],
          'original_check_events_untouched':True})
    row_decisions.append({'row_id':rid,'existing_or_new':'existing' if rid in master else 'new',
      'source_id':row['source_id'],'kind':row['kind'],'decision':decision,
      'proposed_status':status,'proposed_place':place,'proposed_printed_label':values['printed_label'],
      'mathematical_status_parts_json':json.dumps(mathematical_status_parts,ensure_ascii=False),
      'mathematical_status_categories':';'.join(status_categories),
      'part_ids':';'.join(p['part_id'] for p in parts),'exact_part_decisions_json':json.dumps(parts,ensure_ascii=False),
      'existing_current_event_ids':';'.join(ids),'editorial_only_witness':'yes' if editorial else 'no',
      'residual_part_ids':';'.join(p['part_id'] for p in residual),
      'later_part_ids':';'.join(p['part_id'] for p in later),
      'root_admission':'not applied; requires root review'})
    for eid in ids:
        event_joins.append({'row_id':rid,**event_by_id[eid],
         'join_scope':'Linked only for the exact part/label scopes in CH02_ADMISSION_ROW_DECISIONS; not blanket proof of this row.'})

dump('CH02_ADMISSION_NEW_ROWS.tsv',new_rows,fields=list(master_rows[0]))
jsonline(REC/'CH02_ADMISSION_AMENDMENTS_PROPOSED.jsonl',amendments)
dump('CH02_ADMISSION_ROW_DECISIONS.tsv',row_decisions)
dump('CH02_ADMISSION_EXISTING_EVENT_JOINS.tsv',event_joins)

# Duplicate IDEA occurrences receive separate, source-specific receipts.
idea_decisions=[]
for r in ideas:
    rr=next(x for x in row_decisions if x['row_id']==r['row_id'])
    idea_decisions.append({'row_id':r['row_id'],'idea_id':r['source_idea_id'],
      'source_file':r['source_file'],'source_row':r['source_row'],
      'exact_record_duplicate_of':r['exact_record_duplicate_of'],
      'exact_source_record_json':json.dumps(r['source_record'],ensure_ascii=False),
      'decision':rr['decision'],'target_labels':rr['proposed_printed_label'],
      'source_specific_reason':'This occurrence at '+r['source_file']+':'+str(r['source_row'])+
        ' retains its own row. '+('Its exact-content duplicate is '+r['exact_record_duplicate_of']+'. ' if r['exact_record_duplicate_of'] else 'It is the first retained exact-content occurrence. ')+
        ' | '.join(p['scope'] for p in contrib[r['row_id']]),
      'later_overlay_status':'SOURCE001 aggregate retains this same Chapter2 IDEA; new version is an additional witness, not another mathematical result.'})
dump('CH02_ADMISSION_IDEA_DECISIONS.tsv',idea_decisions)

missing=[{'cote':'14/'+s,'French':'absent from supplied paired collection','English':'absent from supplied paired collection',
 'decision':'missing source witness; no theorem or original body reconstructed','effect':'Retain the source gap. Nearby indexed or editorial leads do not recover this leaf.'}
 for s in ['018','023','119','125','130']]
dump('CH02_ADMISSION_MISSING_LEAVES.tsv',missing)
dump('CH02_ADMISSION_EDITORIAL_ONLY_WITNESSES.tsv',[r for r in leaf_rollup if 'editorial' in r['witness_grade']])
residuals=[{k:r[k] for k in ['clause_id','statement_summary','admission_decision','admission_labels','specific_mathematical_judgment','gap_attempt_records','existing_current_event_ids']}
           for r in leaf_decisions if r['proposal_state']=='R']
dump('CH02_ADMISSION_REMAINING_GATES.tsv',residuals)
canonical_residuals=[{'map_id':r['map_id'],'source_id':r['source_id'],
 'admission_decision':r['admission_decision'],'destination_inventory_rows':r['destination_inventory_rows'],
 'statement_specific_judgment':r['statement_specific_judgment'],
 'witness_limit':r['scope_completeness']+'; '+r['source_body_availability']}
 for r in occ_decisions if 'gap' in r['admission_decision'] or 'pending_single' in r['admission_decision']]
dump('CH02_ADMISSION_CANONICAL_RESIDUALS.tsv',canonical_residuals)

# The 135 finding headings were censused previously. These eight full blocks
# were additionally read for this admission pass; none asserts another Ch2 result.
finding_reasons={
 'FIND-49a67d2554b5dcee':'Ordinary coefficient base change of divided powers; differential graded algebra chapter, not the cycle-equivalence argument.',
 'FIND-fac63b3e97d267d4':'Free linear-disk obstruction for divided-power tails; unrelated to integral K0 lifting of cycle families.',
 'FIND-28204c0d85f5cd71':'Previously authored DG lifting-correction manuscript; not a definition of the manuscript K-equivalence on leaves121–123.',
 'FIND-089fc94103c3c2db':'Finite bar/normalized-complex certificate limits; no new cycle-equivalence statement.',
 'FIND-66014d607200b055':'Global documentary research-status disclaimer, not an additional mathematical theorem.',
 'FIND-0aaad26b8c9c3bdd':'Jacobians/matroid integral-Hodge version dependency, retained for the later Jacobian subject; not imported into Chapter2.',
 'FIND-c945a9b314c234c1':'Explicit CM, residual-plane, Artin, weight, Lefschetz/incidence and posting corrections; no additional Chapter2 assertion.',
 'FIND-274a9f8c6f12fc16':'Archival-access status, including cote15 limits; no missing Chapter2 theorem reconstruction.',
}
finding_rows=table(TOME/'records/INVENTORY_NEW_FINDINGS_CANDIDATES.tsv')
finding_decisions=[]
for r in finding_rows:
    if r['candidate_id'] in finding_reasons:
        finding_decisions.append({'candidate_id':r['candidate_id'],'source_file':r['source_file'],
          'lines':r['first_line']+'–'+r['last_line'],'heading':r['heading'],
          'source_block_sha256':r['source_block_sha256'],'decision':finding_reasons[r['candidate_id']],
          'reading_scope':'Complete retained source block read in this pass; all135 headings were previously censused. No claim of rereading all135 full blocks.'})
assert len(finding_decisions)==8
dump('CH02_ADMISSION_FINDINGS_SCOPE.tsv',finding_decisions)

assert len(occ_decisions)==154 and len(leaf_decisions)==90 and len(leaf_rollup)==148
assert len(known_decisions)==132+int('known:generating-curve-hone' in labels)+int('cor:ordinary-defect-all-intermediate' in labels) and len(idea_decisions)==20 and len(missing)==5
assert sum('editorial' in r['witness_grade'] for r in leaf_rollup)==38
assert all(e in event_by_id for r in row_decisions for e in split(r['existing_current_event_ids']))
assert len(new_ids)==len(new_rows)
assert len({r['row_id'] for r in amendments})==len(amendments)
assert not (new_ids & set(master))
# No master or chapter changed as a side effect of this program.
assert all(sha(TOME/p)==h for p,h in input_hashes.items())
assert all(sha(TOME/p)==h for p,h in chapter_hashes.items())
counts={'master_rows_before':len(master_rows),'event_rows_before':len(events),
 'inherited_events_before':sum(r['event_id'].startswith('INHERITED-') for r in events),
 'current_events_before':sum(not r['event_id'].startswith('INHERITED-') for r in events),
 'canonical_occurrences':len(occ_decisions),'atomic_families':len(family_decisions),
 'leaf_clauses':90,'leaf_index_links':len(leaf_links),'leaf_distinct_eids':148,
 'idea_occurrences':20,'idea_literal_ids':len(idea_ids),'known_input_atoms':len(known),
 'known_primary_matched':sum(r['primary_match_status']=='matched opened primary at recorded scope' for r in known),
 'known_formal_bridges':sum(r['primary_match_status']!='matched opened primary at recorded scope' for r in known),'known_existing_rows_reused':sum(bool(r['existing_inventory_row']) for r in known),
 'new_source_occurrence_rows':sum(r['source']=='chapter2_source_occurrence' for r in new_rows),
 'new_known_or_bridge_rows':sum(r['source'] in ('literature','current_formal_bridge') for r in new_rows),
 'new_current_statement_rows':len(current_decisions),'new_rows_total':len(new_rows),
 'existing_row_amendments':len(amendments),'row_decisions_total':len(row_decisions),
 'existing_event_scope_links':len(event_joins),'distinct_existing_current_events_used':len({r['event_id'] for r in event_joins}),
 'new_mathematical_events_proposed':0,'new_event_rows_proposed':0,
 'missing_leaf_pairs':5,'editorial_only_leaf_witnesses':38,
 'residual_leaf_groups':len(residuals),'canonical_residual_occurrences':len(canonical_residuals),
 'family_decisions':dict(Counter(r['admission_decision'] for r in family_decisions)),
 'row_decisions':dict(Counter(r['decision'] for r in row_decisions))}
counts['mathematical_status_categories']=dict(Counter(r['mathematical_status_categories'] for r in row_decisions))
receipt={'generated_utc':NOW,'actor':ACTOR,'operation':'READ-ONLY MASTER ADMISSION PROPOSAL',
 'root_approval':'not yet given for these mathematical admissions',
 'master_mutations':0,'chapter_mutations':0,'check_event_mutations':0,
 'counts':counts,'input_sha256':input_hashes,'chapter_sha256':chapter_hashes,
 'master_input_bytes':{p:(TOME/p).stat().st_size for p in ['INVENTORY.tsv','CHECK_EVENTS.tsv','records/INVENTORY_AMENDMENTS.jsonl']},
 'supersedes':'records/HISTORY_CH02_ADMISSION_20261205T164148Z; same substantive scope decisions, revised explicit mathematical statuses under prompt condition6',
 'statement_of_limits':'P45 and label presence were not proof tests. Existing exact events are joined only at their explicit scope. All inherited/current events remain unchanged; no new model, reasoning level, proof check or source recovery is invented.',
 'outputs_sha256':{str(p.relative_to(OUT)):sha(p) for p in sorted(REC.iterdir()) if p.is_file()}}
report=f'''# Chapter 2: concrete master-admission proposal

Prepared {NOW}. **No master, chapter, or CHECK_EVENTS mutation was performed.** Root review and the final two-edition layout gate remain necessary. The generating program performs source-specific joins after the explicit mathematical judgments; it does not turn a printed label or an old placement code into a proof pass.

## Proposed inventory changes

{len(amendments)} existing rows have exact amendments. {len(new_rows)} rows are proposed for addition: {counts['new_source_occurrence_rows']} nonindexed source occurrences, {counts['new_known_or_bridge_rows']} known-input/formal-bridge rows, and {len(current_decisions)} current printed-statement occurrences. These are provenance units, **not counts of distinct or newly discovered theorems**. The unchanged {len(master_rows)}-row baseline and all {len(events)} event rows are hash-pinned. No new proof or documentary event is fabricated: the proposal cites {counts['distinct_existing_current_events_used']} existing current Chapter2 events at their recorded scopes.

The proposal retains all 154 canonical/source occurrences and all 90 leaf clauses, including the 202 exact leaf–index links to 148 EIDs. It retains all 20 Chapter2 IDEA occurrences (10 distinct literal IDs, each in the aggregate and the unit collection), with distinct occurrence-specific reasons. Both supplied draft collections were checked; the older collection has no IDEAS.tsv, and the incoming SOURCE001 aggregate preserves the same ten Chapter2 records. It retains {len(known)} known-input atoms: {counts['known_primary_matched']} matches to opened primary statements and {counts['known_formal_bridges']} explicitly derived formal bridges/consequences, with five pre-existing Chapter1 rows reused. The generating-curve H1 consequence and the separately opened Ottem–Suzuki finite-kernel existence input are additional to the earlier132-atom packet. Exact editions, locators, hashes where available, reading limits and credits remain in the atom table.

## Mathematical dispositions and methods

The admitted-scope proposals distinguish the integral Albanese ideal from ordinary Chow, actual integral family maps from arbitrary quotient maps, full morphic targets from finite intermediate Jacobians, and known literature inputs from current derivations. In particular, general P-to-P representative-independent transposition is refuted, while the actual abelian-source/Picard-valued direction is retained. The SOURCE001 curve-parameter local/rational lifting statements do not close the global integral bounded-K question.

The separate multiplier/tau arguments, uniform specialization and characteristic-zero Abel–Jacobi cylinder arguments, two all-n torsion arguments, two integral surface-section arguments, and two fixed-target converse arguments are explicitly retained in the family decision table. The effective 401.5 elliptic-cylinder assertion has its own corollary and existing event; it is not replaced by a proof equation. Canonical435.9 includes all three catalogue clauses, while the stronger arbitrary-X rectangle converse is still a gap. The two-quadrics theorem is credited at the Benoist–Wittenberg arbitrary-field scope; the alternate ACMV route keeps its distinct field restrictions.

## Remaining Chapter2 gates

1. **Leaf042 status:** {'The exact known consequence is now inserted as known:generating-curve-hone and has its root event and opened primary receipt. It states integral l-adic injection for invertible l and integral Betti injection over C. Finite coefficients and curve-point surjectivity are excluded. The final exposed review has accepted this exact scope; layout remains separate.' if 'known:generating-curve-hone' in labels else 'The single generating-curve H1 injection remains pending insertion and check; Jacobian surjection and curve projectors do not silently discharge it.'}
2. **Leaf035:** the general inverse of a bijective algebraic higher-P group homomorphism remains unresolved. Abelian, polynomial-endomorphism and explicit nilpotence/numerical-split cases are proved. The saved investigation and controls do not provide a geometric bijection counterexample.
3. **Leaves066/069:** the missing general integral K-equivalence definition and bounded lifting arrow remain unresolved. The surviving positive implications and the surface factorial endpoint are separate proved statements. SOURCE001 supplies no replacement for the missing definition or proof.
4. **Leaf083:** identifying an entire algebraically trivial Chow group with its universal regular representative still requires control of its kernel. Finite-family conditional consequences and existence of a regular quotient do not supply that identification.
5. **Leaf084:** the arbitrary-X rectangle-to-Albanese converse remains unresolved over Qbar and the specified further positive-characteristic cases. The printed D=A*A identity, char0 positive-transcendence obstruction and finite-field all-primary conclusion are separate results. Saved attempts are linked individually.

The latter four are proposed for explicit final-part gap placement, with their recorded attempts; they are not proved or refuted wholesale. The unfinished cusp/node sheet132 has no complete additional theorem to reconstruct and is documentary rather than an invented assertion. {'The final exact source pass also found E.3h’s all-intermediate-codimension individual torsion propagation; it is now separately printed as cor:ordinary-defect-all-intermediate, preserving the explicit left inverse and the distinction from whole-family nonvanishing.' if 'cor:ordinary-defect-all-intermediate' in labels else 'The final exact source pass additionally found E.3h’s all-intermediate-codimension individual torsion propagation; it remains marked as an unprinted subclause until the separately requested corollary and check are inserted.'}

## Source and later-home limits

Five paired leaves (14/018,023,119,125,130) remain unavailable. Thirty-eight exact-ID leaf witnesses are editorial leads with the original item bodies absent. The proposal preserves this grade in every affected row. A surviving 4000-character index witness is not described as the recovered full original proof.

The canonical transfer table keeps 43 occurrence–family links, 31 distinct map IDs and 17 families at Chapters4/5. Its units differ from the leaf supplement (31 leaf–EID links, 13 clauses, 23 EIDs). Raw Poincare/zero-section signs, typed support arrows, the refined diagonal bridge and the letter A/A′/A″/primitive computations remain pending at their approved later homes. Other unrelated reused backs retain their specific appendix destinations. No later row is promoted by Chapter2 label overlap.

## Review files

`CH02_ADMISSION_AMENDMENTS_PROPOSED.jsonl` and `CH02_ADMISSION_NEW_ROWS.tsv` are the concrete mutation proposal. `CH02_ADMISSION_ROW_DECISIONS.tsv` preserves each clause judgment, exact scope and witness grade. The canonical, leaf, IDEA, known-input and current-statement tables are complete occurrence crosswalks. `CH02_ADMISSION_EXISTING_EVENT_JOINS.tsv` copies every cited event verbatim, including dates, actors, outcomes and provenance; it adds only a scope note. The immutable input/output hashes and counts are in `CH02_MASTER_ADMISSION_PROPOSAL_RECEIPT.json`.
'''
(REC/'CH02_MASTER_ADMISSION_PROPOSAL.md').write_text(report)
receipt['generator_sha256']=sha(Path(__file__))
receipt['safe_apply_program_sha256']=sha(TOME/'code/apply_ch02_master_admission.py')
receipt['outputs_sha256']={str(p.relative_to(OUT)):sha(p) for p in sorted(REC.iterdir())
                           if p.is_file() and p.name!='CH02_MASTER_ADMISSION_PROPOSAL_RECEIPT.json'}
jdump('CH02_MASTER_ADMISSION_PROPOSAL_RECEIPT.json',receipt)
print(json.dumps(counts,ensure_ascii=False,indent=2))
