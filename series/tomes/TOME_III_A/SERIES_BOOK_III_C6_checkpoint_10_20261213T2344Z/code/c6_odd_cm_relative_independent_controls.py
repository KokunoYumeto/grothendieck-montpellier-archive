#!/usr/bin/env python3
"""Definition-based finite controls for the four odd-CM gate statements.

No project source, target proof, or other worker output is read.
Finite abelian models test natural restriction, relative quotients,
arithmetic matching, and the need for the stated hypotheses.
Quadratic-ring calculations test the explicit local Cayley families.
These controls do not certify the accepted actual CM image theorem.
"""

from itertools import product
from collections import deque


def check(condition, message):
    if not condition:
        raise AssertionError(message)


MODULI = (8, 5, 3, 7, 11)
ZERO = (0,) * len(MODULI)


def add(a, b):
    return tuple((x+y) % n for x, y, n in zip(a, b, MODULI))


def sub(a, b):
    return tuple((x-y) % n for x, y, n in zip(a, b, MODULI))


def axis(i, value=1):
    return tuple(value % n if j == i else 0
                 for j, n in enumerate(MODULI))


def action(a):
    signs = (-1, -1, 1, -1, 1)
    return tuple(s*x % n for s, x, n in zip(signs, a, MODULI))


def span(generators):
    seen = {ZERO}
    queue = deque(seen)
    while queue:
        a = queue.popleft()
        for g in generators:
            b = add(a, g)
            if b not in seen:
                seen.add(b)
                queue.append(b)
    return seen


def group_from_axes(allowed):
    return set(product(*(range(n) if i in allowed else (0,)
                         for i, n in enumerate(MODULI))))


def qmul(x, y, modulus, kind):
    a, b = x
    c, d = y
    if kind == 3:  # omega^2+omega+1=0
        return (a*c-b*d) % modulus, (a*d+b*c-b*d) % modulus
    return (a*c-b*d) % modulus, (a*d+b*c) % modulus


def qconj(x, modulus, kind):
    a, b = x
    return ((a-b) % modulus, -b % modulus) if kind == 3 else (a % modulus, -b % modulus)


def qnorm(x, modulus, kind):
    a, b = x
    return (a*a-a*b+b*b) % modulus if kind == 3 else (a*a+b*b) % modulus


def qinv(x, modulus, kind):
    d = pow(qnorm(x, modulus, kind), -1, modulus)
    return tuple(d*a % modulus for a in qconj(x, modulus, kind))


def qpow(x, power, modulus, kind):
    out = (1, 0)
    while power:
        if power & 1:
            out = qmul(out, x, modulus, kind)
        x = qmul(x, x, modulus, kind)
        power >>= 1
    return out


def cayley(t, modulus, kind):
    j = (1, 2) if kind == 3 else (0, 1)
    numerator = ((1+t*j[0]) % modulus, t*j[1] % modulus)
    denominator = ((1-t*j[0]) % modulus, -t*j[1] % modulus)
    return qmul(numerator, qinv(denominator, modulus, kind), modulus, kind)


def main():
    names = ("R", "P", "T", "U", "V")
    allowed = ({0, 1, 2, 3, 4}, {0, 2, 3, 4},
               {0, 3, 4}, {0, 4}, {0})
    groups = [group_from_axes(a) for a in allowed]
    arithmetic = [{x for x in e if x[0] in (0, 4)} for e in groups]
    sizes = [len(e) for e in groups]
    check(sizes == [9240, 1848, 616, 88, 8], "chain sizes")
    indices = [sizes[i]//sizes[i+1] for i in range(4)]
    check(indices == [5, 3, 7, 11], "odd quotient orders")
    for e in groups:
        check({action(x) for x in e} == e, "G-stable subgroup")
    print("PASS: G-stable finite chain sizes", sizes, "with odd successive indices", indices)

    relative_orders = []
    for axes, e, h in zip(allowed, groups, arithmetic):
        generators = [sub(action(axis(i)), axis(i)) for i in axes]
        generators += [axis(0, 4)] + [axis(i) for i in axes if i != 0]
        denominator = span(generators)
        check(denominator <= e and h <= denominator, "relative denominator")
        relative_orders.append(len(e)//len(denominator))
    check(relative_orders == [2] * 5, "relative pro-two quotients")
    print("PASS: relative quotients by [G,E](E intersection H) all have order 2.")

    for target in (2, 4, 8, 16):
        coefficient_sets = []
        for e, h in zip(groups, arithmetic):
            coefficients = []
            for k in range(target):
                if 8*k % target:
                    continue
                if not all(k*x[0] % target == k*action(x)[0] % target for x in e):
                    continue
                if not all(k*x[0] % target == 0 for x in h):
                    continue
                coefficients.append(k)
            coefficient_sets.append(coefficients)
        check(all(c == [0, target//2] for c in coefficient_sets),
              "invariant arithmetic-trivial characters")
    print("PASS: restriction is bijective for all invariant arithmetic-trivial C2,C4,C8,C16 characters.")

    # Original domain N = R x C2 x C2. These are its eight F2 characters.
    original_characters = list(product((0, 1), repeat=3))
    kernels = []
    for e in groups:
        kernels.append({c for c in original_characters
                        if all(c[0]*x[0] % 2 == 0 for x in e)})
    sigma_model = {(0, a, b) for a, b in product((0, 1), repeat=2)}
    check(all(k == sigma_model for k in kernels), "fixed original character kernel")
    print("PASS: the SAME original eight-character domain has the same four-character restriction kernel at all five levels.")

    t, u, v = groups[2:]
    ht, hu, hv = arithmetic[2:]
    joint = lambda x: (x[4], x[3])
    check({joint(x) for x in t} == set(product(range(11), range(7))), "full joint image")
    check({joint(x) for x in ht} == {joint(x) for x in t}, "actual arithmetic joint image")
    check({x[3] for x in t} == {x[3] for x in ht} == set(range(7)), "harmonic image")
    check({x[4] for x in u} == {x[4] for x in hu} == set(range(11)), "cubic image on harmonic kernel")
    check(len(t)//len(u) == len(ht)//len(hu) == 7, "arithmetic harmonic indices")
    check(len(u)//len(v) == len(hu)//len(hv) == 11, "arithmetic cubic indices")
    for x in t:
        a = axis(3, x[3])
        check(a in ht and sub(x, a) in u, "internal factorization")
    print("PASS: exact joint image C11 x C7; arithmetic and full indices agree (7 then 11).")
    print("PASS: every T element factors as U times an element of T intersection H.")

    for kind in (3, 4):
        counts = []
        for level in range(1, 6):
            modulus = 5**level
            image = {cayley(t0, modulus, kind) for t0 in range(0, modulus, 5)}
            check(len(image) == 5**(level-1), "injective Cayley family")
            check(all(qnorm(x, modulus, kind) == 1 for x in image), "exact finite norm")
            check(all((x[0] % 5, x[1] % 5) == (1, 0) for x in image), "principal units")
            if kind == 3:
                cubes = {qpow(x, 3, modulus, kind) for x in image}
                check(len(cubes) == len(image), "cube injectivity on principal 5-units")
            counts.append(len(image))
        print(f"PASS: quadratic order {kind}, principal norm-one Cayley counts mod 5^n:", counts)
    gaussian_residue = {x for x in product(range(5), repeat=2) if qnorm(x, 5, 4) == 1}
    eisenstein_residue = {x for x in product(range(5), repeat=2) if qnorm(x, 5, 3) == 1}
    check(len(gaussian_residue) == 4 and len(eisenstein_residue) == 6, "residue norm groups")
    for a, b in product(range(5), repeat=2):
        check((a*a+b*b) % 5 == (a+2*b)*(a-2*b) % 5, "retained split Gaussian factors")
    print("PASS: Gaussian split factors are retained; residue norm groups have orders 4 and 6.")

    adverse = []
    check(12 != 4 and 12//3 == 4, "ordinary relative quotient differs")
    adverse.append("R=C4 x C3, E=C4, trivial action/arithmetic: pro-two quotients agree, ordinary relative quotients do not.")
    check(all(x % 2 == 0 for x in (0, 2)) and 1 % 2 != 0, "even quotient changes restriction")
    adverse.append("E=2C4 in R=C4 has even quotient; the nonzero F2 character of R restricts to zero on E.")
    diagonal = {(x, x) for x in range(3)}
    check({x for x, _ in diagonal} == {y for _, y in diagonal} == set(range(3)), "separate surjectivity")
    check({y for x, y in diagonal if x == 0} == {0}, "joint image required")
    adverse.append("The diagonal C3 in C3 x C3 has both projections onto but has trivial second image on the first kernel.")
    bad_t, bad_u, bad_h = set(range(3)), {0}, {0}
    bad_internal_product = {(u0+h0) % 3 for u0 in bad_u for h0 in bad_h}
    check(len(bad_t)//len(bad_u) == 3 and len(bad_h)//len(bad_h & bad_u) == 1
          and bad_internal_product != bad_t, "arithmetic-image hypothesis is necessary")
    adverse.append("With T=C3, U=1, H=1, the full image is onto but arithmetic matching and the arithmetic index claim fail.")
    internal_product = {add(x, h) for x in groups[-1] for h in arithmetic[0]}
    check(internal_product == groups[0], "internal R factorization in the adverse model")
    lifted_product = {(x, 0) for x in internal_product}
    check((ZERO, 1) not in lifted_product and len(lifted_product)*2 == 2*len(groups[0]),
          "outer semidirect factor persists")
    adverse.append("In G=R semidirect C2, U and H lie in R: the internal T factorization does not give G=UH.")
    check(all(qpow(x, 4, 5, 4) == (1, 0) for x in gaussian_residue), "odd coefficient not odd order")
    adverse.append("The Gaussian coefficient prime 5 has residue norm group C4, with trivial odd-primary part; odd coefficient is not odd order.")
    check(len({3*x % 9 for x in range(9)}) == 3 and len({3*x % 5 for x in range(5)}) == 5,
          "cube automorphism requires prime-to-three")
    adverse.append("Cubing C9 is not onto, whereas cubing C5 is bijective; the infinite cubic witness deliberately uses principal pro-5 units.")
    for i, message in enumerate(adverse, 1):
        print(f"ADVERSE {i:02d}: {message}")
    print("ALL CHECKS PASS. Finite models do not establish the accepted actual CM image or an infinite theorem by enumeration.")


if __name__ == "__main__":
    main()
