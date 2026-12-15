#!/usr/bin/env python3
"""Exact controls for the shared-root determinant and resulting weight tests."""
import datetime,hashlib,json,random
from pathlib import Path
import sympy as sp
from gct_four_row_postfinal_compare import mixed_size
from gct_four_row_parity_bound import best


def matrix(values,x,wrong_sign=False,delete_first=False):
    r=len(values);s=len(values[0]);assert s>=2 and all(len(row)==s for row in values)
    n=1+r*(s-1);a=sp.zeros(n)
    for i in range(1,n):a[i,i]=x
    for i,row in enumerate(values):
        chain=[1+i*(s-1)+j for j in range(s-1)]
        a[0,chain[0]]=row[0]
        for j in range(s-2):a[chain[j],chain[j+1]]=row[j+1]
        a[chain[-1],0]=(1 if wrong_sign else (-1)**(s-1))*row[-1]
    if delete_first:a[1+s-2,0]=0
    return a


def main():
    rng=random.Random(202612100943);out={'utc_start':datetime.datetime.now(datetime.timezone.utc).isoformat(),'positive':[],'must_fail':[]}
    for s in range(2,9):
        for r in [1,2,3,5]:
            vals=[[rng.randrange(1,8) for _ in range(s)] for _ in range(r)];x=rng.randrange(1,6);a=matrix(vals,x)
            expected=x**(a.rows-s)*sum(sp.prod(row) for row in vals);got=a.det(method='domain-ge');assert got==expected
            out['positive'].append({'s':s,'r':r,'size':a.rows,'x':x,'values':vals,'determinant':str(got),'expected':str(expected)})
    x=sp.symbols('x');vals=[[2,3],[5,7]];expected=x*(6+35)
    wrong=sp.expand(matrix(vals,x,wrong_sign=True).det());assert wrong!=expected
    deleted=sp.expand(matrix(vals,x,delete_first=True).det());assert deleted!=expected
    out['must_fail']=[{'kind':'omit even-cycle closing sign','actual':str(wrong),'expected':str(expected)},{'kind':'delete first closing edge','actual':str(deleted),'expected':str(expected)}]
    # Polynomial identity in independent edge variables, not only value samples.
    for s,r in [(2,3),(3,2),(4,2)]:
        vs=sp.symbols('a0:'+str(r*s));vals=[list(vs[i*s:(i+1)*s]) for i in range(r)];a=matrix(vals,x)
        actual=sp.expand(a.det(method='domain-ge'));expected=sp.expand(x**(a.rows-s)*sum(sp.prod(row) for row in vals));assert sp.expand(actual-expected)==0
        out.setdefault('symbolic',[]).append({'s':s,'r':r,'variables':len(vs)+1,'size':a.rows,'identity':True})
    # Pair factorization, exact in a cyclotomic quotient: the product over all roots of t^s+1.
    t,a,b=sp.symbols('t a b')
    for s in range(1,13):
        resultant=sp.resultant(t**s+1,a-b*t,t);assert sp.expand(resultant-a**s-b**s)==0
        out.setdefault('pair_factorization',[]).append({'s':s,'resultant_identity':True})
    cases=[]
    for m,n,d,lam in [(17,40,6,[198,14,14,14]),(17,88,6,[486,14,14,14]),(100,1000,6,[5850,50,50,50])]:
        s=lam[1];L=s+sum(lam[1:]);k=min(d,L);bound=1+(s-1)*((k+1)//2);bip=s*k;original=d*d*((sum(lam[1:])+d-1)//d)
        qn=9 if n<=25 else 10;qm=8 if m<=20 else (9 if m<=25 else 10);tk={str(i):mixed_size(m,i,lam[i-1]) for i in [2,3,4]};t0=lam[0]-d*(n-m)
        assert sum(lam)==n*d and n*n>2*m*m-m+1 and d>=6 and lam[3]>=4 and t0>=4
        assert all(n<v['S'] for v in tk.values()) and lam[2]>qn and t0+lam[3]>=qm+5
        assert n<best(m)[0]
        assert n>=bound
        cases.append({'m':m,'n':n,'d':d,'lambda':lam,'L':L,'k':k,'new_bound':bound,'BIP_optimized_bound':bip,'BIP_Proposition_2_4_bound':original,'t':t0,'Q_m':qm,'Q_n':qn,'T_k':tk,'N_par':best(m)[0],'ambient_positivity':'symmetrize det(first4columns)^lambda4 times first-coordinate powers; all exponents even'})
    out['strict_sectors']=cases;out['utc_finish']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    path=Path(__file__).resolve().parents[1]/'records'/'independent'/'GCT_FOUR_ROW_ISOLATED_PAIRED_POWERS_CONTROLS.json';path.write_text(json.dumps(out,indent=2));print(json.dumps({'path':str(path),'positive':len(out['positive']),'symbolic':out['symbolic'],'cases':cases},indent=2))

if __name__=='__main__':main()
