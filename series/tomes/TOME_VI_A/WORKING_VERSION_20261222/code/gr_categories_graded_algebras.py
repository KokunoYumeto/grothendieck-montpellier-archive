# Example on graded algebras (chapter on Gr-categories): the element g that exchanges the two factors of the Clifford algebra of a form with itself.
# Generators p_i = e_i (x) 1, q_i = 1 (x) e_i for i = 1,...,r, all anticommuting, with p_i^2 = q_i^2 = a_i, and g = (p_1-q_1)...(p_r-q_r).
# Checks for r = 1,2,3,4: g p_i = (-1)^r q_i g, g q_i = (-1)^r p_i g, g^2 = (-1)^(r(r-1)/2) 2^r a_1...a_r.
# Both sides are polynomials of degree at most 2 in every a_i, so it is enough to take three values for every a_i.
from itertools import product
def mult(x, y, sq):
    res = {}
    for A, c in x.items():
        for B, d in y.items():
            s = 1; L = list(A) + list(B)
            for i in range(len(L)):                       # sort, with signs
                for j in range(len(L) - 1 - i):
                    if L[j] > L[j+1]: L[j], L[j+1] = L[j+1], L[j]; s = -s
            co = c * d * s; M = []; k = 0
            while k < len(L):                             # remove squares
                if k + 1 < len(L) and L[k] == L[k+1]: co *= sq[L[k]]; k += 2
                else: M.append(L[k]); k += 1
            res[tuple(M)] = res.get(tuple(M), 0) + co
    return {k: v for k, v in res.items() if v}
for r in range(1, 5):
    e = (-1) ** r; f = (-1) ** (r * (r - 1) // 2) * 2 ** r; n = 0
    for a in product((1, 2, -3), repeat=r):
        sq = a + a; g = {(): 1}                           # p_i has the number i, q_i the number r+i
        for i in range(r): g = mult(g, {(i,): 1, (r + i,): -1}, sq)
        for i in range(r):
            assert mult(g, {(i,): 1}, sq) == mult({(r + i,): e}, g, sq); assert mult(g, {(r + i,): 1}, sq) == mult({(i,): e}, g, sq)
        p = f
        for x in a: p *= x
        assert mult(g, g, sq) == {(): p}; n += 1
    print('r = %d: g^2 = %d a_1...a_r, and the conjugation by g exchanges p_i and q_i up to the sign %d (%d systems of values)' % (r, f, e, n))
