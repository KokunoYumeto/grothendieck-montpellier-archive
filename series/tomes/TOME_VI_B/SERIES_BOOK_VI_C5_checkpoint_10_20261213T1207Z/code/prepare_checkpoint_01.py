from pathlib import Path
import csv,json,hashlib,shutil,zipfile,datetime
root=Path('/tmp/SERIES_BOOK_VI/deliverables/SERIES_BOOK_VI'); b=root/'TOME_VI_B'; work=Path('/workspace/scratch/09f3b1492ff9/work')
now=datetime.datetime.now(datetime.timezone.utc).isoformat(); counts=json.loads((b/'records/EXCISION_ADMISSION_COUNTS.json').read_text())
rows=list(csv.DictReader((b/'INVENTORY.tsv').open(),delimiter='\t')); resolved=[r for r in rows if r['source']=='index' and r['status']]
printed=[r for r in rows if r['source']!='index' and r['printed_label']!='not printed' and r['status']]
# Preserve all authored work and working records; never the fetched human sources or their extracts.
for sub in ['primary_sources','alpoge','supplementary','localizers_next','derivator_axioms_next']:
    src=work/sub; dest=b/'records'/'work_in_progress'/sub
    for p in src.rglob('*'):
        if not p.is_file() or 'source_inspection' in p.parts or '_check' in p.parts: continue
        if p.suffix.lower() not in {'.py','.md','.tsv','.json','.tex','.bib','.log','.aux','.out'}: continue
        if p.name.startswith('review_fragment') or p.name.startswith('interval_generation_preview'): continue
        q=dest/p.relative_to(src);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
for p in work.glob('*'):
    if p.is_file() and p.suffix in {'.json','.md','.tsv','.py'}:
        q=b/'records'/'work_in_progress'/p.name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
shutil.copy2(work/'primary_sources/CHAPTER1_GATE_REVIEW.md',b/'records/CHAPTER1_GATE_REVIEW.md')
shutil.copy2(work/'primary_sources/CHAPTER1_NEAREST_SEARCH.json',b/'records/CHAPTER1_NEAREST_SEARCH.json')
tiers=[]
for r in printed:
    label=r['printed_label']; a=label in {'prop:four-object-sphere','prop:terminal-total-asphericity'}
    tiers.append({'printed_label':label,'tier':'a' if a else 'd','scope':'current printed statement only','human_inputs_access':'a: openly accessible manuscript/editor edition, Hatcher, Groth or Thomason, at the individually recorded loci','basis':'Human statement inspected at its locus' if a else 'Compound or corrected finite statement assembled here from precisely cited human results; no exact whole-source proof claimed','search_record':'records/primary_sources/source_review.md; records/CHAPTER1_NEAREST_SEARCH.json; supplementary source-locator records'})
with (b/'SOURCE_TIERS.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(tiers[0]),delimiter='\t');w.writeheader();w.writerows(tiers)
actual={t:sum(r['tier']==t for r in tiers) for t in ['a','b','c','d']}
# Rendering receipt covers the actual views by the main worker; no blanket claim over every page.
(b/'records/VISUAL_REVIEW.md').write_text('''# Typeset review at checkpoint 01

The main worker rendered both 18-page PDFs. It inspected the previous successful CC0 physical pages 2, 8 and 16, and the final reader physical pages 5 and 8. The images were legible, with no clipping or collisions. The earlier section-number defect (1.0.x) was corrected by adding an explicit section heading. Current log audit: zero overfull boxes, zero missing characters, zero undefined references, in each edition. Earlier CC0 log: one overfull line of 3.37242 pt; fixed by rewriting the scope paragraph, with zero remaining. Four large combined contact-sheet views were truncated by context handling and are not counted as inspected. A wider final sample, including the two human-text panels, remains pending; these PDFs are working checkpoint editions, not a fully admitted chapter.
''')
(b/'REPORT.md').write_text(f'''INCOMPLETE

# Book VI, Tome B — checkpoint 01 report

State at {now}. The work continues after this checkpoint. The full-volume completion script prints `not complete: 8 problems`; its complete output is `build/COMPLETION_CHECK.txt`. Tome A has not been opened or unpacked.

## Mathematical state

The inventory contains {counts['inventory_rows']} rows: 4,623 indexed entries, 75 relevant draft ideas, and 18 consolidated printed statements. Exactly 24 indexed rows have a scoped decision: 17 mathematical entries and 7 reading records. The 18 printed statements do not count as 18 additional indexed entries. A further 23 candidate entries have documented partial coverage and 11 inspected candidate scopes remain uncovered. These partial rows retain undecided status; unexamined rows are not relabelled open or rejected. No full-tome reading or full-tome check is claimed.

The first chapter proves forward sieve gluing, the homological cube implications, finite failures of reverse excision (including finite-poset/Dwyer forms), the four-object sphere and six-object pushout, one explicit grid noncofibration, and the failure of the proposed total-asphericity repair. The topology is grounded in Hatcher, Grothendieck and Thomason. No priority claim is made. Independent AI re-proofs and exact finite computations are recorded separately from human provenance.

## Typesetting and admission

Both LuaLaTeX editions build successfully to 18 pages. The initial CC0 build had one 3.37242 pt overflow. Current logs have zero overfull boxes, zero missing characters and zero undefined references in both editions. A limited rendered-page inspection is recorded in `records/VISUAL_REVIEW.md`. Full chapter admission is still conditional on consolidated provenance, gate and library-link ledgers, an abstract, quote review, and the final visual sample. The current PDFs are working editions.

## Source tiers

Census unit: the 18 current printed statements. Tier (a): {actual['a']}; (b): {actual['b']}; (c): {actual['c']}; (d): {actual['d']}. All human inputs to tier-(d) assemblies are openly accessible and have per-locus reading records. There are no tier-(c) entries, so no model-memory-only search remains to report. No entry classified here rests on AI material as its human provenance; earlier AI contributions are separately credited. This is a census of the printed material, not of the thousands of pending entries.

## Inputs and next work

All three initially unavailable attachments were recovered from the specified Drive source folder. The two tome ZIPs match their manifest hashes; the Connes archive was recovered and hashed but is absent from the older manifest. Tome A remains opaque. The supplied prompt supersedes the older prompt manifest entry. The B source census verifies 4,623 EIDs, 730 integration rows, 161 supplementary DER files and 20 inherited open records.

The next derivator-axiom and interval-generation sections are drafts in the records, with review limits stated explicitly. They have not been admitted to the book or counted as resolved inventory rows. The strict bifibration and reversible-localizer questions remain under investigation. The arithmetic package has been audited as an attributed external statement package, not mistaken for complete Lean proofs.

No incoming telegrams were present at the start or at the pre-checkpoint listing. The outgoing checkpoint message lists the exact resolved EIDs and corrections. The first formal progress review remains due about three hours after commencement; this checkpoint is not that review.
''')
(root/'PROGRESS_LEDGER.md').write_text(f'''# Progress ledger

## Initial state — 10 December 2026

Active tome: TOME_VI_B. Work began about 00:45–00:49 UTC. The final objective remains complete treatment of B, then A. The exact source census is 4,623 indexed entries, 75 B-relevant draft ideas, 730 integration rows, and 20 inherited open records. Retrieval, source checking, provenance, builds and packaging alone are not mathematical movement.

## Checkpoint 01 — {now}

Mathematical movement: 24 indexed entries now have decisions at their stated scopes (17 mathematical; 7 reading records), supported by the exact inventory and admission records. One coherent 18-statement chapter has been written; its final admission conditions remain open. No main open problem is claimed solved or reduced merely by this packaging. The 23 partially covered candidate scopes and 11 uncovered inspected candidate scopes retain their exact unresolved components. The remaining pending rows remain pending.

Current strongest proved content: forward sieve gluing and homological cube implications; finite failure of reverse excision; Dwyer-poset realization; four-object sphere and six-object pushout; the specified 25-object grid; the ordinary-final-target characterization and counterexample to total-asphericity gluing. The broad strict bifibration and reversible-localizer questions are unchanged at this checkpoint.

First formal progress review: about 03:45–03:49 UTC (04:45–04:49 Europe/Berlin), then hourly, with the user's exact movement rule. No no-movement streak has yet begun. The 45-minute checkpoint clock runs independently; this first save is delayed several minutes by compilation and packaging. Next scheduled checkpoint is approximately 02:15–02:19 UTC.

Telegrams received: none. The designated folder was empty at the start and again before this checkpoint. Tome A has been retrieved and hashed only, never opened or unpacked.
''')
with (b/'OPEN_DECISIONS.md').open('a') as f:f.write(f'''\n## Update at checkpoint 01 — {now}\n\nOD-001 is resolved: the three missing inputs were recovered from the specified source folder, sizes and hashes in `records/work_in_progress/recovered_receipts.json`. The B/A hashes match the manifest; Connes is absent from that older manifest. The attached 112,911-byte prompt governs over the older manifest prompt entry. OD-002 is operationally resolved by the separate temporary filesystem; only this task's data were relocated. OD-004 is resolved by the actual census: 4,623 indexed entries, 730 integration rows and 20 open records. OD-006 remains no incoming messages at the pre-checkpoint listing.\n\n## OD-007 — compiler runtime\n\nThe installed LuaLaTeX lacked a working format and some dependencies. A private runtime was completed with official distribution packages, fonts and the unchanged public `archive_links.lua`. No supplied style or tool was modified. Third-party runtime bytes are excluded from the checkpoint. Reproduction instructions and build logs are retained.\n\n## OD-008 — pending means pending\n\nThe completion check correctly fails because 4,674 inventory rows still lack final statement-level decisions and the library-link ledger is not yet assembled. These cells have not been filled with invented verdicts to pass a gate. The chapter-level gate review is conditional; the full volume is explicitly incomplete.\n''')
with (b/'records/HOW_THE_RUN_WORKED.md').open('a') as f:f.write('''\n## First completed mathematical cluster\n\nThe reverse-excision investigation produced two independently constructed acyclic witnesses. The main printed construction is a 35-object category with 159 arrows; two terminal extensions give a 37-object counterexample. An independent worker used a different explicit simplicial complex and a nontrivial A5 connection. Exact nerve and Smith-form checks complement, rather than replace, the topological proofs. The later grid was checked by both a Dwyer-map argument and a direct nerve decomposition. Total asphericity was reduced to ordinary final targets, exposing the exact failure of a Kan-extension monomorphism; no homotopy-finality claim was substituted.\n\nThe supplementary reviewer compared 58 candidate EIDs to the exact printed statements, accepting only 17 mathematical and 7 reading-record scopes as complete, while recording partial and uncovered components. The two new sections are preserved as drafts with their review limits. All active workers used the same GPT-6 Astra family; their separate contexts supply independent checks only to the explicitly stated extent. No human peer review is claimed.\n''')
corrections='''1. XII Theorem 2's reverse sieve-excision assertion fails for ordinary weak equivalences: the 37-object double-cone construction has contractible two pieces and union but a connected acyclic, noncontractible intersection. Test: exact category/nerve chains plus a nontrivial A5 representation.
2. The stronger reverse cube clauses do not follow from valid forward Dwyer pushout preservation. The finite-poset construction survives the cSd² Dwyer replacement. Accessibility of the usual weak-equivalence class is not refuted by this example.
3. The four-object category is a 2-sphere, not a retract of a circle; the author already records this correction. Its two-cone pushout is a 3-sphere. Tests: explicit normalized boundary matrices, van Kampen and suspension.
4. The proposed retraction repair for total-asphericity gluing fails. The fork maps ordinary finally to that 2-sphere; the left Kan extension sends a two-element fibre to a singleton and fails to preserve the specified intersection. The author already withdrew the relevant argument; this checkpoint makes the obstruction explicit.
5. The supplied Lean package has 41 theorem declarations with 41 sorry placeholders. This observation limits what the files themselves certify, not the user-stipulated external theorems. Critical-line eigenvalues alone do not give a positive invariant Hermitian product: a nonzero nilpotent Jordan block is a counterexample.
'''
eids='\n'.join('- '+r['source_id']+' — '+r['status']+'; '+r['printed_label'] for r in resolved)
out=root/'SERIES_BOOK_VI_checkpoint_01_out.md'
out.write_text(f'''# SERIES_BOOK_VI — checkpoint 01\n\n{now}. Work continues on Tome B; Tome A remains unopened. No incoming numbered telegram was present in the designated folder.\n\n## State\n\n24 indexed entries decided: 17 mathematical and 7 reading records. 18 consolidated statements are printed in two 18-page working PDFs. The full completion gate fails as expected; final chapter-production records remain pending. The checkpoint includes the actual work, proofs, drafts, data, scripts and records, excluding unchanged inputs and fetched human sources.\n\n## Corrections and their tests\n\n{corrections}\n## Exact entries decided\n\n{eids}\n\nFull statements, scopes, checks and partial non-decisions are in INVENTORY.tsv and records/supplementary/admissions/FINAL_ADMISSION_DECISIONS.tsv.\n\n## Human-source test\n\nFor the 18 printed statements: tier (a) {actual['a']}, tier (b) {actual['b']}, tier (c) {actual['c']}, tier (d) {actual['d']}. There is no tier-(c) statement; consequently none is a human result mislabelled as model memory. No classified statement's human provenance rests on AI material. The pending inventory is not included in this completed-source census. The exact label census and bounded nearest-source searches accompany the checkpoint.\n\n## What would move an open item\n\nThe original definition of TC used for DER_LOCALIZERS:B1 would fix whether its proper-class assertion means weak cellular saturation or the double lifting orthogonal. A human source proving a simultaneous strict fibred and cofibred replacement with the exact transport conditions would move the shared PATHS:E.11 / BISITE:B.21 / RESIDUE:A.8 question. A proof or counterexample for the exact strict intermediate reversible localizer in REVLOC:D.3.2 would move that open gate. These requests do not suspend the work.\n''')
# Remove stale failed-build diagnostics from deliverable root, retain final logs and real failure narrative.
for name in ['missfont.log','build_cc0_first.stdout']:
    p=b/name
    if p.exists(): p.rename(b/'build'/name)
(root/'CHECKPOINT_MANIFEST.json').write_text(json.dumps({'checkpoint':1,'created_at_utc':now,'status':'INCOMPLETE; continuing','counts':counts,'tiers':actual,'entries':[]},indent=2))
manifest=json.loads((root/'CHECKPOINT_MANIFEST.json').read_text()); files=[]
for p in sorted(root.rglob('*')):
    if p.is_file() and p.name!='CHECKPOINT_MANIFEST.json' and '__pycache__' not in p.parts and 'preview' not in p.parts:
        files.append({'path':str(p.relative_to(root)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
manifest['entries']=files;(root/'CHECKPOINT_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
zip_path=Path('/tmp/SERIES_BOOK_VI/SERIES_BOOK_VI_checkpoint_01.zip')
with zipfile.ZipFile(zip_path,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for entry in files:z.write(root/entry['path'],str(Path('SERIES_BOOK_VI')/entry['path']))
    z.write(root/'CHECKPOINT_MANIFEST.json','SERIES_BOOK_VI/CHECKPOINT_MANIFEST.json')
print(json.dumps({'zip':str(zip_path),'bytes':zip_path.stat().st_size,'sha256':hashlib.sha256(zip_path.read_bytes()).hexdigest(),'files':len(files)+1,'resolved_index':len(resolved),'tiers':actual},indent=2))
