"""Literal witness against a scalar-quotient implication, not against B-00764.
All tables and matrices are constructed from their definitions in this file.
"""
import itertools,json
from pathlib import Path
import sympy as sp
out=Path(__file__).parent
labels=['1','e1','e2','e3','a','b']
# Contracted monoid N has these six nonzero elements and an absorbing zero.
def qmul(x,y):
 if x==-1 or y==-1:return -1
 if x==0:return y
 if y==0:return x
 if x==y and x in (1,2,3):return x
 if (x,y) in ((1,4),(4,2)):return 4
 if (x,y) in ((2,5),(5,3)):return 5
 return -1
row=[(0,1,2,3,4),(0,0,0,0,0),(0,1,0,0,0),(0,0,2,3,0),(0,0,0,0,0),(0,0,1,0,0)]
state=[(0,1,2,3),(0,0,2,0),(0,0,0,3),(0,1,0,0),(0,0,0,0),(0,0,0,1)]
col=[tuple(f[:2]) for f in state]
# K=I x J, indexed first, with (i,j)(k,l)=(i,l).
K=[(i,j) for i in range(5) for j in range(2)]
mlabels=[f'k{i}{j}' for i,j in K]+labels

def mul(x,y):
 if x<10 and y<10:return 2*K[x][0]+K[y][1]
 if x>=10 and y<10:return 2*row[x-10][K[y][0]]+K[y][1]
 if x<10 and y>=10:return 2*K[x][0]+col[y-10][K[x][1]]
 z=qmul(x-10,y-10)
 return 0 if z==-1 else z+10
T=[[mul(x,y) for y in range(16)] for x in range(16)]
acts=[(j,)*4 for i,j in K]+state
assert all(T[10][x]==T[x][10]==x for x in range(16))
assert all(T[T[x][y]][z]==T[x][T[y][z]] for x,y,z in itertools.product(range(16),repeat=3))
assert all(acts[T[x][y]][s]==acts[y][acts[x][s]] for s,x,y in itertools.product(range(4),range(16),range(16)))
assert all(T[x][k]<10 and T[k][x]<10 for x in range(16) for k in range(10))
assert all({T[T[x][k]][y] for x,y in itertools.product(range(16),repeat=2)}==set(range(10)) for k in range(10))
# Matrices use column vectors; right actions are anti-homomorphisms.
def aug(f):
 n=len(f)-1
 return sp.Matrix(n,n,lambda i,j:int(f[j+1]==i+1)-int(f[0]==i+1))
W=[aug(f) for f in state]
V=[aug(f) for f in row]
zeroW=sp.zeros(3);zeroV=sp.zeros(4)
for i,j in itertools.product(range(6),repeat=2):
 z=qmul(i,j)
 assert W[j]*W[i]==(zeroW if z==-1 else W[z])
 assert V[i]*V[j]==(zeroV if z==-1 else V[z])
e4W=W[0]-W[1]-W[2]-W[3]
e4V=V[0]-V[1]-V[2]-V[3]
assert e4W==zeroW
assert e4V==sp.diag(0,0,0,1)
# Unique balanced form, row basis (core difference,x,y), row-action
# basis (r1-r0,r2-r0,r3-r0,r4-r0).
# Solve R_m^t L = L L_m exactly.
unknown=sp.symbols('l0:12')
L=sp.Matrix(3,4,unknown)
eq=[]
for m in range(6):eq.extend(list(W[m].T*L-L*V[m]))
C=sp.linear_eq_to_matrix(eq,unknown)[0]
ns=C.nullspace();assert len(ns)==1
form=sp.Matrix(3,4,list(ns[0]))
assert form.rank()==2
assert form[0,:]!=sp.zeros(1,4)
# D=Q*core difference is exactly W rad(A), since rad(A)=Qa+Qb.
rad_image=sp.Matrix.hstack(W[4],W[5]).columnspace()
assert len(rad_image)==1 and rad_image[0][1:]==[0,0]
# Exact right projective resolution of W=S1+e2A:
# 0 -> e3A --b--> e2A --(a,0)--> e1A+e2A -> W -> 0.
# q bases are obtained literally from the multiplication table.
qbases={i:[j for j in range(6) if qmul(i,j)==j] for i in (1,2,3)}
assert qbases=={1:[1,4],2:[2,5],3:[3]}
d2=sp.Matrix([[int(qmul(5,x)==y) for x in qbases[3]] for y in qbases[2]])
d1=sp.Matrix([[int(qmul(4,x)==y) for x in qbases[2]] for y in qbases[1]]+[[0,0],[0,0]])
assert d1*d2==sp.zeros(4,1)
assert d2.rank()==1 and d1.rank()==1
# Tensor with V: e_i A tensor_A V is e_i V. Literal arrow maps.
vi={i:V[i].columnspace() for i in (1,2,3)}
assert [len(vi[i]) for i in (1,2,3)]==[0,1,2]
# Tensor differential d1 is a=0, d2 is b:V3 -> V2.
C0=V[1].rank()+V[2].rank();C1=V[2].rank();C2=V[3].rank()
td1_rank=0
td2_rank=(V[5]*sp.Matrix.hstack(*vi[3])).rank()
tor=[C0-td1_rank,C1-td1_rank-td2_rank,C2-td2_rank]
assert tor==[1,0,1]
# Transient quotient P=W/D: e1 and e2 act by distinct projections.
P1=W[1][1:,1:];P2=W[2][1:,1:]
assert P1==sp.diag(1,0) and P2==sp.diag(0,1)
# Literal 3-state retraction: delete x, retaining core 0,1 and transient y.
r=(0,1,0,3)
assert all(r[acts[m][s]]==acts[m][r[s]] for m,s in itertools.product(range(16),range(4)))
assert all(r[r[s]]==r[s] for s in range(4))
# Control: changing a required band product breaks associativity.
bad=[v[:] for v in T];bad[0][0]=1
assoc_bad=next(((x,y,z) for x,y,z in itertools.product(range(16),repeat=3) if bad[bad[x][y]][z]!=bad[x][bad[y][z]]),None)
assert assoc_bad is not None
# Control: omitting b's nonzero state action removes the radical core line.
badW=W.copy();badW[5]=sp.zeros(3)
assert sp.Matrix.hstack(badW[4],badW[5]).rank()==0
report={
 'verdict':'verified negative control for weakened algebra implication omitting dim(D tensor V)=1; no refutation of actual draft or B-00764',
 'monoid_order':16,'minimal_band_shape':[5,2],'outside_elements':6,
 'associativity_triples_checked':16**3,'act_laws_checked':4*16**2,
 'monoid_labels':mlabels,'multiplication_table':T,'state_actions':acts,
 'outside_row_actions':row,'outside_column_actions':col,
 'outside_state_actions':state,'contracted_table':[[qmul(i,j) for j in range(6)] for i in range(6)],
 'contracted_algebra':'radical-square-zero line e1->e2->e3, times Qe4',
 'right_module':'S1 + e2A','left_module':'Ae3 + S3 + S4',
 'core_character':'S3','core_tensor_dimension':2,'actual_draft_requires_core_tensor_dimension':1,'radical_image_dimension':1,
 'balanced_form_dimension':len(ns),'balanced_form_matrix':[list(map(int,form.row(i))) for i in range(3)],'balanced_form_rank':int(form.rank()),
 'tensor_chain_dimensions':[int(C0),int(C1),int(C2)],'tensor_differential_ranks':[int(td1_rank),int(td2_rank)],'tor_dimensions':[int(x) for x in tor],
 'higher_tor':'zero by displayed exact length-two projective resolution',
 'quotient_e1_matrix':[[1,0],[0,0]],'quotient_e2_matrix':[[0,0],[0,1]],
 'three_state_retraction':r,'negative_controls':{'bad_band_associativity_witness':assoc_bad,'removed_b_radical_image_dimension':0}
}
(out/'algebra_counterexample.json').write_text(json.dumps(report,indent=2)+'\n')
(out/'algebra_counterexample_table.tsv').write_text('\t'+'\t'.join(mlabels)+'\n'+'\n'.join(mlabels[i]+'\t'+'\t'.join(mlabels[x] for x in T[i]) for i in range(16))+'\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('multiplication_table','state_actions','outside_row_actions','outside_column_actions','outside_state_actions','monoid_labels','contracted_table')},indent=2))
