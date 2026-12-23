# Classes of degree 2 modulo 2 that are not dual to submanifolds: the Pontryagin square of u x v on RP^3 x S^1 with explicit integral cochains.
# RP^3: ordered simplicial model of the bar construction of Z/2 (normalized), cochains on words of ones.
# Here: use the simplicial set B(Z/2) x B(Z) model via group cochains on Z/2 x Z, evaluated on the
# shuffle product of the fundamental cycle of RP^3 (bar cycle) with the 1-cycle [t] of S^1.
from itertools import permutations
# group G = Z/2 x Z, elements (e,n)
def mul(a,b): return ((a[0]+b[0])%2, a[1]+b[1])
# integral 1-cochains lifting u (Z/2 -> {0,1}) and v = n
a=lambda g: g[0]
b=lambda g: g[1]
def cup11(f,g): return lambda x,y: f(x)*g(y)
A=cup11(a,b)              # integral 2-cochain lifting uv
def d2(F):                # coboundary of a 2-cochain, trivial action
    return lambda x,y,z: F(y,z)-F(mul(x,y),z)+F(x,mul(y,z))-F(x,y)
dA=d2(A)
def cup22(F,H): return lambda x,y,z,w: F(x,y)*H(z,w)
# cup_1 of a 2-cochain F and a 3-cochain H gives a 4-cochain:
# (F u_1 H)(v0..v4) = sum over i of (+-) F(v0..vi, vj..) H(...)  (Steenrod's formula)
# homogeneous simplices: v0=1, v1=x, v2=xy, ...
def homog(F,n):
    # returns function on n+1 vertices from inhomogeneous cochain
    def inv(g): return ((-g[0])%2, -g[1])
    def f(*v):
        gs=[mul(inv(v[i]),v[i+1]) for i in range(n)]
        return F(*gs)
    return f
def cup1(F,p,H,q):
    f=homog(F,p); h=homog(H,q)
    n=p+q-1
    def res(*g):
        v=[(0,0)]
        for x in g: v.append(mul(v[-1],x))
        s=0
        # F on v0..vi, v_{i+q}..v_n ; H on v_i..v_{i+q};   0<=i<=p-1
        for i in range(p):
            left=v[:i+1]+v[i+q:]
            mid=v[i:i+q+1]
            sign=(-1)**((p-i)*(q+1))
            s+=sign*f(*left)*h(*mid)
        return s
    return res
P=lambda *g: cup22(A,A)(*g)+cup1(A,2,dA,3)(*g)
# cycle: [1|1|1] of Z/2 (fundamental class of RP^3 in the bar complex), shuffled with [t]
e=(1,0); t=(0,1)
cyc=[]
for pos in range(4):
    w=[e,e,e]; w.insert(pos,t)
    cyc.append(((-1)**(3-pos),w))
val=sum(s*P(*w) for s,w in cyc)
print('Pontryagin square on RP^3 x S^1, both sign conventions for cup_1:',val%4)
P2=lambda *g: cup22(A,A)(*g)-cup1(A,2,dA,3)(*g)
print(sum(s*P2(*w) for s,w in cyc)%4)
# test that P is a cocycle mod 4 on random 5-chains
import random
def d4(F):
    def r(*g):
        s=F(*g[1:])
        for i in range(4):
            s+=(-1)**(i+1)*F(*(g[:i]+(mul(g[i],g[i+1]),)+g[i+2:]))
        s+=(-1)**5*F(*g[:4]); return s
    return r
for Q,name in ((P,'plus'),(P2,'minus')):
    ok=all(d4(Q)(*[(random.randint(0,1),random.randint(-2,2)) for _ in range(5)])%4==0 for _ in range(4000))
    print(name,'cocycle mod 4:',ok)
