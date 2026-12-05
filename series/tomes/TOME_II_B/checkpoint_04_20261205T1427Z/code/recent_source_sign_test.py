#!/usr/bin/env python3
"""Exact control for the primitive pairing on E x E.

This verifies the arithmetic of an explicit geometrically identified subring;
it is not a proof of the general Hodge standard theorem.
Author: GPT-6 Astra (OpenAI), ChatGPT Pro mode, TOME_II_B/recent_sources.
"""
import json
from fractions import Fraction

def wedge(x, y):
    out = {}
    for a, va in x.items():
        for b, vb in y.items():
            if set(a) & set(b):
                continue
            inv = sum(i > j for i in a for j in b)
            c = tuple(sorted(a + b))
            out[c] = out.get(c, Fraction(0)) + (-1)**inv * va * vb
    return {k: v for k, v in out.items() if v}

def coeff(x):
    return x.get((0, 1, 2, 3), Fraction(0))

def matrix_pair(x, y):
    # Derived from transverse fiber intersection, squares zero.
    return x[0]*y[1] + x[1]*y[0]

cases = []
for a in range(1, 8):
    for b in range(1, 8):
        L = {(0, 1): Fraction(a), (2, 3): Fraction(b)}
        D = {(0, 1): Fraction(a), (2, 3): Fraction(-b)}
        primitive = coeff(wedge(L, D))
        unsig = coeff(wedge(D, D))
        ample = coeff(wedge(L, L))
        assert primitive == matrix_pair((a,b),(a,-b)) == 0
        assert unsig == matrix_pair((a,-b),(a,-b)) == -2*a*b
        assert ample == matrix_pair((a,b),(a,b)) == 2*a*b
        assert -unsig > 0
        cases.append({'a':a,'b':b,'L_D':int(primitive),'D_squared':int(unsig),'signed_D_squared':int(-unsig),'L_squared':int(ample)})

# Control explicitly asks whether the erroneous signless positivity survives.
false_formula_passes = all(c['D_squared'] > 0 for c in cases)
assert false_formula_passes is False
print(json.dumps({'status':'PASS','scope':'explicit fiber-divisor subring on E x E','methods':['exterior algebra wedge','intersection matrix'],'cases':len(cases),'primitive_cases':sum(c['L_D']==0 for c in cases),'correct_signed_positive_cases':sum(c['signed_D_squared']>0 for c in cases),'false_signless_control_passes':false_formula_passes,'example_very_ample_3_by_3':next(c for c in cases if c['a']==c['b']==3),'example_unscaled_primitive_D':{'L':'3F1+3F2','D':'F1-F2','L_D':0,'D_squared':-2,'signed_D_squared':2}},indent=2))
