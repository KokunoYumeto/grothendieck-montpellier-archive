"""Keep nonprinted registry instances distinct from actual theorem labels."""
from pathlib import Path
from datetime import datetime,timezone
import csv,json,re
b=Path(__file__).resolve().parents[1]
p=b/'INVENTORY.tsv'
with p.open() as f:r=csv.DictReader(f,delimiter='\t');fields=r.fieldnames;rows=list(r)
changed=[]
for r in rows:
 if r['printed_label'].startswith('not separately numbered;') and r['place'].startswith('Verification registry'):
  changed.append({'source_id':r['source_id'],'before':r['printed_label'],'after':'not printed'})
  r['printed_label']='not printed'
with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
p=b/'TOME_references.bib';s=p.read_text();keys=[]
for key in ['AmelotteCohenLuo2023','Wu1995JamesHopf','ChenWu2013LoopDecomposition']:
 m=re.search(r'@\w+\s*\{'+key+r'\s*,',s);assert m
 start=m.start();i=s.index('{',start);level=1;j=i+1
 while level:
  if s[j]=='{':level+=1
  elif s[j]=='}':level-=1
  j+=1
 entry=s[start:j]
 if 'keywords' not in entry:
  body=entry[:-1].rstrip();body+=('' if body.endswith(',') else ',')+'\n  keywords = {verified}\n}'
  s=s[:start]+body+s[j:];keys.append(key)
p.write_text(s)
(b/'records/REGISTRY_PLACEMENT_METADATA_CORRECTION.json').write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'changes':changed,'bibliographic_read_flags_added':keys,'basis':'The complete named primary proofs were actually read at the loci in records/moore_finite_part/ROOT_REVIEW.md. The flags do not claim a whole-work or all-dependencies reading.','mathematical_status_changes':False,'printed_pdf_change':False,'reason':'Nonprinted registry labels belong in printed_components and locator, not in printed_label. Bibliographic keywords are not rendered by the bibliography style.'},indent=2)+'\n')
print(json.dumps({'registry_rows_corrected':len(changed),'bibliography_flags_added':keys}))
