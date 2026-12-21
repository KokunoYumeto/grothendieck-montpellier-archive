# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: lem-p3b-odd-pfaffian and the relative determinant identity in characteristic two.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_frobenius_ranks_pfaffian.py    Needs: sympy
# Lemma lem-p3b-odd-pfaffian and eq. (relative-det) in characteristic two; fresh sympy code.
import sympy as sp, itertools, time
from sympy.polys.matrices import DomainMatrix
I=[(x,y) for x in range(3) for y in range(3)]
idx={a:n for n,a in enumerate(I)}
S=sp.symbols('s0:9'); al=sp.symbols('al0:4')
dirs=[(1,0),(0,1),(1,1),(1,2)]
def direction(a,b):
    d=((b[0]-a[0])%3,(b[1]-a[1])%3)
    for i,v in enumerate(dirs):
        if d in (v,((-v[0])%3,(-v[1])%3)): return i
def T(a,b,c):
    if len({a,b,c})<3: return 0
    i=direction(a,b)
    if direction(a,c)!=i: return 0
    return al[i]
M=sp.zeros(9,9)
for a in I:
    for b in I:
        M[idx[a],idx[b]]=sum(S[idx[c]]*T(c,b,a) for c in I)
R2=sp.GF(2)[list(al)+list(S)]
red=lambda e: R2.from_sympy(sp.expand(e))
assert all(red(M[i,i])==R2.zero for i in range(9)) and all(red(M[i,j]-M[j,i])==R2.zero for i in range(9) for j in range(9))
assert all(red(e)==R2.zero for e in M*sp.Matrix(S))
def pf(A,rows):
    if not rows: return 1
    r0=rows[0]; tot=0
    for k in rows[1:]:
        rest=[r for r in rows if r not in (r0,k)]
        if A[r0,k]!=0: tot+=A[r0,k]*pf(A,rest)
    return tot
lines={i:[] for i in range(4)}
for i,v in enumerate(dirs):
    seen=set()
    for a in I:
        L=frozenset(((a[0]+t*v[0])%3,(a[1]+t*v[1])%3) for t in range(3))
        if L not in seen: seen.add(L); lines[i].append(L)
Pstar=sum(s**3 for s in S)
Pi=[sum(sp.Mul(*[S[idx[a]] for a in L]) for L in lines[i]) for i in range(4)]
q=sp.Mul(*al)*Pstar+sum(al[i]*sum(al[j]**3 for j in range(4) if j!=i)*Pi[i] for i in range(4))
t0=time.time()
ok=True
for a in range(9):
    rows=[r for r in range(9) if r!=a]
    P=pf(M,rows)
    ok&= red(P-q*S[a])==R2.zero
print("Pf(M_hat a) == q s_a for all a:",ok,"(%.1fs)"%(time.time()-t0))
# relative determinant on s0=1 (index of (0,0) is 0)
sub={S[0]:1}
Ms=M.subs(sub); s=[1]+list(S[1:])
R=sp.zeros(8,8)
for i in range(1,9):
    for j in range(1,9):
        R[i-1,j-1]=Ms[i,j]+s[j]**2*Ms[i,0]
Rring=sp.GF(2)[list(al)+list(S[1:])]
detR=DomainMatrix.from_list_sympy(8,8,R.tolist()).convert_to(Rring).det()
rhs=Rring.from_sympy(sp.expand((q**2*Pstar).subs(sub)))
print("det R(s) == q^2 * sum s_a^3 :",detR==rhs)
# zero locus of q in alpha (as polynomial in s): coefficients of P*, P_i must vanish
coeffs=[sp.Mul(*al)]+[al[i]*sum(al[j]**3 for j in range(4) if j!=i) for i in range(4)]
# count projective solutions over F_4 and F_16 subfields? use algebraic argument check: solutions with r nonzero coords, cubes equal
print("q coefficient system:",coeffs)
