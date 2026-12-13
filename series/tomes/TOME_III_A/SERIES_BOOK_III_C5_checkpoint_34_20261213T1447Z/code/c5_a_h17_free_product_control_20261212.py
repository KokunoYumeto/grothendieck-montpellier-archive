"""Exact presentation controls for H17; this does not certify a GT action."""
from pathlib import Path
from datetime import datetime, timezone
from fractions import Fraction as Q
import hashlib, json

IDENTITY = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root'
OUT = Path(__file__).resolve().parents[1] / 'records/C5_root/h17_reconstruction_review_20261212/free_product_control_01'
started = datetime.now(timezone.utc).isoformat()
checks = []
negatives = []

def nf(word, orders):
    result = []
    for tag, exponent in word:
        order = orders[tag]
        if order:
            exponent %= order
        if not exponent:
            continue
        if result and result[-1][0] == tag:
            exponent += result.pop()[1]
            if order:
                exponent %= order
        if exponent:
            result.append((tag, exponent))
    return tuple(result)

def mul(orders, *words):
    return nf([syllable for word in words for syllable in word], orders)

def inv(word, orders):
    return nf([(tag, -exponent) for tag, exponent in reversed(word)], orders)

def power(word, exponent, orders):
    if exponent < 0:
        return power(inv(word, orders), -exponent, orders)
    result = ()
    while exponent:
        if exponent & 1:
            result = mul(orders, result, word)
        word = mul(orders, word, word)
        exponent //= 2
    return result

def sub(word, images, orders):
    return mul(orders, *(power(images[tag], exponent, orders) for tag, exponent in word))

def conj(g, w, orders):
    return mul(orders, g, w, inv(g, orders))

def comm(g, h, orders):
    return mul(orders, g, h, inv(g, orders), inv(h, orders))

def check(name, actual, expected):
    assert actual == expected, (name, actual, expected)
    checks.append(name)

def reject(name, actual, mutant):
    assert actual != mutant, (name, actual, mutant)
    negatives.append(name)

B = (2, 3)
s, r = ((0, 1),), ((1, 1),)
u = mul(B, power(r, -1, B), s)
v = mul(B, s, power(r, 2, B))
x, y = power(u, 2, B), power(v, 2, B)
check('braid_relation', mul(B, u, v, u), mul(B, v, u, v))
check('central_quotient', power(mul(B, u, v), 3, B), ())
check('s_definition', mul(B, u, v, u), s)
check('frame_swap', conj(s, x, B), y)
check('u_conjugates_y', conj(inv(u, B), y, B), mul(B, inv(x, B), inv(y, B)))
check('coloured_relation', power(mul(B, u, y), 2, B), ())
c0 = mul(B, inv(u, B), s)
jd, jz = conj(c0, u, B), conj(c0, y, B)
check('j_d', jd, mul(B, inv(x, B), s))
check('j_z', jz, x)
check('j_a', mul(B, jz, jd), s)
check('j_d_squared', power(jd, 2, B), mul(B, inv(x, B), inv(y, B)))
reject('wrong_j_d_order', jd, mul(B, s, inv(x, B)))
reject('wrong_j_d_square_sign', power(jd, 2, B), mul(B, x, inv(y, B)))

R = (2, 0)
a, d = ((0, 1),), ((1, 1),)
z = mul(R, a, inv(d, R))
S = (conj(d, a, R), z)
iota = (a, inv(d, R))
t = (a, mul(R, d, a))
for index, w in enumerate((a, d, z)):
    check(f'swap_involution_{index}', sub(sub(w, S, R), S, R), w)
check('swap_d', sub(d, S, R), z)
check('swap_z', sub(z, S, R), d)
check('R_relation', power(mul(R, z, d), 2, R), ())
for index, w in enumerate((a, d)):
    check(f't_involution_{index}', sub(sub(w, t, R), t, R), w)
    lhs = sub(sub(sub(w, iota, R), t, R), iota, R)
    check(f'outer_generators_commute_{index}', lhs, conj(a, sub(w, t, R), R))
    check(f'swap_outer_class_{index}', conj(inv(d, R), sub(w, S, R), R), sub(sub(w, t, R), iota, R))
outer_images = ((1, 0), (-1, 0), (1, 1), (-1, 1))
check('four_distinct_abelianized_images', len(set(outer_images)), 4)
reject('swap_is_not_inversion_on_abelianization', outer_images[3], outer_images[1])

def K0_coordinates(word):
    """Schreier traversal with coset representatives 1,d, in C2*Z."""
    parity, Z, D = 0, 0, 0
    for tag, exponent in word:
        if tag == 0:
            assert exponent == 1
            Z += 1 if parity == 0 else -1
            parity ^= 1
        else:
            step = 1 if exponent > 0 else -1
            for unused in range(abs(exponent)):
                if step == 1 and parity == 1:
                    D += 1
                if step == -1 and parity == 0:
                    D -= 1
                parity ^= 1
    assert parity == 0
    return Z, D

check('K0_basis_z', K0_coordinates(z), (1, 0))
check('K0_basis_d2', K0_coordinates(power(d, 2, R)), (0, 1))
check('K0_conjugated_z', K0_coordinates(conj(d, z, R)), (-1, -1))

F = (0, 0)
X, Y = ((0, 1),), ((1, 1),)

def E_coordinates(word):
    """Direct index-two Schreier traversal in the free group on X,Y."""
    parity, values = 0, [0, 0, 0]
    for tag, exponent in word:
        if tag == 1:
            values[1 + parity] += exponent
        else:
            step = 1 if exponent > 0 else -1
            for unused in range(abs(exponent)):
                if step == 1 and parity == 1:
                    values[0] += 1
                if step == -1 and parity == 0:
                    values[0] -= 1
                parity ^= 1
    assert parity == 0
    return tuple(values)

fwords = [comm(power(X, n, F), power(Y, m, F), F)
          for n, m in ((1, 1), (2, 1), (-1, 1), (3, -2), (-3, 2), (5, 3))]
fwords += [conj(X, fwords[0], F), conj(Y, fwords[0], F),
           mul(F, fwords[0], fwords[3]), comm(fwords[0], X, F)]
for index, fw in enumerate(fwords):
    E = E_coordinates(fw)
    check(f'E_exponent_constraints_{index}', (E[0], E[1] + E[2]), (0, 0))
    c = E[1]
    target = sub(fw, (d, power(z, 2, R)), R)
    check(f'K0_cubic_cover_coordinates_{index}', K0_coordinates(target), (4*c, 2*c))
    check(f'j_h_conjugacy_{index}', sub(fw, (x, mul(B, inv(x, B), inv(y, B))), B),
          conj(inv(u, B), sub(fw, (x, y), B), B))
check('commutator_E_sign', E_coordinates(fwords[0]), (0, -1, 1))
reject('opposite_cover_coefficient', K0_coordinates(sub(fwords[0], (d, power(z, 2, R)), R)), (4, 2))

for index, beta_word in enumerate((X, Y, mul(F, X, Y), fwords[0], fwords[3])):
    beta = sub(beta_word, (x, y), B)
    theta_beta = conj(s, beta, B)
    formal_f = mul(B, theta_beta, inv(beta, B))
    check(f'frame_coboundary_{index}', conj(beta, s, B), mul(B, inv(formal_f, B), s))

def T(w):
    return 2 * (w + 6) / (w - 2)

for q in (Q(2), Q(3, 2), Q(3), Q(5, 2), Q(4), Q(-2), Q(-3, 2)):
    w = q*q + 1/(q*q)
    normalized = (q-1)/(q+1)
    other_normalized = (-q-1)/(-q+1)
    check(f'quartet_reciprocal_{q}', normalized * other_normalized, Q(1))
    check(f'quartet_coordinate_{q}', normalized**2 + normalized**-2, T(w))
    check(f'cusp_swap_involution_{q}', T(T(w)), w)
check('fixed_base_coordinate', T(Q(6)), Q(6))
check('fixed_order_two_coordinate', T(Q(-2)), Q(-2))
reject('wrong_mobius_constant', 2*(Q(6)+4)/(Q(6)-2), Q(6))

OUT.mkdir(parents=True, exist_ok=False)
record = dict(started_at_utc=started, completed_at_utc=datetime.now(timezone.utc).isoformat(),
    identity=IDENTITY, code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    positive_assertions=len(checks), negative_controls=len(negatives), checks=checks,
    rejected_mutants=negatives, passed=True,
    method='Reduced normal forms in C2*C3 and C2*Z; separate Schreier coset traversals; exact rational Mobius calculations.',
    limitations=['No finite word is asserted to be a GT element.',
                 'No GT automorphism, profinite geometric compatibility, or coefficient equality c=rho is certified.',
                 'This is a new presentation control written after source exposure, not a new independent theorem re-proof.'],
    new_independent_procedure_credit=0, theorem_admission=False)
(OUT/'EXECUTION.json').write_text(json.dumps(record, indent=2)+'\n')
print(json.dumps(record, indent=2))
