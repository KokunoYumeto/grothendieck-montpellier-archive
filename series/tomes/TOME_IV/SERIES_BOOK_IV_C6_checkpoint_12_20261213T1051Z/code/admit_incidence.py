"""Admit the independently approved, visually checked Chapter 5 exactly once.

Source scopes, previous admissions and actual checking dates are retained.
All admission assertions precede authoritative table writes.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv, hashlib, json, re, shutil

R=Path(__file__).resolve().parents[1]
W=R.parent/'work_analysis/incidence_order'
A=R.parent/'work_analysis/incidence_order_independent'
C=R/'chapters/05_incidence_order.tex'
NOW=datetime.now(timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def clean(s):return ''.join(x for x in s.splitlines(keepends=True) if not x.lstrip().startswith(r'\resultid{'))

receipt_path=R/'records/INCIDENCE_ADMISSION_RECEIPT.json'
assert not receipt_path.exists(), 'Admission receipts are immutable.'
audit_path=A/'INCIDENCE_AUDIT_RECEIPT.json'
audit=json.loads(audit_path.read_text())
candidate_path=W/'CHAPTER_CANDIDATE_RECEIPT.json'
candidate=json.loads(candidate_path.read_text())
binding_path=R/'records/INCIDENCE_FINAL_PAGE_BINDING.json'
binding=json.loads(binding_path.read_text())
assert audit['approved_for_admission'] is True
assert audit['chapter_sha256']==candidate['chapter_sha256']==sha(C)
assert audit['mathematical_text_sha256']==hashlib.sha256(clean(C.read_text()).encode()).hexdigest()
assert (R/'records/GATES_INCIDENCE.md').is_file()
assert binding['approved'] is True
assert binding['frozen_mathematical_audit_sha256']==sha(audit_path)
assert binding['candidate_receipt_sha256']==sha(candidate_path)
assert binding['aux_sha256']==sha(R/'TOME.aux')
for name,digest in audit['candidate_files'].items():assert sha(W/name)==digest,name
for name,digest in candidate['files'].items():assert sha(W/name)==digest,name

candidates=read(W/'CHAPTER_ROW_CANDIDATES.tsv')
chosen=[v for v in candidates if v['coverage']=='full']
existing=json.loads((W/'CHAPTER_CANDIDATE_EXISTING_DISPOSITIONS.json').read_text())
assert len(chosen)==93 and len(existing)==15 and len(candidates)==163
assert {v['row_id'] for v in chosen}==set(audit['eligible_inventory_row_ids'])
assert {v['row_id'] for v in existing}==set(audit['preserved_prior_admissions'])
assert all(v['proposed_status']==audit['eligible_row_statuses'][v['row_id']] for v in chosen)
row_verdicts={v['row_id']:v for v in read(A/'ROW_VERDICTS.tsv')}
assert len(row_verdicts)==163
assert all(row_verdicts[v['row_id']]['review_decision']=='approved for exact new admission' for v in chosen)
verdicts={v['label']:v for v in read(A/'FORMAL_VERDICTS.tsv')}
formal={v['label']:v for v in json.loads((W/'CHAPTER_PRINTED_STATEMENTS.json').read_text())}
contexts=json.loads((W/'CHAPTER_STATEMENT_CONTEXTS.json').read_text())
assert len(verdicts)==51 and set(verdicts)==set(formal)==set(contexts)
assert all(v['access_tier'] in {'a','b','c','d','definition'} for v in verdicts.values())
assert audit['contexts_approved'] is True
assert audit['context_sha256']==sha(W/'CHAPTER_STATEMENT_CONTEXTS.json')
assert audit['inventory_context_review']['all_51_contexts_read'] is True
empty={k for k,v in contexts.items() if not v.strip()}
assert empty==set(audit['inventory_context_review']['empty_contexts_approved_as_self_contained'])
root_context=json.loads((R/'records/INCIDENCE_ROOT_FINAL_CONTEXT_REVIEW.json').read_text())
assert sha(W/'CHAPTER_STATEMENT_CONTEXTS.json') in json.dumps(root_context)
for label,v in formal.items():
    statement=clean(v['statement_tex'])
    assert hashlib.sha256(statement.encode()).hexdigest()==verdicts[label]['statement_sha256'],label
    assert statement in clean(C.read_text()),label
    assert hashlib.sha256(contexts[label].encode()).hexdigest()==verdicts[label]['context_sha256'],label

build=json.loads((R/'records/build/BUILD_CHECK.json').read_text())
bounds=json.loads((R/'records/build/PAGE_BOUNDS.json').read_text())
visual=json.loads((R/'records/build/VISUAL_REVIEW.json').read_text())
for stem,v in build.items():
    assert not v['log_problems'] and not v['overfull_above_2pt']
    assert sha(R/(stem+'.pdf'))==sha(R/'records/build'/(stem+'.pdf'))==v['pdf_sha256']
    assert sha(R/(stem+'.log'))==sha(R/'records/build'/(stem+'.log'))==v['log_sha256']
    assert bounds[stem]['pdf_sha256']==v['pdf_sha256']
    assert not bounds[stem]['text_right_edge_above_4pt']
    assert visual['pdfs'][stem]['sha256']==v['pdf_sha256']
    assert visual['pdfs'][stem]['log_sha256']==v['log_sha256']
    assert visual['pdfs'][stem]['inspected_pdf_pages']==list(range(1,bounds[stem]['pages']+1))
quotes=read(R/'QUOTE_CANDIDATES.tsv')
decided={' '.join(v['passage_start'].lower().split()) for v in read(R/'QUOTE_REVIEW.tsv') if v['decision'] and v['why']}
assert all(' '.join(v['passage_start'].lower().split()) in decided for v in quotes)
aux=(R/'TOME.aux').read_text()
pages={m[1]:(m[2],m[3]) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]+)\}',aux)}
assert all(label in pages for label in formal)
assert candidate['numbers_final'] is True and candidate['aux_sha256']==sha(R/'TOME.aux')

inventory=read(R/'INVENTORY.tsv');by_id={v['row_id']:v for v in inventory}
before_hashes={name:sha(R/name) for name in ['INVENTORY.tsv','LIBRARY_LINKS.tsv','PROVENANCE.tsv','CHECK_EVENTS.tsv','records/STATEMENT_STATUS.tsv','records/INTEGRATION_LINKS.tsv']}
for old in existing:
    assert by_id[old['row_id']]['status']==old['status']
    assert by_id[old['row_id']]['printed_label']==old['printed_label']
page_updates=[]
for chapter_number,filename in [(1,'FLAGS_ADMISSION_CHANGES.json'),(2,'TRI_ADMISSION_CHANGES.json'),(3,'REGULAR_ADMISSION_CHANGES.json'),(4,'BASIS_ADMISSION_CHANGES.json')]:
    for prior in json.loads((R/'records'/filename).read_text()):
        row=by_id[prior['row_id']];labels=prior['reviewed_labels']
        updated='Chapter '+str(chapter_number)+', '+', '.join(pages[x][0]+' (page '+pages[x][1]+')' for x in labels)
        if row['place']!=updated:
            page_updates.append({'row_id':row['row_id'],'before':row['place'],'after':updated});row['place']=updated
changes=[]
for decision in chosen:
    row=by_id[decision['row_id']];assert row['status']=='undecided'
    old=row.copy();labels=decision['printed_labels'].split(';')
    assert all(label in formal for label in labels)
    parts=[]
    for label in labels:
        context=contexts[label]
        if context.strip() and context not in parts:parts.append(context)
        parts.append(clean(formal[label]['statement_tex']))
    row['statement']=r' \par '.join(parts)
    row['printed_label']=labels[0]
    row['place']='Chapter 5, '+', '.join(pages[x][0]+' (page '+pages[x][1]+')' for x in labels)
    row['status']=audit['eligible_row_statuses'][row['row_id']]
    occurrences=json.loads(decision['source_occurrences'])
    locators='; '.join(v['locator'] for v in occurrences)
    row['reason']='Source '+decision['source_id']+'; '+locators+'. Printed assertions: '+', '.join(formal[x]['printed_name'] for x in labels)+'. '+row_verdicts[row['row_id']]['individual_source_scope_reason']
    row['checks']='Exact independently approved whole-row scope in records/INCIDENCE_AUDIT_RECEIPT.json; individual formal reasons in records/incidence_statement_verdicts.tsv; actual writer, root and reviewer checks in CHECK_EVENTS.tsv. All original occurrences and inherited checking records remain in SOURCE_RECORDS.jsonl and the preserved incidence packet.'
    row['credited_to']='Human sources and exact locators: PROVENANCE.tsv. Earlier AI authorship and checking scopes: SOURCE_RECORDS.jsonl and records/incidence/CHAPTER_ROW_CANDIDATES.tsv. Current writer, root and independent reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV, at the actual dates and exposure boundaries recorded in the admission evidence.'
    changes.append({'row_id':row['row_id'],'before':old,'after':row.copy(),'reviewed_labels':labels,'source_occurrences':occurrences})

links=read(R/'LIBRARY_LINKS.tsv')
assert len(links)==210
for v in read(W/'CHAPTER_LIBRARY_LINK_CANDIDATES.tsv'):
    assert not any(x['eid']==v['eid'] and x['label']==v['label'] for x in links)
    links.append({k:v[k] for k in ['eid','library_number','tome','label','theorem_number','page']})
for v in links:v['theorem_number'],v['page']=pages[v['label']]
assert len(links)==211
integrations=read(R/'records/INTEGRATION_LINKS.tsv');assert len(integrations)==109
for v in read(W/'CHAPTER_INTEGRATION_LINK_CANDIDATES.tsv'):
    for label in v['printed_labels'].split(';'):
        assert not any(x['label']==label and x['integration_id']==v['integration_id'] for x in integrations)
        integrations.append({'chapter':C.name,'label':label,'integration_id':v['integration_id'],'source_uid':v['source_uid'],'inventory_row_id':v['inventory_row_id'],'crosswalk':'TOME_IV/records/incidence/CHAPTER_INTEGRATION_LINK_CANDIDATES.tsv'})
assert len(integrations)==110
statuses=read(R/'records/STATEMENT_STATUS.tsv');assert len(statuses)==134
assert not any(v['label'].startswith('io:') for v in statuses)
for label,v in verdicts.items():
    statuses.append({'label':label,'origin':v['origin'],'statement_faithfulness':v['statement_faithfulness'],
     'formal_or_ai_check':v['formal_or_ai_check'],'human_expert_review':v['human_expert_review'],
     'access_tier':v['access_tier'],'tier_reason':v['reason'],'mathematical_status':v['status']})
provenance=read(R/'PROVENANCE.tsv')
reviewed_provenance=read(W/'CHAPTER_PROVENANCE_CANDIDATES.tsv')
assert len(reviewed_provenance)==53
assert audit['candidate_files']['CHAPTER_PROVENANCE_CANDIDATES.tsv']==sha(W/'CHAPTER_PROVENANCE_CANDIDATES.tsv')
for v in reviewed_provenance:
    # The independent audit explicitly approves the byte-bound candidate provenance.
    v['checked_by']=audit['reviewer']+'; TOME_IV'
    v['checked_at']=audit['created_at']
    provenance.append(v)
events=read(R/'CHECK_EVENTS.tsv');assert len(events)==476
allowed={'targeted proof check','independent re-proof','computation or formal certificate','used and rechecked in this run','carried as background without fault found'}
new_events=read(W/'CHAPTER_CURRENT_EVENT_CANDIDATES.tsv')
assert len(new_events)==51
assert all(v['type'] in allowed or v['type'].startswith('refuted,') for v in new_events)
assert all('TOME_IV' in v['who'] for v in new_events)
for label,v in verdicts.items():
    new_events.append({'statement_id':label,'date':v['checked_at'],'who':v['checked_by']+'; TOME_IV',
     'type':'targeted proof check','outcome':v['reason']+' Exact independent source, context and exposure scope: records/INCIDENCE_AUDIT_RECEIPT.json.'})
events.extend(new_events)
assert len(statuses)==185 and len(events)==578
receipt={'admitted_at':NOW,'admitted_by':WHO,'chapter_sha256':sha(C),
 'mathematical_text_sha256':audit['mathematical_text_sha256'],'independent_audit_sha256':sha(audit_path),
 'rows_changed':len(changes),'admitted_statuses':dict(Counter(v['after']['status'] for v in changes)),
 'eligible_row_statuses':audit['eligible_row_statuses'],
 'previous_decisions_preserved':existing,'earlier_row_page_updates':page_updates,
 'whole_inventory_statuses':dict(Counter(v['status'] for v in inventory)),
 'formal_statements':len(formal),'all_formal_statements':len(statuses),
 'formal_access_tiers':dict(Counter(v['access_tier'] for v in verdicts.values())),
 'all_access_tiers':dict(Counter(v['access_tier'] for v in statuses)),
 'library_link_rows_added':1,'library_link_rows_total':len(links),
 'integration_link_rows_added':1,'integration_link_rows_total':len(integrations),
 'provenance_rows_added':len(reviewed_provenance),'provenance_rows_total':len(provenance),
 'current_events_added':len(new_events),'current_events_total':len(events),
 'pdfs':build,'page_bounds':bounds,'rendered_page_review':visual,
 'scope':'All93 new whole-row assertions approved separately;15 prior decisions preserved;20 partial and35 unprinted selected rows retain undecided status.',
 'contexts_sha256':sha(W/'CHAPTER_STATEMENT_CONTEXTS.json'),
 'root_final_context_review_sha256':sha(R/'records/INCIDENCE_ROOT_FINAL_CONTEXT_REVIEW.json'),
 'final_page_binding_sha256':sha(binding_path),'authoritative_before_sha256':before_hashes,
 'historical_receipts':'Earlier chapter admissions, original source records, attribution and first actual check dates are preserved.'}

# All assertions above precede authoritative mutations.
destination=R/'records/incidence';destination.mkdir(exist_ok=True)
for p in W.glob('CHAPTER_*'):
    if p.is_file() and p.suffix in {'.tsv','.json','.md'}:shutil.copyfile(p,destination/p.name)
shutil.copyfile(audit_path,R/'records/INCIDENCE_AUDIT_RECEIPT.json')
shutil.copyfile(A/'FORMAL_VERDICTS.tsv',R/'records/incidence_statement_verdicts.tsv')
shutil.copyfile(A/'ROW_VERDICTS.tsv',R/'records/incidence_row_verdicts.tsv')
write(R/'records/incidence_provenance_review.tsv',reviewed_provenance)
save(R/'records/INCIDENCE_ADMISSION_CHANGES.json',changes)
write(R/'INVENTORY.tsv',inventory);write(R/'LIBRARY_LINKS.tsv',links)
write(R/'records/INTEGRATION_LINKS.tsv',integrations);write(R/'PROVENANCE.tsv',provenance)
write(R/'records/STATEMENT_STATUS.tsv',statuses);write(R/'CHECK_EVENTS.tsv',events)
receipt['authoritative_after_sha256']={name:sha(R/name) for name in before_hashes}
save(receipt_path,receipt)
print(json.dumps({k:v for k,v in receipt.items() if k not in {'pdfs','page_bounds','rendered_page_review','previous_decisions_preserved','earlier_row_page_updates'}},indent=2))
