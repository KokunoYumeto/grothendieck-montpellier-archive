"""Correct a documentary count, retain independent audit, append one actual check event."""
from pathlib import Path
import csv,datetime,hashlib,io,json,os,re,shutil
R=Path(__file__).resolve().parents[1]
D=R/'records/CH04_QUATERNIONIC_APOLAR_POST_AUDIT_CORRECTION_V1_20261206'
assert not D.exists();D.mkdir()
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def rows(p):
 with p.open(newline='') as f:yield from csv.DictReader(f,delimiter='\t')
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
oldp=R/'records/CHECKPOINT25_V25_SIZE_REJECTION_20261206/REPLAY_INPUTS_MASTERS_BEFORE_QUATERNIONIC_V2/LIBRARY_LINKS.tsv'
key=lambda r:tuple(r[k] for k in ['eid','library_number','tome','label'])
old={key(r):r for r in rows(oldp)};new={key(r):r for r in rows(R/'LIBRARY_LINKS.tsv')}
assert len(old)==146 and len(new)==147 and set(old)<=set(new)
changes=[{'before':r,'after':new[k]} for k,r in old.items() if r!=new[k]];assert len(changes)==15
aux=(R/'TOME.aux').read_text()
for r in new.values():
 m=re.search(r'\\newlabel\{'+re.escape(r['label'])+r'\}\{\{([^{}]*)\}\{([^{}]*)\}',aux)
 assert m and m.group(1)==r['theorem_number'] and m.group(2)==r['page']
audit=R/'records/CH04_QUATERNIONIC_APOLAR_INDEPENDENT_MASTER_AUDIT_V1_20261206/ACTUAL_MASTER_AUDIT_V2.json'
assert sha(audit)=='ad31056af7a01600ee2a0f273b03b79ac84460d144890b9eabf19764ec7113d5'
checker=R/'records/CH04_QUATERNIONIC_APOLAR_UNMODIFIED_CHECKER_V2_20261206/RECEIPT.json'
c=json.loads(checker.read_text());assert c['last_line']=='complete' and c['exit_code']==0
event_id='TOME-II-B-CH04-QUAT-APOLAR-FINAL-DOCUMENTARY-AUDIT-20261206'
events=R/'CHECK_EVENTS.tsv';before={'bytes':events.stat().st_size,'sha256':sha(events)}
assert before['sha256']=='c83be809cd648f2212f387f6c5cf8ef44652e28fb600e2a8b70039b58b2440fe'
with events.open(newline='') as f:
 reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames
 assert all(r['event_id']!=event_id for r in reader)
event={'event_id':event_id,'statement_id':'sec:ch04-quaternionic-cones','date':'2026-12-06','who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B; no human verification','type':'used and rechecked in this run','outcome':'Independent bounded audit verified all current master hashes,12 affected rows,9752 untouched raw inventory records,18743 old event records and their exact byte prefix, all old amendment/literature prefixes,146 old full backlink identities and147 current aux bindings. The correct number of old backlink number/page refreshes is15; the prior25-entry diagnostic used eid alone where several labels shared an eid. No actual backlink is wrong. The unchanged supplied checker rerun returned complete20:36:11.737050 UTC after the single-anchor correction. This is documentary verification only; Chapter4 remains unadmitted.','record':'records/CH04_QUATERNIONIC_APOLAR_POST_AUDIT_CORRECTION_V1_20261206/RECEIPT.json','provenance':'Independent audit completed20:40:14.699394 UTC, frozen20:40:44.407626; root separately recomputed the15 full-identity changes and147 aux bindings. Original25-entry diagnostic and receipts are preserved unchanged.','source_ids':'E:VOL_III_A_MOTIVES_papers:thm-axes-quaternionic-cone; SOURCE001:B-LA:apolar-warning; IDEA-3c42befe44a86eb6'}
f=io.StringIO(newline='');w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\r\n');w.writerow(event);suffix=f.getvalue().encode()
(D/'APPENDED_EVENT.tsv').write_bytes(suffix)
tmp=events.with_name(events.name+'.final_documentary_audit_tmp');assert not tmp.exists()
with tmp.open('xb') as f:
 with events.open('rb') as src:shutil.copyfileobj(src,f,1048576)
 f.write(suffix);f.flush();os.fsync(f.fileno())
with tmp.open('rb') as f:
 h=hashlib.sha256();left=before['bytes']
 while left:
  b=f.read(min(1048576,left));assert b;left-=len(b);h.update(b)
 assert h.hexdigest()==before['sha256'] and f.read()==suffix
os.chmod(tmp,events.stat().st_mode&0o777);os.replace(tmp,events)
assert sum(1 for _ in rows(events))==18770
result={'started_utc':started,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'correct_refresh_count':15,'superseded_diagnostic_count':25,'explanation':'The earlier diagnostic indexed before rows by eid rather than the full(eid,library_number,tome,label) identity. It overcounted comparisons without changing actual backlink data.','root_recomputed_changes':changes,'all_old_full_identities_preserved':146,'all_current_aux_bindings_verified':147,'actual_link_mutations':False,'original_report_records_preserved':True,'audit_path':str(audit.relative_to(R)),'audit_sha256':sha(audit),'unmodified_checker_receipt':str(checker.relative_to(R)),'checker_sha256':c['unmodified_checker']['sha256'],'mechanical_checker_last_line':'complete','events_before':before,'events_after':{'bytes':events.stat().st_size,'sha256':sha(events),'rows':18770},'mathematical_status_changed':False,'chapter_admitted':False}
(D/'RECEIPT.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
with (R/'REPORT.md').open('a') as f:f.write('\n\n### Independent current-master audit and corrected backlink count — '+result['completed_utc']+'\n\nThe independent audit and a separate root recount verify all147 current backlink numbers/pages and preserve every146 previous full identity. Precisely15 old rows changed number or page. The earlier receipt and report said25 because their diagnostic dictionary used the eid alone, while several printed labels share an eid; those original records remain preserved. No backlink data required correction. The actual inventory and historical byte-prefix checks passed. After the compound IDEA anchor correction, the unchanged supplied checker returned complete at20:36:11.737050 UTC. That is a mechanical result only: REPORT remains INCOMPLETE, Chapter4 is unadmitted, and the geometric application proof is still under audit. A documentary audit event brings CHECK_EVENTS to18,770 rows.\n')
print(json.dumps({k:v for k,v in result.items() if k!='root_recomputed_changes'},indent=2))
