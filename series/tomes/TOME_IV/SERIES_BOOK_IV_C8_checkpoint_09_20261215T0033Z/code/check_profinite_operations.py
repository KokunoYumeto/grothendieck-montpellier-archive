#!/usr/bin/env python3
"""Replay of the inspected exact operations certificate, after proof/code exposure.

The original contributor program and original dates remain unchanged.
This run checks the assembled chapter with the same explicit calculation code.
"""
from collections import Counter, deque
from itertools import product
from pathlib import Path
import json

from sympy.combinatorics import Permutation, PermutationGroup

OUT = Path(__file__).with_suffix('.json')


def closure(generators, identity, multiply):
    seen = {identity}
    todo = deque([identity])
    while todo:
        a = todo.popleft()
        for g in generators:
            b = multiply(a, g)
            if b not in seen:
                seen.add(b)
                todo.append(b)
    return seen


def h_certificate():
    elements = list(product(range(2), repeat=8))
    index = {x: i for i, x in enumerate(elements)}

    def multiply_coords(p, q):
        a,b,c,d,e,f,g,h = p
        A,B,C,D,E,F,G,H = q
        return (a^A, b^B, c^C^(a&A), d^D^(a&F)^(c&B),
                e^E^(a&G)^(c&H)^(d&B), f^F^(a&B),
                g^G^(a&H)^(f&B), h^H^(b&B))

    table = [[index[multiply_coords(a,b)] for b in elements] for a in elements]
    identity = index[(0,)*8]
    mul = lambda a,b: table[a][b]

    def power(a, n):
        z=identity
        for _ in range(n): z=mul(z,a)
        return z

    powers = [[power(a,n) for n in range(9)] for a in range(256)]
    inverses = [row[7] for row in powers]
    assert all(row[8] == identity for row in powers)
    assert any(row[4] != identity for row in powers)
    assert all(mul(row[4],b)==mul(b,row[4]) for row in powers for b in range(256))
    order_histogram = Counter(next(n for n in range(1,9) if powers[a][n]==identity) for a in range(256))

    def comm_plus(a,b):return mul(mul(mul(a,b),inverses[a]),inverses[b])
    def comm_minus(a,b):return mul(mul(mul(inverses[a],inverses[b]),a),b)
    def conjugate(m,a):return mul(mul(m,a),inverses[m])
    def iota(k):
        a,b,c,d,e,f,g,h=elements[k]
        assert (a,b,c,h,f)==(0,0,0,0,1)
        return e^(d&g)

    dset={index[(0,0,0,d,e,f,g,0)] for f,d,g,e in product(range(2),repeat=4)}
    assert len(dset)==16
    assert all(mul(a,b)==mul(b,a) and mul(a,a)==identity for a in dset for b in dset)
    assert all(conjugate(m,a) in dset for m in range(256) for a in dset)

    x=index[(1,0,0,0,0,0,0,0)]
    ys=[index[(0,1,0,0,0,0,t,0)] for t in (0,1)]
    assert all(len(closure([x,y],identity,mul))==256 for y in ys)
    assert [iota(comm_plus(x,y)) for y in ys]==[0,1]
    assert [elements[comm_plus(x,y)] for y in ys]==[(0,0,0,0,t,1,1,0) for t in (0,1)]
    assert [elements[comm_minus(x,y)] for y in ys]==[(0,0,0,1,t,1,0,0) for t in (0,1)]

    generating={(a,b) for a in range(256) for b in range(256)
                if (elements[a][0]&elements[b][1])^(elements[b][0]&elements[a][1])}
    assert len(generating)==24576
    for a,b in generating:
        cp,cm=comm_plus(a,b),comm_minus(a,b)
        assert cp==conjugate(mul(a,b),cm)
        assert iota(cp)==iota(cm)

    def moves(pair):
        a,b=pair
        for u in (3,5,7):yield (powers[a][u],b)
        yield (inverses[b],inverses[a])
        yield (b,mul(inverses[b],inverses[a]))

    orbits=[]
    for value,y in enumerate(ys):
        orbit={(x,y)}; todo=deque(orbit)
        while todo:
            p=todo.popleft()
            for q in moves(p):
                assert q in generating
                if q not in orbit: orbit.add(q);todo.append(q)
        assert all(iota(comm_plus(*p))==value for p in orbit)
        orbits.append(orbit)
    assert len(orbits[0])==len(orbits[1])==12288
    assert not orbits[0]&orbits[1]
    assert orbits[0]|orbits[1]==generating
    return {'group_order':256,'exponent':8,'element_orders':dict(sorted(order_histogram.items())),
            'seed_generated_orders':[256,256],'generating_pairs':len(generating),
            'elementary_orbits':[len(o) for o in orbits],
            'seed_source_commutators':[elements[comm_plus(x,y)] for y in ys],
            'seed_independent_commutators':[elements[comm_minus(x,y)] for y in ys],
            'all_generating_pairs_commutator_conjugation_bridge':True,
            'invariant_fibres_are_complete_orbits':True}


def f4mul(a,b):
    z=0
    while b:
        if b&1:z^=a
        b>>=1; a<<=1
        if a&4:a^=7
    return z


def tetrahedral_certificate():
    elements=list(product(range(4),range(3)))
    index={x:i for i,x in enumerate(elements)}
    zeta=(1,2,3)
    table=[[index[(a^f4mul(zeta[r],b),(r+s)%3)] for b,s in elements] for a,r in elements]
    identity=index[(0,0)]
    mul=lambda a,b:table[a][b]
    inverse=[next(b for b in range(12) if mul(a,b)==identity) for a in range(12)]
    def order(a):
        z=identity
        for n in range(1,7):
            z=mul(z,a)
            if z==identity:return n
        raise AssertionError(a)

    pairs=sorted((a,b) for a in range(12) for b in range(12)
                 if len(closure([a,b],identity,mul))==12)
    assert len(pairs)==96
    pindex={p:i for i,p in enumerate(pairs)}
    vector=lambda p:(elements[p[0]][1],elements[p[1]][1])
    assert Counter(vector(p) for p in pairs)==Counter({v:12 for v in product(range(3),repeat=2) if v!=(0,0)})
    assert all((vector((a,b))!=(0,0) and mul(a,b)!=mul(b,a))==((a,b) in pindex)
               for a in range(12) for b in range(12))
    types=Counter((order(a),order(b),order(inverse[mul(a,b)])) for a,b in pairs)
    assert types==Counter({(3,3,2):24,(3,2,3):24,(2,3,3):24,(3,3,3):24})

    moves=(lambda a,b:(inverse[a],b),lambda a,b:(inverse[b],inverse[a]),
           lambda a,b:(b,mul(inverse[b],inverse[a])))
    pair_permutations=[Permutation([pindex[f(*p)] for p in pairs]) for f in moves]
    group=PermutationGroup(pair_permutations)
    assert group.order()==110592
    vectors=sorted(set(vector(p) for p in pairs));vind={v:i for i,v in enumerate(vectors)}
    representative={v:next(p for p in pairs if vector(p)==v) for v in vectors}
    vector_permutations=[Permutation([vind[vector(f(*representative[v]))] for v in vectors]) for f in moves]
    assert PermutationGroup(vector_permutations).order()==48
    line=lambda v:min(v,tuple((-x)%3 for x in v))
    lines=sorted({line(v) for v in vectors});lindex={v:i for i,v in enumerate(lines)}
    line_permutations=[Permutation([lindex[line(vector(f(*representative[v])))] for v in lines]) for f in moves]
    assert PermutationGroup(line_permutations).order()==24

    for v,p in representative.items():
        orbit={(mul(mul(g,p[0]),inverse[g]),mul(mul(g,p[1]),inverse[g])) for g in range(12)}
        assert len(orbit)==12
        assert orbit=={q for q in pairs if vector(q)==v}

    seeds=[representative[v] for v in lines]
    X=tuple(p[0] for p in seeds);Y=tuple(p[1] for p in seeds);one=(identity,)*4
    qmul=lambda a,b:tuple(mul(a[i],b[i]) for i in range(4))
    qinv=lambda a:tuple(inverse[x] for x in a)
    quotient=closure([X,Y],one,qmul)
    assert len(quotient)==2304
    translations={a for a in quotient if all(elements[x][1]==0 for x in a)}
    assert len(translations)==256
    comm=qmul(qmul(qmul(X,Y),qinv(X)),qinv(Y))
    conjugates={qmul(qmul(g,comm),qinv(g)) for g in quotient}
    derived=closure(sorted(conjugates),one,qmul)
    assert derived==translations
    center={a for a in quotient if qmul(a,X)==qmul(X,a) and qmul(a,Y)==qmul(Y,a)}
    assert center=={one}

    return {'generating_pairs':96,'inner_classes':8,'automorphism_classes':4,
            'types':{','.join(map(str,k)):v for k,v in sorted(types.items())},
            'elementary_pair_image_order':int(group.order()),
            'inner_class_image_order':48,'projective_class_image_order':24,
            'universal_quotient_order':len(quotient),'derived_order':len(derived),
            'center_order':len(center),
            'full_image_order_from_proved_automorphism_decomposition':2**8*3**4*48,
            'full_image_order_is_not_an_exhaustive_automorphism_search':True}


def word_certificate():
    def reduce(w):
        out=[]
        for t in w:
            if out and out[-1]==-t:out.pop()
            else:out.append(t)
        return tuple(out)
    def inv(w):return tuple(-x for x in reversed(w))
    def substitute(phi,w):return reduce(t for x in w for t in (phi[abs(x)-1] if x>0 else inv(phi[abs(x)-1])))
    def compose(phi,psi):return tuple(substitute(phi,w) for w in psi)
    identity=((1,),(2,))
    a=((-1,),(2,)); b=((1,),(-2,))
    c=((-1,),(1,1,2));d=((1,),(-1,-2,-1))
    e=((1,2,2),(-2,)); f=((-2,-1,-2),(2,))
    six=[a,b,e,f,c,d]
    assert all(compose(q,q)==identity for q in six)
    assert [compose(a,q)==compose(q,a) for q in six]==[True,True,False,False,False,False]
    value=identity
    for q in reversed([c,d,b,c,a,b,d,a]):value=compose(q,value)
    assert value==identity
    k=compose(compose(compose(c,d),a),b)
    assert k==((1,),(1,2,-1))
    t=compose(a,c)
    assert t==((1,),(-1,-1,2))
    assert compose(k,t)==compose(t,k)==((1,),(-1,2,-1))

    def perm_trans(i,j):
        p=list(range(4));p[i],p[j]=p[j],p[i];return tuple(p)
    def perm_comp(p,q):return tuple(p[q[i]] for i in range(4))
    A=perm_trans(0,1);B=perm_trans(2,3);C=perm_trans(0,2);D=perm_trans(1,3)
    image=tuple(range(4))
    for q in reversed([C,D,B,C,A,B,D,A]):image=perm_comp(q,image)
    assert image==(2,3,0,1)
    return {'six_involutions_checked':True,'exact_commuting_conjugates_checked':True,
            'independent_universal_kernel_word':'(cd)b c(ab)d a',
            'word_is_identity_on_free_generators':True,
            'word_image_in_S4':[x+1 for x in image],
            'inner_word_cdab':'conjugation by x'}


if __name__=='__main__':
    from datetime import datetime, timezone
    import hashlib
    started = datetime.now(timezone.utc).isoformat()
    result = {
        'reviewer': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_IV; /root/prompt_scope_audit',
        'started_at': started,
        'method': 'Replay after complete proof and original-code inspection; this is a fresh execution, not an independent reconstruction or an unexposed algorithm.',
        'original_program': 'work_analysis/profinite_operations/check_operations.py',
        'original_program_sha256': '0805ead364ee4066b9b48ca7665df4f673ccc9b9d14c95496a0327d07a533325',
        'H': h_certificate(), 'A4': tetrahedral_certificate(), 'free_words': word_certificate(),
        'completed_at': datetime.now(timezone.utc).isoformat(),
    }
    result['replay_program_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
