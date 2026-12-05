#!/usr/bin/env python3
"""Exact CI checks from tensor, exterior-algebra and de Rham definitions.

Finite identities supplement, and do not replace, the all-degree proofs.
No source result, expected matrix, or inherited mathematical program is loaded.
"""
from __future__ import annotations
import hashlib
import itertools as it
import json
from datetime import datetime, timezone
from pathlib import Path
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
d = 3
x = s.symbols('x0:3')

def vars_for(n):
    return tuple(tuple(s.Symbol(f'v{v}_{j}') for j in range(d)) for v in range(n))

def wedge(a, b):
    if set(a) & set(b):
        return 0, ()
    sign = (-1) ** sum(i > j for i in a for j in b)
    return sign, tuple(sorted(a+b))

def add_form(out, inds, coefficient):
    out[inds] = s.expand(out.get(inds, 0) + coefficient)
    if out[inds] == 0:
        del out[inds]

def plus(a, b, scale=1):
    out = dict(a)
    for inds, c in b.items():
        add_form(out, inds, scale*c)
    return out

def exterior_d(form, variables=x):
    out = {}
    for inds, c in form.items():
        for j, v in enumerate(variables):
            sg, dst = wedge((j,), inds)
            if sg:
                add_form(out, dst, sg*s.diff(c, v))
    return out

def phi(F, p, inds=(), extra=False):
    """Differentiate tensor vertices 1,...,p, then restrict to diagonal.

    extra=True leaves a last coefficient vertex, as in the actual Q complex.
    Existing form indices belong to that coefficient vertex.
    """
    vertices = vars_for(p+2 if extra else p+1)
    diagonal = {v: x[j] for vv in vertices for j, v in enumerate(vv)}
    out = {}
    for js in it.permutations(range(d), p):
        sg, dst = wedge(tuple(js), inds)
        # tuple(js) must itself be sorted with its permutation sign.
        if not sg:
            continue
        sg *= (-1) ** sum(js[i] > js[j] for i in range(p) for j in range(i+1,p))
        term = F
        for v, j in enumerate(js, 1):
            term = s.diff(term, vertices[v][j])
        add_form(out, dst, sg*term.subs(diagonal, simultaneous=True))
    return out

def delta(F, p, extra=False):
    old = vars_for(p+2 if extra else p+1)
    new = vars_for(p+3 if extra else p+2)
    out = 0
    for omitted in range(p+2):
        mapping = {}
        for v in range(p+1):
            dest = v if v < omitted else v+1
            mapping.update({old[v][j]: new[dest][j] for j in range(d)})
        if extra:
            mapping.update({old[-1][j]: new[-1][j] for j in range(d)})
        out += (-1)**omitted * F.subs(mapping, simultaneous=True)
    return s.expand(out)

counts = {'wedge_chain':0, 'total_retraction_chain':0,
          'diagonal_power_annihilation':0, 'euler_cartan':0,
          'characteristic_p_controls':0}

# Actual alternating cofaces and universal differential, in degrees 0,...,3.
for p in range(4):
    vv = vars_for(p+1)
    for seed in range(8):
        F = s.prod(v[(seed+i)%d] + v[(seed+i+1)%d]**2 + (seed%2)
                   for i,v in enumerate(vv))
        assert exterior_d(phi(F,p)) == phi(delta(F,p),p+1)
        counts['wedge_chain'] += 1

# Full total comparison, with the coefficient at the last vertex and the
# sign (-1)^p on its de Rham differential. No flatness assumption is modeled.
for p in range(3):
    vv = vars_for(p+2)
    for q in range(4-p):
        for inds in it.combinations(range(d),q):
            F = s.prod(v[i%d]+v[(i+1)%d]**2 for i,v in enumerate(vv))
            left = exterior_d(phi(F,p,inds,True))
            right = phi(delta(F,p,True),p+1,inds,True)
            for j in range(d):
                sg, outinds = wedge((j,),inds)
                if sg:
                    right=plus(right,phi(s.diff(F,vv[-1][j]),p,outinds,True),(-1)**p*sg)
            assert left == right, (p,q,inds,left,right)
            counts['total_retraction_chain'] += 1

# J^(p+1) is killed because phi differentiates at most p tensor positions.
for p in range(1,4):
    vv=vars_for(p+1)
    generators=[vv[v][j]-vv[0][j] for v in range(1,p+1) for j in range(d)]
    for seed in range(8):
        F=s.prod(generators[(seed+i)%len(generators)] for i in range(p+1))
        F *= vv[0][seed%d]**2 + 1
        assert phi(s.expand(F),p) == {}
        counts['diagonal_power_annihilation'] += 1

# A concrete adverse normalization: dividing degree 2 by 2! breaks the chain.
vv=vars_for(2)
F=vv[0][0]*vv[1][1]
correct=exterior_d(phi(F,1))
assert correct == {(0,1):1}
wrong={inds:c/2 for inds,c in phi(delta(F,1),2).items()}
assert wrong != correct

# Reversing the totalization sign is detected when both differentials act.
vv=vars_for(3)
F=vv[0][0]*vv[1][1]*vv[2][2]
correct=exterior_d(phi(F,1,(),True))
wrong=phi(delta(F,1,True),2,(),True)
for j in range(d):
    wrong=plus(wrong,phi(s.diff(F,vv[-1][j]),1,(j,),True))
assert wrong != correct

def contraction(form):
    out={}
    for inds,c in form.items():
        for k,j in enumerate(inds):
            add_form(out,inds[:k]+inds[k+1:],(-1)**k*x[j]*c)
    return out

# Euler contraction, including mixed exterior degrees. The same homogeneous
# identity extends coefficientwise to the actual formal series complex.
for powers in it.product(range(3),repeat=d):
    mon=s.prod(v**e for v,e in zip(x,powers))
    for q in range(4):
        for inds in it.combinations(range(d),q):
            form={inds:mon}
            actual=plus(exterior_d(contraction(form)),contraction(exterior_d(form)))
            weight=sum(powers)+q
            expected={} if weight==0 else {inds:weight*mon}
            assert actual == expected
            if weight:
                divided={ii:s.cancel(c/weight) for ii,c in actual.items()}
                assert divided == form
            counts['euler_cartan']+=1

# In one variable d(u^n)=n u^(n-1)du. The missing p-th derivative coefficient
# gives both characteristic-p witnesses and the nonzero integral p-torsion.
for p in [2,3,5,7,11]:
    columns=[s.Poly(s.diff(x[0]**n,x[0]),x[0],modulus=p)
             for n in range(2*p+1)]
    zero_columns=[n for n,col in enumerate(columns) if col.is_zero]
    assert zero_columns == [0,p,2*p]
    missing_rows=[r for r in range(2*p)
                  if all(col.nth(r)==0 for col in columns)]
    assert missing_rows == [p-1,2*p-1]
    # To hit u^(p-1)du, only u^p can contribute, and its coefficient is p.
    assert p != 1 and s.Rational(1,p).q == p
    assert s.diff(x[0]**p,x[0]) == p*x[0]**(p-1)
    counts['characteristic_p_controls']+=1

out={'status':'PASS','time_utc':datetime.now(timezone.utc).isoformat(),
     'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'sympy_version':s.__version__,'dimensions':d,'checks':counts,
     'negative_controls':{'factorial_in_degree_two':'rejected',
                          'reversed_totalization_sign':'rejected',
                          'characteristic_p_Poincare':'fails as predicted',
                          'integral_division_by_p':'nonintegral as predicted'},
     'scope':'Exact polynomial and exterior identities; homogeneous and all-degree proofs are separate frozen records. No finite computation certifies a completion or an arbitrary inverse-limit exchange.'}
path=ROOT/'checks/ci_from_definitions.json'
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
