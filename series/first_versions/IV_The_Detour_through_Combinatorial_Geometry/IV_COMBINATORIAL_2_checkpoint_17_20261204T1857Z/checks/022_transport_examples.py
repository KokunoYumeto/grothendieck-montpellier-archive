"""Exact calculations supporting the worked examples in unit 022.

No numerical analytic continuation is used: finite permutations, F2 subspaces,
semidirect products, and polynomial quotient rings are computed exactly.
"""
from collections import Counter
from itertools import permutations, combinations
from math import gcd
from pathlib import Path
import json
import sympy as sp


def compose(p, q): return tuple(p[q[i]] for i in range(len(p)))
def inverse(p):
    q = [0]*len(p)
    for i, j in enumerate(p): q[j] = i
    return tuple(q)
def power(p, n):
    ans = tuple(range(len(p)))
    for _ in range(n): ans = compose(ans, p)
    return ans
def cycle_type(p):
    seen, lengths = set(), []
    for i in range(len(p)):
        if i not in seen:
            j, length = i, 0
            while j not in seen:
                seen.add(j); length += 1; j = p[j]
            lengths.append(length)
    return tuple(sorted(lengths, reverse=True))
def group_generated(gens):
    identity = tuple(range(len(gens[0])))
    found, stack = {identity}, [identity]
    while stack:
        x = stack.pop()
        for g in gens:
            y = compose(g, x)
            if y not in found: found.add(y); stack.append(y)
    return found
def simultaneous_canonical(p, q):
    """Normalize the unique face cycle, retaining all possible initial labels."""
    face = inverse(compose(p, q))
    n = len(p)
    assert cycle_type(face) == (n,)
    values = []
    for initial in range(n):
        order, j = [], initial
        for _ in range(n): order.append(j); j = face[j]
        relabel = inverse(tuple(order))
        values.append((compose(relabel, compose(p, tuple(order))),
                       compose(relabel, compose(q, tuple(order)))))
    return min(values)
def tree_pairs(n, black, white):
    face = tuple((i+1)%n for i in range(n))
    invface = inverse(face)
    pairs = []
    for p in permutations(range(n)):
        if cycle_type(p) != black: continue
        q = compose(inverse(p), invface)
        if cycle_type(q) == white:
            assert compose(compose(p, q), face) == tuple(range(n))
            pairs.append((p, q))
    return pairs


degree7 = tree_pairs(7, (3,2,2), (2,2,1,1,1))
classes7 = sorted({simultaneous_canonical(p,q) for p,q in degree7})
assert len(degree7) == 14 and len(classes7) == 2
units42 = [j for j in range(42) if gcd(j,42)==1]
for p,q in degree7:
    for j in units42:
        assert simultaneous_canonical(power(p,j),power(q,j)) == simultaneous_canonical(p,q)

degree6 = tree_pairs(6, (3,2,1), (2,2,1,1))
classes6 = sorted({simultaneous_canonical(p,q) for p,q in degree6})
assert len(degree6)==18 and len(classes6)==3
mirror6 = [classes6.index(simultaneous_canonical(inverse(p), inverse(q))) for p,q in classes6]
assert sum(i==j for i,j in enumerate(mirror6)) == 1
assert sorted(len(group_generated((p,q))) for p,q in classes6) == [720,720,720]


def f2_maps(ell):
    n, size = ell-1, 1 << (ell-1)
    inertia = [size-1] + [1 << (i-1) for i in range(1,ell)]
    def linear(v, images):
        ans = 0
        for j in range(n):
            if v & (1<<j): ans ^= images[j]
        return ans
    shifts = [[linear(v,[inertia[(i-a)%ell] for i in range(1,ell)])
               for v in range(size)] for a in range(ell)]
    multipliers = {k:[linear(v,[inertia[(k*i)%ell] for i in range(1,ell)])
                     for v in range(size)] for k in range(1,ell)}
    return inertia, shifts, multipliers


def planes(size):
    return {tuple(sorted((0,a,b,a^b))) for a,b in combinations(range(1,size),2)}


def check_prime(ell):
    size = 1 << (ell-1)
    inertia,S,M = f2_maps(ell)
    pp = planes(size)
    image = lambda H,L: tuple(sorted(L[v] for v in H))
    cyclic = lambda H: min(image(H,S[a]) for a in range(ell))
    reps = sorted({cyclic(H) for H in pp})
    shift_orbits = {H:{image(H,S[a]) for a in range(ell)} for H in reps}
    assert all(len(orbit)==ell for orbit in shift_orbits.values())
    stabilizers, geometry = Counter(), Counter()
    arithmetic_orbits = set()
    for H in reps:
        A = [k for k in M if image(H,M[k]) in shift_orbits[H]]
        stabilizers[len(A)] += 1
        arithmetic_orbits.add(tuple(sorted({cyclic(image(H,M[k])) for k in M})))
        r = sum(e in H for e in inertia)
        q = size//len(H)
        g = 1 + q*(ell-r-4)//4
        assert q*(ell-r-4)%4 == 0
        geometry[(r,g)] += 1

    cocycles = coset_laws = nonzero_transports = 0
    passport_counts = Counter()
    for H in sorted(pp):
        HH=set(H)
        core=set(H)
        for a in range(ell): core.intersection_update(image(H,S[a]))
        assert core=={0}
        b={}
        for k in M:
            candidates=[a for a in range(ell) if image(image(H,M[k]),S[a])==H]
            assert len(candidates)<=1
            if candidates: b[k]=candidates[0]
        assert b[1]==0
        for k,h in ((k,h) for k in b for h in b):
            assert (k*h)%ell in b
            assert b[(k*h)%ell] == (b[k]+k*b[h])%ell
            cocycles+=1
        nonzero_transports += sum(a!=0 for a in b.values())
        def canon(v,a):
            return (min(v^S[a][h] for h in H),a)
        cosets=sorted({canon(v,a) for v in range(size) for a in range(ell)})
        index={g:i for i,g in enumerate(cosets)}
        assert len(cosets)==ell*size//4
        def P(k,g):
            v,a=g
            return canon(M[k][v],(k*a-b[k])%ell)
        def Q(k,g):
            v,a=g
            return canon(S[b[k]][M[k][v]],(k*a)%ell)
        for k in b:
            assert len({P(k,g) for g in cosets})==len(cosets)
            assert len({Q(k,g) for g in cosets})==len(cosets)
            assert Q(k,(0,0))==(0,0)
            assert P(k,(0,0))==canon(0,(-b[k])%ell)
            for h in b:
                kh=(k*h)%ell
                for g in cosets:
                    assert P(k,P(h,g))==P(kh,g)
                    assert Q(k,Q(h,g))==Q(kh,g)
                    coset_laws+=2
        # Actual branch permutations, built from left multiplication on G/H.
        x=tuple(index[canon(S[1][v],(a+1)%ell)] for v,a in cosets)
        y=tuple(index[canon(inertia[0]^v,a)] for v,a in cosets)
        z=inverse(compose(x,y))
        r=sum(e in H for e in inertia);q=size//4
        assert cycle_type(x)==(ell,)*q and cycle_type(z)==(ell,)*q
        assert cycle_type(y)==tuple(sorted([2]*(q*(ell-r)//2)+[1]*(q*r),reverse=True))
        genus=(2+len(cosets)-sum(len(cycle_type(t)) for t in (x,y,z)))//2
        assert genus==1+q*(ell-r-4)//4
        passport_counts[(r,genus)]+=1
    return {
        'planes':len(pp),'cyclic_classes':len(reps),
        'stabilizer_order_distribution':dict(sorted(stabilizers.items())),
        'arithmetic_orbits':len(arithmetic_orbits),
        'arithmetic_orbit_size_distribution':dict(sorted(Counter(map(len,arithmetic_orbits)).items())),
        'cyclic_class_geometry':{str(k):v for k,v in sorted(geometry.items())},
        'cocycle_relations':cocycles,'coset_group_law_checks':coset_laws,
        'nonzero_transporters':nonzero_transports,
        'actual_passport_checks':len(pp)
    }


ell5=check_prime(5)
ell7=check_prime(7)
assert ell5['planes']==35 and ell5['cyclic_classes']==7
assert ell5['stabilizer_order_distribution']=={2:6,4:1}
assert ell5['arithmetic_orbit_size_distribution']=={1:1,2:3}
assert ell7['planes']==651 and ell7['cyclic_classes']==93
assert ell7['stabilizer_order_distribution']=={1:54,2:33,3:4,6:2}
assert ell7['arithmetic_orbit_size_distribution']=={1:2,2:2,3:11,6:9}
assert ell7['cyclic_class_geometry']=={'(0, 13)':65,'(1, 9)':25,'(2, 5)':3}

inertia,S,M=f2_maps(5)
span=lambda a,b:tuple(sorted((0,a,b,a^b)))
e=lambda i:inertia[i%5]
H={1:span(e(1),e(4)),2:span(e(2),e(3)),
   3:span(e(1)^e(2),e(3)^e(4)),4:span(e(1)^e(3),e(2)^e(4)),
   5:span(e(2)^e(3),e(1)^e(4)),6:span(e(2)^e(3),e(1)^e(2)^e(4)),
   7:span(e(1)^e(2)^e(3),e(1)^e(4))}
image=lambda A,L:tuple(sorted(L[v] for v in A))
assert [next(j for j in H if H[j]==image(H[i],M[2])) for i in H]==[2,1,4,3,5,7,6]
assert all(image(H[i],M[4])==H[i] for i in H)
shifted=image(H[1],S[1])
assert shifted==span(e(0),e(3))
assert image(image(shifted,M[4]),S[2])==shifted

z,Z=sp.symbols('z Z');phi=Z**4+Z**3+Z**2+Z+1
a=Z+Z**4;delta=Z-Z**4;d=z-1
A=(z*z-a*z+1)/d**2;B=(z*z+(1+a)*z+1)/d**2
u={i:(z-Z**i)/d for i in range(1,5)}
mn={1:((2,),(3,)),2:((1,),(4,)),3:((1,2),(3,4)),
    4:((1,3),(2,4)),6:((1,2,3),(2,3,4)),7:((1,2,4),(1,3,4))}
target={1:((2*z+1+a)/d,-a/d),2:((2*z-a)/d,-1/d),
        3:((2*z*z+z-1-a)/d**2,-((1+a)*z+a)/d**2),
        4:((2*z*z+z+a)/d**2,((a-1)*z-1)/d**2),
        6:(B*(2*z-a)/d,-B/d),7:(A*(2*z+1+a)/d,-a*A/d)}
def zero_mod_phi(expr):
    num,den=sp.fraction(sp.cancel(expr))
    numrem=sp.Poly(num,Z,domain=sp.QQ.frac_field(z)).rem(sp.Poly(phi,Z,domain=sp.QQ.frac_field(z)))
    denrem=sp.Poly(den,Z,domain=sp.QQ.frac_field(z)).rem(sp.Poly(phi,Z,domain=sp.QQ.frac_field(z)))
    assert denrem.as_expr()!=0
    return numrem.as_expr()==0
def character(indices): return sum(1<<(i-1) for i in indices)
for i,(ii,jj) in mn.items():
    mm=sp.prod(u[j] for j in ii);nn=sp.prod(u[j] for j in jj)
    ss,tt=target[i]
    assert zero_mod_phi(mm+nn-ss)
    assert zero_mod_phi(mm-nn-delta*tt)
    perpendicular={v for v in range(16) if all((v & h).bit_count()%2==0 for h in H[i])}
    assert perpendicular==set(span(character(ii),character(jj)))
assert zero_mod_phi(delta**2+a+3)
assert zero_mod_phi((1+2*a)**2-5)
assert zero_mod_phi(B-A-(1+2*a)*z/d**2)
assert zero_mod_phi(2*(A+B)-4-10*z/d**2)
assert {v for v in range(16) if all((v & h).bit_count()%2==0 for h in H[5])}==set(span(character((2,3)),character((1,4))))

x,c=sp.symbols('x c')
p7=49*c*c-476*c+400; f7=x**3*(x*x-2*x+c)**2;q7=7*x*x-10*x+3*c
p6=25*c**3-12*c*c-24*c-16;f6=x**3*(x-1)**2*(x-c);q6=6*x*x-(5*c+4)*x+3*c
assert sp.expand(sp.diff(f7,x)-x*x*(x*x-2*x+c)*q7)==0
assert sp.expand(sp.diff(f6,x)-x*x*(x-1)*q6)==0
r7=sp.rem(f7,q7,x);r6=sp.rem(f6,q6,x)
assert sp.expand(r7.coeff(x,1)+16*(21*c-25)*p7/7**6)==0
assert sp.expand(r7.coeff(x,0)+192*c*(7*c-10)*(28*c-25)/7**6)==0
assert sp.expand(r6.coeff(x,1)+(25*c*c-32*c+16)*p6/6**5)==0
assert sp.expand(sp.rem(r6.coeff(x,0),p6,c)+(c*c+52*c-32)/1500)==0
assert sp.discriminant(p6,c)==-5038848
assert all(int(p6.subs(c,k))%7 for k in range(7))
for p,f,q in [(p7,f7,q7),(p6,f6,q6)]:
    assert sp.resultant(p,sp.discriminant(q,x),c)!=0
    remainder=sp.rem(f,q,x)
    assert sp.resultant(p,remainder.coeff(x,0),c)!=0
    assert sp.resultant(p,c*(c-1),c)!=0

result={'status':'PASS','degree7':{'labelled_fixed_face_triples':14,'classes':classes7,'units_mod42':units42,'powering_checks':14*12},
        'degree6':{'labelled_fixed_face_triples':18,'classes':classes6,'mirror_permutation':mirror6,'monodromy_orders':[720]*3,'cubic_discriminant':-5038848,'irreducible_mod7':True},
        'ell5':ell5,'ell7':ell7,'fixed_field_model_identities':16,'annihilator_bases':7,
        'shifted_example':{'H':'span(e0,e3)','b(4)':2,'P4(base)':'rho^3 H','Q4(base)':'H'},
        'primary_source_remainder_correction':'B coefficient -192/7^6; printed -196/7^6 recorded separately, not a new chapter theorem.'}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
