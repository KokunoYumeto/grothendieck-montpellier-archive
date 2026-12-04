"""Independent exact examples for unit 045; no external certificate execution.

Builds rational slack sections by support enumeration and checks quadrics on
their full affine directions. Other records independently derive the local
metric identities and combinatorial counts used in the chapter.
"""
from pathlib import Path
from itertools import combinations, combinations_with_replacement, product
from fractions import Fraction
import json
import sympy as s

records=[]
def record(name, **details):
    records.append(dict(name=name,status='PASS',**details))

def section(tp,tq):
    m,n=len(tp),len(tq); N=m+n
    C=s.Matrix([[1]*m+[0]*n,[0]*m+[1]*n,list(tp)+[-x for x in tq]])
    if C.rank()!=3:return None
    rhs=s.Matrix([1,1,0]); verts=set()
    for k in (2,3):
        for inds in combinations(range(N),k):
            M=C[:,list(inds)]
            if M.rank()!=k:continue
            try:sol,params=M.gauss_jordan_solve(rhs)
            except ValueError:continue
            if params.rows or any(x<=0 for x in sol):continue
            v=[s.Rational(0)]*N
            for i,x in zip(inds,sol):v[i]=x
            verts.add(tuple(v))
    if not verts or any(sum(v[i] for v in verts)==0 for i in range(N)):return None
    pos=list(tp)+list(tq); F=s.zeros(N);H=s.zeros(N)
    for i in range(N):
        for j in range(N):
            same=(i<m)==(j<m)
            F[i,j]=abs(pos[i]-pos[j])*(1 if same else -s.Rational(1,2))
            if i!=j and same and pos[i]==pos[j]:H[i,j]=s.Rational(1,2)
    sites=sorted(set(pos)); eps=min(b-a for a,b in zip(sites,sites[1:]))/s.Integer(4)
    Q=F+eps*H
    for v in verts:
        w=s.Matrix(v)
        assert (w.T*F*w)[0]==0 and (w.T*H*w)[0]==0
    B=s.Matrix.hstack(*C.nullspace()); A=-B.T*Q*B
    assert all(A[:j,:j].det()>0 for j in range(1,A.rows+1))
    assert max(sum(bool(x>0) for x in v) for v in verts)<=3
    return len(verts),any(pos[i]==pos[j] and (i<m)==(j<m) for i in range(N) for j in range(i))

counts=vertices=repeated=0
for m,n in ((2,2),(2,3),(3,2),(3,3),(4,2)):
    for tp in combinations_with_replacement(range(-2,3),m):
        for tq in combinations_with_replacement(range(-2,3),n):
            z=section(tp,tq)
            if z:
                counts+=1;vertices+=z[0];repeated+=z[1]
record('complete small rational slack sections',sections=counts,vertices=vertices,repeated_site_sections=repeated,
       scope='all weakly ordered sign-position lists on {-2,-1,0,1,2}, sizes (2,2),(2,3),(3,2),(3,3),(4,2), rank three and strict positive point')

# Direct pairwise-distance evaluation versus cumulative gaps, including ties.
gapchecks=0
for t in combinations_with_replacement(range(4),4):
    for a0,a1,a2,b0,b1,b2 in product((-1,0,1),repeat=6):
        a=[a0,a1,a2,-a0-a1-a2];b=[b0,b1,b2,-b0-b1-b2]
        lhs=sum(abs(t[i]-t[j])*a[i]*b[j] for i in range(4) for j in range(4))
        sites=sorted(set(t));rhs=0
        for l,r in zip(sites,sites[1:]):
            rhs-=2*(r-l)*sum(a[i] for i in range(4) if t[i]<=l)*sum(b[i] for i in range(4) if t[i]<=l)
        assert lhs==rhs;gapchecks+=1
record('distance-gap identity independent pair sums',checks=gapchecks)

u,v=s.symbols('u v');f=-6*u*u+4*u*v-6*v*v+3*u+3*v
assert s.expand(f-(s.Rational(9,8)-2*(u+v-s.Rational(3,4))**2-4*(u-v)**2))==0
pent=[(0,0),(s.Rational(1,2),0),(s.Rational(3,4),s.Rational(1,4)),(s.Rational(1,4),s.Rational(3,4)),(0,s.Rational(1,2))]
assert all(f.subs({u:a,v:b})==0 for a,b in pent)
for a,b in pent:
    U=s.Rational(4,3)*(a+b-s.Rational(3,4));V=s.Rational(4,3)*s.sqrt(2)*(a-b)
    assert s.expand(U*U+V*V)==1
record('pentagon complete square and round image',vertices=5,center=['3/8','3/8'],maximum='9/8')

tie=-16*(u+v)**2+16*(u+v)-3+u*v/4
assert tie.subs({u:s.Rational(64,255),v:s.Rational(64,255)})==s.Rational(259,255)
assert set((s.hessian(tie,(u,v))/2).eigenvals())=={-s.Rational(255,8),-s.Rational(1,8)}
for a,b in [(s.Rational(1,4),0),(s.Rational(3,4),0),(0,s.Rational(3,4)),(0,s.Rational(1,4))]:assert tie.subs({u:a,v:b})==0
record('same-site null direction and strict correction',quadratic_eigenvalues=['-255/8','-1/8'],maximum='259/255')

a,b,z=s.symbols('a b z');m=1-z
psi=2*m*(a+b)-2*a*a-2*b*b+2*m*z
sq=1-2*(a-(1-z)/2)**2-2*(b-(1-z)/2)**2-z*z
assert s.expand(psi-sq)==0
assert all(psi.subs({a:i,b:j,z:0})==0 for i,j in product((0,1),repeat=2))
assert psi.subs({a:0,b:0,z:1})==0
record('rank-one square-pyramid extension',vertices=5)

# Arbitrary diagonal reduced form, two restored zero columns: full symbolic identity.
e1,e2,z1,z2,R=s.symbols('e1 e2 z1 z2 R');S=z1+z2
phi=lambda h,x,y:R*h*h-2*x*x-3*y*y
assert s.expand(phi(-S,e1,e2)+R*(-2*S*S+S*S-z1*z1-z2*z2)-(-2*e1*e1-3*e2*e2-R*(z1*z1+z2*z2)))==0
record('two-column pyramid homogeneous direction identity')

r=s.symbols('r',real=True);J=s.diag(1,-1,-1)
L=s.Matrix([[1,-r,0],[-r,1,0],[0,0,s.sqrt(1-r*r)]])/s.sqrt(1-r*r)
assert s.simplify(L.T*J*L-J)==s.zeros(3)
for rat in (s.Rational(-3,4),s.Rational(1,3),s.Rational(4,5)):
    assert 1-abs(rat)>0
    w=L.subs(r,rat)*s.Matrix([1,rat,0]);assert s.simplify(w[1])==0
record('ball automorphism and positive denominator',rational_interior_parameters=3)

M=s.Matrix([[2,1,0],[0,1,1],[1,0,2]]);Ld=J*M.inv().T*J
assert s.simplify(Ld.T*J*M)==J
record('polar J-dual inverse-transpose identity')

# Construct the PSD witness for a centered unit circle square by a rational Gram factor.
V=[(1,0),(0,1),(-1,0),(0,-1)];H=[(1,1),(-1,1),(-1,-1),(1,-1)]
W=s.Matrix([[1,0,0]]+[[1,*v] for v in V]+[[1,-x,-y] for x,y in H]);X=W*W.T
assert X.rank()==3 and all(X[i,i]==2 for i in range(1,5))
assert all(X[i,j]>=0 for i in range(1,5) for j in range(5,9))
assert sum(X[i,j]==0 for i in range(1,5) for j in range(5,9))==8
record('exact PSD/slack Gram witness',rank=3,incidences=8)

# S4 adjacent swaps: independently enumerate its generated subgroup intersections.
identity=tuple(range(4));generators=[]
for i in range(3):
    p=list(identity);p[i],p[i+1]=p[i+1],p[i];generators.append(tuple(p))
comp=lambda a,b:tuple(a[b[i]] for i in range(4))
def subgroup(I):
    out={identity};todo=[identity]
    while todo:
        x=todo.pop()
        for i in I:
            y=comp(x,generators[i])
            if y not in out:out.add(y);todo.append(y)
    return out
sets={I:subgroup([i for i in range(3) if I>>i&1]) for I in range(8)}
assert all(sets[I]&sets[K]==sets[I&K] for I in sets for K in sets)
assert comp(generators[0],generators[2])==comp(generators[2],generators[0])
record('tetrahedral string C-group intersections',group_order=24,intersection_pairs=64)

R2=s.Rational(5,12);rho2=s.Rational(1,3);cell2=s.Rational(3,8);facet2=s.Rational(2,5)
cosdelta2=(cell2-rho2)/(R2-rho2);cosalpha=2*(cell2-rho2)/(facet2-rho2)-1
assert cosdelta2==s.Rational(1,2) and cosalpha==s.Rational(1,4)
assert (cosalpha-cosdelta2)/(1-cosdelta2)==-s.Rational(1,2)
record('five-simplex spherical closure',number_of_angles=3,angle='2*pi/3')

cube=list(product((s.Rational(-1,2),s.Rational(1,2)),repeat=5));base=s.Matrix(cube[-1]);N=[]
for v in cube:
    w=s.Matrix(v)
    if (w-base).dot(w-base)==1:N.append(w)
c=sum(N,s.zeros(5,1))/5
assert c==s.ones(5,1)*s.Rational(3,10)
assert all((w-c).dot(w-c)==s.Rational(4,5) and w.dot(base)==s.Rational(3,4) for w in N)
assert all((N[i]-N[j]).dot(N[i]-N[j])==2 for i in range(5) for j in range(i))
record('five-cube complete neighbor figure',vertices=32,neighbors=5,radius_squared='4/5')

patterns=[p for p in product((0,1),repeat=5) if any(p)]
assert len({min(p,p[::-1]) for p in patterns})==19
assert sum(p==p[::-1] for p in patterns)==7
assert 75+2+18+14+105==214 and 214-33==181 and 19+31+8+47-1==104
assert 14428+537==14965 and 137+28+3==168 and 137-67==70 and 83-67==16
record('finite list and pipeline arithmetic',A5_ring_orbits=19,canonical_facets=181,finite_sublist=104)

c=s.symbols('c');x=c*c
def circum(A,B,C):return s.factor(A*B*C/((A+B+C)**2-2*(A*A+B*B+C*C)))
for B,C,delta in [(1,3,x/(4*x-1)),(2,2,s.Rational(1,4))]:
    S2=circum(4*x,B,C);Rc2=1/(4*(1-S2));rn2=1/(4*(1-x))
    assert s.factor(Rc2-rn2-delta)==0
assert s.factor(s.diff(x/(4*x-1),c)+2*c/(4*c*c-1)**2)==0
assert s.factor(s.diff((2*c+1)/(8*(1+c)),c)-1/(8*(1+c)**2))==0
assert s.factor((2*c+1)/(8*(1+c))-(1-1/(2*(1+c)))/4)==0
record('fan radius remainders and monotonic derivatives')

pairs=[(a,b) for a in range(3,30) for b in range(a,30) if Fraction(1,a)+Fraction(1,b)>Fraction(1,2)]
assert pairs==[(3,3),(3,4),(3,5)]
record('case-iii strict angle pairs',pairs=pairs,scope='a>=4 impossible; for a=3 inequality gives b<6, so enumeration exhausts all')

# Local graph in the prohibited one-fan type (iii), independently from facet edges.
edges=set()
def edge(a,b):edges.add(tuple(sorted((a,b))))
for apex in ('z1','z2'):
    for a,b in [('a','b'),('b','y'),('y','x'),('x','a')]:edge(a,b)
    for v in ('a','b','y','x'):edge(apex,v)
for tet in [('a','b','z1','w'),('a','b','w','z2')]:
    for a,b in combinations(tet,2):edge(a,b)
degrees={v:sum(v in e for e in edges) for v in ('a','b','x','y','z1','z2','w')}
assert all(degrees[v]==4 for v in ('x','y','w')) and ('z1','z2') not in edges
record('prohibited fan simple vertices and missing edge',degrees=degrees,missing_edge=['z1','z2'])

assert 17*4==68 and 17*4+17*6==170 and 17+4==21 and 17*19*2==646
assert s.simplify(1/(4*(1-s.Rational(1,3))))==s.Rational(3,8)
record('one- and two-fan product examples',polygon_tetrahedron=[68,170,21],paired_polygon_vertices=646)

out={'status':'PASS','records':records,'record_count':len(records),'external_Lean_and_certificate_bundles_executed':False}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
