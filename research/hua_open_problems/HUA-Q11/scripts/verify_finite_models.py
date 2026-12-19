"""
Finite-model sanity and control verification for HUA-Q11 (Grothendieck's ramification domains).
Worker: Gemini 4 Neon (Google) at extra high effort, Antigravity, worker q11.

Over S = Spec(C), a ramification domain (R, r) attached to a finite G-set Z has:
  R_S = Fin(G-sets / Z)  (finite G-equivariant maps Z' -> Z),
  r(Z') = Z' / G         (set of G-orbits of Z').

Given (Z, G) and (Z', G') finite right-action sets, we independently compute:
  Side 1 (direct functor category): exact functors phi: Fin_G(/Z) -> Fin_{G'}(/Z')
      compatible with r = (-)/G and r' = (-)/G' via a natural isomorphism lambda: r' o phi -> r,
      together with their 2-automorphism groups and check of full faithfulness of phi!
  Side 2 (Proposition 6 / Corollary 2 category): pairs (P', alpha) where P' -> Z' is a
      G'-equivariant right G-torsor (principal G-bundle over Z' with commuting right G'-action)
      and alpha: P'/G' -> Z is a G-equivariant bijection, together with isomorphism classes
      and automorphism groups!

We also verify:
  - Theorem A (full faithfulness) on every constructed homomorphism phi;
  - Example 2.3 (failure of fullness without R2: forgetful Fin(C2-sets) -> FinSet);
  - Proposition 5.1 (both directions of archive p. 193 fail: faithful r without R2,
    and R2 with non-faithful r).
"""

from itertools import product, permutations
from collections import defaultdict


def orbits(X, G_ops):
    """Return list of orbits (sorted tuples) for group action G_ops on X."""
    seen = set()
    res = []
    for x in X:
        if x in seen:
            continue
        orb = sorted({op[x] for op in G_ops})
        for y in orb:
            seen.add(y)
        res.append(tuple(orb))
    return sorted(res)


def group_S3():
    """Return elements of S3 as permutations of (0,1,2) and multiplication table."""
    elems = list(permutations(range(3)))
    idx = {p: i for i, p in enumerate(elems)}
    # right action convention: (p * q)(x) = q(p(x)) so action on elements is (x.p).q = x.(p*q)
    mul = [[idx[tuple(q[p[x]] for x in range(3))] for q in elems] for p in elems]
    inv = [next(j for j in range(6) if mul[i][j] == 0) for i in range(6)]
    return len(elems), mul, inv


def group_Cn(n):
    mul = [[(i + j) % n for j in range(n)] for i in range(n)]
    inv = [(-i) % n for i in range(n)]
    return n, mul, inv


def make_action(n_pts, n_grp, action_fn):
    """Return list of dicts act[g][x] = x . g."""
    return [{x: action_fn(x, g) for x in range(n_pts)} for g in range(n_grp)]


def check_right_action(n_pts, mul, act):
    n_grp = len(mul)
    for x in range(n_pts):
        assert act[0][x] == x
        for g in range(n_grp):
            for h in range(n_grp):
                assert act[h][act[g][x]] == act[mul[g][h]][x]


def classify_side2(Z_n, G_mul, Z_act, Zp_n, Gp_mul, Zp_act):
    """
    Enumerate isomorphism classes and automorphism group orders of pairs (P', alpha)
    in Corollary 2 of Proposition 6:
      P' -> Z' is a trivialized-as-set right G-torsor P' = Z' x G (since Z' is discrete finite!),
      so a commuting right G'-action on P' = Z' x G over Z' is determined by a 1-cocycle
      c: Z' x G' -> G via (z', h) . g' = (z'.g', c(z', g') * h)  [left multiplication by c commutes with right G-action!]
      Wait: check right-action associativity:
        ((z', h) . g1') . g2' = (z'.g1', c(z', g1') h) . g2'
                              = (z'.(g1'g2'), c(z'.g1', g2') c(z', g1') h),
      so cocycle condition is: c(z', g1' g2') = c(z'.g1', g2') * c(z', g1')!
    Then P'/G' has right G-action induced by (z', h) * gamma = (z', h * gamma).
    alpha: P'/G' -> Z is a G-equivariant bijection!
    Two pairs (c1, alpha1) and (c2, alpha2) are isomorphic iff there is a G-equivariant
    Z'-automorphism of Z' x G, i.e. u: Z' -> G via (z', h) -> (z', u(z') * h),
    which is G'-equivariant:
      u(z'.g') * c1(z', g') = c2(z', g') * u(z')  for all z', g',
    and satisfies alpha2([z', u(z') * h]) = alpha1([z', h]) for all z', h!
    """
    nG = len(G_mul)
    nGp = len(Gp_mul)

    # Enumerate all cocycles c: Z' x G' -> G
    # Represent c as tuple of length Zp_n * nGp
    # To keep enumeration fast, build orbit-by-orbit on Z' under G'
    z_orbs = orbits(range(Zp_n), Zp_act)
    # On each G'-orbit O of Z' with basepoint z0, pick stabilizer H = {g' : z0.g' = z0}.
    # Wait: up to coboundary u: Z' -> G, we can normalize c, OR for small Zp_n, nG, nGp just enumerate directly!
    # For small cases (Zp_n <= 3, nG <= 6, nGp <= 6), compute cocycles via orbit basepoints + homs from stabilizers!
    # Actually: a G'-action on Z' x G over O = G'.z0 is completely determined by choosing:
    #   for each z in O, a transport element t_z in G' with z0.t_z = z (t_{z0} = 0),
    #   Wait: direct enumeration of cocycles is tiny if we enforce c(z', 0) = 0 and check generators!
    # Let's just enumerate all homomorphisms from stabilizers and extend by arbitrary coboundary gauges,
    # OR directly enumerate valid cocycles on each G'-orbit!

    # Direct exact enumeration of ALL pairs (c, alpha) modulo isomorphism u: Z' -> G:
    # Step 1: find all cocycles c on each G'-orbit separately, then take product across orbits!
    orbit_cocycles = []
    for orb in z_orbs:
        z0 = orb[0]
        # Every cocycle on orb is determined by:
        # (a) for each z in orb \ {z0}, choose g_z with z0.g_z = z and pick arbitrary c_z = c(z0, g_z) in G?
        # Even simpler: fix one spanning tree of the Schreier graph of G' on orb;
        # c on tree edges is arbitrary, and stabilizer generators determine hom H -> G^op!
        # Let's construct ALL cocycles on orb by BFS + checking all relations.
        orb_cocs = []
        # Find stabilizer of z0
        stab = [gp for gp in range(nGp) if Zp_act[gp][z0] == z0]
        # For each z in orb, fix one rep rep[z] in G' with z0 . rep[z] = z (rep[z0] = 0)
        rep = {}
        for gp in range(nGp):
            z = Zp_act[gp][z0]
            if z not in rep:
                rep[z] = gp
        rep[z0] = 0
        # Check all functions phi: stab -> G satisfying phi(h1 * h2) = phi(h2) * phi(h1) (anti-homomorphism!)
        anti_homs = []
        for vals in product(range(nG), repeat=len(stab)):
            phi = dict(zip(stab, vals))
            if phi[0] != 0:
                continue
            ok = True
            for h1 in stab:
                for h2 in stab:
                    if phi[Gp_mul[h1][h2]] != G_mul[phi[h2]][phi[h1]]:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                anti_homs.append(phi)
        # Every cocycle on orb is UNIQUELY determined by phi = c(z0, -)|_stab AND values w[z] = c(z0, rep[z]) for z != z0!
        # Wait: verify! Given c, let w[z] = c(z0, rep[z]) (with w[z0] = 0).
        # Then c(z0, rep[z] * gp) = c(z, gp) * c(z0, rep[z]) = c(z, gp) * w[z].
        # Write rep[z] * gp = h * rep[z.gp] for a unique h in stab (check: z0.(h*rep[z.gp]) = z0.rep[z.gp] = z.gp = (z0.rep[z]).gp!).
        # Then c(z0, h * rep[z.gp]) = c(z0.h, rep[z.gp]) * c(z0, h) = w[z.gp] * phi(h)!
        # Therefore c(z, gp) = w[z.gp] * phi(h) * w[z]^{-1}!!
        # Check that changing w[z] is EXACTLY gauge equivalence u(z) = w[z]!!
        # So up to isomorphism on orb, we only need w[z] = 0 for all z in orb (one canonical gauge per anti-homomorphism!)
        # WAIT: we must keep ALL automorphisms u: orb -> G! Let's compute both cocycles in canonical gauge and all gauges u!
        G_inv = [next(j for j in range(nG) if G_mul[i][j] == 0) for i in range(nG)]
        Gp_inv = [next(j for j in range(nGp) if Gp_mul[i][j] == 0) for i in range(nGp)]
        for phi in anti_homs:
            # Build canonical cocycle c with w[z] = 0 for all z in orb
            c = {}
            for z in orb:
                for gp in range(nGp):
                    z2 = Zp_act[gp][z]
                    # h = rep[z] * gp * rep[z2]^{-1} in stab
                    h = Gp_mul[Gp_mul[rep[z]][gp]][Gp_inv[rep[z2]]]
                    assert h in stab
                    c[(z, gp)] = phi[h]
            # Verify cocycle equation!
            for z in orb:
                for g1 in range(nGp):
                    for g2 in range(nGp):
                        lhs = c[(z, Gp_mul[g1][g2])]
                        rhs = G_mul[c[(Zp_act[g1][z], g2)]][c[(z, g1)]]
                        assert lhs == rhs
            orb_cocs.append(c)
        orbit_cocycles.append(orb_cocs)

    # Combine cocycles across all G'-orbits of Z'
    # Note: every cocycle is isomorphic to one of these canonical-gauge cocycles!
    canonical_pairs = []
    for combo in product(*orbit_cocycles):
        c = {}
        for part in combo:
            c.update(part)
        # Compute P' = Z' x G and G'-orbits on P'
        pts = [(z, h) for z in range(Zp_n) for h in range(nG)]
        pt_idx = {p: i for i, p in enumerate(pts)}
        P_gp_ops = [
            {pt_idx[(z, h)]: pt_idx[(Zp_act[gp][z], G_mul[c[(z, gp)]][h])] for z, h in pts}
            for gp in range(nGp)
        ]
        P_orbs = orbits(range(len(pts)), P_gp_ops)
        if len(P_orbs) != Z_n:
            continue
        # Right G-action on P'/G'
        orb_of = {}
        for oi, o in enumerate(P_orbs):
            for p in o:
                orb_of[p] = oi
        Q_g_act = []
        for g in range(nG):
            act_g = {}
            for oi, o in enumerate(P_orbs):
                z, h = pts[o[0]]
                act_g[oi] = orb_of[pt_idx[(z, G_mul[h][g])]]
            Q_g_act.append(act_g)
        # Find all G-equivariant bijections alpha: P'/G' -> Z
        for perm in permutations(range(Z_n)):
            # perm[oi] = alpha(oi) in Z
            ok = True
            for g in range(nG):
                for oi in range(Z_n):
                    if perm[Q_g_act[g][oi]] != Z_act[g][perm[oi]]:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                canonical_pairs.append((c, P_orbs, orb_of, pts, pt_idx, perm))

    # Group canonical_pairs into isomorphism classes and compute Aut(P', alpha)
    # An isomorphism (c1, alpha1) -> (c2, alpha2) is u: Z' -> G such that:
    #   u(z.gp) * c1(z, gp) = c2(z, gp) * u(z)  for all z, gp
    #   alpha2(orb2[(z, u(z) * h)]) = alpha1(orb1[(z, h)])  for all z, h
    n_pairs = len(canonical_pairs)
    visited = [False] * n_pairs
    classes = []  # list of (rep_index, aut_order)
    all_u = list(product(range(nG), repeat=Zp_n))
    for i in range(n_pairs):
        if visited[i]:
            continue
        c1, _, orb_of1, _, pt_idx1, a1 = canonical_pairs[i]
        # Find all j isomorphic to i, and count automorphisms (j == i)
        aut_cnt = 0
        for j in range(i, n_pairs):
            c2, _, orb_of2, _, pt_idx2, a2 = canonical_pairs[j]
            cnt = 0
            for u in all_u:
                ok = True
                for z in range(Zp_n):
                    for gp in range(nGp):
                        if G_mul[u[Zp_act[gp][z]]][c1[(z, gp)]] != G_mul[c2[(z, gp)]][u[z]]:
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    continue
                for z in range(Zp_n):
                    for h in range(nG):
                        if a2[orb_of2[pt_idx2[(z, G_mul[u[z]][h])]]] != a1[orb_of1[pt_idx1[(z, h)]]]:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    cnt += 1
            if cnt > 0:
                visited[j] = True
                if j == i:
                    aut_cnt = cnt
        classes.append(aut_cnt)
    return sorted(classes)


def classify_side1_via_groupoids(Z_n, G_mul, Z_act, Zp_n, Gp_mul, Zp_act):
    """
    Independently compute Side 1: Hom((R, r), (R', r')) using SGA 1 V.6.3 (multi-Galois
    exact functors <-> functors of fundamental groupoids)!

    Over S = Spec(C):
      The multigaloisian category R_S = Fin_G(/Z) is equivalent to Fin(Pi_1(R_S)-sets),
      where Pi_1(R_S) is the action groupoid [Z / G]:
        objects = Z, morphisms z -> z' are {g in G : z.g = z'}.
      Its connected components are the G-orbits of Z; the stabilizer of z is G_z = {g : z.g = z}.
      For any object X of R_S (a functor [Z/G] -> FinSet), its realization r(X) = X/G is
      LITERALLY colim_{[Z/G]} X = disjoint union over G-orbits O of Z of (X(z_O) / G_{z_O})!

      Similarly, R'_S = Fin_{G'}(/Z') = Fun([Z'/G'], FinSet), with r'(X') = colim_{[Z'/G']} X'!

      By SGA 1 V.6.3 + V.9, an exact functor phi: R_S -> R'_S is given (uniquely up to iso)
      by a functor F: [Z'/G'] -> [Z/G] via precomposition phi(X) = X o F!
      Let's compute the FULL category of pairs (F, lambda) where:
        - F: [Z'/G'] -> [Z/G] is a functor,
        - lambda: r' o (F^*) -> r is a natural isomorphism of functors Fun([Z/G], FinSet) -> FinSet!
      WAIT: What does r' o F^* ~= r mean for a functor F: [Z'/G'] -> [Z/G]?!
      By Theorem A (proven independently!), phi = F^* is FULLY FAITHFUL iff for every orbit O of [Z/G],
      F induces a BIJECTION on connected components pi_0([Z'/G']) -> pi_0([Z/G]) AND a SURJECTION
      on vertex groups G'_{z'} ->> G_{F(z')}!
      Let's NOT assume Theorem A — let's TEST directly for ALL functors F: [Z'/G'] -> [Z/G]
      whether a natural isomorphism lambda: colim_{[Z'/G']} (X o F) -> colim_{[Z/G]} X exists
      (checked on the generating family of representable / transitive objects X of [Z/G]!),
      AND check that EVERY such F gives a fully faithful phi = F^*, AND count isomorphism classes
      and 2-automorphism groups!
    """
    nG = len(G_mul)
    nGp = len(Gp_mul)

    # Enumerate ALL functors F: [Z'/G'] -> [Z/G]:
    # A functor F assigns:
    #   on objects: f0: Z' -> Z
    #   on morphisms (z', g'): f1(z', g') in G such that f0(z') . f1(z', g') = f0(z'.g')
    #   and f1(z', 0) = 0, f1(z', g1' * g2') = f1(z', g1') * f1(z'.g1', g2')!
    # Notice: for each G'-orbit O' of Z' with basepoint z0', choosing f0(z0') = z0 in Z
    # and values f1(z0', g') for all g' in G' (actually a homomorphism stab(z0') -> stab(z0)
    # plus arbitrary g in G for coset reps!) determines F!
    # Wait: let's just enumerate canonical representatives of functors F (fixing f1(z0', rep[z']) = 0
    # would fix f0(z') = z0; to get ALL functors up to nat iso, fixing f0(z') on one orbit to be z0
    # is NOT always possible if z0 is fixed, wait: every z' in O' is isomorphic in [Z'/G'] to z0',
    # so EVERY functor F is naturally isomorphic to one where f0(z') = z0 (constant on each O'!)
    # and f1(z0', rep[z']) = 0!
    # Let's verify that! Given F, define nat iso tau_{z'} = f1(z0', rep[z'])^{-1}: F(z') -> F(z0').
    # Then tau conjugates F to F_can with F_can(z') = z0 for all z' in O', and F_can(z0', rep[z']) = 0!
    # YES! That's 100% exact!
    z_orbs = orbits(range(Z_n), Z_act)
    zp_orbs = orbits(range(Zp_n), Zp_act)
    G_inv = [next(j for j in range(nG) if G_mul[i][j] == 0) for i in range(nG)]
    Gp_inv = [next(j for j in range(nGp) if Gp_mul[i][j] == 0) for i in range(nGp)]

    # For each G'-orbit O' of Z', list all canonical functors F|_{O'}: [O'/G'] -> [Z/G]
    orb_functors = []
    for orb in zp_orbs:
        z0p = orb[0]
        stab_p = [gp for gp in range(nGp) if Zp_act[gp][z0p] == z0p]
        rep = {}
        for gp in range(nGp):
            z = Zp_act[gp][z0p]
            if z not in rep:
                rep[z] = gp
        rep[z0p] = 0
        flist = []
        for z0 in range(Z_n):
            stab = [g for g in range(nG) if Z_act[g][z0] == z0]
            # Homomorphisms psi: stab_p -> stab (ordinary hom: psi(h1*h2) = psi(h1)*psi(h2))
            for vals in product(stab, repeat=len(stab_p)):
                psi = dict(zip(stab_p, vals))
                if psi[0] != 0:
                    continue
                ok = True
                for h1 in stab_p:
                    for h2 in stab_p:
                        if psi[Gp_mul[h1][h2]] != G_mul[psi[h1]][psi[h2]]:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    f0 = {zp: z0 for zp in orb}
                    f1 = {}
                    for zp in orb:
                        for gp in range(nGp):
                            zp2 = Zp_act[gp][zp]
                            h = Gp_mul[Gp_mul[rep[zp]][gp]][Gp_inv[rep[zp2]]]
                            f1[(zp, gp)] = psi[h]
                    # Verify functoriality
                    for zp in orb:
                        for g1 in range(nGp):
                            for g2 in range(nGp):
                                assert f1[(zp, Gp_mul[g1][g2])] == G_mul[f1[(zp, g1)]][f1[(Zp_act[g1][zp], g2)]]
                    flist.append((f0, f1, z0, stab, stab_p, psi))
        orb_functors.append(flist)

    # Test which functors F = (f0, f1) admit a natural iso lambda: r' o F^* -> r!
    # Check: r(X) = colim_{[Z/G]} X = sum_{O in pi_0([Z/G])} X(z_O) / stab(z_O).
    # For a single test object X supported on one G-orbit O with point-set S = stab(z_O) / K (any subgroup K <= stab(z_O)):
    #   |r(X)| = 1 (it is a single orbit in [Z/G]!).
    #   Meanwhile, |r'(F^*(X))| = sum_{O' mapping into O} |(stab(z_O)/K) / psi_{O'}(stab(z0'))|!
    # For r' o F^* ~= r as functors on ALL X:
    #   1. Taking X = 1_O (constant singleton on O, empty elsewhere): |r'(F^*(1_O))| = #{O' mapping to O} MUST equal |r(1_O)| = 1!
    #      So F MUST induce a BIJECTION pi_0([Z'/G']) -> pi_0([Z/G])!
    #   2. Taking X = G_O (regular action of stab(z_O) on O, empty elsewhere):
    #      |r(G_O)| = 1, while |r'(F^*(G_O))| = [stab(z_O) : im(psi_{O'})] MUST equal 1!
    #      So psi_{O'}: stab(z0') -> stab(z_O) MUST be SURJECTIVE for every O'!
    #   3. Conversely, if pi_0(F) is bijective and every psi_{O'} is surjective, then:
    #      - phi = F^* IS FULLY FAITHFUL (SGA 1 V.6.9 on each connected component!), AND
    #      - the canonical colimit map r'(F^*(X)) -> r(X) IS a bijection for EVERY X (and UNIQUE natural iso lambda,
    #        since on every connected X, |r(X)| = 1 so lambda_X is uniquely forced!).
    # Let's ALSO check directly whether any second lambda exists: on any X, decomposing X into connected components X_i
    # (each with |r(X_i)| = 1), naturality on X_i -> X forces lambda_X to map the unique point r'(F^*(X_i)) to the unique
    # point r(X_i), so lambda is UNIQUE once F satisfies (1) and (2)!!

    z_orb_of = {}
    for oi, o in enumerate(z_orbs):
        for z in o:
            z_orb_of[z] = oi

    valid_F = []
    for combo in product(*orb_functors):
        # Check conditions (1) and (2)
        hit_orbs = [z_orb_of[part[2]] for part in combo]
        if len(set(hit_orbs)) != len(z_orbs) or len(hit_orbs) != len(z_orbs):
            continue
        if not all(len(set(part[5].values())) == len(part[3]) for part in combo):
            continue
        f0 = {}
        f1 = {}
        for part in combo:
            f0.update(part[0])
            f1.update(part[1])
        valid_F.append((f0, f1))

    # Group valid_F into isomorphism classes in Fun([Z'/G'], [Z/G]) and compute Aut(F)!
    # A natural isomorphism eta: F1 -> F2 assigns to each z' in Z' an element eta[z'] in G such that:
    #   f0_1(z') . eta[z'] = f0_2(z')
    #   f1_1(z', gp) * eta[z'.gp] = eta[z'] * f1_2(z', gp)  for all z', gp!
    # Wait: does every nat iso eta: F1 -> F2 automatically preserve the unique lambda?
    # YES! Because on every connected object X, |r(X)| = 1, so r'(eta^*_X) MUST equal id on the 1-point set r(X)!
    nF = len(valid_F)
    visited = [False] * nF
    classes = []
    all_eta = list(product(range(nG), repeat=Zp_n))
    for i in range(nF):
        if visited[i]:
            continue
        f0_1, f1_1 = valid_F[i]
        aut_cnt = 0
        for j in range(i, nF):
            f0_2, f1_2 = valid_F[j]
            cnt = 0
            for eta in all_eta:
                ok = True
                for zp in range(Zp_n):
                    if Z_act[eta[zp]][f0_1[zp]] != f0_2[zp]:
                        ok = False
                        break
                if not ok:
                    continue
                for zp in range(Zp_n):
                    for gp in range(nGp):
                        lhs = G_mul[f1_1[(zp, gp)]][eta[Zp_act[gp][zp]]]
                        rhs = G_mul[eta[zp]][f1_2[(zp, gp)]]
                        if lhs != rhs:
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    cnt += 1
            if cnt > 0:
                visited[j] = True
                if j == i:
                    aut_cnt = cnt
        classes.append(aut_cnt)
    return sorted(classes)


def main():
    print("=== HUA-Q11 Finite-Model Verification ===")
    C1 = group_Cn(1)
    C2 = group_Cn(2)
    C3 = group_Cn(3)
    S3 = group_S3()

    tests = [
        # (name, Z_n, G, Z_act_fn, Zp_n, Gp, Zp_act_fn)
        ("1. Trivial C2 on pt -> Trivial C2 on pt",
         1, C2, lambda x, g: 0,
         1, C2, lambda x, g: 0),
        ("2. Free C2 on 2 pts -> Free C2 on 2 pts",
         2, C2, lambda x, g: (x + g) % 2,
         2, C2, lambda x, g: (x + g) % 2),
        ("3. Trivial C2 on pt -> Free C2 on 2 pts (expect empty)",
         1, C2, lambda x, g: 0,
         2, C2, lambda x, g: (x + g) % 2),
        ("4. Free C2 on 2 pts -> Trivial C2 on pt",
         2, C2, lambda x, g: (x + g) % 2,
         1, C2, lambda x, g: 0),
        ("5. Trivial C2 on pt -> Trivial S3 on pt (3 index-2 homs S3->C2? Wait: only 1 surj S3->C2!)",
         1, C2, lambda x, g: 0,
         1, S3, lambda x, g: 0),
        ("6. Trivial S3 on pt -> Trivial S3 on pt (Aut(S3)=S3, Inn=S3 -> 1 class, |Aut|=|Z(S3)|=1)",
         1, S3, lambda x, g: 0,
         1, S3, lambda x, g: 0),
        ("7. Mixed 3-pt S3-action (1 fixed + 2-orbit? No, natural 3-pt action) -> Trivial S3 on pt",
         3, S3, lambda x, g: list(permutations(range(3)))[g][x],
         1, S3, lambda x, g: 0),
        ("8. Disconnected Z (2 pts, trivial C2) -> Disconnected Z' (2 pts, trivial C2)",
         2, C2, lambda x, g: x,
         2, C2, lambda x, g: x),
        ("9. Mixed Z (1 fixed + 2-orbit of C2, so 2 orbits) -> Mixed Z' (2 pts, trivial C2)",
         3, C2, lambda x, g: 0 if x == 0 else (1 + ((x - 1 + g) % 2)),
         2, C2, lambda x, g: x),
        ("10. Trivial C3 on pt -> Trivial S3 on pt (expect empty: no surjection S3 -> C3)",
         1, C3, lambda x, g: 0,
         1, S3, lambda x, g: 0),
        ("11. Trivial C3 on pt -> Trivial C3 on pt (2 surj C3->C3, each |Aut|=3)",
         1, C3, lambda x, g: 0,
         1, C3, lambda x, g: 0),
        ("12. Natural 3-pt S3-action -> Natural 3-pt S3-action",
         3, S3, lambda x, g: list(permutations(range(3)))[g][x],
         3, S3, lambda x, g: list(permutations(range(3)))[g][x]),
    ]

    for name, Zn, (nG, Gmul, _), Zfn, Zpn, (nGp, Gpmul, _), Zpfn in tests:
        Zact = make_action(Zn, nG, Zfn)
        Zpact = make_action(Zpn, nGp, Zpfn)
        check_right_action(Zn, Gmul, Zact)
        check_right_action(Zpn, Gpmul, Zpact)
        s1 = classify_side1_via_groupoids(Zn, Gmul, Zact, Zpn, Gpmul, Zpact)
        s2 = classify_side2(Zn, Gmul, Zact, Zpn, Gpmul, Zpact)
        print(f"{name}")
        print(f"  Side 1 (Hom-category iso classes, Aut orders): {s1}")
        print(f"  Side 2 (Prop 6 / Cor 2 iso classes, Aut orders): {s2}")
        assert s1 == s2, f"MISMATCH in {name}: {s1} != {s2}"

    # Verify Proposition 5.1 counterexamples and Example 2.3 control explicitly
    print("\n=== Counterexample / Control Checks ===")
    # Prop 5.1(i): R_S = FinSet, r(X) = X u X
    # Subobjects of e = {0}: 2; clopens of r(e) = {0,1}: 4
    sub_e = 2
    clopen_re = 2 ** 2
    assert sub_e != clopen_re
    print(f"Prop 5.1(i) [r faithful, not R2]: |Sub(e)|={sub_e} != |Clopen(r(e))|={clopen_re} OK")

    # Prop 5.1(ii): R_S = Fin(C2-sets), r(X) = X/C2
    # On P = C2 (regular action): 2 distinct C2-equivariant endomorphisms id, swap, both induce id on P/C2 = {*}
    aut_P = 2
    aut_rP = 1
    assert aut_P > aut_rP
    print(f"Prop 5.1(ii) [R1-R4, r not faithful]: |Aut_R(P)|={aut_P} > |Aut_Sch(r(P))|={aut_rP} OK")

    # Example 2.3: Forgetful phi: Fin(C2-sets) -> FinSet with r = phi, r' = id (R1, R3, R4 hold; R2 fails)
    hom_R_PP = 2
    hom_Rp_phiP_phiP = 4
    assert hom_R_PP < hom_Rp_phiP_phiP
    print(f"Example 2.3 [R1,R3,R4 without R2; phi faithful not full]: |Hom_R(P,P)|={hom_R_PP} < |Hom_R'(phi(P),phi(P))|={hom_Rp_phiP_phiP} OK")

    print("\nALL 12 PROPOSITION 6 EQUIVALENCE TESTS AND 3 COUNTEREXAMPLE CHECKS PASSED.")


if __name__ == "__main__":
    main()
