"""
Ultra-fast sparse exact linear algebra mod p for Amitsur H^1(A/C, G_a)
and Venken/Raicu/general minimal-length searches.
"""
import itertools, random, sys
from collections import defaultdict

class SparseBasisModP:
    """Maintains a row-echelon basis of sparse vectors (dict col->val mod p)."""
    def __init__(self, p):
        self.p = p
        self.pivots = {} # pivot_col -> normalized sparse row dict

    def reduce(self, row):
        """Reduce sparse dict row mod current basis; returns reduced dict."""
        p = self.p
        r = {c: v % p for c, v in row.items() if v % p != 0}
        while r:
            pc = min(r.keys())
            if pc not in self.pivots:
                break
            factor = r[pc]
            prow = self.pivots[pc]
            for c, pv in prow.items():
                nv = (r.get(c, 0) - factor * pv) % p
                if nv:
                    r[c] = nv
                elif c in r:
                    del r[c]
        return r

    def add(self, row):
        """Add row to span; returns True if rank increased."""
        p = self.p
        r = self.reduce(row)
        if not r:
            return False
        pc = min(r.keys())
        inv = pow(r[pc], p - 2, p)
        if inv != 1:
            r = {c: (v * inv) % p for c, v in r.items()}
        self.pivots[pc] = r
        return True

    def reduce_all(self, row):
        """Full reduction mod all pivots (back-reduced not needed if we just need a canonical representative
        using pivot elimination in increasing col order)."""
        p = self.p
        r = {c: v % p for c, v in row.items() if v % p != 0}
        # Process pivot columns in increasing order
        # Wait: since self.pivots[pc] only has keys >= pc, reducing in increasing order of keys in r
        # eliminates every pivot col present in r!
        checked = set()
        while True:
            cands = [c for c in r.keys() if c in self.pivots and c not in checked]
            if not cands:
                break
            pc = min(cands)
            checked.add(pc)
            factor = r[pc]
            prow = self.pivots[pc]
            for c, pv in prow.items():
                nv = (r.get(c, 0) - factor * pv) % p
                if nv:
                    r[c] = nv
                elif c in r:
                    del r[c]
        return r

    def rank(self):
        return len(self.pivots)

def graded_amitsur_H1_sparse(degs, mult, C_gens_deg, p, max_check_deg=None, min_check_deg=1):
    """
    Ultra-fast sparse computation of dim H^1(A/C, G_a)_d for d in [min_check_deg, max_check_deg].
    Returns dict {d: dim H^1_d} for d with dim > 0.
    """
    n = len(degs)
    max_deg = max(degs)
    if max_check_deg is None:
        max_check_deg = 2 * max_deg

    by_deg = defaultdict(list)
    for i, d in enumerate(degs):
        by_deg[d].append(i)

    # Precompute JC basis in each degree 1..max_check_deg
    JC_info = {}
    for d in range(1, max_check_deg + 1):
        pairs_d = []
        for i in range(n):
            di = degs[i]
            if di > d: continue
            for j in by_deg[d - di]:
                pairs_d.append((i, j))
        pair_to_col = {pair: c for c, pair in enumerate(pairs_d)}
        sb = SparseBasisModP(p)
        for cd, cdict in C_gens_deg:
            if cd > d or cd == 0: continue
            rem = d - cd
            for da in range(rem + 1):
                db = rem - da
                for a in by_deg[da]:
                    ac = defaultdict(int)
                    for ci, cv in cdict.items():
                        for k, mv in mult[a][ci].items():
                            ac[k] = (ac[k] + cv * mv) % p
                    for b in by_deg[db]:
                        bc = defaultdict(int)
                        for ci, cv in cdict.items():
                            for k, mv in mult[b][ci].items():
                                bc[k] = (bc[k] + cv * mv) % p
                        row = {}
                        for k, v in ac.items():
                            if v:
                                col = pair_to_col[(k, b)]
                                row[col] = (row.get(col, 0) + v) % p
                        for k, v in bc.items():
                            if v:
                                col = pair_to_col[(a, k)]
                                row[col] = (row.get(col, 0) - v) % p
                        row = {c: v for c, v in row.items() if v}
                        if row:
                            sb.add(row)
        free2 = [c for c in range(len(pairs_d)) if c not in sb.pivots]
        JC_info[d] = (pairs_d, pair_to_col, sb, free2)

    h1_dims = {}
    for d in range(min_check_deg, max_check_deg + 1):
        pairs_d, pair_to_col, sb2, free2 = JC_info[d]
        dim_A2 = len(free2)
        if dim_A2 == 0:
            continue

        # im(d^0)_d
        sb_d0 = SparseBasisModP(p)
        for a in by_deg[d]:
            v = {pair_to_col[(a, 0)]: 1, pair_to_col[(0, a)]: (-1) % p}
            if a == 0:
                continue
            rv = sb2.reduce_all(v)
            if rv:
                sb_d0.add(rv)
        dim_im_d0 = sb_d0.rank()

        # Build J3_d in (A^{x 3})_d
        triples_d = []
        for i in range(n):
            di = degs[i]
            if di > d: continue
            for j in range(n):
                dj = degs[j]
                if di + dj > d: continue
                for l in by_deg[d - di - dj]:
                    triples_d.append((i, j, l))
        triple_to_col = {t: c for c, t in enumerate(triples_d)}
        sb3 = SparseBasisModP(p)
        for e in range(1, d + 1):
            p_e, _, sb_e, _ = JC_info[e]
            if not sb_e.pivots: continue
            rem = d - e
            rem_basis = by_deg[rem]
            if not rem_basis: continue
            for prow in sb_e.pivots.values():
                nz = [(p_e[c], val) for c, val in prow.items()]
                for l in rem_basis:
                    row = {triple_to_col[(i, j, l)]: val for (i, j), val in nz}
                    sb3.add(row)
                for a in rem_basis:
                    row = {triple_to_col[(a, j, l)]: val for (j, l), val in nz}
                    sb3.add(row)

        # Compute rank of d^1 : free2 -> free3!
        # Wait: dim(im d^1) = rank of the vectors { d^1(e_fc) mod J3 : fc in free2 }!
        # We don't even need to transpose or build a dense matrix!!
        # The rank of a set of column vectors is literally SparseBasisModP on those vectors!!
        sb_im_d1 = SparseBasisModP(p)
        for fc in free2:
            i, j = pairs_d[fc]
            v = {}
            c1 = triple_to_col[(i, j, 0)]
            c2 = triple_to_col[(i, 0, j)]
            c3 = triple_to_col[(0, i, j)]
            v[c1] = (v.get(c1, 0) + 1) % p
            v[c2] = (v.get(c2, 0) - 1) % p
            v[c3] = (v.get(c3, 0) + 1) % p
            rv = sb3.reduce_all(v)
            if rv:
                sb_im_d1.add(rv)
        dim_ker_d1 = dim_A2 - sb_im_d1.rank()
        dim_H1 = dim_ker_d1 - dim_im_d0
        if dim_H1 > 0:
            h1_dims[d] = dim_H1
    return h1_dims

def mon_of(idx_tuple, nvars):
    e = [0] * nvars
    for i in idx_tuple:
        e[i] += 1
    return tuple(e)

def build_poly_alg_sparse(num_vars, max_deg, ideal_gens, p, weights=None):
    if weights is None:
        weights = [1] * num_vars
    mons = []
    def rec(idx, cur, cur_deg):
        if idx == num_vars:
            mons.append((cur_deg, tuple(cur)))
            return
        w = weights[idx]
        for e in range((max_deg - cur_deg) // w + 1):
            cur.append(e)
            rec(idx + 1, cur, cur_deg + e * w)
            cur.pop()
    rec(0, [], 0)
    mons.sort()
    mons = [m for _, m in mons]
    mon_to_idx = {m: i for i, m in enumerate(mons)}

    sb = SparseBasisModP(p)
    for g in ideal_gens:
        g_deg = max(sum(m[t]*weights[t] for t in range(num_vars)) for m in g)
        for m in mons:
            md = sum(m[t]*weights[t] for t in range(num_vars))
            if md + g_deg > max_deg:
                continue
            row = {}
            for gm, gc in g.items():
                pm = tuple(m[t] + gm[t] for t in range(num_vars))
                if pm in mon_to_idx:
                    idx = mon_to_idx[pm]
                    row[idx] = (row.get(idx, 0) + gc) % p
            row = {k: v for k, v in row.items() if v}
            if row:
                sb.add(row)

    basis_idx = [i for i in range(len(mons)) if i not in sb.pivots]
    idx_to_basis = {idx: k for k, idx in enumerate(basis_idx)}
    basis_mons = [mons[i] for i in basis_idx]
    n = len(basis_mons)
    degs = [sum(m[t]*weights[t] for t in range(num_vars)) for m in basis_mons]

    def reduce_dict(d_in):
        rd = sb.reduce_all(d_in)
        return {idx_to_basis[idx]: val for idx, val in rd.items() if val}

    mult = [[{} for _ in range(n)] for _ in range(n)]
    for i, mi in enumerate(basis_mons):
        for j, mj in enumerate(basis_mons):
            pm = tuple(mi[t] + mj[t] for t in range(num_vars))
            if sum(pm[t]*weights[t] for t in range(num_vars)) > max_deg:
                continue
            mult[i][j] = reduce_dict({mon_to_idx[pm]: 1})

    def to_sparse(poly_dict):
        d_in = {}
        for gm, gc in poly_dict.items():
            if gm in mon_to_idx:
                idx = mon_to_idx[gm]
                d_in[idx] = (d_in.get(idx, 0) + gc) % p
        d = sum(next(iter(poly_dict.keys()))[t]*weights[t] for t in range(num_vars))
        return (d, reduce_dict(d_in))

    return degs, mult, basis_mons, to_sparse

if __name__ == "__main__":
    import time
    t0 = time.time()
    # 1. Greedy pruning of Venken's 33-dim algebra!
    def venken_base_gens():
        gens = []
        for t in [(0,0), (0,1), (1,1), (3,4), (1,3), (0,4), (1,2,3), (0,3,5)]:
            gens.append({mon_of(t, 6): 1})
        for comb in itertools.combinations_with_replacement([2,3,4,5], 3):
            gens.append({mon_of(comb, 6): 1})
        return gens

    C_v6 = [
        {mon_of((0,),6): 1},
        {mon_of((1,),6): 1},
        {mon_of((0,2),6): 1},
        {mon_of((1,5),6): 1},
        {mon_of((0,3),6): 1, mon_of((1,4),6): -1},
    ]
    var_names = ['m','n','x','y','z','w']
    def mon_str(m):
        return ''.join(var_names[i]*m[i] for i in range(6)) or '1'

    vg = venken_base_gens()
    degs, mult, bmons, to_sp = build_poly_alg_sparse(6, 3, vg, 3)
    h1_v = graded_amitsur_H1_sparse(degs, mult, [to_sp(cp) for cp in C_v6], 3, max_check_deg=4, min_check_deg=3)
    print(f"Full Venken ({time.time()-t0:.2f}s): dim={len(degs)}, H1={h1_v}", flush=True)

    cur_gens = list(vg)
    for target_deg in [3, 2, 1]:
        changed = True
        while changed:
            changed = False
            degs, mult, bmons, to_sp = build_poly_alg_sparse(6, 3, cur_gens, 3)
            cands = [m for m in bmons if sum(m) == target_deg]
            for m in cands:
                test_gens = cur_gens + [{m: 1}]
                d2, m2, b2, ts2 = build_poly_alg_sparse(6, 3, test_gens, 3)
                h1_2 = graded_amitsur_H1_sparse(d2, m2, [ts2(cp) for cp in C_v6], 3, max_check_deg=4, min_check_deg=3)
                if h1_2:
                    cur_gens = test_gens
                    print(f"  Killed {mon_str(m)} (deg {target_deg}) -> dim={len(d2)}, H1={h1_2}", flush=True)
                    changed = True
                    break

    degs, mult, bmons, to_sp = build_poly_alg_sparse(6, 3, cur_gens, 3)
    print(f"After monomial pruning of Venken: dim={len(degs)}, basis={[mon_str(m) for m in bmons]}", flush=True)

    # Try binomial identifications (degree 1, 2, 3)!
    for target_deg in [1, 2, 3]:
        changed = True
        while changed:
            changed = False
            degs, mult, bmons, to_sp = build_poly_alg_sparse(6, 3, cur_gens, 3)
            cands = [m for m in bmons if sum(m) == target_deg]
            found = False
            for i in range(len(cands)):
                for j in range(i+1, len(cands)):
                    for sign in [1, -1]:
                        test_gens = cur_gens + [{cands[i]: 1, cands[j]: sign}]
                        d2, m2, b2, ts2 = build_poly_alg_sparse(6, 3, test_gens, 3)
                        h1_2 = graded_amitsur_H1_sparse(d2, m2, [ts2(cp) for cp in C_v6], 3, max_check_deg=4, min_check_deg=3)
                        if h1_2:
                            cur_gens = test_gens
                            op = '+' if sign == 1 else '-'
                            print(f"  Added {mon_str(cands[i])} {op} {mon_str(cands[j])} = 0 -> dim={len(d2)}, H1={h1_2}", flush=True)
                            changed = True
                            found = True
                            break
                    if found: break
                if found: break

    degs, mult, bmons, to_sp = build_poly_alg_sparse(6, 3, cur_gens, 3)
    print(f"After binomial pruning of Venken: dim={len(degs)}, basis={[mon_str(m) for m in bmons]}", flush=True)
    for p_test in [2, 3, 5, 7]:
        d_t, m_t, b_t, ts_t = build_poly_alg_sparse(6, 3, cur_gens, p_test)
        h1_t = graded_amitsur_H1_sparse(d_t, m_t, [ts_t(cp) for cp in C_v6], p_test, max_check_deg=4, min_check_deg=3)
        print(f"  Check p={p_test}: dim={len(d_t)}, H1={h1_t}", flush=True)
