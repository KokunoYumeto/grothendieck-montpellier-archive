from c2_diff_late import *
R=Path('run');A=B/'records';D=A/'C2_production36b';Q=A/'C2_production36'
inv,ev,pr,lit,ti,mc,links,fl=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','LITERATURE','SOURCE_TIERS','METHOD_CREDITS','LIBRARY_LINKS','READING_FLAGS')
ts=[x for x in inv if x['source']=='index'];ideas=[x for x in inv if x['source']=='idea']
pending=[x for x in ts if not x['status']];op=[x for x in ts if x['status'].startswith('open')];done=4623-len(pending)-len(op)
assert len(ts)==4623 and len(ideas)==106 and len(ti)==1569
assert len(pending)==2311 and done==2299 and len(op)==13 and len(ev)==8773
old=read(A/'C2_production35b/AWAITING.tsv');oldids={x['source_id']for x in old}
changes=[x for x in ts if x['source_id']in oldids and x['status']]
assert len(changes)==48 and all(x['status']=='proved' for x in changes)
assert {x['source_id']for x in changes}=={x['source_id'] for x in read(late/'DECISIONS_48.tsv')}
act=[x for x in ideas if x['source_id'] in ('D35','D37','D38','D39','D40')]
assert len(act)==5
for code,data in [('AWAITING',pending),('OPEN',op),('IDEAS_PENDING',[x for x in ideas if not x['status']]),('DECISIONS',changes),('IDEAS_ADDED',act),('NEW_EVENTS',ev[8490:]),('NEW_METHODS',mc[148:]),('NEW_PROVENANCE',pr[1764:]),('FLAGS_ADDED',fl[95:])]:
 write(D/(code+'.tsv'),data)
titles={z['label']:z for z in read(D/'TOME.labels.tsv')}
ra={z['label']:z for z in read(D/'TOME_WITH_HIS_TEXT.labels.tsv')}
assert all(x['printed_label']in titles and x['printed_label']in ra for x in act+changes)
lmap=read(late/'STATEMENTS_78.tsv')
for row in lmap:
 k=row['label'];row['CC0']=titles[k]['page'];row['reader']=ra[k]['page']
 assert titles[k]['number']==ra[k]['number']==row['number']
write(D/'CLOSING_STATEMENTS.tsv',lmap)
assert len(links)==461
t={};summary=[]
for version,d in [('36',Q),('36b',D)]:
 for member,reader in [('TOME','CC0'),('TOME_WITH_HIS_TEXT','READER')]:
  x=json.loads((d/(member+'.json')).read_text());assert x['sha256']==digest(d/(member+'.pdf'))
  if version=='36b':assert x['sha256']==digest(B/(member+'.pdf'))
  assert not any(x[n]for n in ['violations','missing_labels','bad_log','overfull','no_text'])
  for image in x['images']:assert digest(d/image['file'])==image['sha256']
  t[version,reader]=x
  receipt=d/('VISUAL_'+reader+'.md')
  summary.append(dict(checkpoint='SERIES_BOOK_VI_C2_checkpoint_03.zip',review=d.name,edition=reader,sha256=x['sha256'],pages=x['pages'],sheets=len(x['images']),manifest=member+'.json',receipt=receipt.name if receipt.is_file()else 'pending',other_images='See signed receipt for individual pages and hashes.'))
write(D/'REVIEW_LOCATOR.tsv',summary)
def post(path,block):
 p=Path(path);old=p.read_text()if p.exists()else ''
 p.write_text(old.split('\n\n<!-- C2 03 -->')[0].rstrip()+'\n\n<!-- C2 03 -->\n\n'+block.strip()+'\n')
def pre(path,block):
 p=Path(path);old=p.read_text()if p.exists()else ''
 orig=old.split('<!-- C2 03 END -->\n\n')[-1]
 p.write_text(block.strip()+'\n\n<!-- C2 03 END -->\n\n'+orig)
production='\n'.join(f"| {n} | {k} | {v['pages']} | {v['lines']} | {v['edge']} | {v['maximum_end']:.3f} | 0 |" for (n,k),v in t.items())
ready=all(x['receipt']!='pending'for x in summary)
msg='Visual inspections at both stages are signed. Each receipt distinguishes overview images from page-level examination and records the findings.' if ready else 'Only the visual records now signed count as completed inspections.'
ct=collections.Counter(x['tier']for x in ti)
an=sum(1 for x in ideas if x['status'])
gate=(D/'tome_done.out').read_text().splitlines()[-1]
assert gate=='not complete: 6 problems' and not read(B/'QUOTE_CANDIDATES.tsv')
project={'DER_XIIc-a','SERIES_BOOK_VI_C2'}
nproj=sum(x['precedent'] in project for x in mc)
assert nproj==3
count_other=[]
for folder in sorted(A.glob('C2_*')):
 for f in folder.glob('PROJECT_METHODS.tsv'):
  count_other.append(dict(path=f.relative_to(B),rows=len(read(f)),purpose='Reported project methods by source. A repeated proof site is not a separate finding.'))
write(D/'PROJECT_METHOD_FILES.tsv',count_other)
progress=f"""## Tome B through Chapter 35

11 December 2026 UTC. SERIES_BOOK_VI_C2. State recorded {now}. The index has {done:,} decisions, {len(op)} open or partly resolved and {len(pending):,} awaiting examination, totalling 4,623. The corrected ideas list has {an} placed and {106-an} outstanding. Tome A remains unopened. This point adds 48 decisions, all checked at the stated scope, and five placements. The two augmented results B-02561 and B-01770 were already counted. The rank-two existence question belongs to the discussion of the conditional theorem and is separate from the thirteen open index keys.

There are {len(ti):,} numbered statements, {len(ev):,} check events, {len(pr):,} provenance records, {len(lit)} references, {len(links)} links and {len(fl)} reading flags. The official output is “{gate}”. All six reports concern missing inventory fields, with 2,376 unassigned index or idea rows and 2,369 missing reasons. Zero quotation candidates. See records/C2_production36b for the complete current queues, the 48 new rows and five placements, the increments to the registers and the page correspondence of all 78 returned statements.

The novelty register reports 81 known statements, 692 refinements and 798 in the project category, including two open paragraphs in addition to the numbered statements. These assignments remain subject to the full prior-work and method audit. On numbered statements, tier (a) {ct['a']}, (b) {ct['b']}, (c) {ct['c']}, (d) {ct['d']}. METHOD_CREDITS.tsv has {len(mc)} distinct site, source and locator records across {len(set(x['label']for x in mc))} labels, including {len(mc)-nproj} human-source records and {nproj} project-source records. Additional project methods are listed separately in PROJECT_METHOD_FILES.tsv. The counts are records, not a count of distinct methods. C2 messages 001 and 002 apply throughout. Retrospective attribution, effect on dependent results, proof checking and the two independent whole-volume readings are still in progress. The first scheduled movement review falls at 16:01:05 UTC.
"""
checks="""## Production evidence

| Stage | Edition | Pages | Line ends | Right edge in pt | Maximum in pt | Beyond 4 pt |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
"""+production+'\n\n'+msg+"""

Builds 36 and 36b each have zero overfull boxes and zero missing characters in both editions. The settled logs have no undefined reference, unresolved citation or duplicate label. All 2,326 labels were read in each edition. No page lacks text. The checks of the four page files include their digests, line endpoints, overview images and detailed samples. The 36b pair incorporates the completed second proof of 32.48, the additional finite-support argument, the intermediate lettering at p.166, separate use of the two weak legs and the closer proof credits. The Serre lecture is now catalogued as a serial item. Remaining bibliography style warnings about missing dates do not signify missing citations. See the two .blg files. The current review and its predecessor are held in SERIES_BOOK_VI_C2_checkpoint_03.zip. The images and superseded PDFs for stages 32 and 33 are in point 01, and those for stages 35 and 35b in point 02. The corresponding manifests, page lists, receipts and logs remain here.
"""
late_summary="""## The closing delivery

Messages 003 and 004 complete the handover. The seven late documents in each export have a hash ledger in records/C2_LATE/DOCUMENTS.tsv. The last version changes a cubical subsection, the one row B-02561 and its checks and credits. D01 now has all its labels represented in Chapters 32 and 33. The returned 78 numbered statements correspond to the 52 in Chapter 32 and 26 in Chapter 33. The last four new labels are now 33.23–26. STATUS_263.tsv reconciles every returned source key. The 215 earlier overlaps remain single decisions. The other 48 have direct checks. B-02536, B-02991 and B-03002 remain in this version on their original evidence. OPEN_MATCH.tsv identifies the same 13 open keys.

D03_MAP.tsv matches all 402 historical events, of which 299 were already accounted for and 103 are now recorded with the earlier authors and dates. The event for B-02922 keeps its historical warning. The event numbered 339 in the row sequence belongs to a different calculation and has been marked accordingly. The closing check numbers here are data-row numbers after the header. D04_MAP.tsv tracks all 162 provenance rows and their earlier contributions. The final statement comparison records four wording differences after normalization. The finite-type corollary spells out the hypotheses at each base, the Prüfer test identifies the finite target, the family test requires smooth and proper together, and the filtration warning specifies the conclusion at issue. No new count comes from these changes.

The six computation events from the late part of D03 were rerun. They comprise the mass tests (680 plus 680, with 819 failures of the wrong coefficient), 71 triples and 66 cospans, the marking counts 2048, 89, 19, 14 with one failure at k, cyclic determinants and unit minors through 18, the eight small maps and three ranks, and five higher grids. See code/c2_late_replay.py, records/C2_LATE/D03_replay.json and C2_LATE_GRID. The latter reproduces the failed corner calculation too. The new cubical calculation checks 18,270 objects and 120,542 arrows in 558 slices. The six event numbers are 300, 367, 371, 392, 398 and 402.

There are ten differences in classification against D02. B-03103, B-03116–18 and B-03122 are nonmathematical language or attribution records. B-01753, B-01765 and B-01769 retain refutations of the original assertions alongside their positive replacements. B-01759 records a known criterion. B-01760 is the project's proof and finite verification of the table already printed here. All ten outcomes, and the follow-through on the three C2-only decisions, are recorded separately in EVENTS_FOLLOW_THROUGH.tsv.
"""
errors="""## Findings and effects

* B-03070 is a digit in the cube on XII pp.265–266, not the leg factorization on p.263. The vertical f₁ and the drawing on p.272 fix X₁. B-03069 reads cocartesian by the direction of the comparison with the fourth corner. The upper comparison uses the prescribed cocone. The list in B-03077 begins a separate pagination with the group of counterexamples on pp.1–16. No reverse detection enters the gluing argument.
* Note 134 is at XII ms.263, print p.171. For notes 136–137 read XVI, Lemma 3.2.1 and Corollary 3.2.2. XV at the cited location concerns a different question. The cube gives the square in Proposition 6. The converse needs the further hypotheses in Chapter 31. Baues and Rădulescu-Banu support the forward gluing argument, including the latter's exact pair of spans. Serre's two constructions are precedents. The categorical argument needs disjoint endpoint cosieves, which the shortest fence lacks.
* On XII pp.165–167 the letters swap during p.166. The final complement excludes F. On pp.231–239 the cobase arrow starts at the old base and the fibred index reverses both directions. The two cosieves are U and U′. One comma has a terminal object only. Keeping the downward arrows loses a cosieve. The comparison uses forward gluing. On pp.241–260 the completed square belongs to the four-vertex category. Cancel f₁ and f₂ separately. The barred leg is the intrinsic fibration. Two successive corollaries really are numbered 2. The argument underlying the moving-base theorem has both comparisons. All 22 contextual readings and their evidence are in C2_LATE_FLAGS, including which are mathematical corrections rather than claims about uncertain strokes. The input text has not been altered.
* B-02561 uses appendix sheets 347 and 349–352. Sheet 348 interrupts the passage. The several square replacements may have intersecting predecessor sets. A full complementary sieve preserves the other adjoints after each change, so each replacement adds a three-sphere. The single replacement in higher dimension is already in the earlier project commentary.
* For 32.47 the acyclic fibre is the abelian cover of X over BB. Nonzero third cohomology on X rules out a two-dimensional model. The rank-one flat module over the complex group ring must have zero dual. Finite divisor orbits are controlled algebraically and by winding. An independent set of 436,968 lattice tests shows why only divisibility of the index may be used. The norm tower has the required module properties without constructing the space. In 32.48 the later tensor argument completes the first note. Each extra shift raises the bottom degree, so a separate copy per factor detects every weight. The hypothesis on X survives in both proofs.
* In 33.5 the conclusion m=1 belongs to the r=1 case. At larger r the other-predecessor argument is required. The sharp five-object, sixteen-arrow example and uniqueness stand. In 33.11 the alternative bounded-size construction includes path-label equalities. In 33.14 the second size test counts simplices off the section only. For the small comparison table q₂ separates the one-type and rational local-system tests. The mod-two ranks are 0, 0, 1. The two rational factorization failures are separate.
* Mathew, Proposition 7.8, pp.498–499, forward implication. The increasing union condition need not survive extensions for arbitrary fundamental groups. The disjoint commuting shifts refute that step. Sequence termination survives, and finite generation restores the filtration conclusion. The telescope proof never requires the failed extension step. The finite regular representation argument survives. Thus 33.24–26 stand without the unrestricted filtration assertion. Dwyer, Dror Farjoun and Ravenel provide the circle and Thom method, with annihilation by p in their calculation. Here elementwise primary torsion suffices. Levy gives generation of a suspended Moore spectrum, which is needed in the unit argument. Neither detection alone nor equivalence on strict fixed objects would suffice.
* B-01770 retains the test for arbitrary functors. The elementary prime and finite-orbit sufficiency for coverings no longer has a boundedness restriction. The four new printed items, the introduction, findings and inventory have been updated together. For 33.24 the extra reader proved the finite converse and special cases before seeing the manuscript. The unbounded argument and infinite converse were verified after reading. The check of 534,796 groupoid arrows separates coherent actions from strict fixed points. No complete independent blind re-proof of that general implication is claimed here.
* In VI the fibre at y uses arrows ending at y. The map in the square is C(f), transport at s to t starts at the fibre over t, and direct image goes from the primed side to the unprimed side. The arrow on p.161 is the unit by direction. The six flags record the placement of both Hom sets and the variance. D35 separates total and strict fibre tests. D37 uses the vertical contraction in all 1,789 finite trials. D38 and D39 retain the coefficient and reflection hypotheses. D40 distinguishes a smooth presentation from the extra test justifying the raw product. The latter conclusion already occurs in DER_VI-c, VIc-C100. The proof at 34.16 credits the earlier development.
"""
sa="""## Source message 005

The five supplied files in BOOK_VI_C2_SA32_FILES_20261211.zip pass their recorded SHA-256 tests. For both b and c the early text is a byte prefix of the final one. See records/C2_005 and code/c2_005.py. We read the eight direct b proof references on decided rows, at lines 162, 166, 174, 184, 192, 198, 327 and 383. The references land on headings. The comparisons include the arguments below the headings. There are fourteen distinct checks including the program references. No decision changes. The proofs confirm the degree-three distinction, contraction by a fixed object, reverse cube obstruction, failure of the two-term calculation, the four-object sphere, relative boundary test, failure of coproduct preservation and delayed detection by the intersection of a cover. The proof of cor:wk27-old has the very example at B26 in the final SA32 notes. Add its project credit at that site. The other b references and the 157-5 file are for use with the remaining source decisions. TARGETS.tsv is a substring search. Its c2_ and c4_ references belong to different files.

The original agent b seventh_checks.py ran with assertions enabled. Both the 8-arrow and 26-arrow categories pass associativity, product and chain tests. For the latter the chain dimensions through degree three are 2, 24, 386, 6200. The ranks 1, 23, 363 give zero in degrees one and two. The program prints the cancelled quotient from a fixed list. Direct identification of just the two zero representatives gives the three classes, consistent with the separate check in Chapter 32. The antidiagonal and homomorphism calculations agree. A binary comparison with the lost power.tex is no longer expected. The independent checks of the recovered mathematics stand on their own.
"""
todo="""## Work remaining

The completed readings, proposed pages and counterexamples in the work directories have distinct status. Only INVENTORY.tsv carries decisions. The advisory reading at 157-4, scan 294, points to (6c) in the first cube, at line 23. Taking (6b) there would give a tautology. Keep (6b) in the second cube at line 25. The doubtful marginal sign remains undecided. Compare LINK_ADVICE and LINK_FLAG under C2_LATE_FLAGS before placing B-03128 and the linked records. There were 73 bare B links in the handover group. Identify them by key, not by ordinal coincidence. Continue with XIII and subsequent sections, the remainder of SA32, FINMON and the other queues in records/C2_production36b.

Review the R26, R28 and R29 proposals. Check the kernel obstruction of C2_RANK2_X against its original sources and the delayed tests of C2_F14_NEXT independently. The proposed fibrewise root construction runs into a second homology obstruction. Neither the rank-two existence question nor F.14 is settled. The G and residual problems remain on the research list. Complete the re-proofs, including the unbounded orbit argument. Review the method credits in all earlier chapters, including the project precedent in the proof of cor:wk27-old and the use of the fixed replacement at prop:choice-contract. Correct the compressed date in bibliography item 146 at the next build. Dates without documentary evidence are still pending. Before the next tome, finish all three reading and production tasks, including both whole-volume readings and every open check required by the commission, and obtain complete from the unchanged checker.

The project name for this AI work is GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, TOME_VI_B. This is the attribution specified in the commission. It is not an independent certification of execution settings. No human review is claimed.
"""
progress+='\nMessages 001 and 002 require proof-site credits and reconsideration of dependent conclusions. Messages 003 and 004 supplied the late and closing records now reconciled. Message 005 supplied five original SA32 files. The controls for that comparison are in C2_005.\n'
pre(B/'REPORT.md','INCOMPLETE\n\n# Book VI · continuation 03\n\n'+progress+'\n'+checks+'\n'+late_summary+'\n'+errors+'\n'+sa+'\n'+todo)
for p in (B/'PROGRESS_LEDGER.md',R/'PROGRESS_LEDGER.md'):
 post(p,progress+'\n'+late_summary+'\n'+sa+'\nMeasurements with times are incorporated from TOME_VI_B/records/C2_RESOURCES.log. Visual receipts for this period are indexed in records/C2_production36b/REVIEW_LOCATOR.tsv.')
post(A/'HOW_THE_RUN_WORKED.md',progress+'\n'+checks+'\n'+sa+'\n'+todo)
post(B/'OPEN_DECISIONS.md',errors+'\n'+sa+'\n'+todo)
post(B/'TOME_PLAN.md','## Continuation 03\n\n'+late_summary+'\n'+todo)
post(B/'NOTATION.md',r"""## Continuation 03

In Chapter 32, §18, the rank-two group is written \(B\), its classifying space \(BB\). Distinguish the abelian cover of \(X\) from \(X\) itself. In Chapter 33 the finite orbit condition is on each orbit separately. In Chapter 34 the raw product over \(S\) is distinguished from the product of the two localized objects. The notation with subscript \(d\) refers to the latter category.""")
post(B/'BUILD.md',"""## Continuation 03

The current sources already contain the changes from c2_late, c2_admit48, c2_late_kernel, c2_merge_closing, c2_extensions, c2_prep36, c2_36b, c2_methods36b, c2_decide48, c2_crosswalk36 and c2_005. The migrations and their apply options record the work on the previous state. Do not apply them to this state. The original commands for the final stages were bash b/code/c2_final36.sh 25 bib 26 27 and bash b/code/c2_final36b.sh 28 bib 29 30. Use new output names for new passes. Rebuild the status table with code/build_statement_status.py before c2_done.sh. Its arguments at this point were C2_production36b and 461. See the local working directory conventions above. Unpack the 005 ZIP into input/005. Run python b/code/c2_005.py without the apply switch to check the original digests and replay. The program index in code/record_programs is organized as in records, where the originals are run when an analysis depends on its own path. The records include intermediate work that has not been admitted. Review its individual scope before use.
""")
post(R/'README.md','## C2 point 03 · INCOMPLETE\n\nConcatenate all numbered volumes for this point in ascending order and extract the single resulting ZIP. TOME_VI_B/REPORT.md gives the present counts. TOME_VI_B/BUILD.md describes the programs. The main pair of PDFs are the 36b pair in TOME_VI_B. The 36 pair is earlier. This point holds the reviews of both. Earlier image receipts name the preceding points holding their images. Work on Tome A has not begun. See SERIES_BOOK_VI_C2_checkpoint_03_out.md and the two preceding save receipts.')
out=f"""# SERIES_BOOK_VI_C2 · point 03 · 11 December 2026

INCOMPLETE

Messages 001–005 taken in. The late handover is reconciled. The new totals are 2,299 decisions, 13 open or partial and 2,311 awaiting, with 41 of 106 ideas placed. The two editions have 1,766 and 1,786 pages. The checker reports the six missing-field totals. Work continues in Tome B. The proof-site credit census has {len(mc)} records and is still in progress.

## Results since point 02

All 48 newly decided keys were proved at the recorded scope. DECISIONS.tsv in records/C2_production36b gives the exact statements and checks.

"""
for x in changes:out+='- '+x['source_id']+' · '+x['row_id']+' · '+x['printed_label']+'\n'
out+='\nThe new placements are '+', '.join(x['source_id']+' at '+x['printed_label']for x in act)+'. The two strengthened keys are E:SA32:B-200099 (B-02561) and E:RESIDUE:D.9 (B-01770). The new numbered results are ce:rc48-mathew, thm:rc48-orbits, cor:rc48-covers, cor:rc48-unit and prop:d40-raw. See also prop:sa47-kernel, prop:sa47-extension, subsec:sa48-grid, par:sa47-serre, par:sa48-cubewords, par:sa47-arms and par:sa47-choices.\n\n'+errors+'\n'+late_summary.split('There are ten differences')[1].join(['There are ten differences',''])+'\n'+sa
out+="""
## Work in review and sources that would help

At 157-4 scan 294 read (6c) in the first cube at line 23, since (6b) there is tautological. Preserve (6b) at line 25. The existing proof uses the two different implications. This is an advisory reading pending incorporation. The obstruction to the fibrewise free-root construction and the delayed finite tests for F.14 are under review. Both questions remain open. For F.14 an image-closure theorem on the countable finite-probe towers of sec:pof-open would help. For the rank-two case an example satisfying the conditions of §32.18, or an obstruction for a cover with the prescribed module, would help. For attribution of the older checks, if available, parts/agent_c/c2_mathematical_checks.md and c4_mathematical_checks.md of the final SA32 return are different files from the one supplied. The three external pages in 005 are still useful if they become available. We have removed the request for power.tex. No request suspends work.
"""
(R/'SERIES_BOOK_VI_C2_checkpoint_03_out.md').write_text(out)
print(now,done,gate,ct,len(ev),ready)
