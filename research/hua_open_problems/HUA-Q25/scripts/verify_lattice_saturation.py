"""Independent finite-ordinal check of the complete lattice L_n saturation lower bound
for HUA-Q25 (Question 8.2).

For each finite n, builds the closure system L_n on X_n = {a*, c*} U {p_0..p_{n+1}} U {q_0..q_{n+1}},
computes the full saturation hierarchy K_0, K_1, ... under arbitrary meets and joins
starting from {A, B, C, D}, verifies K_m subseteq T_m at every stage m, and verifies that
P_n = {p_0..p_n} lies in the (binary meet, binary join)-closure of {A, B, C, D} while
first appearing at a stage >= n (in fact exact stage 2n+1 or similar, never < n).
"""

def build_lattice(n):
    elems = ['a*', 'c*'] + [f'p{i}' for i in range(n + 2)] + [f'q{i}' for i in range(n + 2)]

    def close(S):
        S = set(S)
        changed = True
        while changed:
            changed = False
            # Rule 1: downward closure
            for i in range(n + 1, 0, -1):
                if f'p{i}' in S and f'p{i-1}' not in S:
                    S.add(f'p{i-1}'); changed = True
                if f'q{i}' in S and f'q{i-1}' not in S:
                    S.add(f'q{i-1}'); changed = True
            # Rule 2: c* -> p0
            if 'c*' in S and 'p0' not in S:
                S.add('p0'); changed = True
            # Rule 3: a*, p_i -> q_i (all i <= n+1)
            if 'a*' in S:
                for i in range(n + 2):
                    if f'p{i}' in S and f'q{i}' not in S:
                        S.add(f'q{i}'); changed = True
            # Rule 4: c*, q_i -> p_{i+1} (all i <= n)
            if 'c*' in S:
                for i in range(n + 1):
                    if f'q{i}' in S and f'p{i+1}' not in S:
                        S.add(f'p{i+1}'); changed = True
        return frozenset(S)

    A = frozenset({'a*'})
    B = frozenset(f'q{i}' for i in range(n + 2))
    C = frozenset({'c*', 'p0'})
    D = frozenset(f'p{i}' for i in range(n + 2))

    # Verify A, B, C, D are closed
    for name, X in [('A', A), ('B', B), ('C', C), ('D', D)]:
        assert close(X) == X, f"{name} not closed!"

    def is_tame(S, gamma):
        p_part = S & D
        q_part = S & B
        P_gamma = frozenset(f'p{i}' for i in range(min(gamma, n + 1) + 1))
        Q_gamma = frozenset(f'q{i}' for i in range(min(gamma, n + 1) + 1))
        p_ok = (p_part <= P_gamma) or (p_part == D)
        q_ok = (q_part <= Q_gamma) or (q_part == B)
        return p_ok and q_ok

    # Compute full saturation K_m under ALL meets (intersections) and ALL joins (closed unions)
    # Note: in a finite lattice, arbitrary nonempty meets/joins are generated in 1 step by subsets
    K = {A, B, C, D}
    P_n = frozenset(f'p{i}' for i in range(n + 1))
    assert close(P_n) == P_n

    first_seen = {}
    for x in K:
        first_seen[x] = 0

    m = 0
    while True:
        # Check K_m subseteq T_m
        for S in K:
            assert is_tame(S, m), f"n={n}, m={m}: {sorted(S)} is NOT {m}-tame!"
        if P_n in K:
            pn_stage = first_seen[P_n]
            break
        # Build K_{m+1}: all arbitrary meets (including empty = X_n) and arbitrary joins (including empty = {})
        # of subsets of K_m. Since K_m is small or moderate, compute closure under pairwise meets/joins?
        # Careful: in 1 saturation step, we take ALL subsets of K_m!
        # Wait: every subset intersection of a finite family is just a finite intersection,
        # which is obtained by closing K_m under binary intersection (gives ALL arbitrary nonempty intersections)
        # plus X_n (empty intersection). Similarly, every union of a subset of K_m is obtained by closing
        # raw unions under binary union (plus empty union), then applying close()!
        all_intersections = {frozenset(elems)}  # empty meet = top
        frontier = set(K)
        all_intersections |= frontier
        while True:
            new = set()
            for x in list(all_intersections):
                for y in K:
                    z = x & y
                    if z not in all_intersections:
                        new.add(z)
            if not new:
                break
            all_intersections |= new

        all_raw_unions = {frozenset()}  # empty join = bottom
        all_raw_unions |= K
        while True:
            new = set()
            for x in list(all_raw_unions):
                for y in K:
                    z = x | y
                    if z not in all_raw_unions:
                        new.add(z)
            if not new:
                break
            all_raw_unions |= new
        all_joins = {close(u) for u in all_raw_unions}

        K_next = K | all_intersections | all_joins
        for x in K_next - K:
            first_seen[x] = m + 1
        assert K_next != K, f"Stalled before reaching P_{n}!"
        K = K_next
        m += 1

    # Also verify explicit binary (meet, join) generation of P_0..P_n
    P_cur = C & D
    assert P_cur == frozenset({'p0'})
    for alpha in range(n):
        Q_cur = close(P_cur | A) & B
        assert Q_cur == frozenset(f'q{i}' for i in range(alpha + 1))
        P_cur = close(Q_cur | C) & D
        assert P_cur == frozenset(f'p{i}' for i in range(alpha + 2))
    assert P_cur == P_n

    return pn_stage, len(K)

if __name__ == '__main__':
    print("n | first stage of P_n (all meets & joins) | |K_stage| | lower bound n")
    print("--+----------------------------------------+-----------+--------------")
    for n in range(1, 9):
        st, sz = build_lattice(n)
        assert st >= n, f"Failed bound at n={n}: got {st}"
        print(f"{n} | {st:38d} | {sz:9d} | >= {n} (PASS)")
