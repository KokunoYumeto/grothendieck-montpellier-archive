"""Check the finite concrete quotient and reachability of localized words.
All actual arrows are generated before formal inverses are added.
"""
from pathlib import Path
from datetime import datetime, timezone
import json
from collections import deque,defaultdict
def size(name):
    return 1 if name[0]=='P' else 2
def height(name,n):
    return int(name[1:]) if name[0]=='P' else n
def identity(x):
    return tuple(range(size(x)))
def compose(f,g):
    return tuple(f[y] for y in g)
def exercise(n):
    p=['P'+str(i) for i in range(n+1)]
    u=['U'+str(i) for i in range(n+1)]
    T='T'
    objects=p+u+[T]
    adj=defaultdict(list)
    arrows=set()
    def gen(a,b,f):
        assert len(f)==size(a) and all(0<=v<size(b) for v in f)
        adj[a].append((b,f))
    for i in range(n+1):
        gen(p[i],u[i],(0,))
        gen(T,u[i],(0,1))
    for i in range(1,n,2):
        for j in (i-1,i+1):
            gen(p[i],p[j],(0,))
            gen(u[i],u[j],(0,1))
    gen(u[n],p[n],(0,0))
    queue=deque((a,a,identity(a)) for a in objects)
    while queue:
        a,b,f=queue.popleft()
        if (a,b,f) in arrows: continue
        arrows.add((a,b,f))
        for c,g in adj[b]:
            queue.append((a,c,compose(g,f)))
    assert (u[n],u[n],(0,0)) in arrows
    assert (u[n],u[n],(0,1)) in arrows
    edges=defaultdict(set)
    weak=set()
    for a,b,f in arrows:
        edges[a].add(b)
        assert height(b,n)>=height(a,n)-1
        if size(a)==size(b)==len(set(f)):
            weak.add((a,b,f))
            edges[b].add(a)
            assert height(a,n)>=height(b,n)-1
    def dist(source,target):
        reached={source:0}
        queue=deque([source])
        while queue:
            a=queue.popleft()
            if a==target:return reached[a]
            for b in edges[a]:
                if b not in reached:
                    reached[b]=reached[a]+1
                    queue.append(b)
        raise ValueError('unreachable')
    rev=dist(p[n],p[0])
    fwd=dist(p[0],p[n])
    assert rev==n and fwd<=4
    for i in range(1,n,2):
        for j in (i-1,i+1):
            # Every required horizontal and cone map is weak.
            assert (p[i],p[j],(0,)) in weak
            assert (u[i],u[j],(0,1)) in weak
            assert (T,u[i],(0,1)) in weak and (T,u[j],(0,1)) in weak
            # The generators for each triangle and square agree as functions.
            assert compose((0,1),(0,1))==(0,1)
            assert compose((0,1),(0,))==compose((0,),(0,))
    assert compose((0,0),(0,))==(0,)
    return dict(n=n,objects=len(objects),actual_arrows=len(arrows),weak=len(weak),
                reverse_distance=rev,forward_distance=fwd)
data=[exercise(n) for n in range(2,202,2)]
res=dict(utc=datetime.now(timezone.utc).isoformat(),examples=len(data),data=data)
Path(__file__).with_name('fence.json').write_text(json.dumps(res,indent=2)+'\n')
print(res['utc'],res['examples'],data[0],data[-1])
