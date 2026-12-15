#!/usr/bin/env python3
"""Exact open-condition witnesses for bordered binary-jet propagation."""
import argparse,datetime,hashlib,json,random
from pathlib import Path
import numpy as np
from gct_four_row_jet_rank import rank_certificate


def controllability(n,q,p,seed,zero_vector=False):
    assert 8*n*n*(p-1)**2<2**63
    rng=random.Random(seed)
    b=np.array([[rng.randrange(101) for _ in range(n)] for _ in range(n)],dtype=np.int64)
    c=np.array([[rng.randrange(101) for _ in range(n)] for _ in range(n)],dtype=np.int64)
    v=np.array([rng.randrange(101) for _ in range(n)],dtype=np.int64)
    if zero_vector:v[:]=0
    rr={(0,0):v}
    for k in range(1,q+1):
        for a in range(k+1):
            d=k-a;val=np.zeros(n,dtype=np.int64)
            if a:val=(val-b@rr[a-1,d])%p
            if d:val=(val-c@rr[a,d-1])%p
            rr[a,d]=val
    zero=np.zeros(n,dtype=np.int64);rows=[]
    for k in range(q+1):
        for a in range(k+1):
            d=k-a
            rows.append(np.concatenate([np.array([int(a==0 and d==0),int(a==1 and d==0),int(a==0 and d==1)],dtype=np.int64),rr[a,d],rr[a-1,d] if a else zero,rr[a,d-1] if d else zero]))
    mat=np.vstack(rows);cert=rank_certificate(mat,p);prod=1
    for r,col,i,val in cert['pivots']:prod=prod*val*(-1 if r!=i else 1)%p
    cert['selected_columns_minor_det_mod_p']=prod if cert['rank']==len(mat) else None
    return {'n':n,'q':q,'p':p,'seed':seed,'b':b.tolist(),'c':c.tolist(),'v':v.tolist(),'zero_vector':zero_vector,
      'matrix_sha256':hashlib.sha256(mat.astype('<i8').tobytes()).hexdigest(),'certificate':cert}


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--pairs',nargs='+',default=['5:4','7:5','10:6','13:7','17:8','21:9','26:10']);ap.add_argument('--out',required=True);args=ap.parse_args()
    out={'utc_start':datetime.datetime.now(datetime.timezone.utc).isoformat(),'witnesses':[]}
    for pair in args.pairs:
        n,q=map(int,pair.split(':'));w=controllability(n,q,1000003,20261210930000+n*100+q)
        out['witnesses'].append(w)
        print(json.dumps({'n':n,'q':q,'rank':w['certificate']['rank'],'rows':w['certificate']['rows'],'minor':w['certificate']['selected_columns_minor_det_mod_p']}),flush=True)
    out['must_fail']=controllability(5,4,1000003,20261210930504,True)
    assert out['must_fail']['certificate']['rank']==3
    out['utc_finish']=datetime.datetime.now(datetime.timezone.utc).isoformat()
    Path(args.out).write_text(json.dumps(out,indent=2),encoding='utf-8')

if __name__=='__main__':main()
