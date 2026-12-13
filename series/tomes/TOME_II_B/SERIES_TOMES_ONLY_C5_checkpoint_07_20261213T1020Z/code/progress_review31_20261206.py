#!/usr/bin/env python3
"""Read every actual inventory state and distinguish mathematical movement from packaging."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,collections,resource
resource.setrlimit(resource.RLIMIT_AS,(192*1024*1024,192*1024*1024))
R=Path(__file__).resolve().parents[1];D=R/'records'
now=datetime.now(timezone.utc).isoformat();scheduled='2026-12-06T20:15:00+00:00'
assert now>=scheduled
prev=json.loads((D/'PROGRESS_REVIEW_30.json').read_text())
fields=['row_id','source','source_id','kind','place','printed_label','status']
def projection(p):
    with p.open(newline='') as f:return [{k:r[k] for k in fields} for r in csv.DictReader(f,delimiter='\t')]
def ident(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':h.hexdigest()}
rows=projection(R/'INVENTORY.tsv');old=projection(D/'PROGRESS_REVIEW_30_ALL_ROW_STATES_20261206.tsv')
by={r['row_id']:r for r in rows};oldby={r['row_id']:r for r in old}
assert len(by)==len(rows)==9764
idx=[r for r in rows if r['source']=='index'];oldidx=[r for r in old if r['source']=='index']
assert len(idx)==len({r['source_id'] for r in idx})==8436
assert [(r['row_id'],r['source_id']) for r in idx]==[(r['row_id'],r['source_id']) for r in oldidx]
changes=[{'row_id':k,'old':oldby.get(k),'current':by.get(k)} for k in sorted(oldby.keys()|by.keys()) if oldby.get(k)!=by.get(k)]
assert len(changes)==12
assert by['IDEA-3c42befe44a86eb6']['status'].startswith('partially placed;')
snapshot=D/'PROGRESS_REVIEW_31_ALL_ROW_STATES_20261206.tsv'
with snapshot.open('x',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
masters={}
for name in ['INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','LITERATURE.tsv']:
    item=ident(R/name)
    with (R/name).open(newline='') as f:item['rows']=sum(1 for _ in csv.DictReader(f,delimiter='\t'))
    masters[name]=item
apolar_path=D/'CH04_APOLAR_ROOT_ACCEPTANCE_AND_INTEGRATION_V1_20261206/ACCEPTANCE_AND_INSTALLATION_RECEIPT.json'
apolar=json.loads(apolar_path.read_text())
master_path=D/'CH04_QUATERNIONIC_APOLAR_MASTER_APPLICATION_V2_20261206/APPLICATION_RECEIPT.json'
master=json.loads(master_path.read_text())
visual_path=D/'CH04_QUATERNIONIC_PUBLIC_BUILD3_ACCEPTANCE_V2_20261206/VISUAL_AND_BUILD_ACCEPTANCE.json'
assert visual_path.is_file()
assert prev['actual_review_utc']<apolar['accepted_and_installed_utc']<master['completed_utc']<now
assert master['counts_after']['INVENTORY.tsv']==len(rows)
for item in master['after']:assert ident(R/item['path'])==item
movement=[{'kind':'required_original_open_statement_proved_and_placed','row_id':'SOURCE001-84bc78ee5ef0d733','source_id':by['SOURCE001-84bc78ee5ef0d733']['source_id'],'actual_acceptance_utc':apolar['accepted_and_installed_utc'],'scope':'Complete binary apolar counterexample from the definition, independent same-model derivation, exact integer and ordinary-differentiation controls, full public proof. This settles a required source statement; no claim of quaternionic realization is made.','acceptance_receipt':ident(apolar_path),'public_gate':ident(visual_path),'current_status':by['SOURCE001-84bc78ee5ef0d733']['status']},
 {'kind':'required_proofs_publicly_placed_with_scoped_current_inventory','actual_application_utc':master['completed_utc'],'scope':'Previously accepted full quaternionic theorem and five auxiliary proofs are printed, linked and fully checked in both editions. Four existing rows and eight added rows have exact scopes. This is completion of required tome placement, not a second newly proved theorem.','master_receipt':ident(master_path)}]
gates=dict(prev['current_required_gates'])
gates['chapter4_s2']='The all-weight quaternionic theorem, five auxiliaries and the apolar warning are printed, fully built, visually read and applied to the exact inventory. The compound IDEA remains partial. Remaining required application gate: establish trace-compatible j-fixed ambient algebraic classes for arbitrary ample and mixed classes on powers of axes, with ambient Hodge hypotheses explicit; handle nonambient surface directions by a proved actual quotient construction. No unconditional ambient Hodge premise is currently accepted merely from the determinant polynomial.'
gates['chapter4_s1']='The already applied35-existing-row/3-auxiliary surface reconstruction remains accepted at its exact scope. The larger IDX-07311 claim remains open. Its old references were mechanically updated after quaternionic insertion; that renumbering is not new mathematical movement.'
report={'review_number':31,'scheduled_utc':scheduled,'actual_review_utc':now,'delay_recorded':True,'delay_reason':'Finishing the actual scoped master transaction and verifying its readback; no review time or success was backdated.','current_filesystem_read':True,'original_index_rows':8436,'original_eids_preserved':8436,'current_inventory_rows':len(rows),'source_counts':dict(collections.Counter(r['source'] for r in rows)),'status_counts':dict(collections.Counter(r['status'] for r in rows)),'all_row_snapshot':ident(snapshot),'masters':masters,'comparison_to_actual_review30':{'changed_or_added_row_states':changes,'count':len(changes),'new_rows':sum(k not in oldby for k in by),'interpretation':'All twelve exact row changes are reported. Documentary reserialization and existing-proof renumbering are not represented as a new independent proof.'},'preceding_review':{'number':30,'actual_utc':prev['actual_review_utc'],'decision':prev['decision'],'consecutive_no_movement':prev['consecutive_no_movement']},'qualifying_movement':movement,'current_required_gates':gates,'excluded_from_progress':['Packaging, transport revisions, exact byte reconstruction and durable save','Runtime relocation and environment repair','Supporting finite controls without proof completion','Proposed geometric model lemmas not yet accepted or publicly placed'],'decision':'MOVEMENT','consecutive_no_movement':0,'admitted_chapters':[1,2,3],'sole_active_chapter':4,'chapter4_admitted':False,'tome_status':'INCOMPLETE','next_review_scheduled_utc':'2026-12-06T21:15:00+00:00','peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
out=D/'PROGRESS_REVIEW_31.json'
with out.open('x') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
para=f'''\n## Review31 — scheduled20:15 UTC; actually performed {now}\n\nMovement: yes. All {len(rows):,} actual inventory rows and all8,436 original EIDs were read;12 row states changed, including8 explicit additions. The required binary apolar warning has a complete checked proof and is publicly placed, with separate same-model derivation and two exact controls. The quaternionic theorem and its auxiliaries have completed source placement, both builds, visual reading and scoped master application. The earlier theorem acceptance is not counted twice as a new proof. Packaging and environment work are excluded. Remaining geometric application gates and every other Chapter4 gate remain explicit in records/PROGRESS_REVIEW_31.json. Consecutive reviews without movement:0. Next review21:15 UTC. Chapter4 remains the sole active, unadmitted chapter; the tome is INCOMPLETE. The actual late review time is recorded without backdating.\n'''
for name in ['PROGRESS_LEDGER.md','REPORT.md']:
    with (R/name).open('a') as f:f.write(para)
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
print(json.dumps({'actual_utc':now,'review':ident(out),'snapshot':ident(snapshot),'rows':len(rows),'original_eids':len(idx),'changed_states':len(changes),'decision':'MOVEMENT','consecutive_no_movement':0},indent=2))
