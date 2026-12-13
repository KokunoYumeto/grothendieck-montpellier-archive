#!/usr/bin/env python3
"""Exact local coefficient checks; no claim to validate virtual localization."""
from pathlib import Path
import json
import sympy as S

base = Path(__file__).resolve().parents[1]
x, y, d, u, v, s, c1, c2, aa, ka = S.symbols('x y delta u v s c1 c2 alpha_sq K_alpha')
checks = []

def check(name, value, negative=False):
    value = bool(value)
    checks.append({'name': name, 'negative_control': negative, 'passed': value})
    if not value:
        raise AssertionError(name)

def e(t, roots):
    return S.prod(t + r for r in roots)

chi = lambda a: 1 + 9*a*(a-1)//2
check('Riemann_Roch_values', [chi(1), chi(2), chi(-1)] == [1, 10, 10])
check('length_two', 20-3*9+9 == 2)
check('hyperplane_degrees', [2*(2-1)*9//2, 1*(1-1)*9//2] == [9, 0])
check('virtual_dimension_and_exponent', (40-27, 7+2-(40-27)) == (13, -4))

# Chern roots of U are u,v; roots of N are 0,-delta.
raw1 = (x-1)**(-9)*e(x-1,[-u,-v])/e(x-1,[0,d]) * (1-x)**10/e(1-x,[u,v])
raw2 = -(1+y)**10/e(-1-y,[u,v]) * (1+y)**(-9)*e(1+y,[-u,-v])/e(1+y,[0,d])
check('full_order_one_ratio', S.cancel(raw1 + 1/(1-x-d)) == 0)
check('full_order_two_ratio', S.cancel(raw2 + 1/(1+y+d)) == 0)
check('no_negative_length_variable_poles', e(-1,[0,d]) != 0 and e(1,[0,d]) != 0)
check('positive_length_trivial_summand_top_chern', e(0,[0,u]) == 0)

g1 = S.diff(-(x*x-c1*x+c2)/(1-d-x),x,2).subs(x,0)/2
g2 = S.diff(-(y*y-c1*y+c2)/(1+d+y),y,2).subs(y,0)/2
def chow_two(z):
    return S.expand(S.series(z.subs({d:s*d,c1:s*c1,c2:s*s*c2}),s,0,3).removeO()).coeff(s,2)
F = -d*d+2*c1*d-c2
check('order_one_coefficient', S.simplify(chow_two(g1)-F) == 0)
check('order_two_coefficient', S.simplify(chow_two(g2)-F) == 0)

# Pullback exact sequence: c1(U)=-k1-k2-E, c2(U)=k1*k2+E*k2.
E,k1,k2 = S.symbols('E k1 k2')
pulled = S.expand(F.subs({d:E,c1:-k1-k2-E,c2:k1*k2+E*k2}))
check('tautological_pullback', pulled == -3*E**2-2*E*k1-3*E*k2-k1*k2)
# rho_*E^2=-Delta, rho_*E=0, Delta*(a1+a2)^2=4 alpha^2.
# k1*k2*(a1+a2)^2 integrates to 2*(K alpha)^2.
tested = (-3*(-4*aa) - 2*ka**2)/2
check('general_tested_value', S.expand(tested) == 6*aa-ka**2)
check('orthogonal_value_six', tested.subs(ka,0) == 6*aa)
check('both_orders_twelve', (2*tested).subs(ka,0) == 12*aa)

check('reject_wrong_exceptional_push_sign', (3*(-4*aa)-2*ka**2)/2 != tested, True)
check('reject_forgetting_degree_two_cover', 2*tested != tested, True)
check('reject_nonorthogonal_six', tested.subs({aa:1,ka:1}) != 6, True)
check('reject_dropping_fixed_euler', chow_two(S.diff(-1/(1-d-x),x,2).subs(x,0)/2) != F, True)
check('reject_wrong_tau_rank_sign', S.cancel(-raw1+1/(1-x-d)) != 0, True)
check('reject_all_distributions_as_nonzero', e(0,[0,u]) != u, True)

out = {'scope':'Exact conditional local middle-coefficient computation, not a validation of virtual class, localization, universality, or global Bloch claim.',
       'positive':sum(not c['negative_control'] for c in checks),
       'negative':sum(c['negative_control'] for c in checks),
       'checks':checks,'all_passed':all(c['passed'] for c in checks)}
dest=base/'records/CH03_QUOT_MIDDLE_EXACT_CONTROLS.json'
dest.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k != 'checks'},indent=2))
