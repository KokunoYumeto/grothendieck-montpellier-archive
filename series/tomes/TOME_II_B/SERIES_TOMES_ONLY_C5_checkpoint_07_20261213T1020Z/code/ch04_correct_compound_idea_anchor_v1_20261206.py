"""Give the partial compound IDEA one real printed anchor and retain all detailed placements."""
from pathlib import Path
import csv,datetime,hashlib,io,json,os,resource,runpy,shutil,tempfile
resource.setrlimit(resource.RLIMIT_AS,(128*1024*1024,128*1024*1024))
R=Path(__file__).resolve().parents[1]
H=runpy.run_path(str(R/'code/ch04_apply_quaternionic_apolar_masters_v2_20261206.py'))
sha,raw_records,serialize=H['sha'],H['raw_records'],H['serialize']
D=R/'records/CH04_QUATERNIONIC_APOLAR_SINGLE_ANCHOR_CORRECTION_V1_20261206'
assert not D.exists();D.mkdir()
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
paths=['INVENTORY.tsv','CHECK_EVENTS.tsv','records/INVENTORY_AMENDMENTS.jsonl']
before={n:{'bytes':(R/n).stat().st_size,'sha256':sha(R/n)} for n in paths}
receipt=json.loads((R/'records/CH04_QUATERNIONIC_APOLAR_MASTER_APPLICATION_V2_20261206/APPLICATION_RECEIPT.json').read_text())
for n in paths:
    expected=next(x for x in receipt['after'] if x['path']==n)
    assert before[n]=={k:expected[k] for k in ['bytes','sha256']}
key='IDEA-3c42befe44a86eb6';event_id='TOME-II-B-CH04-QUAT-APOLAR-IDEA-SINGLE-ANCHOR-20261206'
stage=Path(tempfile.mkdtemp(prefix='tome_idea_anchor_',dir='/tmp'))
oldrow=None;afterrow=None;offset=0;record_offset=None;oldraw=None;newraw=None;count=0
with (stage/'INVENTORY.tsv').open('xb') as f:
    source=raw_records(R/'INVENTORY.tsv');fields,_,header=next(source);f.write(header);offset+=len(header)
    for _,row,raw in source:
        count+=1
        if row['row_id']==key:
            assert oldrow is None and row['status'].startswith('partially placed;')
            oldrow=dict(row);oldraw=raw;record_offset=offset
            details=row['printed_label'].split('; ')
            assert details==['lem:ch04-quaternionic-joint-inverse','thm:ch04-quaternionic-boundary','ex:ch04-apolar-real-wall']
            checks=json.loads(row['checks']);checks['detailed_printed_labels']=details
            checks['single_anchor_correction']={'recorded_utc':started,'printed_label_before_exact':row['printed_label'],'printed_label_after':'sec:ch04-quaternionic-cones','reason':'The inventory field holds one actual LaTeX label. The three component labels and their exact compiled placements remain in this metadata; the compound IDEA status remains partial.'}
            checks['current_run_events']=list(dict.fromkeys(checks['current_run_events']+[event_id]))
            row['printed_label']='sec:ch04-quaternionic-cones';row['checks']=json.dumps(checks,ensure_ascii=False,separators=(',',':'))
            row['reason']+='\n\nSingle-anchor correction for IDEA-3c42befe44a86eb6: the quaternionic section is the one printed anchor; the joint inverse estimate, boundary theorem and apolar example remain individually identified in checks.detailed_printed_labels and compiled_placements. The broader geometric and supersingular parts of this IDEA remain unresolved, as its unchanged partial status states.'
            afterrow=row;newraw=serialize([row],fields);f.write(newraw)
        else:f.write(raw)
        offset+=len(raw)
assert count==9764 and oldrow is not None
(D/'IDEA_BEFORE_RECORD.tsv').write_bytes(oldraw);(D/'IDEA_AFTER_RECORD.tsv').write_bytes(newraw)
(D/'IDEA_BEFORE_AFTER.json').write_text(json.dumps({'before':oldrow,'after':afterrow},ensure_ascii=False,indent=2)+'\n')
# Reconstruct the entire preceding inventory hash by one inverse splice.
h=hashlib.sha256()
with (stage/'INVENTORY.tsv').open('rb') as f:
    left=record_offset
    while left:
        b=f.read(min(left,1048576));assert b;left-=len(b);h.update(b)
    assert f.read(len(newraw))==newraw;h.update(oldraw)
    for b in iter(lambda:f.read(1048576),b''):h.update(b)
assert h.hexdigest()==before['INVENTORY.tsv']['sha256']
with (R/'CHECK_EVENTS.tsv').open(newline='') as f:
    reader=csv.DictReader(f,delimiter='\t');event_fields=reader.fieldnames
    assert all(r['event_id']!=event_id for r in reader)
event={'event_id':event_id,'statement_id':'sec:ch04-quaternionic-cones','date':'2026-12-06','who':H['WHO'],'type':'used and rechecked in this run','outcome':'The unmodified supplied checker identified a semicolon-separated compound printed_label in the partial IDEA. It is now the one actual section label; all three detailed theorem/example labels and pages remain in checks. The complete statement, historical checks, attribution and partial status are unchanged. This is a documentary anchor correction, not new mathematical admission.','record':'records/CH04_QUATERNIONIC_APOLAR_SINGLE_ANCHOR_CORRECTION_V1_20261206/RECEIPT.json','provenance':'Actual checker20:34:21.715333–20:34:33.076472 UTC, exactly one missing-label diagnostic; original checker bytes unchanged. Correction started '+started,'source_ids':oldrow['source_id']}
amendment={'event':'CH04_COMPOUND_IDEA_SINGLE_ANCHOR_CORRECTION_V1','recorded_utc':started,'row_id':key,'before_record':oldrow,'after_record':afterrow,'reason':'One printed_label must name one real LaTeX anchor; preserve all component placements in structured checks. No change of mathematical scope or partial status.','chapter_admitted':False}
suffixes={'CHECK_EVENTS.tsv':serialize([event],event_fields,newline='\r\n'),'records/INVENTORY_AMENDMENTS.jsonl':(json.dumps(amendment,ensure_ascii=False,separators=(',',':'))+'\n').encode()}
for name,suffix in suffixes.items():
    p=stage/name;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as out:
        with (R/name).open('rb') as src:shutil.copyfileobj(src,out,1048576)
        out.write(suffix)
    assert H['prefix_sha'](p,before[name]['bytes'])==before[name]['sha256']
    (D/('APPENDED_EVENT.tsv' if name=='CHECK_EVENTS.tsv' else 'APPENDED_AMENDMENT.jsonl')).write_bytes(suffix)
plan={'started_utc':started,'before':before,'inventory_inverse_splice':{'record_offset':record_offset,'current_record_bytes':len(newraw),'old_record_bytes':len(oldraw),'old_record':'IDEA_BEFORE_RECORD.tsv','reconstructed_previous_full_inventory_sha256':h.hexdigest()},'external_stage':str(stage)}
(D/'PREPUBLICATION_PLAN.json').write_text(json.dumps(plan,indent=2)+'\n')
for name in paths:
    assert sha(R/name)==before[name]['sha256']
    dst=R/name;tmp=dst.with_name(dst.name+'.single_anchor_tmp');assert not tmp.exists()
    with tmp.open('xb') as out:
        with (stage/name).open('rb') as src:shutil.copyfileobj(src,out,1048576)
    os.chmod(tmp,dst.stat().st_mode&0o777);assert sha(tmp)==sha(stage/name);os.replace(tmp,dst)
    with (D/'PUBLICATION_JOURNAL.jsonl').open('a') as f:f.write(json.dumps({'path':name,'sha256':sha(dst),'published_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})+'\n')
after={n:{'bytes':(R/n).stat().st_size,'sha256':sha(R/n)} for n in paths}
assert sum(1 for _ in H['rows'](R/'CHECK_EVENTS.tsv'))==18769
result={**plan,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'after':after,'inventory_rows':9764,'event_rows':18769,'all_other_inventory_records_byte_exact':9763,'mathematical_status_changed':False,'chapter_admitted':False}
(D/'RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n')
with (R/'REPORT.md').open('a') as f:f.write('\n\n### Compound IDEA single-anchor correction — '+result['completed_utc']+'\n\nThe unchanged supplied checker found exactly one inventory label issue: the partial quaternionic IDEA listed three labels in its single printed_label field. Its anchor is now sec:ch04-quaternionic-cones; the three component labels and their compiled pages remain in structured checks. The exact before record and a verified inverse splice recover the preceding whole inventory hash. All9,763 other serialized rows are unchanged. One documentary event and amendment were appended. The mathematical status remains partial; the earlier review31 correctly records the mathematical scope, while this later anchor correction changes only documentary placement.\n')
print(json.dumps(result,indent=2))
