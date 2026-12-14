"""After-comparison independent recreation of the sixteen-arrow example.

Only objects, arrows, compositions and markings are input. Search the
weak natural zigzags on all five slices and identify all failing
objects for weak-then-intrinsic factorization. Each test includes an
identity-only control and a control with every map weak.
"""
from itertools import product
from collections import deque

objects = 'OARST'
ends = {x:x+x for x in objects}
ends.update({x.lower():'O'+x for x in objects[1:]})
ends.update(f='AR',g='AR',p='AS',h='RT',k='ST',u='AT',v='AT')
def src(f): return ends[f][0]
def dst(f): return ends[f][1]
def chain(f,g): return dst(f)==src(g)
def then(f,g):
    assert chain(f,g)
    if f in objects: return g
    if g in objects: return f
    if src(f)=='O': return dst(g).lower()
    return {'fh':'u','gh':'v','pk':'u'}[f+g]

def build():
    assert len(ends)==16
    for f,g in product(ends,repeat=2):
        if not chain(f,g): continue
        assert ends[then(f,g)] == src(f)+dst(g)
        assert then(src(f),f)==f==then(f,dst(f))
        for h in ends:
            if chain(g,h):
                assert then(then(f,g),h)==then(f,then(g,h))
    # Pullbacks by the full universal property on compatible cones.
    # In this model every pullback has one representative on the nose.
    spaces={}
    for z in objects:
        P=tuple(f for f in ends if dst(f)==z)
        rel={}
        for x,y in product(P,repeat=2):
            arrows=[a for a in ends if chain(a,y) and then(a,y)==x]
            assert len(arrows)<=1
            if arrows: rel[x,y]=arrows[0]
        meet={}
        for x,y in product(P,repeat=2):
            cones=[(a,b) for a,b in product(ends,repeat=2) if chain(a,x)
                   and chain(b,y) and then(a,x)==then(b,y)]
            candidates=[]
            for a,b in cones:
                if all(sum(chain(t,a) and chain(t,b) and then(t,a)==c
                           and then(t,b)==d for t in ends)==1 for c,d in cones):
                    candidates.append((a,b))
            (a,b),=candidates
            meet[x,y]=then(a,x)
        spaces[z]=P,rel,meet
    assert sum(len(meet) for P,rel,meet in spaces.values())==66
    return spaces

def deformation(P,rel,W,I):
    # Exhaustive search among endofunctors fixing I and preserving W.
    # Pointwise weak arrows in a thin category give natural maps.
    rest=tuple(x for x in P if x not in I)
    candidates=[]
    for values in product(P,repeat=len(rest)):
        H={i:i for i in I}
        H.update(zip(rest,values))
        if all((H[x],H[y]) in rel and
               ((x,y) not in W or (H[x],H[y]) in W) for x,y in rel):
            candidates.append(H)
    identity={x:x for x in P}
    q=deque([[identity]])
    seen=[identity]
    while q:
        path=q.popleft()
        last=path[-1]
        if set(last.values())==I:
            return ' ~ '.join(''.join(H[x] for x in P) for H in path)
        for H in candidates:
            if H in seen:continue
            if any(all((F[x],G[x]) in W for x in P) for F,G in ((H,last),(last,H))):
                seen.append(H)
                q.append(path+[H])
    raise RuntimeError('No deformation found')

def evaluate(spaces,marks):
    for f,g in product(ends,repeat=2):
        if chain(f,g):
            assert sum(x in marks for x in (f,g,then(f,g)))!=2
    failures=set()
    for z,(P,rel,meet) in spaces.items():
        W={(x,y) for (x,y),f in rel.items() if f in marks}
        def passes(t,x,y):return (meet[t,x],meet[t,y]) in W
        I={t for t in P if all(passes(t,x,y) for x,y in W)}
        U={(x,y) for x,y in rel if all(passes(t,x,y) for t in P)}
        assert all(((x,y) in W)==((x,y) in U) for x,y in rel if x in I and y in I)
        bad={x for x in P if not any((x,i) in W for i in I)}
        failures.update(bad)
        print(z,''.join(P),''.join(sorted(I)),''.join(sorted(bad)) or '-',
              deformation(P,rel,W,I),sep='\t')
        if z=='T' and 'k' in bad:
            H=I|{'k'}
            assert len(H)==4
            assert all(x==y for x,y in W if x in H and y in H)
            # H is a poset with identities as its weak maps, so adding
            # its new object cannot give an equivalence of localizations.
            assert 'k' not in I
    return failures

if __name__=='__main__':
    spaces=build()
    print('16 arrows and all 66 pullbacks verified')
    print('base','slice','intrinsic','failure','weak natural zigzag',sep='\t')
    weights=dict(O=0,A=1,R=1,S=1,T=2)
    marks=set(objects+'fgp')
    assert {f for f in ends if weights[src(f)]==weights[dst(f)]}==marks
    assert all(weights[src(f)]<=weights[dst(f)] for f in ends)
    print('marked example')
    assert evaluate(spaces,marks)=={'k'}
    for label,W in [('identity control',set(objects)),('all weak control',set(ends))]:
        print(label)
        assert evaluate(spaces,W)==set()
