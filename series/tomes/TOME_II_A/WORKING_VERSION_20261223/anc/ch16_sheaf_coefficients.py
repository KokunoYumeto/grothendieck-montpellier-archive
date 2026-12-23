# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 16: lem-ch16-flasque, thm-ch16-sheaf: horns, boundaries and cohomology for modules on six small simplicial sets over F_2 and F_3, for which cochains compute cohomology exactly when all horns can be filled.
# Written by Claude Opus 5.6 (Anthropic) at effort max, 23 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch16_sheaf_coefficients.py    Needs: numpy
# Lemma 16.13 and Theorem 16.14 (coefficients in a sheaf on the category of simplices; cote 136, scans 58-64), tested over F_2, F_3.
# A k-module F on a simplicial set X is stored by the matrices of its restriction maps. X runs through six small simplicial sets.
# F is first one of the modules for which the theorem says that cochains compute cohomology (constant, locally constant, induced by
# a simplicial module, injective), then a random module. Tested for each F and each simplex s of X, of dimension m <= 3:
#   - F(s) -> F(horn) is onto for all horns if and only if (E^0 x F)(s) -> (E^0 x F)(boundary) is onto; and if the horns of
#     dimension <= m can be filled, the same map is onto for E^1 x F;
#   - (m <= 2) if Y is two copies of s glued along a horn, H^1(Y,F) has the dimension of the cokernel of F(s) -> F(horn), while
#     the cochains C(Y,F) have H^1 = 0: so the comparison fails exactly when the horn cannot be filled;
#   - if all horns of dimension <= 3 can be filled, the map H^q(C(Y,F)) -> H^q(Y,F) is bijective for q = 0, 1, 2 on random Y over X
#     of dimension <= 2.
# H^q(Y,F) is computed from the bar complex of the finite category of nondegenerate simplices of Y. A violation stops the program.
# usage: python ch16_sheaf_coefficients.py [seed] [number of random modules]    (default 1 40, about 45 seconds)
# Claude Opus 5.6 (Anthropic) at effort max, 23 December 2026.
import itertools, random, sys, time
import numpy as np

# ---------------------------------------------------------------- linear algebra mod p
class LA:
    def __init__(self, p): self.p = p
    def red(self, A): return np.asarray(A, dtype=np.int64) % self.p
    def rref(self, A):
        p = self.p; A = self.red(A).copy()
        if A.ndim != 2: raise ValueError
        r = 0; piv = []
        rows, cols = A.shape
        for c in range(cols):
            if r >= rows: break
            nz = np.nonzero(A[r:, c])[0]
            if len(nz) == 0: continue
            k = r + nz[0]
            if k != r: A[[r, k]] = A[[k, r]]
            A[r] = (A[r] * pow(int(A[r, c]), -1, p)) % p
            others = np.nonzero(A[:, c])[0]
            others = others[others != r]
            if len(others):
                A[others] = (A[others] - np.outer(A[others, c], A[r])) % p
            piv.append(c); r += 1
        return A[:r], piv
    def rank(self, A):
        A = self.red(A)
        if A.size == 0: return 0
        return len(self.rref(A)[1])
    def kernel(self, A):
        """columns = basis of {x : A x = 0}"""
        A = self.red(A); n = A.shape[1]
        if A.shape[0] == 0 or n == 0: return np.eye(n, dtype=np.int64)
        R, piv = self.rref(A)
        free = [c for c in range(n) if c not in set(piv)]
        K = np.zeros((n, len(free)), dtype=np.int64)
        for j, f in enumerate(free):
            K[f, j] = 1
            for i, c in enumerate(piv): K[c, j] = (-R[i, f]) % self.p
        return K
    def colbasis(self, A):
        A = self.red(A)
        if A.shape[1] == 0 or A.shape[0] == 0: return np.zeros((A.shape[0], 0), dtype=np.int64)
        _, piv = self.rref(A)
        return A[:, piv]
    def solve(self, A, B):
        """X with A X = B, A of full column rank; checks consistency"""
        A = self.red(A); B = self.red(B)
        n = A.shape[1]
        if n == 0:
            assert not B.any(); return np.zeros((0, B.shape[1]), dtype=np.int64)
        R, piv = self.rref(np.hstack([A, B]))
        assert piv[:n] == list(range(n)) and (len(piv) == n), "inconsistent"
        return R[:n, n:]

# ---------------------------------------------------------------- monotone maps
_mono = {}
def mono(n, m):
    """all monotone maps [n] -> [m] as tuples"""
    if (n, m) not in _mono:
        _mono[(n, m)] = list(itertools.combinations_with_replacement(range(m + 1), n + 1))
    return _mono[(n, m)]
def comp(a, b): return tuple(a[i] for i in b)           # a o b
def faceinc(m, T): return tuple(T)                       # injective map with image T
def d(m, i): return tuple(j for j in range(m + 1) if j != i)   # i-th coface [m-1] -> [m]
def subsets(m):
    for r in range(1, m + 2):
        for T in itertools.combinations(range(m + 1), r): yield T

# ---------------------------------------------------------------- base simplicial sets
class Base:
    def __init__(self, maximal, nf=None, name=''):
        self.maximal = [tuple(sorted(t)) for t in maximal]
        self.nf = nf or (lambda s: s); self.name = name
        self.N = max([max(t) for t in self.maximal], default=-1)
        self._s = {}
    def simplices(self, m):
        if m not in self._s:
            out = set()
            for t in self.maximal:
                for a in mono(m, len(t) - 1): out.add(self.nf(comp(t, a)))
            self._s[m] = sorted(out)
        return self._s[m]
    def pull(self, s, a): return self.nf(comp(s, a))

def circle():     # one vertex, one edge
    return Base([(0, 1)], nf=lambda s: s if s[0] != s[-1] else (0,) * len(s), name='S1')
def sphere2():    # Delta[2]/boundary
    return Base([(0, 1, 2)], nf=lambda s: s if len(set(s)) == 3 else (0,) * len(s), name='S2')

# ---------------------------------------------------------------- modules
class Mod:
    def __init__(self, X, la): self.X, self.la, self._d, self._m = X, la, {}, {}
    def dim(self, s):
        if s not in self._d: self._d[s] = self._dim(s)
        return self._d[s]
    def mat(self, s, a):
        if (s, a) not in self._m: self._m[(s, a)] = self.la.red(self._mat(s, a))
        return self._m[(s, a)]
    def check_functor(self, D, trials, rng):
        X = self.X
        for _ in range(trials):
            m = rng.randint(0, D); s = rng.choice(X.simplices(m))
            a = rng.choice(mono(rng.randint(0, D), m)); b = rng.choice(mono(rng.randint(0, D), len(a) - 1))
            sa = X.pull(s, a)
            assert ((self.mat(sa, b) @ self.mat(s, a) - self.mat(s, comp(a, b))) % self.la.p == 0).all()
            assert (self.mat(s, tuple(range(m + 1))) == np.eye(self.dim(s), dtype=np.int64)).all()

class Rep(Mod):
    """direct sum of representables k[s0] : value at t = free on { a : s0 a = t }"""
    def __init__(self, X, la, gens): super().__init__(X, la); self.gens = gens; self._b = {}
    def basis(self, t):
        if t not in self._b:
            self._b[t] = [(g, a) for g, s0 in enumerate(self.gens) for a in mono(len(t) - 1, len(s0) - 1) if self.X.pull(s0, a) == t]
        return self._b[t]
    def _dim(self, t): return len(self.basis(t))
    def _mat(self, t, b):
        tb = self.X.pull(t, b); idx = {x: i for i, x in enumerate(self.basis(tb))}
        M = np.zeros((len(idx), self.dim(t)), dtype=np.int64)
        for j, (g, a) in enumerate(self.basis(t)): M[idx[(g, comp(a, b))], j] = 1
        return M

class Inj(Mod):
    """direct product of the injectives: value at t = functions on { a : s0 -> t, t a = s0 }"""
    def __init__(self, X, la, gens): super().__init__(X, la); self.gens = gens; self._b = {}
    def basis(self, t):
        if t not in self._b:
            self._b[t] = [(g, a) for g, s0 in enumerate(self.gens) for a in mono(len(s0) - 1, len(t) - 1) if self.X.pull(t, a) == s0]
        return self._b[t]
    def _dim(self, t): return len(self.basis(t))
    def _mat(self, t, b):
        tb = self.X.pull(t, b); idx = {x: i for i, x in enumerate(self.basis(t))}
        M = np.zeros((self.dim(tb), len(idx)), dtype=np.int64)
        for i, (g, a) in enumerate(self.basis(tb)): M[i, idx[(g, comp(b, a))]] = 1      # (b^*f)(a) = f(b a)
        return M

class Induced(Mod):
    """A x X for a module A over the point; A given as a Mod on the point"""
    def __init__(self, X, la, A): super().__init__(X, la); self.A = A
    def _dim(self, s): return self.A.dim((0,) * len(s))
    def _mat(self, s, a): return self.A.mat((0,) * len(s), a)

class Sum(Mod):
    def __init__(self, F, G): super().__init__(F.X, F.la); self.F, self.G = F, G
    def _dim(self, s): return self.F.dim(s) + self.G.dim(s)
    def _mat(self, s, a):
        A, B = self.F.mat(s, a), self.G.mat(s, a)
        M = np.zeros((A.shape[0] + B.shape[0], A.shape[1] + B.shape[1]), dtype=np.int64)
        M[:A.shape[0], :A.shape[1]] = A; M[A.shape[0]:, A.shape[1]:] = B
        return M

class Sub(Mod):
    """submodule given by a function s -> matrix whose columns span it (closed under restriction)"""
    def __init__(self, G, span): super().__init__(G.X, G.la); self.G = G; self.span = span; self._c = {}
    def B(self, s):
        if s not in self._c: self._c[s] = self.la.colbasis(self.span(s))
        return self._c[s]
    def _dim(self, s): return self.B(s).shape[1]
    def _mat(self, s, a): return self.la.solve(self.B(self.X.pull(s, a)), self.G.mat(s, a) @ self.B(s))

class Quot(Mod):
    def __init__(self, G, S): super().__init__(G.X, G.la); self.G, self.S = G, S; self._pi = {}
    def pi(self, s):
        """projection G(s) -> G(s)/S(s) and a section"""
        if s not in self._pi:
            n = self.G.dim(s); B = self.S.B(s); r = B.shape[1]
            full = np.hstack([B, np.eye(n, dtype=np.int64)])
            _, piv = self.la.rref(full) if n else (None, [])
            C = full[:, piv] if n else np.zeros((0, 0), dtype=np.int64)
            inv = self.la.solve(C, np.eye(n, dtype=np.int64)) if n else C
            self._pi[s] = (inv[r:, :], C[:, r:])
        return self._pi[s]
    def _dim(self, s): return self.pi(s)[0].shape[0]
    def _mat(self, s, a): return self.pi(self.X.pull(s, a))[0] @ self.G.mat(s, a) @ self.pi(s)[1]

def generated(G, gens):
    """gens: list of (simplex s0, vector in G(s0))"""
    def span(t):
        cols = [G.mat(s0, a) @ v for s0, v in gens for a in mono(len(t) - 1, len(s0) - 1) if G.X.pull(s0, a) == t]
        return np.array(cols, dtype=np.int64).T if cols else np.zeros((G.dim(t), 0), dtype=np.int64)
    return Sub(G, span)
def cogenerated(G, funs):
    """funs: list of (simplex s0, row vector on G(s0)); largest submodule killed by them"""
    def span(t):
        rows = [f @ G.mat(t, a) for s0, f in funs for a in mono(len(s0) - 1, len(t) - 1) if G.X.pull(t, a) == s0]
        A = np.array(rows, dtype=np.int64) if rows else np.zeros((0, G.dim(t)), dtype=np.int64)
        return G.la.kernel(A)
    return Sub(G, span)

class ByImage(Mod):
    """F(s) = 1-dimensional on the simplices satisfying a predicate, with given scalars; used for hand-made examples"""
    def __init__(self, X, la, dimf, matf): super().__init__(X, la); self._df, self._mf = dimf, matf
    def _dim(self, s): return self._df(s)
    def _mat(self, s, a): return self._mf(s, a)

# ---------------------------------------------------------------- sections over a family of faces of Delta[m] over s
def sections(F, s, faces, n=None):
    """kernel description of Gamma(A, s^*F) (n None) or Gamma(A, s^*(E^n x F)); A = list of faces T (tuples) closed under faces.
    Unknowns: u_T(g) in F(s|T), g: [n] -> T.  Constraints: restriction to every facet.  Returns (offsets, total, constraint matrix)."""
    X = F.X; off = {}; tot = 0
    for T in faces:
        labels = [None] if n is None else mono(n, len(T) - 1)
        for g in labels:
            off[(T, g)] = tot; tot += F.dim(X.pull(s, T))
    rows = []
    fs = set(faces)
    for T in faces:
        if len(T) == 1: continue
        sT = X.pull(s, T)
        for i in range(len(T)):
            di = d(len(T) - 1, i); T1 = comp(T, di); assert T1 in fs
            R = F.mat(sT, di)
            labels = [None] if n is None else mono(n, len(T1) - 1)
            for g1 in labels:
                g = None if n is None else comp(di, g1)
                M = np.zeros((R.shape[0], tot), dtype=np.int64)
                M[:, off[(T, g)]:off[(T, g)] + R.shape[1]] += R
                o1 = off[(T1, g1)]
                M[:, o1:o1 + R.shape[0]] -= np.eye(R.shape[0], dtype=np.int64)
                rows.append(M)
    A = np.vstack(rows) if rows else np.zeros((0, tot), dtype=np.int64)
    return off, tot, A

def restriction_onto(F, s, faces, n=None):
    """is F(s) -> Gamma(A,s^*F), resp. (E^n x F)(s) -> Gamma(A,s^*(E^n x F)), onto?  returns the dimension of the cokernel"""
    la, X = F.la, F.X; m = len(s) - 1
    off, tot, A = sections(F, s, faces, n)
    dimsec = tot - la.rank(A) if tot else 0
    labels = [None] if n is None else mono(n, m)
    q = F.dim(s)
    R = np.zeros((tot, q * len(labels)), dtype=np.int64)
    for T in faces:
        M = F.mat(s, T)
        for g1 in ([None] if n is None else mono(n, len(T) - 1)):
            j = 0 if n is None else labels.index(comp(T, g1))
            R[off[(T, g1)]:off[(T, g1)] + M.shape[0], j * q:(j + 1) * q] += M
    assert not ((A @ R) % la.p).any()
    return dimsec - la.rank(R)

def horn(m, i): return [T for T in subsets(m) if not set(range(m + 1)) - {i} <= set(T)]
def boundary(m): return [T for T in subsets(m) if len(T) <= m]

# ---------------------------------------------------------------- Delta-sets Y over X and their cohomology
class DSet:
    """nondegenerate simplices: self.s[p] = list of (faces tuple, image in X)"""
    def __init__(self, X): self.X = X; self.obj = []; self.faces = {}; self.img = {}; self.dimn = {}
    def add(self, name, dim, faces, img): self.obj.append(name); self.dimn[name] = dim; self.faces[name] = faces; self.img[name] = img
    def restrict(self, y, T):
        """face of y with vertex set T"""
        m = self.dimn[y]; T = tuple(T)
        if len(T) == m + 1: return y
        j = max(k for k in range(m + 1) if k not in T)
        return self.restrict(self.faces[y][j], tuple(t if t < j else t - 1 for t in T))
    def arrows(self):
        """non-identity injective maps y' -> y as (y', y, T)"""
        return [(self.restrict(y, T), y, T) for y in self.obj for T in subsets(self.dimn[y]) if len(T) <= self.dimn[y]]

def glue_two(F_X, s, faces):
    """two copies of Delta[m] over s glued along the subcomplex 'faces'"""
    X = F_X; Y = DSet(X); m = len(s) - 1; A = set(faces)
    name = lambda c, T: ('*',) + T if T in A else (c,) + T
    for T in subsets(m):
        for c in 'ab':
            nm = name(c, T)
            if nm in Y.dimn: continue
            fc = tuple(name(c, comp(T, d(len(T) - 1, i))) for i in range(len(T))) if len(T) > 1 else ()
            Y.add(nm, len(T) - 1, fc, X.pull(s, T))
    return Y

def random_dset(X, D, rng, cells):
    """random Delta-set over X: attach random cells of dimension <= D whose boundary already exists"""
    Y = DSet(X); cnt = 0
    for v in X.simplices(0):
        for _ in range(rng.randint(1, 2)): Y.add(('v', cnt), 0, (), v); cnt += 1
    for _ in range(cells):
        p = rng.randint(1, D); s = rng.choice(X.simplices(p))
        # choose a random compatible boundary by building faces one after the other
        def build(sig, tries=0):
            """return a simplex of Y over sig, possibly new"""
            q = len(sig) - 1
            old = [y for y in Y.obj if Y.dimn[y] == q and Y.img[y] == sig]
            if q == 0: return rng.choice(old)
            if old and rng.random() < 0.5: return rng.choice(old)
            # free simplex: pick an ordered list of vertices and fill skeleton greedily
            return None
        verts = [rng.choice([y for y in Y.obj if Y.dimn[y] == 0 and Y.img[y] == X.pull(s, (i,))]) for i in range(p + 1)]
        chosen = {(i,): verts[i] for i in range(p + 1)}
        new = []
        for T in subsets(p):
            if len(T) == 1: continue
            fc = tuple(chosen[comp(T, d(len(T) - 1, i))] for i in range(len(T))); im = X.pull(s, T)
            old = [y for y in Y.obj if Y.dimn[y] == len(T) - 1 and Y.faces[y] == fc and Y.img[y] == im]
            if old and (len(T) <= p and rng.random() < 0.8): chosen[T] = rng.choice(old)
            else:
                nm = ('c', cnt); cnt += 1; Y.add(nm, len(T) - 1, fc, im); chosen[T] = nm
    return Y

class Cx:
    """cohomology of Y with coefficients in F and in E^n x F, by the bar complex of the finite category of nondegenerate simplices"""
    def __init__(self, Y, F, Q):
        self.Y, self.F, self.Q, self.la = Y, F, Q, F.la
        arr = Y.arrows(); by = {}
        for (y1, y, T) in arr: by.setdefault(y1, []).append((y, T))
        self.ch = [[(y,) for y in Y.obj]]          # chains y0 -T1-> y1 -T2-> ... stored as (y0, T1, y1, T2, y2 ...)
        for q in range(1, Q + 2):
            self.ch.append([c + (T, y) for c in self.ch[-1] for (y, T) in by.get(c[-1], [])])
    def Fd(self, y): return self.F.dim(self.Y.img[y])
    def layout(self, p, n):
        off = {}; tot = 0
        for c in self.ch[p]:
            L = 1 if n is None else len(mono(n, self.Y.dimn[c[0]]))
            off[c] = tot; tot += L * self.Fd(c[0])
        return off, tot
    def dh(self, p, n):
        """D^{p,n} -> D^{p+1,n}"""
        o0, t0 = self.layout(p, n); o1, t1 = self.layout(p + 1, n)
        M = np.zeros((t1, t0), dtype=np.int64)
        for c in self.ch[p + 1]:
            y0, T, y1 = c[0], c[1], c[2]; e = self.Fd(y0)
            R = self.F.mat(self.Y.img[y1], T)
            labs = [None] if n is None else mono(n, self.Y.dimn[y0])
            big = [None] if n is None else mono(n, self.Y.dimn[y1])
            pos = {g: i for i, g in enumerate(big)}
            for i, g in enumerate(labs):
                r = o1[c] + i * e
                j = 0 if n is None else pos[comp(T, g)]
                cc = c[2:]
                M[r:r + e, o0[cc] + j * R.shape[1]:o0[cc] + (j + 1) * R.shape[1]] += R
                for k in range(1, p + 2):       # drop y_k
                    if k == p + 1: cc = c[:-2]
                    else:
                        T1, yk, T2 = c[2 * k - 1], c[2 * k], c[2 * k + 1]
                        cc = c[:2 * k - 1] + (comp(T2, T1),) + c[2 * k + 2:]
                    a = o0[cc] + i * e
                    M[r:r + e, a:a + e] += (-1) ** k * np.eye(e, dtype=np.int64)
        return M % self.la.p
    def dv(self, p, n):
        """D^{p,n} -> D^{p,n+1}, the cochain differential of the standard simplices"""
        o0, t0 = self.layout(p, n); o1, t1 = self.layout(p, n + 1)
        M = np.zeros((t1, t0), dtype=np.int64)
        for c in self.ch[p]:
            m = self.Y.dimn[c[0]]; e = self.Fd(c[0]); pos = {g: i for i, g in enumerate(mono(n, m))}
            for i, g in enumerate(mono(n + 1, m)):
                for k in range(n + 2):
                    j = pos[g[:k] + g[k + 1:]]
                    M[o1[c] + i * e:o1[c] + (i + 1) * e, o0[c] + j * e:o0[c] + (j + 1) * e] += (-1) ** k * np.eye(e, dtype=np.int64)
        return M % self.la.p
    def H_derived(self, n=None):
        """dimensions of H^q(Y,F) (n None) or H^q(Y,E^n x F), q <= Q"""
        out = []; prev = 0
        for q in range(self.Q + 1):
            dq = self.dh(q, n); r = self.la.rank(dq); out.append(dq.shape[1] - r - prev); prev = r
        return out
    def compare(self):
        """(dim H^q(C(Y,F)), dim H^q(Tot), rank of H^q(C) -> H^q(Tot)) for q <= Q"""
        la, Q, p_ = self.la, self.Q, self.la.p
        lay = {(p, n): self.layout(p, n)[1] for p in range(Q + 2) for n in range(Q + 2 - p)}
        offs = []
        for q in range(Q + 2):
            o = {}; t = 0
            for p in range(q + 1): o[p] = t; t += lay[(p, q - p)]
            offs.append((o, t))
        DT = []
        for q in range(Q + 1):
            o0, t0 = offs[q]; o1, t1 = offs[q + 1]
            M = np.zeros((t1, t0), dtype=np.int64)
            for p in range(q + 1):
                n = q - p; A = self.dh(p, n); B = self.dv(p, n)
                M[o1[p + 1]:o1[p + 1] + A.shape[0], o0[p]:o0[p] + A.shape[1]] += A
                M[o1[p]:o1[p] + B.shape[0], o0[p]:o0[p] + B.shape[1]] += (-1) ** p * B
            DT.append(M % p_)
        for q in range(Q): assert not ((DT[q + 1] @ DT[q]) % p_).any()
        C = [la.kernel(self.dh(0, n)) for n in range(Q + 2)]      # C^n(Y,F) inside D^{0,n}
        res = []; rkprev = 0; rkTprev = 0
        for q in range(Q + 1):
            dC = (self.dv(0, q) @ C[q]) % p_
            Z = (C[q] @ la.kernel(dC)) % p_                       # cocycles
            rk = la.rank(dC); hC = C[q].shape[1] - rk - rkprev; rkprev = rk
            rT = la.rank(DT[q]); hT = DT[q].shape[1] - rT - rkTprev; rkTprev = rT
            emb = np.zeros((offs[q][1], Z.shape[1]), dtype=np.int64); emb[:Z.shape[0]] = Z
            assert not ((DT[q] @ emb) % p_).any()
            Bd = DT[q - 1] if q else np.zeros((offs[0][1], 0), dtype=np.int64)
            rank_map = la.rank(np.hstack([Bd, emb])) - (la.rank(Bd) if q else 0)
            res.append((hC, hT, rank_map))
        return res

# ---------------------------------------------------------------- the tests
def local_system_circle(X, la, A):
    """F(s)=k^r, transport A along the edge; value read at the first vertex"""
    A = la.red(A); r = A.shape[0]; I = np.eye(r, dtype=np.int64)
    return ByImage(X, la, lambda s: r, lambda s, a: A if (s[0] != s[a[0]]) else I)

def constant(X, la, r): return ByImage(X, la, lambda s: r, lambda s, a: np.eye(r, dtype=np.int64))

def random_vec(la, n, rng): return np.array([rng.randrange(la.p) for _ in range(n)], dtype=np.int64)

def random_module(X, la, rng, point):
    """a random module, by one of several constructions"""
    kind = rng.choice(['quot', 'cogen', 'gen', 'quotind', 'subind', 'mixed'])
    simp = lambda D: (lambda m: rng.choice(X.simplices(m)))(rng.randint(0, D))
    if kind == 'quot':
        G = Rep(X, la, [simp(2) for _ in range(rng.randint(1, 2))])
        gens = []
        for _ in range(rng.randint(1, 2)):
            s0 = simp(2)
            if G.dim(s0): gens.append((s0, random_vec(la, G.dim(s0), rng)))
        return kind, Quot(G, generated(G, gens))
    if kind in ('cogen', 'gen'):
        G = Inj(X, la, [simp(2) for _ in range(rng.randint(1, 2))])
        items = []
        for _ in range(rng.randint(1, 2)):
            s0 = simp(2)
            if G.dim(s0): items.append((s0, random_vec(la, G.dim(s0), rng)))
        return kind, (cogenerated if kind == 'cogen' else generated)(G, items)
    pt = Base([(0,)], name='pt')
    A = rng.choice([Rep(pt, la, [(0,)]), Rep(pt, la, [(0, 0)]), Inj(pt, la, [(0,)]), Inj(pt, la, [(0, 0)])])
    G = Induced(X, la, A)
    items = []
    for _ in range(rng.randint(1, 2)):
        s0 = simp(2)
        if G.dim(s0): items.append((s0, random_vec(la, G.dim(s0), rng)))
    if kind == 'quotind': return kind, Quot(G, generated(G, items))
    if kind == 'subind': return kind, cogenerated(G, items)
    S = generated(G, items); return kind, Sum(S, Quot(G, S))

def test_module(F, D, nmax, rng, name, stats, Wdim=2, verbose=False):
    X = F.X
    F.check_functor(min(D, 3), 30, rng)
    kan_upto = {0: True}
    allkan = True; badhorn = []
    for m in range(1, D + 1):
        level = True
        for s in X.simplices(m):
            hc = [restriction_onto(F, s, horn(m, i)) for i in range(m + 1)]
            b0 = restriction_onto(F, s, boundary(m), 0)
            # condition 1 for n=0 at s <=> all horns over s
            assert (b0 == 0) == (not any(hc)), (name, s, hc, b0)
            stats['s'] += 1
            if any(hc): level = False; badhorn.append((s, hc))
        kan_upto[m] = kan_upto[m - 1] and level
        if kan_upto[m]:      # horns up to dimension m filled: then E^n x F must extend from boundaries in dimension m, all n
            for s in X.simplices(m):
                for n in range(1, nmax + 1):
                    assert restriction_onto(F, s, boundary(m), n) == 0, (name, s, n)
                    stats['En'] += 1
    # condition 2 on doubles along horns
    for m in range(1, Wdim + 1):
        for s in X.simplices(m):
            for i in range(m + 1):
                W = glue_two(X, s, horn(m, i)); c = Cx(W, F, 1)
                cok = restriction_onto(F, s, horn(m, i))
                r = c.compare(); hd = c.H_derived()
                assert [t[1] for t in r] == hd                       # E x F is a resolution of F
                assert r[1][1] == cok and r[1][0] == 0 and r[1][2] == 0, (name, s, i, r, cok)
                assert r[0][0] == r[0][1] == r[0][2]
                stats['W'] += 1
    return kan_upto, badhorn

def test_random_Y(F, D, Q, rng, stats, name, ntest):
    """F fills horns up to dimension D: then H^q(C(Y,F)) = H^q(Y,F) for Y of dimension <= D, all q <= Q"""
    for _ in range(ntest):
        Y = random_dset(F.X, D, rng, rng.randint(1, 4))
        if len(Y.obj) > 22: continue
        c = Cx(Y, F, Q); r = c.compare()
        assert [t[1] for t in r] == c.H_derived(), name
        for q, (a, b, rk) in enumerate(r): assert a == b == rk, (name, q, r)
        for n in range(0, 2): assert not any(c.H_derived(n)[1:]), (name, 'E^n x F not acyclic')
        stats['Y'] += 1; stats['Yq'] = stats.get('Yq', 0) + sum(1 for q in range(1, Q + 1) if r[q][0])

if __name__ == '__main__':
    seed, N = (int(x) for x in (sys.argv[1:] + ['1', '40'][len(sys.argv) - 1:])[:2])
    rng = random.Random(seed); t0 = time.time()
    bases = [Base([(0, 1)], name='D1'), Base([(0, 1, 2)], name='D2'), circle(), Base([(0, 1), (1, 2)], name='path'),
             Base([(0, 1), (0, 2), (1, 2)], name='bdD2'), sphere2()]
    stats = {'s': 0, 'En': 0, 'W': 0, 'Y': 0}; kinds = {}
    # fixed examples
    for p in (2, 3):
        la = LA(p); pt = Base([(0,)])
        for X in bases:
            D = 3
            fixed = [('const', constant(X, la, 1)), ('ind D[1]', Induced(X, la, Rep(pt, la, [(0, 0)]))),
                     ('ind dual', Induced(X, la, Inj(pt, la, [(0, 0)]))), ('inj', Inj(X, la, [X.simplices(1)[-1]])), ('inj v', Inj(X, la, [X.simplices(0)[0]]))]
            if X.name == 'S1': fixed.append(('loc', local_system_circle(X, la, [[1, 1], [0, 1]])))
            for nm, F in fixed:
                k, bad = test_module(F, D, 1, rng, X.name + ':' + nm, stats)
                assert k[D], (X.name, nm, bad[:3])
                test_random_Y(F, 2, 2, rng, stats, X.name + ':' + nm, 2)
    print('fixed (locally constant, induced, injective): all horns filled, condition 2 holds', stats, round(time.time() - t0, 1)); sys.stdout.flush()
    nk = nn = 0; onto_not_kan = []
    for t in range(N):
        la = LA(rng.choice([2, 3])); X = rng.choice(bases)
        kind, F = random_module(X, la, rng, None)
        D = 3
        if max(F.dim(s) for m in range(D + 1) for s in X.simplices(m)) > 12: continue
        k, bad = test_module(F, D, 1, rng, X.name + ':' + kind, stats)
        zero = all(F.dim(s) == 0 for m in range(D + 1) for s in X.simplices(m))
        key = (kind, 'zero' if zero else ('horns filled up to dim 3' if k[D] else 'not Kan'))
        kinds[key] = kinds.get(key, 0) + 1
        if k[D] and not zero: test_random_Y(F, 2, 2, rng, stats, X.name + ':' + kind, 2); nk += 1
        if not k[D]:
            nn += 1
            if k[1]: onto_not_kan.append((X.name, kind, la.p, bad[0]))
    print('random modules:', kinds); print('tests', stats, 'seconds', round(time.time() - t0, 1))
    print('one-dimensional horns filled but not Kan:', len(onto_not_kan), onto_not_kan[:3])
