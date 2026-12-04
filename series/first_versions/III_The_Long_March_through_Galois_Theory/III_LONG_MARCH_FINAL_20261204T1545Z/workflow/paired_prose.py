"""Side-by-side prose with exactly shared lines shown once. TikZ pictures are read separately."""
from pathlib import Path
import re,sys
from itertools import zip_longest
c,lo,hi=sys.argv[1:]
def parts(txt):
 j=0
 def fig(m):
  nonlocal j
  j+=1
  labels=re.findall(r'\\node[^;]*?\{(.*?)\};',m[0],re.S)
  return '[FIG '+str(j)+': '+', '.join(labels)+']'
 return re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',fig,txt,flags=re.S).splitlines()
for f in sorted((Path('source/his_french')/c).glob('*.tex')):
 n=int(f.stem.split('scan')[-1])
 if not int(lo)<=n<=int(hi):continue
 e=Path('source/his_english')/c/f.name
 print('---',n)
 for a,b in zip_longest(parts(f.read_text()),parts(e.read_text()) if e.is_file() else [],fillvalue=''):
  if a.strip():print(a.strip(),end=' ')
  if b.strip() and a!=b:print('⫽',b.strip(),end=' ')
 print()
