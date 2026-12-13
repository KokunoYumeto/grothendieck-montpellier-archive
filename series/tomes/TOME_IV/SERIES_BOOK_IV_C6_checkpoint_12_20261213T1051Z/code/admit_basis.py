"""Admit Chapter 4 only after its separate mathematical and PDF gates.

All assertions are checked before the authoritative inventory is rewritten.
Earlier admission receipts and all current check events are preserved.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv, hashlib, json, re, shutil

R=Path(__file__).resolve().parents[1]
W=R.parent/'work_analysis/basis_triangles'
C=R/'chapters/04_basis_triangles.tex'
NOW=datetime.now(timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(newline='') as f: return list(csv.DictReader(f,delimiter='\t'))
def write(p,rows,fields=None):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields or list(rows[0]),delimiter='\t')
        w.writeheader();w.writerows(rows)
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def clean(s):return ''.join(line for line in s.splitlines(keepends=True) if not line.lstrip().startswith(r'\resultid{'))

receipt_path=R/'records/BASIS_ADMISSION_RECEIPT.json'
assert not receipt_path.exists(),'Admission receipts are immutable.'
audit=json.loads((R/'records/BASIS_AUDIT_RECEIPT.json').read_text())
assert audit['approved_for_admission'] is True
assert audit['chapter_sha256']==sha(C)
assert audit['mathematical_text_sha256']==hashlib.sha256(clean(C.read_text()).encode()).hexdigest()
assert (R/'records/GATES_BASIS.md').is_file()
candidate_receipt=json.loads((W/'CHAPTER_CANDIDATE_RECEIPT.json').read_text())
assert candidate_receipt['chapter_sha256']==sha(C)
final_binding=json.loads((R/'records/BASIS_FINAL_PAGE_BINDING.json').read_text())
assert final_binding['approved'] is True
assert final_binding['frozen_mathematical_audit_sha256']==sha(R/'records/BASIS_AUDIT_RECEIPT.json')
assert final_binding['candidate_receipt_sha256']==sha(W/'CHAPTER_CANDIDATE_RECEIPT.json')
assert final_binding['aux_sha256']==sha(R/'TOME.aux')
candidates=read(W/'CHAPTER_ROW_CANDIDATES.tsv')
existing=json.loads((W/'CHAPTER_CANDIDATE_EXISTING_DISPOSITIONS.json').read_text())
existing_ids={v['row_id'] for v in existing}
assert existing_ids=={'IV-I-04934','IV-I-05804'}
full=[v for v in candidates if v['coverage']=='full']
assert len(full)==83
chosen=[v for v in full if v['row_id'] not in existing_ids]
supplements=json.loads((W/'CHAPTER_ROW_SUPPLEMENTS.json').read_text())
assert len(chosen)==81
assert {v['row_id'] for v in chosen}==set(audit['eligible_inventory_row_ids'])
assert all(v['proposed_status']==audit['eligible_row_statuses'][v['row_id']] for v in chosen)
row_verdicts={v['row_id']:v for v in chosen}
verdicts={v['label']:v for v in read(R/'records/basis_statement_verdicts.tsv')}
assert len(verdicts)==26
assert all(v['access_tier'] in {'a','b','c','d'} for v in verdicts.values())
formal={v['label']:v for v in json.loads((W/'CHAPTER_PRINTED_STATEMENTS.json').read_text())}
contexts=json.loads((W/'CHAPTER_STATEMENT_CONTEXTS.json').read_text())
context_receipt_path=R/'records/BASIS_AUDIT_RECEIPT.json'
assert audit['contexts_approved'] is True
assert audit['context_sha256']==sha(W/'CHAPTER_STATEMENT_CONTEXTS.json')
assert audit['inventory_context_review']['approved'] is True
assert audit['inventory_context_review']['sha256']==sha(W/'CHAPTER_STATEMENT_CONTEXTS.json')
assert set(formal)==set(verdicts)==set(contexts)
assert all(isinstance(v,str) and v.strip() for v in contexts.values())
for label,v in formal.items():
    assert hashlib.sha256(clean(v['statement_tex']).encode()).hexdigest()==verdicts[label]['statement_sha256'],label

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
assert candidate_receipt['numbers_final'] is True
assert candidate_receipt['aux_sha256']==sha(R/'TOME.aux')
inventory=read(R/'INVENTORY.tsv')
by_id={v['row_id']:v for v in inventory}
changes=[]
for previous in existing:
    assert by_id[previous['row_id']]['status']==previous['status']
    assert by_id[previous['row_id']]['printed_label']==previous['printed_label']
page_updates=[]
for chapter_number, filename in [(1,'FLAGS_ADMISSION_CHANGES.json'),(2,'TRI_ADMISSION_CHANGES.json'),(3,'REGULAR_ADMISSION_CHANGES.json')]:
    for prior in json.loads((R/'records'/filename).read_text()):
        row=by_id[prior['row_id']]
        labels=prior['reviewed_labels']
        updated='Chapter '+str(chapter_number)+', '+', '.join(pages[x][0]+' (page '+pages[x][1]+')' for x in labels)
        if row['place']!=updated:
            page_updates.append({'row_id':row['row_id'],'before':row['place'],'after':updated})
            row['place']=updated
for decision in chosen:
    row=by_id[decision['row_id']]
    assert row['status']=='undecided'
    old=row.copy()
    labels=decision['printed_labels'].split(';')
    assert all(label in formal for label in labels)
    parts=[]
    for label in labels:
        context=contexts[label]
        if context not in parts:parts.append(context)
        parts.append(clean(formal[label]['statement_tex']))
    if decision['row_id'] in supplements:
        parts.append(supplements[decision['row_id']]['statement_tex'])
    row['statement']=r' \par '.join(parts)
    row['printed_label']=labels[0]
    row['place']='Chapter 4, '+', '.join(pages[x][0]+' (page '+pages[x][1]+')' for x in labels)
    row['status']=audit['eligible_row_statuses'][row['row_id']]
    occurrences=json.loads(decision['source_occurrences'])
    locators='; '.join(v['locator'] for v in occurrences)
    row['reason']='Source '+decision['source_id']+'; '+locators+'. Printed assertions: '+', '.join(formal[x]['printed_name'] for x in labels)+'. '+row_verdicts[row['row_id']]['reason']
    row['checks']='Exact independently approved whole-row scope in records/BASIS_AUDIT_RECEIPT.json; formal reasons in records/basis_statement_verdicts.tsv; current label events in CHECK_EVENTS.tsv. Original occurrence and inherited checking records remain in SOURCE_RECORDS.jsonl and the preserved basis-triangles packet.'
    row['credited_to']='Human source names and exact locators: PROVENANCE.tsv. Earlier AI credit and historical checking scopes: SOURCE_RECORDS.jsonl and records/basis/CHAPTER_ROW_CANDIDATES.tsv. Current writer, root and separate reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV, with roles and exposure boundaries in the admission and proof records.'
    changes.append({'row_id':row['row_id'],'before':old,'after':row.copy(),'reviewed_labels':labels,'source_occurrences':occurrences})

links=read(R/'LIBRARY_LINKS.tsv')
for v in read(W/'CHAPTER_LIBRARY_LINK_CANDIDATES.tsv'):
    links.append({k:v[k] for k in ['eid','library_number','tome','label','theorem_number','page']})
for v in links:v['theorem_number'],v['page']=pages[v['label']]
assert len(links)==210
statuses=read(R/'records/STATEMENT_STATUS.tsv')
assert not any(v['label'].startswith('bt:') for v in statuses)
for label,v in verdicts.items():
    statuses.append({'label':label,'origin':v['origin'],'statement_faithfulness':v['statement_faithfulness'],
      'formal_or_ai_check':v['formal_or_ai_check'],'human_expert_review':v['human_expert_review'],
      'access_tier':v['access_tier'],'tier_reason':v['reason'],'mathematical_status':v['status']})
provenance=read(R/'PROVENANCE.tsv')
for v in read(R/'records/basis_provenance_review.tsv')+read(R/'records/basis_paper_provenance_review.tsv'):
    assert v['checked_by']==audit['reviewer']
    v['checked_by']+='; TOME_IV'
    provenance.append(v)
events=read(R/'CHECK_EVENTS.tsv')
allowed={'targeted proof check','independent re-proof','computation or formal certificate','used and rechecked in this run','carried as background without fault found'}
new_events=read(W/'CHAPTER_CURRENT_EVENT_CANDIDATES.tsv')
assert all(v['type'] in allowed or v['type'].startswith('refuted,') for v in new_events)
assert all('TOME_IV' in v['who'] for v in new_events)
for label,v in verdicts.items():
    new_events.append({'statement_id':label,'date':v['checked_at'],'who':v['checked_by']+'; TOME_IV',
      'type':'targeted proof check','outcome':v['reason']+' Exact independent source, proof and exposure scope: records/BASIS_AUDIT_RECEIPT.json.'})
events.extend(new_events)
receipt={'admitted_at':NOW,'admitted_by':WHO,'chapter_sha256':sha(C),
 'mathematical_text_sha256':audit['mathematical_text_sha256'],'independent_audit_sha256':sha(R/'records/BASIS_AUDIT_RECEIPT.json'),
 'rows_changed':len(changes),'admitted_statuses':dict(Counter(v['after']['status'] for v in changes)),
 'previous_decisions_preserved':existing,
 'earlier_row_page_updates':page_updates,
 'whole_inventory_statuses':dict(Counter(v['status'] for v in inventory)),'formal_statements':len(formal),
 'library_link_rows_added':34,'library_link_rows_total':len(links),'current_events_added':len(new_events),
 'pdfs':build,'page_bounds':bounds,'rendered_page_review':visual,
 'scope':'All81 new whole-row assertions approved separately; two prior Chapter 2 decisions preserved; nine broader or unprinted selected rows retain undecided status.',
 'contexts_sha256':sha(W/'CHAPTER_STATEMENT_CONTEXTS.json'),
 'context_review_sha256':sha(context_receipt_path),
 'final_page_binding_sha256':sha(R/'records/BASIS_FINAL_PAGE_BINDING.json'),
 'historical_receipts':'Earlier chapter admissions, source records, attribution and check events preserved.'}

destination=R/'records/basis';destination.mkdir(exist_ok=True)
for p in W.glob('CHAPTER_*'):
    if p.is_file() and p.suffix in {'.tsv','.json','.md'}:shutil.copyfile(p,destination/p.name)
save(R/'records/BASIS_ADMISSION_CHANGES.json',changes)
write(R/'INVENTORY.tsv',inventory)
write(R/'LIBRARY_LINKS.tsv',links)
write(R/'PROVENANCE.tsv',provenance)
write(R/'records/STATEMENT_STATUS.tsv',statuses)
write(R/'CHECK_EVENTS.tsv',events)
save(receipt_path,receipt)
print(json.dumps({k:v for k,v in receipt.items() if k not in {'pdfs','page_bounds','rendered_page_review'}},indent=2))
