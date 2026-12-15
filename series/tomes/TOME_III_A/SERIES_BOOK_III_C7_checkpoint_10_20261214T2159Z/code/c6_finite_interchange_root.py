"""Fresh exact finite interchange controls, C6 root, 13 December 2026.

All matrices are tuples over Z/n. The map is reconstructed by simultaneous
right-generator traversal, then checked on *all* pairs. No old control program
is imported. Finite matrix identities do not certify GT realizability.
"""
from collections import deque
from datetime import datetime, timezone
import json
from pathlib import Path


def ident(n):
    return (1, 0, 0, 1)


def mat(v, n):
    return tuple(x % n for x in v)


def mul(a, b, n):
    return ((a[0]*b[0]+a[1]*b[2]) % n,
            (a[0]*b[1]+a[1]*b[3]) % n,
            (a[2]*b[0]+a[3]*b[2]) % n,
            (a[2]*b[1]+a[3]*b[3]) % n)


def inv(a, n):
    assert (a[0]*a[3]-a[1]*a[2]) % n == 1
    return mat((a[3], -a[1], -a[2], a[0]), n)


def power(a, k, n):
    if k < 0:
        return power(inv(a, n), -k, n)
    b = ident(n)
    while k:
        if k & 1:
            b = mul(b, a, n)
        a = mul(a, a, n)
        k //= 2
    return b


def comm(a, b, n):
    return mul(mul(mul(a, b, n), inv(a, n), n), inv(b, n), n)


def generated(gens, n):
    seen = {ident(n)}
    todo = deque(seen)
    while todo:
        a = todo.popleft()
        for g in gens:
            b = mul(a, g, n)
            if b not in seen:
                seen.add(b)
                todo.append(b)
    return seen


def center(group, n):
    return {a for a in group if all(mul(a, b, n) == mul(b, a, n)
                                   for b in group)}


def conjugate(g, a, n):
    return mul(mul(g, a, n), inv(g, n), n)


checks = []


def check(name, condition, **detail):
    if not condition:
        raise AssertionError(name)
    checks.append(dict(name=name, passed=True, **detail))


U = (1, 1, 0, 1)
L8 = mat((1, 0, -1, 1), 8)
R = mat((0, -1, 1, -1), 8)
X, Y = power(U, 2, 8), power(L8, 2, 8)
Z = mat((-1, 0, 0, -1), 8)
C = comm(X, Y, 8)
S3 = mat((0, 1, -1, 0), 3)
i3 = mat(tuple(-x for x in S3), 3)
j3 = conjugate(U, i3, 3)
minus3 = mat((-1, 0, 0, -1), 3)
I8, I3 = ident(8), ident(3)

SL8 = {(a,b,c,d) for a in range(8) for b in range(8)
       for c in range(8) for d in range(8) if (a*d-b*c) % 8 == 1}
SL3 = {(a,b,c,d) for a in range(3) for b in range(3)
       for c in range(3) for d in range(3) if (a*d-b*c) % 3 == 1}
K2 = {a for a in SL8 if mat(a, 2) == ident(2)}
K4 = {a for a in SL8 if mat(a, 4) == ident(4)}
P = generated([X, R], 8)
check('group_orders_from_definitions',
      (len(SL8), len(K2), len(K4), len(P), len(SL3)) == (384,64,8,192,24),
      orders=[len(SL8),len(K2),len(K4),len(P),len(SL3)])
check('P_is_full_preimage_of_order_three_mod_two',
      P == {a for a in SL8 if mat(a, 2) in generated([mat(R,2)],2)})

normal = {}
formula_ok = True
for i in range(4):
    for j in range(4):
        for k in range(2):
            for ell in range(2):
                a = mul(mul(mul(power(X,i,8),power(Y,j,8),8),
                            power(C,k,8),8),power(Z,ell,8),8)
                scalar = 5**k * (-1)**ell
                formula_ok &= a == mat((scalar*(1-4*i*j),scalar*2*i,
                                         scalar*(-2*j),scalar),8)
                check_unique = a not in normal
                assert check_unique
                normal[a] = (i,j,k,ell)
check('64_distinct_normal_forms_exhaust_K2',
      len(normal) == 64 and set(normal) == K2 and formula_ok)
check('source_relations',
      C == (5,0,0,5) and power(X,4,8) == power(Y,4,8) == I8
      and power(C,2,8) == power(Z,2,8) == power(R,3,8) == I8
      and C in center(K2,8) and Z in center(K2,8)
      and conjugate(R,X,8) == Y
      and conjugate(R,Y,8) == mul(mul(Z,inv(Y,8),8),inv(X,8),8)
      and power(mul(X,R,8),3,8) == Z)
check('target_relations',
      power(i3,2,3) == power(j3,2,3) == comm(i3,j3,3) == minus3
      and conjugate(U,j3,3) == mul(i3,j3,3)
      and generated([i3,U],3) == SL3)

# Build a candidate map without using any normal-form assignment.
pairs = [(X,i3),(inv(X,8),inv(i3,3)),(R,U),(inv(R,8),inv(U,3))]
mapping = {I8:I3}
todo = deque([I8])
transitions = 0
while todo:
    a = todo.popleft()
    for source, target in pairs:
        b, c = mul(a,source,8), mul(mapping[a],target,3)
        transitions += 1
        if b in mapping:
            assert mapping[b] == c
        else:
            mapping[b] = c
            todo.append(b)
check('generator_traversal_is_consistent',
      set(mapping) == P and set(mapping.values()) == SL3,
      vertices=len(mapping), directed_transitions=transitions)
all_products = sum(mapping[mul(a,b,8)] == mul(mapping[a],mapping[b],3)
                   for a in P for b in P)
check('all_pair_homomorphism_identities', all_products == 192**2,
      checked=all_products)
check('prescribed_generator_images',
      mapping[X] == i3 and mapping[R] == U and mapping[C] == minus3
      and mapping[Y] == j3 and mapping[Z] == minus3)

kernel = {a for a in P if mapping[a] == I3}
kernel_gens = [mul(Z,C,8),mul(power(X,2,8),C,8),mul(power(Y,2,8),C,8)]
check('kernel_has_exact_three_involution_generators',
      len(kernel) == 8 and generated(kernel_gens,8) == kernel
      and all(power(a,2,8) == I8 for a in kernel_gens))
check('kernel_generators_central_in_K2_but_not_all_in_P',
      all(a in center(K2,8) for a in kernel_gens)
      and any(a not in center(P,8) for a in kernel_gens))
scalar3 = (3,0,0,3)
plane = {mat((1+4*a,4*b,4*c,1+4*a),8)
         for a in range(2) for b in range(2) for c in range(2)
         if (a+b+c) % 2 == 0}
check('kernel_intrinsic_formula',
      kernel == plane | {mul(scalar3,a,8) for a in plane}
      and kernel & K4 == plane and len(plane) == 4)
check('K4_sign_is_a_plus_b_plus_c',
      all(mapping[mat((1+4*a,4*b,4*c,1+4*a),8)] == power(minus3,a+b+c,3)
          for a in range(2) for b in range(2) for c in range(2)))
commutators = {comm(a,b,8) for a in P for b in P}
derived = generated(list(commutators),8)
center2 = center(K2,8)
check('derived_center_intersection_is_K4',
      len(derived) == 32 and len(center2) == 16 and derived & center2 == K4)
check('inverse_image_of_target_center',
      {a for a in P if mapping[a] in {I3,minus3}} == center2)

# The quotient-kernel gate follows for every scalar frame sign and every H in K4.
gate_tests = 0
for tau in range(2):
    for H in K4:
        equal_signs = mapping[H] == power(minus3,tau,3)
        defect = mul(power(C,tau,8),inv(H,8),8)
        assert equal_signs == (defect in plane)
        gate_tests += 1
check('finite_defect_gate_for_all_K4_inputs', True, cases=gate_tests)

# Sign replacement in either argument of each tested commutator is exact.
# This supports the algebraic proof for every profinite commutator word;
# it does not replace that proof or assume the two-cycle for arbitrary words.
central_sign_tests = 0
for a in SL3:
    for b in SL3:
        assert comm(a,b,3) == comm(mul(minus3,a,3),b,3)
        assert comm(a,b,3) == comm(a,mul(minus3,b,3),3)
        central_sign_tests += 2
check('central_sign_controls', True, cases=central_sign_tests)
check('negative_kernel_choice_5I_is_not_trivial', C not in kernel)
check('negative_ambient_centrality', conjugate(R,kernel_gens[1],8) != kernel_gens[1])

output = dict(
    actor='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C6 / TOME_III_A / root',
    time_utc=datetime.now(timezone.utc).isoformat(),
    scope='Exact finite matrix enumeration and homomorphism; no GT-realizability claim',
    independent_implementation='Written from matrix definitions; no predecessor code imported',
    count=len(checks), passed=all(c['passed'] for c in checks), checks=checks,
    map_table=[dict(source=list(a),image=list(mapping[a])) for a in sorted(P)],
    kernel=[list(a) for a in sorted(kernel)],
    defect_plane=[list(a) for a in sorted(plane)])
out = Path(__file__).with_suffix('.json')
out.write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({k:output[k] for k in ['time_utc','count','passed','scope']}))
