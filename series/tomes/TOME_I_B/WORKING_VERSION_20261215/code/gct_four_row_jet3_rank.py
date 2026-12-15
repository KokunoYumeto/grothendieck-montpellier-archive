#!/usr/bin/env python3
"""Exact certificate for dominance of determinant coefficients of w-degree <=3.
Imports only the isolated attack's own modular linear algebra.
"""
import argparse,hashlib,json,random,time
from pathlib import Path
import numpy as np
from gct_four_row_jet_rank import inverse_det,rank_certificate,points,controls


def jet3_witness(n,p,seed,depth=3,matrices=None):
    assert n>=3 and 4*n*n*(p-1)**2 < 2**63
    depth=min(depth,n)
    rng=random.Random(seed)
    aa=([np.array([[rng.randrange(101) for _ in range(n)] for _ in range(n)],dtype=np.int64) for _ in range(4)]
        if matrices is None else [np.array(a,dtype=np.int64) for a in matrices])
    a0,a1,a2,b=aa
    layers=[[] for _ in range(depth+1)]
    for x,y in points(n):
        iv,det=inverse_det((a0+x*a1+y*a2)%p,p)
        t=iv@b%p
        ts=[np.eye(n,dtype=np.int64)]
        for k in range(depth):ts.append(ts[-1]@t%p)
        traces=[int(np.trace(v))%p for v in ts]
        es=[1]
        for k in range(1,depth+1):
            es.append(sum((-1)**(j-1)*es[k-j]*traces[j] for j in range(1,k+1))*pow(k,-1,p)%p)
        cof=[]
        for k in range(depth+1):
            val=np.zeros((n,n),dtype=np.int64)
            for j in range(k+1): val=(val+(-1)**j*es[k-j]*(ts[j]@iv%p))%p
            cof.append((det*val.T%p).reshape(-1))
        for k in range(depth+1):
            if x+y<=n-k:
                layers[k].append(np.concatenate([cof[k],x*cof[k]%p,y*cof[k]%p,cof[k-1] if k else np.zeros(n*n,dtype=np.int64)]))
    jac=np.vstack([row for layer in layers for row in layer])
    cert=rank_certificate(jac,p)
    prod=1
    for r,c,i,v in cert['pivots']: prod=prod*v*(-1 if r!=i else 1)%p
    cert['selected_columns_minor_det_mod_p']=prod if cert['rank']==jac.shape[0] else None
    return {'n':n,'p':p,'seed':seed,'depth':depth,'matrices':[a.tolist() for a in aa],
            'layer_rows':[len(layer) for layer in layers],
            'jacobian_sha256':hashlib.sha256(jac.astype('<i8').tobytes()).hexdigest(),
            'certificate':cert}


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,nargs='+',default=[3,4,5,24]);ap.add_argument('--out',required=True);ap.add_argument('--depth',type=int,default=3)
    args=ap.parse_args()
    out={'method':'exact modular Jacobian minor for a polynomial map; characteristic zero by lifting nonzero minor','controls':controls(),'witnesses':[]}
    for n in args.n:
        begin=time.monotonic()
        for trial in range(10):
            seed=202612103000+100*n+trial
            try:w=jet3_witness(n,1000003,seed,args.depth)
            except ZeroDivisionError:continue
            out['witnesses'].append(w)
            print(json.dumps({'n':n,'rank':w['certificate']['rank'],'rows':w['certificate']['rows'],'minor_mod_p':w['certificate']['selected_columns_minor_det_mod_p'],'seconds':time.monotonic()-begin}),flush=True)
            break
        else:raise RuntimeError('evaluation singular at all seeds')
    Path(args.out).write_text(json.dumps(out,indent=2),encoding='utf-8')

if __name__=='__main__':main()
