"""Exact finite controls for the recovered scalar/tensor chapter.

Written from polynomial definitions. These finite computations supplement the
proofs; they are not certificates of the universal statements.
"""
from fractions import Fraction
from math import factorial,prod
from pathlib import Path
import datetime, hashlib, json

def binomial(x,n):
    value=Fraction(1)
    for j in range(n):value*=Fraction(x-j,j+1)
    return value

checks=0
for n in range(8):
    for x in range(-8,9):
        for y in range(-8,9):
            left=binomial(x+y,n)
            right=sum((binomial(x,i)*binomial(y,n-i) for i in range(n+1)),Fraction())
            assert left==right,(n,x,y,left,right)
            checks+=1
negative=binomial(2,2)-binomial(1,2)-binomial(1,2)
assert negative==1 # The false primitive coaddition fails.
denominator=prod(factorial(n) for n in range(8))
assert denominator==125411328000

closed=[]
for p in [2,3,5,7]:
    def P(x):return x**p-x
    def U(x):
        q,r=divmod(P(x),p);assert r==0;return q
    def V(x):
        u=U(x);q,r=divmod(u**p-u,p);assert r==0;return q
    def F(x):return p*U(x)*V(x)
    for x in range(p**3):
        c=Fraction(P(x)**2,p)
        assert c.denominator==1 and c.numerator%p==0
        assert V(x)==Fraction(U(x)**p-U(x),p)
    assert U(0)**2%p==0 and U(p)**2%p==1
    assert all(P(x)%p==0 for x in range(p))
    # X^p-X has nonzero leading coefficient even though every F_p-value is0.
    polynomial={p:1,1:-1}
    assert polynomial[p]%p==1
    mixed=F(p+p*p)-F(p)-F(p*p)+F(0)
    assert mixed%(p*p)==(-p)%(p*p)
    assert mixed%(p*p)!=0
    assert (U(p+p*p)-U(p)-U(p*p))%(p*p)==0
    assert (V(p+p*p)-V(p)-V(p*p))%p==0
    closed.append({'p':p,'integer_value_checks':p**3,
                   'division_residues_same_input_class':[U(0)**2%p,U(p)**2%p],
                   'forced_coaddition_mixed_residue_mod_p_squared':mixed%(p*p),
                   'required_binary_tensor_residue':0,
                   'nonzero_actual_null_polynomial_leading_coefficient':polynomial[p]%p})

out=Path(__file__).resolve().parents[1]/'records/C2_INTEGRATION/INTEGER_SCALAR_CONTROLS_RECONSTRUCTED.json'
result={'executed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'binomial_coaddition_exact_fraction_cases':checks,
 'bounded_newton_basis_leading_diagonal':[str(Fraction(1,factorial(n))) for n in range(8)],
 'bounded_basis_determinant':str(Fraction(1,denominator)),
 'negative_control_false_primitive_binomial_coaddition_difference':str(negative),
 'closed_component_controls':closed,'failures':0,
 'scope':'Finite exact arithmetic controls, not a universal proof or formal verification.',
 'prior_execution_metadata':'Reconstructed after executor loss. Prior analogous control execution was06:17:21.140306UTC; this file reports only the current actual run.'}
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
