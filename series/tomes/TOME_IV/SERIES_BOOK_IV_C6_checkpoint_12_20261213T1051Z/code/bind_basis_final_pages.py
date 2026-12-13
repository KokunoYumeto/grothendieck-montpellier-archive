"""Check the exact page-only delta after the frozen mathematical audit."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT.parent
WORK=BASE/'work_analysis/basis_triangles'
OLD=WORK/'candidate_history/pre_shared_final'
REC=ROOT/'records'
AUDIT=REC/'BASIS_AUDIT_RECEIPT.json'
receipt=json.loads(AUDIT.read_text())
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; independent reviewer /root/prompt_scope_audit'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def tsv(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))

for name,value in receipt['candidate_files'].items():
    assert sha(OLD/name)==value, name
original_events=WORK/'candidate_history/pre_annotations/CHAPTER_CURRENT_EVENT_CANDIDATES.tsv'
assert (WORK/'CHAPTER_CURRENT_EVENT_CANDIDATES.tsv').read_bytes()==original_events.read_bytes()
current=json.loads((WORK/'CHAPTER_CANDIDATE_RECEIPT.json').read_text())
assert current['numbers_final'] is True
assert current['chapter_sha256']==receipt['chapter_sha256']
assert sha(ROOT/'chapters/04_basis_triangles.tex')==receipt['chapter_sha256']
allowed={
 'CHAPTER_ROW_CANDIDATES.tsv':{'checked_at'},
 'CHAPTER_PROVENANCE_CANDIDATES.tsv':{'checked_at'},
 'CHAPTER_CURRENT_EVENT_CANDIDATES.tsv':{'date'},
 'CHAPTER_LIBRARY_LINK_CANDIDATES.tsv':{'page','number_source'},
 'CHAPTER_STATUS_CANDIDATES.tsv':set(),
 'CHAPTER_OCCURRENCE_TO_PRINTED.tsv':set(),
 'CHAPTER_INTEGRATION_LINK_CANDIDATES.tsv':set()
}
delta={}
for name,fields in allowed.items():
    a=tsv(OLD/name);b=tsv(WORK/name)
    assert len(a)==len(b)
    changes=Counter()
    for x,y in zip(a,b):
        assert set(x)==set(y)
        for k in x:
            if x[k]!=y[k]:
                assert k in fields,(name,k)
                if name=='CHAPTER_CURRENT_EVENT_CANDIDATES.tsv':
                    assert x['type']!='computation or formal certificate','An executed computation date must not move.'
                changes[k]+=1
    delta[name]=dict(changes)
for name in ['CHAPTER_STATEMENT_CONTEXTS.json','CHAPTER_ROW_SUPPLEMENTS.json']:
    assert (OLD/name).read_bytes()==(WORK/name).read_bytes()
    delta[name]={}
a=json.loads((OLD/'CHAPTER_PRINTED_STATEMENTS.json').read_text())
b=json.loads((WORK/'CHAPTER_PRINTED_STATEMENTS.json').read_text())
assert len(a)==len(b)==26
fields=Counter()
for x,y in zip(a,b):
    assert set(x)==set(y)
    for k in x:
        if x[k]!=y[k]:
            assert k in {'page','number_source'},k
            fields[k]+=1
delta['CHAPTER_PRINTED_STATEMENTS.json']=dict(fields)
aux=BASE/current['aux_path']
assert sha(aux)==current['aux_sha256']
aux_text=aux.read_text()
for p in b:
    pattern=re.compile(r'\\newlabel\{'+re.escape(p['label'])+r'\}\{\{([^{}]*)\}\{([^{}]*)\}')
    found=pattern.search(aux_text)
    assert found and found.group(1)==p['number'] and found.group(2)==p['page'],p['label']
result=dict(at=datetime.now(timezone.utc).isoformat(),checked_by=who,approved=True,
    frozen_mathematical_audit_sha256=sha(AUDIT),frozen_mathematical_audit='TOME_IV/records/BASIS_AUDIT_RECEIPT.json',
    chapter_sha256=receipt['chapter_sha256'],mathematical_text_sha256=receipt['mathematical_text_sha256'],
    eligible_inventory_row_ids=receipt['eligible_inventory_row_ids'],eligible_row_statuses=receipt['eligible_row_statuses'],
    approved_for_admission=True,approval_scope='Only the final page/auxiliary metadata binding of the already approved mathematical candidates; no new proof or computation event.',
    aux_path=current['aux_path'],aux_sha256=current['aux_sha256'],
    candidate_receipt_sha256=sha(WORK/'CHAPTER_CANDIDATE_RECEIPT.json'),
    current_candidate_files={n:sha(WORK/n) for n in set(receipt['candidate_files'])|set(allowed)},
    field_differences=delta,formal_statement_numbers_and_hashes_unchanged=True,
    all_26_label_number_page_triples_match_shared_aux=True,
    original_computation_dates_unchanged=True,original_admission_receipt_unchanged=True,
    check_event_date_correction=dict(scope='The contributing generator briefly substituted preparation timestamps for 27 current check-event dates. All 83 event rows have been restored byte for byte to their first saved records; the intermediate substitutions are withdrawn, not treated as new checks.',original_event_file_sha256=sha(original_events),correction_record='work_analysis/basis_triangles/CHAPTER_EVENT_DATE_CORRECTION.json'),
    exact_context_hash=sha(WORK/'CHAPTER_STATEMENT_CONTEXTS.json'),
    final_pdf_visual_scope='The final build and all-page visual inspection have their own root/writer receipts; no such inspection is claimed here.')
path=REC/'BASIS_FINAL_PAGE_BINDING.json'
assert not path.exists(),'Preserve a dated copy before rebinding a later final auxiliary file.'
path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'path':str(path.relative_to(BASE)),'aux_sha256':result['aux_sha256'],'rows':len(result['eligible_inventory_row_ids']),'at':result['at']},indent=2))
