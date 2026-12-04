"""Bounded checks of two unused literal Brock--Margalit v1 remarks.
These findings are not part of the chapter. Independent second reading pending.
"""
from pathlib import Path
import itertools,json,hashlib
import sympy as S
P=list(itertools.permutations(range(4)));I=tuple(range(4))
def mul(a,b):return tuple(a[b[i]] for i in range(4))
def inv(a):return tuple(a.index(i) for i in range(4))
a=(1,0,3,2);b=(2,1,0,3)
conj=mul(mul(b,a),inv(b))
assert conj==(3,2,1,0) and conj!=a
center=[p for p in P if all(mul(p,q)==mul(q,p) for q in P)]
assert center==[I]
V4=[I,(1,0,3,2),(2,3,0,1),(3,2,1,0)]
assert all(mul(x,y) in V4 for x in V4 for y in V4)
assert all(mul(mul(q,x),inv(q)) in V4 for x in V4 for q in P)
x=S.symbols('x',positive=True)
assert S.sqrt(4*x)/S.sqrt(2*x)==S.sqrt(2)
assert S.sqrt(2)!=2
records=[{'name':'noncentral double transposition','passed':True,'permutations_one_based':{'a':[i+1 for i in a],'b':[i+1 for i in b],'b_a_b_inverse':[i+1 for i in conj]},'scope':'The full extended mapping class group includes puncture permutations. The kernel element with action (12)(34) is conjugated to a different puncture permutation.'},{'name':'S4 center and normal Klein four','passed':True,'permutations_checked':24,'center_order':len(center),'normal_kernel_order':len(V4),'scope':'Normal is different from central; this does not challenge the kernel or the quotient theorem.'},{'name':'cover degree, metric tensor and path length','passed':True,'cover_degrees':[4,2],'tensor_ratio':2,'length_ratio':'sqrt(2)','printed_length_ratio':2,'scope':'For the canonical lift of the same harmonic Beltrami vector, the L2 integral is multiplied by covering degree. Norms and path lengths take its square root. This only checks the unused rank-one comparison remark.'}]
p=Path('external_sources/root_032/BrockMargalit2004v1.pdf')
out={'status':'root first reading exact confirmations; independent second reading pending','source':str(p),'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'source_version':'arXiv math/0412499v1, 27 December 2004','pages':[6,8],'records':records,'limitations':'No statement about an unseen journal revision, no failure of Main Theorem, no novel result in chapter.'}
Path('book/checks/032_source_candidates.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'records':len(records),'source_sha256':out['source_sha256'],'status':out['status']}))
