# Orientations of the edges of the Poincare dodecahedral space (dodecahedron, opposite faces glued with a twist of 1/10)
# such that all six pentagons are isomorphic as pentagons with oriented edges.
# Pull-back to the 120-cell is invariant under the binary icosahedral group, which is simply transitive on the cells.
import itertools, math
phi=(1+5**.5)/2
V=[(a,b,c) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
for a in(-1,1):
    for b in(-1,1):
        V+=[(0,a/phi,b*phi),(a/phi,b*phi,0),(a*phi,0,b/phi)]
d=lambda p,q: math.dist(p,q)
E=[(i,j) for i in range(20) for j in range(i+1,20) if abs(d(V[i],V[j])-2/phi)<1e-9]
assert len(E)==30
# faces: normals are the icosahedron vertices
N=[]
for a in(-1,1):
    for b in(-1,1): N+=[(0,a*phi,b),(a*phi,b,0),(a,0,b*phi)]
def dot(p,q): return sum(x*y for x,y in zip(p,q))
def cross(p,q): return (p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0])
F=[]
for n in N:
    m=max(dot(n,v) for v in V); vs=[i for i in range(20) if abs(dot(n,V[i])-m)<1e-9]; assert len(vs)==5
    c=tuple(sum(V[i][k] for i in vs)/5 for k in range(3)); u=tuple(V[vs[0]][k]-c[k] for k in range(3)); w=cross(n,u)
    ln=math.sqrt(dot(n,n)); w=tuple(x/ln for x in w)
    ang=lambda i:(math.atan2(dot(tuple(V[i][k]-c[k] for k in range(3)),w),dot(tuple(V[i][k]-c[k] for k in range(3)),u)))%(2*math.pi)
    vs.sort(key=ang); F.append(vs)
pt={tuple(round(x,6) for x in V[i]):i for i in range(20)}
def rot(p,n,t):
    ln=math.sqrt(dot(n,n)); n=tuple(x/ln for x in n); c,s=math.cos(t),math.sin(t); cr=cross(n,p); dd=dot(n,p)
    return tuple(p[k]*c+cr[k]*s+n[k]*dd*(1-c) for k in range(3))
# glue face with normal n to opposite face: translation along -n (projection) followed by rotation by pi/5 about n
glue=[]
for f,n in enumerate(N):
    g=[k for k in range(12) if all(abs(N[k][t]+n[t])<1e-9 for t in range(3))][0]
    if f<g:
        ln2=dot(n,n); m={}
        for i in F[f]:
            p=V[i]; h=dot(p,n)/ln2; q=tuple(p[k]-2*h*n[k] for k in range(3)); q=rot(q,n,math.pi/5)
            m[i]=pt[tuple(round(x,6)+0.0 for x in q)]
        glue.append((f,g,m))
# union find on oriented edges
par={}
def find(x):
    while par[x]!=x: x=par[x]
    return x
for i,j in E: par[(i,j)]=(i,j); par[(j,i)]=(j,i)
for f,g,m in glue:
    c=F[f]
    for a in range(5):
        i,j=c[a],c[(a+1)%5]
        for x,y in((i,j),(j,i)):
            r,s=find((x,y)),find((m[x],m[y]))
            if r!=s: par[r]=s
cl={}
for e in par: cl.setdefault(find(e),[]).append(e)
print('classes of oriented edges',len(cl),sorted(len(v) for v in cl.values()))
reps=[]; seen=set()
for r in cl:
    i,j=cl[r][0]; r2=find((j,i)); assert r!=r2
    if r not in seen: reps.append((r,r2)); seen|={r,r2}
print('edges of the quotient',len(reps),'vertices', end=' ')
pv=list(range(20))
def fv(x):
    while pv[x]!=x: x=pv[x]
    return x
for f,g,m in glue:
    for i,j in m.items(): pv[fv(i)]=fv(j)
print(len({fv(i) for i in range(20)}))
def canon(w):
    c=[]
    for s in range(5):
        r=w[s:]+w[:s]; c.append(tuple(r)); rr=[1-x for x in reversed(r)]; c.append(tuple(rr))
    return min(c)
sol={}
for bits in itertools.product((0,1),repeat=len(reps)):
    pos={}
    for b,(r,r2) in zip(bits,reps): pos[r]=1-b; pos[r2]=b
    ty={canon([pos[find((c[a],c[(a+1)%5]))] for a in range(5)]) for c in F}
    if len(ty)==1: sol.setdefault(ty.pop(),[]).append(bits)
print('orientations with all six pentagons isomorphic, by type:',{k:len(v) for k,v in sol.items()})

# one explicit solution: boundary words of the six pentagons, and endpoints of the ten edges
best=sorted(sol[(0,0,0,1,1)])[0]
name={}
for k,(b,(r,r2)) in enumerate(zip(best,reps)):
    pos_r=1-b
    name[r]=('abcdefghij'[k],1 if pos_r else -1); name[r2]=('abcdefghij'[k],-1 if pos_r else 1)
vn={}
def vname(x): return vn.setdefault(fv(x),len(vn)+1)
ends={}
for (i,j) in par:
    n,s=name[find((i,j))]
    if s==1: ends.setdefault(n,set()).add((vname(i),vname(j)))
print({n:sorted(v) for n,v in sorted(ends.items())})
done=set()
for f,g,m in glue:
    c=F[f]; w=[name[find((c[a],c[(a+1)%5]))] for a in range(5)]
    # rotate so that the three equal signs come first
    for s in range(5):
        r=w[s:]+w[:s]
        if [x[1] for x in r] in ([1,1,1,-1,-1],): break
    else:
        w=[(x[0],-x[1]) for x in reversed(w)]
        for s in range(5):
            r=w[s:]+w[:s]
            if [x[1] for x in r]==[1,1,1,-1,-1]: break
    print(' '.join(x[0]+('' if x[1]==1 else "'") for x in r))
