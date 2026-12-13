#!/usr/bin/env python3
"""Update the read 90-clause proposal for current Chapter2 fragments.

No master or chapter writes. The exact leaf evidence is retained; later homes
remain pending. This supersedes the earlier single-file placement snapshot.
"""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter,defaultdict
import csv,json,hashlib,re
R=Path(__file__).resolve().parents[1];D=R/'records'
read=lambda p:list(csv.DictReader(p.open(),delimiter='\t'))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
files=sorted((R/'chapters').glob('02*.tex'))
filehash={str(p.relative_to(R)):sha(p) for p in files}
snapshot=hashlib.sha256(json.dumps(filehash,sort_keys=True).encode()).hexdigest()
labels={}
for p in files:
 for i,l in enumerate(p.read_text().splitlines(),1):
  for lab in re.findall(r'\\label\{([^}]+)\}',l):labels[lab]=f'{p.relative_to(R)}:{i}'
names=['CH02_MANUSCRIPT_CLAUSE_CENSUS.tsv','CH02_LEAF_CLAUSE_ADMISSION_PLAN.tsv','CH02_LEAF_INDEX_CLAUSE_PLAN.tsv','CH02_LEAF_INDEX_ADMISSION_PLAN.tsv']
before={n:sha(D/n) for n in names}
history=D/'HISTORY_CH02_LEAF_PLAN_BEFORE_FRAGMENTS'
history.mkdir(exist_ok=True)
for n in names:
 if not (history/n).exists():(history/n).write_bytes((D/n).read_bytes())
clauses=read(D/names[1]);links=read(D/'CH02_MANUSCRIPT_INDEX_LINKS.tsv')
oldroll={r['eid']:r for r in read(D/names[3])}
raw=read(D/names[0]);by={int(x['clause_id'].split('-')[-1]):x for x in clauses}
states={'P':'printed at stated clause scope; mathematical admission pending root',
 'R':'restricted or partial clause printed; residual remains',
 'M':'not yet printed; retain pending','L':'separate later mathematical home; retain pending there',
 'D':'documentary disposition; no theorem admission'}
def update(n,state,anchor,observed,residual,home=None):
 x=by[n];x.update(proposal_state=state,proposal_status=states[state],current_anchor_labels=anchor,
   observed_current_scope=observed,remaining_clause_or_limit=residual)
 if home:x['mathematical_home']=home

update(2,'L','','The entire raw Poincare/zero-section construction is retained for Chapter4, alongside its distinction from primitive positivity.','Pending: Theta0 squared has degree -2, the trace is -2d, and both selected normal degrees must be constructed. Chapter1 primitive examples do not discharge this calculation.','Chapter4 raw intersection signs and primitive-pairing scope')
update(3,'L','','The exact typed arrow and support correction travel with the Chapter4 raw-intersection construction.','Retain A×Y→A×X, pushforward on Y=E×P supported on {0}×P, and c on Y versus its pullback. No fresh facsimile verdict.','Chapter4 raw intersection signs and typed source correction')
update(4,'L','','The refined diagonal bridge travels with the Chapter4 raw-intersection construction as a separate clause.','Pending proof of the actual refined diagonal pullback/proper pushforward identity; the scalar -2d alone is insufficient. The SA06-40 original body remains absent; its exact-ID editorial witness is preserved.','Chapter4 raw intersection signs and refined diagonal comparison')
update(14,'D','prop:albanese-correspondence-ideal','The paragraph after the ideal proof now explicitly preserves the unfinished simultaneous-moving route and states that the current proof composes refined Chow correspondences.','No claim that the manuscript completed simultaneous movement. The established functoriality and the unfinished source proof route are different documentary facts.')
update(20,'P','prop:ordinary-chow-rectangles','The specified complex elliptic rectangle has zero Albanese class and infinite order in Chow; Mumford also supplies the K3 obstruction.','This is a negative answer to the historical universal question, with the stronger specified independent-coordinate result separately retained as Library435.9.')
update(35,'R','prop:algebraic-multiple-inverses;prop:inverse-nilpotence-scope;sec:cycle-equivalence-unresolved','The exact arbitrary-P inverse question is printed. Abelian endpoints, polynomial endomorphisms, the nilpotent reverse criterion, Kimura-finite endomorphisms and stated dominant-morphism cases are proved at their individual scopes.','The general pair of higher P groups, including torsion, remains unresolved. The formal saturated categories and the nonsplit sixfold map are not geometric counterexamples to a bijective P-map inverse claim.')
update(40,'P','lem:torsion-free-quotient-test','The three equivalent vanishing tests for finitely generated Z_l modules are stated and proved, with the torsion-free-target strengthening and both lattice/finite-target controls.','The lattice quotient is still not its Q_l span; only the stated zero tests agree.')
update(42,'R','prop:albanese-parameter-multiplier;prop:algebraic-multiple-inverses;lem:curve-middle-projector','The text explicitly corrects point-surjectivity to Jacobian-surjectivity, explains the dimension obstruction, and prints the actual curve-projector reduction.','The source single generating-curve H1-injectivity clause is not separately stated in the current paragraph. It is not replaced by a claim C(k)→A(k) is onto; preserve the exact coefficient scope of the Jacobian realization when completing that subclause.')
update(43,'P','lem:curve-middle-projector','The integral pointed-curve outer/middle projectors, orthogonality, zero-cycle actions, and the exact middle-family subtraction are all printed and proved.','The unfinished source inference from zero middle cohomology to zero P-valued family is expressly excluded. Classical formula credit is Kimura2005 arXiv v2 §1 p1; the current integral calculation is separate.')
update(49,'P','eq:algebraic-homological-griffiths;known:clemens-quintic','The letter quotient C_alg, rational cycle-class image and Griffiths kernel are separately defined, with the exact sequence and a cited infinite-dimensional kernel.','For Q_l realizations the rational cycle-class image is not the whole Q_l span. Mixed indexed rows retain their separate Chapter4 Lefschetz clauses.')
update(50,'L','','The literal A map and its quintic failure are retained for the Chapter4 cycle-Lefschetz analysis; Chapter2 states only the quotient/kernel distinction and the known Clemens input.','Pending full map, nontrivial range and proof; this is rational algebraic equivalence, not the cohomological standard-conjecture formulation.','Chapter4 letter A and exact cycle-Lefschetz ranges')
update(52,'L','','The full weak-Lefschetz/Gysin source statement remains a Chapter4 classical-input obligation. Chapter2 uses separately cited special cases in its effective construction.','Retain all degrees, dual Gysin range, smooth ample inclusion and invertible-prime coefficient scope; special-case use does not admit the entire indexed theorem.','Chapter4 weak Lefschetz and dual Gysin; Chapter2 scoped reuse')
update(53,'L','','The literal A-prime hyperplane pushforward and its failure are retained with the Chapter4 letter computations.','Pending exact codimension shift one, range 2i>=n-1, algebraic-equivalence coefficients and descent qualifications.','Chapter4 letter A-prime and hyperplane Gysin')
update(56,'L','','The primitive form on cycles modulo algebraic equivalence, its radical, and the vacuous-kernel example are retained for Chapter4.','Neither Chapter1 primitive positivity nor the raw sign example admits the letter B claim. Keep the Griffiths radical and numerical-versus-algebraic quantifiers distinct.','Chapter4 letter B, primitive Griffiths radical and vacuous positivity')
update(61,'D','known:regular-representative-dimension','The opening regular-representative discussion now states both directions of the tentative historical programme and distinguishes P, the regular representative and the full morphic target.','No unrestricted implication from A/B or route back to positivity is asserted. Any precise conditional reconstruction belongs to Chapter4; this records the programme without proving it.')
update(62,'L','','The hyperplane-complement A-double-prime assertion and its general affine extension are retained for Chapter4 with localization and the full counterexample.','Pending full high-codimension quantifiers and localization proof. The paired source has no singular-variety formulation; no push-to-infinity theorem is invented.','Chapter4 letter A-double-prime and affine localization')
update(63,'P','prop:numerical-tau-obstruction;known:clemens-quintic','The Fermat-quartic Ceresa class is homologically trivial but has infinite order modulo algebraic equivalence; its product propagation refutes the universal smooth-variety assertion.','The explicit usual-tau convention is stated. A smooth projective counterexample suffices for the source universal quantifier; no absent singular formulation is recovered.')
update(66,'R','prop:bounded-cycle-consequences;eq:integral-leading-chern;cor:leading-k-surface;sec:cycle-equivalence-unresolved','All five historical conditions, the surviving arrow chain and the deleted five-way equivalence are now explicitly displayed. The fixed-translate and bounded-filtered-lift consequences are proved separately.','The bounded-cycle↔bounded-filtered-K-lift equivalence remains gated by the missing K-equivalence definition and a bounded lifting argument. Display of the source chain is not proof of every arrow.')
update(69,'R','cor:leading-k-surface;sec:cycle-equivalence-unresolved','The surface CH0≅F2K0 theorem is printed, and the unresolved section states the exact remaining general definition/lifting gate.','SOURCE001 does not close it: local whole-family and finite-Cartier statements use projective curve parameters and rational/local hypotheses; no global integral K-equivalence or bounded lifting theorem is recovered.')
update(71,'P','prop:albanese-rectangle;prop:ordinary-chow-rectangles','The quotient rectangle is proved separately from ordinary Chow; the complex nontorsion rectangle now exhibits their difference.','The source algebraic/rational decorations remain documentary limits; no ink adjudication is inferred from the mathematical example.')
update(72,'P','prop:ordinary-chow-rectangles','Conditions five and six prove exactly that an additive set section delta_B is inverse to Alb on an abelian variety, using its point-difference generators.','This is the abelian-variety statement. The conditional converse for every arbitrary X remains a separate unresolved quotient K_X/D^dimX(X).')
update(74,'P','known:regular-representative-dimension;prop:ordinary-chow-rectangles','The ordinary-rectangle proof cites the all-primary Albanese torsion theorem (Milne1982 Theorem0.1 plus the prime-to-p theorem), and the bounded-family section distinguishes a universal regular quotient from its entire source.','Bloch1979 Theorem4.2 remains prime-to-characteristic. The full torsion assertion uses the separate opened Milne source; no entire-CH0 injectivity follows outside the separately proved finite-field case.')
update(80,'P','known:numerical-divisor-criterion;prop:numerical-tau-obstruction','The exact proper-scheme line-bundle theorem equates a power algebraically trivial, all-coherent-sheaf Euler invariance and curve degree zero; the specified arithmetic higher-codimension obstruction and every middle-range product are printed.','The manuscript does not define tau; the text declares usual tau. The one-sheaf Euler test is explicitly refuted and no all-cycle theorem is credited to Matsusaka.')
update(81,'P','prop:finite-family-numerical-consequences;prop:ordinary-chow-rectangles','Finite stratification gives bounded positive/negative degrees for finitely many finite-type cycle families; Mumford on a complex K3 refutes the universal premise.','The finite-type cycle-family interpretation is explicit. This negative premise does not invalidate separately proved conditional consequences.')
update(82,'P','prop:finite-family-numerical-consequences','Under the actual finite-family hypothesis, the kernel modulo algebraic equivalence is finite, giving numerical=usual-tau; finite-rank integral numerical classes then give finite generation.','The conclusion is conditional. The Jannsen numerical-finiteness input is cited and the passage to an integral lattice is explained; no unconditional Chow finite generation is asserted.')
update(83,'R','prop:finite-family-numerical-consequences;prop:ordinary-chow-rectangles;eq:abelian-parameter-square-subgroup;sec:cycle-equivalence-unresolved','The finite-family numerical consequences and the six universal ordinary-rectangle equivalences are proved; the adequate square equals the subgroup generated by abelian-parameter Albanese kernels.','The stronger identification of an entire algebraically trivial Chow group with its universal regular representative under the manuscript conditions remains unresolved. The source algebraic-equivalence rectangle is not itself rational vanishing.')
update(84,'R','prop:ordinary-chow-rectangles;eq:abelian-parameter-square-subgroup;prop:rectangle-characteristic-zero-scope;sec:cycle-equivalence-unresolved','Universal ordinary rectangles are equivalent to the product decomposition and to abelian-variety Albanese bijectivity. The remaining arbitrary-X converse is explicitly K_X/D^dimX(X), with special domination cases and a characteristic-zero reduction.','The arbitrary-X converse remains unproved over Qbar and in the stated further positive-characteristic cases. Uncertain source decorations and the stronger representability suggestion are not promoted.')

# Retain exact source homes in the raw census as well as the current proposal.
for x in raw:
 n=int(x['clause_id'].split('-')[-1])
 if n in [2,3,4,50,52,53,56,62]:
  x['mathematical_home']=by[n]['mathematical_home']
  x['disposition']='separate later mathematical home; pending whole-book obligation, not Chapter2 admission'
for x in clauses:
 labs=[l for l in x['current_anchor_labels'].split(';') if l]
 assert all(l in labels for l in labs),(x['clause_id'],labs)
 x['current_chapter_lines']=';'.join(labels[l] for l in labs)
 x['chapter_sha256']=snapshot
 x['proposal_evidence']='Paired supplied leaf transcriptions, notes and exact index witnesses were read in the prior leaf audit; current named Chapter2 fragment statements and relevant proof/context were read in this update. No source facsimile or new independent mathematical check is claimed.'
 x['root_approval']='required before mathematical admission; later-home transfer already approved as a planning decision'
by_clause={x['clause_id']:x for x in clauses}
expanded=[]
for x in links:
 c=by_clause[x['clause_id']]
 expanded.append(dict(x,proposal_state=c['proposal_state'],proposal_status=c['proposal_status'],
  current_anchor_labels=c['current_anchor_labels'],current_chapter_lines=c['current_chapter_lines'],
  exact_clause_reason=c['statement_summary']+' — '+c['observed_current_scope'],
  remaining_clause_or_limit=c['remaining_clause_or_limit'],witness_limit=x['evidence_grade'],mathematical_admission='not applied'))

overrides={k:(x['proposal_state'],x['current_anchor_labels'],x['exact_row_scope_override'],x['remaining_clause_or_limit'])
 for k,x in oldroll.items() if x['exact_row_scope_override']}
overrides['E:DOSSIER_MOTIFS:C-SA06-250']=('P','prop:ordinary-chow-rectangles',
 'The exact all-torsion Albanese comparison is now stated in the known-input paragraph, with Milne1982 Theorem0.1 for the characteristic-primary part and the separate prime-to-p theorem.',
 'This does not extend Bloch1979 Theorem4.2 beyond its scope, and it does not assert injectivity on the full Chow group outside the finite-field consequence.')
overrides['E:DOSSIER_MOTIFS:SA06-246']=('P','known:regular-representative-dimension;prop:finite-family-numerical-consequences',
 'The exact row is a distinction: a universal regular quotient need not identify the entire CH_alg source. The current bounded-family discussion explicitly states that a kernel-control theorem is additional.',
 'No stronger full-Chow representability theorem is admitted; the fibrewise-zero cycle-family counterexample is a separate assertion.')
groups=defaultdict(list)
for x in expanded:groups[x['eid']].append(x)
roll=[]
for eid,rr in groups.items():
 old=dict(oldroll[eid]);stateset=sorted({x['proposal_state'] for x in rr})
 labs=';'.join(dict.fromkeys(l for x in rr for l in x['current_anchor_labels'].split(';') if l))
 state=stateset[0] if len(stateset)==1 else 'MIXED['+','.join(stateset)+']'
 reason=' | '.join(x['clause_id']+': '+x['exact_clause_reason'] for x in rr)
 residual=' | '.join(x['clause_id']+': '+x['remaining_clause_or_limit'] for x in rr)
 exact=''
 if eid in overrides:
  state,labs,exact,residual=overrides[eid];reason=exact+' | All linked clause details remain in CH02_LEAF_INDEX_CLAUSE_PLAN.tsv.'
 old.update(proposal_state=state,current_anchor_labels=labs,current_chapter_lines=';'.join(labels[l] for l in labs.split(';') if l),
   statement_specific_reason=reason,remaining_clause_or_limit=residual,exact_row_scope_override=exact,chapter_sha256=snapshot)
 roll.append(old)

# A distinct occurrence unit: never add these counts to canonical map_id counts.
families={2:'CH02-A57',3:'CH02-A57',4:'CH02-A57',50:'CH02-A41;CH02-A43',
 51:'Chapter4 conditional-reduction obligation',52:'Chapter4 known weak-Lefschetz input',
 53:'CH02-A41;CH02-A45;CH02-A46',54:'Chapter4 Kunneth implication and retraction',
 55:'Chapter4/15 characteristic-polynomial programme',56:'CH02-A48;CH02-A49',
 57:'Chapter4 conditional A/B consequences',61:'Chapter4 conditional parameter/positivity programme',
 62:'CH02-A41;CH02-A46'}
transfers=[]
for x in links:
 n=int(x['clause_id'].split('-')[-1])
 if n not in families:continue
 c=by[n]
 transfers.append({'leaf_clause_id':x['clause_id'],'eid':x['eid'],'inventory_row_id':x['row_id'],
  'leaf_locator':c['cotes_scans'],'exact_indexed_statement':x['index_statement'],
  'exact_id_editorial_lead':x['alternate_exact_id_lead'],'witness_limit':x['evidence_grade'],
  'mathematical_home':'Chapter4; Chapter15 additional realization scope for leaf055' if n==55 else 'Chapter4',
  'related_canonical_families':families[n],
  'join_limit':'Subject-specific shared mathematical destination, not an assertion that the leaf EID and the canonical family have identical full statements.',
  'retained_clause':c['statement_summary'],'remaining_scope':c['remaining_clause_or_limit'],
  'chapter2_portion':'Only the explicitly printed historical programme is retained in Chapter2; mathematical conditional reconstruction is pending.' if n==61 else 'No admission of this transferred clause in Chapter2.',
  'status':'pending whole-book obligation; preserve each leaf/index occurrence'})

def write(n,rows):
 with (D/n).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
for n,rows in zip(names,[raw,clauses,expanded,roll]):write(n,rows)
write('CH02_LEAF_LATER_CHAPTER_TRANSFERS.tsv',transfers)
canonical=read(D/'CH02_LATER_CHAPTER_TRANSFERS.tsv')
assert len(clauses)==90 and len(expanded)==202 and len(roll)==148
receipt={'created_utc':datetime.now(timezone.utc).isoformat(),'chapter_file_sha256':filehash,'chapter_snapshot_set_sha256':snapshot,
 'clause_rows':90,'index_clause_rows':202,'distinct_index_rows':148,
 'clause_state_counts':dict(Counter(x['proposal_state'] for x in clauses)),
 'index_state_counts':dict(Counter(x['proposal_state'] for x in roll)),
 'editorial_only_exact_id_witnesses':sum(bool(x['alternate_exact_id_editorial_lead']) for x in roll),
 'source_record_preservation':'All exact source statements and witness grades preserved; only mathematical-home planning corrected in raw census.',
 'canonical_transfer_counts_unchanged':{'links':len(canonical),'distinct_map_ids':len({x['map_id'] for x in canonical}),'families':len({x['atomic_family_id'] for x in canonical})},
 'leaf_transfer_supplement':{'links':len(transfers),'distinct_leaf_clauses':len({x['leaf_clause_id'] for x in transfers}),'distinct_eids':len({x['eid'] for x in transfers})},
 'unit_caution':'Canonical map_ids and raw-leaf/index links are different occurrence systems. Do not present their sum as a deduplicated theorem or inventory-row count.',
 'mathematical_admissions_applied':0,'new_check_events':0,'master_files_written':[],
 'prior_file_sha256':before,'outputs':{n:sha(D/n) for n in names+['CH02_LEAF_LATER_CHAPTER_TRANSFERS.tsv']}}
(D/'CH02_LEAF_ADMISSION_PLAN_RECEIPT.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
(D/'CH02_LEAF_FRAGMENT_UPDATE.md').write_text('''# Chapter2 leaf placements after the tail fragments

This proposal preserves all90 clauses,202 leaf/index links and148 indexed rows, including the38 exact-ID editorial witnesses whose original item bodies remain absent. A printed placement is a proposal for root review, not a new proof check or master admission.

## Corrected later homes

The raw zero-section/Poincare calculation, its typed inclusion/support correction, and its refined diagonal bridge (leaf002–004) belong to Chapter4. The letter A, A-prime, A-double-prime and primitive-pairing computations (leaf050/053/056/062) also belong there. Chapter2 retains the C_alg/Griffiths/image distinction, the known Clemens input, and the tentative parameter programme. It does not substitute these for the full later proofs. Exact source EIDs, editorial-witness limits and related canonical families are individually retained in CH02_LEAF_LATER_CHAPTER_TRANSFERS.tsv.

The canonical transfer table is unchanged at43 links,31 map_ids and17 families. The new leaf supplement uses a different occurrence unit; its counts in the receipt must not be added as though they counted distinct theorems.

## Newly represented clauses and remaining gates

The current fragments explicitly add the known proper-scheme numerical divisor criterion, the arithmetic Fermat-quartic obstruction and every middle-codimension propagation, six universal ordinary-rectangle equivalences, the specified complex nontorsion rectangle, the all-primary finite-field consequence, and the finite-family conditional implications with the Mumford negative control. The lattice zero-test and integral curve-projector removal are now explicit. The unfinished simultaneous-moving proof route and the tentative positivity/parameter programme remain documented as unfinished, even though related scoped current statements are proved.

Three mathematical gates remain explicit: arbitrary geometric P-to-P inverse closure, the arbitrary-X converse from universal rectangles (with K_X/D identified), and the undefined general integral K-equivalence/bounded-lifting arrow. The source's stronger full-Chow representability suggestion also remains a separate gate. SOURCE001's local rational curve-parameter comparisons do not close the global integral lifting question. The cusp/node leaf supplies no complete theorem to admit. The general single-curve H1-injectivity subclause is retained for an exact printed coefficient formulation rather than inferred from the Jacobian-surjectivity sentence alone.

Every proposal reason is statement-specific. Later obligations remain pending in the whole-book inventory; no chapter or master file was modified by this update.
''')
print(json.dumps({'counts':receipt['clause_state_counts'],'canonical_transfer_counts':receipt['canonical_transfer_counts_unchanged'],'leaf_transfer_counts':receipt['leaf_transfer_supplement'],'rollup_sha256':sha(D/names[3])},indent=2))
