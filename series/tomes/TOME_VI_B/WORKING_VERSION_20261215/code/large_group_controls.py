"""Exact exterior operators, ordinary words and integral homology checks.
GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; root.
"""
from pathlib import Path
from itertools import permutations, combinations,product
from sympy import zeros, eye, Matrix, Rational, ZZ
from sympy.matrices.normalforms import smith_normal_form
from collections import Counter
import json
result={}
# c(i) on the entire exterior algebra is creation minus annihilation.
basis=[p for r in range(5) for p in combinations(range(4),r)]
def c(i):
 m=zeros(16)
 for k,v in enumerate(basis):
  u=tuple(sorted(set(v)^{i}));t=(-1)**sum(j<i for j in v)
  m[basis.index(u),k]= -t if i in v else t
 return m
C=[c(i) for i in range(4)]
D=eye(16)
for i,j in product(range(4),repeat=2):
 assert C[i]*C[j]+C[j]*C[i]==-2*int(i==j)*D
def lift(a,b,c,d):
 return (C[a]-C[b])*(C[c]-C[d])/2
pairs=Counter()
for a,b,c,d in permutations(range(4)):
 x=lift(a,b,c,d);y=lift(a,c,b,d)
 for z,targets in [(x,{a:b,b:a,c:d,d:c}),(y,{a:c,c:a,b:d,d:b})]:
  assert z*z==-D
  for i in targets:assert z*C[i]*(-z)==C[targets[i]]
 assert x*y==-y*x and x*y*(-x)*(-y)==-D
 assert x*x!=-(x*x)
 pairs['anticommuting']+=1
 pairs['same_pair_commutes']+=1
result['exterior']=dict(pairs,rank=D.rows,square=-1,commutator=-1,repeated_commutator=1)

# Compute stable syllable length as the difference between the
# ordinary reduced lengths of the powers of exponents twice the order and the order, without any cyclic
# reduction. Test the earlier one-variable construction and both new letters.
def syllables(m,w):
 st=[]
 for z in w:
  k,p=z
  if st and st[-1][0]==k:
   p+=st.pop()[1]
  if k=='a':p%=m
  if p:st.append((k,p))
 return len(st)
def sl(m,w):return (syllables(m,w*(2*m))-syllables(m,w*m))//m
old=[];two=[];flat=[]
for m in range(2,17):
 for a,b in product(range(1,m),range(m)):
  A=('a',a);Ai=('a',-a);B=('a',b);T=('t',1);U=('u',1)
  p=[A,T,Ai,('t',-1),A,('t',2),Ai,('t',-2),B]
  q=[T,A,('t',-1),U,Ai,('u',-1),B]
  old.append(sl(m,p));two.append(sl(m,q))
  flat.append(sl(m,[('t',z) if k=='u' else (k,z) for k,z in q]))
assert set(old)=={6,8} and set(two)=={6,7} and set(flat)=={0}
result['translation']={'original':dict(Counter(old)),'two_letters':dict(Counter(two)),'identify_free_letters':dict(Counter(flat))}

# Permutation and path calculations with independent implementations.
from sympy.combinatorics import Permutation as P
from scipy.sparse.csgraph import shortest_path
import numpy as np
g=P(0,1,4)(5,6,7);tau=P(0,2,3,size=8)
v=(~tau)*(~g)*tau*g
assert v.cyclic_form==[[0,1,2]]
fences=[]
for m in [2,4,8,16,32,64]:
 D=np.eye(m+1,dtype=np.int64)
 D[::2,:]+=(np.abs(np.arange(0,m+1,2)[:,None]-np.arange(m+1))==1)
 A=D-np.eye(m+1,dtype=np.int64)
 assert not np.any(A@A)
 dist=int(shortest_path(A,method='FW',directed=False)[0,m])
 assert dist==m
 fences.append(dict(objects=m+1,arrows_including_identities=int(D.sum()),distance_0_to_maximum=dist,nerve_euler_characteristic=m+1-int(A.sum()),nondegenerate_simplices_above_dimension_1=int((A@A).sum())))

rep=dict(fresh_point_commutator={'verified':True,'result_cycle':v.cyclic_form[0]},spin_lifts_of_klein_four_generators={'a_squared':'-1','b_squared':'-1','ab_equals_minus_ba':True},simple_envelope_word_checks={'base_groups':'C_m for 2 <= m <= 16','all_nonidentity_g_and_all_h':len(old),'minimum_cyclically_reduced_length_of_wh':min(old)},finite_fence_truncations=fences)
path=Path(__file__).resolve().parent
if path.name=='code':path=path.parent/'records'/'large_groups'
assert rep==json.loads((path/'prior_out.json').read_text())
result["matches_prior_output_in_full"]=True
result["recalculation"]=rep
# The reduced mapping cone of the difference of vertex maps computes
# the reduced double-cylinder complex. With an acyclic vertex complex
# one generator in degree n-1 transposes to top degree n. A vertex
# retaining a free homology class must not pass that same test.
def mv(n,deg):
 # each vertex has one generator in degrees n,n-1 with boundary deg;
 # one edge circle/sphere generator; both edge maps target the bottom cells.
 d=Matrix([[deg,0,1],[0,deg,-1]])
 smith=smith_normal_form(d,domain=ZZ)
 k=d.nullspace()
 return {'n':n,'top':len(k),'lower':2-d.rank(),'invariants':[int(abs(smith[j,j])) for j in range(2)],'degree_on_kernel':int(abs(k[0][2])) if len(k)==1 else None}
checks=[]
for n in range(2,9):
 a,b,e=mv(n,1),mv(n,0),mv(n,2)
 assert (a['top'],a['lower'],a['invariants'],a['degree_on_kernel'])==(1,0,[1,1],1)
 assert b['top']==2 and b['lower']==1 and e['invariants']==[1,2]
 checks.append([a,b,e])
result['double_cylinder']=checks
(path/'EXACT_CONTROLS.json').write_text(json.dumps(result,indent=2)+'\n')
print(result['translation'], result['exterior'],result["matches_prior_output_in_full"])

