"""Admit only the exact independently approved Chapter 2 row scopes.

This operation requires the separate worker's signed gates, the current clean
PDF/log/bounds records, actual rendered-page review, and decided quote scan.
It refuses to overwrite an existing admission receipt.
"""
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter
import csv, hashlib, json, re

ROOT=Path(__file__).resolve().parents[1]
CHAPTER=ROOT/'chapters/02_triangulated.tex'
NOW=datetime.now(timezone.utc).isoformat()
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path):
    with path.open(newline='') as stream:return list(csv.DictReader(stream,delimiter='\t'))
def write(path,columns,rows):
    with path.open('w',newline='') as stream:
        w=csv.DictWriter(stream,fieldnames=columns,delimiter='\t')
        w.writeheader();w.writerows(rows)
def save(path,value):path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')

receipt_path=ROOT/'records/TRI_ADMISSION_RECEIPT.json'
assert not receipt_path.exists(),'An admission is immutable; do not overwrite its before/after record.'
audit=json.loads((ROOT/'records/TRI_AUDIT_RECEIPT.json').read_text())
assert (ROOT/'records/GATES_TRIANGULATED.md').is_file()
assert audit['approved_for_admission'] is True
mathematical=hashlib.sha256(re.sub(r'^\\resultid\{.*\}\n','',CHAPTER.read_text(),flags=re.M).encode()).hexdigest()
assert audit['mathematical_text_sha256']==mathematical
assert audit['chapter_sha256']==sha(CHAPTER)
link_receipt=json.loads((ROOT/'records/TRI_LINK_PREPARATION.json').read_text())
assert link_receipt['chapter_sha256']==sha(CHAPTER)
assert link_receipt['mathematical_text_sha256']==mathematical
candidates=read(ROOT/'records/tri_row_admission_candidates.tsv')
selected=[r for r in candidates if r['recommendation']=='eligible at stated scope after chapter gates']
assert len(selected)==101
assert {r['inventory_row_id'] for r in selected}==set(audit['eligible_inventory_row_ids'])
assert all(r['proposed_status'] in {'proved','known, cited'} for r in selected)

build=json.loads((ROOT/'records/build/BUILD_CHECK.json').read_text())
bounds=json.loads((ROOT/'records/build/PAGE_BOUNDS.json').read_text())
visual=json.loads((ROOT/'records/build/VISUAL_REVIEW.json').read_text())
for stem,result in build.items():
    assert not result['log_problems'] and not result['overfull_above_2pt'],stem
    assert result['pdf_sha256']==sha(ROOT/(stem+'.pdf'))
    assert result['log_sha256']==sha(ROOT/(stem+'.log'))
    assert bounds[stem]['pdf_sha256']==result['pdf_sha256']
    assert not bounds[stem]['text_right_edge_above_4pt']
    assert visual['pdfs'][stem]['sha256']==result['pdf_sha256']
    assert visual['pdfs'][stem]['inspected_pdf_pages']
quotes=read(ROOT/'QUOTE_CANDIDATES.tsv')
decided={r['passage_start'].lower().strip() for r in read(ROOT/'QUOTE_REVIEW.tsv') if r['decision'] and r['why']}
assert all(r['passage_start'].lower().strip() in decided for r in quotes)

aux=(ROOT/'TOME.aux').read_text()
pages={m[1]:(m[2],m[3]) for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]+)\}',aux)}
link_rows=link_receipt['link_rows']
for row in link_rows:row['theorem_number'],row['page']=pages[row['label']]
old_links=[r for r in read(ROOT/'LIBRARY_LINKS.tsv') if ':tri-' not in r['label']]
formal={r['label']:r for r in json.loads((ROOT/'records/TRI_PRINTED_STATEMENTS.json').read_text())}
assert len(formal)==26
inventory=read(ROOT/'INVENTORY.tsv')
by_id={r['row_id']:r for r in inventory}
changes=[]
for decision in selected:
    row=by_id[decision['inventory_row_id']]
    old=row.copy()
    assert row['status']=='undecided',row['row_id']
    labels=[s.strip() for s in decision['printed_labels'].split(';')]
    assert all(label in formal and label in pages for label in labels)
    contexts=[]
    if any(label in {'thm:tri-surfaces','thm:tri-arithmetic','thm:tri-covers','thm:tri-kernel','lem:tri-level12','lem:tri-affine','lem:tri-star','cor:tri-displacement','cor:tri-centralizers','prop:tri-actions','ex:tri-specializations','ex:tri-coprimality'} for label in labels):
        contexts=['def:tri-family','def:tri-modular']
    if 'thm:tri-displaced-star' in labels:contexts.append('def:tri-twist')
    full_labels=list(dict.fromkeys(contexts+labels))
    row['statement']=' \\par '.join(formal[label]['statement'] for label in full_labels)
    row['printed_label']=labels[0]
    row['place']='Chapter 2, '+', '.join(pages[label][0]+' (page '+pages[label][1]+')' for label in labels)
    row['status']=decision['proposed_status']
    row['checks']='Current exact-scope independent review: records/tri_statement_verdicts.tsv, records/GATES_TRIANGULATED.md and records/TRI_AUDIT_RECEIPT.json; current events by printed label in CHECK_EVENTS.tsv. All 65 inherited events retain original scopes in records/tri_preserved_historical_checks.json; selected-row and occurrence histories remain in the crosswalk and SOURCE_RECORDS.jsonl.'
    row['credited_to']='Human inputs and questions: PROVENANCE.tsv by printed label. Earlier AI authors and checkers: original SOURCE_RECORDS.jsonl, records/tri_source_status_decisions.json and records/tri_preserved_historical_checks.json. Current work: GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV, with writer, contributor and independent reviewer roles separately recorded.'
    names=', '.join(pages[label][0]+' '+formal[label]['name'] for label in labels)
    row['reason']='Source '+decision['source_id']+' at '+decision['source_locator']+'; original statement locator '+(decision['original_statement_locator'] or 'the stated source record')+'. Printed assertions: '+names+'. '+decision['assertion_specific_reason']
    changes.append({'row_id':row['row_id'],'before':old,'after':row.copy(),'reviewed_labels':labels,'context_labels':contexts,'source_assertion_sha256':decision['selected_assertion_sha256']})

receipt={'admitted_at':NOW,'admitted_by':WHO,'chapter_sha256':sha(CHAPTER),
 'mathematical_text_sha256':mathematical,'independent_audit':audit,
 'rows_changed':len(changes),'admitted_statuses':dict(Counter(v['after']['status'] for v in changes)),
 'whole_inventory_statuses':dict(Counter(r['status'] for r in inventory)),
 'library_link_rows':len(link_rows),'formal_statements':len(formal),'pdfs':build,
 'page_bounds':bounds,'rendered_page_review':visual,
 'scope':'Only the 101 exact source assertions approved separately after review of all 347 occurrences; eight broader row scopes remain undecided.',
 'structural_checker_scope':'The supplied checker remains unchanged. Its whole-inventory incompleteness and required-results-URL pattern conflict are recorded separately.'}
save(ROOT/'records/TRI_ADMISSION_CHANGES.json',changes)
write(ROOT/'LIBRARY_LINKS.tsv',['eid','library_number','tome','label','theorem_number','page'],old_links+link_rows)
write(ROOT/'INVENTORY.tsv',list(inventory[0]),inventory)
save(receipt_path,receipt)
print(json.dumps({k:v for k,v in receipt.items() if k not in {'independent_audit','pdfs','page_bounds','rendered_page_review'}},indent=2))
