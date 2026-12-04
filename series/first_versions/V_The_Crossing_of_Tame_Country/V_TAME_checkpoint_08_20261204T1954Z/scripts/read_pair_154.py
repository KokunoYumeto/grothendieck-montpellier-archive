"""Display primary lines verbatim; alignment only, no summary generation."""
from pathlib import Path
from difflib import SequenceMatcher
import sys
for arg in sys.argv[1:]:
 parts=arg.split(':'); n=int(parts[0]); low=int(parts[1]) if len(parts)>1 else 1
 p=Path(f'source/his_french/154/154_scan{n:03}.tex'); q=Path('source/his_english/154')/p.name
 a=p.read_text().splitlines(); b=q.read_text().splitlines()
 high=int(parts[2]) if len(parts)>2 else len(a)
 print(f'\nPAGE {p.name}; FR {len(a)} lines, EN {len(b)} lines; FR range {low}–{high}')
 for tag,i,j,k,l in SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
  if j < low or i >= high: continue
  if tag=='equal':
   for off in range(max(0,low-1-i),min(j-i,high-i)):
    print(f'FR{i+off+1}/EN{k+off+1}: {a[i+off]}')
  else:
   for pos in range(max(i,low-1),min(j,high)): print(f'FR{pos+1}: {a[pos]}')
   for pos in range(k,l): print(f'EN{pos+1}: {b[pos]}')
