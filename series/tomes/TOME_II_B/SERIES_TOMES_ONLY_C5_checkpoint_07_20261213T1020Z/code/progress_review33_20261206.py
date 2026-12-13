"""Actual all-row review; count accepted required public proofs, not packaging or proposed table writes."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,hashlib,collections,resource
resource.setrlimit(resource.RLIMIT_AS,(192*1024*1024,192*1024*1024))
R=Path(__file__).resolve().parents[1];D=R/'records'
now=datetime.now(timezone.utc).isoformat();scheduled='2026-12-06T22:15:00+00:00';assert now>=scheduled
prev=json.loads((D/'PROGRESS_REVIEW_32.json').read_bytes())
fields=['row_id','source','source_id','kind','place','printed_label','status']
def projection(p):
 with p.open(newline='') as f:return [{k:r[k] for k in fields} for r in csv.DictReader(f,delimiter='\t')]
def ident(p):
 with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
 return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':h}
rows=projection(R/'INVENTORY.tsv');old=projection(D/'PROGRESS_REVIEW_32_ALL_ROW_STATES_20261206.tsv');by={r['row_id']:r for r in rows};oldby={r['row_id']:r for r in old}
assert len(by)==len(rows) and set(oldby)<=set(by)
idx=[r for r in rows if r['source']=='index'];oldidx=[r for r in old if r['source']=='index'];assert len(idx)==len({r['source_id'] for r in idx})==8436
assert [(r['row_id'],r['source_id']) for r in idx]==[(r['row_id'],r['source_id']) for r in oldidx]
changes=[{'row_id':k,'old':oldby.get(k),'current':by[k]} for k in by if oldby.get(k)!=by[k]]
snapshot=D/'PROGRESS_REVIEW_33_ALL_ROW_STATES_20261206.tsv'
with snapshot.open('x',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
masters={}
for name in ['INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','LITERATURE.tsv']:
 item=ident(R/name)
 with (R/name).open(newline='') as f:item['rows']=sum(1 for _ in csv.DictReader(f,delimiter='\t'))
 masters[name]=item
A=D/'ROOT_GEOMETRIC_AND_TELEGRAM004_MATHEMATICAL_ACCEPTANCE_V1_20261206.json';a=json.loads(A.read_bytes())
assert a['decision']=='ACCEPTED_PRINTED_MATHEMATICAL_PROOFS_AT_PRECISE_SCOPE' and a['actual_acceptance_utc']>prev['actual_review_utc']
for item in a['public_exact_bindings']:
 current=ident(R/item['path']);assert current['bytes']==item['bytes'] and current['sha256']==item['sha256']
V=D/'CH04_GEOMETRIC_VISUAL_ACCEPTANCE_V1_20261206/VISUAL_ACCEPTANCE.json';v=json.loads(V.read_bytes());assert v['decision']=='PASS_ACTUAL_RENDERED_PAGE_INSPECTION'
for stem,e in v['editions'].items():assert ident(R/(stem+'.pdf'))['sha256']==e['pdf_sha256']
gates=dict(prev['current_required_gates'])
gates['chapter4_s2']='The two required primary arbitrary-ample/mixed geometric results IDX-07291/07292 now have complete accepted public proofs, original distinct methods, root and separate same-model derivations, exact adverse controls and both compiled/visually accepted editions. Their mathematical proof gates are closed at the exact printed selected-axis scope. A scoped inventory/link transaction and its independent readback remain editorial gates. The other nine geometric concordance rows retain their distinct unplaced methods/clauses; no blanket admission. The ordinary rational inverse is proved in every degree for one rational ample divisor, not a mixed full-cohomology inverse.'
gates['telegram004']='The received metadata contains423 records for420 distinct primary EIDs, all already in the inventory; the preceding423-EID wording is corrected here. All three required new Chapter1/3 supplements (Euler/adjoint, nonzero categorical trace cancellation, cup-length-dependent finite criterion) have complete accepted public proofs, exact controls, comparison and compiled/visually inspected placement. Their scope is bound in the root acceptance receipt. Canonical five-row master amendment remains pending independent review; no global origin relabelling is accepted.'
movement=[{'kind':'required main proof gate strictly reduced','source_rows':['IDX-07291','IDX-07292'],'before':'Main arbitrary-ample/mixed proof remained unadmitted at review32; own controls, original-method reconciliation and public proof placement were still required.','now':'All of those mathematical gates are completed and accepted in actual public text; both editions pass logs and actual rendered-page review. Only scoped table publication/audit remains for these two placements.','evidence':[ident(A),ident(V)]},{'kind':'newly required original-material supplements proved and placed','source_rows':['IDX-05510','IDX-05531','IDX-05532'],'before':'Telegram004 had just arrived and changed proof scopes were not checked.','now':'Three required supplements have written complete proofs, separately classified same-model checks, adverse exact controls, and accepted public placement; no unsupported new hypothesis removal or novelty credit.','evidence':[ident(A),ident(V)]}]
report={'review_number':33,'scheduled_utc':scheduled,'actual_review_utc':now,'delay_recorded':True,'delay_reason':'Finished actual page inspection and read the complete staged master proposal; this review does not backdate the pending master application.','current_filesystem_read':True,'original_index_rows':8436,'original_eids_preserved':8436,'current_inventory_rows':len(rows),'source_counts':dict(collections.Counter(r['source'] for r in rows)),'status_counts':dict(collections.Counter(r['status'] for r in rows)),'all_row_snapshot':ident(snapshot),'masters':masters,'comparison_to_actual_review32':{'changed_or_added_row_states':changes,'count':len(changes),'new_rows':len(set(by)-set(oldby)),'interpretation':'Current master changes, if any, are reported exactly. Qualifying movement here is the independently evidenced closing and public placement of previously open required proof gates; an unapplied candidate is not counted as an applied row.'},'preceding_review':{'number':32,'actual_utc':prev['actual_review_utc'],'decision':prev['decision'],'consecutive_no_movement':prev['consecutive_no_movement']},'qualifying_movement':movement,'current_required_gates':gates,'excluded_from_progress':['Packaging and all byte/source/replay checks','Runtime relocation and build retries','Known-source reopening by itself','Typesetting/renumbering by itself','Unapplied master candidates','Automatic Telegram004 origin changes'],'decision':'MOVEMENT','consecutive_no_movement':0,'admitted_chapters':[1,2,3],'sole_active_chapter':4,'chapter4_admitted':False,'tome_status':'INCOMPLETE','next_review_scheduled_utc':'2026-12-06T23:15:00+00:00','stopping_rule':'Stop after two consecutive future hourly reviews without a required row status change or strict required-gate reduction.','peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
out=D/'PROGRESS_REVIEW_33.json'
with out.open('x') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
para='\n## Review33 — scheduled22:15 UTC; actual '+now+'\n\nMovement: yes. All'+str(len(rows))+'current inventory rows and all8,436original EIDs were read; the current master-state delta is recorded exactly in PROGRESS_REVIEW_33.json. The two primary geometric proof gates left unadmitted at review32 are now closed by complete accepted public proofs, source-method reconciliation and adverse exact controls. Both editions have accepted compiled and visually inspected placement. Three required Telegram004 supplements are likewise proved and placed. The scoped master candidate has not yet been applied and is not counted as an applied row. The remaining geometric concordance scopes and other Chapter4 gates stay open. This is completion of required original material, not packaging or an unsolicited extension. Consecutive reviews without movement:0. Next scheduled review23:15UTC.\n'
for name in ['PROGRESS_LEDGER.md','REPORT.md']:
 with (R/name).open('a') as f:f.write(para)
assert (R/'REPORT.md').read_text().splitlines()[0]=='INCOMPLETE'
print(json.dumps({'actual_utc':now,'review':ident(out),'snapshot':ident(snapshot),'inventory_rows':len(rows),'changed_master_states':len(changes),'decision':'MOVEMENT','consecutive_no_movement':0},indent=2))
