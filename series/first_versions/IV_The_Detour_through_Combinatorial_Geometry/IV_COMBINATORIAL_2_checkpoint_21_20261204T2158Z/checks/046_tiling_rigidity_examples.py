"""Fresh exact finite checks for unit 046; no formal/infinite-proof claim.

Quadratic-field signs and all finite combinatorics are exact.  Decimal values
are printed only after the relevant strict inequalities have been decided.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter, defaultdict
from pathlib import Path
import json, math
import sympy as s

records=[]
def record(name, **details):
    records.append({'name':name,'status':'PASS',**details})

@dataclass(frozen=True)
class Q3:
    a:F=F(0)
    b:F=F(0)
    def __post_init__(self):
        object.__setattr__(self,'a',F(self.a));object.__setattr__(self,'b',F(self.b))
    @staticmethod
    def cast(v):return v if isinstance(v,Q3) else Q3(v)
    def __add__(self,o):
        o=self.cast(o);return Q3(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return Q3(-self.a,-self.b)
    def __sub__(self,o):return self+-self.cast(o)
    def __rsub__(self,o):return self.cast(o)+-self
    def __mul__(self,o):
        o=self.cast(o);return Q3(self.a*o.a+3*self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=self.cast(o);d=o.a*o.a-3*o.b*o.b
        assert d!=0
        return self*Q3(o.a/d,-o.b/d)
    def __pow__(self,n):
        assert n>=0
        r=Q3(1)
        for _ in range(n):r=r*self
        return r
    def sign(self):
        a,b=self.a,self.b
        if not b:return (a>0)-(a<0)
        if not a:return (b>0)-(b<0)
        if (a>0)==(b>0):return 1 if a>0 else -1
        d=a*a-3*b*b
        assert d!=0
        return ((d>0)-(d<0))*(1 if a>0 else -1)
    def __lt__(self,o):return (self-self.cast(o)).sign()<0
    def __le__(self,o):return (self-self.cast(o)).sign()<=0
    def __gt__(self,o):return (self-self.cast(o)).sign()>0
    def __ge__(self,o):return (self-self.cast(o)).sign()>=0
    def __float__(self):return float(self.a)+float(self.b)*math.sqrt(3)
    def exact(self):return [str(self.a),str(self.b)]

rt=Q3(0,1)
def psub(x,y):return (x[0]-y[0],x[1]-y[1])
def padd(x,y):return (x[0]+y[0],x[1]+y[1])
def norm2(x):return x[0]**2+x[1]**2
def dist2(x,y):return norm2(psub(x,y))
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def hexnorm(v):return max(abs(v[0]),abs(v[1]),abs(v[0]+v[1]))
def lv(v):return (Q3(2*v[0]+v[1]),Q3(0,v[1]))

# The critical identity is an exact identity modulo the minimal cubic.
l=s.symbols('l');f=l**3-l**2-2*l+1
cross=(2+l-l*l)*(l*l-2)-(3+l-l*l)*(l*l-l-1)
assert s.expand(cross)==-f
lo=s.Rational(18019377358,10**10);hi=s.Rational(18019377359,10**10)
assert f.subs(l,lo)<0<f.subs(l,hi)
assert 3*lo**2-2*hi-2>0
assert lo**2>3 and hi<2
# The cos(7 theta) relation factors with the same cubic at 2 cos(theta).
assert s.factor(2*(s.chebyshevt(7,l/2)+1))==(l+2)*f**2
assert s.factor(l*(l+1)*(l*l-3)-(l*l-2))==(l+2)*f
assert s.expand(-l**3+3*l+2+(l-2)*(l+1)**2)==0
record('critical cubic and half-angle cross multiplication',isolating_interval=[str(lo),str(hi)],polynomial=str(f))

# Zone-word controls, independent of any geometric coordinate realization.
word='1'*7;zone_stats=[]
for m in range(1,10):
    if m>=2:
        assert '22' not in word+word[:1]
        pos=[i for i,c in enumerate(word) if c=='2']
        runs=[(pos[(j+1)%len(pos)]-p-1)%len(word) for j,p in enumerate(pos)]
        assert set(runs)<={1,2}
        if m>=3:
            singles=[i for i,n in enumerate(runs) if n==1]
            gaps=[(singles[(j+1)%len(singles)]-p-1)%len(runs) for j,p in enumerate(singles)]
            assert set(gaps)<={1,2}
            if m>=4:assert all(not(gaps[j]==gaps[(j+1)%len(gaps)]==1) for j in range(len(gaps)))
    zone_stats.append({'zone':m,'length':len(word),'counts':dict(Counter(word))})
    word=''.join('112' if c=='1' else '12' for c in word)
record('cyclic substitution and nonadjacent short closing arcs',zones=zone_stats)

# An independently generated annular triangular complex, sufficient for all
# neighbors of the first five zones.  No assertion about global embedding is
# inferred from this finite model.
adj=defaultdict(set);layers={0:[(0,0)],1:[(1,i) for i in range(7)]};types={(1,i):1 for i in range(7)}
def edge(a,b):adj[a].add(b);adj[b].add(a)
for v in layers[1]:edge((0,0),v)
for j,v in enumerate(layers[1]):edge(v,layers[1][(j+1)%7])
for m in range(1,6):
    old=layers[m];new=[];singles={};shared={}
    for j,v in enumerate(old):
        singles[v]=[]
        for _ in range(3-types[v]):
            q=(m+1,len(new));new.append(q);types[q]=1;singles[v].append(q)
        q=(m+1,len(new));new.append(q);types[q]=2;shared[v]=q
    layers[m+1]=new
    for j,v in enumerate(old):
        for q in [shared[old[(j-1)%len(old)]]]+singles[v]+[shared[v]]:edge(v,q)
    for j,v in enumerate(new):edge(v,new[(j+1)%len(new)])
for m in range(1,6):assert all(len(adj[v])==7 for v in layers[m])
def fan(v):
    ns=sorted(adj[v]);cyc=[ns[0]];prev=None;cur=ns[0]
    while len(cyc)<len(ns):
        nxt=sorted((adj[cur]&adj[v])-{prev})
        nxt=[x for x in nxt if x not in cyc]
        assert nxt
        q=nxt[0];cyc.append(q);prev,cur=cur,q
    assert cyc[0] in adj[cyc[-1]]
    return cyc
fans={v:fan(v) for m in range(1,6) for v in layers[m]}
fixed_vac=(0,0)
def atmost_two(c,S):return len(adj[c]&(S|{fixed_vac,c}))<=2
def triple_join(c,S):
    U=S|{fixed_vac,c};cy=fans[c]
    for step in (1,-1):
      for j in range(7):
        a,i,b=[cy[(j+step*k)%7] for k in range(3)]
        if adj[c]&U!={a,i,b} or not {a,b}<=S:continue
        ac=(adj[a]&adj[i])-{c};bc=(adj[b]&adj[i])-{c}
        if len(ac)!=1 or len(bc)!=1:continue
        a0=next(iter(ac));b0=next(iter(bc))
        if adj[a]&U<={a0,i,c} and adj[b]&U<={c,i,b0}:return True
    return False
def nine_join(c,S):
    U=S|{fixed_vac,c};cy=fans[c]
    for step in (1,-1):
      for j in range(7):
        c1,c2,c3=[cy[(j+step*k)%7] for k in range(3)]
        if not {c1,c3}<=S or c2 not in U or not adj[c]&U<={c1,c2,c3}:continue
        a=(adj[c1]&adj[c2])-{c};b=(adj[c2]&adj[c3])-{c}
        if len(a)!=1 or len(b)!=1:continue
        c4=next(iter(a));c5=next(iter(b))
        if c5 not in U or c5 not in fans:continue
        cy5=fans[c5]
        for st in (1,-1):
          k=cy5.index(c2)
          chain=[cy5[(k+st*t)%7] for t in range(5)]
          if chain[1]!=c3:continue
          _,_,c6,c7,c8=chain
          if not {c6,c7}<=S:continue
          if len({c,c1,c2,c3,c4,c5,c6,c7,c8})!=9:continue
          allow={c1:{c4,c2,c},c3:{c,c2,c5,c6},c6:{c3,c5,c7},c7:{c6,c5,c8}}
          if any(not adj[v]&U<=w for v,w in allow.items()):continue
          # Both consecutive five-neighbor fans and the seven-site path.
          cy2=fans[c2];target=[c4,c1,c,c3,c5]
          assert any(all(cy2[(cy2.index(c4)+ss*t)%7]==target[t] for t in range(5)) for ss in (1,-1))
          path=[c4,c1,c,c3,c6,c7,c8]
          assert all(v in adj[u] for u,v in zip(path,path[1:]))
          return True
    return False
S=set();joining=[]
for m in range(1,6):
    todo=set(layers[m]);counts=Counter();tests={'A':atmost_two,'B':triple_join,'nine':nine_join}
    def join(c,name):
        if c in S:return
        assert c in todo and tests[name](c,S),(m,c,name)
        S.add(c);todo.remove(c);counts[name]+=1
    if m==1:
        for j,c in enumerate(layers[m]):join(c,'A' if j<6 else 'B')
    else:
        for c in layers[m]:
            if types[c]==2:join(c,'A')
        cyc=layers[m];twos=[j for j,c in enumerate(cyc) if types[c]==2]
        groups=[]
        for k,t in enumerate(twos):
            nxt=twos[(k+1)%len(twos)];g=[];j=(t+1)%len(cyc)
            while j!=nxt:g.append(cyc[j]);j=(j+1)%len(cyc)
            groups.append(g)
        if m==2:
            assert all(len(g)==2 for g in groups)
            for k,g in enumerate(groups):
                join(g[0],'A');join(g[1],'B' if k<len(groups)-1 else 'nine')
        else:
            singles=[k for k,g in enumerate(groups) if len(g)==1]
            arcs=[]
            for j,k in enumerate(singles):
                end=singles[(j+1)%len(singles)];ds=[];q=(k+1)%len(groups)
                while q!=end:ds.append(groups[q]);q=(q+1)%len(groups)
                assert len(ds) in (1,2)
                arcs.append((groups[k][0],ds,groups[end][0]))
            for short in (True,False):
                for left,ds,right in arcs:
                    if (len(ds)==1)!=short:continue
                    join(left,'B');join(right,'B')
                    if short:
                        join(ds[0][0],'A');join(ds[0][1],'nine')
                    else:
                        join(ds[0][0],'A');join(ds[1][1],'A')
                        join(ds[1][0],'B');join(ds[0][1],'nine')
    assert not todo
    joining.append({'zone':m,'sites':len(layers[m]),'join_counts':dict(counts)})
record('finite annular closure with exact local hypothesis checks',layers=joining,sites_joined=len(S))

# The printed thirty-point model, reconstructed from its five rational seeds.
Z=(Q3(5),Q3(0,5))
seed=[('1.479767','.513396'),('3.292220','1.464194'),('5','.331489'),
      ('6.707780','1.464194'),('8.520233','.513396')]
def rot(p):
    x,y=psub(p,Z)
    return padd(Z,((x-rt*y)/2,(rt*x+y)/2))
X=[]
for x,y in seed:
    p=(Q3(F(x)),Q3(F(y)))
    for j in range(6):X.append(p);p=rot(p)
    assert p==(Q3(F(x)),Q3(F(y)))
assert len(set(X))==30
assert all(norm2(psub(x,Z))<81 for x in X)
sites={(i,j):padd(Z,lv((i,j))) for i in range(-6,7) for j in range(-6,7) if hexnorm((i,j))<=6}
assert len(sites)==127
pair_d=[dist2(x,y) for x,y in combinations(X,2)]
assert all(4<q for q in pair_d)
assert all(x!=v for x in X for v in sites.values())
kill_by_x=[{ij for ij,v in sites.items() if dist2(x,v)<4} for x in X]
K=set().union(*kill_by_x)
assert K=={ij for ij in sites if hexnorm(ij) in (4,5)}
multiplicity=Counter(ij for k in kill_by_x for ij in k)
assert Counter(multiplicity.values())==Counter({2:48,3:6})
assert Counter(map(len,kill_by_x))==Counter({4:24,3:6})
nonkill=[dist2(x,v) for x in X for ij,v in sites.items() if ij not in K]
second=[sorted(dist2(x,sites[ij]) for x in X)[1] for ij in K]
assert 4<min(nonkill) and max(second)<4
# Global cutoff: 4(i²+ij+j²) >= 3 max(|i|,|j|,|i+j|)².
i,j=s.symbols('i j')
q=4*(i*i+i*j+j*j)
assert s.expand(q-3*i*i)==s.expand((i+2*j)**2)
assert s.expand(q-3*j*j)==s.expand((2*i+j)**2)
assert s.expand(q-3*(i+j)**2)==s.expand((i-j)**2)
assert 7*rt>12
# Points outside the enumerated graph ball therefore have distance >3 from X.
assert min(nonkill)<9
record('thirty-point exact Q(sqrt(3)) certificate',points=30,point_pairs=len(pair_d),
       tested_lattice_sites=len(sites),distance_decisions=30*len(sites),killed_sites=len(K),
       killer_multiplicities=dict(Counter(multiplicity.values())),owner_types=dict(Counter(map(len,kill_by_x))),
       minimum_pair_squared=min(pair_d).exact(),minimum_pair_distance=math.sqrt(float(min(pair_d))),
       minimum_nonkilled_squared=min(nonkill).exact(),minimum_nonkilled_distance=math.sqrt(float(min(nonkill))),
       maximum_second_killer_squared=max(second).exact(),maximum_second_killer_distance=math.sqrt(float(max(second))),
       fixed_inner_island=sum(hexnorm(v)<=3 for v in sites),surplus=len(K)-len(X),
       cutoff='all |x-Z|<9; graph radius >=7 implies |v-Z|>=7 sqrt(3)>12')

# Full kill types for two exact small examples, including strict tangency.
tiny_sites={(i,j):lv((i,j)) for i in range(-3,4) for j in range(-3,4)}
triangle=(Q3(1),rt/3);lozenge=(Q3(1),Q3(0))
kt={v for v,p in tiny_sites.items() if dist2(triangle,p)<4}
kl={v for v,p in tiny_sites.items() if dist2(lozenge,p)<4}
assert kt=={(0,0),(1,0),(0,1)}
assert kl=={(0,0),(1,0),(0,1),(1,-1)}
assert dist2((Q3(0),Q3(0)),(Q3(2),Q3(0)))==Q3(4)
record('worked triangular and lozenge kill sets and open tangency',triangle=sorted(kt),lozenge=sorted(kl),strict_boundary_not_killed=True)

# Exact area-corner inequalities and near-lattice constants.
params=[(F(29,200),F(155,169),F(5,26)),(F(119,800),F(556,625),F(1,5))]
for a,kappa,R in params:
    assert 1+kappa<2
    checks=[]
    for bits in product((0,1),repeat=3):
        qs=[1+kappa*b for b in bits];excess=sum(qs)-3
        H=2*sum(qs[t]*qs[(t+1)%3] for t in range(3))-sum(x*x for x in qs)
        gap=Q3(H-3-4*a*a*excess*excess,-4*a*excess)
        assert Q3(0)<=gap
        assert (gap==Q3(0))==(bits==(0,0,0))
        checks.append({'bits':bits,'squared_inequality_gap':gap.exact()})
    margin=rt*a-(rt-3*a)*R
    assert Q3(0)<margin
    record('area charge corners and strict ring margin',a=str(a),kappa=str(kappa),R=str(R),corners=checks,ring_margin=margin.exact())

# The twelve-dimensional real ring quadratic form, evaluated in every real
# and imaginary Fourier mode.  The proof uses this exact diagonalization.
cs=[Q3(1),Q3(F(1,2)),Q3(F(-1,2)),Q3(-1),Q3(F(-1,2)),Q3(F(1,2))]
sn=[Q3(0),rt/2,rt/2,Q3(0),-rt/2,-rt/2]
for a,kappa,R in params:
    z=rt/4-a;evals=[]
    for k in range(6):
        u=[(cs[(k*j)%6],sn[(k*j)%6]) for j in range(6)]
        D=sum(norm2(psub(u[(j+1)%6],u[j])) for j in range(6))
        Q=sum(det(u[j],u[(j+1)%6]) for j in range(6))/2
        lam=2*z*(1-cs[k])-sn[k]/2
        assert z*D-Q==6*lam
        # Multiplication by i gives the other real eigenvector, same value.
        ui=[(-y,x) for x,y in u]
        assert sum(det(ui[j],ui[(j+1)%6]) for j in range(6))/2==Q
        evals.append(lam)
    assert max(evals)==rt-3*a and evals[4]==max(evals)
    record('six ring Fourier eigenvalues',a=str(a),eigenvalues=[v.exact() for v in evals],max_at=4)

# All eighteen outward rays: exact pairwise edge-disjointness for entire
# rays, not merely for an initial finite sample.
unit=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
rays=[(unit[j],unit[(j+dj)%6]) for j in range(6) for dj in (-1,0,1)]
def deti(x,y):return x[0]*y[1]-x[1]*y[0]
parallel=0
for (u,e),(v,fv) in combinations(rays,2):
    if deti(e,fv):continue
    dv=(v[0]-u[0],v[1]-u[1])
    if deti(e,dv):continue
    parallel+=1
    t=F(dv[0],e[0]) if e[0] else F(dv[1],e[1])
    assert fv==(-e[0],-e[1]) and t<=0
record('eighteen infinite outward rays are pairwise edge-disjoint',rays=len(rays),ray_pairs=153,collinear_oppositely_directed_pairs=parallel)

# The triangular-type projection improvement is an exact algebraic comparison.
assert 431**2>297*25**2
assert F(431,25)/25+F(1,5)==F(556,625)
assert (1+2*F(5,26))**2==1+F(155,169)
record('both bond-cap reductions',general_squared_cap='324/169',triangular_cap='(sqrt(297)+5)/25 < 556/625')

# Coordinate-width identity underlying the full-tile isoperimetric estimate.
a,b,d=s.symbols('a b d')
lhs=2*a*b-(a+b-d)**2/2
rhs=(a+b+d)**2/6-s.Rational(2,3)*(a*a+b*b+d*d-a*b-a*d-b*d)
assert s.expand(lhs-rhs)==0
assert s.expand(2*(a*a+b*b+d*d-a*b-a*d-b*d))==s.expand((a-b)**2+(a-d)**2+(b-d)**2)
record('hexagonal coordinate-width identity and nonnegative remainder',identity=str(s.expand(lhs)))

# Original illustration, generated from the independently reconstructed exact
# data.  Decimal coordinates below are for drawing only.
fig=Path(__file__).parents[1]/'figures'/'046_thirty_points.tex';fig.parent.mkdir(exist_ok=True)
tex=['\\begin{tikzpicture}[x=0.28cm,y=0.28cm]']
for ij,v in sorted(sites.items()):
    if hexnorm(ij)>5:continue
    x,y=map(float,psub(v,Z))
    col='black!30' if ij not in K else ('blue!70!black' if multiplicity[ij]==2 else 'orange!85!black')
    tex.append(f'\\fill[{col}] ({x:.7f},{y:.7f}) circle (0.105);')
for p in X:
    x,y=map(float,psub(p,Z))
    tex.append(f'\\draw[red!65!black,thin] ({x:.7f},{y:.7f}) circle (1);')
    tex.append(f'\\fill[red!65!black] ({x:.7f},{y:.7f}) circle (0.065);')
tex+=['\\node[fill=white,inner sep=2pt,font=\\small] at (0,0) {$37$ fixed sites};','\\end{tikzpicture}']
fig.write_text('\n'.join(tex)+'\n')
out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'scope':'exact finite corroboration; no Lean execution or infinite-search claim','records':records},indent=2))
print(json.dumps({'records':len(records),'status':'PASS','output':str(out),'figure':str(fig)}))
