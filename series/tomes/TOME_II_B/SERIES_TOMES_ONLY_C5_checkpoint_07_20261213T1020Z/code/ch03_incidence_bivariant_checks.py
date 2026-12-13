#!/usr/bin/env python3
"""Exact post-freeze controls for the incidence and six-operation proof.

These are rational Frobenius-algebra and polynomial checks, not a
computation of geometric Chow groups or of the imported Hodge theorem.
"""
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
from itertools import permutations
from pathlib import Path
import json
import sympy as sp

NS, TR, TOP = 16, 6, 23
# Signatures (1,15) and (2,4); their sum is the K3 signature (3,19).
signs = [1] + [-1]*15 + [1,1] + [-1]*4
def smul(i, j):
    if i == 0:
        return j, sp.Integer(1)
    if j == 0:
        return i, sp.Integer(1)
    if 1 <= i <= 22 and i == j:
        return TOP, sp.Integer(signs[i-1])
    return 0, sp.Integer(0)
def add(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = sp.expand(out.get(k, 0) + v)
        if out[k] == 0:
            del out[k]
    return out
def scale(c, a):
    return {k: sp.expand(c*v) for k, v in a.items() if sp.expand(c*v) != 0}
def mul(a, b):
    out = {}
    for ix, x in a.items():
        for iy, y in b.items():
            target, coefficient = [], x*y
            for i, j in zip(ix, iy):
                z, c = smul(i, j)
                target.append(z)
                coefficient *= c
                if coefficient == 0:
                    break
            if coefficient != 0:
                out = add(out, {tuple(target): coefficient})
    return out
def slot(n, i, basis):
    x = [0]*n
    x[i] = basis
    return {tuple(x): sp.Integer(1)}
def integral(a):
    if not a:
        return sp.Integer(0)
    n = len(next(iter(a)))
    return a.get((TOP,)*n, sp.Integer(0))
def pair(n, i, j, indices):
    out = {}
    for k in indices:
        term = mul(slot(n, i, k), slot(n, j, k))
        out = add(out, scale(signs[k-1], term))
    return out
def iota_pull(a):
    out = {}
    for (i, j, k), v in a.items():
        z, c = smul(j, k)
        if c:
            out = add(out, {(i,z): v*c})
    return out
def diagonal_pull(a):
    out = {}
    for (i,j), v in a.items():
        z,c = smul(i,j)
        if c:
            out = add(out, {(z,): v*c})
    return out

checks = []
def positive(name, condition, **detail):
    checks.append(dict(name=name,kind="positive",passed=bool(condition),**detail))
def negative(name, false_claim, **detail):
    checks.append(dict(name=name,kind="negative_control",passed=not bool(false_claim),**detail))

s,u,b0,b1 = sp.symbols('s u b0 b1')
positive("cusp_normalization", sp.expand(4*(-3*s**2)**3+27*(2*s**3)**2) == 0)
positive("cubic_ordered_root_factorization", sp.expand((u-s)**2*(u+2*s)) == u**3-3*s**2*u+2*s**3)
positive("normalization_parameter_not_a_cusp_semigroup_monomial", not any(2*a+3*b == 1 for a in range(2) for b in range(2)))
negative("wrong_sign_for_the_constant_coefficient_preserves_ordered_roots", sp.expand((u-s)**2*(u+2*s)) == u**3-3*s**2*u-2*s**3)
positive("DCM_inverse_normalizations", sp.Rational(-1,2)*(-2) == 1 and sp.Rational(1,3)*3 == 1)
negative("omitting_inverse_incidence_half_reconstructs_identity", (-1)*(-2) == 1)

placements = Counter(p.index(0) for p in permutations(range(3)))
incidence = Counter()
for i,c in placements.items():
    incidence[[0,1,1][i]] += c
positive("six_permutations_give_2_2_2", dict(placements) == {0:2,1:2,2:2})
positive("ordered_incidence_gives_2_4_and_punctual_gives_6", dict(incidence) == {0:2,1:4} and sum(placements.values()) == 6)

D1,D2 = slot(2,0,1),slot(2,1,1)
divisor_restriction = add(D1,scale(2,D2))
divisor_square = mul(divisor_restriction,divisor_restriction)
g1_test = -2*integral(mul(slot(2,0,TOP),divisor_square))
g2_test = -2*integral(mul(slot(2,1,TOP),divisor_square))
positive("divisor_square_scalars", g1_test == -8 and g2_test == -2,
         g1=str(g1_test),g2=str(g2_test),divisor_self_intersection=1)
negative("minus_four_divisor_square_formula", g1_test == -4)

a = sp.symbols('a1:17')
b = sp.symbols('b1:17')
beta2 = {}
for i in range(1,17):
    beta2=add(beta2,scale(a[i-1],slot(2,0,i)))
    beta2=add(beta2,scale(b[i-1],slot(2,1,i)))
t1,t2=[],[]
for i in range(1,17):
    t1.append(sp.expand(2*integral(mul(mul(slot(2,0,TOP),slot(2,1,i)),beta2))))
    t2.append(sp.expand(4*integral(mul(mul(slot(2,0,i),slot(2,1,TOP)),beta2))))
positive("T1_T2_coefficients_and_index_orientation", all(t1[i]==2*signs[i]*b[i] and t2[i]==4*signs[i]*a[i] for i in range(16)))
variables=list(a)+list(b)
test_matrix=sp.Matrix(t1+t2).jacobian(variables)
positive("divisor_tests_detect_all_32_exceptional_divisor_coordinates",test_matrix.rank()==32,rank=int(test_matrix.rank()))

R={}
matrix=[[sp.Integer((i+1)*(j+1)+(1 if i==j else 0)) for j in range(16)] for i in range(16)]
for left,right in [(0,1),(0,2),(1,2)]:
    for i in range(16):
        for j in range(16):
            R=add(R,scale(matrix[i][j],mul(slot(3,left,i+1),slot(3,right,j+1))))
matched=True
for i in range(16):
    for j in range(16):
        tester=mul(mul(slot(3,0,TOP),slot(3,1,i+1)),slot(3,2,j+1))
        got=2*integral(mul(tester,R))
        matched &= got == 2*signs[i]*signs[j]*matrix[i][j]
positive("all_256_G_divisor_pair_contractions",matched,cases=256)

q=pair(2,0,1,range(17,23))
positive("transcendental_diagonal_trace_is_six",diagonal_pull(q)==scale(6,slot(1,0,TOP)))
A,C=sp.symbols('A C')
first={}
for i in range(3): first=add(first,scale(A,slot(3,i,TOP)))
for i,j in [(0,1),(0,2),(1,2)]: first=add(first,scale(C,pair(3,i,j,range(17,23))))
restricted=iota_pull(first)
expected=add(add(scale(A,slot(2,0,TOP)),scale(2*A+6*C,slot(2,1,TOP))),scale(2*C,q))
positive("full_iota_contraction",restricted==expected)
g1=sp.expand(-2*integral(mul(slot(2,0,TOP),restricted)))
g2=sp.expand(-2*integral(mul(slot(2,1,TOP),restricted)))
positive("corrected_G1_G2_final_scalars",g1==-4*A-12*C and g2==-2*A,g1=str(g1),g2=str(g2))
final_matrix=sp.Matrix([g2,g1]).jacobian([A,C])
positive("two_final_tests_force_A_and_C_zero",final_matrix.det()==24,determinant=str(final_matrix.det()))
negative("discarding_transcendental_trace_preserves_detection",sp.Matrix([[-2,0],[-4,0]]).det()!=0)
negative("G1_alone_forces_both_constants_zero",not(g1.subs({A:-3,C:1})==0 and (-3,1)!=(0,0)))
exceptional_witness={next(iter(slot(2,0,1))):sp.Integer(1)}
exceptional_T2=4*integral(mul(mul(slot(2,0,1),slot(2,1,TOP)),exceptional_witness))
negative("first_component_tests_can_replace_exceptional_elimination",exceptional_T2==0,
         note="formal DCM witness beta1=0, beta2=d1 on first factor; its T2 test is nonzero")

assert all(c['passed'] for c in checks),checks
out={
 'created_utc':datetime.now(timezone.utc).isoformat(),
 'model':'Inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
 'provenance':'After first-save SHA6d6df8e92a63ad60b95d450d6ac1bd62df11b5d1735c504d50d93e853c98a322; before inherited target correction proof',
 'code_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
 'algebra':'Rational surface Frobenius algebra: dim NS16 signature(1,15), dim T6 signature(2,4), unit, top class with trace1',
 'positive_count':sum(c['kind']=='positive' for c in checks),
 'negative_count':sum(c['kind']=='negative_control' for c in checks),
 'all_passed':all(c['passed'] for c in checks),'checks':checks,
 'limits':'Exact formal polynomial/cohomology-algebra controls. No computed Chow group, generic Hodge theorem, geometric map or specialization theorem.'}
destination=Path(__file__).resolve().parents[1]/'records/CH03_INCIDENCE_BIVARIANT_CHECKS.json'
destination.parent.mkdir(parents=True,exist_ok=True)
destination.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['positive_count','negative_count','all_passed']}))
