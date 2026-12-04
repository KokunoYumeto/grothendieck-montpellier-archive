"""Independent exact calculations for unit 022, rings auditor.

No writer certificate is imported. Binary vectors use even subsets of an
odd polygon, rather than the writer's quotient-coordinate implementation.
This program records mathematical computations, never source-reading or
coverage/audit decisions.
"""
from collections import Counter, deque
from itertools import combinations, permutations
from pathlib import Path
import json
import math
import sympy as sp

records = []


def record(name, **data):
    records.append(dict(name=name, **data))


def symbolic_calculations():
    x, a, z, w = sp.symbols('x a z w')
    f = x**3 * (x*x - 2*x + a)**2
    q = 7*x*x - 10*x + 3*a
    assert sp.expand(sp.diff(f, x) - x*x*(x*x-2*x+a)*q) == 0
    A = -sp.Rational(16, 7**6)*(21*a-25)*(49*a*a-476*a+400)
    B = -sp.Rational(192, 7**6)*a*(7*a-10)*(28*a-25)
    assert sp.expand(sp.rem(f, q, x) - (A*x+B)) == 0
    p = 49*a*a-476*a+400
    assert sp.gcd(p, B) == 1
    assert sp.gcd(p, (21*a-25)*a*(a-1)) == 1
    assert sp.solve(p, a) == [(34-6*sp.sqrt(21))/7, (34+6*sp.sqrt(21))/7]
    record('degree-seven derivative, full remainder and distinct normalized roots',
           remainder_constant=str(sp.factor(B)), quadratic_discriminant=int(sp.discriminant(p, a)))
    # A source-only numerical discriminator, not a new chapter assertion.
    assert B.subs(a, 2) == -sp.Rational(47616, 117649)
    wrong = -sp.Rational(196, 7**6)*a*(7*a-10)*(28*a-25)
    assert wrong.subs(a, 2) == -sp.Rational(48608, 117649)
    record('findings-only printed 196 discriminator', actual=str(B.subs(a, 2)),
           printed=str(wrong.subs(a, 2)))

    f6 = x**3*(x-1)**2*(x-a)
    q6 = 6*x*x-(5*a+4)*x+3*a
    assert sp.expand(sp.diff(f6, x)-x*x*(x-1)*q6) == 0
    rem = sp.rem(f6, q6, x)
    cubic = 25*a**3-12*a*a-24*a-16
    linear = -(25*a*a-32*a+16)*cubic/6**5
    assert sp.expand(rem).coeff(x) == sp.expand(linear)
    c = -(a*a+52*a-32)/1500
    assert sp.rem(rem.subs(x, 0)-c, cubic, a) == 0
    assert sp.Poly(cubic, a, modulus=7).is_irreducible
    assert sp.discriminant(cubic, a) == -5038848
    assert sp.gcd(cubic, a*(a-1)*c) == 1
    record('degree-six derivative, cubic, critical value and Galois discriminant',
           cubic=str(cubic), discriminant=int(sp.discriminant(cubic, a)))

    phi = sum(w**i for i in range(5))
    def zero(expr):
        n, d = sp.cancel(expr).as_numer_denom()
        assert sp.rem(n, phi, w) == 0, sp.factor(sp.rem(n, phi, w))
        assert sp.rem(d, phi, w) != 0
    aa = w+w**4
    delta = w-w**4
    d = z-1
    ff = {i:(z-w**i)/d for i in range(1,5)}
    aa_z = (z*z-aa*z+1)/d**2
    bb_z = (z*z+(1+aa)*z+1)/d**2
    zero(delta**2+aa+3)
    zero(aa**2+aa-1)
    zero(ff[1]*ff[4]-aa_z)
    zero(ff[2]*ff[3]-bb_z)
    rows = {
        1:((2,), (3,), (2*z+1+aa)/d, -aa/d),
        2:((1,), (4,), (2*z-aa)/d, -1/d),
        3:((1,2), (3,4), (2*z*z+z-1-aa)/d**2, -((1+aa)*z+aa)/d**2),
        4:((1,3), (2,4), (2*z*z+z+aa)/d**2, ((aa-1)*z-1)/d**2),
        6:((1,2,3), (2,3,4), bb_z*(2*z-aa)/d, -bb_z/d),
        7:((1,2,4), (1,3,4), aa_z*(2*z+1+aa)/d, -aa_z*aa/d),
    }
    for i, (ii,jj,ss,tt) in rows.items():
        m2 = sp.prod(ff[j] for j in ii)
        n2 = sp.prod(ff[j] for j in jj)
        zero(m2+n2-ss)
        zero(m2-n2-delta*tt)
        record('quadratic fixed-field model '+str(i), sum_identity=True, difference_identity=True)
    root5 = 2*aa+1
    zero(root5**2-5)
    zero(bb_z-aa_z-root5*z/d**2)
    zero(2*(aa_z+bb_z)-4-10*z/d**2)
    record('rational fifth model and its square-root-five normalization', identities=3)


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inverse(p):
    q = [0]*len(p)
    for i,j in enumerate(p): q[j]=i
    return tuple(q)


def power(p, k):
    ans=tuple(range(len(p)))
    for _ in range(k): ans=compose(p, ans)
    return ans


def cycles(p):
    seen=set(); ls=[]
    for i in range(len(p)):
        if i in seen: continue
        j=i; n=0
        while j not in seen:
            seen.add(j); n+=1; j=p[j]
        ls.append(n)
    return tuple(sorted(ls, reverse=True))


def canonical(p,q):
    """All root choices, with breadth-first generator labelling."""
    codes=[]; n=len(p)
    for root in range(n):
        labels={root:0}; order=[root]
        for i in order:
            for j in [p[i],q[i]]:
                if j not in labels:
                    labels[j]=len(order); order.append(j)
        assert len(order)==n
        codes.append(tuple(labels[p[i]] for i in order)+tuple(labels[q[i]] for i in order))
    return min(codes)


def tree_calculations():
    for n,black,white,expected in [(7,(3,2,2),(2,2,1,1,1),2),(6,(3,2,1),(2,2,1,1),3)]:
        face=tuple(list(range(1,n))+[0]); pairs=[]
        for x in permutations(range(n)):
            if cycles(x)!=black: continue
            y=compose(inverse(x),inverse(face))
            if cycles(y)==white: pairs.append((x,y))
        classes={canonical(x,y):(x,y) for x,y in pairs}
        assert len(classes)==expected
        assert len(pairs)==n*expected
        mirrored={c:canonical(inverse(x),inverse(y)) for c,(x,y) in classes.items()}
        assert sum(a==b for a,b in mirrored.items()) == (2 if n==7 else 1)
        if n==7:
            count=0
            for x,y in pairs:
                for k in range(42):
                    if math.gcd(k,42)!=1: continue
                    assert canonical(power(x,k),power(y,k))==canonical(x,y)
                    count+=1
            assert count==168
            record('all degree-seven plane trees and simultaneous powers', fixed_face_pairs=len(pairs),
                   classes=len(classes), powering_cases=count, mirror_fixed=2)
        else:
            orders=[]
            for x,y in classes.values():
                group={tuple(range(n))}; todo=list(group)
                for g in todo:
                    for gen in [x,y]:
                        h=compose(gen,g)
                        if h not in group: group.add(h); todo.append(h)
                assert len(group)==720
                orders.append(len(group))
            record('all degree-six trees, mirrors and generated monodromy groups',
                   fixed_face_pairs=len(pairs), classes=len(classes), mirror_fixed=1,
                   group_orders=orders, regular_genus=1+720*(1-sp.Rational(1,6)-sp.Rational(1,2)-sp.Rational(1,6))/2)


def polygon_calculations(ell):
    full=(1<<ell)-1
    vv=tuple(v for v in range(full+1) if v.bit_count()%2==0)
    ee=[full^(1<<i) for i in range(ell)]
    def transform(v,fn):
        return sum(1<<fn(i) for i in range(ell) if (v>>i)&1)
    def shift(v,j=1): return transform(v,lambda i:(i-j)%ell)
    def mult(v,k): return transform(v,lambda i:(k*i)%ell)
    def sh(H,j): return frozenset(shift(v,j) for v in H)
    def mu(H,k): return frozenset(mult(v,k) for v in H)
    def plane(a,b): return frozenset([0,a,b,a^b])
    planes={plane(a,b) for a,b in combinations(vv[1:],2)}
    assert len(planes)==(35 if ell==5 else 651)
    def pkey(H): return tuple(sorted(H))
    def orbitkey(H): return min(pkey(sh(H,j)) for j in range(ell))
    reps={orbitkey(H):H for H in planes}
    assert len(reps)==(7 if ell==5 else 93)
    classes_by_stabilizer=Counter(); classes_by_r=Counter()
    for H in reps.values():
        AH=[k for k in range(1,ell) if orbitkey(mu(H,k))==orbitkey(H)]
        classes_by_stabilizer[len(AH)]+=1
        classes_by_r[sum(e in H for e in ee)]+=1
    assert dict(classes_by_stabilizer)==({2:6,4:1} if ell==5 else {6:2,3:4,2:33,1:54})
    assert dict(classes_by_r)==({2:2,1:3,0:2} if ell==5 else {2:3,1:25,0:65})
    record('even-subset plane and multiplier enumeration ell='+str(ell),
           planes=len(planes),cyclic_classes=len(reps),stabilizer_counts=dict(classes_by_stabilizer),
           inertia_counts=dict(classes_by_r))
    composition_checks=0; passport_checks=0; well_defined_checks=0
    for H in planes:
        shifts=[sh(H,j) for j in range(ell)]
        assert set.intersection(*(set(J) for J in shifts))=={0}
        assert sum(J==H for J in shifts)==1
        AH={}
        for k in range(1,ell):
            bb=[b for b in range(ell) if sh(mu(H,k),b)==H]
            if bb:
                assert len(bb)==1
                AH[k]=bb[0]
        for k,bk in AH.items():
            for h,bh in AH.items():
                assert AH[k*h%ell]==(bk+k*bh)%ell
        # A left coset (v,j)H has vectors v+S^j(H), not v+H.
        def canon(v,j):
            j%=ell
            return (min(v^w for w in shifts[j]),j)
        sheets=tuple(sorted({canon(v,j) for v in vv for j in range(ell)}))
        idx={s:i for i,s in enumerate(sheets)}
        def left(a,j,s):
            v,k=s
            return canon(a^shift(v,j),j+k)
        rho=tuple(idx[left(0,1,s)] for s in sheets)
        e0=tuple(idx[left(ee[0],0,s)] for s in sheets)
        infinity=inverse(compose(rho,e0))
        r=sum(e in H for e in ee); q=len(vv)//4
        assert cycles(rho)==(ell,)*q
        assert cycles(infinity)==(ell,)*q
        assert cycles(e0)==(2,)*(q*(ell-r)//2)+(1,)*(q*r)
        genus=1+(len(sheets)-len(cycles(rho))-len(cycles(e0))-len(cycles(infinity)))//2
        assert genus==1+q*(ell-r-4)//4
        passport_checks+=1
        PP={}; QQ={}
        for k,b in AH.items():
            def P(v,j): return canon(mult(v,k),k*j-b)
            def Q(v,j): return canon(shift(mult(v,k),b),k*j)
            PP[k]=tuple(idx[P(v,j)] for v,j in sheets)
            QQ[k]=tuple(idx[Q(v,j)] for v,j in sheets)
            assert len(set(PP[k]))==len(sheets)==len(set(QQ[k]))
            for v,j in sheets:
                for h in shifts[j]:
                    assert P(v^h,j)==P(v,j)
                    assert Q(v^h,j)==Q(v,j)
                    well_defined_checks+=2
            assert QQ[k][idx[canon(0,0)]]==idx[canon(0,0)]
            assert PP[k][idx[canon(0,0)]]==idx[canon(0,-b)]
        for k in AH:
            for h in AH:
                assert compose(PP[k],PP[h])==PP[k*h%ell]
                assert compose(QQ[k],QQ[h])==QQ[k*h%ell]
                composition_checks+=2*len(sheets)
    record('all left-coset branch and descent actions ell='+str(ell),
           plane_passports=passport_checks, representative_well_defined_checks=well_defined_checks,
           sheet_composition_checks=composition_checks)
    if ell==5:
        HH={1:plane(ee[1],ee[4]),2:plane(ee[2],ee[3]),
            3:plane(ee[1]^ee[2],ee[3]^ee[4]),
            4:plane(ee[1]^ee[3],ee[2]^ee[4]),
            5:plane(ee[2]^ee[3],ee[1]^ee[4]),
            6:plane(ee[2]^ee[3],ee[1]^ee[2]^ee[4]),
            7:plane(ee[1]^ee[2]^ee[3],ee[1]^ee[4])}
        assert len({orbitkey(H) for H in HH.values()})==7
        partners={1:2,2:1,3:4,4:3,5:5,6:7,7:6}
        chars={1:[(2,),(3,)],2:[(1,),(4,)],3:[(1,2),(3,4)],
               4:[(1,3),(2,4)],5:[(2,3),(1,4)],
               6:[(1,2,3),(2,3,4)],7:[(1,2,4),(1,3,4)]}
        for i,H in HH.items():
            assert orbitkey(mu(H,2))==orbitkey(HH[partners[i]])
            assert mu(H,4)==H
            # Character i has original coordinate v_i+v_0 in even subsets.
            annihilator={v for v in vv if all(sum(((v>>j)&1)^(v&1) for j in C)%2==0 for C in chars[i])}
            assert annihilator==set(H)
        H=sh(HH[1],1)
        bb=[b for b in range(5) if sh(mu(H,4),b)==H]
        assert bb==[2]
        record('seven explicit annihilators and shifted plane pointing',
               multiplier_two_partners=partners, shifted_b4=bb[0], descended_base_rotation=3)


if __name__=='__main__':
    symbolic_calculations()
    tree_calculations()
    polygon_calculations(5)
    polygon_calculations(7)
    payload={'author':'rings_writer, independent auditor', 'representation':'even binary subsets of an odd polygon',
             'mathematical_records':len(records), 'records':records}
    path=Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(payload,indent=2,default=str)+'\n')
    print(json.dumps(payload,indent=2,default=str))
