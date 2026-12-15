#!/usr/bin/env python3
"""Own exact controls before opening the new Picard05 proof or program."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sympy as sp

started = datetime.now(timezone.utc).isoformat()
B = Path(__file__).resolve().parents[1]
R = B/"records"
checks = []
details = {}
def require(name, test, value=None):
    assert bool(test), name
    checks.append({"name":name,"passed":True})
    if value is not None:
        details[name] = value
def poly_equal(left, right):
    return sp.expand(left-right) == 0
x,y,z,w,t,a,b,u = sp.symbols("x y z w t a b u")
F = x*y-t*z*w
node = F.subs(z,1)
variables = (x,y,t,w)
J = sp.groebner([node]+[sp.diff(node,v) for v in variables], *variables)
require("first_affine_node_Jacobian_ideal",list(J)==list(variables),[str(v) for v in J])
node2 = F.subs(w,1)
J2 = sp.groebner([node2]+[sp.diff(node2,v) for v in (x,y,t,z)],x,y,t,z)
require("second_affine_node_Jacobian_ideal",list(J2)==[x,y,t,z],[str(v) for v in J2])
require("x_unit_chart_is_regular_linear_equation",sp.diff(F.subs(x,1),y)==1)
require("y_unit_chart_is_regular_linear_equation",sp.diff(F.subs(y,1),x)==1)
G1 = sp.groebner([node,t-x*b,1-u*x],u,y,t,x,w,b,order="lex")
sat1 = [p.as_expr() for p in G1.polys if not p.as_expr().has(u)]
target1 = [y-w*b,t-x*b]
H1 = sp.groebner(target1,y,t,x,w,b,order="lex")
S1 = sp.groebner(sat1,y,t,x,w,b,order="lex")
require("first_blowup_chart_saturation",list(H1)==list(S1),[str(v) for v in S1])
G2 = sp.groebner([node,x-t*a,1-u*t],u,x,w,t,y,a,order="lex")
sat2 = [p.as_expr() for p in G2.polys if not p.as_expr().has(u)]
H2 = sp.groebner([x-t*a,w-y*a],x,w,t,y,a,order="lex")
S2 = sp.groebner(sat2,x,w,t,y,a,order="lex")
require("second_blowup_chart_saturation",list(H2)==list(S2),[str(v) for v in S2])
first_map = {x:x,y:w*b,t:x*b,w:w}
second_map = {x:t*a,y:y,t:t,w:y*a}
require("first_chart_maps_into_node",sp.expand(node.subs(first_map,simultaneous=True))==0)
require("second_chart_maps_into_node",sp.expand(node.subs(second_map,simultaneous=True))==0)
for symbol in variables:
    transformed = second_map[symbol].subs({t:x*b,y:w*b,a:1/b},simultaneous=True)
    require("chart_overlap_"+str(symbol),sp.simplify(transformed-first_map[symbol])==0)
require("exceptional_first_chart_affine_line",all(
    sp.expand(first_map[v].subs({x:0,w:0}))==0 for v in variables))
require("exceptional_second_chart_affine_line",all(
    sp.expand(second_map[v].subs({t:0,y:0}))==0 for v in variables))
require("ideal_transition_has_positive_unit_degree",sp.simplify(first_map[t]/first_map[x])==b)
require("inverse_ideal_transition",sp.simplify(second_map[x]/second_map[t])==a)
transition_controls = []
for m in range(1,9):
    # e_beta=b^k e_alpha: f_alpha(b)=b^k f_beta(1/b).
    positive_exponents = [m-j for j in range(m+1)]
    negative_exponents = [-m-j for j in range(m+3)]
    require("positive_transition_sections_"+str(m),
            sorted(positive_exponents)==list(range(m+1)))
    require("negative_transition_has_no_global_section_"+str(m),
            all(k<0 for k in negative_exponents))
    transition_controls.append({"m":m,"ideal_degree":m,"divisor_degree":-m,
        "positive_section_monomials":[str(b**k) for k in sorted(positive_exponents)],
        "negative_degree_argument":"For every integer j>=0, -m-j<0; the finite list is only a sign check."})
details["transition_controls"] = transition_controls
gluing = sp.Matrix([[1,-1]])
require("special_Picard_degree_kernel",gluing.nullspace()==[sp.Matrix([1,1])],
        {"map":[[1,-1]],"kernel":[[1,1]],"cokernel_zero":True})
n,c,d = sp.symbols("n c d")
P0 = (n+1)**2
Pgen = (n+c+1)*(n+d+1)
Psp = 2*(n+c+2)*(n+c+1)/2-(n+c+1)
require("special_union_Hilbert_polynomial",poly_equal(Psp,(n+c+1)**2),str(sp.expand(Psp)))
require("generic_Hilbert_difference",poly_equal(Pgen-P0,(c+d)*n+c*d+c+d))
require("generic_zero_locus_under_sum_zero",poly_equal((Pgen-P0).subs(d,-c),-c*c))
require("special_Hilbert_difference",poly_equal(Psp-P0,2*c*n+c*c+2*c))
finite_pairs = []
for i in range(-5,6):
    for j in range(-5,6):
        equal = sp.Poly(sp.expand((Pgen-P0).subs({c:i,d:j})),n).is_zero
        assert bool(equal) == (i==j==0)
        finite_pairs.append({"a":i,"b":j,"same_polynomial":bool(equal)})
require("finite_integral_Hilbert_countercontrols",len(finite_pairs)==121)
details["finite_integral_Hilbert_pairs"] = finite_pairs
q = sp.symbols("q")
b2 = -4*(q+1)
b4 = 2*q
b6 = 0
b8 = -q*q
c4 = sp.expand(b2*b2-24*b4)
c6 = sp.expand(-b2**3+36*b2*b4-216*b6)
discriminant = sp.expand(-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6)
require("Legendre_c4",poly_equal(c4,16*(q*q-q+1)),str(c4))
require("Legendre_discriminant",poly_equal(discriminant,16*q*q*(q-1)**2),str(discriminant))
require("Weierstrass_identity",poly_equal(c4**3-c6**2,1728*discriminant))
j = c4**3/discriminant
varying_difference = sp.factor(j.subs(q,2+t)-1728)
expected = 64*t*t*(t+3)**2*(2*t+3)**2/((t+1)**2*(t+2)**2)
require("nonconstant_j_exact_identity",sp.simplify(varying_difference-expected)==0,str(varying_difference))
require("nonconstant_j_leading_term",sp.limit(varying_difference/t**2,t,0)==1296)
require("special_elliptic_discriminant",discriminant.subs(q,2)==64)
G = sp.Matrix([[0,1,1],[1,0,1],[1,1,0]])
require("three_visible_special_classes_independent",G.det()==2,{"matrix":[[int(z) for z in row] for row in G.tolist()],"determinant":2,
    "limit":"These three visible classes are not asserted to exhaust the special Neron-Severi group."})
k = sp.symbols("k",integer=True,nonzero=True)
generic_axes = sp.Matrix([[0,1],[1,0]])
square = (sp.Matrix([[k,k]])*generic_axes*sp.Matrix([k,k]))[0]
require("nonextendible_diagonal_square_obstruction",sp.expand(square)==2*k*k,
        {"generic_square":str(square),"special_diagonal_square":0,
         "geometry":"Constancy of intersection, generic non-isogeny and numerical pullback are prose proofs, not certified by this matrix."})
record = {"started_at_utc":started,"finished_at_utc":datetime.now(timezone.utc).isoformat(),
    "credit":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B",
    "effort":"not exposed","phase":"Own arithmetic and chart controls before new Picard05 proof/code reading",
    "exposure":"The root product idea, old Picard packets, and the author's INITIAL status message are known. The status announces powers and a negative conic product; neither their proof nor their programs has been opened, and neither new extension is used here.",
    "checks":checks,"passed":len(checks),"failed":0,"details":details,
    "limits":"The finite checks do not prove normality, the Picard functor decomposition, closedness, non-Q-Cartierness or the full numerical image. Those require the root written proof and human imports. The negative-transition sign formula is uniform; its finite lists are controls only.",
    "code_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "implementation_incident":"All arithmetic assertions first passed, but JSON serialization stopped on SymPy integer entries of the displayed matrix. The partial text was retained separately, matrix entries converted explicitly to Python integers, and serialization now completes before the output file is opened. A tautological identity-matrix assertion was removed before this record; it supplied no evidence for the geometric pullback step.",
    "central_mutations":False,"strict_movement_added":0}
out = R/"PICARD_NON_Q_CARTIER_ROOT_CONTROLS_01.json"
serialized = json.dumps(record,ensure_ascii=False,indent=2)+"\n"
with out.open("x") as f:
    f.write(serialized)
out.chmod(0o444)
print(json.dumps({"passed":len(checks),"sha256":hashlib.sha256(out.read_bytes()).hexdigest(),
    "finished_at_utc":record["finished_at_utc"]},indent=2))
