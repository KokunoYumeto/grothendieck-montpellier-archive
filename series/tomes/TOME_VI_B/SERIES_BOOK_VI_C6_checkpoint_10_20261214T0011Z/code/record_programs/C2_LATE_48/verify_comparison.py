"""Validate references, bounded comparison rows and labels in a working copy."""
from datetime import datetime,timezone
from pathlib import Path
import re,csv,hashlib
D=Path(__file__).resolve().parent
B=D.parents[1]
inp=D.parents[3]/'input/new/txt'
s,=inp.glob('03*tex.txt')
a,=inp.glob('01*PROVENANCE*')
c=B/'chapters/33_slices.tex'
rows=list(csv.DictReader((D/'CH33_COMPARISON.tsv').open(),delimiter='\t'))
assert len(set(x['label'] for x in rows))==len(rows)==22
base='7b89b3e9df14a6813a7eb2704742cf6a1de9361c2ad0e352029fa9d06a184cdd'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
print(datetime.now(timezone.utc).isoformat())
for p in [s,a,c]: print(p.name,sha(p))
for item in rows:
    lab=item['label']
    for p,col in [(s,'D01_statement_and_proofs'),(c,'C2_statement_and_proofs')]:
        x,y=map(int,item[col].split('–'))
        t=p.read_text().splitlines()
        pat=r'\label{'+lab+'}'
        assert '\n'.join(t).count(pat)==1,lab
        if p==c and sha(p)!=base:continue
        assert t[x-1].startswith(r'\begin{') and t[y-1].startswith(r'\end{proof}')
        assert pat in '\n'.join(t[x-1:y])
    for x in item['D04_lines'].split(','):
        assert '['+lab+']' in a.read_text().splitlines()[int(x)-1]
print(len(rows),'pairs, D04 checks passed')
if sha(c)!=base:print('C2 revised since comparison, compared label presence only in revised copy.')
else: print('Original C2 ranges checked.')
t=(D/'CH33_ADDITIONS.tex').read_text()
t='\n'.join(x for x in t.splitlines() if not x.startswith('%'))
for l,r in [('(',')'),('[',']'),('{','}')]:
    assert t.count(l)==t.count(r)
refs=re.findall(r'\\ref\{(.+?)\}',t)
book='\n'.join(p.read_text() for p in (B/'chapters').glob('*.tex'))
assert all(r'\label{'+k+'}' in book for k in refs)
bib=(B/'TOME_references.bib').read_text()
keys=re.findall(r'\\cite\[.*?\]\{(.+?)\}',t)
assert all('{'+k+',' in bib for k in keys)
print(len(refs),'references and',len(keys),'citations resolved in chapter sources and bibliography.')
print('No PDF build or layout certification in this check.')
