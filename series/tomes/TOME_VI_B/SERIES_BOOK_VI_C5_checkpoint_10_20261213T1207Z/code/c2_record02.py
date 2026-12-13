from c2_31 import *
R=Path('run');A=B/'records';D=A/'C2_production35b';Q=A/'C2_production35'
inv,ev,pr,lit,ti,mc,links=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','LITERATURE','SOURCE_TIERS','METHOD_CREDITS','LIBRARY_LINKS')
ts=[x for x in inv if x['source']=='index'];ideas=[x for x in inv if x['source']=='idea']
pending=[x for x in ts if not x['status']];op=[x for x in ts if x['status'].startswith('open')];done=4623-len(pending)-len(op)
assert len(ts)==4623 and len(ideas)==106 and len(ti)==1564
assert len(pending)==2359 and done==2251 and len(op)==13
write(D/'AWAITING.tsv',pending);write(D/'OPEN.tsv',op);write(D/'IDEAS_PENDING.tsv',[x for x in ideas if not x['status']])
newrows={x['row']for x in read(A/'C2_MC/MAPPING.tsv')}
newrows.update(x['row_id']for n in 'C2_SA_NEXT/INVENTORY C2_FINMON_1/DECISIONS C2_RESTRICTION/MAPPING'.split()for x in read(A/(n+'.tsv')))
changes=[x for x in ts if x['row_id']in newrows]
assert len(changes)==122
write(D/'DECISIONS.tsv',changes)
act=[x for x in ideas if x['source_id']in ('D36','R25','R27')]
write(D/'IDEAS_ADDED.tsv',act)
t={}
for version,d in [('35',Q),('35b',D)]:
 for member in ['TOME','TOME_WITH_HIS_TEXT']:
  file=d/(member+'.json')
  if not file.is_file():continue
  x=json.loads(file.read_text());assert x['sha256']==digest(d/(member+'.pdf'))
  if version=='35b':assert x['sha256']==digest(B/(member+'.pdf'))
  assert not any(x[n]for n in ['violations','missing_labels','bad_log','overfull'])
  for image in x['images']:assert digest(d/image['file'])==image['sha256']
  t[(version,member)]=x
def post(path,block):
 p=Path(path);old=p.read_text()if p.exists()else ''
 p.write_text(old.split('\n\n<!-- C2 02 -->')[0].rstrip()+'\n\n<!-- C2 02 -->\n\n'+block.strip()+'\n')
def pre(path,block):
 p=Path(path);old=p.read_text()if p.exists()else ''
 orig=old.split('<!-- C2 02 END -->\n\n')[-1]
 p.write_text(block.strip()+'\n\n<!-- C2 02 END -->\n\n'+orig)
production='\n'.join(f"| {n} | {k} | {v['pages']} | {v['lines']} | {v['edge']} | {v['maximum_end']:.3f} | 0 |" for (n,k),v in t.items())
ready=len(t)==4 and all((d/('VISUAL_'+k+'.md')).exists()for d in (Q,D)for k in ('CC0','READER'))
msg='Visual receipts for both editions at both stages are filed alongside the images.' if ready else 'Only signed visual records present in the two production folders count as completed inspections.'
ct=collections.Counter(x['tier']for x in ti)
an=sum(1 for x in ideas if x['status'])
gate=(D/'tome_done.out').read_text().splitlines()[-1] if (D/'tome_done.out').exists() else 'pending rerun'
progress=f"""## Tome B through Chapter 35

11 December 2026 UTC. SERIES_BOOK_VI_C2. State recorded {now}. The 4,623 index rows comprise **{done:,} decisions, {len(op)} open or partially resolved and {len(pending):,} awaiting examination**. Of the 106 corrected ideas {an} have placements. The continuation has added 362 decisions since checkpoint 41. The separate 6,022-entry Tome A remains unopened.

Since point 01 there are 122 more decisions. Of these, 112 are proved at the recorded scope and ten reject the original formulation or an overstrong reading, including both members of four claim and item pairs. These are rows, not distinct theorems. Chapter 34 covers 37 entries on choices, 33 on reflection and 29 further entries on restriction. Chapter 35 covers 23 finite-model entries. Four further overlaps keep their earlier placements, with new checks. Ideas D36, R25 and R27 are placed. Each printed statement and its event record are separate from the index count.

There are {len(ti):,} numbered statements, {len(ev):,} events, {len(pr):,} provenance rows, {len(lit)} references and {len(links)} results links. There are 15 new numbered results in Chapter 34 and eleven in Chapter 35. The official checker returns “{gate}”. Current queues and decisions are in records/C2_production35b. Its AWAITING.tsv and IDEAS_PENDING.tsv identify every outstanding placement. The 13 open problems remain separately listed in OPEN.tsv and records/C2_OPEN_CROSSCHECK.md. The full proofread, whole-volume referee pass and retrospective method review remain incomplete. The first fresh movement review falls at 16:01:05 UTC.

### Messages and provenance

C2 message 001 of 13:39 UTC is in force. See records/C2_METHOD_1 for 58 retrospective human method comparisons at 36 labels and the 25 separate project comparisons for Chapters 31–33. The sites include the graph argument for local objects, the Magnus and Fox methods and the arguments with symmetric weights. The correction in the earlier finite-model chapter credits Kahle and Erman–Yang. The review through Chapter 30 and the remaining sites of Chapters 31–33 still require follow-up. Earlier messages 001–013 of the predecessor remain in force, including use of the corrected French corpus and of the amended closing quotation.

The printed statement census has tier (a) {ct['a']}, (b) {ct['b']}, (c) {ct['c']}, (d) {ct['d']}. There are {len(mc)} human proof-method comparison records across {len(set(x['label']for x in mc))} labels. Distinct proofs and different precedents can share a label. There is no tier-(c) entry and consequently no tier-(c) search to list. No tier-(c) entry is stated in a human text held or accessible here. No entry relies on AI material for its human provenance. Earlier AI work is credited separately for the contributions it makes. This census covers the printed results, not an audit of unexamined rows. This run's project attribution is GPT-6 Astra (OpenAI), ChatGPT Pro mode as given in the commission. The interface does not independently certify the service setting. Workers here are AI workers of the same model. No human review or proof-assistant validation is claimed.
"""
checks="""## Build and inspection

| Stage | Edition | Pages | Line ends | Right edge in pt | Maximum in pt | Beyond 4 pt |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
"""+production+'\n\n'+msg+"""

The editions at 35 and 35b have zero overfull boxes and zero missing glyphs before and after the last changes. There are no undefined citations or references in the two settled pairs. Earlier pass 14 exhausted the letter suffixes for a group of same-year online citations. The Stacks citation records its access date. The interrupted reader build was recovered from intact auxiliary data before the paired builds. The reader's two isolated commas on printed p.537 now belong to their diagrams. The two-line ending of 35.11 at stage 35 led to placing the entire lemma on the final page and spelling out the infinite CW case. The final changes also identify Zhang's finite-products lemma, separate Groth 1.34 and 1.36, point to the shared fork and clarify inherited model credits. See build/C2 and records/C2_production35, C2_production35b, including the page-by-page edge tables and the visual records. The 32 and 33 stage images and superseded PDFs remain in SERIES_BOOK_VI_C2_checkpoint_01.zip. The 35 and 35b images and PDFs first occur in SERIES_BOOK_VI_C2_checkpoint_02.zip.
"""
errors="""## Corrections and decisive tests

* At XII, pp.191–226 the comparison with a fixed replacement contracts the nerve. It does not give filteredness. The two vertical evaluations cannot be equalized without killing a nontrivial loop. The one-object monoidal example requires an abelian group. The C₂ test succeeds and S₃ has 648 failed interchange equations. In the insertion calculation three two-letter and three one-letter positions account for the six equalities. The parity test passes 12,325 changes and fails 6,084 of them on the retract. The parallel-edge comparison distinguishes raw pullback at a given base from all further changes. See C2_MC/MAPPING.tsv and COMPARISON.md and the nine transcription flags for 157-3.
* On VI, pp.90–119, equality after localization follows on fibrant objects by full faithfulness. Agreement of the markings matters. The finite-poset trials have 2,242 failures after dropping it. A two-object discrete base disproves the proposed failure over every non-point base. At pp.120 and 127 the perfect replacement computes the restriction of the reflection. Restricting the unreplaced arrow diagram to the opposite endpoint detects the difference. See C2_SA_NEXT.
* The fork with a vertical contraction distinguishes the total from the fine test. All 1,789 small monotone base changes tested preserve that contraction. The outgoing comma at the other source changes from empty to a point. R25 gives a two-point limit against a one-point strict-fibre limit. R27 checks all 1,296 pairs in each comma for S₃. Doubling on C₄ leaves two components with stabilizer of order two.
* The general Der 2 assertion on VI, p.130, already withdrawn to a question, is false even with strong saturation. A three-letter forward word has invertible components. All reverse words in the nth factor have length at least n, impossible for a single word on the countable product. Both constructions and their independent checks occur in C2_RESTRICTION/second and C2_SA_NEXT. The odd test through 19 includes 15,070 triples. Inverting the wrong class lowers the reverse distance to at most two. The separate cone calculation verifies the even case through 200.
* At pp.134–147 the counit inverts the comparison over the original base. Pulling its denominator back at zero first can give empty to point. The second triangle uses a fibred representative. At pp.151–155 the end inclusions have empty raw product while replacement of the terminal one makes the product a point. The corrected operation with a fixed raw factor remains well defined. These corrections distinguish earlier repaired summaries from the original assertions.
* FINMON 592.87 and 592.500 give the tree count and the sharp five-arrow bound for the two-petal rose. Support cycles satisfy the lower bound 2d²−1 for nonzero degree d. For B-01005 the supplied redirect target is absent from the B library index. The linked survivor 608.5 was read, with the redirect and hashes in C2_FINMON_1/LIBRARY_VERIFIED.tsv. Finite corners are part of the FINMON convention. For a trivial right monoid, a trivially acting infinite cyclic left monoid and a two-element set, collapse misses a rational degree-two generator. Lemma 35.9 computes the general cokernel. The decision is positive at the original finite scope. The literal unrestricted interpretation is refuted separately.
"""
late="""### Incoming C2 messages 002, 003 and 004

* 002 entered the plan on 11 December. Follow the effect of each error or provenance finding through dependent conclusions. The first ten new dependency checks and 58 site reviews are recorded in C2_LATE/FOLLOW_THROUGH.tsv and CHECK_EVENTS.tsv. Related detailed comparisons and scope limits are in C2_METHOD_1, C2_R2527, C2_MC, C2_SA_NEXT, C2_FINMON_1 and C2_RESTRICTION. Earlier portions still require systematic retrospective review.
* 003 and 004 received in the second checkpoint poll. Both named archives retrieved. All fourteen exported document versions were hashed. The two late inventories contain the same 263 source IDs. In each, 215 overlap current decisions and 48 remain undecided here. All thirteen questions in the closing record §6 match the open register by key. B-01898 and B-00430 are separate cautions following the list. No unaudited decision has been transferred. See C2_LATE/DOCUMENTS.tsv, CROSSWALK.tsv and OPEN_MATCH.tsv.
* Both versions of the inherited chapter contain 78 numbered statements. The material here is distributed between Chapters 32 and 33. Four further labels require proof and source checks, ce:rc48-mathew, thm:rc48-orbits, cor:rc48-covers, cor:rc48-unit. A separate statement-first reconstruction and a literature comparison have begun. The choices, Serre and grid passages, the changes within existing arguments and the computations of the two registers are also queued. Checkpoints 47 and 48 of the predecessor were reports without a ZIP. The handover is evidence of work, not a certificate. Keep B-03002, B-02536 and B-02991 with the independent C2 checks.
"""
progress+='\n'+late
where='records/C2_production35b/'
signed='signed' if ready else 'in progress'
extra="""The reader inspection also flags capitalization in two bibliography entries. The historical Fable reference retains the qualification about which records actually report effort. Standardize its phrasing in the next source pass. These are editorial items. See the two VISUAL records.
"""
pre(B/'REPORT.md','INCOMPLETE\n\n# Book VI · continuation 02\n\n'+progress+'\n'+checks+'\n'+extra+'\n'+errors)
for p in (B/'PROGRESS_LEDGER.md',R/'PROGRESS_LEDGER.md'):
 post(p,progress+'\nThe disk and memory observations for each heavy operation are in TOME_VI_B/records/C2_RESOURCES.log, incorporated in this ledger. First review images retained in 01. Current two rounds in 02.')
post(B/'records/HOW_THE_RUN_WORKED.md',progress+'\n'+checks)
post(B/'OPEN_DECISIONS.md',errors+'\n'+late)
post(B/'TOME_PLAN.md','## Continuation 02\n\nFinish the incoming source reconciliation now. Independent reconstruction and exact source checks precede decisions. Then integrate the remaining relative theory examples D35 and D37–40, continue the remaining SA32, FINMON, editors’ answers and smaller groups, pursue the open problems and complete the proof-site review. Tome A waits for the unchanged checker to print complete.\n\n'+late)
post(B/'BUILD.md','## Continuation 02\n\nUse the restored run with the workspace convention above. This state already includes migrations c2_finish35, c2_metadata35, c2_follow_findings and c2_35b. Do not apply them twice. The current settled pair came from passes 23 and 24 on the bibliography updated after 20. For a fresh run use fresh pass names with c2_build.sh, including bib and two subsequent LaTeX passes. The expected link count for c2_done.sh is 461. Re-fetch the two late ZIPs named in C2_LATE/DOCUMENTS.tsv to input/ from the C2 inbox. Extract each separately, retaining its txt and epub subdirectories. The working file names in the two txt directories are disjoint. The temporary working alias input/new/txt is their union.')
post(R/'README.md','## C2 point 02 · INCOMPLETE\n\nBoth current PDFs are in TOME_VI_B, as are the TeX and documentation. See REPORT.md, records/C2_production35b, records/C2_LATE and SERIES_BOOK_VI_C2_checkpoint_02_out.md. Old reports are historical. Concatenate all parts of this point in numeric order before extraction. The current point does not depend on an older ZIP for its working source. The first stage 32 and 33 images are in C2 point 01.')
out='# SERIES_BOOK_VI_C2 · point 02 · 11 December 2026\n\nINCOMPLETE\n\n'+progress+'\n'+errors+"""
## Dependency findings from 002

"""
for x in read(A/'C2_LATE/FOLLOW_THROUGH.tsv')[:10]:out+='- '+x['statement_id']+' · '+x['outcome'].replace('C2 002. ','')+'\n'
out+="""
The 58 site comparisons sharpen attributions and delimit what the precedents prove. See METHOD_CREDITS.tsv, the two C2_METHOD_1 patches and FOLLOW_THROUGH.tsv for the methods and consequences. No priority is inferred from a method comparison. Direct human proofs or ingredients are distinct from statements assembled in the book. Proof-site retrofits outside this coverage are still pending.

## Source requests

Both late exports arrived. For F.14 a result controlling images of the continuum-sized tower in sec:pof-open would move the question. Exact original SA32 mathematical_checks.md and seventh_checks.py and the frozen power.tex beginning bff40e78 remain useful for binary comparisons. The three previously requested source files for Jech chapter 11, Kallel–Karoui article d-nb.info/1328192814/34 and Hochster L10.18.pdf are still useful. No request suspends work.

## New decisions by source ID

See records/C2_production35b/DECISIONS.tsv for the statements and row-specific checks. Each paired original and corrected item retains its own key.
"""
for status in sorted(set(x['status']for x in changes)):
 out+='\n### '+status+'\n\n'
 for x in changes:
  if x['status']==status:out+='- '+x['source_id']+' · '+x['row_id']+' · '+x['printed_label']+(' · '+x['reason'] if status.startswith('false')else '')+'\n'
out+='\n## Ideas placed\n\n'+', '.join(x['source_id']+' at '+x['printed_label']for x in act)+'.\n'
out+='\n## Printed results\n\n'+', '.join(x['printed_label']for x in inv if x['row_id'].startswith(('B-PRINTED-C2-34-','B-PRINTED-C2-35-')))+'.\n'
(R/'SERIES_BOOK_VI_C2_checkpoint_02_out.md').write_text(out)
print(now,done,gate,ct,'refs',len(lit),'links',len(links),'review',signed,'builds',len(t))
