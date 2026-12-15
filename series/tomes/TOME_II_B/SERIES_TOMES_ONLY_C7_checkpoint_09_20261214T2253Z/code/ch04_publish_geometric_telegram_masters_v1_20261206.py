"""Publish the independently audited five-file candidate, preserving historical bytes."""
from pathlib import Path
import argparse,csv,datetime,hashlib,io,json,os,resource,shutil,sys,traceback
R=Path(__file__).resolve().parents[1]
B=R.parent
P=B/'offline_exact_20261206/s2/post_checkpoint26/geometric_telegram_master_application_v2'
S=Path('/dev/shm/tome_geometric_telegram_master_application_v2_retry2_20261206')
D=R/'records/CH04_GEOMETRIC_TELEGRAM004_MASTER_APPLICATION_V1_20261206'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; TOME_II_B; no human verification'
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def ident(p):return {'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p),'mode':p.stat().st_mode&0o777}
def write(p,obj):
    with p.open('x',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def verify(p,item):
    assert p.is_file() and not p.is_symlink(),str(p)
    assert p.stat().st_size==item['bytes'] and sha(p)==item['sha256'],str(p)
def event_type(kind):
    return {
      'used and rechecked in this run':'used and rechecked in this run',
      'statement-only re-derivation before inherited target proofs':'independent re-proof',
      'statement-only re-derivation before incoming proof':'independent re-proof',
      'pre-target-proof derivation with disclosed route exposure':'targeted proof check',
      'pre-incoming-proof derivation':'targeted proof check',
      'statement-only relative to incoming proof with disclosed route hints':'targeted proof check',
      'computation-or-formal-certificate':'computation or formal certificate',
      'root mathematical acceptance at exact printed scope':'targeted proof check',
      'actual complete public-build stability and rendered-page acceptance':'used and rechecked in this run',
    }[kind]
def main():
    resource.setrlimit(resource.RLIMIT_AS,(128*1024*1024,128*1024*1024))
    csv.field_size_limit(100000000)
    ap=argparse.ArgumentParser();ap.add_argument('--audit-receipt',type=Path,required=True);ap.add_argument('--audit-sha256',required=True)
    a=ap.parse_args();assert sha(a.audit_receipt)==a.audit_sha256
    assert not D.exists();D.mkdir();started=now()
    census=json.loads((P/'FINAL_PACKET_CENSUS_V2.json').read_text())
    assert sha(P/'FINAL_PACKET_CENSUS_V2.json')=='81a687ea967750ede8c70630197af2a37fdf62eac2e2bce8cdf04e98733018d1'
    for item in census['files_excluding_this_census']:verify(P/item['path'],item)
    proposed=json.loads((P/'STAGED_OUTPUT_MANIFEST_AND_READBACK_V2.json').read_text())
    before=proposed['guarded_cp26_masters']
    for name,item in before.items():verify(R/name,item)
    for item in proposed['outputs']:verify(Path(item['path']),item)
    evidence=json.loads((P/'EVIDENCE_IDENTITIES_V2.json').read_text())
    for item in evidence['files']:verify(R/item['path'],item)
    with (P/'PROPOSED_CHECK_EVENTS_V2.tsv').open(newline='',encoding='utf-8') as f:
        rd=csv.DictReader(f,delimiter='\t');fields=rd.fieldnames;events=list(rd)
    assert len(events)==49 and len({e['event_id'] for e in events})==49
    overlay=[]
    for e in events:
        old=e['type'];new=event_type(old)
        if old!=new:
            e['type']=new
            e['provenance']+=' Exact staging category retained verbatim: '+old+'. Root serializes the recorded event using the task vocabulary; all prior exposure qualifications remain in this event.'
            overlay.append({'event_id':e['event_id'],'statement_id':e['statement_id'],'staged_type':old,'applied_type':new})
    write(D/'EVENT_TYPE_OVERLAY.json',{'actual_reviewed_utc':started,'scope':'New event type vocabulary only; event IDs, labels, dates, who, evidence and outcomes unchanged. Historical event bytes remain an exact prefix.','events':overlay})
    write(D/'ROOT_REVIEW.json',{'actual_reviewed_utc':started,'who':WHO,'scope':'Full V1 program and candidate reviewed previously; full V1-to-V2 and memory-only retry diff, all current statements/scopes, credits and event evidence reviewed. Five updated source records, twelve explicit additions; no other existing row is promoted.','independent_audit':ident(a.audit_receipt),'proposal':ident(P/'FINAL_PACKET_CENSUS_V2.json'),'event_type_overlay':'EVENT_TYPE_OVERLAY.json','historical_gate_text':'Candidate-only gate strings in proposal checks/amendments are preserved historical statements. Actual completed public-build/visual events and this application receipt specify the current gates. Chapter4 and tome remain incomplete.'})
    result={'classification':'ACTUAL_ROOT_SCOPED_MASTER_PUBLICATION','actual_started_utc':started,'who':WHO,'program':ident(Path(__file__)),'independent_prepublication_audit':ident(a.audit_receipt),'before':before,'steps':[],'counts':proposed['counts'],'not_chapter_admission':True,'not_tome_completion':True}
    try:
        # Largest copy first: free-space bound permits one temporary inventory,
        # while complete prior masters are already recoverable from immutable CP26.
        order=['INVENTORY.tsv','CHECK_EVENTS.tsv','records/INVENTORY_AMENDMENTS.jsonl','LITERATURE.tsv','LIBRARY_LINKS.tsv']
        for name in order:
            dst=R/name;src=S/name;tmp=dst.with_name(dst.name+'.geometric_telegram_application_v1.tmp')
            assert not tmp.exists();verify(dst,before[name])
            assert shutil.disk_usage(dst.parent).free>src.stat().st_size+1024*1024
            with tmp.open('xb') as f:
                if name=='CHECK_EVENTS.tsv':
                    with dst.open('rb') as old:shutil.copyfileobj(old,f,1024*1024)
                    t=io.StringIO(newline='');w=csv.DictWriter(t,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writerows(events);f.write(t.getvalue().encode())
                else:
                    with src.open('rb') as old:shutil.copyfileobj(old,f,1024*1024)
                f.flush();os.fsync(f.fileno())
            os.chmod(tmp,dst.stat().st_mode&0o777)
            if name!='CHECK_EVENTS.tsv':assert sha(tmp)==sha(src)
            else:
                h=hashlib.sha256()
                with tmp.open('rb') as f:
                    remaining=before[name]['bytes']
                    while remaining:
                        b=f.read(min(remaining,1024*1024));assert b;h.update(b);remaining-=len(b)
                assert h.hexdigest()==before[name]['sha256']
            expected=ident(tmp);os.replace(tmp,dst)
            assert sha(dst)==expected['sha256'] and dst.stat().st_size==expected['bytes']
            result['steps'].append({'path':name,'actual_published_utc':now(),'after':ident(dst),'stage':ident(src),'exact_stage_bytes':name!='CHECK_EVENTS.tsv'})
            with (D/'ACTUAL_TRANSACTION_STEPS.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(result['steps'][-1],ensure_ascii=False)+'\n');f.flush();os.fsync(f.fileno())
        result['actual_completed_utc']=now();result['status']='PASS_PUBLISHED_INDEPENDENT_READBACK_PENDING'
        proposals=[json.loads(line) for line in (P/'PROPOSED_INVENTORY_AMENDMENTS_V2.jsonl').open()]
        assert len(proposals)==17
        write(D/'APPLIED_AMENDMENT_COMMIT.json',{'actual_committed_utc':result['actual_completed_utc'],'proposal_event':'TOME-II-B-GEOMETRIC-TELEGRAM004-SCOPED-V2-20261206','scope':'All seventeen exact staged before/after amendment records are now published in the canonical inventory. Their original staged timestamps/statuses remain unchanged as historical proposal records.','row_ids':[x['row_id'] for x in proposals],'canonical_inventory':ident(R/'INVENTORY.tsv'),'canonical_amendment_history':ident(R/'records/INVENTORY_AMENDMENTS.jsonl')})
        write(D/'APPLICATION_RECEIPT.json',result)
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except BaseException as ex:
        result.update(status='FAILED_ACTUAL_PARTIAL_TRANSACTION_RETAINED',actual_failed_utc=now(),error=repr(ex),traceback=traceback.format_exc())
        write(D/'APPLICATION_FAILURE.json',result);raise
if __name__=='__main__':main()
