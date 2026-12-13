#!/usr/bin/env python3
"""Finite, exact controls for Frobenius assembly and square-zero obstructions."""
from pathlib import Path
import datetime,hashlib,itertools,json
import sympy as S
R=Path('/tmp/series_book_i_c2/work/SERIES_BOOK_I/TOME_I_A/records/C2_INTEGRATION/COMPUTATION_REPLAY/check_positive_characteristic_controls');out=R/'records/POSITIVE_CHARACTERISTIC_CONTROL.json'
assert not out.exists()
def clean(f,p):return {m:v%p for m,v in f.items() if v%p}
def mul(f,g,p,N):
    out={}
    for a,x in f.items():
        for b,y in g.items():
            m=tuple(a[i]+b[i] for i in range(3))
            if m[2]<N:out[m]=(out.get(m,0)+x*y)%p
    return clean(out,p)
def normal_groups(f,p):
    groups={}
    for m,v in f.items():
        q,r=zip(*(divmod(a,p) for a in m));groups.setdefault(tuple(r),{})[tuple(q)]=v%p
    return groups
def rebuild(groups,p):
    out={}
    for r,coeff in groups.items():
        for q,v in coeff.items():
            m=tuple(p*q[i]+r[i] for i in range(3));assert m not in out
            out[m]=pow(v,p,p)
    return clean(out,p)
def deriv(f,j,p):
    out={}
    for m,v in f.items():
        if m[j]%p:
            a=list(m);a[j]-=1;out[tuple(a)]=v*m[j]%p
    return clean(out,p)
assembly=[]
for p in (2,3,5,7):
    for N in (3,7,11,16):
        # The actual truncated expansion of 1/(c+b*t), with Laurent coefficients.
        f={(-i-1,i,i):(-1)**i%p for i in range(N)}
        assert mul(f,{(1,0,0):1,(0,1,1):1},p,N)=={(0,0,0):1}
        groups=normal_groups(f,p);assert rebuild(groups,p)==f
        for r,co in groups.items():
            coefficient_power={tuple(p*a for a in q):v for q,v in co.items()}
            assert all(not deriv(coefficient_power,j,p) for j in range(3))
        assembly.append({'p':p,'t_truncation':N,'monomial_groups':len(groups),'rational_series_inverse_identity':True,'finite_frobenius_reconstruction':True,'coefficient_powers_have_zero_derivative':True})
dual_counts=[]
for p in (2,3,5):
    checks=0
    pairs=list(itertools.product(range(p),repeat=2))
    for lam in range(p):
        for f in pairs:
            for g in pairs:
                # Multiply in the two-jet quotient and independently in dual numbers.
                fg=(f[0]*g[0]%p,(f[0]*g[1]+f[1]*g[0])%p)
                lifted_fg=(fg[0],lam*fg[1]%p)
                lf=(f[0],lam*f[1]%p);lg=(g[0],lam*g[1]%p)
                product=(lf[0]*lg[0]%p,(lf[0]*lg[1]+lf[1]*lg[0])%p)
                assert lifted_fg==product;checks+=1
    dual_counts.append({'p':p,'multiplicativity_checks':checks,'meaning':'The known perfect-field evaluation map, lifted by sending the parameter to any scalar multiple of the square-zero element.'})
u,a,e=S.symbols('u a e');adverse=[]
for p in (2,3,5,7):
    expansion=S.Poly(S.expand((u+a*e)**p),u,a,e,modulus=p)
    kept=0
    for m,c in expansion.terms():
        if m[2]<2:kept+=int(c)*u**m[0]*a**m[1]*e**m[2]
    assert S.Poly(kept-u**p,u,a,e,modulus=p).is_zero
    assert not S.Poly(kept-(u**p+e),u,a,e,modulus=p).is_zero
    assert S.Poly(S.diff(u**p,u),u,modulus=p).is_zero
    adverse.append({'p':p,'pth_power_of_every_lift':'u^p','required_twisted_base_value':'u^p+epsilon','nonzero_obstruction':'epsilon','jacobian_entry':0})
obj={'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_I_C2 / integrate_tome_a; inherited program replay',
 'method':'Sparse Laurent-polynomial arithmetic and exact prime-field polynomial arithmetic, directly from the ring multiplication and Frobenius definitions.',
 'assembly_controls':assembly,'perfect_field_square_zero_controls':dual_counts,'inseparable_adverse_controls':adverse,
 'known_positive_case':r'For \(k=K=\mathbf F_p\), the finite Frobenius basis is \(1,t,\ldots,t^{p-1}\), the ordinary differential basis is \(dt\), and evaluation at zero lifts to dual numbers by \(t\mapsto\lambda\varepsilon\).',
 'adverse_case':r'For \(k=\mathbf F_p(s)\subset K=\mathbf F_p(u)\), \(u^p=s\), take \(C=K[\varepsilon]/(\varepsilon^2)\) with base map \(s\mapsto u^p+\varepsilon\). Every lift of \(u\) has \(p\)-th power \(u^p\), so the coefficient-field identity cannot lift. The zero differential of the relation shows why free ordinary differentials alone cannot certify formal smoothness.',
 'infinite_boundary':r'The case \(k=K=\mathbf F_p(s_1,s_2,\ldots)\) has empty relative basis and fails the absolute condition. Every finite collection of coefficients fits a finite subextension; finite truncations cannot establish that the entire series does. The frozen proof proves this failure by unbounded finite-subextension degrees.',
 'limits':'These controls do not prove the infinite absolute-rank obstruction or the full universal lifting property. The finite Frobenius presentation and the two infinite obstructions are proved and reviewed separately. No formal certificate is claimed.',
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'formal_verification':False}
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'assembly_controls':len(assembly),'dual_number_checks':sum(x['multiplicativity_checks'] for x in dual_counts),'adverse_primes':len(adverse),'receipt_sha256':hashlib.sha256(out.read_bytes()).hexdigest()}))
