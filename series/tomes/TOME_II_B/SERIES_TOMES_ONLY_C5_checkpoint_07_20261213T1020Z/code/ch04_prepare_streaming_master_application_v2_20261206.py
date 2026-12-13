"""Preserve the uncommitted v1 and produce a bounded-memory root application."""
from pathlib import Path
import hashlib,json,datetime,difflib
R=Path(__file__).resolve().parents[1]
src=R/'code/ch04_apply_quaternionic_apolar_masters_v1_20261206.py'
dst=R/'code/ch04_apply_quaternionic_apolar_masters_v2_20261206.py'
s=src.read_text();original=s
def replace(old,new):
    global s
    assert s.count(old)==1,(old[:90],s.count(old))
    s=s.replace(old,new)
replace('import csv,datetime,hashlib,io,json,os,re,shutil,tempfile','import csv,datetime,hashlib,io,json,os,re,shutil,tempfile,itertools,resource')
s=s.replace('CH04_QUATERNIONIC_APOLAR_MASTER_APPLICATION_V1_20261206','CH04_QUATERNIONIC_APOLAR_MASTER_APPLICATION_V2_20261206')
s=s.replace('QUAT-APOLAR-ROOT-V1-20261206-','QUAT-APOLAR-ROOT-V2-20261206-')
s=s.replace('CH04_QUATERNIONIC_APOLAR_ROOT_APPLICATION_V1','CH04_QUATERNIONIC_APOLAR_ROOT_APPLICATION_V2')
replace('def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()', '''def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()''')
replace('''class CapturedLines:
    def __init__(self,text):self.f=io.StringIO(text,newline='');self.parts=[]
    def __iter__(self):return self
    def __next__(self):
        s=next(self.f);self.parts.append(s);return s
    def take(self):s=''.join(self.parts);self.parts=[];return s.encode()
def raw_records(data):
    lines=CapturedLines(data.decode());reader=csv.reader(lines,delimiter='\\t')
    fields=next(reader);header=lines.take();out=[]
    for row in reader:
        raw=lines.take();assert len(row)==len(fields)
        out.append((dict(zip(fields,row)),raw))
    return fields,header,out''','''class CapturedLines:
    def __init__(self,f):self.f=f;self.parts=[]
    def __iter__(self):return self
    def __next__(self):
        s=next(self.f);self.parts.append(s);return s
    def take(self):s=''.join(self.parts);self.parts=[];return s.encode('utf-8')
def raw_records(p):
    with p.open('r',encoding='utf-8',newline='') as f:
        lines=CapturedLines(f);reader=csv.reader(lines,delimiter='\\t')
        fields=next(reader);yield fields,None,lines.take()
        for row in reader:
            raw=lines.take();assert len(row)==len(fields)
            yield fields,dict(zip(fields,row)),raw
def rows(p):
    with p.open('r',encoding='utf-8',newline='') as f:
        yield from csv.DictReader(f,delimiter='\\t')
def stage_append(stage,name,suffix):
    p=stage/name;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:
        with (R/name).open('rb') as source:shutil.copyfileobj(source,f,1024*1024)
        f.write(suffix)
    return p
def prefix_sha(p,length):
    h=hashlib.sha256();left=length
    with p.open('rb') as f:
        while left:
            b=f.read(min(left,1024*1024));assert b
            h.update(b);left-=len(b)
    return h.hexdigest()''')
replace("    started=now();assert not D.exists();D.mkdir()", "    resource.setrlimit(resource.RLIMIT_AS,(192*1024*1024,192*1024*1024))\n    started=now();assert not D.exists();D.mkdir()")
replace("    before_bytes={item['path']:(R/item['path']).read_bytes() for item in inputs['master_fingerprints']}", "    before_fingerprints={item['path']:item for item in inputs['master_fingerprints']}")
replace("    invfields,invheader,oldraw=raw_records(before_bytes['INVENTORY.tsv'])\n    old={r['row_id']:r for r,_ in oldraw}", "    inviter=raw_records(R/'INVENTORY.tsv');invfields,_,invheader=next(inviter)\n    oldkeys=set();original_index_ids=[];selected_actual={};targetkeys={r['row_id'] for r in inputs['selected_before_inventory_rows']}\n    for _,row,raw in inviter:\n        assert row['row_id'] not in oldkeys;oldkeys.add(row['row_id'])\n        if row['source']=='index':original_index_ids.append(row['source_id'])\n        if row['row_id'] in targetkeys:selected_actual[row['row_id']]=row\n    assert len(oldkeys)==9756 and len(original_index_ids)==8436")
replace("    assert len(selected)==4 and all(old[k]==r for k,r in selected.items())", "    assert len(selected)==4 and selected_actual==selected")
replace("    assert set(new)-set(old)=={r['row_id'] for r in proposals if r['row_id'].startswith('TOME-II-B-CH04-QUAT-')}", "    assert set(new)-oldkeys=={r['row_id'] for r in proposals if r['row_id'].startswith('TOME-II-B-CH04-QUAT-')}")
replace("    current_events=readrows(R/'CHECK_EVENTS.tsv');old_event_ids={e['event_id'] for e in current_events}", "    old_event_ids={e['event_id'] for e in rows(R/'CHECK_EVENTS.tsv')}")
start=s.index('    # Reuse every untouched serialized record verbatim, including quoted multiline fields.')
end=s.index('    links=readrows',start)
s=s[:start]+'''    # Stream individual raw records; no full master byte or row dictionary is retained.
    stage=Path(tempfile.mkdtemp(prefix='tome_quaternionic_master_application_v2_',dir='/tmp'))
    invpath=stage/'INVENTORY.tsv';changed=[]
    with invpath.open('xb') as f:
        source=raw_records(R/'INVENTORY.tsv');fields,_,header=next(source)
        assert fields==invfields and header==invheader;f.write(header)
        for _,row,raw in source:
            key=row['row_id']
            if key in selected:f.write(serialize([new[key]],invfields));changed.append(key)
            else:f.write(raw)
        for row in proposals:
            if row['row_id'] not in oldkeys:f.write(serialize([row],invfields))
    assert set(changed)==set(selected)
    # Pairwise reread proves exact preservation of every historical unaffected record.
    original=raw_records(R/'INVENTORY.tsv');updated=raw_records(invpath)
    assert next(original)==next(updated)
    untouched=0;seen=set();index_after=[];total=0
    for fields,oldrow,oldraw in original:
        newfields,newrow,newraw=next(updated)
        assert fields==newfields and oldrow['row_id']==newrow['row_id']
        key=oldrow['row_id'];assert key not in seen;seen.add(key);total+=1
        if key in selected:assert newrow==new[key]
        else:assert oldrow==newrow and oldraw==newraw;untouched+=1
        if newrow['source']=='index':index_after.append(newrow['source_id'])
    added=[]
    for fields,row,raw in updated:
        key=row['row_id'];assert key not in seen and row==new[key]
        seen.add(key);total+=1;added.append(key)
        if row['source']=='index':index_after.append(row['source_id'])
    assert total==9764 and untouched==9752 and len(added)==8
    assert index_after==original_index_ids
    event_fields=inputs['event_fields']
    stage_append(stage,'CHECK_EVENTS.tsv',serialize(events,event_fields,newline='\\r\\n'))
    literature=readrows(P/'LITERATURE_PROPOSED.tsv');assert len(literature)==6
    old_lit={r['identifier'] for r in rows(R/'LITERATURE.tsv')};assert not old_lit.intersection(r['identifier'] for r in literature)
    assert next(r for r in literature if r['identifier']=='CH04quatOwnPositiveForms2026')['authors']==''
    stage_append(stage,'LITERATURE.tsv',serialize(literature,inputs['literature_fields'],newline='\\r\\n'))
''' + s[end:]
replace("    outputs={'INVENTORY.tsv':new_inv,'CHECK_EVENTS.tsv':new_events,'LIBRARY_LINKS.tsv':new_links,'LITERATURE.tsv':new_lit,'records/INVENTORY_AMENDMENTS.jsonl':before_bytes['records/INVENTORY_AMENDMENTS.jsonl']+amendment_suffix}", "    (stage/'LIBRARY_LINKS.tsv').write_bytes(new_links)\n    stage_append(stage,'records/INVENTORY_AMENDMENTS.jsonl',amendment_suffix)\n    outputs=('INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','LITERATURE.tsv','records/INVENTORY_AMENDMENTS.jsonl')\n    for name in ('CHECK_EVENTS.tsv','LITERATURE.tsv','records/INVENTORY_AMENDMENTS.jsonl'):\n        item=before_fingerprints[name];assert prefix_sha(stage/name,item['bytes'])==item['sha256']")
replace('''    stage=Path(tempfile.mkdtemp(prefix='tome_quaternionic_master_application_',dir='/tmp'))
    staged={}
    for name,data in outputs.items():
        p=stage/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
        staged[name]={'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'external_path':str(p)}
        assert sha(p)==staged[name]['sha256']''','''    staged={}
    for name in outputs:
        p=stage/name
        staged[name]={'bytes':p.stat().st_size,'sha256':sha(p),'external_path':str(p)}''')
replace('''    for name,data in outputs.items():assert (R/name).read_bytes()==data
    assert (R/'CHECK_EVENTS.tsv').read_bytes().startswith(before_bytes['CHECK_EVENTS.tsv'])
    counts={n:len(readrows(R/n)) for n in ('INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','LITERATURE.tsv')}''','''    for name in outputs:
        assert sha(R/name)==staged[name]['sha256'] and (R/name).stat().st_size==staged[name]['bytes']
    for name in ('CHECK_EVENTS.tsv','LITERATURE.tsv','records/INVENTORY_AMENDMENTS.jsonl'):
        item=before_fingerprints[name];assert prefix_sha(R/name,item['bytes'])==item['sha256']
    counts={n:sum(1 for _ in rows(R/n)) for n in ('INVENTORY.tsv','CHECK_EVENTS.tsv','LIBRARY_LINKS.tsv','LITERATURE.tsv')}''')
replace("'external_stage':str(stage)}", "'external_stage':str(stage),'address_space_cap_bytes':192*1024*1024,'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'prior_v1_exit':137,'prior_v1_publication_performed':False}")
assert 'before_bytes' not in s and 'new_inv' not in s and 'old.items()' not in s
compile(s,str(dst),'exec')
assert not dst.exists();dst.write_text(s)
d=R/'records/CH04_QUATERNIONIC_APOLAR_MASTER_APPLICATION_V1_20261206'
failure={'observed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'process_exit':137,'cause':'OS termination; memory exhaustion suspected, not proven','actual_created_files_before_record':[{'path':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in d.iterdir() if p.is_file()],'publication_journal_exists':False,'all_five_master_hashes_reverified_unchanged':True,'successor':'code/'+dst.name,'successor_address_space_cap_bytes':192*1024*1024,'change':'Stream individual TSV records and file prefixes; preserve all proposed mathematical scopes and validation obligations.'}
assert not (d/'PUBLICATION_JOURNAL.jsonl').exists()
(d/'TERMINATION_AND_NO_PUBLICATION_RECEIPT.json').write_text(json.dumps(failure,indent=2)+'\n')
(d/'V1_TO_V2_STREAMING.diff').write_text(''.join(difflib.unified_diff(original.splitlines(True),s.splitlines(True),fromfile=src.name,tofile=dst.name)))
print(json.dumps({'successor':str(dst),'bytes':dst.stat().st_size,'sha256':hashlib.sha256(dst.read_bytes()).hexdigest(),'failure_record':failure},indent=2))
