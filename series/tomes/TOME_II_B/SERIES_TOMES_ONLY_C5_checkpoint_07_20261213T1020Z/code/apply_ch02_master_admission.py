#!/usr/bin/env python3
"""Validate/simulate the exact Chapter2 admission; apply only with root approval.

Default: read-only validation. --simulate writes only to an outside directory.
--apply additionally requires an approval JSON pinning the three proposal hashes.
Existing source/statement fields and unaffected raw TSV records are immutable.
CHECK_EVENTS is never rewritten. Previous amendment bytes remain an exact prefix.
"""
from __future__ import annotations
import argparse, csv, hashlib, io, json, os, shutil, tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PROTECTED={'row_id','source','source_id','kind','statement'}
ALLOWED={'place','printed_label','status','checks','credited_to','reason'}

def sha(b):return hashlib.sha256(b).hexdigest()
def js(obj):return json.dumps(obj,ensure_ascii=False,sort_keys=True)
def read_records(raw):
    text=raw.decode('utf-8');lines=text.splitlines(keepends=True)
    reader=csv.reader(io.StringIO(text,newline=''),delimiter='\t')
    fields=next(reader);last=reader.line_num;header=''.join(lines[:last]).encode('utf-8')
    rows=[];chunks=[]
    for data in reader:
        assert len(data)==len(fields),('malformed TSV row',reader.line_num)
        rows.append(dict(zip(fields,data)))
        chunks.append(''.join(lines[last:reader.line_num]).encode('utf-8'));last=reader.line_num
    assert header+b''.join(chunks)==raw,'raw record boundary reconstruction failed'
    return fields,rows,header,chunks
def encode(row,fields):
    s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=fields,delimiter='\t',lineterminator='\n')
    w.writerow(row);return s.getvalue().encode('utf-8')
def atomic_write(path,raw):
    fd,tmp=tempfile.mkstemp(prefix=path.name+'.',dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)

def build(root,proposal):
    receiptpath=proposal/'CH02_MASTER_ADMISSION_PROPOSAL_RECEIPT.json'
    rb=receiptpath.read_bytes();r=json.loads(rb)
    assert sha(Path(__file__).read_bytes())==r['safe_apply_program_sha256'],'apply program differs from the reviewed proposal'
    names=['CH02_ADMISSION_AMENDMENTS_PROPOSED.jsonl','CH02_ADMISSION_NEW_ROWS.tsv']
    pb={n:(proposal/n).read_bytes() for n in names}
    for n,b in pb.items():assert sha(b)==r['outputs_sha256']['records/'+n],('proposal hash mismatch',n)
    for rel,h in r['chapter_sha256'].items():
        assert sha((root/rel).read_bytes())==h,('chapter changed since reviewed proposal',rel)
    invpath=root/'INVENTORY.tsv';ampath=root/'records/INVENTORY_AMENDMENTS.jsonl';evpath=root/'CHECK_EVENTS.tsv'
    inv=invpath.read_bytes();am=ampath.read_bytes();ev=evpath.read_bytes()
    assert sha(inv)==r['input_sha256']['INVENTORY.tsv'],'inventory baseline changed'
    assert sha(am)==r['input_sha256']['records/INVENTORY_AMENDMENTS.jsonl'],'amendment baseline changed'
    evlen=r['master_input_bytes']['CHECK_EVENTS.tsv']
    assert len(ev)>=evlen and sha(ev[:evlen])==r['input_sha256']['CHECK_EVENTS.tsv'], 'original event bytes changed; append-only later events are permitted'
    ef,er,_,_=read_records(ev)
    assert len({x['event_id'] for x in er})==len(er),'event_id collision'
    fields,old,header,chunks=read_records(inv);byid={x['row_id']:x for x in old}
    assert len(byid)==len(old),'existing row_id collision'
    amendments=[json.loads(s) for s in pb[names[0]].decode().splitlines()]
    assert len({x['row_id'] for x in amendments})==len(amendments),'duplicate amendment'
    changes={}
    for a in amendments:
        rid=a['row_id'];assert rid in byid,('missing amendment row',rid)
        before=byid[rid]
        assert sha(js(before).encode())==a['before_row_sha256'],('amendment row changed',rid)
        assert sha(before['statement'].encode())==a['preserved_statement_sha256'],('statement changed',rid)
        assert set(a['set'])<=ALLOWED,('protected/unexpected field mutation',rid,set(a['set'])-ALLOWED)
        after={**before,**a['set']}
        assert all(after[k]==before[k] for k in PROTECTED)
        changes[rid]=after
    nf,new,_,_=read_records(pb[names[1]])
    assert nf==fields,'new-row schema mismatch'
    newids=[x['row_id'] for x in new]
    assert len(set(newids))==len(newids) and not(set(newids)&set(byid)),'new row_id collision'
    # Validate that every claimed current event actually exists; exact event rows
    # are further pinned by the original CHECK_EVENTS byte-prefix check above.
    eventids={x['event_id'] for x in er}
    for row in list(changes.values())+new:
        q=json.loads(row['checks'])
        assert set(q.get('current_run_events',[]))<=eventids,('unknown event',row['row_id'])
    updated=header+b''.join(encode(changes[x['row_id']],fields) if x['row_id'] in changes else c for x,c in zip(old,chunks))
    if updated and not updated.endswith(b'\n'):updated+=b'\n'
    updated+=b''.join(encode(x,fields) for x in new)
    _,parsed,_,newchunks=read_records(updated)
    assert len(parsed)==len(old)+len(new)
    assert len({x['row_id'] for x in parsed})==len(parsed)
    for i,(before,raw) in enumerate(zip(old,chunks)):
        after=parsed[i]
        assert all(before[k]==after[k] for k in PROTECTED),('original statement/source altered',before['row_id'])
        if before['row_id'] not in changes:
            assert raw==newchunks[i],('unaffected raw record altered',before['row_id'])
    hashes={'proposal_receipt_sha256':sha(rb),'new_rows_sha256':sha(pb[names[1]]),'amendments_sha256':sha(pb[names[0]])}
    return dict(root=root,proposal=proposal,receipt=r,hashes=hashes,old_inventory=inv,old_amendments=am,
      events=ev,new_inventory=updated,new_rows=new,amendments=amendments,
      counts={'old_inventory_rows':len(old),'new_inventory_rows':len(parsed),'amended_existing_rows':len(changes),
              'added_rows':len(new),'unaffected_original_records_preserved_byte_for_byte':len(old)-len(changes),
              'event_rows_preserved':len(er),'event_bytes_preserved':len(ev),
              'post_proposal_event_rows':len(er)-r['counts']['event_rows_before']})

def ledger_bytes(data,approval,at):
    additions=[]
    for row in data['new_rows']:
        additions.append({'row_id':row['row_id'],'set':row,'operation':'append admitted Chapter2 occurrence row',
          'applied_utc':at,'approval':approval,'proposal_receipt_sha256':data['hashes']['proposal_receipt_sha256']})
    for a in data['amendments']:
        b=dict(a);b['proposed_operation']=b.pop('operation');b['operation']='apply exact root-approved Chapter2 admission'
        b.update(applied_utc=at,approval=approval,proposal_receipt_sha256=data['hashes']['proposal_receipt_sha256']);additions.append(b)
    prefix=data['old_amendments']
    if prefix and not prefix.endswith(b'\n'):prefix+=b'\n'
    raw=prefix+''.join(json.dumps(a,ensure_ascii=False)+'\n' for a in additions).encode()
    assert raw.startswith(data['old_amendments'])
    return raw

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,default=ROOT)
    ap.add_argument('--proposal-dir',type=Path)
    ap.add_argument('--simulate',type=Path)
    ap.add_argument('--apply',action='store_true')
    ap.add_argument('--approval',type=Path)
    ns=ap.parse_args();root=ns.root.resolve();proposal=(ns.proposal_dir or root/'records').resolve()
    assert not(ns.simulate and ns.apply),'choose simulation or actual apply'
    data=build(root,proposal);at=datetime.now(timezone.utc).isoformat()
    result={'at_utc':at,'mode':'read-only validation','proposal_hashes':data['hashes'],'counts':data['counts'],
      'before_sha256':{'INVENTORY.tsv':sha(data['old_inventory']),'CHECK_EVENTS.tsv':sha(data['events']),
                       'records/INVENTORY_AMENDMENTS.jsonl':sha(data['old_amendments'])},
      'proposed_inventory_sha256':sha(data['new_inventory']),'actual_master_mutations':0}
    if ns.simulate:
        out=ns.simulate.resolve();assert out!=root and root not in out.parents,'simulation must be outside the tome'
        out.mkdir(parents=True,exist_ok=True)
        simulated_approval={'simulation_only':True,'not_root_approval':True}
        ledger=ledger_bytes(data,simulated_approval,at)
        for name,raw in [('INVENTORY.tsv',data['new_inventory']),('CHECK_EVENTS.tsv',data['events']),('INVENTORY_AMENDMENTS.jsonl',ledger)]:
            (out/name).write_bytes(raw)
        result.update(mode='outside-tree simulation',simulation_directory=str(out),
          simulation_sha256={p.name:sha(p.read_bytes()) for p in out.iterdir() if p.is_file()})
        (out/'CH02_ADMISSION_SIMULATION.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    if ns.apply:
        assert ns.approval,'--apply requires an actual root approval receipt'
        approval=json.loads(ns.approval.read_text())
        assert approval.get('approved_by')=='/root' and approval.get('decision')=='approve concrete Chapter2 mathematical admission','not an explicit concrete root approval'
        assert approval.get('approved_utc') and approval.get('authorization_message'),'approval chronology/message missing'
        for k,v in data['hashes'].items():assert approval.get(k)==v,('approval does not pin this proposal',k)
        # Revalidate immediately before preparation and commit. There is no event
        # rewrite, even if root has appended new events after the approved baseline.
        assert (root/'INVENTORY.tsv').read_bytes()==data['old_inventory']
        assert (root/'records/INVENTORY_AMENDMENTS.jsonl').read_bytes()==data['old_amendments']
        assert (root/'CHECK_EVENTS.tsv').read_bytes()==data['events']
        backup=root.parent/'tmp_ch02_admission_backups'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
        backup.mkdir(parents=True,exist_ok=False)
        for n,b in [('INVENTORY.tsv',data['old_inventory']),('INVENTORY_AMENDMENTS.jsonl',data['old_amendments']),('CHECK_EVENTS.tsv',data['events'])]:(backup/n).write_bytes(b)
        ledger=ledger_bytes(data,{'path':str(ns.approval),'sha256':sha(ns.approval.read_bytes())},at)
        try:
            atomic_write(root/'INVENTORY.tsv',data['new_inventory'])
            atomic_write(root/'records/INVENTORY_AMENDMENTS.jsonl',ledger)
            assert (root/'CHECK_EVENTS.tsv').read_bytes()==data['events'],'event file changed concurrently; no admission accepted'
            assert (root/'INVENTORY.tsv').read_bytes()==data['new_inventory']
            assert (root/'records/INVENTORY_AMENDMENTS.jsonl').read_bytes()==ledger
        except BaseException:
            if (root/'INVENTORY.tsv').read_bytes()==data['new_inventory']:atomic_write(root/'INVENTORY.tsv',data['old_inventory'])
            if (root/'records/INVENTORY_AMENDMENTS.jsonl').read_bytes()==ledger:atomic_write(root/'records/INVENTORY_AMENDMENTS.jsonl',data['old_amendments'])
            raise
        result.update(mode='applied after exact root approval',actual_master_mutations=2,backup=str(backup),
          approval_receipt=str(ns.approval),approval_sha256=sha(ns.approval.read_bytes()),
          after_sha256={'INVENTORY.tsv':sha(data['new_inventory']),'CHECK_EVENTS.tsv':sha(data['events']),
                        'records/INVENTORY_AMENDMENTS.jsonl':sha(ledger)})
        (root/'records/CH02_MASTER_ADMISSION_APPLIED.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
