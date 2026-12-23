# Free group of rank 2 of the variety V_n: class <= 2, [x,y]^n = 1. Elements (a,b,c) = x^a y^b [x,y]^c, a,b integers, c mod n.
# Checks: xy[x,y]^m is a group law with commutator [x,y]^(1+2m); isomorphism with the old law fixing the free generators exists iff gcd(1+2m,n)=1;
# it is given by a word in one variable (x^e) iff m = 0 (e = 1) or m = -1 (e = -1) mod n.
from math import gcd
from itertools import product
def mul(p,q,n): a,b,c=p; d,e,f=q; return (a+d,b+e,(c+f-b*d)%n)     # y^b x^d = x^d y^b [y,x]^{bd} = x^d y^b [x,y]^{-bd}
def comm(p,q,n): return (0,0,(p[0]*q[1]-p[1]*q[0])%n)
def star(p,q,m,n): r=mul(p,q,n); return (r[0],r[1],(r[2]+m*comm(p,q,n)[2])%n)
def inv(p,n): a,b,c=p; return (-a,-b,(-c-a*b)%n)
R=[(a,b,c) for a in (-2,-1,0,1,3) for b in (-1,0,2) for c in (0,1)]
for n in (2,3,4,5,6,7,8,9,12):
    ok=[]; inner=[]
    for m in range(n):
        for p,q,r in product(R[:12],R[5:17],R[10:22]):
            assert star(star(p,q,m,n),r,m,n)==star(p,star(q,r,m,n),m,n)
        for p,q in product(R,R):
            u=star(star(p,q,m,n),star(inv(p,n),inv(q,n),m,n),m,n)
            assert u==(0,0,((1+2*m)*comm(p,q,n)[2])%n), (n,m,p,q,u)
        if gcd(1+2*m,n)==1: ok.append(m)
        for e in (1,-1):
            def pw(p): return p if e==1 else inv(p,n)
            if all(pw(mul(p,q,n))==star(pw(p),pw(q),m,n) for p,q in product(R,R)): inner.append((m,e))
    print(n,'admissible m:',ok,'number',len(ok),'| inner:',inner,'| quotient of order',len(ok)//len({m for m,e in inner}))
