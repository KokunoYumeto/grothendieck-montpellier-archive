"""Independent symbolic differential-operator check of the actual apolar example.

Root has seen statements, its scalar preread derivation, inherited proof fragments,
and S2's complete frozen proof/results. No independence of mathematical exposure
is claimed. This program is written from differential-operator definitions and
uses SymPy, independently of S2's dependency-free coefficient arithmetic.
"""
import argparse, datetime, functools, hashlib, json, math
from pathlib import Path
import sympy as S

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True);a=ap.parse_args()
 assert not a.output.exists()
 started=datetime.datetime.now(datetime.timezone.utc).isoformat()
 X,Y,t=S.symbols('X Y t')
 F=X*(X+Y)**2*(X+2*Y)*(X+3*Y)
 checks=[]
 def check(name,value):
  if not value:raise AssertionError(name)
  checks.append(name)
 def act(ax,ay,power):
  value=S.diff(F,X,ax,Y,ay)
  for _ in range(power):value=S.diff(value,X)+t*S.diff(value,Y)
  return S.expand(value)
 def gram(k):
  return S.Matrix([[act(2*k-i-j,i+j,5-2*k) for j in range(k+1)] for i in range(k+1)])
 B1=gram(1);B2=gram(2)
 cubic=7*t**3-29*t**2-51*t-23
 G=26+204*t+660*t**2+1136*t**3+1122*t**4+612*t**5+144*t**6
 check('degree_two_determinant',S.expand(B2.det()-1728*cubic)==0)
 check('degree_one_determinant',S.expand(B1.det()+144*G)==0)
 check('degree_one_negative_determinant_all_positive_parameters',all(x>0 for x in S.Poly(G,t).all_coeffs()))
 check('top_trace',S.expand(act(0,0,5)-120*F.subs({X:1,Y:t}))==0)
 ranks=[]
 for k in range(6):
  polys=[S.Poly(S.diff(F,X,k-i,Y,i),X,Y) for i in range(k+1)]
  C=S.Matrix([[p.coeff_monomial(X**(5-k-j)*Y**j) for p in polys] for j in range(6-k)])
  ranks.append(C.rank())
 check('actual_derivative_map_ranks',ranks==[1,2,3,3,2,1])
 monic=S.Poly(cubic,t,modulus=11).monic()
 residues=[int(monic.eval(i))%11 for i in range(11)]
 check('all_eleven_residues',[3,2,5,7,3,10,1,4,3,4,2]==residues)
 check('separate_finite_field_factorization',S.Poly(cubic,t,modulus=11).is_irreducible is True)
 check('strict_real_root_bracket',cubic.subs(t,5)==-128 and cubic.subs(t,6)==139)
 primitive={}
 for parameter in (1,100):
  data={'degree_zero_value':int(act(0,0,5).subs(t,parameter))}
  check('positive_degree_zero_'+str(parameter),data['degree_zero_value']>0)
  for k,B in ((1,B1),(2,B2)):
   images=[S.Poly(act(k-i,i,6-2*k).subs(t,parameter),X,Y) for i in range(k+1)]
   K=S.Matrix([[p.coeff_monomial(X**(k-1-j)*Y**j) for p in images] for j in range(k)])
   kernel=K.nullspace()
   check('primitive_line_dimension_'+str(k)+'_'+str(parameter),len(kernel)==1)
   v=kernel[0]
   denominator=S.ilcm(*[z.q for z in v]);integers=[int(denominator*z) for z in v]
   divisor=functools.reduce(math.gcd,[abs(z) for z in integers])
   integers=[z//divisor for z in integers]
   if next(z for z in integers if z)!=abs(next(z for z in integers if z)):
    integers=[-z for z in integers]
   v=S.Matrix(integers)
   check('primitive_equation_'+str(k)+'_'+str(parameter),K*v==S.zeros(k,1))
   norm=int(((-1)**k*(v.T*B.subs(t,parameter)*v))[0])
   data['degree_'+str(k)]={'primitive_integral_coordinates':integers,'signed_norm':norm,'ordinary_matrix':[[int(z) for z in B.subs(t,parameter).row(i)] for i in range(k+1)]}
  check('degree_one_positive_'+str(parameter),data['degree_1']['signed_norm']>0)
  primitive[str(parameter)]=data
 check('all_primitive_signs_at_one',primitive['1']['degree_2']['signed_norm']>0)
 check('negative_middle_primitive_at_one_hundred',primitive['100']['degree_2']['signed_norm']<0)
 check('exact_independent_primitive_norms',[
  primitive['1']['degree_zero_value'],primitive['1']['degree_1']['signed_norm'],
  primitive['1']['degree_2']['signed_norm'],primitive['100']['degree_2']['signed_norm']
 ]==[5760,351360,70272,-12087553002825768211224])
 raw=[S.Poly(F,X,Y).coeff_monomial(X**(5-j)*Y**j) for j in range(6)]
 bad=S.Matrix([[raw[i+j]+raw[i+j+1] for j in range(3)] for i in range(3)])
 bad_det=int(bad.det());good_det=int(B2.det().subs(t,1))
 check('wrong_factorial_normalization_rejected',bad_det!=good_det and bad_det==-7824 and good_det==-165888)
 wrong_sign=-primitive['1']['degree_1']['signed_norm']
 check('missing_primitive_minus_rejected',wrong_sign==-351360 and wrong_sign<0)
 result={
  'started_utc':started,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
  'method':'SymPy ordinary differential operators; derivative-map ranks; actual differential annihilator kernels. Distinct from the S2 integer-polynomial program.',
  'sympy_version':S.__version__,'source_program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
  'polynomial':str(S.expand(F)),'ordinary_moments':[int(act(5-j,j,0)) for j in range(6)],
  'hilbert_ranks':ranks,'degree_two_matrix':[[str(z) for z in B2.row(i)] for i in range(3)],
  'degree_two_determinant':str(S.factor(B2.det())),'degree_one_determinant':str(S.factor(B1.det())),
  'mod11_residues':residues,'primitive_checks':primitive,
  'expected_failed_controls':{'wrong_factorial_determinant':bad_det,'correct_determinant':good_det,'missing_minus_degree_one_value':wrong_sign},
  'assertion_count':len(checks),'assertions':checks,'all_passed':True,
  'scope':'Exact example corroboration. The all-rational and all-positive conclusions use the written proof; this is not a new independent mathematical reproof.'
 }
 a.output.parent.mkdir(parents=True,exist_ok=True)
 with a.output.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
 print(json.dumps(result,indent=2))

if __name__=='__main__':main()
