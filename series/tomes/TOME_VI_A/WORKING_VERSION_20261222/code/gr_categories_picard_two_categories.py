# Two independent counts of the homotopy types of spectra whose only homotopy groups are pi_0=M, pi_1=N, pi_2=P (finite 2-groups).
#
# (A) From the decomposition theorem of Baues and Hennes (H.-J. Baues, Homotopy type and homology, 1996, Definition 10.2.1, Theorems 10.2.9
#     and 10.4.7): the indecomposable types are the elementary Moore spaces, X(w) for the special words w, X(w,phi) for the special cyclic
#     words.  The homotopy groups pi_0, pi_1, pi_2 of these complexes are computed here from the cells.  The number of types with given
#     homotopy groups is the number of multisets of indecomposables with these groups.
# (B) From the theorem of the text: isomorphism classes of (M,N,P,s,t,u,v), s: M/2M -> N, t: N/2N -> P, u: 2-torsion of M -> P/t(N),
#     v: Ker(s) -> P/2P with 2u(x)=ts(x), v(2y)=ts(y).
#
# An argument gives the largest order (default 4).
import sys, itertools
from functools import lru_cache
from math import gcd
MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 4
INF = 0            # order 0 means an infinite cyclic group


# ---------------------------------------------------------------- abelian groups from presentations
def snf(rows, n):
    """invariant factors of Z^n / rows, as a sorted tuple of orders (0 = infinite), trivial ones left out"""
    A = [list(r) for r in rows if any(r)]
    res = []; cols = n
    while A and cols:
        piv = min(((abs(v), i, j) for i, r in enumerate(A) for j, v in enumerate(r) if v), default=None)
        if piv is None: break
        _, i, j = piv
        A[0], A[i] = A[i], A[0]
        for r in A: r[0], r[j] = r[j], r[0]
        clean = True
        for i in range(1, len(A)):
            q = A[i][0] // A[0][0]
            if q: A[i] = [a - q * b for a, b in zip(A[i], A[0])]
            if A[i][0]: clean = False
        for j in range(1, cols):
            q = A[0][j] // A[0][0]
            if q:
                for r in A: r[j] -= q * r[0]
            if A[0][j]: clean = False
        if not clean: continue
        bad = next((i for i in range(1, len(A)) if any(v % A[0][0] for v in A[i])), None)
        if bad is not None:
            A[0] = [a + b for a, b in zip(A[0], A[bad])]; continue
        res.append(abs(A[0][0])); A = [r[1:] for r in A[1:]]; A = [r for r in A if any(r)]; cols -= 1
    res = [r for r in res if r != 1] + [0] * cols
    return tuple(sorted(res))


# ---------------------------------------------------------------- words
# A word is stored as a list of edges in the order from left to right: ('xi',), ('eta',), ('eps',), ('s',n), ('r',n), ('t',n)
def basic_tail(start, budget_r, budget_s, vals):
    """all initial pieces (also the empty one) of the basic sequence xi^{s}eta_{r}xi^{s}eta_{r}... beginning with the letter `start`"""
    order = ['xi', 's', 'eta', 'r']
    out = [[]]
    def rec(cur, k, nr, ns):
        L = order[k % 4]
        if L == 'xi' or L == 'eta':
            w = cur + [(L,)]; out.append(w); rec(w, k + 1, nr, ns)
        elif L == 's':
            if ns:
                for v in vals:
                    w = cur + [('s', v)]; out.append(w); rec(w, k + 1, nr, ns - 1)
        else:
            if nr:
                for v in vals:
                    w = cur + [('r', v)]; out.append(w); rec(w, k + 1, nr - 1, ns)
    rec([], order.index(start), budget_r, budget_s)
    return out


def tuples(b):
    """(s(b), r(b)) of Definition 10.2.1 with infinity as 10**9, followed by ones"""
    BIG = 10 ** 9
    s = [e[1] for e in b if e[0] == 's']; r = [e[1] for e in b if e[0] == 'r']
    if b and b[-1][0] == 'xi': s = s + [BIG]
    if b and b[-1][0] == 'eta': r = r + [BIG]
    return s + [1] * 12, r + [1] * 12


def special_eps(minus_a, b):
    if not b and minus_a == [('r', 2), ('xi',)]: return False              # (i)   a = xi_2
    if not minus_a and b == [('s', 2), ('eta',)]: return False              # D(i)  b = ^2 eta
    if minus_a and b:
        sb, rb = tuples(b); sa, ra = tuples(minus_a)
        if sb[0] == 2:                                                      # (ii)
            if not ra[0] >= 4: return False
            left = [2 * rb[0]]; right = [ra[0]]
            for i in range(1, 8):
                left += [-sb[i], rb[i]]; right += [-sa[i - 1], ra[i]]
            if not left < right: return False
        if ra[0] == 2:                                                      # D(ii)
            if not sb[0] >= 4: return False
            left = [-sb[0]]; right = [-2 * sa[0]]
            for i in range(1, 8):
                left += [rb[i - 1], -sb[i]]; right += [ra[i], -sa[i]]
            if not left < right: return False
    return True


LEV = {'xi': (1, 3), 'eta': (0, 2), 'eps': (0, 3), 's': (2, 3), 'r': (0, 1), 't': (1, 2)}


def homotopy(edges, start_level):
    """pi_0, pi_1, pi_2 of X(w); the word is the path `edges`, whose first vertex has the level start_level"""
    lev = [start_level]
    for e in edges:
        a, b = LEV[e[0]]; lev.append(b if lev[-1] == a else a); assert {lev[-1], lev[-2]} == {a, b}, (edges, lev)
    nv = len(lev); at = {i: {} for i in range(nv)}
    for k, e in enumerate(edges):
        at[k][e[0]] = (k + 1, e[1] if len(e) > 1 else None); at[k + 1][e[0]] = (k, e[1] if len(e) > 1 else None)
    x = [i for i in range(nv) if lev[i] == 0]
    y = [i for i in range(nv) if lev[i] == 1 and 'r' not in at[i]]
    top = [i for i in range(nv) if lev[i] == 1 and 'r' in at[i]]
    c = [i for i in range(nv) if lev[i] == 2]; e3 = [i for i in range(nv) if lev[i] == 3]
    # pi_0
    idx = {v: k for k, v in enumerate(x)}
    rows = []
    for i in top:
        r = [0] * len(x); r[idx[at[i]['r'][0]]] = at[i]['r'][1]; rows.append(r)
    p0 = snf(rows, len(x))
    # pi_1: generators eta x, y
    g = {('ex', i): k for k, i in enumerate(x)}; g.update({('y', i): len(x) + k for k, i in enumerate(y)}); n = len(g); rows = []
    for i in x:
        r = [0] * n; r[g['ex', i]] = 2; rows.append(r)
    for i in c:
        r = [0] * n
        if 't' in at[i]: r[g['y', at[i]['t'][0]]] += at[i]['t'][1]
        if 'eta' in at[i]: r[g['ex', at[i]['eta'][0]]] += 1
        rows.append(r)
    p1 = snf(rows, n)
    # pi_2: generators eta^2 x, eta~ (one for each r), eta y, omega_c or z_c for the 2-cells without t
    g = {}
    for i in x: g['eex', i] = len(g)
    for i in top: g['et', i] = len(g)
    for i in y: g['ey', i] = len(g)
    for i in c:
        if 't' not in at[i]: g['c', i] = len(g)
    n = len(g); rows = []
    def row(d):
        r = [0] * n
        for k, v in d: r[g[k]] += v
        rows.append(r)
    for i in x: row([(('eex', i), 2)])
    for i in y: row([(('ey', i), 2)])
    for i in top:
        xi_, r_ = at[i]['r']; row([(('et', i), 2)] + ([(('eex', xi_), -1)] if r_ == 2 else []))
    for i in c:
        d = []
        if 't' in at[i]: d.append((('ey', at[i]['t'][0]), at[i]['t'][1]))
        if 'eta' in at[i]: d.append((('eex', at[i]['eta'][0]), 1))
        if d: row(d)
    for i in e3:
        d = []
        if 's' in at[i]:
            cc, s_ = at[i]['s']; d.append((('c', cc), s_ // 2 if 'eta' in at[cc] else s_))
        if 'xi' in at[i]:
            v = at[i]['xi'][0]; d.append(((('et', v) if v in top else ('ey', v)), 1))
        if 'eps' in at[i]: d.append((('eex', at[i]['eps'][0]), 1))
        if d: row(d)
    return p0, p1, snf(rows, n)


def rev(w): return w[::-1]


def words(nr, vals_r, vals_s, vals_t):
    """all special words with at most nr letters r on each side (values bounded), as (name, edges, start level)"""
    vals = sorted(set(vals_r) | set(vals_s)); seen = set(); out = []
    def add(name, edges, start):
        key = tuple(edges)
        if key in seen: return
        seen.add(key); out.append((name, edges, start))
    first = {'xi': 1, 's': 3, 'eta': 2, 'r': 0}
    for st in ('xi', 's', 'eta', 'r'):
        for w in basic_tail(st, nr, nr + 1, vals):
            if any(e[0] in ('xi', 'eta') for e in w): add('basic', w, first[st])
    left_t = basic_tail('eta', nr, nr + 1, vals); right_t = basic_tail('xi', nr, nr + 1, vals)
    for t in vals_t:
        for ma in left_t:
            for b in right_t:
                if not ma and not b: continue
                if sum(e[0] == 'r' for e in ma + b) > nr: continue
                a = rev(ma); edges = a + [('t', t)] + b
                lev = 2                                        # the vertex between a and t has the level 2
                for e in ma:
                    p, q = LEV[e[0]]; lev = q if lev == p else p
                add('central', edges, lev)
    left_e = basic_tail('r', nr, nr + 1, vals); right_e = basic_tail('s', nr, nr + 1, vals)
    for ma in left_e:
        for b in right_e:
            if sum(e[0] == 'r' for e in ma + b) > nr: continue
            if not special_eps(ma, b): continue
            edges = rev(ma) + [('eps',)] + b; lev = 0
            for e in ma:
                p, q = LEV[e[0]]; lev = q if lev == p else p
            add('epsilon', edges, lev)
    return out


def automorphism_classes(v):
    """number of indecomposable automorphisms of F_2^v up to conjugation: powers of irreducible polynomials f != T of degree v"""
    def irr(d):
        # number of irreducible polynomials of degree d over F_2
        def mu(k):
            m = 1; p = 2
            while k > 1:
                if k % p == 0:
                    k //= p
                    if k % p == 0: return 0
                    m = -m
                p += 1
            return m
        return sum(mu(d // e) * 2 ** e for e in range(1, d + 1) if d % e == 0) // d
    return sum(irr(d) - (1 if d == 1 else 0) for d in range(1, v + 1) if v % d == 0)


def order(G):
    n = 1
    for a in G:
        if a == 0: return None
        n *= a
    return n


def indecomposables(maxo):
    """list of (pi_0,pi_1,pi_2) of all indecomposable types with finite 2-groups of order at most maxo"""
    pw = []; q = 2
    while q <= maxo: pw.append(q); q *= 2
    nr = len(pw); L = []
    spw = pw + [2 * maxo]
    for r in pw: L.append(('Moore0 %d' % r, ((r,), (2,), (4,) if r == 2 else (2, 2))))
    for t in pw: L.append(('Moore1 %d' % t, ((), (t,), (2,))))
    for s in pw: L.append(('Moore2 %d' % s, ((), (), (s,))))
    for name, edges, st in words(nr, spw, spw, spw):
        L.append((name + ' ' + ' '.join(e[0] + (str(e[1]) if len(e) > 1 else '') for e in edges), homotopy(edges, st)))
    # cyclic words: sequences (s_i, r_i), not a proper power, up to rotation, with an automorphism of F_2^v
    for p in range(1, nr + 1):
        done = set()
        for w in itertools.product(itertools.product(pw, pw), repeat=p):
            rots = [w[i:] + w[:i] for i in range(p)]
            if min(rots) in done or len(set(rots)) < p: continue
            done.add(min(rots))
            for v in range(1, nr + 1):
                M = tuple(sorted(r for s, r in w for _ in range(v))); P = tuple(sorted(s for s, r in w for _ in range(v)))
                if order(M) <= maxo and order(P) <= maxo:
                    for k in range(automorphism_classes(v)): L.append(('cyclic %s v=%d no.%d' % (w, v, k), (M, (), P)))
    good = [(n, g) for n, g in L if all(order(x) is not None and order(x) <= maxo for x in g)]
    return good


def count_A(target, ind):
    """number of multisets of indecomposables with the given homotopy groups"""
    from collections import Counter
    T = [Counter(x) for x in target]
    def sub(a, b):
        r = Counter(a)
        for k, v in b.items():
            if r[k] < v: return None
            r[k] -= v
            if not r[k]: del r[k]
        return r
    items = [[Counter(x) for x in g] for n, g in ind]
    items = [it for it in items if all(sub(T[i], it[i]) is not None for i in range(3))]
    key = lambda t: tuple(tuple(sorted(c.elements())) for c in t)
    @lru_cache(None)
    def rec(i, k):
        if not any(k): return 1
        if i == len(items): return 0
        tot = rec(i + 1, k); cur = [Counter(x) for x in k]
        nxt = [sub(cur[j], items[i][j]) for j in range(3)]
        if all(n is not None for n in nxt): tot += rec(i, key(nxt))
        return tot
    return rec(0, key(T))


# ---------------------------------------------------------------- side (B)
def els(G): return list(itertools.product(*[range(g) for g in G]))
def add(G, x, y): return tuple((a + b) % g for a, b, g in zip(x, y, G))
def mul(G, k, x): return tuple((k * a) % g for a, g in zip(x, G))


@lru_cache(None)
def endos(G):
    """automorphisms of G as dictionaries"""
    E = els(G); z = tuple(0 for _ in G); res = []
    gens = [tuple(1 if i == j else 0 for i in range(len(G))) for j in range(len(G))]
    opts = [[b for b in E if mul(G, G[j], b) == z] for j in range(len(G))]
    for im in itertools.product(*opts):
        f = {}
        for x in E:
            r = z
            for c, b in zip(x, im): r = add(G, r, mul(G, c, b))
            f[x] = r
        if len(set(f.values())) == len(E): res.append(f)
    return res


def lin(domain, G, cosets, H, ok):
    """all homomorphisms from the subgroup `domain` of G to H modulo a subgroup (cosets: element -> representative), as dictionaries, with ok(h)"""
    z = tuple(0 for _ in G); hs = [{z: cosets[tuple(0 for _ in H)]}]; vals = sorted(set(cosets.values()))
    for g in domain:
        new = []
        for h in hs:
            if g in h: new.append(h); continue
            k = 1; x = g
            while x not in h: k += 1; x = add(G, x, g)
            for val in vals:
                if cosets[mul(H, k, val)] != h[x]: continue
                d = {}
                for a, ha in h.items():
                    p, q = a, ha
                    for _ in range(k): d[p] = q; p = add(G, p, g); q = cosets[add(H, q, val)]
                new.append(d)
        hs = new
    return [h for h in hs if ok(h)]


def count_B(M, N, P, limit=3 * 10 ** 7):
    EM, EN, EP = els(M), els(N), els(P); zM, zN, zP = (tuple(0 for _ in G) for G in (M, N, P))
    idN = {q: q for q in EN}; idP = {q: q for q in EP}
    P2 = sorted(set(mul(P, 2, q) for q in EP)); modP2 = {q: min(add(P, q, h) for h in P2) for q in EP}
    tors = [x for x in EM if mul(M, 2, x) == zM]
    S = lin(EM, M, idN, N, lambda h: all(h[mul(M, 2, x)] == zN for x in EM))
    T = lin(EN, N, idP, P, lambda h: all(h[mul(N, 2, x)] == zP for x in EN))
    AM, AN, AP = endos(M), endos(N), endos(P)
    systems = set()
    for s in S:
        ker = [x for x in EM if s[x] == zN]
        for t in T:
            tN = sorted(set(t.values())); modt = {q: min(add(P, q, h) for h in tN) for q in EP}
            U = lin(tors, M, modt, P, lambda h: all(mul(P, 2, h[x]) == t[s[x]] for x in tors))
            if not U: continue
            V = lin(ker, M, modP2, P, lambda h: all(h[mul(M, 2, y)] == modP2[t[s[y]]] for y in EM))
            for u in U:
                for v in V:
                    systems.add((tuple(s[x] for x in EM), tuple(t[x] for x in EN), tuple(u.get(x) for x in EM), tuple(v.get(x) for x in EM)))
    if len(systems) * len(AM) * len(AN) * len(AP) > limit: return None
    posM = {x: i for i, x in enumerate(EM)}; posN = {x: i for i, x in enumerate(EN)}
    invs = lambda A: [{b: a for a, b in f.items()} for f in A]
    iM, iN = invs(AM), invs(AN)
    orbits = 0; left = set(systems)
    while left:
        s, t, u, v = next(iter(left)); orbits += 1
        tN = set(t);
        for a in iM:
            pm = [posM[a[x]] for x in EM]
            for bi, b in enumerate(AN):
                ib = iN[bi]; pn = [posN[ib[x]] for x in EN]
                for c in AP:
                    t2 = tuple(c[t[i]] for i in pn); tN2 = sorted(set(t2)); modt2 = {}
                    def mt(q):
                        if q not in modt2: modt2[q] = min(add(P, q, h) for h in tN2)
                        return modt2[q]
                    left.discard((tuple(b[s[i]] for i in pm), t2, tuple(None if u[i] is None else mt(c[u[i]]) for i in pm), tuple(None if v[i] is None else modP2[c[v[i]]] for i in pm)))
    return orbits


def groups(maxo):
    res = []; n = 1
    def parts(k, m):
        if k == 0: yield (); return
        for i in range(min(k, m), 0, -1):
            for p in parts(k - i, i): yield (i,) + p
    k = 0
    while 2 ** k <= maxo:
        for p in parts(k, k): res.append(tuple(sorted(2 ** i for i in p)))
        k += 1
    return res


if __name__ == '__main__':
    ind = indecomposables(MAX); print('indecomposable types with groups of order <= %d: %d' % (MAX, len(ind)))
    G = groups(MAX); bad = 0; tested = 0; total = 0; skipped = 0
    for M in G:
        for N in G:
            for P in G:
                b = count_B(M, N, P)
                if b is None: skipped += 1; continue
                a = count_A((M, N, P), ind); tested += 1; total += b
                if a != b: bad += 1; print('DIFFERENT', M, N, P, 'words:', a, 'invariants:', b)
    print('triples of groups compared: %d, skipped (too large): %d, different: %d, number of types counted: %d' % (tested, skipped, bad, total))
    print('Z/2,Z/2,Z/2:', count_A(((2,), (2,), (2,)), ind), count_B((2,), (2,), (2,)))
