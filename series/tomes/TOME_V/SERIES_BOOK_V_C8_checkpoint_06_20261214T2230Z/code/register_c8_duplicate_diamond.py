"""Register two fully read literal source copies through the existing full proof."""
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,json
R=Path('/workspace/scratch/296bc080f52a/work/TOME_V')
W=R/'records/work_in_progress'
now=datetime.now(timezone.utc).isoformat()
credit='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C8'
targets=['BV-D-004941','BV-D-004967']
def read(name):
    with (R/name).open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def write(name,fields,rows):
    with (R/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
fields,rows=read('INVENTORY.tsv'); byid={r['row_id']:r for r in rows}
assert byid['BV-CURRENT-0466']['status']=='proved', 'Wait for the density registration to finish.'
assert all(not byid[x]['status'].strip() for x in targets)
known=byid['BV-D-005137']
assert known['status']=='known, cited' and known['printed_label']=='magatelier:diamond'
assert all(byid[x]['source_statement']==known['source_statement'] for x in targets)
ef,events=read('CHECK_EVENTS.tsv')
refs=[]
for target in targets:
    row=byid[target]
    event=dict(statement_id=target,date=now,who=credit+'; /root',type='complete literal-source and current-proof reuse check',outcome='Read the entire original diamond example and its local constituent/primality context, the full strong elementary axioms and carrier/compatibility definitions in each source copy, and the complete CURRENT0303 proposition/proof. The named-element bijection and its inverse preserve both elementary orders, carriers, primitive disjointness, all indexed/empty joins, D and q. The complete deployment table and missing lower-compatible pair are the same exact computation. Source-specific ranges, hashes and the explicit notation morphisms are in records/work_in_progress/c8_duplicate_diamond_root_read.json. This is source-exposed reuse of the already multiply checked full proof, not a new independent reconstruction, new theorem, source finding or computer calculation.')
    events.append(event);eventref=dict(event,record_at=f'CHECK_EVENTS.tsv:{len(events)+1}');refs.append(eventref['record_at'])
    previous=json.loads(known['checks'])
    for name in ['statement','place','printed_label','status','credited_to','current_statement_ids']:
        row[name]=known[name]
    row.update(checks=json.dumps(previous+[eventref],ensure_ascii=False),reason=target+': Complete literal-context reading identifies the source five-element diamond and its elementary relations with CURRENT0303 by the named-element bijection and inverse. The displayed D/q identities preserve the full deployment table, every indexed join and the missing compatible pair. All strong elementary clauses are checked in the existing complete proof; no extra prime hypothesis is imposed on the example.',assessment_state='assessed',assessment_note='Complete source-exposed exact reuse of the existing printed proof; source_statement, source locators, historical refs and source_record_refs retained unchanged. New read record: records/work_in_progress/c8_duplicate_diamond_root_read.json.')
write('CHECK_EVENTS.tsv',ef,events);write('INVENTORY.tsv',fields,rows)
statefile=W/'c8_current_state.json';s=json.loads(statefile.read_text())
assert s['original_rows_decided_this_session']==20
s.update(utc=now,original_rows_decided_this_session=22,original_EA_rows_decided_this_session=20,original_D_rows_decided_this_session=2)
s['counts']['CHECK_EVENTS']=len(events);s['counts']['blank_status']=sum(not r['status'].strip() for r in rows)
statefile.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
with (R/'PROGRESS_LEDGER.md').open('a') as f:
    f.write('\n\n## Two complete diamond-source copies assessed — '+now+'\n\nBV-D-004941 and BV-D-004967 receive known,cited through the already printed CURRENT0303 / magatelier:diamond. Root read both complete examples, their actual governing definitions and the entire current proof; the exact named-element morphism and inverse are recorded. Source fields and inherited check scopes remain. No new theorem, bibliography entry, source finding, numerical calculation or PDF change is introduced. C8 now has twenty original E/A decisions and two further original D decisions. Checks: '+', '.join(refs)+'.\n')
receipt=dict(utc=now,credit=credit,targets=targets,existing_current='BV-CURRENT-0303',check_refs=refs,new_current_rows=0,new_source_findings=0,new_computations=0,counts=s['counts'],original_EA_dispositions=20,original_D_dispositions=2,original_dispositions_total=22)
out=W/'c8_duplicate_diamond_registration.json';assert not out.exists();out.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt,ensure_ascii=False,indent=2))
