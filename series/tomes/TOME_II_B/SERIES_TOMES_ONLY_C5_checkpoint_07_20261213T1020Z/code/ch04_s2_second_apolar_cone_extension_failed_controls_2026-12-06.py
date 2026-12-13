"""Exact failed controls for abstract shortcuts, not counterexamples to S2.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not separately exposed,
TOME_II_B, same-model reproof, no human verification.
The derivation was frozen before this verification; no new source lookup.
"""
import json
import sympy as sp

T,X,Y=sp.symbols('T X Y')
r=sp.expand(X*Y*(X+Y)*(X+2*Y)*(2*X+5*Y))
q=sp.diff(r,Y);p=r+T*q
def hessian_order2(f,variables,monomials):
    out=[]
    for a in monomials:
        row=[]
        for b in monomials:
            z=f
            for variable,power in zip(variables,[x+y for x,y in zip(a,b)]):z=sp.diff(z,variable,power)
            row.append(z)
        out.append(row)
    return sp.Matrix(out)
def matrix_strings(M):return [[str(M[i,j]) for j in range(M.cols)] for i in range(M.rows)]
binary_basis=[(2,0),(1,1),(0,2)]
B=hessian_order2(r,[X,Y],binary_basis)/12
assert sp.expand(B.det())==21*X**3+25*X**2*Y-31*X*Y**2-99*Y**3
binary=[]
for a,b,v,expected_det,expected_square in [(1,1,(-1053,992,-357),-84,100884),(3,1,(-9539,9004,-3243),600,-19721400)]:
    M=B.subs({X:a,Y:b});v=sp.Matrix(v)
    assert M.det()==expected_det and (v.T*M*v)[0]==expected_square
    primitive=[(v.T*M*sp.Matrix(z))[0] for z in [(a,b,0),(0,a,b)]]
    assert primitive==[0,0]
    H=sp.hessian(r,[X,Y]).subs({X:a,Y:b})
    assert H.det()<0 and r.subs({X:a,Y:b})>0 and M[:2,:2].det()<0
    binary.append({'point':[a,b],'volume':str(r.subs({X:a,Y:b})),'first_hessian':matrix_strings(H),'first_hessian_determinant':str(H.det()),
                   'middle_matrix_divided_by_12':matrix_strings(M),'middle_determinant_divided_by_12_cubed':str(M.det()),
                   'middle_inertia':[2,1,0] if M.det()<0 else [1,2,0],
                   'primitive_vector':[str(x) for x in v],'primitive_pairings':[str(x) for x in primitive],
                   'primitive_square_divided_by_12':str((v.T*M*v)[0])})

ternary_basis=[(0,2,0),(0,1,1),(0,0,2),(1,1,0),(1,0,1)]
P=hessian_order2(p,[T,X,Y],ternary_basis).subs({X:3,Y:1})/12
A0=sp.Matrix([[4,23,52],[23,52,77],[52,77,60]])
A1=sp.Matrix([[4,11,19],[11,19,20],[19,20,0]])
C=sp.Matrix([[23,52],[52,77],[77,60]])
assert P[:3,:3]==A0+T*A1 and P[:3,3:]==C and P[3:,3:]==sp.zeros(2)
v=sp.Matrix([-2809,2624,-933]);assert C.T*v==sp.zeros(2,1) and C.rank()==2
slope=(v.T*A1*v)[0];intercept=(v.T*A0*v)[0]
assert slope==1888722 and intercept==-1685400
# Preserve the first failed validation: structural equality of a factored
# expression and an expanded one was too strong. Check their exact difference.
assert sp.expand(P.det()-intercept-slope*T)==0
root=sp.Rational(-intercept,slope);assert root==sp.Rational(280900,314787) and sp.Rational(1,2)<root<1
ternary=[]
for t in [sp.Integer(1),sp.Rational(1,2)]:
    H=sp.hessian(p,[T,X,Y]).subs({T:t,X:3,Y:1});M=P.subs(T,t)
    assert H.det()>0 and H[:2,:2].det()<0 and p.subs({T:t,X:3,Y:1})>0
    remaining=intercept+slope*t
    assert M.det()==remaining
    ternary.append({'point':[str(t),'3','1'],'volume':str(p.subs({T:t,X:3,Y:1})),'first_hessian':matrix_strings(H),
                    'first_hessian_determinant':str(H.det()),'first_hessian_inertia':[1,2,0],
                    'middle_matrix_divided_by_12':matrix_strings(M),'middle_determinant_divided_by_12_power5':str(M.det()),
                    'middle_inertia':[3,2,0] if remaining>0 else [2,3,0]})
assert sp.diff(p,T,2)==0
linear_factors=[X,Y,X+Y,X+2*Y,2*X+5*Y];weights=[0,1,1,2,5]
rankone_det=sp.prod(linear_factors)+T*sum(weights[i]*sp.prod(linear_factors[:i]+linear_factors[i+1:]) for i in range(5))
assert sp.expand(rankone_det-p)==0
Hq=sp.hessian(q,[X,Y]).subs({X:3,Y:1})
assert Hq.det()<0 and A1.det()==-99 and A1[:2,:2].det()<0

result={'provenance':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not separately exposed, TOME_II_B, same-model reproof, no human verification',
        'source_status':'Own extension after the previously disclosed classical-source exposure; no new lookup; no project proof exposure.',
        'scope':'Failed abstract shortcuts only. The full exterior module in S2 is not identified with these smaller apolar algebras.',
        'r':str(r),'q':str(q),'p':str(p),'binary_controls':binary,'square_zero_controls':ternary,
        'square_zero_identity':'partial_T^2 p=0, verified exactly','rank_one_determinantal_identity':'verified exactly by the determinant-lemma expansion',
        'higher_lefschetz_zero_T':str(root),'kernel_C_transpose_vector':[str(x) for x in v],
        'remaining_scalar_intercept':str(intercept),'remaining_scalar_slope':str(slope),
        'image_q_first_hessian':matrix_strings(Hq),'image_q_first_hessian_determinant':str(Hq.det()),'image_q_middle_inertia':[2,1,0],
        'all_exact_assertions_passed':True,'S2_counterexample_claimed':False}
print(json.dumps(result,indent=2))
