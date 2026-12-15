"""Finite controls for the interlines of XVI, §§2–3. Run from the record directory."""
import csv
import hashlib
import re
from pathlib import Path
from itertools import product
base=Path('../../../..')
source=Path('interlines.tex').read_text()
def rows(path):
 with open(path, newline='') as f:
  return list(csv.DictReader(f,delimiter='\t'))
def digest(path):
 return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def implies(p,q): return not p or q
def cube(w,x,y,z):
 return implies(w and x and y,z), implies(x and y and z,w), implies(w and z,x and y)
print('i j   Q(a b c)   Qprime(a b c)')
for i,j in product((False,True),repeat=2):
 q=cube(True,i,True,j)
 r=cube(i,True,j,True)
 assert q==(implies(i,j),True,implies(j,i))
 assert r==(True,implies(j,i),implies(i,j))
 print(int(i),int(j),'  ',*(int(v) for v in q),'     ',*(int(v) for v in r))
a,b,c,d=False,False,True,False
assert (a and b)==(c and d) and not implies(c,a) and implies(a,c) and implies(b,d)
print('Separate logical control',a,b,c,d)
for n in range(10):
 unit={i:frozenset([i]) for i in range(n)}
 counit={v:next(iter(v)) for v in unit.values()}
 assert all(counit[unit[i]]==i for i in unit)
 assert all(unit[counit[v]]==v for v in counit)
print('Singleton tests on cardinalities 0 through 9 passed')
# Set pushout along a standard injection [a] -> [b], allowing identifications in [c].
cases=0
for a,b,c in product(range(5),repeat=3):
 if a>b: continue
 for h in product(range(c),repeat=a):
  push=range(c+b-a)
  j=list(range(c))
  k=list(h)+list(range(c,c+b-a))
  assert set(j)|set(k)==set(push)
  assert [(x,z) for x in range(b) for z in range(c) if k[x]==j[z]]==list(enumerate(h))
  assert len(set(j))==len(j)
  cases+=1
print('Objectwise pushouts of sets along standard inclusions checked',cases)
assert digest('FIRST.md')==Path('FIRST.sha256').read_text().split()[0]
assert {r['row_id'] for r in rows('INVENTORY_candidate.tsv')}=={'B-03521','B-03522','B-03524','B-03526'}
labels=set(re.findall(r'\\label\{(.*?)\}',source))
for file,field in [('INVENTORY_candidate','printed_label'),('METHOD_CREDITS_candidate','label'),('SOURCE_TIERS_candidate','printed_label'),('CHECK_EVENTS_candidate','statement_id')]:
 assert {r[field] for r in rows(file+'.tsv')}==labels
assert {r['statement'].split('[')[-1].rstrip(']') for r in rows('PROVENANCE_candidate.tsv')}==labels
assert {r['key'] for r in rows('SOURCE_RECEIPTS.tsv')}==set(re.findall(r'\\cite\[.*?\]\{(.*?)\}',source,flags=re.S))
print('First seal, four anchors, register coverage and human reference keys checked')
fr=base/'input/B/his_french/157-4'
for p,line,frag in [(290,11,'ou lemme des 5'),(295,8,'lemme des cinq'),(294,23,'(6b)'),(294,27,'f_2=j_1'),(296,5,'K.T. Brown'),(296,7,'K.T. Brown'),(298,9,'3.3'),(300,5,r'u\in W'),(302,9,'4.4.15'),(343,6,r'3\mathrm{bis}')]:
 assert frag in (fr/f'157-4_scan{p}.tex').read_text().splitlines()[line-1]
print('Ten diplomatic checks passed')
