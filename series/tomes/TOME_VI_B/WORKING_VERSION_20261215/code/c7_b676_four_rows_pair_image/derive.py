#!/usr/bin/env python3
"""Fresh B676 statement-only four-row pair-image cup calculation.

No target proof or producer was read.  A failed ansatz is retained as a
failure, never interpreted as a nonzero square.  All finite maps below
are literal transformations and composition is explicit.
"""
import itertools
import json
import time
from pathlib import Path

OUT = Path(__file__).resolve().parent
START = time.time()
rows = list(itertools.product(range(4), repeat=4))
idrow = (0, 1, 2, 3)
idcol = (0, 1)
H = [r for r in rows if all((r[i] // 2) == (i // 2) for i in range(4))]
H.remove(idrow)
H.insert(0, idrow)
flats = [r for r in rows if len(set(r)) > 1 and len({x // 2 for x in r}) == 1]
outside = [(r, idcol) for r in H] + [(r, (j, j)) for r in flats for j in range(2)]
band = [((i, i, i, i), (j, j)) for i in range(4) for j in range(2)]
actors = outside + band
index = {x: i for i, x in enumerate(actors)}
NOUT = len(outside)
assert len(H) == 16 and len(flats) == 28 and NOUT == 72

def comp(x, y):
    s, t = x
    u, v = y
    return tuple(s[u[i]] for i in range(4)), tuple(v[t[j]] for j in range(2))

mult = [[index[comp(x, y)] for y in actors] for x in actors]
assert all(mult[0][i] == i == mult[i][0] for i in range(len(actors)))

def closure(seed, limit=7):
    ss = set(seed)
    if len(ss) > limit:
        return None
    queue = list(seed)
    while queue:
        a = queue.pop()
        for b in tuple(ss):
            for z in (mult[a][b], mult[b][a]):
                if z < NOUT and z not in ss:
                    ss.add(z)
                    if len(ss) > limit:
                        return None
                    queue.append(z)
    return tuple(sorted(ss))

def no_origin(h):
    for pair in ((0, 1), (2, 3)):
        for val in pair:
            if not any(all(H[a][i] == val for i in pair) for a in h):
                return False
    return True

# Enumerate the H submonoids independently; flat products never enlarge H.
h_seen = {(0,)}
h_queue = [(0,)]
while h_queue:
    h = h_queue.pop()
    for a in range(1, 16):
        if a in h:
            continue
        hh = closure(h + (a,))
        if hh is not None and hh not in h_seen:
            assert all(x < 16 for x in hh)
            h_seen.add(hh)
            h_queue.append(hh)
bad_h = sorted(h for h in h_seen if no_origin(h))

# Conjugation symmetries preserving the two row fibers as an unordered pair,
# and either relabeling of the two minimal columns.
row_perms = [p for p in itertools.permutations(range(4))
             if {p[0], p[1]} in ({0, 1}, {2, 3})]
syms = []
for p in row_perms:
    pi = tuple(p.index(i) for i in range(4))
    for q in ((0, 1), (1, 0)):
        qi = tuple(q.index(i) for i in range(2))
        syms.append(tuple(index[(tuple(p[r[pi[i]]] for i in range(4)),
                                 tuple(q[t[qi[j]]] for j in range(2)))]
                          for r, t in actors))
assert len(syms) == 16

def canonical(s):
    return min(tuple(sorted(g[a] for a in s)) for g in syms)

bad_h_reps = sorted({canonical(h) for h in bad_h})
print(json.dumps({'h_submonoids': len(h_seen), 'bad_h_submonoids': len(bad_h),
                  'bad_h_representatives': len(bad_h_reps)}), flush=True)
all_images = set()
for h in bad_h_reps:
    seen = {h}
    queue = [h]
    stabilizer = [g for g in syms if tuple(sorted(g[a] for a in h)) == h]
    def canon_here(s):
        return min(tuple(sorted(g[a] for a in s)) for g in stabilizer)
    while queue:
        s = queue.pop()
        all_images.add(canonical(s))
        for a in range(16, NOUT):
            if a in s:
                continue
            ss = closure(s + (a,))
            if ss is None:
                continue
            assert tuple(x for x in ss if x < 16) == h
            ss = canon_here(ss)
            if ss not in seen:
                seen.add(ss)
                queue.append(ss)

def delta_basis(i):
    return tuple(int(i == j) for j in (1, 2, 3))

vec = [delta_basis(r[0]) for r, t in actors]
mat = []
for r, t in actors:
    v0 = delta_basis(r[0])
    mat.append(tuple(tuple(delta_basis(r[j+1])[i] ^ v0[i] for j in range(3))
                     for i in range(3)))
cs = [t[0] for r, t in actors]
chi = [int(t[0] != t[1]) for r, t in actors]
lam = (0, 1, 1)

def solve_primitive(s):
    optional = [a for a in s if a]
    pos = {a: 9*k for k, a in enumerate(optional)}
    nvars = 9*len(optional)
    aug = 1 << nvars
    pivots = {}
    full = tuple(s) + tuple(range(NOUT, len(actors)))
    for m in full:
        for n in full:
            z = mult[m][n]
            am, an = mat[m], mat[n]
            avn = tuple(sum(am[i][k] * vec[n][k] for k in range(3)) % 2
                        for i in range(3))
            for i in range(3):
                for j in range(3):
                    eq = 0
                    if z in pos:
                        eq ^= 1 << (pos[z]+3*i+j)
                    if m in pos:
                        for k in range(3):
                            if an[k][j]:
                                eq ^= 1 << (pos[m]+3*i+k)
                    if n in pos:
                        for k in range(3):
                            if am[i][k]:
                                eq ^= 1 << (pos[n]+3*k+j)
                    if cs[m] * chi[n] * avn[i] * lam[j]:
                        eq ^= aug
                    while eq:
                        pivot = (eq & -eq).bit_length()-1
                        if pivot == nvars:
                            return None
                        if pivot in pivots:
                            eq ^= pivots[pivot]
                        else:
                            pivots[pivot] = eq
                            break
    sol = 0
    for pivot in sorted(pivots, reverse=True):
        eq = pivots[pivot]
        rhs = int(bool(eq & aug)) ^ ((eq & sol).bit_count() % 2)
        if rhs:
            sol |= 1 << pivot
    result = {}
    for a in optional:
        bits = tuple((sol >> (pos[a]+i)) & 1 for i in range(9))
        if any(bits):
            result[str(a)] = list(bits)
    # Independent direct verification of R_{mn}-R_m A_n-A_m R_n.
    rm = {}
    for a in full:
        x = result.get(str(a), [0]*9)
        rm[a] = tuple(tuple(x[3*i+j] ^ (cs[a]*vec[a][i]*lam[j])
                            for j in range(3)) for i in range(3))
    for m in full:
        for n in full:
            z = mult[m][n]
            for i in range(3):
                for j in range(3):
                    val = rm[z][i][j]
                    val ^= sum(rm[m][i][k]*mat[n][k][j] for k in range(3)) % 2
                    val ^= sum(mat[m][i][k]*rm[n][k][j] for k in range(3)) % 2
                    assert val == cs[n]*vec[m][i]*lam[j]
    return result

images = sorted(all_images, key=lambda x: (len(x), x))
print(json.dumps({'pair_images': len(images), 'elapsed': time.time()-START}), flush=True)
certs = []
failed = []
counts = {}
for num, s in enumerate(images):
    cert = solve_primitive(s)
    counts[len(s)] = counts.get(len(s), 0)+1
    if cert is None:
        failed.append(list(s))
    else:
        certs.append({'outside': list(s), 'X': cert})
    if num % 500 == 0:
        print(json.dumps({'done': num+1, 'total': len(images),
                          'failed': len(failed), 'elapsed': time.time()-START}), flush=True)

summary = {'utc_finished': time.strftime('%Y-%m-%d %H:%M:%S UTC', time.gmtime()),
           'elapsed_seconds': time.time()-START,
           'h_submonoids': len(h_seen), 'bad_h_submonoids': len(bad_h),
           'bad_h_representatives': len(bad_h_reps),
           'pair_image_representatives': len(images), 'outside_distribution': counts,
           'primitive_successes': len(certs), 'ansatz_failures': len(failed)}
(OUT/'actors.json').write_text(json.dumps({'outside_count': NOUT, 'actors': actors,
                                          'product': mult, 'symmetries': syms}, separators=(',', ':'))+'\n')
(OUT/'candidates.json').write_text(json.dumps(images, separators=(',', ':'))+'\n')
(OUT/'certificates.json').write_text(json.dumps(certs, separators=(',', ':'))+'\n')
(OUT/'ansatz_failures.json').write_text(json.dumps(failed, separators=(',', ':'))+'\n')
(OUT/'summary.json').write_text(json.dumps(summary, indent=2)+'\n')
print(json.dumps(summary, indent=2), flush=True)
