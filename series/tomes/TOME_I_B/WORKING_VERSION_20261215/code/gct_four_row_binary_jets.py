#!/usr/bin/env python3
"""Exact Jacobian certificates for binary transverse jets.
No generic-rank assertion is inferred without a stored nonzero prime minor.
Uniform propagation is a separate symbolic argument in the accompanying proof.
"""
import argparse,datetime,hashlib,json,random,time
from pathlib import Path
import numpy as np
from gct_four_row_jet_rank import inverse_det,rank_certificate


def cofactor_series(a,b,c,q,p):
    """Coefficients of adj(a+z*b+w*c), through total (z,w)-degree q."""
    n=len(a);iv,det=inverse_det(a,p)
    t=iv@b%p;u=iv@c%p
    pw={(0,0):np.eye(n,dtype=np.int64)}
    for k in range(1,q+1):
        for aa in range(k+1):
            bb=k-aa
            v=np.zeros((n,n),dtype=np.int64)
            if aa:v=(v+t@pw[aa-1,bb])%p
            if bb:v=(v+u@pw[aa,bb-1])%p
            pw[aa,bb]=v
    traces={ab:int(np.trace(v))%p for ab,v in pw.items()}
    es={(0,0):1}
    for k in range(1,q+1):
        for aa in range(k+1):
            bb=k-aa;val=0
            for cc in range(aa+1):
                for dd in range(bb+1):
                    j=k-cc-dd
                    if j:val+=(-1)**(j-1)*es[cc,dd]*traces[aa-cc,bb-dd]
            es[aa,bb]=val*pow(k,-1,p)%p
    cof={}
    for k in range(q+1):
        for aa in range(k+1):
            bb=k-aa;v=np.zeros((n,n),dtype=np.int64)
            for cc in range(aa+1):
                for dd in range(bb+1):
                    v=(v+((-1)**(k-cc-dd)*es[cc,dd]%p)*pw[aa-cc,bb-dd])%p
            cof[aa,bb]=(det*(v@iv%p).T%p).reshape(-1)
    return cof


def jacobian(n,q,p,matrices):
    assert n>=q and 8*n*n*(p-1)**2<2**63
    aa=[np.asarray(a,dtype=np.int64) for a in matrices]
    layers={(a,k-a):[] for k in range(q+1) for a in range(k+1)}
    zero=np.zeros(n*n,dtype=np.int64)
    for yy in range(n+1):
        cof=cofactor_series((aa[0]+yy*aa[1])%p,aa[2],aa[3],q,p)
        for (a,b),layer in layers.items():
            if yy<=n-a-b:
                layer.append(np.concatenate([cof[a,b],yy*cof[a,b]%p,
                  cof[a-1,b] if a else zero,cof[a,b-1] if b else zero]))
    return np.vstack([row for layer in layers.values() for row in layer])


def witness(n,q,p,seed,duplicate=False):
    rng=random.Random(seed)
    matrices=[[[rng.randrange(101) for _ in range(n)] for _ in range(n)] for _ in range(4)]
    jac=jacobian(n,q,p,matrices)
    if duplicate:jac[-1]=jac[0]
    cert=rank_certificate(jac,p)
    prod=1
    for r,c,i,v in cert['pivots']:prod=prod*v*(-1 if r!=i else 1)%p
    cert['selected_columns_minor_det_mod_p']=prod if cert['rank']==len(jac) else None
    return {'n':n,'q':q,'p':p,'seed':seed,'matrices':matrices,
      'duplicate_row':duplicate,'jacobian_sha256':hashlib.sha256(jac.astype('<i8').tobytes()).hexdigest(),
      'certificate':cert}


def direct_control():
    import sympy as s
    z,w=s.symbols('z w');p=1000003;n=3;q=3
    a=np.array([[3,1,2],[0,4,1],[1,2,5]],dtype=np.int64)
    b=np.array([[2,1,0],[1,0,3],[2,1,1]],dtype=np.int64)
    c=np.array([[0,1,2],[2,3,1],[1,0,2]],dtype=np.int64)
    adj=(s.Matrix(a.tolist())+z*s.Matrix(b.tolist())+w*s.Matrix(c.tolist())).adjugate()
    got=cofactor_series(a,b,c,q,p);checked=0
    for (aa,bb),v in got.items():
        for i in range(n):
            for j in range(n):
                expected=int(s.Poly(adj[j,i],z,w).coeff_monomial(z**aa*w**bb))%p
                assert expected==int(v[i*n+j]),(aa,bb,i,j,expected,int(v[i*n+j]))
                checked+=1
    return {'method':'direct SymPy adjugate coefficient comparison','entries_checked':checked,'passed':True}


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--pairs',nargs='+',default=['10:4','15:5','21:6']);ap.add_argument('--out',required=True);ap.add_argument('--controls',action='store_true');args=ap.parse_args()
    p=1000003
    out={'utc_start':datetime.datetime.now(datetime.timezone.utc).isoformat(),
         'method':'modular Jacobian of homogeneous binary transverse jets; exact interpolation evaluations','witnesses':[]}
    if args.controls:
        assert all(p%d for d in range(2,1001));out['direct_control']=direct_control()
    for pair in args.pairs:
        n,q=map(int,pair.split(':'));start=time.monotonic()
        for trial in range(10):
            try:ww=witness(n,q,p,20261210090000+n*100+q*10+trial)
            except ZeroDivisionError:continue
            break
        else:raise RuntimeError('singular evaluation every seed')
        out['witnesses'].append(ww)
        print(json.dumps({'n':n,'q':q,'rank':ww['certificate']['rank'],'rows':ww['certificate']['rows'],'minor':ww['certificate']['selected_columns_minor_det_mod_p'],'seconds':time.monotonic()-start}),flush=True)
        Path(args.out).write_text(json.dumps(out,indent=2),encoding='utf-8')
    if args.controls:
        out['must_fail']=[witness(4,4,p,202612104004),witness(5,2,p,202612105002,True)]
        assert out['must_fail'][0]['certificate']['rank']<out['must_fail'][0]['certificate']['rows']
        assert out['must_fail'][1]['certificate']['rank']<out['must_fail'][1]['certificate']['rows']
    out['utc_finish']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    Path(args.out).write_text(json.dumps(out,indent=2),encoding='utf-8')

if __name__=='__main__':main()
