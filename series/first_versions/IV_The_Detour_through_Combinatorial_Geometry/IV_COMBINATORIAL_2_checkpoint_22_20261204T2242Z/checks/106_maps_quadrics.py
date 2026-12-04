"""Exact coefficient, interpolation and degeneration checks for the70 insert."""
from pathlib import Path
import json
import sympy as S

a,b,c,t,x,y,z,h,eps=S.symbols('a b c t x y z h eps')
A,B,C,U,V,W,L,M,N,D=S.symbols('A B C U V W L M N D')
gold=t*t+t-1
def red(p):return S.rem(S.expand(p),gold,t)
def substitute(p,v):return S.expand(p.subs(dict(zip((x,y,z),v)),simultaneous=True))
checks=[]
def ok(name,test,detail):
    assert bool(test),name
    checks.append({'check':name,'passed':True,'detail':detail})
gamma=(a+2)*(b+2)-2
phi=x*x+y*y+z*z-gamma*y*z-b*x*(y+z)-x-y-z
generators=[(1-x+b*(y+z),y,z),(y-(1+a)*z,x+(1+a)*z,z),(x,z,y)]
ok('generic invariance',all(S.expand(substitute(phi,v)-phi)==0 for v in generators),
   'All coefficients over Z[a,b]; no specialization or denominators.')
H=S.hessian(phi,(x,y,z))
F=x*x+y*y+z*z-gamma*y*z-b*x*(y+z)-h*(x+y+z)
K=S.hessian(F,(x,y,z,h))
dq=-(a+2)*(b+2)**2*(a+b)
df=(a+2)*(a-2)*(b+2)**2
ok('two determinants',S.expand(H.det()-2*dq)==0 and S.expand(K.det()-df)==0,
   'Both exact integral determinants, including odd-rank factor2.')
table=[(-1,-1,2,-3),(-1,0,4,-12),(0,-1,2,-4),
       (t,-1,1,-t-3),(-1,t,t+2,-3*(t+2)**2),(t,-1-t,1-t,4*t-3)]
ok('six source table rows',all(red(dq.subs({a:aa,b:bb})-qq)==0 and
   red(df.subs({a:aa,b:bb})-ff)==0 for aa,bb,qq,ff in table),
   'Dodecahedral squared factor and conjugate-golden half-discriminant corrected.')
tp=-1-t
vec=S.Matrix([tp,1-tp,1-tp])
verts=[S.Matrix(v) for v in [(0,0,0),(1,0,0),(0,1,0),(0,0,1),(tp,-tp,1),(0,-tp,1)]]
verts+= [vec-v for v in verts]
phii=phi.subs({a:t,b:-1})
ok('twelve vertices',all(red(substitute(phii,v))==0 for v in verts),
   'All twelve sections satisfy the invariant equation identically in the golden ring.')
G=A*(x*x-x)+B*(y*y-y)+C*(z*z-z)+U*y*z+V*z*x+W*x*y
P,Q=verts[4],verts[5]
ok('first interpolation eliminations',red(substitute(G,Q)-(B-U*tp))==0 and
   red(substitute(G,vec-P)-(C-U*tp))==0,
   'Four frame conditions precede the two displayed evaluations.')
G1=G.subs({C:B,U:-t*B})
ok('paired interpolation equations',
   red(substitute(G1,P)-tp*((tp-1)*A+V-tp*W))==0 and
   red(substitute(G1,vec-Q)-tp*((tp-1)*A-tp*V+W))==0,
   'Exact coefficients of the two remaining cross terms.')
G2=G1.subs({V:A,W:A})
ok('last interpolation equation',red(substitute(G2,vec-S.Matrix([0,1,0]))-tp*tp*(B-A))==0,
   'The unit (t*)^2 forces the remaining square coefficients to agree.')
ok('golden unit identities',red(t*tp+1)==0 and red(1-tp*tp-tp)==0 and
   red((t+2)*(1-t)-1)==0,'All divisions in the prose are by displayed units.')
o=S.Matrix([a,-1,-1])/(2*(a+b))
ok('centre and value',all(S.factor(substitute(e,o))==0 for e in [2*x-b*(y+z)-1,x-y+(1+a)*z,y-z])
   and S.factor(substitute(phi,o)-(2-a)/(4*(a+b)))==0,
   'Fixed point and invariant-polynomial center value checked rationally on its stated open.')
ov=(1+2*eps,2+3*eps,2+3*eps)
def red5(e):return S.Poly(S.expand(e),eps,modulus=5).rem(S.Poly(eps**2,eps,modulus=5)).as_expr()
ok('nonreduced five fibre',red5(substitute(phii,ov).subs(t,2+eps)-eps)==0,
   'Over F5[epsilon]/epsilon^2 the center value is epsilon, not zero.')
ok('nonreduced discriminant',red5((-t-3).subs(t,2+eps)+eps)==0,
   'Compactification discriminant equals -epsilon; it is nilpotent but nonzero.')
cofactors=[S.Matrix(m).det() for m in [
 [[1,1,-1],[2,-t,-1],[-t,2,-1]],
 [[2,1,-1],[1,-t,-1],[1,2,-1]],
 [[2,1,-1],[1,2,-1],[1,-t,-1]]]]
ok('source105 cofactor sum',list(map(red,cofactors))==[t+1,t+2,-t-2] and
   red(cofactors[0]-cofactors[1]+cofactors[2])==-t-3,
   'Every cofactor and the terminal signed sum checked separately.')
out={'status':'PASS','checks':checks,'table_rows':len(table),'vertex_sections':len(verts)}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':len(checks)}))
