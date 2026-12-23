# Homotopies that begin or end at the identity of the simplicial set given by an ordered simplicial complex.  A map g of the vertices is an endomorphism if it
# sends every simplex to a non-decreasing sequence in a simplex; there is a homotopy id -> g if for every simplex s and every i the sequence
# s_0,...,s_i,g(s_i),...,g(s_n) is of this kind, and similarly for g -> id.
import itertools
def check(F,n):
    S=set()
    for f in F:
        for k in range(1,len(f)+1):
            for c in itertools.combinations(sorted(f),k): S.add(c)
    def simp(seq):
        return all(a<=b for a,b in zip(seq,seq[1:])) and tuple(sorted(set(seq))) in S
    out=[]
    for g in itertools.product(range(n),repeat=n):
        if not all(simp([g[x] for x in s]) for s in S): continue
        a=all(simp(list(s[:i+1])+[g[x] for x in s[i:]]) for s in S for i in range(len(s)))
        b=all(simp([g[x] for x in s[:i+1]]+list(s[i:])) for s in S for i in range(len(s)))
        if a: out.append(('id->g',g))
        if b: out.append(('g->id',g))
    return out
print(check([(0,1,2),(0,1,3),(0,2,3),(1,2,4),(1,3,4)],5))
# contrast: the same complex with 4 placed between 1 and 2 (order 0,1,4,2,3)
print(len(check([(0,1,3),(0,1,4),(0,3,4),(1,2,3),(1,2,4)],5)))
