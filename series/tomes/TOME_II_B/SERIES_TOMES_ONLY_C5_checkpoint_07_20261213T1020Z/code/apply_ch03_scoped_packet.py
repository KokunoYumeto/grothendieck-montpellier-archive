#!/usr/bin/env python3
"""Apply only an exact root-approved Chapter3 scoped packet.

Default is read-only validation. This program has not been run at preparation.
It preserves every unaffected raw record, the entire CHECK_EVENTS byte prefix,
all source/statement fields of existing rows, and amendment chronology. OPEN
global proposed statements remain OPEN; applying placements is not a proof.
The recorded multi-file transaction supports manual recovery after interruption;
it is not claimed to be a crash-atomic filesystem transaction.
"""
from __future__ import annotations
import argparse, collections, csv, hashlib, io, json, os, re, tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PROTECTED={'row_id','source','source_id','kind','statement'}
ALLOWED={'place','printed_label','status','checks','credited_to','reason'}
FILES=['INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','records/INVENTORY_AMENDMENTS.jsonl']
OPEN_ROWS={'DRAFT-CAND-CH03-3c4f3f86b6abf33c','DRAFT-CAND-CH03-f9868c2e8cbd9e0d','DRAFT-CAND-CH03-18074588a6a7a740','DRAFT-CAND-CH03-f186b31b50a8dcbb'}
CH1_LABELS={'IDX-07923':'thm:special-bivariant-equivalence','ADD-952c685b03622ba6':'def:special-bivariant-system'}

def sha(b):return hashlib.sha256(b).hexdigest()
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def records(raw):
    text=raw.decode();lines=text.splitlines(keepends=True)
    r=csv.reader(io.StringIO(text,newline=''),delimiter='\t');fields=next(r)
    last=r.line_num;head=''.join(lines[:last]).encode();rows=[];chunks=[]
    for data in r:
        assert len(data)==len(fields),('malformed row',r.line_num)
        rows.append(dict(zip(fields,data)))
        chunks.append(''.join(lines[last:r.line_num]).encode());last=r.line_num
    assert head+b''.join(chunks)==raw
    return fields,rows,head,chunks
def encode(row,fields):
    s=io.StringIO(newline='');csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n').writerow(row)
    return s.getvalue().encode()
def json_value(s):
    try:return json.loads(s)
    except (ValueError,TypeError):return s
def subsequence(a,b):
    it=iter(b)
    return all(any(x==y for y in it) for x in a)
def preserves(old,new):
    if old==new:return True
    if isinstance(new,dict):
        if any(preserves(old,v) for v in new.values()):return True
        if isinstance(old,dict):
            return all(k in new and (subsequence(v,new[k]) if isinstance(v,list) and isinstance(new[k],list) else preserves(v,new[k])) for k,v in old.items())
    if isinstance(old,list) and isinstance(new,list):return subsequence(old,new)
    if isinstance(new,str):
        parsed=json_value(new)
        if parsed!=new:return preserves(old,parsed)
    return False
def atomic(path,b):
    fd,tmp=tempfile.mkstemp(prefix=path.name+'.',dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as f:f.write(b);f.flush();os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)

def build(root,manifest_path):
    mb=manifest_path.read_bytes();m=json.loads(mb)
    assert m['safe_apply_program_sha256']==sha(Path(__file__).read_bytes())
    assert m['ready_for_exact_root_approval'] is True
    assert m['global_proposals_remain_open'] is True
    assert set(m['global_open_row_ids'])==OPEN_ROWS
    assert m['restored_chapter1_primary_labels']==CH1_LABELS
    raw={n:(root/n).read_bytes() for n in FILES}
    for n,b in raw.items():assert sha(b)==m['baseline_hashes'][n],('master baseline changed',n)
    for n,h in m['protected_source_hashes'].items():assert sha((root/n).read_bytes())==h,('source/build snapshot changed',n)
    payload={}
    for key,entry in m['payloads'].items():
        p=root/entry['path'];b=p.read_bytes();assert sha(b)==entry['sha256'],('packet changed',p)
        payload[key]=b
    f,old,head,chunks=records(raw['INVENTORY.tsv']);oldby={x['row_id']:x for x in old}
    assert len(oldby)==len(old)
    am=[json.loads(l) for l in payload['amendments'].decode().splitlines() if l.strip()]
    assert len({x['row_id'] for x in am})==len(am)
    changes={}
    for a in am:
        rid=a['row_id'];before=oldby[rid]
        assert sha(canonical(before).encode())==a['before_record_sha256']
        assert a['before_record']==before,'full historical row not preserved in packet'
        assert set(a['set'])<=ALLOWED
        assert all(isinstance(v,str) for v in a['set'].values()),('non-string TSV field',rid)
        after={**before,**a['set']}
        assert all(before[k]==after[k] for k in PROTECTED)
        assert preserves(json_value(before['checks']),json_value(after['checks'])),('old checks lost',rid)
        changes[rid]=after
    nf,new,_,_=records(payload['new_rows']);assert nf==f
    newids=[x['row_id'] for x in new]
    assert len(set(newids))==len(newids) and not(set(newids)&set(oldby))
    updated=head+b''.join(encode(changes[x['row_id']],f) if x['row_id'] in changes else c for x,c in zip(old,chunks))
    assert updated.endswith(b'\n')
    updated+=b''.join(encode(x,f) for x in new)
    _,future,_,futurechunks=records(updated)
    assert len(future)==len(old)+len(new)
    futureby={x['row_id']:x for x in future};assert len(futureby)==len(future)
    for i,x in enumerate(old):
        assert all(future[i][k]==x[k] for k in PROTECTED)
        if x['row_id'] not in changes:assert chunks[i]==futurechunks[i]
    reasons=collections.Counter(x['reason'].strip() for x in future)
    assert '' not in reasons and max(reasons.values())<=3
    for rid in m['global_open_row_ids']:
        assert futureby[rid]['status'].startswith('OPEN'),('global claim promoted',rid)
    for rid,lab in m['restored_chapter1_primary_labels'].items():
        assert futureby[rid]['printed_label']==lab
    ef,er,_,_=records(raw['CHECK_EVENTS.tsv']);pf,events,_,_=records(payload['new_events']);assert ef==pf
    eids={x['event_id'] for x in er};assert len(eids)==len(er)
    incoming=[x['event_id'] for x in events]
    assert len(set(incoming))==len(incoming) and not(set(incoming)&eids),'event collision'
    assert raw['CHECK_EVENTS.tsv'].endswith(b'\n')
    eventbytes=raw['CHECK_EVENTS.tsv']+b''.join(encode(x,ef) for x in events)
    assert eventbytes[:len(raw['CHECK_EVENTS.tsv'])]==raw['CHECK_EVENTS.tsv']
    eids.update(incoming)
    for x in list(changes.values())+new:
        checks=json_value(x['checks']);assert isinstance(checks,dict)
        assert set(checks.get('current_run_events',[]))<=eids,('unknown current event',x['row_id'])
    lk=lambda x:(x['eid'],x['tome'],x['label'])
    lf,lr,lh,lc=records(raw['LIBRARY_LINKS.tsv']);linkby={lk(x):x for x in lr};assert len(linkby)==len(lr)
    lnf,links,_,_=records(payload['library_links']);assert lf==lnf
    desired={lk(x):x for x in links};assert len(desired)==len(links)
    auxtext=(root/'TOME.aux').read_text()
    aux={m[1]:(m[2],m[3]) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}',auxtext)}
    for x in links:
        assert x['label'] in aux,('unknown backlink label',lk(x))
        assert (x['theorem_number'],x['page'])==aux[x['label']],('backlink differs from pinned aux',lk(x))
    linkbytes=lh+b''.join(encode(desired.get(lk(x),x),lf) if lk(x) in desired and desired[lk(x)]!=x else c for x,c in zip(lr,lc))
    linkbytes+=b''.join(encode(x,lf) for x in links if lk(x) not in linkby)
    _,futurelinks,_,futurelinkchunks=records(linkbytes)
    assert len({lk(x) for x in futurelinks})==len(futurelinks)
    for i,x in enumerate(lr):
        if lk(x) not in desired or desired[lk(x)]==x:assert lc[i]==futurelinkchunks[i]
    proposed={'INVENTORY.tsv':updated,'CHECK_EVENTS.tsv':eventbytes,'LIBRARY_LINKS.tsv':linkbytes}
    for n,b in proposed.items():assert sha(b)==m['expected_after_hashes'][n],('prepared result differs',n)
    return {'manifest':m,'manifest_bytes':mb,'before':raw,'proposed':proposed,'amendments':am,'new_rows':new,'new_events':events,'links':links,'counts':{'old_inventory_rows':len(old),'new_inventory_rows':len(future),'amended_rows':len(am),'added_rows':len(new),'original_events':len(er),'appended_events':len(events),'old_event_bytes_unchanged':len(raw['CHECK_EVENTS.tsv']),'unaffected_original_inventory_raw_records':len(old)-len(am),'not_printed_reason_max_reuse':max(reasons.values()),'link_rows_after':len(futurelinks)}}

def main():
    if not __debug__:raise RuntimeError('Optimized Python is forbidden: validation guards must remain enabled.')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=ROOT)
    ap.add_argument('--manifest',type=Path,required=True)
    ap.add_argument('--apply',action='store_true')
    ap.add_argument('--approval',type=Path)
    ns=ap.parse_args();root=ns.root.resolve();d=build(root,ns.manifest.resolve());now=datetime.now(timezone.utc).isoformat()
    result={'at_utc':now,'mode':'read-only validation','manifest_sha256':sha(d['manifest_bytes']),'counts':d['counts'],'master_changes':0,'global_proposals_remain_open':True,'chapter_admission_performed':False}
    if ns.apply:
        assert ns.approval,'explicit concrete root approval required'
        ab=ns.approval.read_bytes();a=json.loads(ab)
        assert a.get('approved_by')=='/root'
        assert a.get('decision')=='approve concrete Chapter3 scoped placement and evidence imports'
        assert a.get('manifest_sha256')==sha(d['manifest_bytes'])
        assert a.get('safe_apply_program_sha256')==sha(Path(__file__).read_bytes())
        assert a.get('authorization_message') and a.get('approved_utc')
        assert a.get('global_proposals_remain_open') is True
        for n,h in d['manifest']['protected_source_hashes'].items():assert sha((root/n).read_bytes())==h,('source/aux changed before commit',n)
        for n,b in d['before'].items():assert (root/n).read_bytes()==b,('concurrent change',n)
        history=[]
        for x in d['amendments']:
            history.append({**x,'operation':'apply root-approved Chapter3 exact scoped placement','applied_utc':now,'approval_sha256':sha(ab),'packet_sha256':sha(d['manifest_bytes']),'old_reason_preserved':x['before_record']['reason'],'old_checks_preserved':x['before_record']['checks'],'source002_ownership_history_preservation':'Full prior record retained, including any SOURCE002 ownership annotation.'})
        for x in d['new_rows']:
            history.append({'row_id':x['row_id'],'operation':'append root-approved Chapter3 exact obligation','set':x,'applied_utc':now,'approval_sha256':sha(ab),'packet_sha256':sha(d['manifest_bytes'])})
        prior=d['before']['records/INVENTORY_AMENDMENTS.jsonl'];assert prior.endswith(b'\n')
        ledger=prior+''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in history).encode()
        proposed={**d['proposed'],'records/INVENTORY_AMENDMENTS.jsonl':ledger}
        receipt=root/'records/CH03_SCOPED_APPLICATION_APPLIED.json'
        if receipt.exists():raise FileExistsError(receipt)
        pending=receipt.with_suffix('.pending.json')
        if pending.exists():raise FileExistsError(pending)
        lock=root/'records/CH03_SCOPED_APPLICATION.lock'
        lockfd=os.open(lock,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
        with os.fdopen(lockfd,'w') as f:f.write('Exact approved transaction preparing; preserve lock if interrupted.\n')
        # Backups and audit records are permanent deliverable history, not a
        # transient exception to source/check preservation.
        backup=root/'records/history'/('ch03_scoped_application_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'))
        staged={};committed=[];success=False;pending_owned=False;receipt_owned=False
        try:
            backup.mkdir(parents=True,exist_ok=False)
            for n,b in d['before'].items():(backup/Path(n).name).write_bytes(b)
            for n,b in proposed.items():
                fd,tmp=tempfile.mkstemp(prefix=Path(n).name+'.ch03-stage.',dir=(root/n).parent)
                with os.fdopen(fd,'wb') as f:f.write(b);f.flush();os.fsync(f.fileno())
                staged[n]=Path(tmp)
            result.update(mode='applied exact approved scoped packet',master_changes=4,approval_sha256=sha(ab),backup=str(backup),after_hashes={n:sha(b) for n,b in proposed.items()})
            with pending.open('x') as f:
                pending_owned=True;json.dump(result,f,ensure_ascii=False,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
            journal={'state':'prepared; completion only when APPLIED receipt exists','baseline_hashes':{n:sha(b) for n,b in d['before'].items()},'after_hashes':result['after_hashes'],'backup':str(backup),'staged_paths':{n:str(p) for n,p in staged.items()},'pending_receipt':str(pending),'approval_sha256':sha(ab)}
            (backup/'TRANSACTION_PREPARED.json').write_text(json.dumps(journal,indent=2)+'\n')
            for n,h in d['manifest']['protected_source_hashes'].items():assert sha((root/n).read_bytes())==h,('source/aux changed during preparation',n)
            for n,b in d['before'].items():assert (root/n).read_bytes()==b,('master changed during staging',n)
            for n in FILES:os.replace(staged[n],root/n);committed.append(n)
            for n,b in proposed.items():assert (root/n).read_bytes()==b
            assert (root/'CHECK_EVENTS.tsv').read_bytes().startswith(d['before']['CHECK_EVENTS.tsv'])
            assert (root/'records/INVENTORY_AMENDMENTS.jsonl').read_bytes().startswith(prior)
            # Exclusive publication: failure is inside the rollback transaction.
            os.link(pending,receipt);receipt_owned=True;pending.unlink();success=True
        except BaseException:
            # Also cover interruption immediately after link() but before the
            # Python ownership flag is assigned: our still-present pending
            # inode identifies the exclusively published receipt.
            same_owned_inode=(pending_owned and pending.exists() and receipt.exists() and os.path.samefile(pending,receipt))
            if receipt_owned or same_owned_inode:receipt.unlink()
            for n in reversed(committed):
                b=d['before'][n]
                if (root/n).read_bytes()==proposed[n]:
                    revert=(root/n).with_name(Path(n).name+'.ch03-revert')
                    os.link(backup/Path(n).name,revert);os.replace(revert,root/n)
            raise
        finally:
            for p in staged.values():
                if p.exists():p.unlink()
            if pending_owned and pending.exists():pending.unlink()
            if success or all((root/n).read_bytes()==b for n,b in d['before'].items()):lock.unlink()
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
