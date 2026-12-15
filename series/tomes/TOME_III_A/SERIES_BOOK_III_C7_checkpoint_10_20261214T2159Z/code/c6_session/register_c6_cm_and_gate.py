from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,hashlib,collections
B=Path('/workspace/scratch/6b8fb456713c/SERIES_BOOK_III_C6');A=B/'TOME_III_A';now=datetime.now(timezone.utc).isoformat()
def load(n):
 with (A/n).open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def save(n,h,rs):
 with (A/n).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=h,delimiter='\t');w.writeheader();w.writerows(rs)
cmrel='chapters/01aj_cm_frame_quotient.tex';gaterel='chapters/01ak_actual_radical_cm_gate.tex'
gs=(A/gaterel).read_text().replace('accepted\n','proved\n').replace('accepted ','proved ');(A/gaterel).write_text(gs)
cmmap=json.loads(Path('cm_conversion/native_to_label.json').read_text()); cmnative={r['row_id']:r['label'] for r in cmmap};cmlabels=list(dict.fromkeys(cmnative.values()))
gatenative={'A-c6ae1dff3bbee18c0a5c':'prop:c6gate-actual-defect','A-e20b39a92771a0db9997':'prop:c6gate-actual-defect','A-719f0b7f16533776ff41':'prop:c6gate-character-identification','A-a0009fbf4294c3d6814c':'thm:c6gate-eighth-three'}
gatelabels=list(dict.fromkeys(gatenative.values()))+['lem:c6gate-quartic','cor:aq-cm-defect-zero-locus']
statements={};relbylabel={}
for rel,labels in [(cmrel,cmlabels),(gaterel,gatelabels)]:
 s=(A/rel).read_text()
 envs=list(re.finditer(r'\\begin\{(lemma|theorem|proposition|corollary)\}.*?\\end\{\1\}',s,re.S))
 for label in labels:
  found=[m for m in envs if r'\label{'+label+'}' in m.group()];assert len(found)==1,label
  statements[label]=(found[0].group(1),found[0].group());relbylabel[label]=rel
labels=cmlabels+gatelabels;ef,es=load('CHECK_EVENTS.tsv');created=[]
def event(cid,actor,typ,outcome,which,scope,record,date=now):
 assert not any(e['check_id']==cid for e in es)
 e=dict(statement_id='; '.join(which),date=date,who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / '+actor,type=typ,outcome=outcome,scope=scope,record=record,check_id=cid);es.append(e);created.append(e)
event('C6-A-CM-COMPLETE-SOURCE','cubic_independent','targeted proof check','PASS: complete source-aware CM construction',cmlabels,
 r'The full received CM derivation was read. The all-G explicit intertwiner, corrected homomorphisms, actual primary-unit images, finite-to-adelic passage, every local ratio map, diagonal cubic normalization, common field and paired image, signed integral path comparison, full-G normality and arithmetic quotient were rederived. The argument retains the inner frame cocycle and uses full relationIV. No extension to the whole gentle multiplier kernel is asserted.',
 'records/work_in_progress/C6_CM_frame_elimination.tex; '+cmrel)
event('C6-A-CM-COMPLETE-INDEPENDENT','proof_programs','independent re-proof','PASS: separate same-model statement-led CM theorem', [l for l in cmlabels if l!='lem:aq-cm-explicit-intertwiner'],
 r'Target statements, explicit curves and established canonical geometric interfaces were permitted, including earlier frame and eight-division work by this actor. No current source-aware CM note or received target proof was opened before the18:17UTC freeze. The separate method uses Ghate Weber ray fields, norm-one kernels, exact harmonic path inversion, the signed cubic arithmetic comparison, full inner-cocycle normality and D times the arithmetic subgroup. The accepted all-multiplier explicit entry8rho2 is not credited as independently derived here. One procedure covers the main CM theorem and stated dependent clauses.',
 'records/work_in_progress/C6_CM_frame_elimination_fresh.tex; '+cmrel,'2026-12-13T18:17:00+00:00')
event('C6-A-CM-COMPLETE-ROOT','root','targeted proof check','PASS: complete proofs and whole native scopes checked',cmlabels,
 r'Root read all1097 source-aware and774 separate-proof lines, checked all mathematical steps, and compared all11 complete received statements. Both methods are preserved in canonical, including144 original displays and all66 original labels. The paired image, common quartic character, diagonal kappa, exact arithmetic field kernel, all-G conjugation, and quotient induced by actual restriction were checked. Source typos (a doubled comma and missing backslash) are corrected only in canonical. Main domainG intersect M0 equalsM, and is not enlarged to the whole gentle domain.',
 cmrel+'; records/work_in_progress/C6_CM_frame_elimination.tex; records/work_in_progress/C6_CM_frame_elimination_fresh.tex')
event('C6-A-CM-PRIMARY-HYPOTHESES','inspect_attachments','targeted proof check','PASS: exact primary CM and path hypotheses', ['prop:aq-cm-cm-images','prop:aq-cm-signed-path-comparison','thm:aq-cm-frame-elimination'],
 r'Ghate class-field preliminaries pp5–6; Weber definitions and Lemmas7.2–7.3 pp13–14; Proposition8.1 and caveat pp15–16; Proposition8.4 with proof pp16–18; Theorem8.3 complete proof pp18–20 were read. Images pp14–16,18–20 were viewed. Full torsion is abelian overH; H=K for these two class-number-one models, and all maximal-order endomorphisms are defined there. TN2002 images pp202–203 were read: Figure1 endpoint1/2, equation2.1 and abelianization2.3. Reversing r gives exactly beta=(sigma xi)^-1 xi; matrix order and no harmonic twist overk checked. Bounded source-aware check, not another independent CM proof.',
 cmrel+'; LITERATURE.tsv')
event('C6-A-CM-COMPLETE-CONTROLS','root','computation or formal certificate','PASS: root rerun,14 exact controls',cmlabels,
 r'Root read the entire fresh program and executed it; the retained result has14 passed controls: Gaussian small torsion and three-division, harmonic fibre isomorphism, alpha recovery, local norm conditions, finite Gaussian residue group, free-word inner-cocycle conjugation and explicit rejection of omitting kappa. These are bounded algebraic controls; no global class-field, path or GT theorem is inferred from them.',
 'code/c6_CM_frame_controls.py; code/c6_CM_frame_controls.json')
event('C6-A-ACTUAL-GATE-SOURCE','cubic_independent','targeted proof check','PASS: complete actual-map and exceptional-coordinate derivation',[l for l in gatelabels if l!='cor:aq-cm-defect-zero-locus'],
 r'The original gate and exceptional-character proofs were exposed. The actual CM quotient is used with its identified joint kernel; both maps are literal restrictions to the proved common field. The global even difference, full crossed and conjugation laws, joint-image equivalences, known quartic compatibility, positive Gaussian ordinate, retained kappa and exact cubic eighth-root sign were proved. The raw beta clause is the previously proved normalization onD. Only the modulo-four coordinate at three is removed here.',
 'records/work_in_progress/C6_radical_cm_actual_gate.tex; '+gaterel)
event('C6-A-ACTUAL-GATE-INDEPENDENT','proof_programs','independent re-proof','PASS: separate same-model actual restriction-coordinate derivation',gatelabels,
 r'The main common-field statement alone, the established joint radical quotient, this actor own frozen CM proof, and earlier finite/eight-division inputs were permitted. An overbroad inventory query exposed mixed statement/metadata fragments but no target proof was opened or used. Before the18:26UTC freeze no current source-aware CM/gate proof was read. Direct field actions give the even-difference coordinate, infinite arithmetic fibre product, exact zero locus and positive Gaussian point, then d3mod4=2chi3 on allG before applying the known vanishing. The raw scalar formula is an earlier proved input, not a new independent reconstruction of that input.',
 'records/work_in_progress/C6_radical_CM_gate_fresh.tex; '+gaterel,'2026-12-13T18:26:00+00:00')
event('C6-A-ACTUAL-GATE-ROOT','root','targeted proof check','PASS: both complete proofs and exact native character checked',gatelabels,
 r'Root read both entire533-line derivations, compared all4 native source statements and checked the canonical conversion. The maps are actual arithmetic restrictions, not independent CM projections. Division by two is applied to an even difference outsideM. The full conjugation correction, infinite simultaneous fibre product, positive ordinate identity, scalar[-1] fixingv, actual lift independence and unique global extension were checked. The formal exceptional-character statement includes invariance, arithmetic vanishing, uniqueness and the raw beta formula. No full d=0 claim is made.',
 gaterel+'; records/work_in_progress/C6_radical_CM_gate_fresh.tex')
event('C6-A-ACTUAL-GATE-CONTROLS','root','computation or formal certificate','PASS: root rerun,12 controls including9,216 affine cases',gatelabels,
 r'Root read and executed the separate program. Exact quotient-ring identities verify the Gaussian point, its double and ordinate recovery. All9,216 finite affine crossed-law cases and all root-coordinate/scalar cases pass; missing-factor-two and missing-multiplier controls are rejected. The accepted eight-division scalar table is used as input, not replayed as a new proof. Finite affine examples are not asserted to be GT elements.',
 'code/c6_radical_CM_gate_controls.py; code/c6_radical_CM_gate_controls.json')
inf,inv=load('INVENTORY.tsv');byid={r['row_id']:r for r in inv};native={**cmnative,**gatenative};received=set(native)
for rid in native:assert not byid[rid]['status'],rid
for label in ['lem:c6gate-quartic','cor:aq-cm-defect-zero-locus']:
 sid='C6:TOME_III_A:'+label;rid='A-'+hashlib.sha256(sid.encode()).hexdigest()[:20];assert rid not in byid
 r={k:'' for k in inf};r.update(row_id=rid,source='ours',source_locator=relbylabel[label],source_id=sid,id_namespace='C6',kind=statements[label][0],origin='ours',source_statement=statements[label][1],source_classification_as_received=json.dumps({'supporting_result':True,'exact_whole_result_human_attribution':False}),inherited_check_count='0',checks=json.dumps({'this_run':[]}));inv.append(r);byid[rid]=r;native[rid]=label
scopes={
'lem:aq-cm-explicit-intertwiner':r'Exact normalized upper-triangular intertwiner on every g in fullGT, with entry8rho2, derived using full relationIV. No independent rederivation of that all-multiplier entry is credited to the second method.',
'lem:aq-cm-corrected-frames':r'Continuous corrected cubic and harmonic homomorphisms on the full multiplier kernel, with integral targets N3(4),N4(4).',
'lem:aq-cm-kernel-normality':r'The joint kernel inM is closed and normal in fullG; full conjugation retains the inner frame cocycle.',
'prop:aq-cm-cm-images':r'Actual full division fields, exact normalized arithmetic images and equality of corrected/uncorrected cubic kernels, with one diagonal sign across all coefficient primes.',
'lem:aq-cm-cm-entanglement':r'Exact intersection k(3^(1/4)) and the simultaneous paired arithmetic image, not just its individual projections.',
'prop:aq-cm-signed-path-comparison':r'Exact signed integral arithmetic comparisons in transported bases, preserving kappa and path inversion; descent from actual Galois groups requires no independent faithfulness assumption.',
'thm:aq-cm-frame-elimination':r'Whole fullGT paired-image theorem onM, normal kernel, arithmetic saturation, actual field-kernel identification, canonical quotient and relative-character consequence. The whole gentle multiplier domain is not claimed.',
'prop:c6gate-actual-defect':r'Actual global restriction maps, even-difference coordinates, crossed law, full conjugation correction and exact joint-image gate, including every primary coordinate of the exponent12 common group.',
'prop:c6gate-character-identification':r'Exact d3mod4=2chi3 on allG, invariant character onD, zero arithmetic restriction, unique ordinary extension and the raw beta scalar formula onD after quartic compatibility.',
'thm:c6gate-eighth-three':r'Both w=tau onD and vanishing of the actual modulo-four coordinate d3 on fullG, by the identified canonical character. No other coordinate is claimed zero.',
'lem:c6gate-quartic':r'Actual radical and CM quartic coordinates at three agree on allG; the exact paired CM image and arithmetic sign fix the normalization.',
'cor:aq-cm-defect-zero-locus':r'The actual crossed-discrepancy zero locus equals (D intersect C_CM)H and its quotient is the compositum Galois group. Closedness is proved; normality of that zero locus is not inferred.'}
for rid,label in native.items():
 r=byid[rid];r.update(statement=statements[label][1],printed_label=label,status='proved',place='Chapter1; '+relbylabel[label]+'; '+r'\pageref{'+label+'}; current313-page PDFs precede this integration.',credited_to='Human inputs and methods: Milne/Ghate finite CM reciprocity and class fields, NTY signed arithmetic action, Tsunogai–Nakamura harmonic path, Papikian Tate uniformization, Herfort–Ribes profinite free-product facts; GPT-6 Astra (OpenAI), ChatGPT Pro mode: cubic_independent source-aware reconstruction, proof_programs separate same-model derivation, inspect_attachments bounded source and conversion checks, root complete checking and control reruns, at distinct recorded scopes.',reason=scopes[label],statement_faithfulness='Complete received statement checked; original source_statement retained. Gentle-domain restrictions are explicit. Additional conclusions are separately printed.',formal_or_ai_check='Complete source-aware proof and separate same-model main derivation with shared inputs disclosed; exact controls corroborate bounded identities, not a formal proof certificate.',human_expert_review='No human expert review of the manuscript claimed.',processing_state='Integrated; PDF scope is recorded in records/current_build/BUILD_SCOPE.md.',publication_boundary=scopes[label])
 c=json.loads(r['checks']) if r['checks'] else {};own=c.setdefault('this_run',[]);have={e.get('check_id') for e in own};own.extend(e for e in created if label in e['statement_id'].split('; ') and e['check_id'] not in have);r['checks']=json.dumps(c,ensure_ascii=False,separators=(',',':'))
save('INVENTORY.tsv',inf,inv);save('CHECK_EVENTS.tsv',ef,es)
tf,tiers=load('HUMAN_ACCESS_TIERS.tsv');pf,prov=load('PROVENANCE.tsv')
for label in labels:
 assert not any(r['statement_id']==label for r in tiers)
 tiers.append(dict(statement_id=label,tier='d',scope='Complete assembled arithmetic/GT statement; bounded human inputs and methods read, but no inspected human proof of this entire formulation. No absence or priority claim.',evidence=relbylabel[label]+'; exact human locators in LITERATURE.tsv',recorded_at=now))
 prov.append(dict(statement=label,role='Human method and theorem credits; complete AI reconstruction with separate main procedure',names='Milne; Ghate; Nakamura; Tsunogai; Yasuda; Papikian; Herfort; Ribes',sources='MilneMF1997; MilneCFT2020; Ghate2000; NTY2010; TN2002; Papikian2004; Herfort–Ribes1985',locators='MilneMF12.12/12.13 p119 and12.27 p124; MilneCFT V.1.7 pp150–151 and3.5–3.6 p158; Ghate7.2 p14,8.1 p15,8.3 p16/proof18–20 and8.4 pp16–18; TN2002 Fig1 and2.1/2.3 pp202–203; NTY4.16 pp445–446 and5 p447; prior exact Tate/free-product locators printed',new_and_whose='Classical arithmetic, field, uniformization and profinite-group methods are attributed to their human sources. The full marked GT construction and actual field-coordinate comparison are AI derivations of the received statements. Both complete distinct methods are printed. No human expert review or priority claim.',read='Both complete current mathematical proofs and all received target statements checked by root. Exact new primary scopes are recorded in the source-check event and LITERATURE.tsv. Prior accepted geometric and scalar comparisons are disclosed as inputs, not newly credited independent checks.',checked_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / actors at their individual CHECK_EVENTS scopes',checked_at=now))
save('HUMAN_ACCESS_TIERS.tsv',tf,tiers);save('PROVENANCE.tsv',pf,prov)
lf,links=load('LIBRARY_LINKS.tsv')
numbyrid={r['row_id']:r['library_number'] for r in cmmap};numbyrid.update({'A-c6ae1dff3bbee18c0a5c':'101.73','A-e20b39a92771a0db9997':'152.219','A-719f0b7f16533776ff41':'152.253','A-a0009fbf4294c3d6814c':'101.122'})
for rid in received:
 assert not any(r['eid']==byid[rid]['source_id'] for r in links)
 links.append(dict(eid=byid[rid]['source_id'],library_number=numbyrid[rid],tome='TOME_III_A',label=native[rid],theorem_number='',page=''))
save('LIBRARY_LINKS.tsv',lf,links)
b=(A/'TOME_BODY.tex').read_text()
for rel in [cmrel,gaterel]:
 target='\\input{'+rel+'}';assert target not in b;b=b.replace('\\input{chapters/02_relation_IV_outer_reduction.tex}',target+'\n\\input{chapters/02_relation_IV_outer_reduction.tex}')
(A/'TOME_BODY.tex').write_text(b)
with (B/'PROGRESS_LEDGER.md').open('a') as f:f.write('\n## C6 actual CM quotient and exceptional field coordinate integrated — '+now+'\n\nEleven complete native CM occurrences and four complete actual-gate/exceptional-coordinate occurrences are decided and printed in01aj and01ak, with two supporting gate statements. Every distinct proof is retained in full. The CM theorem identifies the actual quotient of fullGT with the compositum Galois group; its domain isM, not the whole gentle multiplier kernel. The exact actual field comparison gives d3mod4=2chi3=0 on allG, retaining the positive root and diagonal kappa. Root read both pairs of complete proofs, compared all15 native statements, and reran14 and12 controls. One connected CM integration and one connected actual-coordinate integration; no procedure multiplication by bindings. The current313-page PDFs precede these sections.31 bounded source findings are now recorded; next build due18:52UTC.\n')
with (A/'NEW_FINDINGS.md').open('a') as f:f.write('\n## Actual paired CM quotient and eighth-root comparison — '+now+'\n\n'+scopes['thm:aq-cm-frame-elimination']+' '+scopes['prop:c6gate-character-identification']+' '+scopes['thm:c6gate-eighth-three']+' Both full methods are printed for each main construction.\n')
with (A/'chapters/00_new_findings.tex').open('a') as f:f.write(r'''

\paragraph{The actual paired CM quotient.}
Theorem~\ref{thm:aq-cm-frame-elimination} proves equality of the
full and arithmetic paired images on the multiplier kernel, identifies
the common quadratic character, and constructs the quotient of full GT
by its closed normal joint frame kernel as the actual Galois group of
\(K_3^{\mathrm{ab}}K_4^{\mathrm{ab}}/\mathbb Q\).
Both complete methods are printed, including the primary-unit/local-ratio
method and the separate Weber-field/norm-kernel method. The signed
integral comparisons retain their diagonal cubic correction.

\paragraph{The actual discrepancy at the eighth root of three.}
Proposition~\ref{prop:c6gate-actual-defect} defines both maps by
restriction to the common field, fixes the global even-difference
coordinates, and proves the full crossed law and exact joint-image
criterion. Proposition~\ref{prop:c6gate-character-identification}
identifies its modulo-four coordinate at three with \(2\chi_3\).
Theorem~\ref{thm:c6gate-eighth-three} therefore proves that this
actual coordinate is zero on full GT. Both the quartic-calibration
and direct-positive-ordinate derivations are printed in full.
Other coordinates of the discrepancy require their own comparisons.
''')
r=(B/'README.md').read_text().replace('10,533 inventory rows:152 proved,23 known and cited, and10,358','10,535 inventory rows:169 proved,23 known and cited, and10,343').replace('21 newly decided native occurrences in C6 and22 new supporting rows','36 newly decided native occurrences in C6 and24 new supporting rows').replace('the actual GT CM quotient remains under final checking.','the actual GT CM quotient and eighth-root coordinate comparison are integrated in01aj–01ak after this build.').replace('The common radical–CM quotient map and the universal relative abelian quotient remain separate.','The actual CM quotient and common-field restriction maps are now constructed, and their modulo-four coordinate at three agrees. The remaining coordinates and the universal relative abelian quotient remain separate.')
(B/'README.md').write_text(r)
print(json.dumps({'at':now,'inventory':len(inv),'counts':dict(collections.Counter(r['status'] for r in inv)),'checks':len(es),'tiers':len(tiers),'provenance':len(prov),'links':len(links)},indent=2))
