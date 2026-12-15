"""Exact independent finite controls, with no imported dossier programs."""
from collections import Counter, deque
from datetime import datetime, timezone
from itertools import product
from pathlib import Path
import json, math

def mm(a,b,n,size=3):
    return tuple(sum(a[size*i+k]*b[size*k+j] for k in range(size))%n
                 for i in range(size) for j in range(size))
def mv(a,v,n):return tuple(sum(a[3*i+k]*v[k] for k in range(3))%n for i in range(3))
I=(1,0,0,0,1,0,0,0,1)
def group(generators,n):
    seen={I};todo=deque([I])
    while todo:
        g=todo.popleft()
        for t in generators:
            h=mm(t,g,n)
            if h not in seen:seen.add(h);todo.append(h)
    return seen
def prime_divisors(n):return [p for p in range(2,n+1) if n%p==0 and all(p%d for d in range(2,math.isqrt(p)+1))]
def sl2(n):return {a for a in product(range(n),repeat=4) if (a[0]*a[3]-a[1]*a[2])%n==1}
def signrep(a,n):return min(a,tuple(-v%n for v in a))
def order(a,n):
    u=(1,0,0,1);ident=signrep(u,n)
    for k in range(1,6*n+1):
        u=mm(u,a,n,2)
        if signrep(u,n)==ident:return k
    raise AssertionError('order bound')
def support(g,base,n):return tuple(sorted(mv(g,p,n) for p in base))
def support_fibers(W,H,base,n):
    remaining=set(W);coset_reps=[]
    while remaining:
        g=min(remaining);c={mm(g,h,n) for h in H}
        assert c<=remaining
        remaining.difference_update(c);coset_reps.append(g)
    counts=Counter(support(g,base,n) for g in coset_reps)
    return {'abstract_cosets':len(coset_reps),'distinct_supports':len(counts),
            'fiber_size_histogram':dict(sorted(Counter(counts.values()).items()))}
def signed_case(n):
    mod=lambda a:tuple(x%n for x in a)
    ts=[mod((1,0,0,0,0,-1,0,-1,0)),
        mod((-1,0,1,2,1,-1,0,0,1)),
        mod((-1,0,0,0,1,0,0,0,1))]
    for t in ts:assert mm(t,t,n)==I
    W=group(ts,n);Hv=group(ts[1:],n);He=group([ts[0],ts[2]],n);Hf=group(ts[:2],n)
    assert len(Hv)==2*n and len(He)==4 and len(Hf)==6
    assert len(Hv&He)==len(Hv&Hf)==len(He&Hf)==2
    v=(0,n-1,0)
    vertices={mv(g,v,n) for g in W}
    primitive=[(a,c) for a,c in product(range(n),repeat=2) if math.gcd(a,c,n)==1]
    F=lambda a,c:(a*c%n,-a*a%n,c*c%n)
    columns=Counter(F(a,c) for a,c in primitive)
    assert set(columns)==vertices
    L=tuple((0,(t-1)%n,t) for t in range(n))
    P=tuple((u,(v-1)%n,(u+v)%n) for u,v in product(range(n),repeat=2))
    assert len(set(L))==n and len(set(P))==n*n
    for t in [ts[0],ts[2]]:assert set(support(t,L,n))==set(L)
    for t in ts[:2]:assert set(support(t,P,n))==set(P)
    edges=support_fibers(W,He,L,n);faces=support_fibers(W,Hf,P,n)
    return {'N':n,'signed_flags':len(W),'nilpotent_vertices':len(vertices),
            'primitive_columns':len(primitive),'primitive_to_nilpotent_fibers':dict(Counter(columns.values())),
            'vertex_stabilizer':len(Hv),'edge_stabilizer':len(He),'face_stabilizer':len(Hf),
            'pairwise_stabilizer_intersections':[len(Hv&He),len(Hv&Hf),len(He&Hf)],
            'edge_supports':edges,'face_supports':faces}

def main():
    levels=[]
    for n in [2,3,4,5,6,7,8,9,10,12,15]:
        matrices=sl2(n);G={signrep(a,n) for a in matrices}
        D=n**3
        for p in prime_divisors(n):D=D//(p*p)*(p*p-1)
        assert len(matrices)==D
        D//=1 if n==2 else 2
        assert len(G)==D
        X=(0,1,n-1,1);Y=(1,1,0,1);S=mm(X,Y,n,2)
        assert [order(X,n),order(Y,n),order(S,n)]==[3,n,2]
        # Generate the actual global-sign quotient as a separate finite check.
        identity=signrep((1,0,0,1),n);seen={identity};todo=deque([identity])
        while todo:
            g=todo.popleft()
            for t in [X,Y]:
                h=signrep(mm(g,t,n,2),n)
                if h not in seen:seen.add(h);todo.append(h)
        assert seen==G
        chi=D//n-D//2+D//3
        assert chi%2==0
        levels.append({'N':n,'SL2':len(matrices),'global_sign_quotient':D,
          'mu2':[u for u in range(n) if u*u%n==1],
          'vertices':D//n,'edges':D//2,'faces':D//3,'genus':1-chi//2})
    supports=[signed_case(n) for n in [9,15]]
    a,b=supports
    assert a['signed_flags']==648 and a['face_supports']=={'abstract_cosets':108,'distinct_supports':36,'fiber_size_histogram':{3:36}}
    assert b['signed_flags']==1440
    assert b['edge_supports']=={'abstract_cosets':360,'distinct_supports':180,'fiber_size_histogram':{2:180}}
    assert b['face_supports']=={'abstract_cosets':240,'distinct_supports':80,'fiber_size_histogram':{3:80}}
    out={'executed_at_utc':datetime.now(timezone.utc).isoformat(),
      'actor':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV; SERIES_BOOK_IV_C8; /root',
      'arithmetic':'exact integers reduced modulo N; no external or inherited check code',
      'scope':'Listed finite levels and complete signed support maps at N=9,15; general assertions have the separate written proof.',
      'farey_levels':levels,'signed_supports':supports}
    path=Path(__file__).with_suffix('.json');path.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
