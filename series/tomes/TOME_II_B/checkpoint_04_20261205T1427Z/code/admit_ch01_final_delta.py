"""Append the seven post-review placement refinements without rewriting events."""
from pathlib import Path
import csv,datetime,hashlib,json,re
ROOT=Path(__file__).resolve().parents[1]
csv.field_size_limit(10**8)
def read(p):
 with p.open() as f:
  r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def write(p,cols,rows):
 with p.open('w') as f:
  w=csv.DictWriter(f,fieldnames=cols,delimiter='\t');w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
packet=ROOT/'records/CH01_FINAL_PLACEMENT_DECISIONS.tsv'
pc,pr=read(packet);ic,ir=read(ROOT/'INVENTORY.tsv');ec,er=read(ROOT/'CHECK_EVENTS.tsv')
old_events=[dict(x) for x in er]
odd={'IDX-02183','IDX-02188','IDX-02653','IDX-02902','IDX-02908','IDX-02909'}
selected=odd|{'IDX-03401'}
by={r['row_id']:r for r in ir}
labels=set(re.findall(r'\\label\{([^}]+)\}',(ROOT/'chapters/01_correspondences.tex').read_text()))
changes=[]
for d in pr:
 if d['row_id'] not in selected:continue
 row=by[d['row_id']];event='TOME-II-B-CH01-FINAL-DELTA1-'+d['row_id']
 if any(e['event_id']==event for e in er):continue
 if d['row_id'] in odd:
  extra='prop:odd-trace-operator-normalization'
  targets=d['target'].split('; ')
  if extra not in targets:targets.append(extra)
  d['target']='; '.join(targets)
  addition=' The finite-perfect rational-algebra replacement now proves a category for arbitrary trace dimensions with the printed parity-normalized action and composition. Its ordinary operator adjoint is not automatically an involutive transpose.'
  d['reason']+=addition
  d['remaining_gap']='The remaining formulation issue concerns nonperfect or addition-free odd-shift systems and unspecified raw graph, tensor and trace-symmetry conventions. It does not concern the finite-perfect normalized category, which is now proved. The unchanged convention counterexample remains valid.'
  d['math_status']='proved exact stated scope; unchanged odd-trace extension false; finite-perfect changed convention proved'
  row['status']=d['math_status']
 else:
  addition=' The separately printed dual-abelian-functor paragraph states contravariance and biduality explicitly, with Milne2022 Sections9 and11, Proposition9.5, as its opened primary input.'
 assert all(t in labels for t in d['target'].split('; ')),d['row_id']
 note='Post-review refinement for '+d['eid']+':'+addition+' Exact printed targets: '+d['target']+'. Remaining scope: '+d['remaining_gap']
 row['reason']+=' '+note
 row['checks']+='; '+event
 er.append({'event_id':event,'statement_id':d['target'].split('; ')[0],'date':'2026-12-05','who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B/root with exposed TOME_II_B/proof_structure review','type':'source-to-proof reconciliation update; not a new blinded reproof','outcome':note,'record':'records/CH01_REVISED_REFEREE.md Sections13–14; records/ODD_TRANSPORT_ROOT_INTEGRATION.json; records/CH01_FINAL_PLACEMENT_DECISIONS.tsv','provenance':'current run','source_ids':d['eid']})
 changes.append({'source_id':row['source_id'],'set':{k:row[k] for k in ('status','reason','checks')}})
assert er[:len(old_events)]==old_events
write(packet,pc,pr);write(ROOT/'INVENTORY.tsv',ic,ir);write(ROOT/'CHECK_EVENTS.tsv',ec,er)
with (ROOT/'records/INVENTORY_AMENDMENTS.jsonl').open('a') as f:
 for c in changes:f.write(json.dumps(c,ensure_ascii=False)+'\n')
statep=ROOT/'records/CH01_ADMISSION_STATE.json';state=json.loads(statep.read_text())
state.update({'inventory_rows':len(ir),'final_packet_sha256':sha(packet),'chapter_sha256_at_admission':sha(ROOT/'chapters/01_correspondences.tex'),'current_events':sum(x['provenance']=='current run' for x in er),'post_review_refinement_rows':sorted(selected)})
statep.write_text(json.dumps(state,indent=2)+'\n')
receipt={'date_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'selected_rows':sorted(selected),'new_events':len(changes),'all_prior_events_preserved_exactly_in_order':True,'inventory_rows':len(ir),'events':len(er),'packet_sha256':sha(packet),'inventory_sha256':sha(ROOT/'INVENTORY.tsv'),'check_events_sha256':sha(ROOT/'CHECK_EVENTS.tsv')}
(ROOT/'records/CH01_FINAL_DELTA_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
