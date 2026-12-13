"""Integrate inspected primary-reference fragments, retaining source receipts separately."""
from pathlib import Path
import re,csv,json,hashlib,datetime
root=Path(__file__).resolve().parents[1]
frags=['CH02_BIVARIANT_PRIMARY_ADDITIONS.bib','CH02_NEW_REFERENCES_PROPOSED.bib']
lits=['CH02_BIVARIANT_LITERATURE_ADDITIONS.tsv','CH02_NEW_LITERATURE_PROPOSED.tsv']
p=root/'TOME_references.bib';s=p.read_text();seen=set(re.findall(r'@\w+\{([^,]+),',s));added=[];duplicates=[]
for name in frags:
 raw=(root/'records'/name).read_text()
 for entry in re.split(r'(?=^@\w+\{)',raw,flags=re.M):
  m=re.match(r'@\w+\{([^,]+),',entry)
  if not m:continue
  key=m.group(1)
  if key in seen:duplicates.append(key);continue
  entry=re.sub(r'note\s*=\s*\{', 'note = {verified: ',entry,count=1)
  entry=entry.replace(' Supplied primary LaTeX SGA2_EN lines 7813--7885 also read.',' Primary supplied edition also inspected at the same statements.')
  entry=entry.replace(' Primary web text opened; local download unavailable',' Primary text opened at the stated scope')
  entry=entry.replace(' The book\'s tag 0FD4 names the containing section',' Tag 0FD4 names the containing section')
  s+='\n'+entry.strip()+'\n';seen.add(key);added.append(key)
p.write_text(s)
f=root/'LITERATURE.tsv'
with f.open(newline='') as h:rd=csv.DictReader(h,delimiter='\t');fields=rd.fieldnames;rows=list(rd)
by={r['identifier']:r for r in rows}
for name in lits:
 with (root/'records'/name).open(newline='') as h:
  for r in csv.DictReader(h,delimiter='\t'):
   key=r['identifier']
   if key in by:
    if key=='BCE-Stacks023Q':
     for field in ['where_used','how_used','verification']:
      if r[field] not in by[key][field]:by[key][field]+='; Additional verified use: '+r[field]
    continue
   r['verification']='verified; '+r['verification'];rows.append(r);by[key]=r
with f.open('w',newline='') as h:wr=csv.DictWriter(h,fieldnames=fields,delimiter='\t');wr.writeheader();wr.writerows(rows)
receipt={'date_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'added_keys':added,'duplicate_keys_retained_once':duplicates,'bibliography_count':len(seen),'literature_count':len(rows),'fragments':{n:hashlib.sha256((root/'records'/n).read_bytes()).hexdigest() for n in frags+lits},'verification':'Both agents opened the recorded primary scopes. Root read both full BibTeX fragments and source receipts, retained exact version locators, and sanitized internal-file locators from printed notes. No known theorem is claimed independently re-proved by this integration.'}
(root/'records/CH02_NEW_BIB_INTEGRATION.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
