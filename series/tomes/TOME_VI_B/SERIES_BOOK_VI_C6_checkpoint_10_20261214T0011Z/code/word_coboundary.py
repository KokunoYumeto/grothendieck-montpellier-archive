"""Direct simplicial face evaluation on all triples of word generators of lengths <=2, via supports."""
from itertools import product
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path
import json
if not __debug__:raise RuntimeError
A=range(6)
def m(x,y):return (x//2*2 if x<4 else 0)+(y%2 if y<4 else 0)
# Python tuples are ordered by chronology. The zero element here is x_00, not the identity.
def c(ws):
 terms=[(2,3)]
 for j,w in enumerate(ws):
  if j:terms.append((3,))
  for s in w:terms.append((s,))
 return Counter(product(*terms, (1,3)))
def delta(v):
 out=Counter()
 for w in v:
  for j in A:
   out[(j,)+w]+=v[w];out[w+(j,)]+=(-1)**(len(w)+1)*v[w]
  for i,z in enumerate(w):
   for a,b in product(A,repeat=2):
    if m(b,a)==z:out[w[:i]+(a,b)+w[i+1:]]+=(-1)**(i+1)*v[w]
 return out
def cup(v,w):return Counter({a+b:t*u for a,t in v.items() for b,u in w.items()})
def lin(s,a,t,b):return Counter({w:s*a[w]+t*b[w] for w in a.keys()|b.keys()})
W=[()]+[(s,) for s in (4,5)]+list(product((4,5),repeat=2))
count=neg=0
for u,v,w in product(W,repeat=3):
 p,q=len(u)+2,len(v)+2
 f,g,h=c([u]),c([v]),c([w])
 D,E,H=c([u,v]),c([v,w]),c([u,v,w])
 assert delta(D)==lin((-1)**p,cup(f,g),0,Counter())
 lhs=delta(H);rhs=lin((-1)**p,cup(f,E),(-1)**(p+q-1),cup(D,h))
 assert lhs==rhs
 massey=lin((-1)**p,cup(D,h),(-1)**(p+q+1),cup(f,E))
 assert massey==lin((-1)**(q+1),lhs,0,Counter())
 if lhs!=lin((-1)**p,cup(f,E),(-1)**(p+q),cup(D,h)):neg+=1
 count+=1
assert count==neg==343
d=dict(at=datetime.now(timezone.utc).isoformat(),who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root',alphabet=2,max_word_length=2,tested_triples=count,wrong_second_sign_detected=neg,method='Enumerate all faces over the nonzero supports by inverse image of multiplication. Exact integer coefficients for all tuples; zeros away from the computed union are forced.')
(Path(__file__).resolve().parents[1]/'records/residue/MASSEY.json').write_text(json.dumps(d,indent=2)+'\n')
print(d)

