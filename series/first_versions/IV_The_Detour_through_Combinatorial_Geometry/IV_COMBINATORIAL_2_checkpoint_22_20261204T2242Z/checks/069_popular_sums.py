#!/usr/bin/env python3
"""Exact finite checks for unit069. No source or writer checker is imported."""
from __future__ import annotations
from itertools import product, permutations
from pathlib import Path
from fractions import Fraction
import hashlib
import json
import math
import time
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / 'book'
START = time.monotonic()
RECORDS = []


def record(name, **details):
    RECORDS.append(dict(name=name, status='PASS', **details))


class Group:
    def __init__(self, moduli):
        self.moduli = tuple(moduli)
        self.elements = list(product(*(range(m) for m in moduli)))
        index = {x: i for i, x in enumerate(self.elements)}
        self.n = len(self.elements)
        self.full = (1 << self.n) - 1
        self.add = [[index[tuple((x+y) % m for x, y, m in zip(a, b, moduli))]
                     for b in self.elements] for a in self.elements]
        self.neg = [index[tuple(-x % m for x, m in zip(a, moduli))]
                    for a in self.elements]
        self.members = [tuple(i for i in range(self.n) if mask >> i & 1)
                        for mask in range(1 << self.n)]
        self.sizes = [mask.bit_count() for mask in range(1 << self.n)]
        self.shift = [[sum(1 << self.add[z][x] for x in xs)
                       for z in range(self.n)] for xs in self.members]
        self.negative = [sum(1 << self.neg[x] for x in xs) for xs in self.members]
        self.stabilizers = [tuple(z for z in range(self.n) if row[z] == mask)
                            for mask, row in enumerate(self.shift)]

    def convolution(self, A, B):
        return tuple((A & translated).bit_count()
                     for translated in self.shift[self.negative[B]])

    def support(self, r, t=1):
        return sum(1 << x for x, v in enumerate(r) if v >= t)

    def closure(self, A, H):
        result = 0
        for h in H:
            result |= self.shift[A][h]
        return result

    def core_candidates(self, A, H, budget):
        remaining, blocks = A, []
        while remaining:
            x = (remaining & -remaining).bit_length() - 1
            coset = sum(1 << self.add[x][h] for h in H)
            block = A & coset
            blocks.append(block)
            remaining &= ~coset
        candidates = [(0, 0)]
        for block in blocks:
            candidates = [(u | block, ell) for u, ell in candidates] + [
                (u, ell + block.bit_count()) for u, ell in candidates
                if ell + block.bit_count() <= budget]
        return [(u, ell) for u, ell in candidates if u]


groups = [(n,) for n in range(2, 10)] + [(2, 2), (2, 2, 2), (4, 2), (3, 3)]
totals = dict(pairs=0, caps=0, critical_pairs=0, core_cases=0,
              nontrivial_deletion_cores=0, ferrers=0, add_one_tests=0)
for moduli in groups:
    G = Group(moduli)
    local = dict(pairs=0, caps=0, critical_pairs=0, core_cases=0,
                 nontrivial_deletion_cores=0, ferrers=0, add_one_tests=0)
    for A in range(1, G.full+1):
        a = G.sizes[A]
        for B in range(1, G.full+1):
            b = G.sizes[B]
            r = G.convolution(A, B)
            assert sum(r) == a*b
            difference = tuple((A & z).bit_count() for z in G.shift[B])
            assert sum(v*v for v in r) == sum(v*v for v in difference)
            S = G.support(r)
            H = G.stabilizers[S]
            h = len(H)
            AH, BH = G.closure(A, H), G.closure(B, H)
            rho = AH.bit_count() + BH.bit_count() - a-b
            assert S.bit_count() >= a+b-h+rho
            if S.bit_count() < a+b:
                assert S.bit_count() == a+b-h+rho
                assert min(v for v in r if v) >= h-rho
                local['critical_pairs'] += 1
            for t in range(1, min(a,b)+1):
                cap = sum(min(v,t) for v in r)
                assert cap == sum(sum(v >= j for v in r) for j in range(1,t+1))
                local['caps'] += 1
                if a >= b:
                    x = sum(v >= t+1 for v in r)
                    y = x*b - sum(v for v in r if v >= t+1)
                    E = sum(v for v in r if v <= t)
                    assert y >= 0
                    assert cap == a*b-x*(b-t)+y == t*x+E
                    local['ferrers'] += 1
                if t < 2 or cap >= t*(a+b)-(4*t*t-2*t)//3:
                    continue
                C = G.support(r,t)
                HC = G.stabilizers[C]
                hc = len(HC)
                assert C and hc >= t+1
                found = None
                for U, ellA in G.core_candidates(A, HC, t-1):
                    for V, ellB in G.core_candidates(B, HC, t-1-ellA):
                        ell = ellA+ellB
                        rc = G.convolution(U,V)
                        if G.support(rc) == C == G.support(rc,t):
                            found = (U,V,ell,rc)
                            break
                    if found:
                        break
                assert found, (moduli,A,B,t,cap)
                U,V,ell,rc = found
                u,v = U.bit_count(),V.bit_count()
                rhoC = G.closure(U,HC).bit_count()+G.closure(V,HC).bit_count()-u-v
                d = hc-rhoC
                assert d >= t+1 and min(u,v) >= t+1
                assert C.bit_count() == u+v-d < u+v-t
                assert G.closure(U,HC)&A == U
                assert G.closure(V,HC)&B == V
                assert cap >= t*(a+b)-t*t-(t-ell)*(d-t)
                assert cap >= t*(a+b)-t*hc
                assert all(value <= ell for x,value in enumerate(r) if not(C>>x&1))
                if ell==t-1:
                    for g in range(G.n):
                        if not ((A|G.closure(U,HC))>>g&1):
                            enlarged=G.convolution(A|(1<<g),B)
                            assert sum(min(v,t)for v in enlarged)>=t*(a+b+1-t)
                            local['add_one_tests']+=1
                        if not ((B|G.closure(V,HC))>>g&1):
                            enlarged=G.convolution(A,B|(1<<g))
                            assert sum(min(v,t)for v in enlarged)>=t*(a+b+1-t)
                            local['add_one_tests']+=1
                local['core_cases'] += 1
                local['nontrivial_deletion_cores'] += bool(ell)
            local['pairs'] += 1
    for key in totals:
        totals[key] += local[key]
    record('all indicator pairs, capped/Ferrers/energy/Kneser identities and structural cores',
           group=list(moduli), **local)

dyson = 0
for moduli in [(2,), (3,), (4,), (5,), (6,), (2,2)]:
    G=Group(moduli)
    for A in range(G.full+1):
        for B in range(G.full+1):
            for z in range(G.n):
                D=G.shift[B][z]
                r=G.convolution(A,D)
                core=G.convolution(A|D,A&D)
                extra=G.convolution(A&~D,D&~A)
                assert r == tuple(x+y for x,y in zip(core,extra))
                assert (A|D).bit_count()+(A&D).bit_count()==A.bit_count()+B.bit_count()
                for t in range(1,min(A.bit_count(),B.bit_count())+1):
                    assert sum(min(x,t)for x in core)<=sum(min(x,t)for x in r)
                dyson+=1
record('all translated Dyson identities and capped monotonicity', models=dyson)

t,u,ell,d,n,z,b=sp.symbols('t u ell d n z b',real=True)
poly=-5*b**4+26*b**3-50*b**2+40*b-15
assert sp.expand(poly.subs(b,z+3))==-5*z**4-34*z**3-86*z**2-98*z-48
assert sp.expand((-b**3+6*b**2-10*b+3).subs(b,z+3))==-z**3-3*z**2-z
assert sp.simplify((t-1)**2/(3*(t-2))-(t-2)+2*t/3-sp.Rational(5,3)-(t-1)/(3*(t-2)))==0
assert sp.expand(t*(n-ell-d)+t*(d-t+1)+ell*(t-1)-(t*n-t*t+t-ell))==0
assert sp.expand(t*(n-ell-d)+t*(d-2*t+2)+ell*(2*t-2)-(t*n-2*t*t+2*t+ell*(t-2)))==0
assert sp.expand(t*n-t*(u+d)+u*d-(t*n-t*t+(t-u)*(t-d)))==0
assert sp.simplify((-t-(u+1)/t+2)-(-sp.Rational(4,3)*t-u/t+sp.Rational(5,3))-(t*t+t-3)/(3*t))==0
branches=0
for T in range(3,201):
    for U in range(1,T-1):
        f=Fraction((T-1)**2,3*U)-U+Fraction(2*T-5,3)
        assert f>0
        branches+=1
    for L in range(T):
        if 3*L<=2*T:
            assert -Fraction(4*(T-1)**2,3)+Fraction(2*(T-1),3)-L-(2*T-2)>=-Fraction(4*T*T,3)+Fraction(2*T,3)
        else:
            assert -2*T*T+2*T+L*(T-2)>=-Fraction(4*T*T,3)+Fraction(2*T,3)
        branches+=1
record('symbolic proof identities, base quartic and all threshold branches through t=200',
       symbolic_identities=7, numerical_branches=branches)

G=Group((12,));H=sum(1<<x for x in [0,3,6,9]);A=H|(1<<1);B=H
r=G.convolution(A,B)
assert r==(4,1,0,4,1,0,4,1,0,4,1,0)
assert sum(min(v,3)for v in r)==16<3*9-10
assert not sum(min(v,3)for v in r)<3*9-11
assert sum(min(v,2)for v in r)==12
record('C12 saturated-core example and strict new-versus-2013 threshold',
       representation=list(r),t3_capped=16,t2_capped=12,ell=1,h=4,rho=0)

G=Group((13,));A=sum(1<<i for i in range(5));B=sum(1<<i for i in range(4))
r=G.convolution(A,B)
assert sorted((x for x in r if x),reverse=True)==[4,4,3,3,2,2,1,1]
assert sum(min(x,2)for x in r)==14
record('actual Ferrers example',profile=[4,4,3,3,2,2,1,1],t=2,x=4,y=2,E=6,cap=14)

barriers=[]
for q in range(1,9):
    N=9*q;H=set(range(0,N,3));A=H|{(h+1)%N for h in H}
    r=[sum((g-a)%N in A for a in A)for g in range(N)]
    assert sorted(set(r))==[3*q,6*q]
    assert sum(min(v,4*q)for v in r)==30*q*q
    assert sum(v>=4*q for v in r)==3*q
    barriers.append(dict(q=q,group=N,h=3*q,t=4*q,cap=30*q*q))
core_exclusions=0
for N,AA,T in [(5,{0,1},2),(6,{0,1,3,4},3),(9,{0,1,3,4,6,7},4)]:
    G=Group((N,));A=sum(1<<a for a in AA);r=G.convolution(A,A)
    C=G.support(r,T)
    assert sum(min(v,T)for v in r)==2*T*len(AA)-(4*T*T-2*T)//3
    subsets=[s for s in range(G.full+1)if s&A==s and s.bit_count()>=T]
    for U in subsets:
        for V in subsets:
            rc=G.convolution(U,V)
            assert not(G.support(rc)==C==G.support(rc,T))
            core_exclusions+=1
record('classical nine-eighths barrier and sharp t=2,3,4 equality models',
       scaled_models=barriers,exhaustive_core_exclusions=core_exclusions)

restricted=parameter_tests=0
for moduli in [(2,), (3,), (4,), (5,), (2,2)]:
    G=Group(moduli);N=G.n
    for A in range(1,G.full+1):
        av=G.members[A]
        for B in range(1,G.full+1):
            bv=G.members[B]
            if len(av)+len(bv)<N+1:continue
            M=min(len(av),len(bv))
            for tau_values in permutations(range(N),len(av)):
                tau=dict(zip(av,tau_values))
                R={G.add[a][bb]for a in av for bb in bv if bb!=tau[a]}
                f=sum(tau[a]in bv for a in av)
                assert f<=M
                if M==1:assert len(R)==N-1
                for T in range(2,M+1):
                    assert 3*T*len(R)>=3*T*N-4*T*T-3*M+5*T
                    parameter_tests+=1
                assert (3*(N-len(R))+1)**2<=48*M
                restricted+=1
record('all dense restricted sumsets and injective forbidden matchings through order five',
       injection_models=restricted,integer_parameter_tests=parameter_tests)

G=Group((11,));A=sum(1<<i for i in range(6));r=G.convolution(A,A)
R={G.add[a][b]for a in range(6)for b in range(6)if a!=b}
assert R==set(range(1,10))
assert r==(1,2,3,4,5,6,5,4,3,2,1)
assert sum(min(v,2)for v in r)==20
assert sum(min(v,3)for v in r)==27
record('C11 restricted interval example',representation=list(r),restricted=list(sorted(R)),cap2=20,cap3=27,integer_lower_bound=7)

for S in range(1,51):
    for H in range(1,81):
        for U in range(1,H+1):
            T=S*H+U
            assert Fraction(U*(H-U),1)<=Fraction(T*T,4*S*(S+1))<=Fraction(T*T,8)
record('stated conjecture implies the nine-eighths numerical barrier; no conjecture proof claimed',
       exact_parameter_models=50*sum(range(1,81)))

main=BOOK/'chapters/069_popular_sums.tex'
result=dict(unit='069',date='2026-12-04',status='PASS',
            main_sha256=hashlib.sha256(main.read_bytes()).hexdigest()if main.exists()else None,
            script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            elapsed_seconds=round(time.monotonic()-START,3),records=RECORDS,totals=totals,
            records_count=len(RECORDS),scope='Exact finite support for complete general proofs; no formal proof-assistant verification.')
(BOOK/'checks/069_popular_sums.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items()if k!='records'},indent=2))
