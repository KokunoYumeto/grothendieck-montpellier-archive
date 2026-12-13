from c2_source48 import *
reg='INVENTORY CHECK_EVENTS PROVENANCE METHOD_CREDITS READING_FLAGS SOURCE_TIERS'.split()
t=tables(*reg)
inv,ev,pr,mc,fl,ti=t
by={x['row_id']:x for x in inv}
ns=[len(y)for y in t]
r=B/'records'
ch32=B/'chapters/32_cocones.tex';ch33=B/'chapters/33_slices.tex'
built=read(r/'C2_production36/TOME.labels.tsv')
toc={x['label']:x['number']for x in built}
labels=set(toc)
raw=readreg(newdoc(2,'CHECK_EVENTS'));pr4=readreg(newdoc(1,'PROVENANCE'))
assert len(raw)==402 and len(pr4)==162
assert len([x for x in raw[:299]if x in ev])==298 and not any(x in ev for x in raw[299:])
ev_initial=len(ev)
history=[]
for j,x in enumerate(raw,1):
 y=x.copy()
 state='previously recorded'
 if j==278:
  assert any(v['statement_id']==x['statement_id'] and v['outcome'].endswith(x['outcome'])for v in ev)
  state='historical check of wrong sheet already marked in central register. C2 reading of sheet 198 controls.'
 if j>=300:
  state='historical event added'
  if j==339:
   y['outcome']='Historical only. The reviewed argument is valid for replacement on p.263, but does not answer the digit question on pp.265–266. Use the C2 event at thm:pog41-cube for item 200436. Historical outcome follows. '+x['outcome']
   state='retained with scope warning and superseded at original item'
  if x['original_statement_id']=='E:SA32:B-item-200438':
   y['outcome']='Historical only as to the page. Read the marginal note on manuscript p.263 (scan 313). C2 recorded the distinction separately. '+x['outcome']
   state='locator expressly corrected'
  ev.append(y)
 history.append(dict(D03=j,label=x['statement_id'],eid=x['original_statement_id'],disposition=state))
assert len(ev)-ev_initial==103
rowsets=[]
for d in [late/'XII',r/'C2_LATE_31',r/'C2_LATE_CHOICES',r/'C2_LATE_GRID']:
 for x in read(d/'INVENTORY_candidate.tsv'):
  old=by[x['row_id']];assert old['source_id']==x['source_id']
  if x['row_id']!='B-02561':
   assert not old['status'] and x['source_id']in q
   rowsets.append(x)
  assert x['printed_label']in labels and x['status']
  old.update(x)
 pr.extend(read(d/'PROVENANCE_candidate.tsv'))
 mc.extend(read(d/'METHOD_CREDITS.tsv'))
 for x in read(d/'CHECK_EVENTS_candidate.tsv'):
  if 'SERIES_BOOK_VI_C2' in x['who']:ev.append(x)
  else:assert x in raw
assert len(rowsets)==48 and {x['source_id']for x in rowsets}==q
assert all(any(v['original_statement_id']==x['source_id'] and v['statement_id']==x['printed_label'] and 'SERIES_BOOK_VI_C2' in v['who'] for v in ev) for x in rowsets)
for x in read(r/'C2_LATE_FLAGS/READING_FLAGS_candidate.tsv'):
 assert not any(tuple(x[k]for k in ('cote','page_file','line'))==tuple(v[k]for k in ('cote','page_file','line')) for v in fl)
 fl.append(x)
for x in read(r/'C2_LATE_LIT/METHOD_CREDITS.tsv')[:7]:
 if x['label']!='subsec:sa48-grid':mc.append(x)
l='prop:sa47-kernel';lab='prop:sa47-extension'
def credit(label,key,loc,method):
 mc.append(dict(label=label,precedent=key,locator=loc,method=method,status='Verified at indicated scope. See records/C2_LATE/KERNEL_READ.md, SOURCE_RECEIPTS.tsv, records/C2_LATE_FLAGS/EXTENSION.md and records/C2_32.'))
credit(l,'Hatcher2002','Propositions 1.30–31 pp.60–61 and 1.39 p.71','Path lifting and regular deck action turn the winding vector into a stabilizer of a Laurent component.')
credit(l,'BGHlate','Theorem 1.1 and discussion, pp.1–2','Compare bounded Kummer components, including the attribution to Zilber for tori. The separate winding argument also covers translates. Only the p-part is bounded here.')
credit(lab,'Hatcher2002','Theorem 4.32 p.366','Classify the maps of wedges of two-spheres on one orbit representative before translating them.')
credit(lab,'SchwedeShipleyMonoidalCoeff30','§2.3, pp.294–295','Use the normalized shuffle comparison in multidegree one on independent summands. No polarization projector in positive characteristic.')
credit('lem:sa47-labels','Hatcher2002','Proposition 0.17 p.15','Collapse the three pairwise intersections before comparing the three faces with paths in the alternative proof.')
pr.append(pr4[133])
def pro(label,people,source,where,method,readat):
 title=next(x['statement']for x in pr if '['+label+']'in x['statement'])
 pr.append(dict(statement=title,role='uses',names=people,sources=source,locators=where,new_and_whose=method,read=readat,checked_by=who+', coordinator',checked_at=now))
pro(l,'Martin Bays, Misha Gavrilovich, Martin Hils. Allen Hatcher','BGHlate, Hatcher2002','Theorem 1.1 pp.1–2 for comparison only. Hatcher 1.30, 1.31 and 1.39 pp.60–61,71.','The single-loop version and its index estimate implement the monodromy suggestion of allpi46. The norm module is the earlier countercontrol. SERIES_BOOK_VI and SERIES_BOOK_VI_C2, GPT-6 Astra (OpenAI), ChatGPT Pro mode.','records/C2_LATE/KERNEL_READ.md and SOURCE_RECEIPTS.tsv')
pro(lab,'Allen Hatcher, Stefan Schwede and Brooke Shipley','Hatcher2002, SchwedeShipleyMonoidalCoeff30','Theorem 4.32 p.366 and §2.3 pp.294–295 respectively.','The difference-group variant is by slice46, with the tensor comparison of SERIES_BOOK_VI. C2 supplies the full module argument and equivariant construction. Both GPT-6 Astra (OpenAI), ChatGPT Pro mode.','003 working proofs 5347 and 5429, 004 event 303. records/C2_LATE_FLAGS/EXTENSION.md and C2_LATE/norm_tests.json.')
pro('lem:sa47-labels','Allen Hatcher','Hatcher2002','Proposition 0.17 p.15.','The extra prism argument suggested in closing event 302, reconstructed here with two prescribed folds and a relative extension. SERIES_BOOK_VI and SERIES_BOOK_VI_C2, GPT-6 Astra (OpenAI), ChatGPT Pro mode.','records/C2_LATE/threefaces.tex and D03_replay.json')
scope='The first homology of the abelian cover over the complex numbers is flat of rank one with zero dual. The obstruction to a functional uses finite divisor orbits. The norm tower leaves the existence question open.'
z=next(x for x in ti if x['printed_label']==l);orig=z['basis'];z['basis']+=' '+scope
z['search_record']+=' records/C2_LATE_LIT/READING.md and records/C2_LATE/KERNEL_READ.md.'
z['human_inputs_access']+=' Stacks45, Tags 00L0, 05UU, 00OQ. Hatcher 1.30–31,1.39. Bays, Gavrilovich and Hils 1.1 for comparison only.'
w=next(x for x in inv if x['source_id']==l)
w.update(statement=next(m[4].strip()for m in numbered(ch32.read_text())if m[3]==l))
w['checks']+=' '+who+', '+now+'. records/C2_LATE/KERNEL_READ.md and norm_tests.json.'
w['credited_to']+=' '+z['human_inputs_access']+' allpi46, slice46 and coordinator, SERIES_BOOK_VI and SERIES_BOOK_VI_C2, GPT-6 Astra (OpenAI), ChatGPT Pro mode.'
w['reason']+=' '+scope
w=next(x for x in inv if x['source_id']==lab)
w['checks']+=' Additional proof checked in records/C2_LATE_FLAGS/EXTENSION.md and C2_LATE/norm_tests.json. '+now
w['credited_to']+=' Additional proof. See slice46 and coordinator credits under this label in PROVENANCE.tsv.'
w['reason']+=' The extra construction uses a separate copy per unit of weight. It also assumes existence of X.'
for lab2,body in [
(l,'All characters include the fraction field and residue extensions. Positive-degree cone homology descends by prime filtration. Augmentation detects a commutator. For a nonzero functional, normalization and largest exponents would bound divisor orbits, contradicting the character test.'),
(l,'The classifying map to BB has homotopy fibre the abelian cover. The third cohomology on X gives the obstruction to a two-complex. There is no inference that BK is acyclic. The free norm telescope supplies a module satisfying the algebraic constraints, leaving the space open.'),
(lab,'The corrected existence gate is unchanged. The original Koszul proof uses neither projectivity nor a nonzero functional on M. The last working paragraph completes the earlier incomplete ladder calculation. Over A/H the derived extension has two homology groups by purity. Each shifted factor raises the bottom degree. Independent Moore summands give multidegree one and avoid a factorial.'),
('lem:sa47-labels','Alternative at D03 302. In the empty-intersection case two folded prisms and the existing face have circle type. All edges are prescribed. Simple connectivity gives an extension and countable closure allows adjoining it. The existing stabilizer proof is unchanged.'),
('thm:sa47-criteria','Pulling back along the cover supplies the covariant labels. Test the universal cover, then cyclic subgroups, separating the infinite cyclic sphere implication and the finite prime filtration. The alternative for labels changes no hypothesis.'),
('par:sa47-choices','Variable targets require functors and transformations strictly over the target. The two whiskerings are natural over it. Contractibility implies independence on the fundamental groupoid without filteredness. No fibre conclusion without the comparison assumption.'),
('par:sa47-serre','The two endpoints at length two have a common target and cannot admit the right adjoint. For longer fences the two cosieves are disjoint. The cylinder comparison needs both endpoints.'),
('par:sa42-trunc','XVI 3.2.1 and 3.2.2 supply gluing and only the forward comparison. Rădulescu-Banu 1.4.2(1) uses exactly the two spans in the text. Baues gives the mapping cylinder route. Reverse detection remains conditional as in the cube theorem.'),
('prop:sa42-product','Distinguish the cancelled diagram from the one on p.9. In the former just the distinguished pair is identified, giving a tree. The latter has the two incoming arrows. The negative example does not follow from the cancelled candidate.'),
('par:sa42-bases','The pullback side of the two-sided statement in prop:biloc33-enough is used directly. The comparison on manuscript p.250 needs both f₁ and f₂. The actual moving-base proof of thm:pog41-pull already uses weak comparisons on each leg.'),
('prop:sa42-collage','The notation changes during p.166. The two complements in the new notation both exclude F. The coend test and gluing proof use the inclusion and thus survive the exchange.'),
('subsec:sa48-grid','The two-dimensional appendix includes 347 and 349–352. Sheet 348 interrupts that sequence. Disjoint replacement squares need not have disjoint sets of predecessors. The full complement persists, so the later right and left comparisons are unchanged.')]:
 ev.append(make(lab2,lab2,'used and rechecked in this run',body+' See records/C2_LATE and the corresponding C2_LATE_31, C2_LATE_CHOICES, C2_LATE_FLAGS or C2_LATE_GRID comparisons.'))
ev.append(make(l,l,'targeted proof check','Initial attempt on the stronger statement after prior exposure to the shorter proposition. Both divisor proofs checked on comparison, including 436968 lattice calculations. See records/C2_LATE/KERNEL_READ.md.','blind32'))
ev.append(make(lab,lab,'targeted proof check','Bottom homology survives by connectivity of the projection fibre. The modules away from p need only be acyclic. See records/C2_LATE_FLAGS/EXTENSION.md.','blind31'))
for k0,detail in [(l,'46309 lift tests, 42286 failures on changing the multiplier. All 2162 nontrivial cyclic character sums vanish and fail after deleting the identity.'),(lab,'45 integral commuting squares, 45 failures on dropping the last term. All 65534 tensor weight terms through power 15 agree with the predicted lower bounds.')]:
 ev.append(make(k0,k0,'computation or formal certificate',detail+' code/c2_late_tests.py and records/C2_LATE/norm_tests.json. These are finite controls.'))
secmap={x['label']:x for x in read(r/'C2_LATE_48/CH33_COMPARISON.tsv')}
for label,y in secmap.items():
 point=y['comparison_and_mathematical_scope']
 note='Late text D01 '+y['D01_statement_and_proofs']+'. '+point+' See records/C2_LATE_48/CH33_COMPARISON.tsv. The C2 range there refers to the earlier setting.'
 ev.append(make(label,label,'targeted proof check',note,'blind32'))
 w=next(x for x in inv if x['source_id']==label)
 w['checks']+=' '+now+' '+who+', blind32. '+note
 w['credited_to']+=' Earlier project methods recorded in closing D04 lines '+y['D04_lines']+', '+y['earlier_project_method_record']+'. SERIES_BOOK_VI, GPT-6 Astra (OpenAI), ChatGPT Pro mode, December 2026.'
 for h in pr:
  if '['+label+']' not in h['statement']:continue
  h['new_and_whose']+=' Earlier assignments in records/C2_LATE_48/CH33_COMPARISON.tsv. '+w['credited_to'].split(' Earlier project methods recorded')[-1].lstrip()
  h['read']+=' D04 lines '+y['D04_lines']+', checked under the C2 label.'
  break
assert len(secmap)==22
for label,src,loc,meth in [('prop:rc42-cycle','Hatcher2002','Cellular homology, pp.139–141','Compute the two differentials by translating one sphere and combining degrees.'),('prop:rc42-cycle','MatG48','Regular representation, p.500','Apply the augmentation filtration to the permutation module with one global finite p-group.'),('prop:rc42-transport','MatG48','Definition 7.7 and Proposition 7.8 pp.498–499','Compare the filtration conclusion with the weaker termination property proved here using sequences. No extension closure is assumed.')]:
 mc.append(dict(label=label,precedent=src,locator=loc,method=meth,status='Verified. See records/C2_LATE_LIT, C2_LATE_48 and the proof at the named label.'))
for j in [136,138,144,145,149,150,156,157]:
 z=pr4[j-1].copy();label=z['statement'].split('[')[-1][:-1];assert label in secmap
 z['statement']=next(x['statement']for x in pr if '['+label+']' in x['statement'])
 if j==136:z.update(sources='MazelGee2019Universality',locators='Journal p.3240, Theorem 3.8 and Proposition 3.9.')
 if j==149:z.update(sources='Lurie2009HigherTopos',locators='Corollary 3.3.4.6, p.221, corresponding to p.184 in the preprint.')
 z['sources']=z['sources'].replace('MalSA42','Maltsiniotis2011ExactSquares')
 if j in (138,):z['sources']=z['sources'].replace('GrothendieckDerivateursXII;', 'GrothendieckDerivateursXIIc33;')
 z['read']+=' C2 comparison in records/C2_LATE_LIT and C2_LATE_48/CH33_COMPARISON.tsv. Current pagination in METHOD_CREDITS.tsv.'
 z.update(checked_by=who+', coordinator with the recorded comparisons',checked_at=now)
 pr.append(z)
for label,note in [('thm:rc42-minimum','The inference m=1 assumes r=1. For r at least two use a different predecessor. The subsequent sharpness argument uses the same five objects and 16 arrows.'),('ce:rc42-fence','The single crossing is cartesian because zero is minimal. Each changed fibre contracts. The product comparison fails on components by the unbounded length of a fence path. No countable product preservation was assumed.'),('thm:rc42-boundary','The alternative size proof must control equalities of labels on universal covers. Each path equality has finite support, so countably iterated enlargement suffices even when covers of smaller spaces do not embed. The positive-characteristic conclusion uses a power of d at each point.'),('thm:rc42-family','The new relative bound counts simplices off the whole section only. The pointed quotient computes the cofiber for constant coefficients. The pairing on a pushout of total spaces is a pushout of colimits. The absolute bound in the theorem is unchanged.'),('prop:rc42-table','The two localizers separated only at q₂ in the earlier table are W₁ and rational derived local systems. They must not be confused with the pair of rational columns of the new discussion. The self-pullback has an extra copy of the fibre. The three mod-two ranks are 0,0,1.'),('prop:rc42-cycle','The telescope has zero relative transition downstairs and the difference of transports upstairs. The finite cycle contributes an invertible augmentation map over the rationals. The infinite cycle gives a nonzero union. All presentations agree.')]:
 ev.append(make(label,label,'used and rechecked in this run',note))
ev.append(make('par:sa42-rectangle','E:SA32:B-item-200396','computation or formal certificate','Seven comma categories recomputed. Exactly one has no initial object. Its terminal vertex suffices. Reversing the vertical arrows back loses the cosieve condition. See records/C2_LATE_FLAGS/check_rectangle.py and check_rectangle.log.','blind31'))
for z in read(r/'C2_LATE_FLAGS/DECISIONS.tsv'):
 e=by[z['row_id']]['source_id']
 y=by[z['row_id']]
 ev.append(make(y['printed_label'],e,'targeted proof check','Scan comparison. '+list(z.values())[-1]+' See records/C2_LATE_FLAGS/DECISIONS.tsv, SCANS.tsv and FLAGS_MAP.tsv.','blind31'))
oldmap=[]
for j,z in enumerate(pr4,1):
 label=z['statement'].split('[')[-1].rstrip(']') if '['in z['statement']else z['statement']
 curr='retained' if z in pr else 'reconciled at the current label'
 loc='C2_32' if j<=131 else 'C2_LATE_CHOICES' if j<=133 else 'C2_LATE' if j==134 else 'C2_LATE_GRID' if j==162 else 'C2_LATE_48 and C2_LATE_LIT'
 if label in secmap:loc+=' and CH33_COMPARISON.tsv'
 oldmap.append(dict(D04=j,historical_label=label,reference=loc,current=curr,source_credits=z['names'],reported_contribution=z['new_and_whose'],recorded_by=z['checked_by'],recorded_at=z['checked_at']))
print('base',ns,'new',[len(v)for v in t], 'tier',Counter(x['tier']for x in ti))
if '--apply' in sys.argv:
 update(*zip(reg,t))
 file=B/'code/build_statement_status.py'
 text=file.read_text();assert text.count(orig)==1;file.write_text(text.replace(orig,orig+' '+scope))
 write(late/'D03_MAP.tsv',history)
 write(late/'D04_MAP.tsv',oldmap)
 write(late/'DECISIONS_48.tsv',rowsets)
 write(late/'ADDITIONAL_EVENTS.tsv',ev[ev_initial:])
 write(late/'ADDITIONAL_METHODS.tsv',mc[ns[3]:])
 add('DECISIVE_STEPS.md','''## Closing proofs of the rank-two restrictions, alternative extension and labels

The full assumptions on characteristic-zero fields must include the generic character. Lattice descent then gives flatness. From an alleged functional take a commutator class nonzero at augmentation. Over the nontrivial characters killing its lattice, the class vanishes. This would force a divisor zero there but nonzero at augmentation. The bounded p-part of every factor orbit gives a character making that impossible. The norm tower rules out inferring nonexistence from flatness and zero dual alone. The additional conditional construction uses derived scalar extension, not ordinary tensor. Independent summands avoid any projector involving a factorial. The three-face proof for disjoint supports has circle type, requiring simple connectivity. See records/C2_LATE/KERNEL_READ.md, norm_tests.json, threefaces.tex, extension.tex and records/C2_LATE_FLAGS/EXTENSION.md.''')
 add('NEW_FINDINGS.md','''## Strengthened constraints and replacements

32.47 [prop:sa47-kernel]. '''+scope+'''

32.48 [prop:sa47-extension]. The alternative flat presentation also proves the conditional assertion. It has the same unresolved starting hypothesis.

32.10.1 [subsec:sa48-grid]. On a cubical boundary the higher-dimensional single replacement of DER_XIIapp admits simultaneous replacements indexed by distinct tuples of sinks. Each adds a three-sphere. The argument allows intersecting lower neighbourhoods.''')
 add('REFEREE.md','''## Closing comparisons

The check of 32.47 in records/C2_LATE/KERNEL_READ.md starts from the strengthened statement with the old proof already known. The direct argument for zero dual was completed in comparison. The check of the second construction for 32.48 by blind31 is targeted and includes the projective model proviso. Records C2_LATE_48 and C2_LATE_LIT separate the independent partial work from checks after reading. The 22 label comparisons do not count as independent proofs. All workers here use the project attribution '''+who+'.')
