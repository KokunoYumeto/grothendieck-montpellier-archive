"""Scheduled checkpoint 04, including the first formal movement review.

Run once. The ZIP is created exclusively and prior checkpoints are immutable.
"""
from pathlib import Path
import csv, datetime, hashlib, json, os, re, shutil, subprocess, sys, zipfile
import fitz

b=Path(__file__).resolve().parents[1]
root=b.parent
work=Path('/workspace/scratch/09f3b1492ff9/work')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root'
zpath=Path('/tmp/SERIES_BOOK_VI/SERIES_BOOK_VI_checkpoint_04.zip')
assert not zpath.exists(), 'Immutable checkpoint already exists'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def tab(p): return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rows):
    tmp=p.with_suffix(p.suffix+'.tmp')
    with tmp.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t')
        w.writeheader();w.writerows(rows)
    tmp.replace(p)
def append(p,t):
    with p.open('a') as f: f.write(t)
def js(p,d): p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')

audit=json.loads((b/'build/BUILD_AUDIT.json').read_text())
assert audit['build_success'] and audit['typesetting_log_gate']
pages={n:len(fitz.open(b/(n+'.pdf'))) for n in ['TOME','TOME_WITH_HIS_TEXT']}
assert pages=={'TOME':87,'TOME_WITH_HIS_TEXT':88}
for n in pages: assert sha(b/(n+'.pdf'))==audit['final'][n]['pdf_sha256']
labels=['prop:specified-span-totalizations','prop:four-reverse-axioms','prop:derivator-mate-orientation-control']
admission={'at_utc':now,'scope':'Two new Chapter5 statements and the expanded existing Proposition2.8 only',
 'reviewer':who,'printed_labels':labels,'pages':pages,
 'actual_visual_sample':{'TOME':[24,25,79,80,81],'TOME_WITH_HIS_TEXT':[81]},
 'visual_result':'All six current rasters actually inspected: no clipping, collisions, missing content or illegible formulas.',
 'mathematical_reviews':['records/span_axioms/ROOT_REVIEW.md','records/derivator_basechange_delta/INDEPENDENT_DELTA_REVIEW.md'],
 'pdf_sha256':{k:v['pdf_sha256'] for k,v in audit['final'].items()},
 'ready_to_post':False,'complete_tome':False}
js(b/'records/SPAN_AND_BASECHANGE_DELTA_ADMISSION.json',admission)
append(b/'GATES.md',f'''
## Chapters 2 and 5 — exact span and base-change delta

{now}. This admission covers Propositions5.24–5.25 and the expanded
Proposition2.8 only. Existing whole-chapter admissions remain at their recorded
scopes. The span writer is supplementary_nul_continuation, reviewed by root.
The base-change writer is root, independently derived and reviewed by
derivator_primary_sources. All workers are GPT-6 Astra (OpenAI), ChatGPT Pro mode.

| Gate | Finding at this delta's scope |
|---|---|
|0. Human provenance|The actual cote105 scans052–053, XII75–78, XVI16–18 and the earlier homotopy-colimit sources underlie the span comparison. Groth's published Examples1.2(2), p319, and4.2(1), p355, supply the derived-complex examples. Exact local source reads and limits are retained. The crowded first cube glyph remains qualified; the next-page total-f corollary is explicit.|
|1. Use|Four named historical reverse axioms are identified with the proved cofiber criterion. Both unrestricted Kan base-change directions have explicit failures, including stable coefficients.|
|2. Idea|Opposition identifies the fibred and covariant span constructions. A sieve-cover Hom bijection gives the augmentation adjunction. A particular morphism of spans recovers reverse excision from the total-map cube. Empty comma categories produce both Kan failures.|
|3. Attacked step|The distinct reviews check all edge maps, tag changes, the total-map versus branch-map convention, the reverse cube, both mate directions, and nonzero-ring degree-zero cohomology. The alternative branch-map convention has an empty/point countercontrol.|
|4. Right statement|No accessibility is inserted into the historical equivalence. The base-change counterexamples require no strongness. No assertion about every pullback, the unresolved original Nul definition, or the zero-finite-stable-part question is inferred.|
|5. Nearest work|The actual manuscript formulations and Groth's pointwise Kan arguments are compared directly. These are explicit consolidations and corrected application statements; no priority claim is made. The distinct review records give the exact comparison scopes.|
|6. Reader use|Both new propositions and the complete expanded proof are printed with named hypotheses and labels. Working keys were removed from the mathematical prose. Both editions compile without overflow, missing glyphs or undefined references. All pages of the new proof delta were visually inspected, with hashes in the admission receipt.|
|7. Length|Two linked new propositions share the existing cofiber theorem; the two Kan failures remain one proposition. Existing proofs are referenced, not duplicated.|
|8. Reader cost|The delta decides four exact inherited span scopes and refutes the unrestricted base-change entry. It belongs in the consolidated reference tome. Whole-tome completion and human expert review are not claimed.|

This delta is admitted. The printed chapter counts are18,8,23,12,25.
''')
rows=tab(b/'INVENTORY.tsv')
for r in rows:
    if r['printed_label'] in labels or (r['source']=='index' and r['source_id'] in ['E:DER_LOCALIZERS:A1','E:DER_LOCALIZERS:A3','E:DER_LOCALIZERS:A5','E:DER_LOCALIZERS:A6','E:BISITE:F.3']):
        r['processing_state']='admitted at exact span/base-change delta scope '+now
write(b/'INVENTORY.tsv',rows)
append(b/'records/VISUAL_REVIEW.md',f'\n## Final checkpoint04 delta — {now}\n\nActual current raster inspection: CC0 physical24,25,79,80,81; reader81. No defects found in that sample. The full new span proof and full expanded2.8 proof are included. No whole-tome page-by-page audit is claimed. Exact PDF hashes: SPAN_AND_BASECHANGE_DELTA_ADMISSION.json.\n')

resolved=[r for r in rows if r['source']=='index' and r['status']]
printed=[r for r in rows if r['source'] not in ['index','idea'] and r['status'] and r['printed_label']!='not printed']
tiers=tab(b/'SOURCE_TIERS.tsv')
census={k:sum(r['tier']==k for r in tiers) for k in 'abcd'}
assert len(rows)==4784 and len(resolved)==51 and len(printed)==86 and sum(census.values())==86
source=tab(Path('/tmp/SERIES_BOOK_VI/source_b/index/ENTRIES_TOME.tsv'))
source_by={r['eid']:r for r in source}
snapshot=[]
for r in rows:
    original=source_by.get(r['source_id'],{})
    text=original.get('text','')
    match=re.search(r'\\begin\{[^}]+\}\{[^}]+\}\{([^}]+)\}',text)
    snapshot.append({'row_id':r['row_id'],'source':r['source'],'source_id':r['source_id'],
      'source_title':r['source_title'],'inherited_status_token':match.group(1) if match else '',
      'current_adjudication':r['status'] or 'unadjudicated',
      'processing_state':r['processing_state'],'printed_label':r['printed_label'],
      'reason_or_current_gate':r['reason'] or 'Awaiting exact statement-level examination; no mathematical open status inferred.',
      'review_at_utc':now})
write(b/'records/PROGRESS_REVIEW_01_ROW_STATES.tsv',snapshot)
gates=[
 {'question':'Full Tome B consolidation','gate':'4572 indexed entries and75 draft ideas still lack exact current adjudication. The unchanged checker is not complete.'},
 {'question':'Proper-class interval inclusion B1','gate':'Prove l(r(H)) contained in C intersect W for the full stated five-hypothesis scope. The admitted set-interval WFS does not settle this. A class-detected positive theorem and a non-set-reduction boundary are candidate WIP, not an admission of general B1.'},
 {'question':'Unrestricted strict-bifibration existence','gate':'For the actual free bifibration, the fundamental groupoid comparison is proved; the point candidate is simply connected. All-degree reduced integral acyclicity remains to prove. The rectangular-band case is unresolved. A cone criterion in WIP does not close that case.'},
 {'question':'Strict primary intermediate reversible localizer','gate':'Existence of W_0 strictly contained in W strictly contained in W_Z[1/p] remains open; finite primary additions force the endpoint.'},
 {'question':'Non-RT-fixed with nonzero stable part and no nonzero finite spectra','gate':'E:DER_LOCALIZERS:A3.decision remains open. The admitted sphere-null discrepancy contains a Moore spectrum and does not decide this stronger scope.'},
 {'question':'Exact countable enlargement A7','gate':'New candidate bounded-enlargement proof awaits independent full audit. No accessibility or exact countable formula is admitted from it yet.'},
 {'question':'Older REVLOC Nul convention','gate':'The old macro definition has not been recovered. The new explicitly defined Nul2 is not silently substituted.'},
]
review={'review_number':1,'at_utc':now,'elapsed_work':'about three hours','active_tome':'TOME_VI_B',
 'row_state_snapshot':'records/PROGRESS_REVIEW_01_ROW_STATES.tsv','all_current_rows_recorded':len(rows),
 'original_index_rows':4623,'original_draft_ideas':75,'current_exact_index_decisions':51,
 'chapter_movement':{'1':18,'2':8,'3':23,'4':12,'5':25},
 'movement':True,'basis':'Exact original-row decisions and five coherent written/admitted chapters since the initial baseline. Production, source reads, receipts and packaging are excluded from movement.',
 'consecutive_reviews_without_movement':0,'stop_current_tome':False,
 'next_formal_review_utc':'2026-12-10T04:46:00+00:00','main_question_gates':gates,
 'tome_a':'Retrieved and hashed only; not opened or unpacked.'}
js(b/'records/PROGRESS_REVIEW_01.json',review)
review_text=f'''\n## Formal progress review01 — {now}\n\nThe first three-hour review records all4784 current rows in records/PROGRESS_REVIEW_01_ROW_STATES.tsv, including every4623 indexed entry and75 draft ideas. Blank mathematical decisions remain unadjudicated. The inherited source status is kept apart from this run's adjudication. There are51 exact indexed decisions and five coherent written/admitted chapters (18,8,23,12,25 statements). This is movement under the user's corrected rule; source reads, provenance, builds and saves are excluded. No-movement streak:0. Continue Tome B; Tome A remains unopened. Next formal review: about04:46UTC.\n\n'''
review_text+='\n'.join('- '+q['question']+': '+q['gate'] for q in gates)+'\n'
append(b/'PROGRESS_LEDGER.md',review_text)
append(root/'PROGRESS_LEDGER.md',review_text)
js(b/'records/CHECKPOINT_04_TELEGRAM_CHECK.json',{'checked_at_utc':'2026-12-10T03:46:28+00:00','folder_id':'12thFbNURCjeg1hzRrtZCsmO5ml1zSsNR','files':[],'next_page_token':None,'result':'Complete empty listing returned before checkpoint preparation.'})

result=subprocess.run([sys.executable,'/tmp/SERIES_BOOK_VI/source_b/tools/tome_done.py','/tmp/SERIES_BOOK_VI/source_b'],cwd=b,capture_output=True,text=True)
completion=result.stdout+result.stderr
(b/'build/COMPLETION_CHECK.txt').write_text(completion)
status=completion.strip().splitlines()[-1]
state=f'51 indexed entries decided at exact scope;86 consolidated printed statements;87-page CC0 and88-page reader editions. Five chapters are admitted at their recorded scopes and deltas. Tome B remains incomplete; Tome A remains unopened. Unchanged completion checker: `{status}`.'
test=f'Human-source census of86 printed statements: (a){census["a"]}, (b){census["b"]}, (c){census["c"]}, (d){census["d"]}. No tier-(c) entry exists, so no statement in an available human text has been classified as model memory. No classified entry\'s human provenance rests on AI material. Earlier AI deductions are separately credited. Pending inventory entries are not silently included in this census.'
newids=['E:REVLOC:C.1','E:REVLOC:C.3','E:DER_LOCALIZERS:A1','E:DER_LOCALIZERS:A3','E:DER_LOCALIZERS:A5','E:DER_LOCALIZERS:A6','E:BISITE:F.3']
movement='\n'.join('- '+r['source_id']+': '+r['reason'] for r in resolved if r['source_id'] in newids)
assert sum(r['source_id'] in newids for r in resolved)==7
report=f'''INCOMPLETE

# Book VI, Tome B — checkpoint04

{now}

{state}

## Mathematical movement since checkpoint03

Seven additional original indexed decisions and twelve additional printed statements. Chapter3's complete23-statement scope is admitted. Chapter4's free-bifibration delta, Chapter5's sphere-nullity and span deltas, and the expanded base-change countercontrol are admitted.

{movement}

The free-bifibration localization computes the fundamental groupoid but does not establish integral acyclicity. Raw alternating comma constructions fail the required cartesian or cocartesian lifts. The unrestricted faithful-base-change assertion for the free bifibration has an explicit adjunction counterexample. None of these is recorded as a solution of the universal strict-bifibration existence problem.

The sphere-target test yields the explicit Nul2 reversible class, excludes RP2, and separates reversible closure from stable closure. Positive extended powers and finite loop-suspension converse are proved; the zeroth-power and infinite-loop converse readings have counterexamples. The two span totalizations are compared with all their maps, and the four historical reverse formulations are identified under the stated total-map convention. Both unrestricted Kan mate directions fail even for complexes over every nonzero ring.

## First formal movement review

Review01 was held at this checkpoint, about three hours after work began. Every inventory row has a state snapshot, with inherited status kept distinct from current adjudication. Mathematical movement is present; the consecutive no-movement count is0. Work continues on B. The complete strongest-gate list is in PROGRESS_REVIEW_01.json and PROGRESS_LEDGER.md. The next formal review is about04:46UTC.

## Verification and limits

Both editions compile with zero overfull boxes, missing characters and undefined references. Actual visual inspection covers every newly added proof page across the dated delta reviews; no whole-tome page-by-page audit is claimed. Distinct AI checks are not human expert review or formal verification. The exact countable enlargement, three further reversible corollaries, the proper-class detector boundary, the cone criterion and stable recollement are retained as WIP where not yet admitted. They do not inflate the current counts.

## Human-source test

{test}

## Remaining work

Most source entries still await exact adjudication. The proper-class inclusion, general strict-bifibration question, primary strict intermediate, stronger zero-finite stable-part separator and older Nul convention retain their separate gates. The telegram folder returned a complete empty listing immediately before preparation. This timed save is not a stopping point.
'''
(b/'REPORT.md').write_text(report)
(b/'README.md').write_text('# Book VI, Tome B\n\n'+state+'\n\nRead REPORT.md, INVENTORY.tsv, PROGRESS_LEDGER.md, GATES.md and the dated source/check records for the exact scopes. TOME.pdf is the CC0 edition; TOME_WITH_HIS_TEXT.pdf is the annotated reader edition. The unchanged supplied tools/styles are required to rebuild. Human-source PDF caches and the repaired private TeX runtime are not redistributed.\n')
append(b/'TOME_PLAN.md',f'\n## Checkpoint04 written scope — {now}\n\nFive admitted chapters at their recorded scopes:18excision,8Kan-extension,23interval,12strict-path,25reversible-primary statements. Total86. The main unresolved gates and all row states are recorded in formal review01. Work continues on the exact bounded enlargement, proper-class boundary and coherent recollement while the general bifibration acyclicity gate is attacked.\n')
append(b/'NEW_FINDINGS.md',f'\n## Admitted checkpoint04 additions — {now}\n\nThe current PDFs print the free-bifibration groupoid comparison and two countercontrols in Propositions4.10–4.12; the sphere-nullity separator, finite RP2 model, stable discrepancy and operation theorem in5.17–5.23; and the two exact historical span comparisons in5.24–5.25. Proposition2.8 now includes both Kan failures with stable coefficients. These are distinct from the unresolved general existence and zero-finite-stable-part questions. Exact source and review records accompany every statement.\n')
append(b/'DECISIVE_STEPS.md',f'\n## Exact source scopes closed by checkpoint04 — {now}\n\n'+movement+'\n\nThe four named reverse axioms now share a proved exact total-map formulation. The first formal review records real source-row and whole-chapter movement, with no-movement streak0. Proposed countable-enlargement and proper-class extensions remain candidates.\n')
append(b/'PROGRESS_LEDGER.md',f'\n## Scheduled checkpoint04 — {now}\n\n{state}\n\nSince checkpoint03:7 original indexed decisions and12 additional printed statements. The first formal review above counts only source-row and whole-chapter movement. All authored WIP is retained without promoting candidate conclusions.\n')
append(b/'REFEREE.md',f'\n## Current production boundary — {now}\n\nBoth current editions are clean at the log gate. Actual delta reviews are in the three dated admission receipts. Whole-tome expert/referee/newcomer reads are still pending. No human expert review is recorded.\n')
out=root/'SERIES_BOOK_VI_checkpoint_04_out.md'
out.write_text(f'''# SERIES_BOOK_VI — checkpoint04

{now}. Work continues on Tome B. Tome A remains unopened. No telegram was present.

## State and actual movement

{state}

Since checkpoint03:7 additional original indexed decisions and12 additional printed statements. The first formal three-hour review records movement, with consecutive no-movement count0; the next review is about04:46UTC. Every current row has a dated snapshot. Production and source checks are not counted as mathematical movement.

{movement}

## Human-source test

{test}

## Boundaries and continuation

The two editions compile cleanly and the final proof deltas were actually viewed. The sphere-null class separates unstable reversible closure from stable closure, but does not settle the stronger no-nonzero-finite-spectrum question. The genuine free-bifibration candidate has the required fundamental-group calculation; all-degree integral acyclicity, including the rectangular-band case, remains open. Proper-class inclusion and the strict primary intermediate retain their precise gates. Candidate countable-enlargement, proper-class-boundary, cone and recollement work is included as WIP. No candidate is counted as admitted. The full archive contains all authored proofs, data, scripts and records; human input/source caches and earlier ZIPs are excluded. Work resumes after this scheduled save.
''')

# Copy every authored WIP file, pruning source/input/runtime/preview caches.
excluded={'source_inspection','revloc_primary','recovered_originals','_check','__pycache__'}
copied=0
for current,dirs,files in os.walk(work,followlinks=True):
    dirs[:]=[d for d in dirs if d not in excluded and 'preview' not in d]
    for name in files:
        p=Path(current)/name
        if p.suffix.lower() not in {'.py','.md','.tsv','.json','.tex','.bib','.log','.aux','.out'}: continue
        if name=='DER_LOCALIZERS_paper.tex' or '_preview' in name or name.startswith('review_fragment'): continue
        q=b/'records/work_in_progress'/p.relative_to(work)
        q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q);copied+=1
manifest={'checkpoint':4,'created_at_utc':now,'status':'INCOMPLETE; continuing',
 'counts':{'inventory':len(rows),'indexed_decisions':51,'printed_statements':86,'pdf_pages':pages},
 'tiers':census,'completion_check':status,'formal_review':1,'no_movement_streak':0,'wip_files_copied':copied,'entries':[]}
for p in sorted(root.rglob('*')):
    if not p.is_file() or p.name=='CHECKPOINT_MANIFEST.json' or '__pycache__' in p.parts or any('preview' in x for x in p.parts): continue
    if p.suffix=='.zip': continue
    if re.fullmatch(r'SERIES_BOOK_VI_checkpoint_\d+_out\.md',p.name) and p!=out: continue
    manifest['entries'].append({'path':str(p.relative_to(root)),'bytes':p.stat().st_size,'sha256':sha(p)})
js(root/'CHECKPOINT_MANIFEST.json',manifest)
with zipfile.ZipFile(zpath,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for e in manifest['entries']: z.write(root/e['path'],'SERIES_BOOK_VI/'+e['path'])
    z.write(root/'CHECKPOINT_MANIFEST.json','SERIES_BOOK_VI/CHECKPOINT_MANIFEST.json')
print(json.dumps({'zip':str(zpath),'bytes':zpath.stat().st_size,'sha256':sha(zpath),'files':len(manifest['entries'])+1,'tiers':census,'completion':status,'out':str(out)},indent=2))
