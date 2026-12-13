#!/usr/bin/env python3
"""SOURCE001 exact metadata reconciliation: proposed changes, never master writes."""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter,defaultdict
import csv,json,hashlib,re
W=Path('/workspace/scratch/5bf771930fc0');R=W/'TOME_II_B';S=W/'source';U=W/'source_updates/TOME_II_B_in_001/extracted';B=S/'draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z';D=(R/'records') if Path(__file__).resolve().parent.name=='code' else Path(__file__).resolve().parent
read=lambda p:list(csv.DictReader(p.open(encoding='utf-8-sig',newline=''),delimiter='\t'))
serial=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
digest=lambda x:hashlib.sha256(serial(x).encode()).hexdigest()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
ws=lambda s:' '.join(s.split())
masters=[R/'INVENTORY.tsv',R/'CHECK_EVENTS.tsv',R/'records/INVENTORY_AMENDMENTS.jsonl'];mh={str(p.relative_to(R)):sha(p) for p in masters}
master=read(masters[0]);events=read(masters[1]);mid={r['source_id']:r for r in master};mrow={r['row_id']:r for r in master};textmap=defaultdict(list);ideamap=defaultdict(list)
for r in master:
 textmap[ws(r['statement'])].append(r['row_id'])
 m=re.search(r'\.tsv:(\d+):(.+)$',r['source_id'])
 if m:ideamap[m.group(2)].append(r['row_id'])
oldraw={};oldbyevent={}
for l in (R/'records/SOURCE_RECORDS/inherited_checks.jsonl').open():
 x=json.loads(l);oldraw[digest(x['raw_record'])]=x;oldbyevent[x['event_id']]=x
assert len(oldraw)==16799
assert sum(r['event_id'].startswith('INHERITED-') for r in events)==16799
# Explicit canonical paper+label joins only; a bare label is a lead, not identity.
def canonical_paper(p,volume=''):
 p=p.removeprefix('source/')
 if p.startswith('papers/') and volume:p='volumes/'+volume+'/'+p
 return p
cross=defaultdict(set)
for p in (S/'volumes').glob('*/CROSSWALK.tsv'):
 for x in read(p):
  ids={i.strip() for i in x.get('ledger_ids','').split(';') if i.strip() in mid}
  cross[(canonical_paper(x.get('paper',''),p.parent.name),x.get('paper_label',''))].update(mid[i]['row_id'] for i in ids)
# These explicit incoming namespaces identify named canonical paper families.
# A label join adds documentary provenance; it never equates all statement clauses.
entrylabels=defaultdict(set)
for e in read(S/'index/ENTRIES_TOME.tsv'):
 if e['eid'] not in mid:continue
 for lab in re.findall(r'\\label\{([^}]+)\}',e.get('text','')):
  entrylabels[lab].add(mid[e['eid']]['row_id'])
explicit_families=('E:AXES:','E:IIIA_02_HEIGHTS:','E:IIIA_03_INCIDENCE:','E:IIIA_04_SURFACES:','E:IIIA_07_LOCAL:')
def joins(x):
 out=[];id=x.get('id',x.get('statement_id',''));st=x.get('statement',x.get('what_the_reader_learns',''))
 if id in mid:out.append(('exact master source_id',[mid[id]['row_id']]))
 if id.startswith(explicit_families):
  lab=id.split(':',2)[2]
  ids=sorted(i for i in entrylabels.get(lab,set()) if mrow[i]['source_id'].startswith('E:VOL_III_A_MOTIVES'))
  if ids:out.append(('explicit incoming paper-family and exact theorem-label alias; scope comparison required',ids))
 if id in ideamap:out.append(('exact IDEA ID occurrence; version scope needs review',ideamap[id]))
 z=sorted(cross.get((canonical_paper(x.get('paper','')),x.get('identifier','')),set()))
 if z:out.append(('exact canonical paper and label',z))
 if st and ws(st) in textmap:out.append(('exact whitespace-normalized full statement',textmap[ws(st)]))
 return out
def historical(rel):return any(t in rel for t in ['/review_history/','/revisions/','/recovery_','before_'])
def layer(rel):return 'historical' if historical(rel) else 'aggregate' if '/' not in rel else 'current unit or audit'
def wtsv(name,rows,fields=None):
 p=D/name
 with p.open('w',newline='') as f:
  z=csv.DictWriter(f,fieldnames=fields or list(rows[0]),delimiter='\t');z.writeheader();z.writerows(rows)
 return p
def wjsonl(name,rows):
 p=D/name
 with p.open('w') as f:
  for x in rows:f.write(json.dumps(x,ensure_ascii=False,sort_keys=True)+'\n')
 return p
manifest=read(U/'MANIFEST.tsv');stables=[];etables=[];allstat=[];allevent=[];changes=[];tablecensus=[]
for m in manifest:
 rel=m['path'];p=U/rel
 if p.suffix.lower()!='.tsv':continue
 with p.open(encoding='utf-8-sig',newline='') as f:header=next(csv.reader(f,delimiter='\t'),[])
 isst=('id' in header and any(k in header for k in ['statement','what_the_reader_learns','statement_or_lead']))
 isev=(any(k in header for k in ['who','reviewer','model']) and any(k in header for k in ['outcome','result','scope']))
 if not(isst or isev):continue
 new=read(p);old=read(B/rel) if (B/rel).is_file() else [];oc=Counter(digest(x) for x in old);oldid=defaultdict(list)
 for i,x in enumerate(old,2):oldid[x.get('id',x.get('statement_id',''))].append((i,x))
 unchanged=0
 for line,x in enumerate(new,2):
  h=digest(x);retained=oc[h]>0
  if retained:oc[h]-=1;unchanged+=1
  base=dict(source_file=rel,source_line=line,source_layer=layer(rel),source_record_sha256=h,version_state='exact retained baseline occurrence' if retained else 'incoming new or revised source occurrence')
  if isst:
   js=joins(x);ids=sorted(set(i for _,rr in js for i in rr));st=x.get('statement',x.get('what_the_reader_learns',x.get('statement_or_lead','')))
   row=dict(base,source_id=x['id'],statement_only=st,example_as_recorded=x.get('example_and_what_it_computes',''),kind='IDEA' if 'what_the_reader_learns' in x else 'statement',inherited_status=x.get('status',''),paper=x.get('paper',''),identifier=x.get('identifier',''),theorem=x.get('theorem',''),section=x.get('section',''),cotes_scans=x.get('cotes_scans',''),key_step_sha256=hashlib.sha256(x.get('key_step','').encode()).hexdigest() if x.get('key_step','') else '',master_row_ids=';'.join(ids),join_methods=' | '.join(k for k,_ in js),master_placements=' | '.join(mrow[i]['place'] for i in ids),master_statuses=' | '.join(mrow[i]['status'] for i in ids),proposal='retain source occurrence on existing obligation; scope/version review still required' if ids else 'unmatched source assertion; review identity before adding pending master obligation',mathematical_admission='none')
   allstat.append(row)
   for oldline,ox in oldid[x['id']]:
    if digest(ox)!=h:
     ks=[k for k in x if x[k]!=ox.get(k,'')];oldst=ox.get('statement',ox.get('what_the_reader_learns',''))
     changes.append(dict(source_file=rel,source_id=x['id'],old_line=oldline,new_line=line,old_record_sha256=digest(ox),new_record_sha256=h,fields_changed=';'.join(ks),old_statement_only=oldst,new_statement_only=st,statement_changed=oldst!=st,old_status=ox.get('status',''),new_inherited_status=x.get('status',''),master_row_ids=';'.join(ids),affected_master_placements=row['master_placements'],effect='old evidence preserved; incoming assertion requires scope comparison; no prior proof pass extended',proof_step_semantically_read='no'))
  if isev:allevent.append((base,x))
 tablecensus.append(dict(file=rel,source_layer=layer(rel),record_type='statement' if isst else 'check event',old_rows=len(old),new_rows=len(new),exact_retained_occurrences=unchanged,new_or_revised_occurrences=len(new)-unchanged,old_occurrences_absent=sum(oc.values()),old_sha256=sha(B/rel) if (B/rel).is_file() else '',new_sha256=sha(p)))
# Event identity uses the entire raw record, including otherwise unprinted fields.
eg=defaultdict(list);raw={}
for loc,x in allevent:h=digest(x);eg[h].append(loc);raw[h]=x
new_events=[];new_master_events=[];event_decisions=[];prior_occ_add=[]
for h,locs in sorted(eg.items()):
 x=raw[h];prior=oldraw.get(h);eid=prior['event_id'] if prior else 'INHERITED-'+h[:20]
 direct=x.get('statement_id','');targets=[direct] if direct in mid else []
 decision='exact prior event; append only source-occurrence provenance' if prior else 'new distinct inherited event record; retain historical status only'
 event_decisions.append(dict(raw_sha256=h,event_id=eid,statement_id=direct,occurrences=len(locs),historical_snapshot_occurrences=sum(z['source_layer']=='historical' for z in locs),matched_prior_event=bool(prior),proposed_action=decision,exact_date=x.get('date',''),exact_who=x.get('who',''),exact_type=x.get('type',''),exact_outcome=x.get('outcome',''),source_occurrences=json.dumps(locs,ensure_ascii=False),mathematical_promotion='none'))
 obj=dict(event_id=eid,raw_record=x,occurrences=[dict(source_file='source_updates/TOME_II_B_in_001/extracted/'+z['source_file'],source_row=z['source_line'],source_version='SOURCE001 cp30') for z in locs],mapped_eids=targets,mapping_methods=['exact incoming statement_id' if targets else 'no certain master eid join; inherited record retained'],proposed_only=True)
 if prior:prior_occ_add.append(obj)
 else:
  new_events.append(obj)
  new_master_events.append(dict(event_id=eid,statement_id=direct,date=x.get('date',''),who=x.get('who',''),type=x.get('type',''),outcome=x.get('outcome',''),record='records/SOURCE_RECORDS/inherited_checks_source001.jsonl#'+eid,provenance='inherited; original wording retained; not a new check',source_ids=';'.join(targets) or 'no certain eid join'))
# Source occurrences and master obligations are not the same units.
pending=[r for r in allstat if r['version_state']!='exact retained baseline occurrence']
groups=defaultdict(list)
for x in pending:groups[(x['source_id'],ws(x['statement_only']),x['kind'])].append(x)
obligations=[];proposed_rows=[];row_links=[]
for (sid,statement,kind),occs in sorted(groups.items()):
 ids=sorted({i for r in occs for i in r['master_row_ids'].split(';') if i});current=[r for r in occs if r['source_layer']!='historical'];live=current or occs
 source=sorted(live,key=lambda r:(r['source_layer']=='aggregate','REUSED_RESULTS' in r['source_file'],r['source_file'],int(r['source_line'])))[0]
 oid='SOURCE001-'+hashlib.sha256((kind+'\n'+sid+'\n'+statement).encode()).hexdigest()[:16]
 if ids:action='source-occurrence addition; existing master obligation'
 elif not current:action='historical-only unmatched witness; no new current master row proposed'
 else:action='propose pending master obligation; exact identity unresolved beyond tested keys'
 obligations.append(dict(proposal_id=oid,source_id=sid,kind=kind,statement_only=source['statement_only'],occurrences=len(occs),current_occurrences=len(current),historical_occurrences=len(occs)-len(current),existing_master_rows=';'.join(ids),proposed_action=action,preferred_current_source=source['source_file']+':'+str(source['source_line']),inherited_status=source['inherited_status'],section=source['section'],identity_limit='Exact IDs, canonical paper+label and complete whitespace-normalized text tested; semantic equivalence not invented.',mathematical_status='pending; no promotion'))
 for x in occs:row_links.append(dict(proposal_id=oid,source_id=sid,file=x['source_file'],line=x['source_line'],record_sha256=x['source_record_sha256'],source_layer=x['source_layer'],existing_master_rows=';'.join(ids),action=action))
 if not ids and current:
  proposed_rows.append(dict(row_id=oid,source='idea' if kind=='IDEA' else 'paper',source_id='SOURCE001:'+sid,kind='incoming IDEA obligation' if kind=='IDEA' else 'incoming statement obligation',statement=source['statement_only']+('\nExample recorded: '+source['example_as_recorded'] if source['example_as_recorded'] else ''),place='Pending statement-specific placement; incoming section '+source['section'],printed_label='not admitted',status='pending current-run identity, statement and proof review; incoming inherited status retained separately',checks='No new mathematical validation. Exact incoming events remain inherited; source/statement scope matching is still required.',credited_to='Incoming source attribution: '+(source['paper'] or 'not supplied in this source row')+'; priority and known-result classification not inferred',reason='Source '+sid+' at '+source['source_file']+':'+str(source['source_line'])+' has no exact existing master ID, canonical paper-label or complete normalized statement match. This pending obligation preserves the assertion; it is not a novelty or correctness finding. Historical source copies remain distinct witnesses.'))
outs=[wtsv('SOURCE001_ALL_TABLE_CENSUS.tsv',tablecensus),wtsv('SOURCE001_STATEMENT_OCCURRENCE_JOINS.tsv',allstat),wtsv('SOURCE001_SOURCE_VERSION_CHANGES.tsv',changes),wtsv('SOURCE001_OBLIGATION_DECISIONS.tsv',obligations),wtsv('SOURCE001_OCCURRENCE_ADDITIONS_PROPOSED.tsv',row_links),wtsv('SOURCE001_MASTER_ROWS_ADDITIONS_PROPOSED.tsv',proposed_rows),wtsv('SOURCE001_EVENT_DEDUP_DECISIONS.tsv',event_decisions),wtsv('SOURCE001_MASTER_EVENT_ADDITIONS_PROPOSED.tsv',new_master_events),wjsonl('SOURCE001_NEW_INHERITED_RECORDS_PROPOSED.jsonl',new_events),wjsonl('SOURCE001_PRIOR_EVENT_OCCURRENCE_ADDITIONS_PROPOSED.jsonl',prior_occ_add)]
after={str(p.relative_to(R)):sha(p) for p in masters};assert after==mh
receipt=dict(created_utc=datetime.now(timezone.utc).isoformat(),baseline_master_rows=len(master),baseline_historical_events=len(oldraw),baseline_current_run_events=len(events)-len(oldraw),all_statement_tables=sum(x['record_type']=='statement' for x in tablecensus),all_event_tables=sum(x['record_type']=='check event' for x in tablecensus),incoming_statement_occurrences=len(allstat),new_or_revised_statement_occurrences=len(pending),exact_id_statement_groups=len(obligations),obligation_decisions=dict(Counter(x['proposed_action'] for x in obligations)),proposed_new_pending_master_rows=len(proposed_rows),source_version_changed_occurrences=len(changes),source_statement_changes=sum(x['statement_changed'] for x in changes),incoming_event_occurrences=len(allevent),incoming_distinct_full_records=len(eg),matched_prior_unique_events=len(prior_occ_add),new_distinct_inherited_events=len(new_events),proposed_total_historical_events=len(oldraw)+len(new_events),mathematical_promotions=0,master_mutations=0,masters_before=mh,masters_after=after,outputs={p.name:sha(p) for p in outs},proof_exposure='Incoming statement fields and metadata only; no incoming key_step or new unit TeX proof body semantically opened.',scope_limit='Exact identity reconciliation is complete for all incoming statement-bearing/event-bearing TSV schemas found. NEW_FINDINGS bodies and new TeX theorem-environment census remain separate pending work, not silently counted as covered.')
(D/'SOURCE001_RECONCILIATION_RECEIPT.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k not in ['outputs','masters_before','masters_after']},indent=2,ensure_ascii=False))
