#!/usr/bin/env python3
"""Exact degree-three primitives for the two exceptional 3-by-5 hulls.

A sparse finite-field solve proposes coefficients. Rational reconstruction
is only a proposal: all normalized degree-four identities are then checked
over Z. This implements the old proof's method after source exposure; no
old primitive or rank certificate is available or used as input.
"""
from fractions import Fraction
from itertools import product
from math import gcd,isqrt,lcm
from pathlib import Path
from time import monotonic
import json

from bar_tools import cocycles_and_characters

HERE=Path(__file__).resolve().parent
PRIME=2147483647


def reconstruct(value):
    if not value:return Fraction(0)
    bound=isqrt(PRIME//2)
    r0,r1=PRIME,value
    b0,b1=0,1
    while abs(r1)>bound:
        q=r0//r1
        r0,r1=r1,r0-q*r1
        b0,b1=b1,b0-q*b1
    assert b1 and abs(b1)<=bound and gcd(r1,b1)==1
    answer=Fraction(r1,b1)
    assert (answer.numerator-value*answer.denominator)%PRIME==0
    return answer


def equation(table,word):
    q=len(table)-1
    a,b,c,d=word
    terms=[((b,c,d),1),((a,b,c),1)]
    for i,sign in enumerate((-1,1,-1)):
        merged=table[word[i]][word[i+1]]
        if merged:
            terms.append((word[:i]+(merged,)+word[i+2:],sign))
    row={}
    for triple,coefficient in terms:
        at=((triple[0]-1)*q+triple[1]-1)*q+triple[2]-1
        row[at]=row.get(at,0)+coefficient
        if not row[at]:del row[at]
    return row


def check(h):
    start=monotonic()
    old=h['table_band_first'];identity=h['identity']
    order=[identity]+[a for a in range(len(old)) if a!=identity]
    reverse={a:i for i,a in enumerate(order)}
    table=[[reverse[old[a][b]] for b in order] for a in order]
    actors=[tuple(map(tuple,h['actors_band_first'][a])) for a in order]
    cocycles,characters=cocycles_and_characters(actors,table,h['balanced_forms'])
    assert len(cocycles)==2 and not characters
    q=len(table)-1
    pivots={}
    pairs=((0,0),(0,1),(1,1))
    for word in product(range(1,q+1),repeat=4):
        a,b,c,d=word
        row={j:v%PRIME for j,v in equation(table,word).items()}
        rhs=[cocycles[i][a][b]*cocycles[j][c][d]%PRIME for i,j in pairs]
        while row:
            at=min(row)
            if at not in pivots:
                inverse=pow(row[at],-1,PRIME)
                pivots[at]=({j:v*inverse%PRIME for j,v in row.items()},
                            [v*inverse%PRIME for v in rhs])
                break
            oldrow,oldrhs=pivots[at]
            value=row[at]
            for j,v in oldrow.items():
                reduced=(row.get(j,0)-value*v)%PRIME
                if reduced:row[j]=reduced
                else:row.pop(j,None)
            rhs=[(v-value*w)%PRIME for v,w in zip(rhs,oldrhs)]
        if not row:
            assert not any(rhs),('nonzero product',h['orbit'],word)
    solutions=[[0]*(q**3) for _ in pairs]
    for at in sorted(pivots,reverse=True):
        row,rhs=pivots[at]
        for i in range(3):
            solutions[i][at]=(rhs[i]-sum(v*solutions[i][j] for j,v in row.items() if j!=at))%PRIME
    certificates=[]
    for pair,solution in zip(pairs,solutions):
        rational=[reconstruct(x) for x in solution]
        denominator=lcm(*(x.denominator for x in rational))
        values=[int(x*denominator) for x in rational]
        for word in product(range(1,q+1),repeat=4):
            a,b,c,d=word
            left=sum(coefficient*values[j] for j,coefficient in equation(table,word).items())
            right=denominator*cocycles[pair[0]][a][b]*cocycles[pair[1]][c][d]
            assert left==right,(h['orbit'],pair,word,left,right)
        nonzero=[]
        for index,value in enumerate(values):
            if value:
                a,rest=divmod(index,q*q);b,c=divmod(rest,q)
                nonzero.append([[a+1,b+1,c+1],value])
        certificates.append({'pair':pair,'denominator':denominator,
                             'nonzero_values':nonzero,'integer_equations_checked':q**4,
                             'maximum_absolute_numerator':max(map(abs,values))})
    return {'orbit':h['orbit'],'actors_identity_first':actors,'table_identity_first':table,
            'forms':h['balanced_forms'],'cocycles':cocycles,'primitives':certificates,
            'proposer_prime':PRIME,'coefficient_system_rank_mod_prime':len(pivots),
            'all_integer_identities_hold':True,'seconds':round(monotonic()-start,3)}


def main():
    data=json.loads((HERE/'hull_checks.json').read_text())
    output={'scope':'All three degree-two products on each of the literal hulls194and210',
            'hulls':[],'complete':False}
    for number in (194,210):
        result=check(next(h for h in data['hulls'] if h['orbit']==number))
        output['hulls'].append(result)
        (HERE/'cup_primitives.json').write_text(json.dumps(output,indent=2)+'\n')
        print('hull',number,'rank',result['coefficient_system_rank_mod_prime'],
              'primitives',[(p['pair'],p['denominator'],len(p['nonzero_values']),p['maximum_absolute_numerator']) for p in result['primitives']],
              'seconds',result['seconds'],flush=True)
    output['complete']=True
    (HERE/'cup_primitives.json').write_text(json.dumps(output,indent=2)+'\n')


if __name__=='__main__':
    main()
