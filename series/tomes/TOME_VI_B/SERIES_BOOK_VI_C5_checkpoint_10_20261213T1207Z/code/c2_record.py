from c2_31 import *
R=Path('run');A=B/'records';D=A/'C2_production33';Q=A/'C2_production32'
inv,ev,pr,lit,ti=tables('INVENTORY','CHECK_EVENTS','PROVENANCE','LITERATURE','SOURCE_TIERS')
ts=[x for x in inv if x['source']=='index'];ideas=[x for x in inv if x['source']=='idea']
pending=[x for x in ts if not x['status']];op=[x for x in ts if x['status'].startswith('open')];done=4623-len(pending)-len(op)
assert len(ts)==4623 and len(ideas)==106 and len(ti)==1538
assert len(pending)==2481 and done==2129 and len(op)==13
write(D/'AWAITING.tsv',pending);write(D/'OPEN.tsv',op);write(D/'IDEAS_PENDING.tsv',[x for x in ideas if not x['status']])
eids={w['eid']for w in read(r/'MAPPING.tsv')+read(A/'C2_33/components/MAPPING.tsv')}
rowids={w['row_id']for w in read(s/'INVENTORY_candidate.tsv')}|{'B-02536','B-02991','B-03002'}
changes=[x for x in ts if x['source_id']in eids or x['row_id']in rowids]
assert len(changes)==240
write(D/'DECISIONS.tsv',changes)
t={}
for version,d in [(32,Q),(33,D)]:
 for member in ['TOME','TOME_WITH_HIS_TEXT']:
  file=d/(member+'.json')
  if not file.is_file():continue
  x=json.loads(file.read_text());assert x['sha256']==digest(d/(member+'.pdf'))
  if version==33:assert x['sha256']==digest(B/(member+'.pdf'))
  assert not any(x[n]for n in ['violations','missing_labels','bad_log','overfull'])
  t[(version,member)]=x
def replace(path,block):
 p=Path(path);old=p.read_text()if p.exists()else ''
 p.write_text(old.split('\n\n<!-- C2 01 -->')[0].rstrip()+'\n\n<!-- C2 01 -->\n\n'+block.strip()+'\n')
def pre(path,block):
 p=Path(path);old=p.read_text()if p.exists()else ''
 orig=old.split('<!-- C2 01 END -->\n\n')[-1]
 p.write_text(block.strip()+'\n\n<!-- C2 01 END -->\n\n'+orig)
production='\n'.join(f"| {n} | {k} | {v['pages']} | {v['lines']} | {v['edge']} | {v['maximum_end']:.3f} | 0 |" for (n,k),v in t.items())
ready=len(t)==4 and all((D/('VISUAL_'+k+'.md')).exists()for k in ('CC0','READER'))
msg='Visual receipts for both editions are filed with the build.' if ready else 'Consult the production folder for the visual receipts actually completed.'
progress=f"""## Continuation of checkpoint 41 · 11 December 2026

Restoration began 13:01:05 UTC. Record at {now}. SERIES_BOOK_VI_C2. Tome B has **{done} decisions, {len(op)} open or partly resolved, {len(pending)} still to examine** among 4,623. Ideas placed 33 of 106. Numbered statements {len(ti)}. Events {len(ev)}. Provenance rows {len(pr)}. References {len(lit)}. Results-library links 438. See records/C2_production33 for AWAITING.tsv, OPEN.tsv, IDEAS_PENDING.tsv, DECISIONS.tsv and the official check. C2_OPEN_CROSSCHECK.md distinguishes the 13 open questions and their reductions.

Movement since 41 is 22 decisions in Chapter 31, 195 in Chapter 32 including five nonmathematical classifications, 20 on RESIDUE C/D and three further SA32 matches. This gives 240 new decisions. Of 104 new numbered results, 20, 52 and 22 occur in Chapters 31–33 and ten in Chapter 29. F.14 remains among the original 13 open entries. D.9 gives an exact criterion by a family depending on the base and spectrum. Sufficiency of the prime-only condition for arbitrary theories remains separate.

The official checker concludes **not complete**. Six reports concern empty fields in the remaining index or idea rows. No quote candidates. No complete-volume proofread or final independent referee report. Tome A remains unopened. This is an integration record. Three hours on the continuation clock occurs at 16:01:05 UTC. The prior review 29 and later Google document notes remain historical.

### Incoming material

All 13 attachments arrived. Checkpoint 41 was verified before extraction with 71,856,031 bytes, SHA-256 2bfa2614d9360e28c70d21218907857bda106e369d7fe61cd4979b76d46d971f and 9,834 members. Resource measurements with times are in records/C2_RESOURCES.log. The 23 Google exports are accounted for in records/C2_32/READING.md and the separate C/D and F.14 proof records.

Earlier messages 001–011 retain the actions at 41, including the corrected slide reading. Messages 012 and 013 restrict French EGA to the reference corpus edition 2026-10-24-r20. The mixed folder in the B archive was skipped. No EGA quotation or mathematical dependence on the old wording was identified. The misleading EGA1 item is EGA II. The Epstein1966 landing page does not establish access to that paper. Neither supplied an authority.

The C2 inbox was empty at startup. **C2 message 001**, 13:39 UTC, received in the checkpoint poll, adds method attribution. It applies prospectively and requires a retrospective review of every chapter. METHOD_CREDITS.tsv separates methods from result tiers. Four method precedents are entered for review. The 33-chapter review and integration of all missing credits at their proofs are pending. No derivation from a human precedent is inferred from similarity.
"""
checks="""## Build and inspection

| Through | Edition | Pages | Line ends | Edge (pt) | Largest end (pt) | Beyond 4 pt |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
"""+production+'\n\n'+msg+"""

In Chapter 32 the initial trial exposed a joined control sequence. The two pass-2 builds had no overfull boxes but reader notes passed the right edge by more than 4 pt eleven times on pages 591, 613, 614 and 863. Internal block notes retain their manuscript locations. Pass 4 had 15 URL ends per edition over the rounded-edge limit by at most 0.021 pt. Disabling protrusion within the bibliography removed these. Chapter 33's initial CC0 pass had a 21.95522 pt overrun in the five-object display, now split. The first reader pass for this extension stopped after the source was edited during compilation. The notation row on disk has one alignment character. Compilation restarted on stable source. Passes and timings are retained in build/C2. The nested (F) equation tag is recognized in the corrected parser. Final logs have no overfull boxes, missing characters or undefined references. Bibliographic metadata notices and font slot notices remain. No tolerance was raised.

The visual reviews use all-page thumbnails and larger samples. They do not constitute a whole-volume proofread. At reader printed p.537 an isolated comma follows each retraction diagram. Both production folders are assigned to SERIES_BOOK_VI_C2_checkpoint_01. Abandoned intermediate passes have diagnostic records. Historical standalone previews remain in the original checkpoint.
"""
errors="""## Corrections, limitations and tests

* Chapter 31 retains the assembled source matching the archived proof. G.25 extends through line 371 with its table. See records/C2_31/COMPARISON.md for source differences and the eight rejected implications.
* Chapter 32 has 19 sections and 52 numbered statements. The interim counts of 17 and 46 are superseded. The source corrections, 71 keyed amendments and 29 line-portability warnings are identified in C2_BLIND31. B-02922 was checked against the wrong square. The integral comparison on p.147 tests a homotopy pushout. Corrected ms.10 and grid locators, compact CW and simplex references are in C2_32/READING.md. Five nonmathematical entries use indexed descriptions only.
* The unary example has its first obstruction in degree three. Unrestricted CW implications in the Kallel preprint are tested by telescopes and divisible torsion, with the finite assertion distinguished. The exact 33-arrow presentation and the terminal-presheaf case of the realization lemma were checked after exposure. No blind claim is made for those two checks.
* Chapter 33 supplies the missing bridge and the alternative rigidity and thick-subcategory proofs. The minimum requires equivalence in every slice. Three parallel arrows disprove the weaker summary with full faithfulness alone. The one-orbit reduction precedes the finite spectrum argument. The order of the rational proofs and circle cell heading were corrected. Normalized power.tex differs in digest from its freeze note. It was independently re-derived.
* Direct downloads for the Delft chapter and two web PDF readings gave no fresh binary digest. The source receipts distinguish indexed checks and hashed alternate versions. The commissioning attribution “GPT-6 Astra (OpenAI), ChatGPT Pro mode” is project-supplied. Runtime identity supports GPT-6 (OpenAI) in ChatGPT. The attribution query is in the outgoing note. No API effort setting is inferred.
"""
pre(B/'REPORT.md','INCOMPLETE\n\n# Book VI · continuation 01\n\n'+progress+'\n'+checks+'\n'+errors)
for path in (B/'PROGRESS_LEDGER.md',R/'PROGRESS_LEDGER.md'):replace(path,progress)
for path,block in [('records/HOW_THE_RUN_WORKED.md',progress+'\n'+checks),('OPEN_DECISIONS.md',errors),('TOME_PLAN.md','## Continuation 01\n\nChapters 31–33 cover pushouts, cocones, barycenters and slices. Chapter 29 incorporates orthogonality tests. Next compare XII with the printed slices, then RESIDUE, FINMON and remaining returns. Use records/C2_production33/AWAITING.tsv and IDEAS_PENDING.tsv. Continue the 13 gates. C2 message 001 requires method credit at every proof and the retrospective review of Chapters 1–33.'),('REFEREE.md','## Supplementary checks\n\nSee C2_BLIND31, C2_BLIND32, C2_BLIND33 and C2_F14 for proof-first derivations, exposure and disagreements. Same-model checks do not replace a fresh final reading.'),('GATES.md',checks)]:replace(B/path,block)
replace(B/'NOTATION.md',"""## Chapters 29 and 31–33

Source IDs correspond to labels in C2_31/MAPPING.tsv, C2_33/components/MAPPING.tsv and C2_production33/DECISIONS.tsv. In 29 H is mod-p Eilenberg–Mac Lane homology, DV is the finite dual, R is a spectrum in the ghost construction, and c is the cardinality of the continuum. The tower operator is one minus shift. In 31 the map from the three-input integral to the fourth vertex tests cocartesianness. In 32 R_n uses all selections, B_n denotes formal barycenters and J_n the symmetric join. The periodic resolution uses difference and norm, with vertical sign (−1)^p in column p. A denotes integral H₁ in the cover test. In 33 I_S denotes intrinsic objects, W_S^u universal weak arrows and W(k) the derived locally constant coefficient test. N_x denotes the strict fibre kernel. The two circle tests have differentials 2P−1 and 2−P related by inversion and a unit.""")
replace(B/'DECISIVE_STEPS.md',"""## Continuation 01 · tests of the new arguments

* 31. Change the shared vertex before pushing out. Removing intrinsic hypotheses permits the four-object failures. The seven-vertex set enumeration checks 49,312 cubes and 13,408 rectangles. Connected cyclic covers preserve components while changing the fibre. See C2_31/COMPARISON.md and C2_BLIND31.
* 32. Both cone relations leave a sphere. Deleting one kills its second Betti number. The unaugmented diamond has two paths. Augmentation identifies them. The three-point grid hypothesis fails at the first corner. The correct five vertices have neither extreme.
* The quadratic chain lift doubles to the specified square. Negating its first term fails the cycle test. Independent unit elimination in c2_nerve.py gives the same integral invariants as BigInt. Omitting a degree shift in chains.js breaks the boundary square. See C2_32/replay and C2_BLIND32 comparisons.
* The altered derivative fails 14,884 split tests. Duplicated relations force both sieve determinants to zero. Reversing multiplication fails five triples. Of 120 parameter calculations 75 reject omission of the index. Least-submodule tests include 480 controls. The endpoint construction tests 514,206 tuples. Conditional rank-two transfer needs an initial space. For composition the double of a disconnected restriction carries a circle retract, detected by suspension.
* 33. Full faithfulness reflects the meet congruence but does not create representatives. The five-object witness was checked on all 66 cospans. The fence argument uses a uniform distance bound per zigzag step. The kernel in degree two is tested by characters onto the Prüfer group. The pointed cofibres have a basepoint section. The regular prime-order cover passes the augmentation filtration while the cyclic differential has determinant of absolute value 2^d−1. Thick-subcategory reduction starts with one orbit. See C2_33/SUPPLEMENTS.md and C2_BLIND33.
* 29. Vanishing of both tower limits does not imply stabilization. Analytic separation concerns elements rather than codes. C2_F14/checks.txt records 114072 recurrence checks, 4956 zero sums, 476 units and 420 negative controls. The unrestricted equality is open.""")
out='# SERIES_BOOK_VI_C2 · point 01 · 11 December 2026\n\nINCOMPLETE\n\n'+progress+errors+"""
## Source requests

For F.14 the missing step is control of images in the continuum-sized tower, sec:pof-open. Original SA32 mathematical_checks.md and seventh_checks.py, frozen power.tex with digest beginning bff40e78, Jech chapter 11 from Delft, journal Kallel–Karoui at d-nb.info/1328192814/34 and Hochster L10.18.pdf would permit further binary checks. Please confirm the continuation credit at TOME.tex lines 46, 64–65 and the corresponding event rows.

## Decisions by ID

See DECISIONS.tsv for exact statements, tests and all anchors.
"""
for status in sorted(set(x['status']for x in changes)):
 out+='\n### '+status+'\n\n'
 for x in changes:
  if x['status']==status:out+='- '+x['source_id']+' · '+x['row_id']+' · '+x['printed_label']+(' · '+x['reason']if status.startswith('false')else '')+'\n'
out+='\n## New numbered results\n\n'+', '.join(x['printed_label']for x in inv if x['row_id'].startswith('B-PRINTED-C2-'))+'.\n'
(R/'SERIES_BOOK_VI_C2_checkpoint_01_out.md').write_text(out)
pre(R/'README.md','''# Book VI · continuation of checkpoint 41

INCOMPLETE. Begin with TOME_VI_B/REPORT.md and either TOME.pdf or TOME_WITH_HIS_TEXT.pdf. Prior records are historical. Concatenate numbered binary volumes in numerical order before extraction. Each part is at most 95 MiB.''')
replace(B/'BUILD.md','''## Current continuation

Use run/ for the extracted checkpoint, b as a symlink to run/TOME_VI_B, and copy b/code/measure.sh to the workspace root. Use input/B for the unpacked B package without obsolete EGA_FR. See records/C2_RUNTIME.md. The sources are integrated. Do not rerun migrations on this state. Run bash b/code/c2_build.sh 20 bib 21 22 on stable sources and repeat if required. The supplied input/B/tools/tome_done.py is the checker. The c2_done.sh wrapper accepts a records folder and expected link count 438.''')
write(B/'METHOD_CREDITS.tsv',[dict(label=l,precedent=k,locator=t,method=m,status='Precedent checked. Retrospective proof-site consistency review pending.')for l,k,t,m in [('thm:sa42-smash','Dold44','7.2, p.73 and §9 pp.75–76','Splitting by symmetric weight'),('prop:sa42-invisible','Bass44','Lemmas 1.1–1.2 pp.468–469','Successive multiplication direct system'),('prop:sa46-powers','Hochster46','Lecture of 18 October 2006, pp.1,4–5','Frobenius and bounds on generators'),('thm:rc42-finite','HopkinsSmith1998','Theorem 7 p.3','Thick subcategory reduction')]])
print(done,len(op),len(pending),len(changes),len(ev),len(lit),ready)
