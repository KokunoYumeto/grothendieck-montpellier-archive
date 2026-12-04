"""Independent exact implementation of Appendix A, arXiv:2611.30144v1.

This verifies the stated finite scalar comparison, not all geometry or Lean files.
Written after reading the full paper; no source program was copied or executed.
"""
from fractions import Fraction as F
from collections import Counter

def entropy_upper(q,m,x,X):
    a=F(1,q+1);z=1-q*x
    curve=a/2*(1+(a+z)/3+(a*a+a*z+z*z)/(6*(1-a)))
    middle=F(1) if m==q else (1-q*x)/(1-m*x)
    return curve*middle*(q+1-1/X)/2

def verify(q,m,l):
    todo=[(F(1,q+1),F(1,q),F(1,q+1),F(1,q),0)]
    count=Counter();maxdepth=0
    while todo:
        x,X,y,Y,depth=todo.pop()
        S=entropy_upper(q,m,x,X)+entropy_upper(q,l,y,Y)+F(1,4000)
        K=F(2,9)+F(1,4)*(2-m*x-l*y)
        def first(v):return 3*v*v>5*(S*K*(15+v))**2
        v0=max(F(0),1-(1-m*x)*(1-l*y)/(m*l*x*y))
        if first(v0):
            count['projection']+=1;maxdepth=max(maxdepth,depth);continue
        T=F(1)
        if first(F(1)):
            lo=F(0);hi=F(1)
            for _ in range(10):
                mid=(lo+hi)/2;u=2*mid/(1+mid*mid)
                if first(u*u):hi=mid
                else:lo=mid
            T=hi
        U=2*T/(1+T*T);rho=(1-T*T)/(1+T*T)
        g=min(x,y);L=(x+y)/2+g*rho-X*Y*U*U
        j,i=divmod(2*q-m-l,2)
        R=F(1,q)*(1+F(1,q))**j*(1+F(1,2*q))**i
        eta=L*g/(2*R)
        assert L>0 and 0<=eta<=F(1,2)
        if L*L>2*R*T*(1+X*Y*U*U/4)*(1-eta*U)**2:
            count['replacement']+=1;maxdepth=max(maxdepth,depth);continue
        assert depth<24,(q,m,l,x,X,y,Y,depth)
        if X-x>=Y-y:
            mid=(x+X)/2;todo.extend([(x,mid,y,Y,depth+1),(mid,X,y,Y,depth+1)])
        else:
            mid=(y+Y)/2;todo.extend([(x,X,y,mid,depth+1),(x,X,mid,Y,depth+1)])
    return count,maxdepth

if __name__=='__main__':
    expected={2:(2606,531,18),3:(49,93,8),4:(28,100,6)}
    for q in (2,3,4):
        total=Counter();maximum=0
        for m in range(1,q+1):
            for l in range(m,q+1):
                c,d=verify(q,m,l);total.update(c);maximum=max(maximum,d)
                print('pair',q,m,l,dict(c),'depth',d,flush=True)
        obtained=(total['projection'],total['replacement'],maximum)
        assert obtained==expected[q],(q,obtained,expected[q])
        print('TABLE',q,obtained,'PASS',flush=True)
    print('PASS: all nineteen multiplicity pairs; exact rational rectangle coverage and strict inequalities.')
