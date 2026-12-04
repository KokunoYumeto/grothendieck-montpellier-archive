"""Independent exact reconstructions for unit 046; no writer certificate imported.

Source mathematics was read separately. These assertions are finite algebra and
combinatorics, not an automated semantic audit of the text or of infinite proofs.
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import combinations, product, permutations
from functools import total_ordering
from pathlib import Path
import json
import sympy as s

records=[]
def record(name, **details):
    records.append(dict(name=name, **details))

@total_ordering
class Q3:
    """a+b sqrt(3), with signs decided by rational squares."""
    def __init__(self,a=0,b=0): self.a,self.b=F(a),F(b)
    def __add__(self,o):
        o=q(o); return Q3(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self): return Q3(-self.a,-self.b)
    def __sub__(self,o): return self+-q(o)
    def __rsub__(self,o): return q(o)+-self
    def __mul__(self,o):
        o=q(o); return Q3(self.a*o.a+3*self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=q(o); d=o.a*o.a-3*o.b*o.b
        return self*Q3(o.a/d,-o.b/d)
    def __pow__(self,n):
        assert n>=0
        ans=Q3(1)
        for _ in range(n): ans=ans*self
        return ans
    def sign(self):
        a,b=self.a,self.b
        if not b: return (a>0)-(a<0)
        if not a: return (b>0)-(b<0)
        if a*b>0: return (a>0)-(a<0)
        v=a*a-3*b*b
        return ((v>0)-(v<0))*((a>0)-(a<0))
    def __eq__(self,o):
        o=q(o); return self.a==o.a and self.b==o.b
    def __lt__(self,o): return (self-q(o)).sign()<0
    def __hash__(self): return hash((self.a,self.b))
    def __repr__(self): return f'({self.a})+({self.b})sqrt(3)'
def q(x): return x if isinstance(x,Q3) else Q3(x)
def add(p,v): return (p[0]+v[0],p[1]+v[1])
def sub(p,v): return (p[0]-v[0],p[1]-v[1])
def dot(p,v): return p[0]*v[0]+p[1]*v[1]
def norm(p): return dot(p,p)
root3=Q3(0,1)

# Hyperbolic metric algebra in the cubic field, no decimal trigonometry.
l=s.symbols('l'); f=l**3-l**2-2*l+1
def reduce_frac(x):
    a,b=s.fraction(s.cancel(x)); return s.rem(a,f,l),s.rem(b,f,l)
def equals_mod(a,b): return reduce_frac(a-b)[0]==0
cr2=1/(4-l*l); C2=(l*l-2)/(4-l*l)
cos_rho=(-l**3+l*l+3*l-2)/(4-l*l)
# sinh(rho)*sinh(2r); rho=h-r.
sinh_product=2*(2+l-l*l)*(l*l-3)/(4-l*l)**2
assert equals_mod(cos_rho*C2-sinh_product*(l**3-3*l)/2,C2)
assert equals_mod(cos_rho*C2-sinh_product*l/2,cr2)
assert s.expand((2+l-l*l)*(l*l-2)-(3+l-l*l)*(l*l-l-1)+f)==0
record('critical tip distances and half-angle identity', cubic=str(f), exact_remainders=3)
gap=s.expand(l*(l*l-3)*(l+1)-(l*l-2))
assert s.factor(gap)==(l+2)*f
assert s.simplify(s.diff(f,l).subs(l,s.Rational(9,5)))>0
assert s.simplify(f.subs(l,s.sqrt(2+s.sqrt(2))))>0
assert s.simplify((1+s.sqrt(2))/9-1/s.sqrt(2))<0
record('general-p metric gap and original octagonal strict comparison', factor=str(s.factor(gap)))

# Construct annuli by triangle fans, then discover each joining witness from
# adjacency. The checking predicates do not use the proposed certificate table.
G=defaultdict(set); layers=[[0]]; parents={0:[]}; nxt=1
def edge(a,b): G[a].add(b); G[b].add(a)
ring=list(range(nxt,nxt+7)); nxt+=7; layers.append(ring)
for i,v in enumerate(ring): parents[v]=[0]; edge(0,v); edge(v,ring[(i+1)%7])
for lev in range(1,6):
    old=layers[lev]; new=[]
    for j,v in enumerate(old):
        for _ in range(3-len(parents[v])):
            u=nxt;nxt+=1;parents[u]=[v];new.append(u);edge(v,u)
        u=nxt;nxt+=1;parents[u]=[v,old[(j+1)%len(old)]];new.append(u)
        for p in parents[u]: edge(u,p)
    for j,v in enumerate(new): edge(v,new[(j+1)%len(new)])
    layers.append(new)
assert all(len(G[v])==7 for layer in layers[1:6] for v in layer)
joined=set(); counts=[]; witness_log=[]
def othercommon(a,b,c):
    v=(G[a]&G[b])-{c};return next(iter(v)) if len(v)==1 else None
def rule_B(c,U):
    ns=G[c]&U
    if len(ns)!=3: return None
    for a,b,d in permutations(ns):
        if a not in joined or d not in joined: continue
        if b not in G[a] or b not in G[d] or d in G[a]: continue
        x=othercommon(a,b,c); y=othercommon(b,d,c)
        if x is None or y is None: continue
        if G[a]&U<={x,b,c} and G[d]&U<={b,y,c}:return [a,b,d,x,y]
    return None
def rule_N(c,U):
    for c2 in G[c]&U:
        for c1 in G[c]&G[c2]:
            c3=othercommon(c,c2,c1)
            if c3 is None:continue
            c4=othercommon(c1,c2,c); c5=othercommon(c2,c3,c)
            if c4 is None or c5 is None:continue
            c6=othercommon(c3,c5,c2)
            if c6 is None:continue
            c7=othercommon(c5,c6,c3)
            if c7 is None:continue
            c8=othercommon(c5,c7,c6)
            if c8 is None:continue
            vs=[c,c1,c2,c3,c4,c5,c6,c7,c8]
            if len(set(vs))!=9:continue
            if not {c1,c3,c6,c7}<=joined or c5 not in U:continue
            constraints=[(c,{c1,c2,c3}),(c1,{c4,c2,c}),
                         (c3,{c,c2,c5,c6}),(c6,{c3,c5,c7}),(c7,{c6,c5,c8})]
            if all(G[v]&U<=allowed for v,allowed in constraints):return vs
    return None
def join(c,kind):
    assert c not in joined
    U=joined|{0,c}
    witness=sorted(G[c]&U) if kind=='A' else rule_B(c,U) if kind=='B' else rule_N(c,U)
    assert (len(witness)<=2 if kind=='A' else witness is not None),(c,kind,sorted(G[c]&U))
    joined.add(c);current[kind]+=1;witness_log.append([c,kind,witness])
for lev in range(1,6):
    current=Counter(); cyc=layers[lev];n=len(cyc)
    if lev==1:
        for v in cyc[:-1]: join(v,'A')
        join(cyc[-1],'B')
    else:
        for v in cyc:
            if len(parents[v])==2:join(v,'A')
        singles=[i for i,v in enumerate(cyc) if len(parents[v])==1 and len(parents[cyc[i-1]])==len(parents[cyc[(i+1)%n]])==2]
        if lev==2:
            doubles=[[cyc[i],cyc[(i+1)%n]] for i,v in enumerate(cyc) if len(parents[v])==1 and len(parents[cyc[i-1]])==2]
            assert len(doubles)==7
            for i,(a,b) in enumerate(doubles):join(a,'A');join(b,'B' if i<6 else 'N')
        else:
            arcs=[]
            for k,start in enumerate(singles):
                finish=singles[(k+1)%len(singles)];i=(start+1)%n;ds=[]
                while i!=finish:
                    if len(parents[cyc[i]])==1:ds.append(cyc[i])
                    i=(i+1)%n
                assert len(ds) in (2,4);arcs.append((cyc[start],cyc[finish],ds))
            assert all(not(len(arcs[i][2])==len(arcs[i-1][2])==2) for i in range(len(arcs)))
            for a,b,ds in sorted(arcs,key=lambda z:len(z[2])):
                for v in (a,b):
                    if v not in joined:join(v,'B')
                if len(ds)==2:join(ds[0],'A');join(ds[1],'N')
                else:
                    join(ds[0],'A');join(ds[3],'A');join(ds[2],'B');join(ds[1],'N')
    assert set(cyc)<=joined
    counts.append([current[k] for k in ('A','B','N')])
assert counts==[[6,1,0],[14,6,1],[35,14,7],[91,35,21],[238,91,56]]
assert len(witness_log)==616
record('all five annular joins with discovered local witnesses', sizes=[len(x) for x in layers[1:6]], joins=616, counts=counts)

# Independent reconstruction of the thirty points and every site decision.
Z=(Q3(5),5*root3)
seed_raw=[('1.479767','.513396'),('3.292220','1.464194'),('5','.331489'),('6.707780','1.464194'),('8.520233','.513396')]
def rotate(p):
    x,y=sub(p,Z);return add(Z,((x-root3*y)/2,(root3*x+y)/2))
points=[]
for x,y in seed_raw:
    p=(Q3(F(x)),Q3(F(y)))
    for _ in range(6):points.append(p);p=rotate(p)
assert len(set(points))==30 and {rotate(p) for p in points}==set(points)
assert {(10-p[0],p[1]) for p in points}==set(points)
pd=[norm(sub(a,b)) for a,b in combinations(points,2)]
assert min(pd)==Q3(F(4189002714013,10**12)) and min(pd)>4
record('thirty points and all pair distances', points=30,pairs=len(pd),minimum_squared=str(min(pd)),dihedral_symmetry=True)
hexnorm=lambda i,j:max(abs(i),abs(j),abs(i+j))
labels=[(i,j) for i in range(-6,7) for j in range(-6,7) if hexnorm(i,j)<=6]
site={t:add(Z,(Q3(2*t[0]+t[1]),t[1]*root3)) for t in labels}
ds={t:sorted(norm(sub(p,site[t])) for p in points) for t in labels}
kill={t for t in labels if ds[t][0]<4}
assert kill=={t for t in labels if hexnorm(*t) in (4,5)}
multiplicity=Counter(sum(norm(sub(p,site[t]))<4 for p in points) for t in kill)
assert multiplicity=={2:48,3:6}
types=Counter(sum(norm(sub(p,site[t]))<4 for t in labels) for p in points)
assert types=={3:6,4:24}
assert max(ds[t][1] for t in kill)==Q3(F(953424149509,250000000000))
outside=min(ds[t][0] for t in labels if t not in kill)
assert outside==Q3(F(3109884957121,10**12),F(331489,500000)) and outside>4
record('complete thirty-point kill incidence', site_comparisons=30*len(labels),sites=len(labels),kill_sites=len(kill),multiplicities=dict(multiplicity),types=dict(types),surplus=24,incidences=sum(k*v for k,v in multiplicity.items()),minimum_nonkill_squared=str(outside))
assert all(norm(sub(p,Z))<81 for p in points)
i,j=s.symbols('i j')
assert s.expand(4*(i*i+i*j+j*j)-3*i*i-(i+2*j)**2)==0
assert s.expand(4*(i*i+i*j+j*j)-3*j*j-(2*i+j)**2)==0
assert s.expand(4*(i*i+i*j+j*j)-3*(i+j)**2-(i-j)**2)==0
assert 3*49>144
assert sum(hexnorm(*t)<=3 for t in labels)==37
record('global lattice cutoff and fixed island', radius_squared_bound=81,outside_graph_radius=7,fixed_island=37)

# Local kill classification and the two worked minimal owners.
def axial_norm(t):a,b=t;return 4*(a*a+a*b+b*b)
def axial_dot(u,v):return 4*u[0]*v[0]+2*u[0]*v[1]+2*u[1]*v[0]+4*u[1]*v[1]
verts={(0,0),(1,0),(0,1)}; reflected={(1,-1),(1,1),(-1,1)}
candidates={(a,b) for a in range(-1,4) for b in range(-1,4) if a+b<=2}
assert len(candidates)==15
excluded=candidates-verts-reflected
witnesses={}
for z in excluded:
    for p in verts:
        zp=(z[0]-p[0],z[1]-p[1])
        if axial_norm(zp)>=4 and all(axial_dot((y[0]-p[0],y[1]-p[1]),zp)<=0 for y in verts):witnesses[str(z)]=p;break
    assert str(z) in witnesses
assert all(axial_norm((a[0]-b[0],a[1]-b[1]))==16 for a,b in combinations(reflected,2))
record('fifteen-site full-tile reduction', excluded_nine=len(witnesses),separating_corner_witnesses=witnesses)
for name,p,k in [('triangle',(Q3(1),root3/3),3),('lozenge',(Q3(1),Q3(0)),4)]:
    kills=[(a,b) for a in range(-2,3) for b in range(-2,3) if norm(sub(p,(Q3(2*a+b),b*root3)))<4]
    assert len(kills)==k
    record('minimal '+name+' owner',kill_vertices=k,surplus=k-1,labels=kills)
a,b,d=s.symbols('a b d')
assert s.expand(2*a*b-(a+b-d)**2/2-(a+b+d)**2/6+s.Rational(2,3)*(a*a+b*b+d*d-a*b-a*d-b*d))==0
record('three-width isoperimetric polynomial identity',exact=True)

# The two complete Heron cubes, ring identities, Fourier modes and infinite rays.
params=[(F(29,200),F(155,169),F(5,26)),(F(119,800),F(556,625),F(1,5))]
for aa,kk,rr in params:
    residuals=[]
    for bits in product((0,1),repeat=3):
        qs=[Q3(1+kk*t) for t in bits]
        H=2*sum(qs[t]*qs[(t+1)%3] for t in range(3))-sum(x*x for x in qs)
        rhs=root3+2*aa*sum(x-1 for x in qs)
        rem=H-rhs*rhs
        assert H>0 and rhs>0 and rem>=0 and ((rem==0)==(sum(bits)==0));residuals.append(str(rem))
    margin=3*aa*rr-(rr-aa)*F(26,15)
    assert margin>0
    record('complete Heron cube '+str(rr),corners=8,squared_residuals=residuals,strict_ring_margin=str(margin))
z=s.symbols('z'); I=s.I; sr=s.sqrt(3);omega=(1+I*sr)/2
D=s.zeros(6);Q=s.zeros(6)
for j in range(6):
    D[j,j]=2;D[j,(j+1)%6]=-1;D[j,(j-1)%6]=-1
    Q[j,(j+1)%6]=-I/4;Q[j,(j-1)%6]=I/4
eigs=[0,z-sr/4,3*z-sr/4,4*z,3*z+sr/4,z+sr/4]
for k,eig in enumerate(eigs):
    v=s.Matrix([s.expand(omega**(j*k)) for j in range(6)])
    assert all(s.simplify(x)==0 for x in (z*D-Q)*v-eig*v)
for aa,_,_ in params:
    ee=[s.simplify(x.subs(z,sr/4-s.Rational(aa.numerator,aa.denominator))) if hasattr(x,'subs') else x for x in eigs]
    assert all(s.simplify(ee[4]-x)>=0 for x in ee)
record('all six exact Fourier modes and maximal mode',modes=6,maximum='sqrt(3)-3a at k=4')
u=s.symbols('x0:6')+s.symbols('y0:6')
w=[s.Matrix([s.cos(s.pi*j/3),s.sin(s.pi*j/3)]) for j in range(6)]
uv=[s.Matrix([u[j],u[j+6]]) for j in range(6)]
S=sum(w[j].dot(uv[j]) for j in range(6));DD=sum((uv[(j+1)%6]-uv[j]).dot(uv[(j+1)%6]-uv[j]) for j in range(6))
QQ=sum(s.det(s.Matrix.hstack(uv[j],uv[(j+1)%6])) for j in range(6))/2
LL=sum((w[(j+1)%6]+uv[(j+1)%6]-w[j]-uv[j]).dot(w[(j+1)%6]+uv[(j+1)%6]-w[j]-uv[j])-1 for j in range(6))
area=sum(s.det(s.Matrix.hstack(w[j]+uv[j],w[(j+1)%6]+uv[(j+1)%6])) for j in range(6))/2
assert s.expand(LL-DD-2*S)==0
assert s.expand(area-3*sr/2-sr*S/2-QQ)==0
record('ring edge excess and signed area in all twelve variables',identities=2)
dirs=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
rays=[(dirs[j],dirs[(j+t)%6]) for j in range(6) for t in (-1,0,1)]
def collinear_offset(p,v,q):
    off=(q[0]-p[0],q[1]-p[1]);axis=0 if v[0] else 1
    t=F(off[axis],v[axis])
    return t if (t*v[0],t*v[1])==off else None
collinear=[]
for (p,v),(q0,w0) in combinations(rays,2):
    if v!=w0 and v!=tuple(-x for x in w0):continue
    t=collinear_offset(p,v,q0)
    if t is None:continue
    assert v!=w0 and t<=0
    collinear.append(str(t))
for p,v in rays:
    for j in range(6):
        a,b=dirs[j],dirs[(j+1)%6];dv=(b[0]-a[0],b[1]-a[1])
        if dv==v: t=collinear_offset(p,v,a)
        elif dv==tuple(-x for x in v): t=collinear_offset(p,v,b)
        else:continue
        assert t is None or t<0
record('whole-ray edge disjointness',rays=18,ray_pairs=153,ring_edge_pairs=108,collinear_opposite_offsets=collinear,finite_truncation_used=False)
assert F(18,13)**2==1+F(155,169)
assert 431**2>297*25**2
assert F(26,15)**2>3
record('nearest-site bond caps and rational radical comparison',general_squared='324/169',triangular_radical_test=431**2-297*25**2)

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'records':records,'record_count':len(records),'annular_witnesses':witness_log,'status':'all exact assertions completed'},indent=2))
print(json.dumps({'records':len(records),'annular_joins':len(witness_log),'status':'all exact assertions completed'}))
