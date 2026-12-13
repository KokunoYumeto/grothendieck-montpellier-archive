#!/usr/bin/env python3
"""Authorized mechanical primary-label normalization; no mathematical status edits."""
import csv,hashlib,importlib.util,io,json,re,shutil
from datetime import datetime,timezone
from pathlib import Path
T=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('admit',T/'code/apply_ch02_master_admission.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
h=lambda b:hashlib.sha256(b).hexdigest()
at=datetime.now(timezone.utc).isoformat()
inv=(T/'INVENTORY.tsv').read_bytes();ev=(T/'CHECK_EVENTS.tsv').read_bytes();am=(T/'records/INVENTORY_AMENDMENTS.jsonl').read_bytes()
fields,rows,header,chunks=m.read_records(inv)
actual=set()
for p in (T/'chapters').glob('*.tex'):actual.update(re.findall(r'\\label\{([^}]+)\}',p.read_text()))
overrides={
 'IDX-00517':'prop:ordinary-chow-rectangles','IDX-03358':'prop:ordinary-chow-rectangles',
 'IDX-00564':'prop:algebraic-multiple-family-category','IDX-00808':'prop:algebraic-multiple-family-category',
 'IDX-02345':'prop:algebraic-multiple-family-category',
 'IDX-00640':'cor:general-p-transpose-fails','IDX-00814':'cor:general-p-transpose-fails',
 'IDX-02347':'cor:general-p-transpose-fails','IDX-03528':'cor:general-p-transpose-fails',
 'IDX-00685':'known:generating-curve-hone','IDX-03544':'known:generating-curve-hone',
 'IDX-05862':'thm:integral-albanese-cylinder','IDX-05865':'thm:integral-albanese-cylinder',
 'IDX-05866':'thm:integral-albanese-cylinder','IDX-05869':'cor:ordinary-defect-all-intermediate',
 'IDX-05870':'thm:fixed-target-family-converse','IDX-05874':'thm:fixed-target-family-converse',
 'IDX-05875':'lem:generic-albanese-family-test','IDX-05882':'thm:effective-albanese-sixfold',
 'IDX-06715':'cor:effective-elliptic-cylinder','IDX-06716':'lem:quadric-primitive-cycle',
 'IDX-07006':'prop:albanese-product-kernels','IDX-07230':'thm:effective-albanese-sixfold',
 'IDX-07414':'lem:suslin-albanese-kernel','IDX-07589':'thm:albanese-fourfold-even-degree',
 'IDX-07590':'thm:fixed-target-family-converse','IDX-07591':'prop:ordinary-chow-rectangles',
 'IDX-07858':'prop:albanese-projective-bundle','IDX-07860':'thm:all-albanese-parameters',
 'IDX-07863':'thm:integral-albanese-cylinder',
 'CH02-SRC-7819000c70293fea':'prop:algebraic-multiple-family-category',
 'CH02-SRC-34dda1f445333baf':'known:generating-curve-hone',
 'CH02-SRC-752da14c13543ee8':'eq:bloch-torsion-class',
 'CH02-SRC-3eb03fa0bf50224d':'thm:all-albanese-parameters',
}
tauids={'E:VOL_III_A_MOTIVES:lem-height-finitefield-tau','E:VOL_III_A_MOTIVES_papers:lem-height-finitefield-tau'}
assert 'cor:finite-field-usual-tau' in actual,'wait for root-authorized TeX anchor; do not invent a label'
changes={};annex=[];amend=[]
for r in rows:
    old=[x.strip() for x in r['printed_label'].split(';') if x.strip()]
    if len(old)<=1 and r['source_id'] not in tauids:continue
    all_labels=list(old)
    if r['source_id'] in tauids:
        primary='cor:finite-field-usual-tau'
        if primary not in all_labels:all_labels.append(primary)
        why='Root explicitly authorized the dedicated corollary wrapping the already proved finite-field usual-tau paragraph; mathematical scope is unchanged.'
    elif r['row_id'] in overrides:
        primary=overrides[r['row_id']];why='Primary anchor selected for the exact leading source assertion or its correction; every other reviewed clause destination is retained.'
    elif 'open:' in r['status'] and 'sec:cycle-equivalence-unresolved' in old:
        primary='sec:cycle-equivalence-unresolved';why='This mixed source row contains an explicitly open question; its final-part gap is the primary anchor and its proved clauses retain all their separate labels.'
    elif r['source_id'].endswith(':IIB-C10'):
        primary='thm:integral-albanese-cylinder';why='The integral cylinder theorem is the principal IDEA assertion; its distinct counterexamples and proof components remain separately listed.'
    elif r['source_id'].endswith(':IIB-C22'):
        primary='prop:ordinary-chow-rectangles';why='The ordinary-Chow rectangle assertion is the primary IDEA anchor; the separate quotient and pencil clauses retain their own labels.'
    elif r['source_id'].endswith(':IIB-C31'):
        primary='prop:numerical-tau-obstruction';why='The higher-codimension correction is the primary IDEA anchor; the known divisor criterion and finite-field boundary remain separately listed.'
    else:
        primary=old[0];why='The first previously reviewed anchor is retained as the schema primary; this selection is not a new equivalence or a reduction of the row’s full scope.'
    assert primary in all_labels and primary in actual,(r['row_id'],primary)
    assert all(x in actual for x in all_labels),(r['row_id'],set(all_labels)-actual)
    note='\n[Mechanical primary-label normalization '+at+'] '+r['row_id']+' / '+r['source_id']+': primary '+primary+'. Complete reviewed destinations: '+', '.join(all_labels)+'. '+why+' Full crosswalk: records/CH02_PRIMARY_LABEL_CROSSWALK.tsv. Mathematical status, check history, source fields and statement are unchanged.'
    after={**r,'printed_label':primary,'reason':r['reason']+note};changes[r['row_id']]=after
    annex.append({'row_id':r['row_id'],'source_id':r['source_id'],'primary_label':primary,
      'prior_printed_label':r['printed_label'],'all_reviewed_labels':';'.join(all_labels),
      'additional_labels':';'.join(x for x in all_labels if x!=primary),'selection_reason':why,
      'status_sha256_unchanged':h(r['status'].encode()),'checks_sha256_unchanged':h(r['checks'].encode())})
    amend.append({'row_id':r['row_id'],'set':{'printed_label':primary,'reason':after['reason']},
      'operation':'root-authorized mechanical schema correction; no new mathematical admission or event',
      'date':at,'all_reviewed_labels':all_labels,'source_id':r['source_id']})
out=header+b''.join(m.encode(changes[r['row_id']],fields) if r['row_id'] in changes else raw for r,raw in zip(rows,chunks))
_,checked,_,afterchunks=m.read_records(out)
assert len(checked)==len(rows)
for a,b,raw,newraw in zip(rows,checked,chunks,afterchunks):
    assert all(a[k]==b[k] for k in fields if k not in {'printed_label','reason'})
    if a['row_id'] not in changes:assert raw==newraw
assert not any(';' in r['printed_label'] for r in checked)
backup=T.parent/'tmp_ch02_primary_label_backup';backup.mkdir(exist_ok=True)
for name,b in [('INVENTORY.tsv',inv),('INVENTORY_AMENDMENTS.jsonl',am)]:
    p=backup/name
    if not p.exists():p.write_bytes(b)
ledger=am+(b'' if am.endswith(b'\n') else b'\n')+''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in amend).encode()
assert (T/'INVENTORY.tsv').read_bytes()==inv and (T/'CHECK_EVENTS.tsv').read_bytes()==ev
m.atomic_write(T/'INVENTORY.tsv',out);m.atomic_write(T/'records/INVENTORY_AMENDMENTS.jsonl',ledger)
assert (T/'CHECK_EVENTS.tsv').read_bytes()==ev
with (T/'records/CH02_PRIMARY_LABEL_CROSSWALK.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(annex[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(annex)
receipt={'at_utc':at,'authorization':'Root approved all124 primary-label normalizations plus both finite-field aliases at the explicitly authorized new corollary; no new mathematical admission or event.',
 'rows_changed':len(changes),'multi_label_rows_normalized':sum(';' in x['prior_printed_label'] for x in annex),
 'distinct_multi_label_values':len({x['prior_printed_label'] for x in annex if ';' in x['prior_printed_label']}),
 'dedicated_finitefield_alias_rows':sum(x['source_id'] in tauids for x in annex),
 'status_and_checks_fields_changed':0,'source_or_statement_fields_changed':0,'check_events_bytes_changed':0,
 'before_sha256':{'INVENTORY.tsv':h(inv),'INVENTORY_AMENDMENTS.jsonl':h(am),'CHECK_EVENTS.tsv':h(ev)},
 'after_sha256':{'INVENTORY.tsv':h(out),'INVENTORY_AMENDMENTS.jsonl':h(ledger),'CHECK_EVENTS.tsv':h(ev)},
 'crosswalk_sha256':h((T/'records/CH02_PRIMARY_LABEL_CROSSWALK.tsv').read_bytes()),'backup_outside_tome':str(backup)}
(T/'records/CH02_PRIMARY_LABEL_METADATA_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
