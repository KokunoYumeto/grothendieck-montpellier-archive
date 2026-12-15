#!/usr/bin/env python3
"""Post-comparison SL2 candidate experiment; not an all-size proof."""
from math import comb, factorial
from fractions import Fraction
from pathlib import Path
from datetime import datetime, timezone
from functools import lru_cache
import argparse
import json
import sympy as s

x,y,z,w=s.symbols('x y z w')
V=(x,y,z,w)

def cofactor_polynomials(n):
    pre=[s.Integer(1), x+(n-1)*z]
    for k in range(1,n):
        pre.append(s.expand((x+(n-1-2*k)*z)*pre[-1]-k*(n-k)*y*w*pre[-2]))
    suf=[None]*(n+1);suf[n]=s.Integer(1);suf[n-1]=x-(n-1)*z
    for k in range(n-2,-1,-1):
        suf[k]=s.expand((x+(n-1-2*k)*z)*suf[k+1]-(k+1)*(n-1-k)*y*w*suf[k+2])
    out=[]
    for i in range(n):
        for j in range(i,n):
            basic=s.expand((-1)**(j-i)*pre[i]*suf[j+1])
            out.append(s.Poly(basic*y**(j-i)*(factorial(j)//factorial(i)),*V))
            if i<j:
                out.append(s.Poly(basic*w**(j-i)*(factorial(n-1-i)//factorial(n-1-j)),*V))
    return out

def candidate(n):
    degree=n-2
    coeff=[]
    for j in range(degree+1):
        moment=sum(comb(n-1,i)**2*(n-1-2*i)**(2*degree-2*j) for i in range(n))
        coeff.append(s.Rational(comb(2*degree,2*j)*moment,2*j+1))
    f=s.Poly(s.expand(sum(c*x**(2*degree-2*j)*(z*z+4*y*w)**j for j,c in enumerate(coeff))),*V)
    return f,coeff

@lru_cache(None)
def fall(a,b):
    return factorial(a)//factorial(a-b) if a>=b else 0

def apply_operator(p,f):
    out={}
    for alpha,c in p.terms():
        for beta,d in f.terms():
            if all(a<=b for a,b in zip(alpha,beta)):
                gamma=tuple(b-a for a,b in zip(alpha,beta))
                val=c*d
                for b,a in zip(beta,alpha):val*=fall(b,a)
                out[gamma]=out.get(gamma,0)+val
    return {a:str(c) for a,c in out.items() if c}

def run(n):
    f,coeff=candidate(n);cs=cofactor_polynomials(n)
    failures=[]
    for i,p in enumerate(cs):
        v=apply_operator(p,f)
        if v:failures.append({'index':i,'value':str(v)[:1000]})
    result={'n':n,'candidate_coefficients':[str(c/coeff[-1]) for c in coeff],
            'cofactors':len(cs),'all_annihilate':not failures,'failures':failures[:2]}
    print(json.dumps(result),flush=True);return result

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,nargs='+',default=[3,4,5,6,7,8]);ap.add_argument('--out',required=True);args=ap.parse_args()
    if Path(args.out).exists():raise SystemExit('Output exists; choose a fresh path to preserve prior receipts.')
    output={'created_at_utc':datetime.now(timezone.utc).isoformat(),'status':'Experiment; candidate only unless separately proved','results':[run(n) for n in args.n]}
    Path(args.out).write_text(json.dumps(output,indent=2)+'\n')
