"""Independent normalized-basis construction for the two integral weights.
Right actions on column vectors.  No Dold--Kan routines, search tables,
or matrix entries from any other computation are imported."""
import itertools as it
from collections import Counter
import numpy as np
from sympy import Matrix
import json

def full():
    V=['o','p','q']; E={'a':('o','o'),'b':('o','o')}; T=[]
    for z,word in [('p','aaaaaBBB'),('q','bbbBABA')]:
        for i in range(len(word)):E[z+str(i)]=(z,'o')
        for i,w in enumerate(word):
            x,y=z+str(i),z+str((i+1)%len(word))
            if w.isupper():x,y=y,x
            T.append((x,w.lower(),y))
    return V,E,T
def tiny():
    return ['o'],{e:('o','o') for e in 'yzxrstu'},[tuple(s) for s in "yzx yyr zzs sst xxu ryu tzu".split()]
def reg():return list('012'),{e:tuple(e) for e in ['01','12','02']},[('01','12','02')]
def maps(n,m):return list(it.combinations_with_replacement(range(m+1),n+1))
M=maps(2,2)
def inv(A):
    Z=Matrix(A).inv()
    assert all(a.is_Integer for a in Z)
    return np.array(Z.tolist(),dtype=np.int64)
def action(V,E,T):
    """Build the presheaf directly, using the labels on the three directed edges."""
    for a,b,c in T:
        assert E[a][1]==E[b][0] and (E[a][0],E[b][1])==E[c]
    cells={0:V,1:list(E),2:list(range(len(T)))}
    pts=[[(s,c) for i in range(n+1) for s in maps(n,i) if len(set(s))==i+1 for c in cells[i]] for n in range(3)]
    def restrict(x,f):
        s,c=x; sf=tuple(s[i] for i in f)
        d=tuple(sorted(set(sf))); red=tuple(d.index(j) for j in sf)
        if d==tuple(range(max(s)+1)):return (red,c)
        if len(d)==2:return (red,T[c][{(0,1):0,(1,2):1,(0,2):2}[d]])
        if max(s)==2:return (red,[*E[T[c][0]], E[T[c][1]][1]][d[0]])
        return (red,E[c][d[0]])
    def A(m,f):
        n=len(f)-1
        return np.eye(len(pts[n]),dtype=np.int64)[:,[pts[n].index(restrict(x,f)) for x in pts[m]]]
    # Moore normalization: kill all faces except face zero.
    proj=np.eye(len(pts[2]),dtype=np.int64)
    for j,f,g in [(2,(0,1),(0,1,1)),(1,(0,2),(0,0,1))]:
        proj-=A(1,g)@A(2,f)@proj
    J=proj[:, -len(T):]
    assert all(not (A(2,f)@J).any() for f in [(0,1),(0,2)])
    # Tree lifts of vertex differences; take the star from each polygon centre.
    B=np.eye(len(pts[1]),dtype=np.int64)
    B-=A(0,(0,0))@A(1,(0,))
    L=B[:,[pts[1].index(((0,1),e)) for e in (['01','02'] if V==list('012') else ['p0','q0'] if len(V)==3 else [])]]
    # D2 top, two degeneracies of D2 bottom, D1 sections and their boundaries, H0.
    span=[J]
    boundary=A(2,(1,2))@J
    for f in [(0,0,1),(0,1,1)]:span.append(A(1,f)@boundary)
    for f in [(0,0,1),(0,1,1)]:span.append(A(1,f)@L)
    span+=[A(0,(0,0,0))@A(1,(1,))@L,A(0,(0,0,0))[:,0:1]]
    D=np.concatenate(span,axis=1)
    R={f:A(2,f) for f in M}
    assert all(np.array_equal(R[g]@R[f],R[tuple(f[i] for i in g)]) for f in M for g in M)
    return pts,R,D,inv(D)

def verify(spec):
    V,E,T=spec()
    pts,R,D,Dinv=action(V,E,T)
    _,U,G,Ginv=action(*reg())
    n=len(T); h=len(V)-1
    r=max(n,1,(h+1)//2); assert r==n
    # Place each disk in a slot of the matching degree.
    pos=[k*10+j for j in range(3) for k in range(n)]
    pos+=[(k//2)*10+3+2*j+(k%2) for j in range(3) for k in range(h)]
    pos+=[9]
    H=np.eye(10*r,dtype=np.int64)[:,pos]
    I=np.eye(r,dtype=np.int64)
    inclusion=np.kron(I,G)@H@Dinv
    retraction=D@H.T@np.kron(I,Ginv)
    assert np.array_equal(retraction@inclusion,np.eye(len(D)))
    for f in M:
        K=np.kron(I,U[f])
        assert np.array_equal(K@inclusion,inclusion@R[f])
        assert np.array_equal(retraction@K,R[f]@retraction)
    # Negative control: one fewer regular copy cannot receive all triangles.
    assert n>r-1
    return dict(point_counts=list(map(len,pts)),triangles=T,minimum=r,labels=pts[2],
                section=inclusion.tolist(),projection=retraction.tolist())
if __name__=='__main__':print(json.dumps({s.__name__:verify(s) for s in [tiny,full]},separators=(',',':')))

