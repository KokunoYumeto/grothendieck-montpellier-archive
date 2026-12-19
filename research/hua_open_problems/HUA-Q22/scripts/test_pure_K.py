"""
Pure vector-space test of H^2(K^.) != 0 for arbitrary subspaces K <= W x S
(with K cap (W x k*1) = 0), where dim W = r, dim S = s, dim N = r*s - dim K,
and effective algebra dimension = s + dim N = (r+1)*s - dim K!

ALSO check: can we have H^2(K^.) != 0 with dim S = 2?!
WAIT A SECOND!! WE NEVER TESTED S = k[x]/(x^2) (dim S = 2)!!
No, if S = k[x]/(x^2), m_S^2 = 0, so A = S (+) N has m_A^3 = 0!
Wait: what if K is an ARBITRARY subspace with s = 2 or s = 3?! Let's check!
"""
import random, itertools
from fast_nagata_K import fast_H1_from_K, K_avoids_W1
from sparse_amitsur import SparseBasisModP

rng = random.Random(777)

print("=== PURE VECTOR SPACE TEST: arbitrary subspaces K <= W x S (K cap Wx1 = 0) ===", flush=True)
for s in [2, 3, 4]:
    for r in [1, 2, 3, 4]:
        for dim_K in range(1, r * s - r + 1):
            dim_A = (r + 1) * s - dim_K
            if dim_A > 11:
                continue
            hits = 0
            for p in [2, 3]:
                for trial in range(400):
                    # Build random K of dimension dim_K avoiding W x 1!
                    # Any subspace K avoiding W x 1 has a basis of vectors (v_w, u) where u in W x S_bar is independent!
                    # Actually, generate random vectors in W x S and check avoids_W1!
                    K = []
                    sb = SparseBasisModP(p)
                    # Add W x 1 into a test basis to reject violations quickly? Easier:
                    # Pick dim_K linearly independent vectors in W x S_bar (indices with a >= 1),
                    # and add random components in W x 1 (indices with a == 0)!
                    # THAT PARAMETERIZES 100% OF ALL SUBSPACES K AVOIDING W x 1!!
                    sb_bar = SparseBasisModP(p)
                    attempts = 0
                    while len(K) < dim_K and attempts < 50:
                        attempts += 1
                        # Sparse bias for half trials, dense for half!
                        v = {}
                        if trial % 2 == 0:
                            # sparse
                            bar_cols = [w * s + a for w in range(r) for a in range(1, s)]
                            for c in rng.sample(bar_cols, rng.randint(1, min(3, len(bar_cols)))):
                                v[c] = rng.randint(1, p - 1)
                            if rng.random() < 0.7:
                                w0 = rng.randint(0, r - 1)
                                v[w0 * s + 0] = rng.randint(1, p - 1)
                        else:
                            for w in range(r):
                                for a in range(s):
                                    val = rng.randint(0, p - 1)
                                    if val: v[w * s + a] = val
                        v_bar = {c: val for c, val in v.items() if c % s != 0}
                        if not v_bar: continue
                        if sb_bar.add(v_bar):
                            K.append(v)
                    if len(K) != dim_K:
                        continue
                    h1, dK = fast_H1_from_K(r, s, K, p)
                    if h1 > 0:
                        print(f"  *** PURE VECTOR HIT! s={s}, r={r}, dim_K={dim_K} (dim_N={r*s-dim_K}, dim_A={dim_A}), p={p}, H1={h1} ***", flush=True)
                        print(f"      K={K}", flush=True)
                        hits += 1
                        break
                if hits: break
print("Done pure vector space test up to dim_A <= 11!", flush=True)
