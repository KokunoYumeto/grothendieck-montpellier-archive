#!/usr/bin/env python3
"""Definition-based symbolic matrix checks for the zero-coordinate lemma.

This verifies polynomial calculations, not a GT relation or the theorem.
The proof's projective equality is supplied by the exact canonical modular
corollary; its use at each coefficient prime is a mathematical argument.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sympy as sp

started = datetime.now(timezone.utc).isoformat()
a,b,d,t = sp.symbols('a b d t')
U = sp.Matrix([[1,1],[0,1]])
L = sp.Matrix([[1,0],[-1,1]])
V = sp.Matrix([[a,b],[d,2-a]])
braid = sp.expand(U*V*U-V*U*V)
assert sp.expand(braid[1,0]+d*(d+1)) == 0
det_relation = sp.expand(V.det()-1)
assert sp.expand(det_relation+(a-1)**2+b*d) == 0
V_normalized = V.subs({d:-1,b:(a-1)**2})
D = sp.Matrix([[1,1-a],[0,1]])
assert sp.simplify(D*U*D.inv()-U) == sp.zeros(2)
assert sp.simplify(D*L*D.inv()-V_normalized) == sp.zeros(2)
E = sp.diag(1,2)
assert E*(U**2)*E.inv() == U
assert E*(L**2)*E.inv() == L**4
assert (U*L**2)**2 == -sp.eye(2)
aa,bb,cc,dd = sp.symbols('aa bb cc dd')
F = sp.Matrix([[aa,bb],[cc,dd]])
negative = E*F*E.inv()+F
assert sp.solve(list(negative),[aa,bb,cc,dd]) == {aa:0,bb:0,cc:0,dd:0}
positive = E*F*E.inv()-F
assert sp.solve(list(positive),[bb,cc]) == {bb:0,cc:0}
F_diagonal = sp.diag(t,1/t)
V_diagonal = sp.simplify(F_diagonal.inv()*L*F_diagonal)
assert V_diagonal == sp.Matrix([[1,0],[-t**2,1]])
diagonal_braid = sp.simplify(U*V_diagonal*U-V_diagonal*U*V_diagonal)
assert sp.expand(diagonal_braid[1,0]) == t**2-t**4
assert sp.simplify(diagonal_braid.subs(t,1)) == sp.zeros(2)
assert sp.simplify(diagonal_braid.subs(t,-1)) == sp.zeros(2)
assert diagonal_braid.subs(t,2) != sp.zeros(2)
out = Path(__file__).resolve().parents[1]/'records/C5_root/harmonic_scalar_square_review_20261213/ROOT_INTERTWINER_SYMBOLIC_RUN.json'
payload = {'actual_actor':'/root','published_identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','started_at_utc':started,'finished_at_utc':datetime.now(timezone.utc).isoformat(),'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'sympy_version':sp.__version__,'braid_lower_left':str(braid[1,0]),'determinant_minus_one':str(det_relation),'negative_eigenmatrix_only_zero':True,'positive_eigenmatrix_diagonal':True,'diagonal_braid_lower_left':str(diagonal_braid[1,0]),'t_equals_2_negative_control_rejected':True,'all_assertions_passed':True,'scope':'Exact polynomial and rational matrix identities. No GT membership or infinite-group assertion is inferred.'}
with out.open('x') as stream:
    json.dump(payload,stream,indent=2);stream.write('\n')
print(json.dumps({'path':str(out),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'at_utc':payload['finished_at_utc'],'all_assertions_passed':True}))
