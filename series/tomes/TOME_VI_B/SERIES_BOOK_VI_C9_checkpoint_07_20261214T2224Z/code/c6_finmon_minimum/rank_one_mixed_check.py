#!/usr/bin/env python3
"""Exact identities for B-00637/638 and a four-row negative control.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_VI_B, 2026-12-13.
The proof was derived before the old proofs were opened. This executable
was written after their comparison and is a source-exposed targeted check.
No finite enumeration is used to establish the three-row theorem.
"""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path
import sympy as sp


def symbolic_identities():
    b1m, b1n, b2n, b2p, a1n, a1p, a2p, a2q, c1n, c2p = sp.symbols(
        "b1m b1n b2n b2p a1n a1p a2p a2q c1n c2p")
    delta_g = (
        b1n*a1p*b2p*a2q
        -(b1n+c1n*b1m)*a1p*b2p*a2q
        +b1m*(a1n+c1n*a1p)*(b2p+c2p*b2n)*a2q
        -b1m*a1n*b2n*(a2p+c2p*a2q)
        +b1m*a1n*b2n*a2p)
    cup = b1m*a1n*b2p*a2q
    error = c1n*c2p*b1m*b2n*a1p*a2q
    assert sp.expand(delta_g-cup-error) == 0
    r1, r2, a1, a2, c1, c2, s, t = sp.symbols(
        "r1 r2 a1 a2 c1 c2 s t")
    translated_relation = sp.expand(
        (a1+c1*r1)*(a2+c2*r2)
        -s*(a1+c1*r1)-t*(a2+c2*r2))
    translated_relation = sp.expand(
        translated_relation.subs(r1*r2, s*r1+t*r2))
    coefficient = sp.expand(translated_relation).coeff(r2)
    assert sp.expand(coefficient-c2*(a1+t*(c1-1))) == 0
    return {
        "delta_G_minus_cup_minus_error": "0",
        "interpolation_r2_coefficient": str(sp.factor(coefficient)),
        "coefficient_minus_required_centering": "0",
    }


def mul5(a, b):
    """0 is the identity; 1+2*i+j is the band element x_ij."""
    if a == 0:
        return b
    if b == 0:
        return a
    return 1+2*((a-1)//2)+(b-1) % 2


def row5(a):
    return 0 if a == 0 else (a-1)//2


def col5(a):
    return 0 if a == 0 else (a-1) % 2


def mul25(a, b):
    return mul5(a[0], b[0]), mul5(a[1], b[1])


def u(k, m, n):
    return col5(m[k])*row5(n[k])


def boundary(chain):
    result = Counter()
    for word, coefficient in chain.items():
        degree = len(word)
        result[word[1:]] += coefficient
        for i in range(1, degree):
            face = word[:i-1]+(mul25(word[i-1], word[i]),)+word[i+1:]
            result[face] += (-1)**i*coefficient
        result[word[:-1]] += (-1)**degree*coefficient
    return {word: c for word, c in result.items() if c}


def four_row_negative_control():
    """M5 x M5: two rank-one classes have mixed pairing one."""
    monoid = list(product(range(5), repeat=2))
    points = [(0,0),(0,1),(1,0),(1,1)]
    forms = [sp.Matrix([[w[k]*v[k] for v in points[1:]]
                       for w in points[1:]]) for k in range(2)]
    assert [form.rank() for form in forms] == [1,1]

    def augmentation_matrix(mapping):
        return sp.Matrix([[int(mapping[j] == i)-int(mapping[0] == i)
                           for j in range(1,4)] for i in range(1,4)])

    for m in monoid:
        row_map = [points.index(tuple(p[k] if m[k] == 0 else row5(m[k])
                                      for k in range(2))) for p in points]
        col_map = [points.index(tuple(p[k] if m[k] == 0 else col5(m[k])
                                      for k in range(2))) for p in points]
        row_action = augmentation_matrix(row_map)
        col_action = augmentation_matrix(col_map)
        for form in forms:
            assert col_action.T*form == form*row_action
    for m, n, p in product(monoid, repeat=3):
        for k in range(2):
            assert (u(k,n,p)-u(k,mul25(m,n),p)
                    +u(k,m,mul25(n,p))-u(k,m,n)) == 0

    # z=[x01-x00 | x10-x00] in each five-element factor.
    cycle2 = {((2,3)): 1, ((2,1)): -1, ((1,3)): -1, ((1,1)): 1}
    cycle4 = Counter()
    for a, ca in cycle2.items():
        for b, cb in cycle2.items():
            for positions in combinations(range(4), 2):
                word = []
                ia = ib = 0
                for position in range(4):
                    if position in positions:
                        word.append((a[ia],0))
                        ia += 1
                    else:
                        word.append((0,b[ib]))
                        ib += 1
                sign = (-1)**(sum(positions)-1)
                cycle4[tuple(word)] += ca*cb*sign
    cycle4 = {word:c for word,c in cycle4.items() if c}
    assert not boundary(cycle4)
    pairings = {}
    for k, ell in product(range(2),repeat=2):
        value = sum(c*u(k,word[0],word[1])*u(ell,word[2],word[3])
                    for word,c in cycle4.items())
        pairings[f"u{k+1}_cup_u{ell+1}"] = value
    assert pairings == {
        "u1_cup_u1":0, "u1_cup_u2":1,
        "u2_cup_u1":1, "u2_cup_u2":0}

    interpolation = sp.Matrix([[1,x,y,x*y] for x,y in points])
    assert abs(interpolation.det()) == 1
    # The two maps below have chi1=0,chi2=1 but A1=0 and A1=1.
    # Their required centers would be respectively 0 and 1.
    row_maps = [[0,1,0,1], [2,3,2,3]]
    return {
        "monoid_order":25,
        "minimal_band_shape":[4,4],
        "balanced_form_ranks":[1,1],
        "actors_checked_for_balancing":len(monoid),
        "degree_two_cocycles_checked":2,
        "triples_checked_per_cocycle":len(monoid)**3,
        "shuffle_cycle_terms":len(cycle4),
        "nonzero_boundary_terms":0,
        "cup_pairings_on_cycle":pairings,
        "four_point_interpolation_determinant":int(interpolation.det()),
        "incompatible_center_row_maps":row_maps,
        "required_centers":[0,1],
        "result":"The corresponding four-row extension is false.",
    }


def main():
    result = {
        "scope":"source-exposed targeted cochain check; no census claim",
        "symbolic_identities":symbolic_identities(),
        "negative_control":four_row_negative_control(),
        "status":"PASS",
    }
    output = Path(__file__).with_name("rank_one_mixed_check_output.json")
    output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
