# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: thm-p3b-prime-dual-hasse, thm-p3b-prime-original-hasse: H(s)=sum s_i^2 q_i(s) and Delta(y)=sum y_i P_i(y)^2 for l=5,7.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_prime_hypersurfaces.py    Needs: sympy
# Theorems thm-p3b-prime-dual-hasse / -original-hasse: H(s)=sum s_i^2 q_i(s) and Delta(y)=sum y_i P_i(y)^2,
# for l=5,7 and several coefficient supports over F_2.
import sympy as sp, itertools
from sympy.polys.matrices import DomainMatrix
def pf(A,rows):
    if not rows: return sp.Integer(1)
    r0=rows[0]; tot=0
    for k in rows[1:]:
        if A[r0,k]!=0:
            tot+=A[r0,k]*pf(A,[r for r in rows if r not in (r0,k)])
    return sp.expand(tot)
def run(l,c):
    inv2=(l+1)//2
    s=sp.symbols(f's0:{l}'); y=sp.symbols(f'y0:{l}')
    cc=lambda d: c[min(d%l,(-d)%l)] if d%l else 0
    M=sp.Matrix(l,l,lambda k,j: cc(2*(k-j))*s[(2*k-j)%l])
    B=sp.Matrix(l,l,lambda i,j: cc(i-j)*y[((i+j)*inv2)%l])
    R=sp.GF(2)[s]
    G=lambda e: sp.Poly(e,*s,modulus=2)
    assert all(G(e).is_zero for e in M*sp.Matrix(s))
    def minor_det(i,j):
        Mm=M.copy(); Mm.row_del(i); Mm.col_del(j)
        return R.to_sympy(DomainMatrix.from_list_sympy(l-1,l-1,Mm.tolist()).convert_to(R).det())
    adj=sp.Matrix(l,l,lambda a,b: minor_det(b,a))   # char 2: no signs
    q=[sp.div(G(adj[0,i]),G(s[0]))for i in range(l)]
    assert all(r.is_zero for _,r in q); q=[a for a,_ in q]
    # adj = s q^t
    assert all((G(adj[i,j])-G(s[i])*q[j]).is_zero for i in range(l) for j in range(l))
    H=sum((G(s[i]**2)*q[i] for i in range(l)),G(0))
    # chart s0=1: det N with N_{ji}=M(i,j)+t_i^2 M(0,j), i,j != 0
    t=[1]+list(s[1:])
    Mt=M.subs(s[0],1)
    N=sp.Matrix(l-1,l-1,lambda jj,ii: Mt[ii+1,jj+1]+t[ii+1]**2*Mt[0,jj+1])
    R1=sp.GF(2)[s[1:]]
    detN=DomainMatrix.from_list_sympy(l-1,l-1,N.tolist()).convert_to(R1).det()
    chart_ok=(sp.Poly(R1.to_sympy(detN),*s[1:],modulus=2)-sp.Poly(H.as_expr().subs(s[0],1),*s[1:],modulus=2)).is_zero
    sq_ok=all(max(m)>=2 for m in H.monoms())
    Tw=all(sum(i*e for i,e in enumerate(m))%l==0 for m in H.monoms())
    Sinv=(sp.Poly(H.as_expr().subs({s[i]:s[(i+1)%l] for i in range(l)},simultaneous=True),*s,modulus=2)-H).is_zero
    # dual Pfaffian polynomial
    P=[pf(B,[r for r in range(l) if r!=i]) for i in range(l)]
    D=sp.Poly(sum(y[i]*P[i]**2 for i in range(l)),*y,modulus=2)
    dsq=all(max(m)>=2 for m in D.monoms()); dT=all(sum(i*e for i,e in enumerate(m))%l==0 for m in D.monoms())
    dS=(sp.Poly(D.as_expr().subs({y[i]:y[(i+1)%l] for i in range(l)},simultaneous=True),*y,modulus=2)-D).is_zero
    return dict(degH=H.total_degree(),chart=chart_ok,H_in_squares=sq_ok,H_Tweight0=Tw,H_Sinv=Sinv,
                degDelta=D.total_degree(),D_in_squares=dsq,D_Tweight0=dT,D_Sinv=dS,
                )
for l,cs in ((5,[(0,1,1),(0,1,0),(0,0,1)]),(7,[(0,1,1,1),(0,1,0,0),(0,1,1,0),(0,0,1,1)])):
    for c in cs:
        print(l,c,run(l,c))
# Thm thm-p3b-prime-cycle-stable-corank: det N_s = H(1,s_1..s_{n-1}) and the stable test J(r) not identically zero.
import sympy as sp
from sympy.polys.matrices import DomainMatrix
for n in (3,5,7,9,11):
    s=sp.symbols(f's0:{n}')
    M=sp.zeros(n,n)
    for i in range(n):
        M[i,(i+1)%n]+=s[(i-1)%n]; M[i,(i-1)%n]+=s[(i+1)%n]
    assert all(sp.Poly(e,*s,modulus=2).is_zero for e in M*sp.Matrix(s))
    t=[sp.Integer(1)]+list(s[1:])
    Mt=M.subs(s[0],1)
    N=sp.Matrix(n-1,n-1,lambda i,j: Mt[j+1,i+1]+Mt[0,i+1]*t[j+1]**2)
    R=sp.GF(2)[s[1:]]
    d=R.to_sympy(DomainMatrix.from_list_sympy(n-1,n-1,N.tolist()).convert_to(R).det())
    H=sum(s[i]**2*sp.Mul(*[s[j] for j in range(n) if j not in ((i-1)%n,(i+1)%n,i)])*s[i] for i in range(n))
    # note: product over j not in {i-1,i+1} includes j=i once; with s_i^2 that gives exponent 3 at i
    H=sum(s[i]**2*sp.Mul(*[s[j] for j in range(n) if j not in ((i-1)%n,(i+1)%n)]) for i in range(n))
    ok=(sp.Poly(d,*s[1:],modulus=2)-sp.Poly(H.subs(s[0],1),*s[1:],modulus=2)).is_zero
    # J(r) = (r^[2])^t T r on W, T = inverse of A on W
    A=sp.Matrix(n,n,lambda i,j: 1 if (j-i)%n in (1,n-1) else 0)
    Bw=sp.Matrix(n,n-1,lambda i,j: 1 if i==0 or i==j+1 else 0)   # basis e_j+e_0 of W
    # A_W in this basis: solve A*Bw = Bw*X over GF(2)
    X=sp.Matrix(n-1,n-1,lambda i,j: sp.Symbol(f'x{i}_{j}'))
    eqs=[e for e in (A*Bw-Bw*X) ]
    sol=sp.solve_linear_system if False else None
    # direct: coordinates in basis e_j+e_0: vector w in W has coords w_1..w_{n-1}
    AW=sp.Matrix(n-1,n-1,lambda i,j: (A*Bw)[i+1,j])
    AWm=AW.applyfunc(lambda e:e%2)
    detAW=AWm.det()%2
    TW=AWm.inv_mod(2)
    G=Bw.T*Bw   # Gram matrix of the dot product on W in this basis
    x=sp.symbols(f'x1:{n}')
    xv=sp.Matrix(x); x2=xv.applyfunc(lambda e:e**2)
    # J(r) = (r^[2])^t T r with r = Bw x ; T r = Bw (TW x) ; pairing via dot product: (Bw x^[2])^t Bw TW x
    J=sp.expand((x2.T*G*TW*xv)[0])
    Jp=sp.Poly(J,*x,modulus=2)
    print(f"n={n}: det N_s = H(1,s) {ok}; det A_W = {detAW}; J not identically zero: {not Jp.is_zero}")
