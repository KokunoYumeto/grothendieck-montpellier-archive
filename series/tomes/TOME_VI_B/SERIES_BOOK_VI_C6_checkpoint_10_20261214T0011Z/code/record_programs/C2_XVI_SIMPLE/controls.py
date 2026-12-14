import csv,re,hashlib,os,subprocess,tempfile
from pathlib import Path
from itertools import combinations,product,permutations
from collections import Counter
ws=Path('../../../../')
src=Path('simple.tex').read_text()+'\n'+Path('loops.tex').read_text()
def read(name):
 with open(name+'.tsv') as fh:
  rows=list(csv.DictReader(fh,delimiter='\t'))
  assert all(None not in row and None not in row.values() for row in rows),name
  return rows
for seal in ['FIRST','ADDENDUM','POINTED']:
 assert hashlib.sha256(Path(seal+'.md').read_bytes()).hexdigest()==Path(seal+'.sha256').read_text().split()[0]
print('Three seals verified.')
for name in ('INVENTORY','CHECK_EVENTS','METHOD_CREDITS','PROVENANCE','SOURCE_TIERS','READING_FLAGS'):
 tab=read(name+'_candidate')
 assert list(tab[0])==Path('../../'+name+'.tsv').open().readline().strip().split('\t')
 print(name,len(tab))
present={r['row_id']:r for r in read('../../INVENTORY')}
new=read('INVENTORY_candidate')
assert [r['row_id'] for r in new]==['B-04126','B-04127','B-04154']
labels=set(re.findall(r'\\label\{(.*?)\}',src))
refs=set(re.findall(r'\\(?:page|eq)?ref\{(.*?)\}',src))
existing=set()
for file in Path('../../chapters').glob('*.tex'):
 existing.update(re.findall(r'\\label\{(.*?)\}',file.read_text()))
for row in new:
 assert all(row[k]==present[row['row_id']][k] for k in ('source_id','kind','source_title'))
 assert set(row['printed_components'].split('; ')) <= labels|existing
assert refs<=labels|existing,refs-labels-existing
assert all(r['printed_label'] in labels for r in read('SOURCE_TIERS_candidate'))
bib=Path('../../TOME_references.bib').read_text()+'\n'+Path('sources.bib').read_text()
citations=set(re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',src))
assert citations=={r['key'] for r in read('SOURCE_RECEIPTS')},citations
for key in citations:assert re.search(r'@\w+\s*\{\s*'+key+r'\s*,',bib)
for r in read('READING_FLAGS_candidate'):
 p=ws/'input/B/his_french'/r['cote']/r['page_file']
 assert 'unsure' in p.read_text().splitlines()[int(r['line'])-1],p
for r in read('SOURCE_RECEIPTS'):
 if r['format'] in ('TEX','TXT'):assert hashlib.sha256((ws/r['source']).read_bytes()).hexdigest()==r['sha256']
print('Source and label check',len(refs),'references',len(labels),'labels',len(citations),'citations')
# Complexes are sets of all nonempty faces. Independently build the paired
# prism from a flag condition and from top-dimensional simplices over facets.
F=frozenset
def powers(xs):
 xs=tuple(xs)
 for i in range(1,len(xs)+1):yield from map(F,combinations(xs,i))
def down(facets):return set().union(*(set(powers(f)) for f in facets))
def strip(K,pairs):
 K=set(K)
 for x,y in pairs:
  assert x in K and y in K and x<y and len(x)+1==len(y)
  assert {t for t in K if x<t}=={y},(x,y)
  K-={x,y}
 return K
def shift(K,d):return {F((x,d) for x in s) for s in K}
def prism(K):
 return down(([(x,0) for x in s if x<=i]+[(x,1) for x in s if x>=i]) for s in K for i in s)
def pairs(Pr,keep):
 P=[]
 for s in Pr:
  top={x for x,d in s if d!=keep}
  if top:
   v=(max if keep else min)(top)
   if (v,keep) not in s:P.append(((-v if keep else v,-len(s)),s,s|{(v,keep)}))
 return [(s,t) for k,s,t in sorted(P,key=lambda r:r[0])]
def cap(K,a):return {s|{a} for s in K}|{F([a])}
def test_prism(K):
 Pr=prism(K)
 for d in (0,1):
  assert strip(Pr,pairs(Pr,d))==shift(K,d)
 if not K:return
 m=min(set().union(*K))
 z=(m,0)
 marked={F(z if x==m else (x,d) for x,d in s) for s in Pr}
 deletion={s for s in K if m not in s}
 link={s for s in deletion if s|{m} in K}
 assert marked==prism(deletion)|cap(prism(link),z)
 for d in (0,1):
  P=[(s|{z},t|{z}) for s,t in pairs(prism(link),d)]
  P+=pairs(prism(deletion),d)
  assert all(s!=F([z]) for s,t in P)
  assert strip(marked,P)==shift(deletion,d)|cap(shift(link,d),z)
def test_stellar(K,a):
 v=4;av=min(a)
 star={s for s in K if s|a in K}
 U=K|cap(star,v)
 P=[(s|{v},s|{av,v}) for s in sorted(star,key=len,reverse=True) if av not in s]+[(F([v]),F([av,v]))]
 assert strip(U,P)==K
 Q=[(s,s|{v}) for s in sorted(K,key=len,reverse=True) if a<=s]
 new=strip(U,Q)
 assert new=={s for s in K if not a<=s}|cap({s for s in star if not a<=s},v)
 assert all((s-{v})|({av} if v in s else set()) in K for s in new)
complexes=[set()]
for s in powers(range(4)):
 complexes.extend([k|{s} for k in complexes if set(powers(s))-{s}<=k])
assert len(complexes)==167
stars=0
for K in complexes:
 test_prism(K)
 for a in K:
  if len(a)>1:test_stellar(K,a);stars+=1
bad=prism(down([{0,1}]))
try:strip(bad,pairs(bad,0)[::-1])
except AssertionError:pass
else:raise AssertionError('reversed nonfree prism pairs accepted')
print(len(complexes),'complexes, both ends, all first marked vertices.',stars,'stellar comparisons. Reversed ordering rejected.')
# Strict orders, no a priori ranking assumed in enumeration.
def relation(A,R):
 assert all(x in A and y in A and x!=y for x,y in R)
 return {(x,z) for x,y in R for y2,z in R if y==y2}<=R
def lt(A,R,x):return {a for a in A if (a,x) in R}
def gt(A,R,x):return {a for a in A if (x,a) in R}
def least(A,R):return any(all(x==y or (x,y) in R for y in A) for x in A)
def greatest(A,R):return any(all(x==y or (y,x) in R for y in A) for x in A)
def core(A,R):
 A=set(A)
 while True:
  beat=[x for x in A if least(gt(A,R,x),R) or greatest(lt(A,R,x),R)]
  if not beat:return A
  A.remove(beat[0])
def weak(A,R,p):
 return any(len(core(U,R))==1 for U in (lt(A,R,p),gt(A,R,p)))
def face_core(K):
 return core(K,{(x,y) for x in K for y in K if x<y})
octa=down(product([0,1],[2,3],[4,5]))
bigger=octa|down([{0,1,2}])
assert len(octa)==26==len(face_core(octa)) and len(bigger)==28
assert strip(bigger,[(F([0,1]),F([0,1,2]))])==octa
assert face_core(bigger)==bigger-{F([0,1])}
A=down([(0,1),(1,2),(0,2),(0,3),(3,4),(0,4)])
B=down(product([0,1],[2,3,4]))
def degrees(K):return sorted(Counter(x for s in K if len(s)==2 for x in s).values())
for r in range(4):
 assert face_core(A)==A and face_core(B)==B
 assert degrees(A)[-1]==4 and degrees(B)[-2:]==[3,3]
 def sd(K):return down((s,t) for s in K for t in K if s<t)
 A,B=sd(A),sd(B)
print('Octahedron and elementary pair checked. Graph pairs through three subdivisions checked.')
def all_orders(n):
 A=set(range(n))
 for pattern in product((0,1,2),repeat=n*(n-1)//2):
  R={(x,y) if flag==1 else (y,x) for (x,y),flag in zip(combinations(range(n),2),pattern) if flag}
  if relation(A,R):yield A,R
def linear(A,R):return sorted(A,key=lambda x:len(lt(A,R,x)))
def test_mark(A,R,a):
 low=lt(A,R,a)
 z=10+a
 S=A|{z}|{10+x for x in low}
 H=R|{(10+x,10+y) for x,y in R if y in low|{a}}|{(10+x,y) for x in low|{a} for y in A if x==y or (x,y) in R}
 assert relation(S,H)
 T=set(S)
 for x in reversed(linear(low,R)):
  assert weak(T,H,x+10)
  T.remove(x+10)
 assert {y for y in T if (z,y) in H}==gt(A,R,a)|{a}
 T=set(S)
 for x in linear(low|{a},R):
  assert greatest(lt(T,H,x),H)
  T.remove(x)
 assert z in T and {(x%10,y%10) for x,y in H if x in T and y in T}==R
 # Auxiliary order and marked inclusions.
 chains={s for s in powers(A) if all((x,y) in R or (y,x) in R for x,y in combinations(s,2))}
 mx={s:linear(s,R)[-1] for s in chains}
 V=A|chains|{z}
 D=R|{(s,t) for s in chains for t in chains if s<t}|{(s,x) for s in chains for x in A if x==mx[s] or (mx[s],x) in R}
 D|={(z,F([a]))}|{(z,x) for x in A if x==a or (a,x) in R}|{(z,s) for s in chains if a in s}
 assert relation(V,D)
 for order in (linear(A,R),sorted(chains,key=len,reverse=True)):
  U=set(V)
  for q in order:
   assert weak(U,D,q)
   U.remove(q)
  assert z in U
cnt=mk=0
for n in range(1,5):
 for A,R in all_orders(n):
  cnt+=1
  for a in A:test_mark(A,R,a);mk+=1
assert cnt==242 and mk==940,(cnt,mk)
print('All strict orders on 1–4 labels',cnt,'marked tests',mk)
# Negative control. A marked maximal point with two incomparable predecessors
# becomes a whisker with a new minimal marked point. No section of projection
# can take the old mark to the new one.
A={0,1,2,3};R={(0,2),(1,2),(3,2)}
true_to_old={0:0,1:1,2:2,3:2}
old_R={(0,2),(1,2)}
assert not any(h[2]==3 and all(true_to_old[h[i]]==i for i in range(3)) and
               all(h[x]==h[y] or (h[x],h[y]) in R for x,y in old_R)
               for h in product(A,repeat=3))
assert not greatest(lt(A,R,2),R) and not least(gt(A,R,2),R)
print('Direct deletion of the old mark rejected in the two-branch example.')
# Lens spaces. Chord magnitudes squared are (2-t^k-t^-k) in Z[C7].
def mul(x,y):return tuple(sum(x[j]*y[(i-j)%7] for j in range(7))for i in range(7))
def sq_chord(k):return tuple(2*(j==0)-(j==k%7)-(j==(-k)%7) for j in range(7))
def equal_at_z(x,y):return len({p-q for p,q in zip(x,y)})==1
exponents=[a for a in range(1,7) if 2*a*a%7 in [1,6]]
assert exponents==[2,5] and all(2*a*a%7==1 for a in exponents)
assert all(not equal_at_z(mul(sq_chord(a),sq_chord(a)),mul(sq_chord(1),sq_chord(4)))for a in range(1,7))
assert equal_at_z(mul(sq_chord(1),sq_chord(1)),mul(sq_chord(-1),sq_chord(-1)))
assert [a for a in range(1,7) if a*a%7 in [2,5]]==[3,4]
print('Lens congruence',exponents,'reverse',[3,4],'exact cyclotomic test excludes every exponent for the simple equivalence. Identity passes.')
# Independent multiplication check with a noncommutative torsor.
G=list(permutations(range(3)))
def compose(x,y):return tuple(x[t] for t in y)
def inv(x):return tuple(x.index(i) for i in range(3))
def ratio(x,y):return compose(inv(x),y)
cases=bad=0
for p,q,r in product(G,repeat=3):
 g,h=ratio(p,q),ratio(q,r)
 assert compose(g,h)==ratio(p,r)
 bad+=compose(h,g)!=ratio(p,r)
 cases+=1
assert bad>0
print('Right torsor middle face',cases,'triples.',bad,'fail for the reversed multiplication.')
with tempfile.TemporaryDirectory(dir='.') as d:
 env=os.environ.copy();cache=str(Path(d).resolve())
 env.update(TEXMFCACHE=cache+':'+env.get('TEXMFCACHE',''),TEXMFVAR=cache,TEXMFCONFIG=cache)
 tex=r'\documentclass{book}\usepackage{amsmath,amssymb,amsthm}\newtheorem{theorem}{Theorem}\newtheorem{counterexample}{Counterexample}\newcommand{\resultslibrary}[2]{}\begin{document}\chapter{Test}\input{simple.tex}\input{loops.tex}\end{document}'
 run=subprocess.run(['lualatex','-halt-on-error','-interaction=nonstopmode','-output-directory='+d,tex],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 assert run.returncode==0,run.stdout.decode(errors='replace')[-950:]
 print('Standalone LaTeX check passed. External references checked separately.')
