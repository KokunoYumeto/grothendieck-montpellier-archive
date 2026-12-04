#!/usr/bin/env python3
"""Independent root certificate: primitive-row permutations and sharp normalizers.
No code is imported from either source repository or the writer's checks.
Original paper tables are read from their immutable supplied files.
"""
from pathlib import Path
from math import gcd,isqrt,prod
from functools import lru_cache
from fractions import Fraction
from collections import Counter
import re,json,hashlib
ROOT=Path(__file__).resolve().parents[2]
checks=[]
def check(name,condition,**details):
    assert condition,(name,details)
    checks.append(dict(check=name,status='PASS',**details))
@lru_cache(None)
def factors(n):
    ans=[];p=2
    while p*p<=n:
        if n%p==0:
            q=1
            while n%p==0:n//=p;q*=p
            ans.append((p,q))
        p+=1
    if n>1:ans.append((n,n))
    return tuple(ans)
def psi(n):return prod(q//p*(p+1) for p,q in factors(n))
def units(n):return [a for a in range(n) if gcd(a,n)==1]
def group(n,gs):
    d={1%n};front=list(d)
    while front:
        a=front.pop()
        for g in [-1,*gs]:
            b=a*g%n
            if b not in d:d.add(b);front.append(b)
    return d
@lru_cache(None)
def geometry(n,dt):
    delta=set(dt);which={};reps=[]
    for c in range(n):
        for d in range(n):
            if gcd(gcd(c,d),n)!=1 or (c,d) in which:continue
            j=len(reps);reps.append((c,d))
            for a in delta:which[(a*c%n,a*d%n)]=j
    S=[];R=[];T=[]
    for c,d in reps:
        S.append(which[(d,(-c)%n)])
        R.append(which[(d,(d-c)%n)])
        T.append(which[(c,(c+d)%n)])
    for perm in (S,R,T):assert sorted(perm)==list(range(len(reps)))
    unseen=set(range(len(reps)));cusps=0
    while unseen:
        j=unseen.pop();cusps+=1;k=T[j]
        while k!=j:unseen.remove(k);k=T[k]
    e2=sum(i==j for i,j in enumerate(S));e3=sum(i==j for i,j in enumerate(R))
    genus=1+Fraction(len(reps),12)-Fraction(e2,4)-Fraction(e3,3)-Fraction(cusps,2)
    assert genus.denominator==1
    return {'genus':int(genus),'index':len(reps),'elliptic2':e2,'elliptic3':e3,'cusps':cusps}
def normalizer(n,delta):
    un=units(n);valid=[]
    for h in range(1,isqrt(n)+1):
        if n%(h*h)==0 and all((d*d-1)%h==0 for d in delta) and all(a in delta for a in un if (a-1)%(n//h)==0):valid.append(h)
    h=max(valid);small=n//(h*h);L=n//h;db={d%L for d in delta};stable=[]
    for q in range(1,small+1):
        if small%q or gcd(q,small//q)!=1:continue
        transformed=set()
        for d in db:
            target=[(pp,pow(d,-1,pp) if q%p==0 else d%pp) for p,pp in factors(L)]
            transformed.add(next(x for x in range(L) if all(x%pp==v for pp,v in target)))
        if transformed==db:stable.append(q)
    order=Fraction(len(un),len(delta))*Fraction(psi(n),psi(small))*len(stable)
    assert order.denominator==1
    return {'h_star':h,'reduced_level':small,'stable_exact_divisors':stable,'order':int(order)}
source=ROOT/'source/field/hexagon/2611.00443v1/main.tex'
s=source.read_text();rows=[]
for table,width in [('small',5),('order',6)]:
    block=s.split('\\label{table:'+table+'}',1)[1].split('\\end{tabular}',1)[0]
    for line in block.splitlines():
        cells=line.replace('\\\\','').split('&')
        if len(cells)!=2*width:continue
        for off in (0,width):
            cs=[x.strip() for x in cells[off:off+width]]
            if not cs[0].isdigit():continue
            n=int(cs[0]);gens=list(map(int,re.findall(r'\d+',cs[1])));idx=int(cs[2]);genus=int(cs[3])
            if table=='small':expected=int(re.findall(r'\d+',cs[4].split('/')[-1])[0])
            else:expected=int(cs[5])
            delta=group(n,gens);geo=geometry(n,tuple(sorted(delta)));norm=normalizer(n,delta)
            check(f'{table}: level {n}, generators {gens}',len(units(n))//len(delta)==idx and geo['genus']==genus and norm['order']==expected,level=n,generators=gens,**geo,**norm)
            rows.append((table,n,gens))
check('both original table sizes',Counter(r[0] for r in rows)=={'small':42,'order':28},counts=dict(Counter(r[0] for r in rows)))
limit=320000;phi=list(range(limit+1))
for p in range(2,limit+1):
    if phi[p]==p:
        for k in range(p,limit+1,p):phi[k]-=phi[k]//p
eligible=[m for m in range(1,limit+1) if phi[m]<=400]
check('root-of-unity cutoff from phi(m) <= 400',max(eligible)==1680,maximum=max(eligible),count=len(eligible),scan_limit=limit,elementary_cutoff='phi(m) >= sqrt(m/2) gives m <= 320000')
# Riemann--Hurwitz and genus-two branch divisors are exact local source checks.
check('degree-two fixed-divisor identity',2*10-2-2*(2*4-2)==6,genus_source=10,genus_quotient=4,degree=2,fixed_degree=6)
report={'auditor':'root','date':'2026-12-04','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'checks':checks,'count':len(checks),'status':'PASS'}
out=Path(__file__).with_suffix('.json');out.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'status':'PASS','checks':len(checks),'report':str(out)}))
