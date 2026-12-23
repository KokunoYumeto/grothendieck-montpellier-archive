# Check of the covering behind the proposition on partitions of the plane in characteristic p:
# x = t^(p-1) (t-y)^p. Over x != 0 it is etale of degree 2p-1, over x = 0 the fibre has two points for y != 0 and one point for y = 0.
import itertools
def mul(a,b,p):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r
def trim(a):
    while a and a[-1]==0: a.pop()
    return a
def gcd(a,b,p):
    a=trim(a[:]); b=trim(b[:])
    while b:
        inv=pow(b[-1],-1,p)
        while len(a)>=len(b):
            c=a[-1]*inv%p; s=len(a)-len(b)
            for i,x in enumerate(b): a[i+s]=(a[i+s]-c*x)%p
            trim(a)
            if not a: break
        a,b=b,a
    return a
for p in (2,3,5,7,11):
    bad=0
    for y in range(p):
        q=[1]
        for _ in range(p-1): q=mul(q,[0,1],p)
        for _ in range(p): q=mul(q,[(-y)%p,1],p)
        for x in range(1,p):
            f=q[:]; f[0]=(f[0]-x)%p
            d=[(i*c)%p for i,c in enumerate(f)][1:]
            g=gcd(f,d,p)
            if len(g)!=1: bad+=1
        roots={t for t in range(p) if sum(c*pow(t,i,p) for i,c in enumerate(q))%p==0}
        assert len(roots)==(2 if y else 1), (p,y,roots)
    # derivative of t^(p-1)(t-y)^p as a polynomial in t: (p-1) t^(p-2) (t-y)^p
    print(p,'degree',2*p-1,'fibres over x!=0 with a multiple point:',bad)
