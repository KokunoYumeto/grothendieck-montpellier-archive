#!/usr/bin/env python3
"""Propose small cup primitives; certify every returned identity over Z.

For integral balanced forms L,K, seek matrices T_n with T_1=0 and
T_np - B_n^t T_p - T_n A_p = (L alpha_n)(beta_p^t K).
Then P(m,n,p)=beta_m^t T_n alpha_p has delta P = F_L cup F_K.
Only the proposal uses a finite field. Every final matrix equation is
checked over the integers after clearing all denominators.
"""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, lcm
from pathlib import Path
import argparse
import json

PRIME = 2147483647


def aug(f):
    return [[int(f[j+1] == i+1)-int(f[0] == i+1) for j in range(len(f)-1)]
            for i in range(len(f)-1)]


def reconstruct(x):
    if not x:
        return Fraction(0)
    bound = isqrt(PRIME//2)
    r0, r1, t0, t1 = PRIME, x, 0, 1
    while abs(r1) > bound:
        q = r0//r1
        r0, r1, t0, t1 = r1, r0-q*r1, t1, t0-q*t1
    if not t1 or abs(t1) > bound or gcd(r1, t1) != 1:
        raise ValueError('rational reconstruction needs a larger proposal field')
    answer = Fraction(r1, t1)
    assert (answer.numerator-x*answer.denominator) % PRIME == 0
    return answer


def certify_hull(record):
    raw = [(tuple(a), tuple(b)) for a,b in record['actors']]
    r, c = len(raw[0][0])-1, len(raw[0][1])-1
    identity = (tuple(range(r+1)), tuple(range(c+1)))
    actors = [identity]+[a for a in raw if a != identity]
    lookup = {a:i for i,a in enumerate(actors)}
    assert len(lookup) == len(raw)
    table = [[lookup[(tuple(s[x] for x in a),tuple(b[x] for x in t))]
              for a,b in actors] for s,t in actors]
    row, col = [aug(s) for s,t in actors], [aug(t) for s,t in actors]
    forms = []
    for f in record['balanced_forms']:
        if isinstance(f[0], list):
            f = [x for q in f for x in q]
        assert len(f) == r*c
        forms.append([f[j*r:(j+1)*r] for j in range(c)])
    for n in range(len(actors)):
        for L in forms:
            assert all(sum(col[n][h][j]*L[h][i] for h in range(c)) ==
                       sum(L[j][h]*row[n][h][i] for h in range(r))
                       for j in range(c) for i in range(r))
    pairs = [(i,j) for i in range(len(forms)) for j in range(i,len(forms))]
    width = r*c
    def variable(n,j,i):
        return (n-1)*width+j*r+i
    def equations():
        for n,p in product(range(1,len(actors)),repeat=2):
            product_index = table[n][p]
            an, bp = actors[n][0][0], actors[p][1][0]
            for j,i in product(range(c),range(r)):
                terms = {}
                def add(v,x):
                    terms[v] = terms.get(v,0)+x
                    if not terms[v]:
                        del terms[v]
                if product_index:
                    add(variable(product_index,j,i),1)
                for h in range(c):
                    add(variable(p,h,i),-col[n][h][j])
                for h in range(r):
                    add(variable(n,j,h),-row[p][h][i])
                rhs = [forms[a][j][an-1]*forms[b][bp-1][i] if an and bp else 0
                       for a,b in pairs]
                yield terms,rhs
    pivots = {}
    failed = [False]*len(pairs)
    equation_count = 0
    for row0,rhs0 in equations():
        equation_count += 1
        v = {j:x % PRIME for j,x in row0.items() if x % PRIME}
        rhs = [x % PRIME for x in rhs0]
        while v:
            k = min(v)
            if k not in pivots:
                inv = pow(v[k],-1,PRIME)
                pivots[k] = ({j:x*inv % PRIME for j,x in v.items()},
                             [x*inv % PRIME for x in rhs])
                break
            old,old_rhs = pivots[k]
            z = v[k]
            for j,x in old.items():
                value = (v.get(j,0)-z*x) % PRIME
                if value:
                    v[j] = value
                else:
                    v.pop(j,None)
            rhs = [(x-z*y) % PRIME for x,y in zip(rhs,old_rhs)]
        if not v:
            failed = [a or bool(b) for a,b in zip(failed,rhs)]
    result = dict(orbit=record.get('orbit'), order=len(actors), shape=[r+1,c+1],
                  actors=[[list(s),list(t)] for s,t in actors],
                  balanced_forms=record['balanced_forms'],
                  proposal_prime=PRIME, equations=equation_count,
                  unknowns=(len(actors)-1)*width,
                  proposal_rank=len(pivots), primitives=[], failed_pairs=[])
    for target,pair in enumerate(pairs):
        if failed[target]:
            result['failed_pairs'].append(pair)
            continue
        sol = [0]*((len(actors)-1)*width)
        for k in sorted(pivots,reverse=True):
            v,rhs = pivots[k]
            sol[k] = (rhs[target]-sum(x*sol[j] for j,x in v.items() if j != k)) % PRIME
        rational = [reconstruct(x) for x in sol]
        denominator = lcm(*(x.denominator for x in rational))
        nums = [int(x*denominator) for x in rational]
        for v,rhs in equations():
            assert sum(x*nums[j] for j,x in v.items()) == denominator*rhs[target]
        sparse = [[j//width+1,(j%width)//r,j%r,x] for j,x in enumerate(nums) if x]
        result['primitives'].append(dict(pair=pair,denominator=denominator,
                                         nonzero_matrix_entries=sparse,
                                         integer_matrix_equations_checked=equation_count))
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--definitions',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    a = p.parse_args()
    source = json.loads(a.definitions.read_text())
    records = source['hulls']
    result = dict(method='Matrix-valued cup primitives; exact integer verification',records=[])
    for h in records:
        ans = certify_hull(h)
        result['records'].append(ans)
        a.output.write_text(json.dumps(result,indent=2)+'\n')
        print(ans['orbit'],ans['order'],'primitive pairs',
              [x['pair'] for x in ans['primitives']],'failed proposals',ans['failed_pairs'],flush=True)


if __name__ == '__main__':
    main()
