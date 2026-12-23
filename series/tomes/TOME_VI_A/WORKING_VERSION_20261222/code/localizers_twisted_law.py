# The correction on the inspiring assumption for other localizers, part (b): G = unitriangular 3x3 matrices over F_5, x*y = x y [x,y]^3.
# Checks: * is a group law with the same powers; [x,y]_* = [x,y]^2; conjugation by h in G is conjugation by h^3 in G_*;
# x*y*([x,y]_*) = xy, so the construction can be undone; no homomorphism t: G -> G_* has t(g) conjugate to g^e for all g, e = 1 or -1.
import itertools
p=5; E=list(itertools.product(range(p),repeat=3))           # (a,b,c): matrix with entries a, b above the diagonal and c in the corner
mul=lambda x,y:((x[0]+y[0])%p,(x[1]+y[1])%p,(x[2]+y[2]+x[0]*y[1])%p)
one=(0,0,0)
def inv(x): return ((-x[0])%p,(-x[1])%p,(-x[2]+x[0]*x[1])%p)
def power(m,x,n):
    r=one
    for _ in range(n%25): r=m(r,x)
    return r
com=lambda x,y:mul(mul(x,y),mul(inv(x),inv(y)))
star=lambda x,y:mul(mul(x,y),power(mul,com(x,y),3))
assert all(mul(x,inv(x))==one==star(x,inv(x))==star(inv(x),x) for x in E)
comstar=lambda x,y:star(star(x,y),star(inv(x),inv(y)))
S=[(1,0,0),(0,1,0),(1,2,3),(4,1,0),(2,2,1),(0,0,1),(3,4,2)]
assert all(star(star(x,y),z)==star(x,star(y,z)) for x in E for y in S for z in S); assert all(star(star(x,y),z)==star(x,star(y,z)) for x in S for y in S for z in E)
assert all(power(mul,x,n)==power(star,x,n) for x in E for n in range(10))
assert all(comstar(x,y)==power(mul,com(x,y),2) for x in E for y in E)
assert all(star(star(x,y),comstar(x,y))==mul(x,y) for x in E for y in E)
assert all(star(star(power(mul,h,3),x),inv(power(mul,h,3)))==mul(mul(h,x),inv(h)) for h in E for x in E)
cls={g:{mul(mul(h,g),inv(h)) for h in E} for g in E}; a,b=(1,0,0),(0,1,0)
def word(m,A,B,C,x): # x = b^x1 a^x0 z^k in G; image under the homomorphism with a->A, b->B, z->C
    g=mul(power(mul,b,x[1]),power(mul,a,x[0])); k=(x[2]-g[2])%p
    return m(m(power(m,B,x[1]),power(m,A,x[0])),power(m,C,k))
z=com(a,b); found=0; isos=0
for A in E:
    for B in E:
        C=comstar(A,B); t={x:word(star,A,B,C,x) for x in E}
        if any(t[mul(x,y)]!=star(t[x],t[y]) for x in E for y in (a,b)): continue
        if len(set(t.values()))==125: isos+=1
        for e in (1,-1):
            if all(t[g] in cls[power(mul,g,e%p)] for g in E): found+=1
print('isomorphisms G -> G_*:',isos,'; those that send every g to a conjugate of g or of its inverse:',found)
