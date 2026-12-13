"""Actual all-row review; documentary/packaging changes do not count as movement."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,collections,resource
resource.setrlimit(resource.RLIMIT_AS,(192*1024*1024,192*1024*1024))
R=Path(__file__).resolve().parents[1];D=R/'records'
now=datetime.now(timezone.utc).isoformat();scheduled='2026-12-06T21:15:00+00:00'
assert now>=scheduled
prev=json.loads((D/'PROGRESS_REVIEW_31.json').read_text())
fields=['row_id','source','source_id','kind','place','printed_label','status']
def projection(p):
    with p.open(newline='') as f:return [{k:r[k] for k in fields} for r in csv.DictReader(f,delimiter='\t')]
def ident(p):
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':h}
rows=projection(R/'INVENTORY.tsv');old=projection(D/'PROGRESS_REVIEW_31_ALL_ROW_STATES_20261206.tsv')
by={r['row_id']:r for r in rows};oldby={r['row_id']:r for r in old}
assert len(by)==len(rows)==9764 and set(by)==set(oldby)
idx=[r for r in rows if r['source']=='index'];oldidx=[r for r in old if r['source']=='index']
assert len(idx)==len({r['source_id'] for r in idx})==8436
assert [(r['row_id'],r['source_id']) for r in idx]==[(r['row_id'],r['source_id']) for r in oldidx]
assert all(by[k]['status']==oldby[k]['status'] for k in by)
changes=[{'row_id':k,'old':oldby[k],'current':by[k]} for k in by if oldby[k]!=by[k]]
assert len(changes)==1 and changes[0]['row_id']=='IDEA-3c42befe44a86eb6'
snapshot=D/'PROGRESS_REVIEW_32_ALL_ROW_STATES_20261206.tsv'
with snapshot.open('x',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
masters={}
for name in ['INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','LITERATURE.tsv']:
    item=ident(R/name)
    with (R/name).open(newline='') as f:item['rows']=sum(1 for _ in csv.DictReader(f,delimiter='\t'))
    masters[name]=item
gates=dict(prev['current_required_gates'])
gates['chapter4_s2']='Required arbitrary-ample/mixed geometric applications on all powers of selected axes remain unadmitted. Root and separate same-model worker wrote complete proposed reconstructions before inherited target proofs; exposed audit accepts their mechanism relative to already accepted inputs. Root independent adverse controls, exact original-method/fault reconciliation, public proof placement and scoped table application remain. The known ambient input is now explicitly verified: MilneHTS2026 Theorem3.6 covers abelian ambient powers; this known source reopening is not separately counted as our new mathematical movement. The wider nonabelian formulation retains its hypothesis. The actual-model/positive-star-ratio route avoids assuming actual cycles are j-fixed.'
gates['telegram004']='New source integration metadata covers423 original Tome EIDs. Original attachments are being received and compared by EID without exposing unworked proof bodies. No automatic status or credit change; each changed decision must receive its own condition4 check. Receipt is post-CP26.'
report={'review_number':32,'scheduled_utc':scheduled,'actual_review_utc':now,'delay_recorded':True,
 'delay_reason':'Closing the actual CP26 replay/freeze and reading telegram004; no mathematical progress inferred from this work and no time backdated.',
 'current_filesystem_read':True,'original_index_rows':8436,'original_eids_preserved':8436,
 'current_inventory_rows':len(rows),'source_counts':dict(collections.Counter(r['source'] for r in rows)),
 'status_counts':dict(collections.Counter(r['status'] for r in rows)),'all_row_snapshot':ident(snapshot),'masters':masters,
 'comparison_to_actual_review31':{'changed_or_added_row_states':changes,'count':len(changes),'new_rows':0,
 'interpretation':'Only the compound IDEA print-anchor was normalized to a single existing section label; its partial status is unchanged. No mathematical status changed.'},
 'preceding_review':{'number':31,'actual_utc':prev['actual_review_utc'],'decision':prev['decision'],'consecutive_no_movement':prev['consecutive_no_movement']},
 'qualifying_movement':[],'current_required_gates':gates,
 'excluded_from_progress':['Packaging and all complete byte/source/replay checks','Runtime relocation and environment repairs','Single-anchor and backlink diagnostic corrections','Mechanical checker complete','Known ambient source reopening','Proposed geometric proofs/audits/finite controls not yet accepted and placed','Receipt of newer integration metadata'],
 'decision':'NO_MOVEMENT','consecutive_no_movement':1,'admitted_chapters':[1,2,3],
 'sole_active_chapter':4,'chapter4_admitted':False,'tome_status':'INCOMPLETE',
 'next_review_scheduled_utc':'2026-12-06T22:15:00+00:00',
 'stopping_rule':'If the next hourly review also finds no qualifying movement, stop and deliver the complete state package, explicitly INCOMPLETE.',
 'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
assert prev['consecutive_no_movement']==0
out=D/'PROGRESS_REVIEW_32.json'
with out.open('x') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
para='\n## Review32 — scheduled21:15 UTC; actually performed '+now+'\n\nMovement: no. All9,764 current inventory rows and all8,436 original EIDs were read. Every mathematical status is unchanged from review31. The sole projected row change is the partial IDEA single-anchor correction. Complete geometric reconstructions, a separate same-model proof and an exposed audit are proposed; root adverse controls, comparison of distinct inherited methods, public integration and scoped master application remain. Packaging, source relocation, known-source reopening and telegram004 intake are excluded from movement. Consecutive reviews without movement:1. The next review is22:15 UTC; a second review without movement requires the final state package. Chapter4 remains the sole active, unadmitted chapter.\n'
for name in ['PROGRESS_LEDGER.md','REPORT.md']:
    with (R/name).open('a') as f:f.write(para)
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
print(json.dumps({'actual_utc':now,'review':ident(out),'snapshot':ident(snapshot),'rows':len(rows),'original_eids':len(idx),'changed_states':len(changes),'decision':'NO_MOVEMENT','consecutive_no_movement':1},indent=2))
