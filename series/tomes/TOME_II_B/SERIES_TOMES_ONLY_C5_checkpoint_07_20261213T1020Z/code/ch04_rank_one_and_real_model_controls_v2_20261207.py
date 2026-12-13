"""Exact rational quaternion controls, written from i^2=-1, j^2=-3, ji=-ij.

No numerical eigenvalues, inherited program, or symbolic matrix package is used.
The controls test the displayed examples and construction, not a universal proof.
"""
from fractions import Fraction as F
from collections import deque
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json
R=Path(__file__).resolve().parents[1]
started=datetime.now(timezone.utc).isoformat(); assertions=0
def check(x):
 global assertions
 assertions+=1
 assert x
def q(a=0,b=0,c=0,d=0):return tuple(map(F,(a,b,c,d)))
Z=q();ONE=q(1);I=q(0,1);J=q(0,0,1);K=q(0,0,0,1)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def sub(x,y):return add(x,neg(y))
def mul(x,y):
 a,b,c,d=x;e,f,g,h=y
 return (a*e-b*f-3*c*g-3*d*h,a*f+b*e-3*d*g+3*c*h,
         a*g-b*h+c*e+d*f,a*h+b*g+d*e-c*f)
def conj(x):return (x[0],-x[1],-x[2],-x[3])
def norm(x):return mul(conj(x),x)[0]
def inv(x):
 n=norm(x);check(n>0)
 return tuple(a/n for a in conj(x))
def mat(rows):return {(i,j):x for i,row in enumerate(rows) for j,x in enumerate(row) if x!=Z}
def unit(n,i,j,x=ONE):return {(i,j):x} if x!=Z else {}
def ident(n):return {(i,i):ONE for i in range(n)}
def diag(values):return {(i,i):x for i,x in enumerate(values) if x!=Z}
def plus(a,b):
 out=dict(a)
 for key,v in b.items():
  w=add(out.get(key,Z),v)
  if w==Z:out.pop(key,None)
  else:out[key]=w
 return out
def negative(a):return {key:neg(v) for key,v in a.items()}
def times(a,b):
 out={}
 for (i,k),x in a.items():
  for (j,l),y in b.items():
   if k==j:
    out[(i,l)]=add(out.get((i,l),Z),mul(x,y))
 return {key:v for key,v in out.items() if v!=Z}
def star(a):return {(j,i):conj(v) for (i,j),v in a.items()}
def scal(a,t):return {k:tuple(t*x for x in v) for k,v in a.items() if t!=0}
def compose(*items):
 out=items[0]
 for b in items[1:]:out=times(out,b)
 return out
def real(a):return all(v[1:]==(0,0,0) for v in a.values())
def h_rank(rows):
 a=[list(row) for row in rows];rank=0
 for col in range(len(a[0])):
  pivot=next((i for i in range(rank,len(a)) if a[i][col]!=Z),None)
  if pivot is None:continue
  a[rank],a[pivot]=a[pivot],a[rank]
  u=inv(a[rank][col]);a[rank]=[mul(u,x) for x in a[rank]]
  for i in range(len(a)):
   if i!=rank:
    c=a[i][col];a[i]=[sub(x,mul(c,y)) for x,y in zip(a[i],a[rank])]
  rank+=1
  if rank==len(a):break
 return rank

check(mul(I,I)==q(-1));check(mul(J,J)==q(-3))
check(mul(I,J)==K);check(mul(J,I)==neg(K))
basis=[ONE,I,J,K]
for x in basis:
 for y in basis:
  check(conj(mul(x,y))==mul(conj(y),conj(x)))
  check(norm(mul(x,y))==norm(x)*norm(y))
  for z in basis:check(mul(mul(x,y),z)==mul(x,mul(y,z)))

def block_example(second=J):
 C=[[ONE,ONE,ONE],[ONE,add(ONE,I),add(ONE,second)],[ONE,ONE,ONE]]
 S=diag([q(i) for i in range(6)])
 for i in range(3):
  for j in range(3):
   S[(i,3+j)]=C[i][j];S[(3+j,i)]=conj(C[i][j])
 return C,S
C,S=block_example();check(star(S)==S);check(h_rank(C)==2)
E0=diag([ONE]*3+[Z]*3);E1=plus(ident(6),negative(E0))
projectors=[]
for block,values in ((E0,range(3)),(E1,range(3,6))):
 corner=compose(block,S,block)
 for value in values:
  poly=block
  for other in values:
   if other!=value:
    poly=times(poly,scal(plus(corner,scal(block,-other)),F(1,value-other)))
  check(poly==unit(6,value,value));projectors.append(poly)
tree=[(0,3),(0,4),(0,5),(1,3),(2,3)]
edge={};graph={i:[] for i in range(6)}
for a,b in tree:
 edge[(a,b)]=compose(projectors[a],S,projectors[b]);edge[(b,a)]=star(edge[(a,b)])
 check(edge[(a,b)]==unit(6,a,b))
 graph[a].append(b);graph[b].append(a)
units={}
for a in range(6):
 for b in range(6):
  seen={a:None};queue=deque([a])
  while queue and b not in seen:
   u=queue.popleft()
   for v in graph[u]:
    if v not in seen:seen[v]=u;queue.append(v)
  path=[];v=b
  while v!=a:path.append((seen[v],v));v=seen[v]
  u=projectors[a]
  for e in reversed(path):u=times(u,edge[e])
  check(u==unit(6,a,b));units[(a,b)]=u
ic=times(plus(compose(projectors[1],S,projectors[4]),negative(units[(1,4)])),units[(4,1)])
jc=times(plus(compose(projectors[1],S,projectors[5]),negative(units[(1,5)])),units[(5,1)])
check(ic==unit(6,1,1,I));check(jc==unit(6,1,1,J))
corners=[projectors[1],ic,jc,times(ic,jc)]
all_basis=[]
for a in range(6):
 for b in range(6):
  for v,c in zip(basis,corners):
   w=compose(units[(a,1)],c,units[(1,b)])
   check(w==unit(6,a,b,v));all_basis.append(w)
check(len(all_basis)==144)
# These are exactly the 144 distinct coordinate vectors of M6((-1,-3)_Q).
check(len({tuple(sorted(x.items())) for x in all_basis})==144)
shifted=plus(S,scal(ident(6),8))
row_bounds=[]
for i in range(6):
 bound=sum(abs(v[0])+abs(v[1])+2*abs(v[2])+2*abs(v[3]) for (a,b),v in shifted.items() if a==i and b!=i)
 diagonal=shifted[(i,i)][0];check(diagonal>bound);row_bounds.append({'row':i,'diagonal':str(diagonal),'offdiagonal_norm_upper_bound':str(bound)})
check(plus(shifted,scal(ident(6),-8))==S)
# Adverse control: replacing j by i leaves the same rank but only a complex algebra.
Csmall,Ssmall=block_example(I);check(h_rank(Csmall)==2)
check(all(v[2:]==(0,0) for v in Ssmall.values()))
small_j=times(plus(compose(projectors[1],Ssmall,projectors[5]),negative(units[(1,5)])),units[(5,1)])
check(small_j==ic);check(small_j!=jc)

# Rank-one constructions after (and with a nontrivial inverse to) block diagonalization.
phases=[ONE,I,q(0,F(1,2),F(1,2)),q(F(1,2),0,F(1,2)),q(F(1,2),0,0,F(1,2)),neg(I)]
for p in phases:check(norm(p)==1)
rank_one_cases=[]
for m,u,zero_at,t in [(2,3,None,F(1)),(2,3,1,F(-2)),(3,2,4,F(3,2)),(4,2,0,F(-1))]:
 n=m*u;ps=[phases[i%len(phases)] for i in range(n)]
 rv=[F(i+1,2) if i!=zero_at else F(0) for i in range(n)]
 vv=[mul(ps[i],q(rv[i])) for i in range(n)]
 P=diag(ps);check(times(star(P),P)==ident(n))
 separated=diag([q(i+1) for i in range(n)])
 outer={(i,j):mul(vv[i],conj(vv[j])) for i in range(n) for j in range(n) if vv[i]!=Z and vv[j]!=Z}
 H=plus(separated,scal(outer,t));check(star(H)==H)
 changed=compose(star(P),H,P);check(real(changed))
 for factor in range(m):
  e=diag([ONE if i//u==factor else Z for i in range(n)])
  check(compose(star(P),e,P)==e)
 # A rational orthogonal rotation within each factor makes separated blocks nondiagonal.
 U=ident(n)
 for factor in range(m):
  a=factor*u;b=a+1
  U[(a,a)]=q(F(3,5));U[(b,b)]=q(F(3,5));U[(a,b)]=q(F(4,5));U[(b,a)]=q(F(-4,5))
 check(compose(star(U),U)==ident(n))
 rotated=compose(U,H,star(U));change=times(U,P)
 check(compose(star(change),rotated,change)==changed)
 rank_one_cases.append({'factors':m,'multiplicity':u,'zero_coordinate':zero_at,'rank_one_coefficient':str(t),'nontrivial_block_rotation':True})


# Enumerate the adverse complex subalgebra basis explicitly.
small_basis=[]
for a in range(6):
 for b in range(6):
  for v,c in ((ONE,projectors[1]),(I,ic)):
   w=compose(units[(a,1)],c,units[(1,b)])
   check(w==unit(6,a,b,v));small_basis.append(w)
check(len({tuple(sorted(x.items())) for x in small_basis})==72)

# Independent parity-model controls in exact Gaussian rational entries.
def transpose(a):return {(j,i):v for (i,j),v in a.items()}
def conjugate_matrix(a):return {key:conj(v) for key,v in a.items()}
def omega(r):
 return {(i,r+i):ONE for i in range(r)} | {(r+i,i):q(-1) for i in range(r)}
def tensor(a,b,nb):
 return {(i*nb+k,j*nb+l):mul(x,y) for (i,j),x in a.items() for (k,l),y in b.items() if mul(x,y)!=Z}
parity_cases=[]
for b,n in ((1,2),(1,4),(2,2),(4,2)):
 Q=omega(b);RR=omega(n//2);dimension=2*b*n
 PP=tensor(Q,ident(n),n);SS=tensor(Q,RR,n);JJ=tensor(ident(2*b),RR,n)
 check(times(SS,conjugate_matrix(SS))==ident(dimension))
 check(compose(transpose(SS),PP,SS)==PP)
 check(times(JJ,JJ)==scal(ident(dimension),-1))
 check(compose(transpose(JJ),PP,JJ)==PP)
 check(times(SS,conjugate_matrix(JJ))==times(JJ,SS))
 # S is a real signed involutive permutation without a fixed coordinate.
 B={};used=set();column=0
 for i in range(dimension):
  if i in used:continue
  matches=[(a,v) for (a,c),v in SS.items() if c==i]
  check(len(matches)==1);j,sign=matches[0];check(i!=j and sign in (ONE,q(-1)))
  used.update((i,j))
  B[(i,column)]=ONE;B[(j,column)]=sign
  B[(i,column+1)]=I;B[(j,column+1)]=neg(mul(sign,I));column+=2
 check(column==dimension)
 check(times(SS,conjugate_matrix(B))==B)
 gram=compose(transpose(B),PP,JJ,B)
 check(gram==scal(ident(dimension),2))
 check(compose(transpose(B),PP,negative(JJ),B)==scal(ident(dimension),-2))
 parity_cases.append({'quaternionic_b':b,'complex_multiplicity':n,'Gram':'2I','negative_J_Gram':'-2I','explicit_real_basis_columns':dimension})
for b in (1,2,4):
 Q=omega(b);check(times(Q,conjugate_matrix(Q))==scal(ident(2*b),-1))
# Complex type: the exchange phase i is essential for reality of the pairing.
cc=2;PP=omega(cc);TT={};Tbad={};JJ=diag([I]*cc+[neg(I)]*cc);B={}
for i in range(cc):
 TT[(i,cc+i)]=I;TT[(cc+i,i)]=I
 Tbad[(i,cc+i)]=ONE;Tbad[(cc+i,i)]=ONE
 B[(i,2*i)]=ONE;B[(cc+i,2*i)]=I
 B[(i,2*i+1)]=I;B[(cc+i,2*i+1)]=ONE
check(times(TT,conjugate_matrix(TT))==ident(2*cc))
check(compose(transpose(TT),PP,TT)==PP)
check(times(TT,conjugate_matrix(B))==B)
check(compose(transpose(B),PP,JJ,B)==scal(ident(2*cc),2))
check(compose(transpose(Tbad),PP,Tbad)==negative(PP))
# Real type and its polarization sign.
PP=omega(2);JJ=negative(PP)
check(times(JJ,JJ)==negative(ident(4)))
check(compose(transpose(JJ),PP,JJ)==PP)
check(times(PP,JJ)==ident(4))

result={'actual_started_utc':started,'actual_completed_utc':datetime.now(timezone.utc).isoformat(),
 'author':'root; GPT-6 Astra (OpenAI), ChatGPT Pro; reasoning effort not separately exposed; TOME_II_B',
 'status':'PASS','assertions':assertions,'method':'Exact Fraction arithmetic in (-1,-3)_Q; explicit interpolation and tree words, no imported quaternion or matrix package.',
 'rank_two_example':{'rank_H':2,'generated_Q_dimension':144,'generated_real_algebra':'M_6(H)','standard_complex_multiplicity':1,'positive_shift':8,'diagonal_dominance_bounds':row_bounds},
 'adverse_control':{'replace_j_by_i':True,'rank_H':2,'generated_real_algebra':'M_6(C) within the chosen complex subfield','real_dimension':72,'full_quaternion_generation_rejected':True},
 'rank_one_cases':rank_one_cases, 'explicit_adverse_complex_basis_dimension':72, 'parity_models':parity_cases, 'complex_phase_adverse_control':'phase-free exchange reverses psi', 'real_type_model_Gram':'I',
 'scope':'Finite exact controls of the claimed constructions; not a universal proof or a counterexample to Hodge-standard signs.',
 'proof_exposure':'Root rank-one route written before inherited target proof; explicit rank-two example read in source before this program. Separate worker derivation is tracked independently.',
 'source_program':{'path':str(Path(__file__).relative_to(R)),'bytes':Path(__file__).stat().st_size,'sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}}
out=R/'records/CH04_RANK_ONE_AND_REAL_MODEL_ROOT_CONTROLS_V2_20261207.json';assert not out.exists()
out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
