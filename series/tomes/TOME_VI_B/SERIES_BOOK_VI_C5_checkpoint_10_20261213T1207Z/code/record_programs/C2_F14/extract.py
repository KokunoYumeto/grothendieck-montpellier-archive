from pathlib import Path
import re,hashlib
out=Path(__file__).parent
root=out.resolve().parents[3]
for num in ('06','08'):
 f=next((root/'d').glob(num+'*'))
 parts=[];active=False
 for i,l in enumerate(f.read_text().splitlines(),1):
  if re.match(r'\\begin\{(theorem|corollary|lemma|proposition)\}',l):active=True
  if l and active:parts.append(f'{i} {l}')
  if re.match(r'\\end\{(theorem|corollary|lemma|proposition)\}',l):active=False
 print(hashlib.sha256(f.read_bytes()).hexdigest(),f.name)
 (out/('statements'+num+'.txt')).write_text('\n'.join(parts)+'\n')
