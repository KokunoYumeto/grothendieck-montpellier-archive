from pathlib import Path
import re,sys,hashlib
root=Path(__file__).resolve().parents[4]
f=next((root/'d').glob('23*'));t=f.read_text().splitlines()
out=Path(__file__).parent
d={}; sec=0; curr=None
for i,l in enumerate(t,1):
 if l.startswith(r'\section{'):
  assert curr is None
  sec+=1; d[sec]=[str(i)+' '+l]
 if re.match(r'\\begin\{(?:theorem|proposition|corollary|counterexample|lemma)\}',l):
  assert curr is None
  curr=i
 if curr and l: d[sec].append(f'{i} {l}')
 if re.match(r'\\end\{(?:theorem|proposition|corollary|counterexample|lemma)\}',l):
  assert curr
  curr=None
for s,ls in d.items():
 (out/f'statements{s:02}.txt').write_text('\n'.join(ls)+'\n')
print(hashlib.sha256(f.read_bytes()).hexdigest(), f.name)
for s,ls in d.items():print(s,len(ls),ls[0])
