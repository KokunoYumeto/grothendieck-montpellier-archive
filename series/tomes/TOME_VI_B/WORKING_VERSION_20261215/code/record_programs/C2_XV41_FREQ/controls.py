"""Finite controls for lem:xv-intrinsic-cones and cor:xv-intrinsic-vp-right.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI_C2, 2026-12-11.
Uses the normalized nerve through dimension three. No dependence on theorem data.
"""
from collections import Counter
from functools import lru_cache
from math import gcd


class FiniteCategory:
    def __init__(self, order, index, old_cone=True, extra_terminal=False):
        # x has automorphism group Z/order. The arrows x -> u form Z/index
        # with its right action. There is one arrow x -> t if old_cone.
        assert order % index == 0
        self.order, self.index = order, index
        self.objects = ['x', 'u'] + (['t'] if old_cone else [])
        self.arrows = [('x', 'x', g) for g in range(1, order)]
        self.arrows += [('x', 'u', h) for h in range(index)]
        if old_cone:
            self.arrows.append(('x', 't', 0))
        if extra_terminal:
            self.arrows += [(v, 'e', 0) for v in self.objects]
            self.objects.append('e')
        self.strings = {1: [(a,) for a in self.arrows]}
        for k in [2, 3]:
            self.strings[k] = [w+(a,) for w in self.strings[k-1]
                               for a in self.arrows if w[-1][1] == a[0]]
        self.boundaries = {k:[self.boundary(w) for w in self.strings[k]] for k in range(1,4)}

    def mul(self, a, b):
        assert a[1] == b[0]
        if b[1] == 'e' or b[1] == 't':
            return a[0], b[1], 0
        n = self.order if b[1] == 'x' else self.index
        return a[0], b[1], (a[2]+b[2]) % n

    def boundary(self, w):
        b = Counter()
        if len(w) == 1:
            b[w[0][1]] += 1
            b[w[0][0]] -= 1
            return b
        b[w[1:]] += 1
        b[w[:-1]] += (-1)**len(w)
        for j in range(len(w)-1):
            m = self.mul(w[j], w[j+1])
            if m[0] == m[1] and m[2] == 0:
                continue
            b[w[:j]+(m,)+w[j+2:]] += (-1)**(j+1)
        return b

    def check_complex(self):
        for k in [2, 3]:
            low = dict(zip(self.strings[k-1],self.boundaries[k-1]))
            for col in self.boundaries[k]:
                twice = Counter()
                for a, x in col.items():
                    for b, y in low[a].items():
                        twice[b] += x*y
                assert not any(twice.values())

    def homology(self, p):
        r = [0]+[rank(self.boundaries[k],p) for k in [1,2,3]]
        sizes = [len(self.objects)] + [len(self.strings[k]) for k in (1,2)]
        return tuple(sizes[k]-r[k]-r[k+1] for k in range(3))

    def check_class(self, p, multiplier):
        # A character of Z/order, evaluated on a chain ending at the second tip.
        assert self.order % p == 0 and self.index == 1
        values = {(a,b): (a[2]*multiplier if b[1]=='u' else 0) % p
                  for a,b in self.strings[2]}
        assert all(sum(values[w]*c for w,c in col.items()) % p == 0
                   for col in self.boundaries[3])
        coboundaries = [dict(zip(self.strings[2],
                             (z.get(a,0) for z in self.boundaries[2])))
                        for a in self.strings[1]]
        return rank(coboundaries+[values],p)>rank(coboundaries,p)


def rank(vectors, p):
    pivots = {}
    for vec in vectors:
        v = {x:y % p for x,y in vec.items() if y % p}
        while v:
            x = min(v.keys())
            if x not in pivots:
                inv = pow(v[x],-1,p)
                pivots[x] = {a:b*inv % p for a,b in v.items()}
                break
            c = v[x]
            for a,b in pivots[x].items():
                v[a] = (v.get(a,0)-c*b) % p
                if not v[a]:
                    del v[a]
    return len(pivots)


@lru_cache(None)
def category(m, index, old=True, terminal=False):
    c = FiniteCategory(m,index,old,terminal)
    c.check_complex()
    return c


def run():
    checks = Counter()
    coeffs = [2,3,5]
    # Every homomorphism C_n -> C_m, determined by image k of generator.
    # Orbit count = index of its image. Stabilizer has order m/index.
    for n in range(1,7):
        for m in range(1,7):
            for k in range(m):
                if n*k % m:
                    continue
                d = gcd(k,m)
                c = category(m,d)
                for p in coeffs:
                    expected = (1,0,int((m//d)%p==0))
                    assert c.homology(p) == expected
                    if n % p:
                        assert expected[2]==0
                    checks['pushout dimensions']+=1
                    if d==m:
                        checks['trivial actions']+=1
                    if m//d<n:
                        checks['nonfaithful actions']+=1
                    if n%p==0 and expected[2]==0:
                        checks['a weak change with a nonweak original']+=1
    for n in range(1,7):
        d = category(n,1)
        q = category(n,1,True,True)
        for p in coeffs:
            assert q.homology(p)==(1,0,0)
            assert d.homology(p)==(1,0,int(n%p==0))
            checks['right cone and fibre']+=1
            if n%p==0:
                for k in range(n):
                    nonzero = d.check_class(p,k)
                    assert nonzero == bool(k%p)
                    checks['character nonzero' if nonzero else 'character zero']+=1
    # Forgetting the old cone in the identity-action test leaves a single cone.
    # Its H^2 is zero even when the double cone carries a nonzero character.
    for p in coeffs:
        assert category(p,1,False).homology(p)==(1,0,0)
        assert category(p,1).homology(p)==(1,0,1)
        checks['omitted old cone changes the result']+=1
    for what,n in sorted(checks.items()):
        print(f'{what}\t{n}')
    print('All finite checks passed. They test the cone formulas, not large-cardinal claims.')


if __name__=='__main__':
    run()
