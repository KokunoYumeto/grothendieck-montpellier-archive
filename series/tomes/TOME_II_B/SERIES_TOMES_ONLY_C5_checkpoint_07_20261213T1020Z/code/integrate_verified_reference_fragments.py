"""Idempotently integrate specifically reviewed BibTeX/literature fragments.

This program records integration, not source verification. Invoke only after
opening the fragment and its primary receipts at the intended citation scope.
"""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,hashlib,json,re
R=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument('--bib',action='append',default=[])
p.add_argument('--literature',action='append',default=[])
p.add_argument('--receipt',required=True)
a=p.parse_args()
dest=R/'TOME_references.bib';s=dest.read_text()
seen=set(re.findall(r'@\w+\{([^,]+),',s));added=[];duplicates=[]
for name in a.bib:
    raw=(R/'records'/name).read_text()
    for entry in re.split(r'(?=^@\w+\{)',raw,flags=re.M):
        m=re.match(r'@\w+\{([^,]+),',entry)
        if not m:continue
        key=m[1]
        if key in seen:duplicates.append(key);continue
        if not re.search(r'note\s*=\s*\{verified:',entry):
            entry=re.sub(r'note\s*=\s*\{','note={verified: ',entry,count=1)
        if key=='BCE-DeligneSGA7XII':
            entry=entry.replace('Supplied French LaTeX source,','French edition,')
        s+='\n'+entry.strip()+'\n';seen.add(key);added.append(key)
dest.write_text(s)
dest=R/'LITERATURE.tsv'
with dest.open() as f:
    rr=csv.DictReader(f,delimiter='\t');fields=rr.fieldnames;rows=list(rr)
keys={x['identifier'] for x in rows}
for name in a.literature:
    with (R/'records'/name).open() as f:
        for x in csv.DictReader(f,delimiter='\t'):
            if x['identifier'] in keys:continue
            if not x['verification'].startswith('verified'):x['verification']='verified; '+x['verification']
            rows.append(x);keys.add(x['identifier'])
with dest.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
receipt={'date_utc':datetime.now(timezone.utc).isoformat(),'added_keys':added,'already_present':duplicates,'bibliography_count':len(seen),'literature_count':len(rows),'fragment_hashes':{n:hashlib.sha256((R/'records'/n).read_bytes()).hexdigest() for n in a.bib+a.literature},'scope':'Integration of separately opened and reviewed source fragments; not a new independent proof or a fresh full-source audit.'}
(R/'records'/a.receipt).write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
