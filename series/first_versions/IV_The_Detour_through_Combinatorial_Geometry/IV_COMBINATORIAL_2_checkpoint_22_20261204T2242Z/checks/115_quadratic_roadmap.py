"""Exact writer checks for the split ternary example, without proof claims from enumeration."""
from pathlib import Path
from itertools import product
from collections import deque
import hashlib, json, time
import sympy as s

ROOT=Path(__file__).resolve().parents[2]
records=[]
def record(name, **data): records.append(dict(name=name,status='PASS',**data))
start=time.time()
a,b,c,d,x,y,z=s.symbols('a b c d x y z')
Delta=a*d-b*c
g=s.Matrix([[a,b],[c,d]])
X=s.Matrix([[z,x],[y,-z]])
M=s.Matrix([[a*a,-b*b,-2*a*b],[-c*c,d*d,2*c*d],[-a*c,b*d,a*d+b*c]])
v=M*s.Matrix([x,y,z])
assert s.expand(g*X*g.adjugate()-s.Matrix([[v[2],v[0]],[v[1],-v[2]]]))==s.zeros(2)
assert s.expand(M.det()-Delta**3)==0
assert s.expand(v[0]*v[1]+v[2]**2-Delta**2*(x*y+z*z))==0
B=s.Matrix([[0,1,0],[1,0,0],[0,0,2]])
assert B.det()==-2 and s.expand(M.T*B*M-Delta**2*B)==s.zeros(3)
record('integral_conjugation_identities',symbolic_identities=4)
u,t=s.symbols('u t')
assert s.expand(u*u*(-t*t)+(u*t)**2)==0
B2=s.Matrix([[0,1,0],[1,0,0],[0,0,0]])
assert B2.nullspace()==[s.Matrix([0,0,1])]
record('conic_and_polar_radical',conic_parameter='[s²:-t²:st]',polar_determinant=-2,radical_at_two='span(e_z)',polar_shear_q_difference='x²')

class Ring:
    def __init__(self,q,mode='prime'):
        self.q,self.mode=q,mode
    def add(self,a,b):return a^b if self.mode in ['f4','dual'] else (a+b)%self.q
    def neg(self,a):return a if self.mode in ['f4','dual'] else (-a)%self.q
    def sub(self,a,b):return self.add(a,self.neg(b))
    def mul(self,a,b):
        if self.mode=='prime':return a*b%self.q
        if self.mode=='dual':return ((a&1)*(b&1)) | ((((a&1)*(b>>1))^((a>>1)*(b&1)))<<1)
        v=0
        while b:
            if b&1:v^=a
            a<<=1;b>>=1
            if a&4:a^=7
        return v
    def inv(self,a):
        return next((b for b in range(self.q) if self.mul(a,b)==1),None)
    def sm(self,*terms):
        v=0
        for t in terms:v=self.add(v,t)
        return v
    def sq(self,a):return self.mul(a,a)
    def det2(self,g):a,b,c,d=g;return self.sub(self.mul(a,d),self.mul(b,c))
    def mul2(self,g,h):
        a,b,c,d=g;e,f,k,l=h
        return (self.sm(self.mul(a,e),self.mul(b,k)),self.sm(self.mul(a,f),self.mul(b,l)),self.sm(self.mul(c,e),self.mul(d,k)),self.sm(self.mul(c,f),self.mul(d,l)))
    def inverse2(self,g):
        a,b,c,d=g;inv=self.inv(self.det2(g));assert inv is not None
        return tuple(self.mul(inv,v) for v in (d,self.neg(b),self.neg(c),a))
    def normalize2(self,g):
        v=next(v for v in g if v);inv=self.inv(v);assert inv is not None
        return tuple(self.mul(inv,w) for w in g)
    def rho(self,g):
        a,b,c,d=g;iv=self.inv(self.det2(g));assert iv is not None
        two=self.add(1,1)
        return tuple(self.mul(iv,v) for v in (self.sq(a),self.neg(self.sq(b)),self.neg(self.mul(two,self.mul(a,b))),self.neg(self.sq(c)),self.sq(d),self.mul(two,self.mul(c,d)),self.neg(self.mul(a,c)),self.mul(b,d),self.add(self.mul(a,d),self.mul(b,c))))
    def qform(self,v):return self.add(self.mul(v[0],v[1]),self.sq(v[2]))
    def polar(self,v,w):return self.sm(self.mul(v[0],w[1]),self.mul(v[1],w[0]),self.mul(self.add(1,1),self.mul(v[2],w[2])))
    def det3(self,m):
        a,b,c,d,e,f,g,h,i=m
        return self.sm(self.mul(a,self.sub(self.mul(e,i),self.mul(f,h))),self.neg(self.mul(b,self.sub(self.mul(d,i),self.mul(f,g)))),self.mul(c,self.sub(self.mul(d,h),self.mul(e,g))))
    def preserve(self,m):
        cols=[m[j::3] for j in range(3)]
        return [self.qform(v) for v in cols]==[0,0,1] and [self.polar(cols[i],cols[j]) for i,j in [(0,1),(0,2),(1,2)]]==[1,0,0]
    def act2(self,g,v):return (self.sm(self.mul(g[0],v[0]),self.mul(g[1],v[1])),self.sm(self.mul(g[2],v[0]),self.mul(g[3],v[1])))
    def proj(self,v):
        iv=self.inv(next(w for w in v if w));assert iv is not None
        return tuple(self.mul(iv,w) for w in v)

finite={}
for q,mode in [(2,'prime'),(3,'prime'),(4,'f4'),(5,'prime'),(7,'prime')]:
    R=Ring(q,mode)
    zeros=[v for v in product(range(q),repeat=3) if any(v) and R.qform(v)==0]
    ones=[v for v in product(range(q),repeat=3) if R.qform(v)==1]
    orthogonal=set();so=set();tested=0
    for c1 in zeros:
        for c2 in zeros:
            if R.polar(c1,c2)!=1:continue
            for c3 in ones:
                if R.polar(c1,c3) or R.polar(c2,c3):continue
                mat=tuple(w for i in range(3) for w in (c1[i],c2[i],c3[i]))
                assert R.preserve(mat)
                det=R.det3(mat);assert R.inv(det) is not None
                orthogonal.add(mat)
                if det==1:so.add(mat)
                tested+=1
    raw=[g for g in product(range(q),repeat=4) if R.inv(R.det2(g)) is not None]
    PGL={R.normalize2(g) for g in raw};image={R.rho(g) for g in raw}
    assert image==so
    assert len(so)==q*(q*q-1)
    assert len(orthogonal)==len(so)*(1 if q in [2,4] else 2)
    assert len(PGL)==len(so)
    points2={R.proj(v) for v in product(range(q),repeat=2) if any(v)}
    conic={R.proj(v) for v in zeros}
    param={R.proj((R.sq(v[0]),R.neg(R.sq(v[1])),R.mul(*v))) for v in points2}
    assert param==conic and len(conic)==q+1
    finite[q]=(R,PGL)
    record(f'full_ternary_group_F{q}',orthogonal_matrices=len(orthogonal),special_orthogonal_matrices=len(so),raw_invertible_two_matrices=len(raw),projective_conjugation_images=len(image),conic_points=len(conic))

R,G=finite[4]
points=sorted({R.proj(v) for v in product(range(4),repeat=2) if any(v)})
perms={tuple(points.index(R.proj(R.act2(g,v))) for v in points) for g in G}
assert len(perms)==60
assert all(sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))%2==0 for p in perms)
sl=[g for g in product(range(4),repeat=4) if R.det2(g)==1]
assert len(sl)==60 and {R.normalize2(g) for g in sl}==G
record('F4_five_point_identification',faithful_permutations=60,even_permutations=60,SL2_representatives=60)

R,G=finite[5]
N={g for g in G if R.det2(g) in [1,4]}
assert len(N)==60
identity=(1,0,0,1)
def mul(g,h):return R.normalize2(R.mul2(g,h))
def inverse(g):return R.normalize2(R.inverse2(g))
def order(g):
    v=identity
    for n in range(1,121):
        v=mul(v,g)
        if v==identity:return n
    raise AssertionError('order')
def subgroup(g,h):
    found={identity};todo=[identity]
    while todo:
        v=todo.pop()
        for w in [mul(v,g),mul(v,h)]:
            if w not in found:found.add(w);todo.append(w)
    return frozenset(found)
involutions=[g for g in N if order(g)==2]
threes=[g for g in N if order(g)==3]
A4s={H for g in involutions for h in threes if len(H:=subgroup(g,h))==12}
assert len(A4s)==5
A4s=sorted(A4s,key=lambda H:sorted(H))
actions=set()
for g in G:
    gi=inverse(g)
    p=tuple(A4s.index(frozenset(mul(mul(g,h),gi) for h in H)) for H in A4s)
    actions.add(p)
assert len(actions)==120
centralizers=[g for g in G if all(mul(g,n)==mul(n,g) for n in N)]
assert centralizers==[identity]
record('F5_five_A4_action',normal_PSL2_order=60,A4_subgroups=5,faithful_S5_permutations=120,centralizer_order=1)

R=Ring(4,'dual')
sl=[g for g in product(range(4),repeat=4) if R.det2(g)==1]
so=set();quotient_images=set();kernel=set()
for a,b,c,d in sl:
    for e,f in product(range(4),repeat=2):
        if R.sq(e)!=R.mul(a,c) or R.sq(f)!=R.mul(b,d):continue
        mat=(a,b,0,c,d,0,e,f,1)
        assert R.preserve(mat) and R.det3(mat)==1
        so.add(mat);quotient_images.add((a,b,c,d))
        if (a,b,c,d)==identity:kernel.add(mat)
raw=[g for g in product(range(4),repeat=4) if R.inv(R.det2(g)) is not None]
image={R.rho(g) for g in raw}
assert image==so and len(so)==48 and len(raw)==96
assert len(sl)==48 and len(quotient_images)==12 and len(kernel)==4
I=(1,0,0,0,1,0,0,0,1)
tangent=[m for m in so if tuple(v&1 for v in m)==I]
assert len(tangent)==8
assert (1,0,0,0,1,0,2,0,1) in kernel
record('dual_number_group_functors',ring='F2[epsilon]/epsilon²',SO_points=48,PGL_conjugation_images=48,SL2_target_points=48,radical_quotient_image_points=12,kernel_points=4,tangent_points=8)

R=Ring(2)
polar_shear=(1,0,0,0,1,0,1,0,1)
cols=[polar_shear[j::3] for j in range(3)]
assert [R.polar(cols[i],cols[j]) for i,j in [(0,1),(0,2),(1,2)]]==[1,0,0]
assert R.det3(polar_shear)==1 and not R.preserve(polar_shear)
record('polar_isometry_is_too_weak',example='z maps to z+x',quadratic_difference='x²',determinant=1)

for q in [2,4]:
    R,G=finite[q]
    for g in G:
        m=R.rho(g);di=R.inv(R.det2(g))
        expected=tuple(R.mul(di,R.sq(v)) for v in g)
        assert (m[0],m[1],m[3],m[4])==expected
record('Frobenius_composite_formula',finite_projective_cases=66,general_identity='pi(rho(g))=(det g)^-1 times entrywise square')

out={'unit':'115','date':'2026-12-04','status':'PASS','main_sha256_at_execution':hashlib.sha256((ROOT/'book/chapters/115_quadratic_roadmap.tex').read_bytes()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'method':'Fresh exact symbolic integral identities, exhaustive finite polynomial-isometry matrices and full projective conjugation images, explicit dual-number functors; general proofs remain in prose.','record_count':len(records),'records':records,'elapsed_seconds':round(time.time()-start,3)}
(ROOT/'book/checks/115_quadratic_roadmap.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
