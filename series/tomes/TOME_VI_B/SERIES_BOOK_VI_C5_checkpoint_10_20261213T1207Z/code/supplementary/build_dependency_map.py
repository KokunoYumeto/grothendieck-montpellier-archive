from pathlib import Path
import csv,json,re,hashlib
base=Path('/workspace/scratch/09f3b1492ff9');src=base/'source_b';out=base/'work/supplementary'
entries={r['eid']:r for r in csv.DictReader((src/'index/ENTRIES_TOME.tsv').open(),delimiter='\t')}
units={r['id']:r for r in map(json.loads,(src/'index/LIBRARY_UNITS.jsonl').open())}
rows=[]
def entry_info(eid):
 r=entries[eid]; t=r['text']; j=None
 try:j=json.loads(t.strip().rstrip(','))
 except:pass
 if j is not None:
  stmt=j.get('statement',t)
  status=json.dumps({k:j[k] for k in ['kind','status_on_pages','present_status','check','check_reason'] if k in j},ensure_ascii=False)
 else:
  m=re.search(r'\\begin\{claim\}\{[^}]*\}\{([^}]*)\}\{([^}]*)\}',t)
  status=m.group(1) if m else 'No single status field in this entry; retain original environment/record.'
  stmt=units.get(eid,{}).get('statement',t)
 return r,stmt,status,j

def add(group,ids,loc,files,scope,decision,dependency):
 for eid in ids.split():
  r,stmt,status,j=entry_info(eid)
  rows.append({'eid':eid,'issue_family':group,'source_statement':stmt,'inherited_status':status,'entry_statement_at':r['statement_at'],'entry_proof_at':r['proof_at'],'primary_locator':loc,'primary_files_inspected':'; '.join(files),'comparison_scope':scope,'proposed_treatment':decision,'dependency_or_remaining_gate':dependency,'check_this_run':'Read the specified supplied French transcription and the selected inherited entry; source-scope comparison. No optical verification of original scans and no blanket proof certification.','complete_entry_checked':'no; only the indicated clause or dependency'})

p=lambda nums:[f'his_french/157-3/157-3_scan{n:03}.tex' for n in nums]
q=lambda nums:[f'his_french/157-4/157-4_scan{n:03}.tex' for n in nums]
add('XII_THEOREM_2', 'E:DER_LOCALIZERS:A8 E:POLES:B.8 E:POLES:G.2 E:SA32:B-item-200179 E:SA32:B-item-200185 E:SA32:B-item-200196 E:TOTAL_ASPHERICITY:A:audit-prop7counter',
 'Les Derivateurs XII, ms.75–80; cote157-3 scans126–131; Theoreme2 specifically ms.78/scan129.',p(range(126,132)),
 'The literal full cube assertion and its distinction from forward gluing.',
 'Retain the source statement as historical and record that it asserts the reverse clause; do not silently weaken its wording to forward gluing. The inherited double-cone refutation addresses this exact clause, subject to verifying its acyclic noncontractible input.',
 'The supplied integrated proof references A:audit-acyclic, absent as a LIBRARY_UNITS entry; POLES B.7 original certificate is not in recovered runs. The general double-cone construction separates forward and reverse clauses.')
add('AXIOM_SCOPE', 'E:POLES:A.2 E:POLES:A.3 E:POLES:A.10 E:SA32:B-item-200186 E:SA32:B-item-200191 E:SA32:B-item-200883 E:SA32:B-item-200889',
 'XII ms.75–78/scans126–129; XVI ms.16–18 (interleaved foliation), cote157-4 scans290,293,294.',p([126,127,128,129])+q([290,293,294]),
 'Exact biconditional and three cube clauses; later Loc(6) explicitly excludes clause(c).',
 'Use distinct notation for forward cube, reverse cube, third cube clause and single-square counterparts. Preserve XII Proposition6 W(7) implies W(7bis). Do not treat the number7/8 drafting variation as a mathematical repair.',
 'XVI scan293 explicitly defines Loc6 as6(a,b), excludingc. The finite-truncation counterexamples in some combined entries have not been independently checked in this pass.')
add('ONE_POINT_COMPLEMENT', 'E:POLES:G.4 E:TOTAL_ASPHERICITY:A:audit-prop7 E:SA32:B-item-200200 E:SA32:B-item-200222 E:SA32:B-item-200223 E:SA32:B-200059 E:SA32:B-item-200283 E:SA32:B-item-200295',
 'XII Proposition7 ms.84–85/scans135–136; Theorem4 Corollaries4–5 ms.149–151/scans200–202.',p([135,136,137,200,201,202]),
 'One-point complement converse: inclusion in W implies boundary slice W-aspherical.',
 'Keep the printed full W(7bis) hypothesis. A failure for W_infinity does not refute the theorem under its actual added hypothesis. The forward slice-to-membership direction is a separate Theorem-A implication.',
 'Refutation of unqualified specialization uses the same double-cone witness; proof of the conditional statement requires the actual strong-excision argument, not only the locator check.')
add('SMOOTHNESS_CONVERSE', 'E:POLES:G.8 E:SA32:B-200058 E:SA32:B-item-200280 E:SA32:B-200061 E:SA32:B-item-200304',
 'XII Theorem4 ms.146–147/scans197–198; Corollary6(b) ms.157/scan208.',p([197,198,199,200,202,208]),
 'Smooth integral comparison and detection of the central component.',
 'Separate forward smoothness from the converse. The source margins remove the strong hypothesis from the forward theorem and Corollaries1–3, while retaining it for converse detection and Corollaries4–5. Do not mark the entire theorem false.',
 'Inherited POLES G.8 promises an explicit counterexample; its original proof is not in recovered runs. The finite example needs reconstruction before recording a new proof check.')
add('PRESHEAF_PUSHOUT', 'E:POLES:G.9 E:SA32:B-200064 E:SA32:B-item-200302 E:SA32:B-item-200317 E:SA32:B-item-200318',
 'XII Theorem5 and corollary, ms.168–169, cote157-3 scans219–220.',p([219,220]),
 'Forward preservation of equivalences in a presheaf pushout versus converse reflection.',
 'Preserve the homotopy-pushout and forward implications separately. The printed biconditionals explicitly retain W(7bis); they are not unconditional statements about W_infinity.',
 'The opening statement of Theorem5 on preceding scan218 was not read in this pass; only the displayed conclusions and their hypothesis annotation at219–220 were checked. Full theorem admission remains pending.')
add('APPENDIX_REVERSED_REFERENCE', 'E:POLES:G.15 E:SA32:B-200086 E:SA32:B-item-200430 E:SA32:B-item-200433 E:SA32:B-item-200439',
 'XII Appendix/section8 ms.265–266, cote157-3 scans315–316, compared with Proposition6 ms.78/scan129.',p([129,315,316])+q([295]),
 'The opening reference claims Proposition6 proved the converse of the implication it actually proves.',
 'Correct the historical cross-reference to W(7) implies W(7bis). Keep the subsequent partial-converse proposition distinct. Its reduction has a missing pushout comparison already acknowledged in a margin and again in XVI.',
 'This is a verified comparison of supplied transcriptions; no new proof of the appendix proposition is claimed. Retract closure belongs to the third cube clause.')
add('XVI_THEOREM_5_4', 'E:POLES:G.22 E:POLES:D.4 E:SA32:C-C-SA32-300312 E:SA32:C-SA32-300316 E:SA32:C-SA32-300321',
 'XVI Theorem5.4 ms.79/cote157-4 scan355 and proposed stability minimum ms.87/scan363, with Loc6 scope from scans290,293.',q([290,293,355,363]),
 'The all-axioms bundle includes reverse Loc6, while the paragraph separately states accessibility.',
 'Split the unsupported full-axioms bundle from the accessibility assertion. The minimum problem containing full Loc6 and an inclusion in W_infinity cannot be identified with the usual weak-localizer minimum by changing the axiom list.',
 'No accessibility proof was reread: it starts after355. The claimed unrestricted totality of the strengthened minimum in POLES D.4 needs its separate argument; source wording alone does not establish it.')
add('TOTAL_ASPHERICITY_SELF_CORRECTION', 'E:POLES:G.5 E:TOTAL_ASPHERICITY:A:audit-prop9b E:SA32:B-item-200227',
 'XII Proposition9(b) ms.97–100, cote157-3 scans148–151; authorial corrective margins.',p([148,149,150,151]),
 'Union of totally-aspherical sieves and attempted retraction repair.',
 'Attribute the initial withdrawal and fork counterexample warning to Grothendieck: the supplied transcription already marks the claim and repaired proof false. Do not present this as this run discovering an unremarked source error. Keep it separate from reverse excision: the proposed repair also fails for homology localizers where reverse excision holds.',
 'The explicit fork-to-four-object-sphere calculation supplies a targeted verification. The positive terminal-object assertion remains separate and is not refuted.')
add('FOUR_OBJECT_SPHERE', 'E:SA32:B-200094 E:SA32:B-200097 E:SA32:B-item-200474 E:SA32:B-item-200475 E:SA32:B-item-200478 E:SA32:B-item-200496',
 'XII later appendix section2.6, ms.10–12/cote157-3 scans345–347; same category V_prime_0 at ms.14–15/scans350–351.',p([345,346,347,350,351]),
 'Category with o_prime parallel arrows to o, and branches o to a,b equalizing them.',
 'Use the authorial corrected sphere description. It has nerve realization S2; a retraction to the parallel-arrow circle cannot exist, since composing a putative retraction with either branch would force the two arrows equal. The old pi1=Z claim at351 conflicts with this same explicit category.',
 'Root is independently computing the exact nerve and inclusion maps. The identification is from two terminal cones on the parallel-arrow circle; the uncertain W1/W_infinity glyph on351 remains an optical reading question.')
add('NONCOFIBRATION_REPAIR', 'E:POLES:G.6 E:SA32:B-200099 E:SA32:B-item-200476 E:SA32:B-item-200477 E:SA32:B-item-200493 E:SA32:B-item-200497',
 'XII later appendix, ms.12–16/cote157-3 scans347,349–352.',p([347,349,350,351,352]),
 'Local fork-square pushout and extension to an alternating-grid boundary.',
 'Do not carry the older sweep open status over later records automatically. Locally, V_prime=Z with terminal e and pushout with the square is Z with incomparable terminal extensions e,t, giving S3. This repairs the local argument without reverse slice detection. The larger-grid transfer requires its actual comparison.',
 'For the grid, a viable additional step is: Vbar and X are both contractible, so Vbar→X is a weak equivalence; the closed-Dwyer pushout then identifies Vbar_prime→X_prime as a weak equivalence. Verify the grid convention and Dwyer condition. Arbitrary Dwyer pushouts do not reflect weak equivalences merely because they are homotopy pushouts.')

for row in rows:
 row['subsequent_targeted_work']=''
 if row['issue_family']=='NONCOFIBRATION_REPAIR':
  row['subsequent_targeted_work']='Independent exact n=m=2 proof completed in GRID_TRANSFER_PROOF.md using Thomason1980 Definition4.1, Proposition4.3, Corollary4.4. Closed Dwyer adjoints and boundary slices checked by check_grid_corner.py, grid_corner_checks.json PASS. This does not certify every parity of the original Phi_n indexing or the other clauses of combined rows.'
 if row['issue_family']=='FOUR_OBJECT_SPHERE':
  row['subsequent_targeted_work']='Two-cone proof at exact four-object scope written in GRID_TRANSFER_PROOF.md; root independently checks normalized nerve and comparison maps.'
fields=list(rows[0])
with (out/'PRIMARY_DEPENDENCY_MAP.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
(out/'PRIMARY_DEPENDENCY_MAP.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
# A bounded primary reading receipt, not a proof-check log.
files=sorted({f for r in rows for f in r['primary_files_inspected'].split('; ')} | {'his_french/157-2/157-2_scan003.tex','his_french/157-2/157-2_scan016.tex','his_french/157-3/157-3_scan348.tex','library/Thomason1980/Thomason1980.txt'})
with (out/'PRIMARY_READING_RECEIPTS.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['file','sha256','access','scope'])
 for n in files:w.writerow([n,hashlib.sha256((src/n).read_bytes()).hexdigest(),'supplied printed-source text layer; original scan not viewed' if n.startswith('library/') else 'supplied French transcription; original scan not viewed','Definition4.1, Proposition4.3, Corollary4.4 and proof, pp313–317' if n.startswith('library/') else 'source statement and hypothesis comparison'])
print('mapped_rows',len(rows),'unique_eids',len({r['eid'] for r in rows}),'primary_files',len(files))
