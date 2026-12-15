#!/usr/bin/env python3
"""Metadata/statement-only incoming-overlay audit. No source proof bodies opened."""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter,defaultdict
import csv,json,hashlib,zipfile,re
W=Path(__file__).resolve().parents[2];R=W/'TOME_II_B';D=R/'records'
U=W/'source_updates/TOME_II_B_in_001';N=U/'extracted'
O=W/'source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
read=lambda p:list(csv.DictReader(p.open(newline=''),delimiter='\t'))
canon=lambda r:json.dumps(r,sort_keys=True,ensure_ascii=False,separators=(',',':'))
digest=lambda r:hashlib.sha256(canon(r).encode()).hexdigest()
masters=[R/'INVENTORY.tsv',R/'CHECK_EVENTS.tsv',D/'INVENTORY_AMENDMENTS.jsonl'];before={str(p.relative_to(R)):sha(p) for p in masters}
manifest=read(N/'MANIFEST.tsv'); files=[]
for m in manifest:
 rel=m['path'];np=N/rel;op=O/rel
 assert np.resolve().is_relative_to(N.resolve())
 exists=np.is_file();ns=sha(np) if exists else '';os=sha(op) if op.is_file() else ''
 actual='new' if not os else ('unchanged' if os==ns else 'changed')
 kind='historical revision' if '/review_history/' in rel or '/revisions/' in rel or '/recovery_' in rel or 'before_' in rel else 'current unit' if rel.startswith('work/book/') else 'aggregate or assembly metadata'
 parts=rel.split('/');unit=parts[2] if len(parts)>2 and parts[:2]==['work','book'] else '(aggregate/other)'
 files.append(dict(relative_path=rel,declared_status=m['new_or_changed'],actual_status=actual,old_path=str(op.relative_to(W)),old_exists=bool(os),old_sha256=os,new_path=str(np.relative_to(W)),expected_bytes=m['bytes'],actual_bytes=np.stat().st_size if exists else '',expected_sha256=m['sha256'],actual_sha256=ns,verified=exists and ns==m['sha256'] and np.stat().st_size==int(m['bytes']),source_layer=kind,unit=unit,precedence='new overlay for this relative path; original preserved',semantic_proof_read='no; metadata/hash only'))

def write(name,rows,fields=None):
 p=D/name
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields or list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
 return p
outs=[write('TELEGRAM_001_ENRICHED_MANIFEST.tsv',files)]
comparisons=[];inv=[];ev=[];occ=[]
for rel in [x['relative_path'] for x in files if Path(x['relative_path']).name in {'IDEAS.tsv','RESULTS_CITED.tsv','CHECK_EVENTS.tsv'}]:
 new=read(N/rel);old=read(O/rel) if (O/rel).is_file() else []
 oldcounts=Counter(digest(r) for r in old);remaining=oldcounts.copy(); newcounts=Counter(digest(r) for r in new)
 idkey='statement_id' if rel.endswith('CHECK_EVENTS.tsv') else 'id'
 oldids=defaultdict(list)
 for i,r in enumerate(old,2):oldids[r.get(idkey,'')].append((i,digest(r)))
 added=unchanged=0
 for line,r in enumerate(new,2):
  h=digest(r);same=remaining[h]>0
  if same:remaining[h]-=1;unchanged+=1;disp='exact prior occurrence'
  else:added+=1;disp='revised or additional occurrence of existing ID' if r.get(idkey,'') in oldids else 'new ID occurrence'
  oid=f'UPD001-{hashlib.sha256((rel+":"+str(line)).encode()).hexdigest()[:16]}'
  occ.append(dict(occurrence_id=oid,file=rel,line=line,source_id=r.get(idkey,''),record_sha256=h,version_disposition=disp,old_same_id_rows=';'.join(str(x[0]) for x in oldids.get(r.get(idkey,''),[])),old_same_id_hashes=';'.join(x[1] for x in oldids.get(r.get(idkey,''),[])),mathematical_status='unreviewed incoming source; no admission'))
  if same:continue
  if rel.endswith('CHECK_EVENTS.tsv'):
   ev.append(dict(proposed_event_id=oid,source_file=rel,source_line=line,source_record_sha256=h,statement_id=r.get('statement_id',''),date_as_recorded=r.get('date',''),who_as_recorded=r.get('who',''),type_as_recorded=r.get('type',''),outcome_as_recorded=r.get('outcome',''),proposed_status='retain as inherited event only; current-run validation not conferred',model_settings='only the exact recorded who field; no configuration inferred',identity_limit=disp,master_applied='no'))
  else:
   statement=r.get('statement',r.get('what_the_reader_learns',''))
   inv.append(dict(proposed_row_id=oid,source_file=rel,source_line=line,source_id=r.get('id',''),kind='incoming statement' if rel.endswith('RESULTS_CITED.tsv') else 'incoming IDEA occurrence',statement_only=statement,example_as_recorded=r.get('example_and_what_it_computes',''),source_record_sha256=h,prior_same_id_record_hashes=';'.join(x[1] for x in oldids.get(r.get('id',''),[])),inherited_status=r.get('status',''),paper=r.get('paper',''),identifier=r.get('identifier',''),theorem=r.get('theorem',''),section=r.get('section',''),cotes_scans=r.get('cotes_scans',''),key_step_sha256=hashlib.sha256(r.get('key_step','').encode()).hexdigest() if r.get('key_step','') else '',key_step_read='no; proof-step field not exposed in audit output',proposal_status='pending statement-first derivation and source comparison; no mathematical promotion',version_disposition=disp,master_applied='no'))
 comparisons.append(dict(file=rel,old_rows=len(old),new_rows=len(new),exact_retained_occurrences=unchanged,new_or_revised_occurrences=added,old_occurrences_absent_from_overlay=sum(remaining.values()),old_file_sha256=sha(O/rel) if (O/rel).is_file() else '',new_file_sha256=sha(N/rel),method='exact full-record multiset then exact ID witnesses; no semantic deduplication'))
outs.extend([write('TELEGRAM_001_TABULAR_DIFF.tsv',comparisons),write('TELEGRAM_001_OCCURRENCE_CENSUS.tsv',occ),write('TELEGRAM_001_PENDING_INVENTORY_PROPOSALS.tsv',inv),write('TELEGRAM_001_INHERITED_EVENT_PROPOSALS.tsv',ev)])
headings=[]
for rel in [x['relative_path'] for x in files if 'NEW_FINDINGS' in Path(x['relative_path']).name and x['relative_path'].endswith('.md')]:
 text=(N/rel).read_text();ls=text.splitlines();hs=[(i,l) for i,l in enumerate(ls,1) if re.match(r'^#{1,6} ',l)]
 for j,(ln,h) in enumerate(hs):
  end=hs[j+1][0]-1 if j+1<len(hs) else len(ls)
  body='\n'.join(ls[ln:end])
  headings.append(dict(file=rel,heading_line=ln,end_line=end,heading=h,body_sha256=hashlib.sha256(body.encode()).hexdigest(),mathematical_status='heading census only; body not semantically read; pending exact statement extraction'))
if headings:outs.append(write('TELEGRAM_001_NEW_FINDINGS_HEADING_CENSUS.tsv',headings))
zipfile_path=U/'FIRST_VERSION_II_cp26_to_cp30.zip'
with zipfile.ZipFile(zipfile_path) as z:zn=[i.filename for i in z.infolist() if not i.is_dir()]
listed={x['relative_path'] for x in files};actual={str(p.relative_to(N)) for p in N.rglob('*') if p.is_file()}
receipt=dict(created_utc=datetime.now(timezone.utc).isoformat(),source_version='cp26 to cp30 incoming telegram001',source_overlay_root=str(N),baseline_root=str(O),zip_sha256=sha(zipfile_path),expected_zip_sha256='84890eed95e880b66f29a210d06ff47c456021bfd4b6d857b881b2987e25d4e6',manifest_rows=len(files),verified_files=sum(x['verified'] for x in files),manifest_failures=[x['relative_path'] for x in files if not x['verified']],zip_regular_files=len(zn),extracted_regular_files=len(actual),unlisted_extracted_files=sorted(actual-listed),listed_missing_files=sorted(listed-actual),actual_version_status=dict(Counter(x['actual_status'] for x in files)),declared_status=dict(Counter(x['declared_status'] for x in files)),source_layers=dict(Counter(x['source_layer'] for x in files)),units=dict(Counter(x['unit'] for x in files)),tabular_files=len(comparisons),tabular_occurrences=len(occ),pending_inventory_occurrences=len(inv),inherited_event_proposals=len(ev),new_findings_heading_occurrences=len(headings),mathematical_admissions=0,source_proof_bodies_semantically_opened=False,masters_before=before,masters_after={str(p.relative_to(R)):sha(p) for p in masters},outputs={p.name:sha(p) for p in outs},limitations=['Exact metadata and record comparison is not mathematical validation.','Aggregate and unit occurrences remain separately preserved; count does not equal distinct mathematical results.','No theorem or proof body from new unit TeX has been semantically read.','Incoming recorded events remain inherited and keep exact actor/settings strings; no validation configuration is invented.','Only changed relative paths overlay baseline; absence from the incoming patch does not delete a baseline file.'])
# Authorized refinement: distinguish historical revisions and append-only aggregates.
receipt['aggregate_append_counts']={r['file']:{k:r[k] for k in ['old_rows','new_rows','exact_retained_occurrences','new_or_revised_occurrences','old_occurrences_absent_from_overlay']} for r in comparisons if r['file'] in ['RESULTS_CITED.tsv','IDEAS.tsv','CHECK_EVENTS.tsv']}
lrel='work/book/b_lefschetz_algebras/RESULTS_CITED.tsv'
lo={r['id']:r for r in read(O/lrel)};ln=read(N/lrel)
receipt['current_lefschetz_unit_delta']=dict(rows=len(ln),existing_ids_retained=sum(r['id'] in lo for r in ln),status_fields_changed=sum(r.get('status')!=lo.get(r['id'],{}).get('status') for r in ln),statement_fields_changed=sum(r.get('statement')!=lo.get(r['id'],{}).get('statement') for r in ln),key_step_fields_changed=sum(r.get('key_step')!=lo.get(r['id'],{}).get('key_step') for r in ln),proof_fields_semantically_read=False)
receipt['literal_pending_identity_counts']=dict(distinct_id_strings=len({r['source_id'] for r in inv}),distinct_id_statement_pairs=len({(r['source_id'],r['statement_only']) for r in inv}),semantic_deduplication=False)
corrected=[x['relative_path'] for x in files if '/revisions/pre_root_acceptance_' in x['relative_path']]
receipt['historical_layer_correction']=dict(corrected_files=len(corrected),paths=corrected,previous_layer_counts={'current unit':108,'historical revision':67,'aggregate or assembly metadata':18},corrected_layer_counts=receipt['source_layers'],reason='Revision directories are historical witnesses, including pre_root_acceptance snapshots; metadata correction only.')
(D/'TELEGRAM_001_INTAKE_REFINEMENT.md').write_text('# Telegram001: authorized metadata refinement\n\nThe layer classifier now treats every `/revisions/` path as historical. Eleven pre_root_acceptance files were initially classified as current-unit material. The corrected file-layer counts are97current,78historical and18aggregate/assembly, totaling193. All193 byte/hash checks remain successful. This changes neither source bytes nor mathematical status.\n\nThe aggregate RESULTS_CITED table retains all1150 old records exactly and appends196 new ID occurrences (1346total). Aggregate IDEAS retains147 and appends21 (168total). Aggregate CHECK_EVENTS retains4011 and appends1111 (5122total), with no old record removed.\n\nThe separate current Lefschetz unit RESULTS_CITED table retains the same45 IDs. All45 status fields change, but only2 statement fields and2 key_step fields change. These are source-version changes, not45 new theorems or current-run validations. The564pending statement/IDEA occurrence proposals comprise252literal ID strings and254exact ID/statement pairs; no semantic deduplication or distinct-theorem count is claimed.\n\nThe two changed statement fields were inspected as statements only. No incoming key_step field or unit-TeX proof body was semantically read. Historical copies and aggregate/unit repetitions remain separate witnesses.\n\nCASE_COLLISIONS.tsv names2a10 targets outside this incoming manifest and absent from the checked baseline. It is an inherited collision ledger, not proof of two collisions in the present194-file extraction. No path is silently case-normalized or overwritten.\n\nExact corrected paths, counts and output hashes are retained in TELEGRAM_001_RECEIPT.json. No inventory, amendment, or master check-event file is modified.\n')

assert receipt['zip_sha256']==receipt['expected_zip_sha256']
assert not receipt['manifest_failures'] and not receipt['listed_missing_files']
assert before==receipt['masters_after']
(D/'TELEGRAM_001_RECEIPT.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
(D/'TELEGRAM_001_SCOPE.md').write_text('# Incoming telegram001: structural intake only\n\nThe incoming cp26→cp30 overlay takes precedence for its exact relative paths; the cp26 originals and their hashes remain preserved. A missing path in this patch does not delete an older source. The193 manifest rows have been checked individually against bytes and SHA256; the manifest itself is the194th extracted file.\n\nThe enriched manifest records old/new hashes, actual change disposition, historical revision versus current-unit layer, and exact file unit. Tabular comparisons preserve each aggregate and unit occurrence separately, match exact full records as multisets, and expose exact-ID prior witnesses without semantic deduplication. Pending inventory proposals expose statement fields only; key-step proof fields are hashed and intentionally not opened semantically. Proposed check events retain the exact inherited actor, date, type and outcome and confer no present validation.\n\nNEW_FINDINGS headings receive a separate occurrence census with block hashes; their proof or result bodies are not yet adjudicated. New unit TeX proof bodies have not been opened. Statement-first extraction and derivation must precede future proof comparison. No source originals are copied into this deliverable, and no master inventory, amendment or event file is changed.\n\nExact counts, failure checks, per-output hashes and the immutable ZIP hash are in TELEGRAM_001_RECEIPT.json. These structural counts are not counts of new mathematical theorems.\n')
print(json.dumps({k:v for k,v in receipt.items() if k not in ['outputs','masters_before','masters_after']},indent=2,ensure_ascii=False))
