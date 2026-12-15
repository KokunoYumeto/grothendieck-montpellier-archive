#!/usr/bin/env python3
"""Independent 3x4 form-space closure and relative cup certificates."""
from __future__ import annotations
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from functools import lru_cache
from math import gcd,lcm
from pathlib import Path
import argparse,json
import numpy as np

ROWS=list(product(range(3),repeat=3))
COLS=list(product(range(4),repeat=4))
ACTORS=[(s,t) for s in ROWS for t in COLS]
INDEX={x:i for i,x in enumerate(ACTORS)}
IDENTITY=INDEX[(tuple(range(3)),tuple(range(4)))]
BAND={i for i,(s,t) in enumerate(ACTORS) if len(set(s))==len(set(t))==1}

def aug(f):
    n=len(f)-1
    return [[int(f[j+1]==i+1)-int(f[0]==i+1) for j in range(n)] for i in range(n)]
RA=[aug(s) for s in ROWS]
CA=[aug(t) for t in COLS]

def op_matrix(idx):
    r,t=RA[idx//256],CA[idx%256]
    c=[[0]*6 for _ in range(6)]
    for j in range(3):
        for i in range(2):
            for h in range(3): c[2*j+i][2*h+i]+=t[h][j]
            for h in range(2): c[2*j+i][2*j+h]-=r[h][i]
    return c
OPS=np.array([op_matrix(i) for i in range(6912)],dtype=np.int64)

@lru_cache(None)
def mul(a,b):
    s,t=ACTORS[a];u,v=ACTORS[b]
    return INDEX[(tuple(s[u[i]] for i in range(3)),tuple(v[t[j]] for j in range(4)))]

def primitive(row):
    den=1
    for x in row: den=lcm(den,Q(x).denominator)
    out=[int(Q(x)*den) for x in row]
    g=0
    for x in out:g=gcd(g,abs(x))
    if g:out=[x//g for x in out]
    return out

def rref(rows,ncols):
    basis={}
    for input_row in rows:
        v=[Q(x) for x in input_row]
        for p,b in sorted(basis.items()):
            if v[p]:
                c=v[p];v=[x-c*y for x,y in zip(v,b)]
        if not any(v):continue
        p=next(i for i,x in enumerate(v) if x)
        c=v[p];v=[x/c for x in v]
        for q,b in list(basis.items()):
            if b[p]:
                c=b[p];basis[q]=[x-c*y for x,y in zip(b,v)]
        basis[p]=v
        if len(basis)==ncols:break
    return tuple(tuple(basis[p]) for p in sorted(basis))

def nullspace(rows,ncols):
    rr=rref(rows,ncols)
    piv=[next(i for i,x in enumerate(r) if x) for r in rr]
    result=[]
    for f in range(ncols):
        if f in piv:continue
        v=[Q(0)]*ncols;v[f]=Q(1)
        for p,row in zip(piv,rr):v[p]=-row[f]
        result.append(v)
    return result

def intersect(form,condition):
    d=len(form)
    if d==1:
        return rref(form,6) if not any(x[0] for x in condition) else ()
    if d==2:
        first=next((x for x in condition if x[0] or x[1]),None)
        if first is None:return rref(form,6)
        a,b=first
        if any(a*x[1]!=b*x[0] for x in condition):return ()
        return rref([[-b*form[0][j]+a*form[1][j] for j in range(6)]],6)
    ker=nullspace(condition,d)
    return rref([[sum(x[i]*form[i][j] for i in range(d)) for j in range(6)]
                 for x in ker],6)

def transpose(a):return list(map(list,zip(*a)))
def mm(a,b):
    return [[sum(a[i][h]*b[h][j] for h in range(len(b))) for j in range(len(b[0]))]
            for i in range(len(a))]
def form_transform(form,p,q):
    ap=aug(tuple(p.index(i) for i in range(3)))
    aq=transpose(aug(tuple(q.index(i) for i in range(4))))
    rows=[]
    for f in form:
        l=[f[0:2],f[2:4],f[4:6]]
        rows.append(sum(mm(mm(aq,l),ap),[]))
    return rref(rows,6)

def hull(form):
    f=np.array([primitive(x) for x in form],dtype=np.int64)
    return [int(i) for i in np.flatnonzero(np.all(OPS@f.T==0,axis=(1,2)))]

def balanced(actors):
    return rref(nullspace((row for a in actors for row in OPS[a].tolist()),6),6)

def alpha(f,a,b):
    j=ACTORS[a][1][0];i=ACTORS[b][0][0]
    return f[2*(j-1)+(i-1)] if i and j else 0

def obstruction(a,forms):
    seen={};powers=[];x=IDENTITY
    while x not in seen:
        seen[x]=len(powers);powers.append(x);x=mul(x,a)
    start=seen[x];period=len(powers)-start
    def powi(n):
        return powers[n] if n<len(powers) else powers[start+(n-start)%period]
    n=((start+period-1)//period)*period;e=powi(n);g=powi(n+1)
    group=[e]
    for _ in range(1,period):group.append(mul(group[-1],g))
    assert mul(group[-1],g)==e
    residue=[int(sum(alpha(f,h,g) for h in group))%period for f in forms]
    return dict(period=period,identity=e,generator=g,residues=residue)

def rank_one_forms(form):
    d=len(form)
    if d==1:
        f=form[0]
        return [primitive(f)] if all(f[2*j]*f[2*k+1]-f[2*j+1]*f[2*k]==0
                       for j,k in combinations(range(3),2)) else []
    import sympy as sp
    z=sp.Symbol('z');f,g=form
    polys=[]
    for j,k in combinations(range(3),2):
        def ent(i):return sp.Rational(f[i].numerator,f[i].denominator)+z*sp.Rational(g[i].numerator,g[i].denominator)
        polys.append(sp.Poly(ent(2*j)*ent(2*k+1)-ent(2*j+1)*ent(2*k),z,domain=sp.QQ))
    nonzero=[x for x in polys if not x.is_zero]
    if not nonzero:return [primitive(f),primitive(g)]
    common=nonzero[0]
    for x in nonzero[1:]:common=sp.gcd(common,x)
    roots=list(sp.polys.polytools.ground_roots(common).keys())
    result=[primitive([x+Q(int(r.p),int(r.q))*y for x,y in zip(f,g)]) for r in roots]
    if all(g[2*j]*g[2*k+1]-g[2*j+1]*g[2*k]==0 for j,k in combinations(range(3),2)):
        result.append(primitive(g))
    assert len(result)<=2
    return result

def rank_one_span(form):
    return len(rank_one_forms(form))

def put(d,i,x):
    if x:
        d[i]=d.get(i,0)+x
        if not d[i]:del d[i]

def cup_equations(allowed,forms):
    xs=[a for a in allowed if a not in BAND and a!=IDENTITY]
    where={a:i for i,a in enumerate(xs)};aset=set(allowed)
    prods=list(combinations(range(len(forms)),2))
    prods=[(i,i) for i in range(len(forms))]+prods
    eq=[]
    for a,b in product(xs,repeat=2):
        c=mul(a,b)
        if c not in aset:continue
        ia,ib=where[a],where[b]
        ta=CA[a%256];sb=RA[b//256]
        da=ACTORS[a][0][0];db=ACTORS[b][1][0]
        for j in range(3):
            for i in range(2):
                row={}
                for h in range(3):put(row,6*ib+2*h+i,ta[h][j])
                if c in where:put(row,6*where[c]+2*j+i,-1)
                for h in range(2):put(row,6*ia+2*j+h,sb[h][i])
                vals=[(f[2*j+da-1] if da else 0)*(g[2*(db-1)+i] if db else 0)
                      for f,g in [(forms[r],forms[s]) for r,s in prods]]
                if c in BAND:
                    cr,cc=ACTORS[c][0][0],ACTORS[c][1][0]
                    correction=[(f[2*j+cr-1] if cr else 0)*(g[2*(cc-1)+i] if cc else 0)
                                for f,g in [(forms[r],forms[s]) for r,s in prods]]
                    vals=[x-y for x,y in zip(vals,correction)]
                eq.append((row,vals))
    return xs,prods,eq

def solve_equations(equations,nvars,nrhs):
    basis={}
    for row,rhs in equations:
        v={i:int(c) for i,c in row.items()}
        for k,x in enumerate(rhs):put(v,nvars+k,int(x))
        while any(i<nvars for i in v):
            p=max(i for i in v if i<nvars)
            if p not in basis:
                g=0
                for c in v.values():g=gcd(g,abs(c))
                basis[p]={i:c//g for i,c in v.items()}
                break
            b=basis[p];g=gcd(abs(v[p]),abs(b[p]))
            x,y=b[p]//g,v[p]//g
            v={i:x*c for i,c in v.items()}
            for i,c in b.items():put(v,i,-y*c)
            g=0
            for c in v.values():g=gcd(g,abs(c))
            if g>1:v={i:c//g for i,c in v.items()}
        else:
            if v:return None
    sol=[[Q(0)]*nvars for _ in range(nrhs)]
    for p,b in sorted(basis.items()):
        for k in range(nrhs):
            sol[k][p]=(Q(b.get(nvars+k,0))-sum(c*sol[k][i] for i,c in b.items() if i<nvars and i!=p))/b[p]
    assert all(all(sum(c*sol[k][i] for i,c in row.items())==rhs[k] for k in range(nrhs))
               for row,rhs in equations)
    return [{str(i):str(x) for i,x in enumerate(s) if x} for s in sol]

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--definitions',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--stage',choices=['geometry','closure','cups','all'],default='all')
    args=p.parse_args()
    data=json.loads(args.definitions.read_text())
    forms={x['name']:rref([[Q(c) for c in row] for row in x['row_major_forms']],6)
           for x in data['candidate_form_spaces']}
    input_bases={x['name']:[primitive([Q(c) for c in row]) for row in x['row_major_forms']]
                 for x in data['candidate_form_spaces']}
    output={'candidate_count':len(forms),'actor_count':6912,'spaces':[]}
    if args.stage=='closure' and args.output.exists():
        output=json.loads(args.output.read_text())
    if args.stage in ['geometry','cups','all']:
        for name,f in forms.items():
            h=hull(f)
            assert balanced(h)==f
            record={'name':name,'dimension':len(f),'hull_order':len(h),'hull_actors':h}
            if len(f)<=2:
                ints=input_bases[name]
                # Check that this basis generates the saturated integral lattice.
                if len(f)==1:saturation=gcd(*ints[0])
                else:saturation=gcd(*(abs(ints[0][i]*ints[1][j]-ints[0][j]*ints[1][i])
                                      for i,j in combinations(range(6),2)))
                record['basis_saturation_index']=abs(saturation)
                assert abs(saturation)==1
                unit_minor=next(cols for cols in combinations(range(6),len(f))
                                if abs(ints[0][cols[0]] if len(f)==1 else
                                       ints[0][cols[0]]*ints[1][cols[1]]-
                                       ints[0][cols[1]]*ints[1][cols[0]])==1)
                obstruct={a:obstruction(a,ints) for a in h}
                allowed=[a for a in h if not any(obstruct[a]['residues'])]
                remaining=balanced(allowed)
                rank_one=rank_one_forms(f)
                record.update(allowed_actors=allowed,allowed_order=len(allowed),
                              forbidden={str(a):v for a,v in obstruct.items() if any(v['residues'])},
                              remaining_balanced_dimension=len(remaining),
                              remaining_balanced_basis=[[str(y) for y in x] for x in remaining],
                              integral_basis=ints,unit_minor_columns=unit_minor,
                              rank_one_span_dimension=len(rank_one),rank_one_forms=rank_one)
                if args.stage in ['cups','all'] and record['remaining_balanced_dimension']==len(f) and record['rank_one_span_dimension']<len(f):
                    xs,prods,eq=cup_equations(allowed,ints)
                    sol=solve_equations(eq,6*len(xs),len(prods))
                    record.update(cup_outside_actors=xs,cup_products=prods,
                                  admissible_equations=len(eq),cup_primitives=sol)
            output['spaces'].append(record)
            print(name,'dim',len(f),'hull',len(h),'allowed',record.get('allowed_order'),
                  'remaining_dim',record.get('remaining_balanced_dimension'),
                  'rank1span',record.get('rank_one_span_dimension'),
                  'cup_primitive',None if 'cup_primitives' not in record else record['cup_primitives'] is not None,flush=True)
            args.output.write_text(json.dumps(output,separators=(',',':'))+'\n')
    if args.stage in ['closure','all']:
        relabel={}
        for name,f in forms.items():
            for permrow in permutations(range(3)):
                for permcol in permutations(range(4)):
                    key=form_transform(f,permrow,permcol)
                    if key in relabel:assert relabel[key]==name
                    relabel[key]=name
        counts={};tested=0
        for name,f in forms.items():
            fi=[primitive(x) for x in f]
            # Integer rows may be independently rescaled; use that same basis
            # in both restrictions and reconstruction.
            fi=tuple(tuple(Q(x) for x in row) for row in fi)
            restrictions=OPS@np.array(fi,dtype=np.int64).T
            targets={}
            cache={}
            for a,c in enumerate(restrictions):
                ck=tuple(map(tuple,c.tolist()))
                if ck not in cache:
                    z=intersect(fi,ck)
                    cache[ck]=0 if not z else relabel.get(z,-1)
                    if cache[ck]==-1:
                        raise AssertionError(('missing intersection',name,a,[[str(y) for y in x] for x in z]))
                target=cache[ck];targets[target]=targets.get(target,0)+1;tested+=1
            counts[name]=targets
            print('closure',name,'targets',targets,flush=True)
        output['closure']={'tests':tested,'relabelled_spaces':len(relabel),'transition_counts':counts}
        args.output.write_text(json.dumps(output,separators=(',',':'))+'\n')
    print('Saved',args.output,flush=True)

if __name__=='__main__':main()

