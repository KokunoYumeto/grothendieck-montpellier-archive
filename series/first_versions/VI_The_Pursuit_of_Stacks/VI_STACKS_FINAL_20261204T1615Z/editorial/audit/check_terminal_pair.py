"""Compute normalized nerve homology over F2 for the two finite free C2-sets, opposite.

Model the arrows by their actual equivariant functions on the 2m underlying
elements. For an arrow from m to n, its backwards function nC2 -> mC2
is determined by its values on the n positive generators.
"""
from itertools import product

sizes = (1, 2)
maps = []
for m in sizes:
    for n in sizes:
        for values in product(range(2*m), repeat=n):
            underlying = tuple(value ^ shift for value in values for shift in (0,1))
            maps.append((m, n, underlying))
indices = {f:i for i,f in enumerate(maps)}
identities = {indices[m,m,tuple(range(2*m))] for m in sizes}
arrows = sorted(set(range(len(maps))) - identities)
composites = {}
for i in arrows:
    m, n, f = maps[i]
    for j in arrows:
        k, l, g = maps[j]
        if n == k:
            composites[i,j] = indices[m,l,tuple(f[t] for t in g)]

def rank(columns):
    basis = {}
    for column in columns:
        while column:
            bit = column.bit_length()-1
            if bit in basis:
                column ^= basis[bit]
            else:
                basis[bit] = column
                break
    return len(basis)

words = [(a,) for a in arrows]
first_boundary = [(1 << (maps[a][0]-1)) ^ (1 << (maps[a][1]-1)) for a in arrows]
print(0, len(sizes), 0)
print(1, len(words), rank(first_boundary))
for d in range(2,5):
    prior = {word:i for i,word in enumerate(words)}
    words = [word+(a,) for word in words for a in arrows if (word[-1],a) in composites]
    def boundaries():
        for w in words:
            b = (1 << prior[w[1:]]) ^ (1 << prior[w[:-1]])
            for i in range(len(w)-1):
                c = composites[w[i],w[i+1]]
                if c not in identities:
                    b ^= 1 << prior[w[:i]+(c,)+w[i+2:]]
            yield b
    print(d,len(words),rank(boundaries()), flush=True)
