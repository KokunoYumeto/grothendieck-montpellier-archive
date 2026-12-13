"""Independent statement-only S2 diagnostic; no project imports.

This is a numerical diagnostic, not a proof.  It tests the paired exterior
degree-four block for diagonal admissible prefixes.  All counterexamples
would require an exact certificate before being reported as such.
"""
from itertools import combinations
from math import comb
import json
import numpy as np

SEED = 12062026
rng = np.random.default_rng(SEED)

def wedge_pair_forms(vectors, d):
    out = {0: 1.0}
    for v in vectors:
        new = {}
        for mask, a in out.items():
            for i, b in enumerate(v):
                if not (mask >> i) & 1:
                    key = mask | (1 << i)
                    new[key] = new.get(key, 0.0) + a*b
        out = new
    return out

def line_polynomial(theta, v, d):
    # P(v+t*h), with irrelevant positive factorial omitted.
    coeff = np.zeros(d - next(iter(theta)).bit_count() + 1)
    for mask, a in theta.items():
        p = np.array([a])
        for i in range(d):
            if not (mask >> i) & 1:
                p = np.polynomial.polynomial.polymul(p, [v[i], 1.0])
        coeff += p
    return coeff

def cone_sample(theta, d):
    v = rng.normal(size=d)
    roots = np.polynomial.polynomial.polyroots(line_polynomial(theta, v, d))
    if max(abs(roots.imag)) > 1e-5:
        raise ArithmeticError('Non-real roots exceed diagnostic tolerance')
    margin = 10.0**rng.uniform(-3.0, 0.8)
    return v + roots.real.max() + margin

def paired_matrix(forms, d):
    coeff = wedge_pair_forms(forms, d)
    masks = [(1 << a) | (1 << b) for a,b in combinations(range(d),2)]
    full = (1 << d)-1
    return np.array([[0.0 if a & b else coeff.get(full ^ (a | b), 0.0)
                      for b in masks] for a in masks])

def inertia(a):
    vals = np.linalg.eigvalsh(a)
    eps = 1e-8 * max(1.0, max(abs(vals)))
    return [int(sum(vals>eps)), int(sum(vals < -eps)), int(sum(abs(vals)<=eps))]

def main():
    results=[]
    for d,s,trials in [(6,1,100),(7,2,300),(8,2,300),(8,3,300),(9,3,100),(9,4,100)]:
        n=d-s
        expected=[comb(d,2)-d+1,d-1,0]
        tested=0
        for trial in range(trials):
            prefix=[]
            theta={0:1.0}
            for a in range(s):
                v=cone_sample(theta,d)
                prefix.append(v)
                theta=wedge_pair_forms(prefix,d)
            # Test arbitrary mixed factors as well as a pure factor.
            mixed=[cone_sample(theta,d) for _ in range(n-4)]
            forms=prefix+mixed
            matrix=paired_matrix(forms,d)
            got=inertia(matrix)
            tested+=1
            if got != expected:
                results.append({'d':d,'s':s,'trial':trial,'expected':expected,
                                'observed':got,'prefix':[x.tolist() for x in prefix],
                                'mixed':[x.tolist() for x in mixed],
                                'eigenvalues':np.linalg.eigvalsh(matrix).tolist()})
                break
        else:
            results.append({'d':d,'s':s,'tested':tested,'status':'no numerical failure'})
    # Explicit FAILED CONTROL: dropping cone membership permits a singular map.
    # d=6, Theta=h, k=4, C=lambda; lambda=(-1,1,1,1,1,1).
    control=paired_matrix([np.ones(6),np.array([-1.,1,1,1,1,1])],6)
    print(json.dumps({'seed':SEED,'diagnostics':results,
                      'failed_control':{'description':'lambda outside G_h; expected singular',
                                        'inertia':inertia(control)}} ,indent=2))

if __name__=='__main__':
    main()
