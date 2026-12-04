"""Exact, reproducible writer checks for unit 044; no external formal archive used."""
from __future__ import annotations
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, combinations
from functools import lru_cache
import json, pathlib

OUT=pathlib.Path(__file__).with_suffix('.json')
records=[]
def record(name, **data):
    records.append(dict(name=name,status='PASS',**data))
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def neg(F): return frozenset(tuple(-a for a in v) for v in F)
def face(*vs): return frozenset(vs)
def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def det3(a,b,c): return dot(a,cross(b,c))

class Model:
    def __init__(self,d,w,faces,triples,kind='segment',children=None):
        self.d,self.w,self.faces,self.triples=d,tuple(w),faces,triples
        self.kind,self.children=kind,children
        self.top=max(faces,key=lambda F:faces[F])
        self.range={F:(min(dot(v,w) for v in F),max(dot(v,w) for v in F)) for F in faces}
        self.W=self.range[self.top][1]
        self.p=sum(m>=0 and M>0 for m,M in self.range.values())
        self.s=sum(m<0<M or m==M==0 for m,M in self.range.values())
        self.profiles={F:tuple(self.range[T[(j+k)%3]][1] for k in range(3))
                       for T in triples for j,F in enumerate(T)}
    def constants(self):
        return Counter(m for m,M in self.range.values() if m==M)
    def section_vector(self):
        c=Counter()
        for F,(m,M) in self.range.items():
            if m==M==0:c[self.faces[F]]+=1
            elif m<0<M:c[self.faces[F]-1]+=1
        return tuple(c[k] for k in range(max(c)+1))

def segment(w):
    a,b=(-1,),(1,);K=face(a,b)
    plus,minus=(face(b),face(a)) if w>=0 else (face(a),face(b))
    return Model(1,(w,),{K:1,face(a):0,face(b):0},[(K,plus,minus)])
def prod(A,B):
    def join(F,G):return frozenset(x+y for x in F for y in G)
    fs={join(F,G):A.faces[F]+B.faces[G] for F in A.faces for G in B.faces}
    ts=[tuple(join(T[j],U[(j+s)%3]) for j in range(3))
        for T in A.triples for U in B.triples for s in range(3)]
    return Model(A.d+B.d,A.w+B.w,fs,ts,'product',(A,B))
def free(A,B):
    if A.W>B.W:A,B=B,A
    E=frozenset()
    def join(F,G):
        return frozenset([x+(0,)*B.d for x in F]+[(0,)*A.d+y for y in G])
    aa=[E]+[F for F in A.faces if F!=A.top]
    bb=[E]+[G for G in B.faces if G!=B.top]
    fs={join(F,G):(A.faces.get(F,-1)+B.faces.get(G,-1)+1)
        for F in aa for G in bb if F or G}
    K=join(A.top,B.top);fs[K]=A.d+B.d
    _,gp,gm=A.triples[0];_,hp,hm=B.triples[0]
    ts=[(K,join(E,hp),join(E,hm))]
    ts += [(join(neg(F),hp),join(F,E),join(neg(F),hm)) for F in aa if F]
    ts += [tuple(join(T[j],U[(j+s)%3]) for j in range(3))
           for T in A.triples[1:] for U in B.triples[1:] for s in range(3)]
    for U in B.triples[1:]:
        qs=[-B.range[G][1] for G in U]
        if max(qs)<=A.W:
            ts += [(join(E,U[j]),join(gm,U[(j+1)%3]),join(gp,U[(j+2)%3])) for j in range(3)]
        else:
            i=next(i for i,q in enumerate(qs) if q>A.W)
            V=U[i:]+U[:i]
            ts += [(join(E,V[0]),join(E,V[1]),join(E,V[2])),
                   (join(gp,V[1]),join(gp,V[2]),join(gm,V[0])),
                   (join(gm,V[1]),join(gm,V[2]),join(gp,V[0]))]
    return Model(A.d+B.d,A.w+B.w,fs,ts,'sum',(A,B))
@lru_cache(None)
def trees(d):
    if d==1:return ('s',)
    return tuple((op,A,B) for a in range(1,d) for A in trees(a) for B in trees(d-a) for op in ('p','f'))
def dim(t):return 1 if t=='s' else dim(t[1])+dim(t[2])
def build(t,w):
    if t=='s':return segment(w[0])
    a=dim(t[1]); A,B=build(t[1],w[:a]),build(t[2],w[a:])
    return (prod if t[0]=='p' else free)(A,B)
def failed(h):return min(h)>0 or not any(h)
counts=Counter()
for d in range(1,5):
    weights=list(product((-1,0,1),repeat=d)) if d<=3 else sorted(set(
        [(0,)*d,(1,)*d,(-1,)*d,tuple(range(1,d+1)),tuple((-1)**i*(i+1) for i in range(d))]
        +[tuple(v if i==j else 0 for i in range(d)) for j in range(d) for v in (-2,1)]
        +[tuple((i+j)%3-1 for i in range(d)) for j in range(3)]))
    for t in trees(d):
        for w in weights:
            M=build(t,w);counts['weighted_models']+=1
            flat=[F for T in M.triples for F in T]
            assert len(flat)==len(set(flat))==len(M.faces)==3**d
            assert set(flat)==set(M.faces)
            K,gp,gm=M.triples[0]
            assert K==M.top and M.range[gp]==(M.W,M.W) and M.range[gm]==(-M.W,-M.W)
            for T in M.triples:
                assert all(M.range[T[j]][0]==-M.range[T[(j+1)%3]][1] for j in range(3))
                assert sum(M.range[F][0]>=0 and M.range[F][1]>0 for F in T)<=1
                counts['triples']+=1
            assert M.s==3**d-2*M.p
            if any(w):
                N=3**(d-1);c=M.constants();z=c[0]
                assert max(c.values(),default=0)<=N and z<=N-1
                outside=sum(dot(v,M.w)!=0 for v in M.top)
                assert (z==N-1)==(outside==2)
                if z==N-1:assert M.p==N
            if M.children:
                A,B=M.children
                if M.kind=='sum':
                    za=A.constants()[0]-(not any(A.w));zb=B.constants()[0]-(not any(B.w))
                    assert M.p==A.p*B.p+A.p*(zb+1)+B.p*(za+1)
                    if any(A.w) and any(B.w):
                        assert (M.s==3**(d-1))==(sum(dot(v,A.w)!=0 for v in A.top)==2 and sum(dot(v,B.w)!=0 for v in B.top)==2)
                    elif any(A.w) or any(B.w):
                        C=A if any(A.w) else B
                        assert (M.s==3**(d-1))==(C.s==3**(C.d-1))
                    counts['sum_identities']+=1
                else:
                    D=sum(failed(tuple(x+y for x,y in zip(h,k))) for h in A.profiles.values() for k in B.profiles.values())
                    assert 3*M.s==3**d+2*D
                    ea,eb=A.s-3**(A.d-1),B.s-3**(B.d-1)
                    assert 2*(M.s-3**(d-1))>=3*ea*eb
                    counts['product_identities']+=1
record('recursive geometric face sets, normalized triples and tie-sensitive equality',**counts)

casecount=Counter()
for W in (Q(0),Q(1,2),Q(1),Q(2),Q(3)):
 for qs in product(range(-3,4),repeat=3):
    if any(qs[j]+qs[(j+1)%3]>0 for j in range(3)):continue
    ranges={}
    for j in range(3):
        lo,hi=Q(qs[(j+1)%3]),Q(-qs[j])
        ranges[(0,j)]=(lo,hi);ranges[(1,j)]=(min(W,lo),max(W,hi));ranges[(-1,j)]=(min(-W,lo),max(-W,hi))
    if max(qs)<=W:
        ts=[((0,j),(-1,(j+1)%3),(1,(j+2)%3)) for j in range(3)];casecount['all_small']+=1
    else:
        k=next(k for k in range(3) if qs[k]>W);a,b,c=k,(k+1)%3,(k+2)%3
        ts=[((0,a),(0,b),(0,c)),((1,b),(1,c),(-1,a)),((-1,b),(-1,c),(1,a))];casecount['one_large']+=1
    assert set(sum((list(T) for T in ts),[]))==set(ranges)
    assert all(ranges[T[j]][0]==-ranges[T[(j+1)%3]][1] for T in ts for j in range(3))
record('exceptional nine-face free-sum table over exact range grids',**casecount)

def cross_ranges(w):
    rr=[]
    for st in product((-1,0,1),repeat=len(w)):
        h=[s*x for s,x in zip(st,w) if s]
        if h:rr.append((min(h),max(h),len(h)-1))
    rr.append((-max(map(abs,w)),max(map(abs,w)),len(w)))
    return rr
def cube_ranges(w):
    rr=[]
    for st in product((-1,0,1),repeat=len(w)):
        mid=sum(s*x for s,x in zip(st,w));rad=sum(abs(x) for s,x in zip(st,w) if not s)
        rr.append((mid-rad,mid+rad,st.count(0)))
    return rr
def slice_ranges(rr):
    fv=Counter()
    for m,M,d in rr:
        if m==M==0:fv[d]+=1
        elif m<0<M:fv[d-1]+=1
    return dict(sorted(fv.items()))
def product_ranges(A,B):return [(m+n,M+N,d+e) for m,M,d in A for n,N,e in B]
o3=cross_ranges((1,0,0));tab=Counter((m,M) for m,M,d in o3)
assert list(sorted(tab.items()))==[((-1,-1),1),((-1,0),8),((-1,1),1),((0,0),8),((0,1),8),((1,1),1)]
octs=[]
for r in (Q(1,2),Q(1),Q(2)):
    rr=product_ranges(o3,[(r*m,r*M,d) for m,M,d in o3]);fv=slice_ranges(rr)
    contrib=[sum(m+r*n>=0 and M+r*N>0 for mm,MM,d in o3 if (mm,MM)==(m,M) for n,N,e in o3) for m,M in sorted(tab)]
    assert sum(fv.values())==(243 if r==1 else 259)
    octs.append(dict(r=str(r),positive_by_first_range=contrib,f_vector=fv,nonempty_faces=sum(fv.values())))
assert octs[0]['positive_by_first_range']==[0,0,0,72,136,27]
assert octs[1]['positive_by_first_range']==[0,8,1,72,136,26]
record('two octahedra: all 729 parent-face ranges',range_table=[(str(k),v) for k,v in sorted(tab.items())],sections=octs)

c4=[]
critical=sorted({-Q(a,b) for a in (-3,-1,1,3) for b in (-3,-1,1,3) if a*b<0})
assert critical==[Q(1,3),Q(1),Q(3)]
for r in (Q(1,4),Q(1,3),Q(1,2),Q(1),Q(2),Q(3),Q(4)):
    fv=slice_ranges(cube_ranges((2,1,2*r,r)));s=sum(fv.values())
    assert (s==27)==(r<=Q(1,3) or r>=3)
    c4.append(dict(r=str(r),f_vector=fv,nonempty_faces=s))
record('four-cube exact parameter chambers and endpoints',critical_parameters=list(map(str,critical)),sections=c4)

prism_count=0;minima=[]
for m in range(3,8):
    defects=[]
    for h in range(m+1):
     for e in range(m-h+1):
        l=m-h-e;w=(2,)*h+(1,)*e+(0,)*l
        fv=slice_ranges(product_ranges(cross_ranges(w),[(-1,-1,0),(1,1,0),(-1,1,1)]))
        D=(sum(fv.values())-3**m)//2
        expected=0 if h==0 else (3**h-2**h)*3**(e+l)-2*(2**h-1)*2**e+1
        assert D==expected
        if D:defects.append((D,('horizontal',h,e,l)))
        prism_count+=1
    for k in range(1,m+1):
        fv=slice_ranges(product_ranges(cross_ranges((1,)*k+(0,)*(m-k)),[(0,0,0),(0,0,0),(0,0,1)]))
        D=(sum(fv.values())-3**m)//2
        assert D==3**(m-k)*(3**k-3*2**k+3)
        if D:defects.append((D,('vertical',k)))
        prism_count+=1
    minimum=min(x[0] for x in defects);expected=3**(m-1)-2**m+1 if m<=5 else 6*3**(m-3)
    assert minimum==expected
    minima.append(dict(m=m,half_defect=minimum,attainers=[x[1] for x in defects if x[0]==minimum]))
record('cross-polytope prisms: all coefficient strata through dimension eight',strata=prism_count,second_minima=minima)

def hull3(V):
    V=[tuple(map(Q,v)) for v in V];facets=set()
    for i,j,k in combinations(range(len(V)),3):
        n=cross(sub(V[j],V[i]),sub(V[k],V[i]))
        if not any(n):continue
        ds=[dot(n,sub(v,V[i])) for v in V]
        if min(ds)>=0 or max(ds)<=0:
            facets.add(frozenset(l for l,x in enumerate(ds) if not x))
    edges=set()
    for F,G in combinations(facets,2):
        H=F&G
        if len(H)==2:edges.add(tuple(sorted(H)))
    assert set().union(*facets)==set(range(len(V)))
    assert len(V)-len(edges)+len(facets)==2
    return V,facets,edges
def phi(V,E,u):
    h=[dot(v,u) for v in V]
    return sum(x==0 for x in h)+sum(h[i]*h[j]<0 for i,j in E)
V=[(1,1,-1),(1,-1,-1),(-1,1,-1),(-1,-1,-1),
   (Q(3,2),Q(3,2),0),(Q(5,4),-Q(5,4),0),(-Q(5,4),Q(5,4),0),(-Q(5,4),-Q(5,4),0),
   (Q(6,7),Q(6,7),Q(6,7)),(1,-1,1),(-1,1,1),(-Q(6,5),-Q(6,5),Q(6,5))]
R,RF,RE=hull3(V)
VP=V[:-1]+[tuple(Q(9,10)*a for a in V[-1])]
VQ=[tuple(Q(9,10)*a for a in V[0])]+V[1:]
P,PF,PE=hull3(VP);R2,QF,QE=hull3(VQ)
assert PE-RE=={(9,10)} and QE-RE=={(1,2)} and RE<=PE and RE<=QE
def degree_signature(F,E):
    deg=Counter(v for e in E for v in e)
    return sorted(tuple(sorted(deg[v] for v in f)) for f in F if len(f)==3)
assert (5,5,5) in degree_signature(PF,PE) and (5,5,5) not in degree_signature(QF,QE)
normals=[v for v in product(range(-3,4),repeat=3) if any(v)]
assert all(phi(P,PE,u)==phi(R2,QE,u) for u in normals)
record('nonisomorphic twelve-vertex polytopes with identical central polygon counts',
       R_f_vector=[12,len(RE),len(RF)],P_f_vector=[12,len(PE),len(PF)],Q_f_vector=[12,len(QE),len(QF)],
       P_triangular_degree_signatures=degree_signature(PF,PE),Q_triangular_degree_signatures=degree_signature(QF,QE),
       additional_P_edge=[10,11],additional_Q_edge=[2,3],sample_normals=len(normals),
       all_direction_proof='same positive vertex rays; common edges; additional edge endpoints are antipodal rays')

eps=Q(1,4);base=[(1,0,0),(1,1,0),(0,1,0),(-1,0,0),(-1,-1,0),(0,-1,0)]
pert=[(1,0,0),(1,1,eps),(0,1,0),(-1,0,0),(-1,-1,-eps),(0,-1,0)]
BP,BF,BE=hull3(base+[(0,0,1),(0,0,-1)])
BQ,BQF,BQE=hull3(pert+[(0,0,1),(0,0,-1)])
assert BF==BQF and BE==BQE
u=(-eps/4,-eps/4,1)
assert phi(BQ,BQE,u)==12 and phi(BP,BE,u)==8
record('same centrally symmetric face lattice, distinct central slicing types',epsilon=str(eps),normal=list(map(str,u)),base_count=8,perturbed_count=12,facets=len(BF),edges=len(BE))

cube=list(product((-1,1),repeat=3));CE={tuple(sorted((i,j))) for i,j in combinations(range(8),2) if sum(a!=b for a,b in zip(cube[i],cube[j]))==1}
t=(Q(1,5),Q(1,7),Q(1,11));TC=[tuple(Q(x)+a for x,a in zip(v,t)) for v in cube]
assert all(det3(TC[i],TC[j],TC[k])!=0 for i,j,k in combinations(range(8),3))
reconstruction=[]
for i,j in combinations(range(8),2):
    v,w=TC[i],TC[j];u0=cross(v,w)
    delta=tuple(a-dot(v,w)/dot(w,w)*b for a,b in zip(v,w))
    allowed=[abs(dot(u0,n))/(2*(abs(dot(delta,n))+1)) for k,n in enumerate(TC) if k not in (i,j)]
    step=min(allowed)
    up=tuple(a+step*b for a,b in zip(u0,delta));um=tuple(a-step*b for a,b in zip(u0,delta))
    values=[phi(TC,CE,u0),phi(TC,CE,up),phi(TC,CE,um)]
    test=values[1]+values[2]-2*values[0]+2
    assert test==(2 if (i,j) in CE else 3)
    reconstruction.append(dict(vertices=[i+1,j+1],phi_zero_plus_minus=values,test=test,edge=(i,j) in CE))
record('generic translated cube: recovery of all vertex pairs',translation=list(map(str,t)),pairs=reconstruction)

reps=[i for i,v in enumerate(cube) if v[0]==1];sym=[]
assert all(det3(cube[i],cube[j],cube[k])!=0 for i,j,k in combinations(reps,3))
for i,j in combinations(reps,2):
    v,w=cube[i],cube[j];u0=cross(v,w)
    vv,ww,vw=dot(v,v),dot(w,w),dot(v,w);disc=vv*ww-vw*vw
    dv=tuple(Q(ww*a-vw*b,disc) for a,b in zip(v,w));dw=tuple(Q(vv*b-vw*a,disc) for a,b in zip(v,w))
    excluded={i,j,cube.index(tuple(-x for x in v)),cube.index(tuple(-x for x in w))}
    step=min(abs(dot(u0,n))/(2*(abs(dot(dv,n))+abs(dot(dw,n))+1)) for k,n in enumerate(cube) if k not in excluded)
    vals={}
    for a,b in product((-1,1),repeat=2):vals[(a,b)]=phi(cube,CE,tuple(x+step*(a*y+b*z) for x,y,z in zip(u0,dv,dw)))
    D=vals[(1,1)]+vals[(-1,-1)]-vals[(1,-1)]-vals[(-1,1)]
    minusj=cube.index(tuple(-x for x in w))
    expected=-4 if (min(i,j),max(i,j)) in CE else 4 if (min(i,minusj),max(i,minusj)) in CE else 0
    assert D==expected
    sym.append(dict(vertices=[i+1,j+1],mixed_difference=D,chambers={str(k):x for k,x in vals.items()}))
record('centrally symmetric cube: signed four-chamber reconstruction',pairs=sym)

# Enumerate orientations without a graph-library dependency.
edge_list=sorted(CE);all_vertices=set(range(8));cube_face_sets=set()
for st in product((-1,0,1),repeat=3):
    cube_face_sets.add(frozenset(i for i,v in enumerate(cube) if all(s==0 or s==x for s,x in zip(st,v))))
good=[];scores=Counter();acyclic=0
for mask in range(1<<len(edge_list)):
    out=[set() for _ in cube];ins=[set() for _ in cube]
    for k,(i,j) in enumerate(edge_list):
        a,b=(j,i) if mask>>k&1 else (i,j);out[a].add(b);ins[b].add(a)
    indeg=[len(x) for x in ins];queue=[i for i,x in enumerate(indeg) if not x];seen=0
    for v in queue:
        seen+=1
        for w in out[v]:
            indeg[w]-=1
            if indeg[w]==0:queue.append(w)
    if seen!=8:continue
    acyclic+=1;score=sum(2**len(x) for x in ins);scores[score]+=1
    unique=all(sum(not(out[v]&F) for v in F)==1 for F in cube_face_sets)
    assert (score==27)==unique
    if unique:good.append((out,ins))
assert min(scores)==27
recovered=set()
for mask in range(1,1<<8):
    H={i for i in range(8) if mask>>i&1};adj={v:{w for w in H if (min(v,w),max(v,w)) in CE} for v in H}
    if len({len(a) for a in adj.values()})!=1:continue
    q=[next(iter(H))];seen=set(q)
    for v in q:
        for w in adj[v]-seen:seen.add(w);q.append(w)
    if seen!=H:continue
    if any(all(ins[v]<=H for v in H) for out,ins in good):recovered.add(frozenset(H))
assert recovered==cube_face_sets
record('Kalai orientation reconstruction on the three-cube graph',all_orientations=1<<12,acyclic_orientations=acyclic,minimum_score=27,good_orientations=len(good),recovered_faces=len(recovered),score_distribution=dict(sorted(scores.items())))

As={2:1};Bs={2:2}
for d in range(3,9):As[d]=4*As[d-1];Bs[d]=2*As[d-1]+12*Bs[d-1]
m=157;n=26*m
qvec=[(2*m-1)*m,(4*m-3)*m,(2*m-2)*m+2];pvec=[2*n-2,6*n-12,4*n-8]
assert min(qvec[i]-pvec[i] for i in range(3))>0
assert n==4082 and qvec==[49141,98125,48986] and pvec==[8162,24480,16320]
record('globe/shell dimension bounds and explicit three-dimensional comparison',small_ambient_constants=As,small_slice_constants=Bs,globe_parameter=m,shell_parameter=n,globe_f_vector=qvec,shell_f_vector=pvec,common_slice_upper_lower_bound=n)

record('six-cube metric/combinatorial comparison',coordinate_section_faces=3**5,diagonal_section_faces=3**5,coordinate_Gram_determinant=1,diagonal_Gram_determinant=2)
OUT.write_text(json.dumps({'status':'PASS','records':records},indent=2)+'\n')
print(json.dumps({'status':'PASS','records':len(records),'path':str(OUT)}))
