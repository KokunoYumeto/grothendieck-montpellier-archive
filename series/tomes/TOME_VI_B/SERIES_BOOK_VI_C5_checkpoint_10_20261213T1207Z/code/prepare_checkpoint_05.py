"""Scheduled checkpoint 05. Run once after the forty-five-minute interval."""
from pathlib import Path
import csv, datetime, hashlib, json, os, re, shutil, subprocess, sys, zipfile
import fitz

b=Path(__file__).resolve().parents[1];root=b.parent
work=Path('/workspace/scratch/09f3b1492ff9/work')
pkg=Path('/tmp/SERIES_BOOK_VI/source_b')
now_dt=datetime.datetime.now(datetime.timezone.utc);now=now_dt.isoformat()
previous=json.loads((root/'CHECKPOINT_04_SAVE_RECEIPTS.json').read_text())
assert now_dt>=datetime.datetime.fromisoformat(previous['saved_at_utc'])+datetime.timedelta(minutes=45), 'Scheduled interval not reached'
zpath=Path('/tmp/SERIES_BOOK_VI/SERIES_BOOK_VI_checkpoint_05.zip')
assert not zpath.exists(), 'Immutable checkpoint already exists'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def tab(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def write(p,rows):
    tmp=p.with_suffix(p.suffix+'.tmp')
    with tmp.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
    tmp.replace(p)
def js(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def append(p,s):
    with p.open('a') as f:f.write(s)

audit=json.loads((b/'build/BUILD_AUDIT.json').read_text())
admission=json.loads((b/'records/CHECKPOINT_05_DELTA_ADMISSION.json').read_text())
assert audit['build_success'] and audit['typesetting_log_gate']
pages={stem:len(fitz.open(b/(stem+'.pdf'))) for stem in ('TOME','TOME_WITH_HIS_TEXT')}
for stem in pages:
    assert sha(b/(stem+'.pdf'))==audit['final'][stem]['pdf_sha256']==admission['final_pdf_sha256'][stem]
rows=tab(b/'INVENTORY.tsv')
resolved=[r for r in rows if r['source']=='index' and r['status']]
printed=[r for r in rows if r['source'] not in ('index','idea') and r['status'] and r['printed_label']!='not printed']
assert (len(rows),len(resolved),len(printed))==(4798,74,100)
tiers=tab(b/'SOURCE_TIERS.tsv');census={k:sum(r['tier']==k for r in tiers) for k in 'abcd'}
assert sum(census.values())==100 and census['c']==0
statuses=tab(b/'STATEMENT_STATUS.tsv');registry=tab(b/'RESULTS_REGISTRY.tsv')
assert len(statuses)==101 and len(registry)==11

# Update the existing result-number/page join from the actual final auxiliary file.
aux=(b/'TOME.aux').read_text()
label_data={m[1]:(m[2],m[3]) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}',aux)}
lib={r['eid']:r for r in tab(pkg/'index/LIBRARY.tsv')}
links=[]
for r in resolved:
    if r['source_id'] in lib and r['printed_label'] in label_data:
        num,page=label_data[r['printed_label']]
        links.append(dict(eid=r['source_id'],library_number=lib[r['source_id']]['library_number'],tome='TOME_VI_B',label=r['printed_label'],theorem_number=num,page=page))
write(b/'LIBRARY_LINKS.tsv',links)
for r in registry:
    source=lib.get(r['instance'],{})
    r['results_library_number']=source.get('library_number','No number assigned in the supplied library index')
    r['results_library_url']=source.get('url','No link assigned in the supplied library index')
write(b/'RESULTS_REGISTRY.tsv',registry)

checked=subprocess.run([sys.executable,str(pkg/'tools/tome_done.py'),str(pkg)],cwd=b,capture_output=True,text=True)
completion=checked.stdout+checked.stderr
(b/'build/COMPLETION_CHECK.txt').write_text(completion)
finish=completion.strip().splitlines()[-1]
assert finish!='complete'
state=f'74 original indexed entries have a current adjudication:73 decided and one precisely delimited open inclusion. There are100 numbered printed statements and11 additional full-scope routine corollaries in RESULTS_REGISTRY.tsv. The CC0 edition has{pages["TOME"]}pages and the reader edition{pages["TOME_WITH_HIS_TEXT"]}pages. Tome B remains incomplete; Tome A remains unopened. The unchanged checker reports `{finish}`.'
source_test=f'Human-source access census for100 numbered statements: (a){census["a"]}, (b){census["b"]}, (c){census["c"]}, (d){census["d"]}. There is no tier-(c) entry and therefore no such entry stated in an available human text. No admitted entry\'s human provenance rests on AI material. Human inputs lead; inherited and current AI contributions are separately credited. Unadjudicated source rows are not included in this census. The separate four-field origin/check registry is not inferred from access tiers.'
old=tab(b/'records/PROGRESS_REVIEW_01_ROW_STATES.tsv')
oldstatus={r['source_id']:r['current_adjudication'] for r in old if r['source']=='index'}
new=[r for r in resolved if oldstatus.get(r['source_id'])=='unadjudicated']
assert len(new)==23
movement='\n'.join('- '+r['source_id']+': '+r['reason'] for r in new)
report=f'''INCOMPLETE

# Book VI, Tome B — checkpoint05

{now}

{state}

## Mathematical changes since checkpoint04

Twenty-three original rows changed at their exact scopes:22 are decided and
one records the exact remaining proper-class inclusion. Fourteen numbered
statements were added. The current chapter counts are18,9,27,13,33.
The eleven registry corollaries have their full original statements,
complete arguments, named methods, component labels and distinct scope checks.

{movement}

## Production and editorial work

Both editions pass the final log gate with zero overfull boxes, missing glyphs,
or unresolved references. The fourteen-statement mathematical delta has full
source and distinct AI proof reviews. The dated admission receipt records
which actual page images were viewed, the final layout check and exact PDF
hashes. It does not claim a fresh whole-tome referee read.

The front matter now states the recurring methods with their human lineage
and linked instances. Every chapter names its methods at the opening. The
abstract has151words. STATEMENT_STATUS.tsv separates origin, statement
faithfulness, formal or AI check, and human expert review. The eleven routine
registry consequences have the same four independent fields. No human expert
review or proof-assistant certificate is recorded.

## Human-source test

{source_test}

## Remaining mathematical gates

The unrestricted five-hypothesis proper-class inclusion remains open in this
run. The positive detector theorem and the conditional obstruction to any
set of lifting generators do not decide it. The free bifibration has the
proved fundamental-groupoid comparison and a positive cone criterion, but
all-degree integral acyclicity over the full rectangular-band base remains
unresolved. The strict primary intermediate and the stronger stable-separation
question with no nonzero finite spectra remain separate. The old inherited
sphere-null convention has not been silently identified with the explicitly
defined class used here. Countable enlargement is proved for the primary
sphere-null intersection; accessibility of the full sphere-null class is not.

The next connected blocks on projection formulas and connective spectral
nullification are included as work in progress. Their existence as drafted
proofs is not an admission. Most of the original inventory still awaits full
statement-level treatment.

## Progress rule

The first formal review remains review01, with a no-movement streak of zero.
The next formal review is due about04:46UTC. This checkpoint is the scheduled
forty-five-minute save; it is not an extra formal review and not a stopping
point. Tome A has been retrieved and hashed only, without opening its contents.
'''
(b/'REPORT.md').write_text(report)
(b/'README.md').write_text('# Book VI, Tome B\n\n'+state+'\n\nTOME.pdf is the CC0 edition; TOME_WITH_HIS_TEXT.pdf is the annotated reader edition. REPORT.md explains the current scope and remaining gates. INVENTORY.tsv preserves all original entries. RESULTS_REGISTRY.tsv supplies routine full-scope corollaries. STATEMENT_STATUS.tsv and the source/proof records separate origin, source access, AI verification and human review. All source caches and the private repaired TeX runtime are excluded from redistribution.\n')
append(b/'PROGRESS_LEDGER.md',f'\n## Scheduled checkpoint05 — {now}\n\n{state}\n\nSince checkpoint04:23 exact original status changes and14 numbered statements. The Methods chapter, source/status registry, builds and save are editorial/production work, not mathematical movement. No formal review is conducted here; review02 remains due about04:46UTC.\n\n'+movement+'\n')
append(root/'PROGRESS_LEDGER.md',f'\n## Scheduled checkpoint05 — {now}\n\n{state}\n\nThe original-row delta is23. Continue Tome B; next formal review about04:46UTC.\n')
append(b/'NEW_FINDINGS.md',f'\n## Admitted checkpoint05 scope — {now}\n\nThe numbered additions are Theorem2.9, Statements3.24–3.27, Proposition4.13 and Statements5.26–5.33. They cover coherent recollement, proper-class detector/size boundaries, cone contraction, reversible minima and operations, bounded enlargement, countable primary sphere-null enlargement and explicit GEM suspension bounds. The eleven corollaries in RESULTS_REGISTRY.tsv are consequences of these methods at their complete original scopes. No new priority claim follows from this consolidation.\n')
append(b/'DECISIVE_STEPS.md',f'\n## Checkpoint05 exact source changes — {now}\n\n'+movement+'\n')
append(b/'REFEREE.md',f'\n## Checkpoint05 production boundary — {now}\n\nThe final PDF logs pass and the dated delta admission records actual image review. Four independent fields now describe every numbered statement and the printed open paragraph. Routine registry consequences have the same fields. No human expert review is recorded. The still incomplete whole tome has not received the final expert/referee/newcomer reads.\n')
append(b/'TOME_PLAN.md',f'\n## Checkpoint05 scope — {now}\n\nFive chapters contain18,9,27,13,33 numbered statements. Fourteen new statements and eleven exact routine corollaries are incorporated. Projection formulas and the deeper primary infinite-loop chain are next; they remain WIP until distinct proof/source and production reviews are complete.\n')
out=root/'SERIES_BOOK_VI_checkpoint_05_out.md'
out.write_text(f'''# SERIES_BOOK_VI — checkpoint05

{now}. Work continues on Tome B; Tome A remains unopened.

{state}

## Actual mathematical movement

Since checkpoint04,23 original rows changed status at their full scope:
22decisions and one precisely delimited open inclusion. Fourteen numbered
statements were added. The eleven routine consequences are recorded with
their full arguments in RESULTS_REGISTRY.tsv. The Methods part, four-field
status registry, typography, builds and saves are not counted as movement.

{movement}

## Human-source test

{source_test}

## Continuation

Both editions pass the log gate. Actual visual checks and exact hashes are
in CHECKPOINT_05_DELTA_ADMISSION.json. No human expert review is recorded.
The general proper-class inclusion, strict-bifibration acyclicity, strict
primary intermediate and stronger stable-separation question retain their
separate gates. New projection and spectral packets are saved as WIP.
The next formal movement review is about04:46UTC; this timed save is not
a stopping point. The archive includes all authored files and WIP, without
human input caches, runtime dependencies or previous checkpoint ZIPs.
''')

excluded={'source_inspection','revloc_primary','recovered_originals','_check','__pycache__'}
copied=0
for current,dirs,files in os.walk(work,followlinks=True):
    dirs[:]=[d for d in dirs if d not in excluded and 'preview' not in d]
    for name in files:
        p=Path(current)/name
        if p.suffix.lower() not in {'.py','.md','.tsv','.json','.tex','.bib','.log','.aux','.out'}:continue
        if name=='DER_LOCALIZERS_paper.tex' or '_preview' in name or name.startswith('review_fragment'):continue
        q=b/'records/work_in_progress'/p.relative_to(work)
        q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q);copied+=1
manifest={'checkpoint':5,'created_at_utc':now,'status':'INCOMPLETE; continuing','counts':{'inventory':len(rows),'indexed_current_statuses':74,'indexed_decisions':73,'indexed_open':1,'printed_statements':100,'routine_registry':11,'pdf_pages':pages},'tiers':census,'completion_check':finish,'formal_review':1,'no_movement_streak':0,'wip_files_copied':copied,'entries':[]}
for p in sorted(root.rglob('*')):
    if not p.is_file() or p.name=='CHECKPOINT_MANIFEST.json' or '__pycache__' in p.parts or any('preview' in x for x in p.parts):continue
    if p.suffix=='.zip':continue
    if re.fullmatch(r'SERIES_BOOK_VI_checkpoint_\d+_out\.md',p.name) and p!=out:continue
    manifest['entries'].append({'path':str(p.relative_to(root)),'bytes':p.stat().st_size,'sha256':sha(p)})
js(root/'CHECKPOINT_MANIFEST.json',manifest)
with zipfile.ZipFile(zpath,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for e in manifest['entries']:z.write(root/e['path'],'SERIES_BOOK_VI/'+e['path'])
    z.write(root/'CHECKPOINT_MANIFEST.json','SERIES_BOOK_VI/CHECKPOINT_MANIFEST.json')
print(json.dumps({'zip':str(zpath),'bytes':zpath.stat().st_size,'sha256':sha(zpath),'files':len(manifest['entries'])+1,'tiers':census,'completion':finish,'out':str(out)},indent=2))
