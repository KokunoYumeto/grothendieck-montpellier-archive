"""Insert exact results-library links for independently mapped row scopes.

This is an editorial preparation only. Inventory admission follows the
separate final gate and the current PDF review.
"""
from pathlib import Path
from datetime import datetime,timezone
from collections import defaultdict
import csv,hashlib,json,re,shutil

ROOT=Path(__file__).resolve().parents[1]
AUDIT=ROOT.parent/'work_analysis/triangulated_admission'
CHAPTER=ROOT/'chapters/02_triangulated.tex'
def read(path):
    with path.open(newline='') as stream:return list(csv.DictReader(stream,delimiter='\t'))
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
rows=read(AUDIT/'ROW_ADMISSION_CANDIDATES.tsv')
selected=[row for row in rows if row['recommendation']=='eligible at stated scope after chapter gates']
assert len(selected)==101
inventory={r['row_id']:r for r in read(ROOT/'INVENTORY.tsv')}
library={r['eid']:r for r in read(ROOT.parent/'source_tome/index/LIBRARY.tsv')}
def target(eid):
    seen=set()
    while library[eid]['survivor']:
        assert eid not in seen;seen.add(eid)
        eid=library[eid]['survivor']
        assert eid in library,('external survivor requires review',eid)
    return library[eid]

links=defaultdict(dict);link_rows=[]
for row in selected:
    eid=inventory[row['inventory_row_id']]['source_id']
    if eid not in library:continue
    entry=target(eid)
    for label in row['printed_labels'].split(';'):
        label=label.strip()
        assert label
        links[label][entry['library_number']]=entry['url']
        link_rows.append({'eid':eid,'library_number':entry['library_number'],'tome':'TOME_IV','label':label})

before=sha(CHAPTER)
text=CHAPTER.read_text()
text=re.sub(r'^\\resultid\{.*\}\n','',text,flags=re.M)
mathematical_hash=hashlib.sha256(text.encode()).hexdigest()
source_receipt=json.loads((AUDIT/'CROSSWALK_RECEIPT.json').read_text())
audited_math=source_receipt.get('mathematical_sha256_excluding_resultid_lines',source_receipt['chapter_sha256'])
assert mathematical_hash==audited_math,(mathematical_hash,audited_math)
for label,entries in links.items():
    marker=r'\label{'+label+'}'
    assert text.count(marker)==1,label
    content='; '.join(r'\href{'+url.replace('#',r'\#')+'}{results library '+number+'}'
                     for number,url in sorted(entries.items(),key=lambda x:tuple(map(int,x[0].split('.')))))
    text=text.replace(marker,marker+'\n'+r'\resultid{'+content+'}')
assert hashlib.sha256(re.sub(r'^\\resultid\{.*\}\n','',text,flags=re.M).encode()).hexdigest()==mathematical_hash
CHAPTER.write_text(text)
receipt={'prepared_at':datetime.now(timezone.utc).isoformat(),'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV root',
 'before_sha256':before,'chapter_sha256':sha(CHAPTER),'mathematical_text_sha256':mathematical_hash,
 'scope':'Results-library annotations only; removing the generated annotation lines recovers the exact separately reviewed mathematical text.',
 'eligible_inventory_rows':len(selected),'linked_statement_labels':len(links),'link_rows':link_rows,
 'crosswalk_receipt':source_receipt,'inventory_status_changes':0}
(ROOT/'records/TRI_LINK_PREPARATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
for name in ['ROW_ADMISSION_CANDIDATES.tsv','SOURCE_STATUS_DECISIONS.json','OCCURRENCE_TO_PRINTED.tsv','PRINTED_STATEMENT_COVERAGE.json','PRESERVED_HISTORICAL_CHECKS.json','GATE_EVIDENCE.md','CROSSWALK_RECEIPT.json']:
    shutil.copyfile(AUDIT/name,ROOT/'records'/('tri_'+name.lower()))
print(json.dumps({'eligible_rows':len(selected),'linked_labels':len(links),'library_link_rows':len(link_rows),'chapter_sha256':receipt['chapter_sha256'],'mathematical_text_sha256':mathematical_hash},indent=2))
