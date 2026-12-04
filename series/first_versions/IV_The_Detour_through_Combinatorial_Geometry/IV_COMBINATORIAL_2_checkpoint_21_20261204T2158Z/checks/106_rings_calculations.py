"""Exact controls for unit106 ring inserts; no semantic inventory is generated."""
from pathlib import Path
import itertools, json
import sympy as S

checks=[]
def record(name, condition):
    if not condition: raise AssertionError(name)
    checks.append({"check":name,"result":"PASS"})
def zero(v):
    if hasattr(v,"shape"):
        return all(S.expand(x)==0 for x in v)
    return S.expand(v)==0
def D(values, k=None):
    if k==0:return S.Integer(1)
    if k==1:return S.Integer(2)
    if k is None:k=len(values)+1
    if k==0:return S.Integer(1)
    a,c=S.Integer(1),S.Integer(2)
    for b in values:
        a,c=c,S.expand(2*c-b*a)
    return c
def matching(bs):
    k=len(bs)+1; ans=0
    for bits in itertools.product((0,1),repeat=len(bs)):
        if any(bits[i] and bits[i+1] for i in range(len(bits)-1)):continue
        selected=[i for i,t in enumerate(bits) if t]
        ans+=(-1)**len(selected)*2**(k-2*len(selected))*S.prod(bs[i] for i in selected)
    return S.expand(ans)

for n in range(1,6):
    bs=S.symbols(f"b0:{n}")
    dim=n+2; basis=[S.eye(dim)[:,i] for i in range(dim)]
    eta=basis[0]; cs=[S.prod(bs[:i]) for i in range(n+1)]
    ds=[S.prod(bs[i:]) for i in range(n+1)]
    beta=S.prod(bs); weight=S.prod(cs)
    rho=D(bs); sr=D(bs[1:],n); sl=D(bs[:-1],n); gam=D(bs[1:-1],n-1)
    rr=rho/(2 if n%2==0 else 1); ss=sr/(2 if n%2==1 else 1)
    def F(v):
        return S.expand(sum(cs[i]*v[i+1]**2 for i in range(n+1))
              -sum(cs[i+1]*v[i+1]*v[i+2] for i in range(n))-v[0]*v[1])
    K=S.zeros(dim)
    K[0,1]=K[1,0]=-1
    for i,c in enumerate(cs):K[i+1,i+1]=2*c
    for i in range(n):K[i+1,i+2]=K[i+2,i+1]=-cs[i+1]
    h=[]
    for i in range(n+1):
        col=basis[i]-2*basis[i+1]
        if i<n:col+=bs[i]*basis[i+2]
        h.append(col)
    Pi=rho*basis[0]
    for i in range(n+1):Pi+=D(bs[i+1:],n-i)*basis[i+1]
    U=S.zeros(dim,1)
    for i in range(-1,n):U+=D(bs[i+1:n-1],n-1-i)*basis[i+1]
    M=S.Matrix.hstack(*h,basis[-1])
    images=S.Matrix.hstack(*[-ds[i]*basis[i+1] for i in range(n+1)],-U)
    L=images*M.inv()
    Theta=sr*L+gam*Pi*Pi.T
    T=gam*Pi-sr*U
    explicit=-beta*basis[0]
    for i in range(1,n+1):explicit+=ds[i]*D(bs[1:i-1],i-1)*basis[i+1]
    record(f"n={n}: matching formula and reversal",zero(D(bs)-matching(bs)) and zero(D(bs)-D(bs[::-1])))
    record(f"n={n}: opposite continuant identity",zero(sr*sl-beta-gam*rho))
    record(f"n={n}: both determinant formulas",zero(K[1:,1:].det()-weight*rho) and zero(K.det()+weight*sr))
    record(f"n={n}: integral center pairings and norm",zero(K*Pi+sr*eta) and zero(F(Pi)+rr*ss))
    record(f"n={n}: fixed center and unitriangular dual basis",all(zero(x.T*Pi) for x in h) and M.det()==1)
    record(f"n={n}: symmetric reverse map",zero(L-L.T))
    record(f"n={n}: dual composition and opposite center",zero(L*K-beta*S.eye(dim)-gam*Pi*eta.T) and zero(L*eta+sl*Pi))
    record(f"n={n}: both cleared inverses",zero(Theta*K-beta*sr*S.eye(dim)) and zero(K*Theta-beta*sr*S.eye(dim)))
    record(f"n={n}: facet formula and polar column",zero(T-explicit) and zero(K*T-beta*sr*basis[-1]))
    record(f"n={n}: facet height and norm",zero(T[0]+beta) and zero(F(T)-beta*sr*gam/2))
    ts=[]
    for i in range(n+2):
        ti=T-sr*sum((ds[j]*basis[j+1] for j in range(i,n+1)),S.zeros(dim,1))
        ts.append(ti)
    record(f"n={n}: every dual-gallery reflection",all(zero((S.eye(dim)+basis[i+1]*h[i].T)*ts[i+1]-ts[i]) for i in range(n+1)))
    vertices=[sum(basis[:i+1],S.zeros(dim,1)) for i in range(n+2)]
    record(f"n={n}: isotropic gallery and all pairings",all(zero(F(v)) for v in vertices) and all(zero((vertices[i].T*K*vertices[j])[0]+cs[i]) for i in range(n+1) for j in range(i+1,n+2)))
    V=Pi-rho*basis[0]; V1=V-rho*basis[1]; W=sl*Pi-rho*U
    record(f"n={n}: centered vertex and dual polynomial norms",zero(F(V)-rr*ss) and zero(F(W)-beta*rho*sl/2))
    record(f"n={n}: sum versus difference radii",zero(F(V-V1)-rho**2) and zero(F(V+V1)-4*rr*ss+rho**2))
    record(f"n={n}: both uncentered edge sums",zero(F(vertices[0]+vertices[1])+1) and zero(F(ts[n]+ts[n+1])-beta*sr*(2*gam-sr)))
    z=S.Matrix(S.symbols(f"x0:{dim}"))
    record(f"n={n}: polynomial invariance all generators",all(zero(F((S.eye(dim)+basis[i+1]*h[i].T)*z)-F(z)) for i in range(n+1)))

# Independent finite-field geometry: projective singularity is tested from
# the equation and every partial derivative, not inferred from determinants.
def proj_vectors(p,dim):
    for first in range(dim):
        for rest in itertools.product(range(p),repeat=dim-first-1):
            yield (0,)*first+(1,)+rest
def rank_mod(A,p):
    A=[[int(x)%p for x in row] for row in A]; r=0
    if not A:return 0
    for c in range(len(A[0])):
        pos=next((i for i in range(r,len(A)) if A[i][c]),None)
        if pos is None:continue
        A[r],A[pos]=A[pos],A[r]
        inv=pow(A[r][c],-1,p);A[r]=[(v*inv)%p for v in A[r]]
        for i in range(len(A)):
            if i!=r:
                t=A[i][c];A[i]=[(a-t*b)%p for a,b in zip(A[i],A[r])]
        r+=1
        if r==len(A):break
    return r
cases=0
for p,maxn in [(2,5),(3,3),(5,2)]:
 for n in range(1,maxn+1):
  for bs in itertools.product(range(p),repeat=n):
    m=n+1;cs=[int(S.prod(bs[:i])) for i in range(m)]
    H=[[0]*m for _ in range(m)]
    for i in range(m):H[i][i]=2*cs[i]
    for i in range(m-1):H[i][i+1]=H[i+1][i]=-cs[i+1]
    K=[[0]*(m+1) for _ in range(m+1)]
    for i in range(m):
      for j in range(m):K[i+1][j+1]=H[i][j]
    K[0][1]=K[1][0]=-1
    def qnum(v):return (sum(cs[i]*v[i]*v[i] for i in range(m))-sum(cs[i+1]*v[i]*v[i+1] for i in range(m-1)))%p
    def fnum(v):return (qnum(v[1:])-v[0]*v[1])%p
    dq=int(S.prod(cs)*D(bs))//(2 if m%2 else 1)
    df=-int(S.prod(cs)*D(bs[1:],m-1))//(2 if (m+1)%2 else 1)
    sq=any(qnum(v)==0 and all(sum(H[i][j]*v[j] for j in range(m))%p==0 for i in range(m)) for v in proj_vectors(p,m))
    sf=any(fnum(v)==0 and all(sum(K[i][j]*v[j] for j in range(m+1))%p==0 for i in range(m+1)) for v in proj_vectors(p,m+1))
    assert sq==(dq%p==0),(p,bs,"q")
    assert sf==(df%p==0),(p,bs,"F")
    solv=rank_mod(H,p)==rank_mod([row+[int(i==0)] for i,row in enumerate(H)],p)
    if all(bs):assert solv==(rank_mod(H,p)==m),(p,bs,"center")
    cases+=1
record(f"{cases} exact finite-field smoothness and center models",True)

b0,b1=S.symbols("b0 b1")
H=S.Matrix([[2,-b0,0],[-b0,2*b0,-b0*b1],[0,-b0*b1,2*b0*b1]])
P=S.Matrix([[1,0,b0],[0,0,2],[0,1,1]])
record("ternary orthogonal basis and unit determinant",P.det()==-2 and zero(P.T*H*P-S.diag(2,2*b0*b1,2*b0*(4-b0-b1))))
record("real tail-scaling counterexample",S.diag(1,b0*b1,b0*(4-b0-b1)).subs({b0:-1,b1:1})==S.diag(1,-1,-4))
A=S.Matrix([[-1,1],[0,1]]); C=S.Matrix([[1,0],[1,-1]]);G=S.Matrix([[1,S.Rational(-1,2)],[S.Rational(-1,2),1]])
record("Hermitian positive example and order three",A.T*G*A==G and C.T*G*C==G and (A*C)**3==S.eye(2) and G.det()==S.Rational(3,4))
l0,l1,b=S.symbols("l0 l1 b",nonzero=True)
M=S.Matrix([[l0,b],[0,1]])*S.Matrix([[1,0],[1,l1]])
formula=l0/l1+l1/l0+b*b/(l0*l1)+2*b*(1/l0+1/l1)
record("general projective trace parameter",zero(S.cancel(M.trace()**2/M.det()-2-formula)))
for j in range(2,6):
 xs=S.symbols(f"a0:{j}")
 C=S.diag(*xs)
 for i in range(j-1):C[i,i+1]=C[i+1,i]=1
 rot=C.det()-(C[1:-1,1:-1].det() if j>2 else 1)
 prod=S.eye(2)
 for x in xs:prod=prod*S.Matrix([[x,-1],[1,0]])
 record(f"rotundus transfer trace j={j}",zero(prod.trace()-rot))
 if 3<=j<=4:
  E=S.zeros(j);E[0,j-1]=1;E[j-1,0]=-1
  block=E.row_join(C).col_join((-C).row_join(E))
  record(f"rotundus alternating determinant j={j}",zero(block.det()-rot**2))
tile=S.Matrix([[j-i for j in range(8)] for i in range(7)])
record("integer tiling all adjacent two and three minors",all(tile[i:i+2,j:j+2].det()==1 for i in range(6) for j in range(7)) and all(tile[i:i+3,j:j+3].det()==0 for i in range(5) for j in range(6)))
out={"checks":checks,"count":len(checks),"finite_field_models":cases,"status":"PASS"}
Path(__file__).with_suffix(".json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({"count":len(checks),"finite_field_models":cases,"status":"PASS"}))

