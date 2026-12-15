"""Exact checks: Chein's M(S3,2), inversion order, three split central extensions."""
from itertools import permutations,product
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
import sympy as S
start=datetime.now(timezone.utc).isoformat()
G=list(permutations(range(3)));ix={g:i for i,g in enumerate(G)}
def comp(g,h):return tuple(g[h[i]] for i in range(3))
def invg(g):return tuple(g.index(i) for i in range(3))
Q=list(product(G,range(2)));qi={x:i for i,x in enumerate(Q)}
def cm(x,y):
 g,e=x;h,f=y
 if (e,f)==(0,0):return(comp(g,h),0)
 if (e,f)==(0,1):return(comp(h,g),1)
 if (e,f)==(1,0):return(comp(g,invg(h)),1)
 return(comp(invg(h),g),0)
T=[[qi[cm(x,y)] for y in Q] for x in Q];n=len(Q);E=qi[((0,1,2),0)]
assert all(sorted(row)==list(range(n)) for row in T)
assert all(sorted(T[x][y] for x in range(n))==list(range(n)) for y in range(n))
assert all(T[E][x]==x==T[x][E] for x in range(n))
I=[next(y for y in range(n) if T[x][y]==E) for x in range(n)]
assert all(T[I[x]][x]==E for x in range(n))
for x,y,z in product(range(n),repeat=3):
 assert T[T[x][y]][T[z][x]]==T[x][T[T[y][z]][x]]
 assert T[T[T[x][y]][x]][z]==T[x][T[y][T[x][z]]]
for b,z,x,c in product(range(n),repeat=4):
 assert T[T[T[b][z]][T[x][b]]][c]==T[b][T[T[z][x]][T[b][c]]]
assoc=next(dict(a=a,b=b,c=c,left=T[T[a][b]][c],right=T[a][T[b][c]])
 for a,b,c in product(range(n),repeat=3) if T[T[a][b]][c]!=T[a][T[b][c]])
strong=next(dict(u=u,b=b,c=c,left=T[T[u][I[b]]][T[b][c]],right=T[u][c])
 for u,b,c in product(range(n),repeat=3) if T[T[u][I[b]]][T[b][c]]!=T[u][c])
x=(1,0,2);y=(0,2,1)
assert invg(comp(x,y))==comp(invg(y),invg(x))!=comp(invg(x),invg(y))
a,b,c,d,e,f,g,h,k=S.symbols('a b c d e f g h k')
def em(p,q):
 u,v,z=p;up,vp,zp=q
 return(u+up,v+vp,S.expand(z+zp-up*v))
def ei(p):
 u,v,z=p;return(-u,-v,-z-u*v)
def eq(p,q):return all(S.expand(x-y)==0 for x,y in zip(p,q))
P=(a,b,c);Qp=(d,e,f);Rp=(g,h,k)
assert eq(em(em(P,Qp),Rp),em(P,em(Qp,Rp)))
assert eq(em(P,ei(P)),(0,0,0)) and eq(em(ei(P),P),(0,0,0))
def A1(t):return(t,0,0)
def A2(t):return(0,t,0)
def A3(t):return(-t,-t,-t*(t-1)/2)
for A in(A1,A2,A3):assert eq(em(A(a),A(b)),A(a+b))
cyclic=[em(em(A1(a),A2(a)),A3(a)),em(em(A2(a),A3(a)),A1(a)),em(em(A3(a),A1(a)),A2(a))]
assert all(eq(p,(0,0,a*(a+1)/2)) for p in cyclic)
comm=em(em(em(A1(a),A2(b)),ei(A1(a))),ei(A2(b)))
assert eq(comm,(0,0,a*b))
lambda_=lambda t:t*(t+1)/2
assert S.expand(lambda_(a+b)-lambda_(a)-lambda_(b)-a*b)==0
assert S.expand(lambda_(c+a+b)-lambda_(c+a)-lambda_(c+b)+lambda_(c)-a*b)==0
out=dict(started_utc=start,completed_utc=datetime.now(timezone.utc).isoformat(),
 who='GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV; SERIES_BOOK_IV_C8; /root',
 chein=dict(source='Chein construction as printed in Phillips–Vojtechovsky2005, Examples6.1–6.2; actual independent enumeration.',
 group_elements=G,loop_elements=[dict(permutation=g,flag=e) for g,e in Q],table=T,
 loop_order=n,middle_moufang_checks=n**3,left_moufang_checks=n**3,four_variable_checks=n**4,
 nonassociative_witness=assoc,stronger_trial_failure=strong),
 inversion=dict(x=x,y=y,inverse_product=invg(comp(x,y)),same_order=comp(invg(x),invg(y))),
 extension=dict(symbolic_associativity=True,left_right_inverses=True,three_splittings_homomorphic=True,
 cyclic_product='n(n+1)/2',commutator='x*y',cross_effect='x*y',second_difference='u*v',
 integral_sign_witness=dict(x=1,y=1,commutator=1,negative_cross_effect=-1)),
 code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='chein'},indent=2))
print(json.dumps({k:v for k,v in out['chein'].items() if k not in['table','loop_elements','group_elements']},indent=2))
