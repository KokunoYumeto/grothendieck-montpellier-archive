"""Ara, arXiv:1206.2941v2, Lemma 4.12, step 3, in the smallest case n = 3, i = 0.

The cells are written as formal expressions, as in the free model on two pairs of parallel 2-cells
u, v : a -> b and u', v' : a' -> b' (1-cells a, b : x -> y and a', b' : y -> z).
Only the identities of the globular structure are used: the source and target of units, inverses and
compositions, and nothing else. D_2 is a filler. It is taken in two ways:
  'whole' : the filler of the pair of arrows D_1 => D_2 +_{D_0} D_2, evaluated on the pair of 2-cells;
  'faces' : the filler of the pair D_1 => D_1 +_{D_0} D_1, evaluated on the target faces of the 2-cells.
Question: is the source of alpha_2 equal to S_3(u', u), as step 3 says?
"""
# a cell is (dimension, expression); expressions are nested tuples
BASE = {'u': ('a', 'b'), 'v': ('a', 'b'), "u'": ("a'", "b'"), "v'": ("a'", "b'"),
        'a': ('x', 'y'), 'b': ('x', 'y'), "a'": ('y', 'z'), "b'": ('y', 'z')}
DIM = {'u': 2, 'v': 2, "u'": 2, "v'": 2, 'a': 1, 'b': 1, "a'": 1, "b'": 1, 'x': 0, 'y': 0, 'z': 0}

def dim(c):
    if isinstance(c, str): return DIM[c]
    return {'comp': lambda: dim(c[2]), 'inv': lambda: dim(c[2]), 'C2': lambda: 2, 'D2': lambda: 2}[c[0]]()

def face(c, e):
    """source (e = 0) or target (e = 1), one dimension lower"""
    if isinstance(c, str): return BASE[c][e]
    if c[0] == 'comp':                       # ('comp', i, second, first): second *_i first
        i, g, f = c[1:]
        if dim(g) == i + 1: return face(f, 0) if e == 0 else face(g, 1)
        return ('comp', i, face(g, e), face(f, e))
    if c[0] == 'inv':                        # inverse for *_i
        i, g = c[1:]
        if dim(g) == i + 1: return face(g, 1 - e)
        return ('inv', i, face(g, e))
    if c[0] == 'C2':                         # C_2 : s u -> s S_2(u', u);  arguments are 2-cells or 1-cells
        p, q = c[1:]
        p1, q1 = (p, q) if dim(p) == 1 else (face(p, 0), face(q, 0))
        return q1 if e == 0 else S2(p1, q1)
    if c[0] == 'D2':                         # D_2 : t T_2(v', v) -> t v
        p, q = c[1:]
        p1, q1 = (p, q) if dim(p) == 1 else (face(p, 1), face(q, 1))
        return S2(p1, q1) if e == 0 else q1

def S2(p, q): return ('comp', 0, ('inv', 0, p), ('comp', 0, p, q))

def C2(p, q, how): return ('C2', p, q) if how == 'whole' else ('C2', face(p, 0), face(q, 0))
def D2(p, q, how): return ('D2', p, q) if how == 'whole' else ('D2', face(p, 1), face(q, 1))

def S3(p, q, how): return ('comp', 1, D2(p, q, how), ('comp', 1, S2(p, q), C2(p, q, how)))

def source_alpha_2(how):
    # alpha_2 = k(d_2) *_1 (alpha_1 *_1 k(c_2)), c_2 = C_2(u', u), d_2 = D_2(v', v), source of alpha_1 = S_2(u', u)
    return ('comp', 1, D2("v'", 'v', how), ('comp', 1, S2("u'", 'u'), C2("u'", 'u', how)))

for how in ('whole', 'faces'):
    s, S = source_alpha_2(how), S3("u'", 'u', how)
    c, d = C2("u'", 'u', how), D2("v'", 'v', how)
    m = S2("u'", 'u')
    ok1 = face(c, 1) == face(m, 0)           # alpha_1 and c_2 can be composed
    t_alpha1 = S2("v'", 'v')
    ok2 = face(d, 0) == face(t_alpha1, 1)    # d_2 and alpha_1 can be composed
    print(f"{how}: c_2 fits: {ok1}, d_2 fits: {ok2}, source of alpha_2 = S_3(u', u): {s == S}, "
          f"the two are parallel: {face(s, 0) == face(S, 0) and face(s, 1) == face(S, 1)}")
