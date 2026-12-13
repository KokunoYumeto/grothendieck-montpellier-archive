"""Register the six newly cited primary works and retain expanded verified locators."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil
R=Path(__file__).resolve().parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
bib=(R/'TOME_references.bib').read_text()
entries={}
for m in re.finditer(r'(?m)^@\w+\{([^,]+),',bib):
    start=m.start(); i=m.end(); depth=1
    while depth:
        if bib[i]=='{':depth+=1
        elif bib[i]=='}':depth-=1
        i+=1
    entries[m.group(1)]=bib[start:i]
def field(block,key):
    m=re.search(r'\b'+key+r'\s*=\s*\{',block)
    if not m:return ''
    start=m.end();i=start;depth=1
    while depth:
        if block[i]=='{':depth+=1
        elif block[i]=='}':depth-=1
        i+=1
    return block[start:i-1]
new={
 'MilneJV2021':'Chapter 4: actual Picard--Albanese correspondence, positive Abel convention and theta-polarization sign',
 'CH04-EGAIV2':'Chapter 4: finite-type field of definition and Hilbert-polynomial degree in prescribed-field surface sections',
 'CH04-DeligneWeilI':'Chapter 4: uniform smooth-fiber point bound and the two-density finite-field Bertini argument',
 'CH04-StacksFreeQuotient':'Chapter 4: free cyclic quotient, torsor and etale quotient map',
 'CH04-StacksFpqcDescent':'Chapter 4: descent of a group-linearized ample invertible sheaf',
 'CH04-StacksAmpleDescent':'Chapter 4: ampleness of the descended quotient line bundle',
}
updated=['MilneAV2022','MilneLEC','CH04-ConradTrace2006','CH04-SGA1','CH04surfEGAIII','CH03-BlochEGAIV31966','CH04-EGAIV4']
p=R/'LITERATURE.tsv';before=sha(p)
history=R/'records/history/ch04_literature_before_full_scope_refresh_20261206.tsv'
assert not history.exists();shutil.copyfile(p,history)
with p.open(newline='') as f:
    rd=csv.DictReader(f,delimiter='\t');fields=rd.fieldnames;rows=list(rd)
byid={r['identifier']:r for r in rows}
assert not(set(new)&set(byid))
for key in updated:
    row=byid[key];note=field(entries[key],'note')
    assert 'verified' in note.lower(),key
    if note not in row['how_used']:
        row['how_used']+=' Additional exact citation audit: '+note
for key,use in new.items():
    b=entries[key];note=field(b,'note');assert 'verified' in note.lower()
    rows.append(dict(identifier=key,authors=field(b,'author') or field(b,'editor'),title=field(b,'title'),date=field(b,'year'),where_used=use,how_used=note,url=field(b,'url'),verification='verified; complete opening scope, primary provenance and hashes retained in the Chapter 4 source ledgers; no broader reading claimed'))
with p.open('w',newline='') as f:
    wr=csv.DictWriter(f,fieldnames=fields,delimiter='\t');wr.writeheader();wr.writerows(rows)
record={'completed_utc':datetime.now(timezone.utc).isoformat(),'before_sha256':before,'after_sha256':sha(p),'new_identifiers':list(new),'expanded_locator_identifiers':updated,'new_source_reading':False,'scope':'Registers the already opened and reviewed source scopes; this metadata operation is not counted as mathematical progress.'}
(R/'records/CH04_LITERATURE_FULL_SCOPE_REFRESH_20261206.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
