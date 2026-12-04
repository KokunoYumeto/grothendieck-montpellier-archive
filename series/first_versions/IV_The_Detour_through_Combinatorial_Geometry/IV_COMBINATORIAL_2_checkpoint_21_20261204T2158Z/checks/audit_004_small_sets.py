"""Independent exact checks of the small-set chapter, written by read_maps."""
from itertools import product, permutations, combinations

def parity(p):
    return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2

def field(q):
    if q==4:
        def add(x,y): return x^y
        def mul(x,y):
            r=0
            while y:
                if y&1:r^=x
                y>>=1;x<<=1
                if x&4:x^=7
            return r
    else:
        add=lambda x,y:(x+y)%q
        mul=lambda x,y:(x*y)%q
    neg=lambda x: next(y for y in range(q) if add(x,y)==0)
    inv=lambda x: next(y for y in range(q) if mul(x,y)==1)
    return add,mul,neg,inv

def projectivities(q):
    add,mul,neg,inv=field(q)
    out={}
    for a,b,c,d in product(range(q),repeat=4):
        if add(mul(a,d),neg(mul(b,c)))==0:continue
        perm=[]
        for x in range(q+1):
            num,den=(a,c) if x==q else (add(mul(a,x),b),add(mul(c,x),d))
            perm.append(q if den==0 else mul(num,inv(den)))
        out.setdefault(tuple(perm),[]).append((a,b,c,d))
    assert len(out)==q*(q*q-1)
    assert all(len(v)==q-1 for v in out.values())
    return out

for q,expected in [(2,6),(3,24),(4,60),(5,120)]:
    p=projectivities(q)
    assert len(p)==expected
    triple_images={(g[0],g[1],g[q]) for g in p}
    assert len(triple_images)==expected
    print(f'PGL2(F{q}): {expected} permutations; sharp ordered-triple action')

aff2=set()
for a,b,c,d in product(range(2),repeat=4):
    if (a*d-b*c)%2!=1:continue
    for e,f in product(range(2),repeat=2):
        aff2.add(tuple(((a*x+b*y+e)%2)+2*((c*x+d*y+f)%2) for x,y in product(range(2),repeat=2)))
assert len(aff2)==24
add,mul,neg,inv=field(4)
aff4={tuple(add(mul(a,x),b) for x in range(4)) for a in range(1,4) for b in range(4)}
assert len(aff4)==12 and all(parity(p)==0 for p in aff4)
p4=projectivities(4)
assert all(parity(g)==0 for g in p4)
frobenius=tuple([mul(x,x) for x in range(4)]+[4])
assert frobenius==(0,1,3,2,4) and parity(frobenius)==1
assert all(sum(1 for a,b,c,d in matrices if add(mul(a,d),neg(mul(b,c)))==1)==1 for matrices in p4.values())
print('AGL2(F2)=S4; AGL1(F4)=A4; PGL2(F4)=A5; Frobenius odd; unique determinant-one representatives')
assert add(mul(2,2),2)==1 and inv(2)==3 and add(1,2)==3
assert inv(add(1,2))==2
print('F4 cross-ratio orbit: eta and eta^2; inverse and1-lambda exchange them;1/(1-lambda) fixes eta')

J=(0,1,2,0)
def mm(A,B):
    a,b,c,d=A;e,f,g,h=B
    return ((a*e+b*g)%3,(a*f+b*h)%3,(c*e+d*g)%3,(c*f+d*h)%3)
assert mm(J,J)==(2,0,0,2)
assert mm(tuple(-x%3 for x in J),tuple(-x%3 for x in J))==(2,0,0,2)
print('Both scalar lifts of projective J square to-I over F3')

matchings=[[(0,1),(2,4),(3,5)],[(0,2),(1,5),(3,4)],[(0,3),(1,2),(4,5)],[(0,4),(1,3),(2,5)],[(0,5),(1,4),(2,3)]]
canon=lambda m:frozenset(frozenset(x) for x in m)
M=list(map(canon,matchings))
assert len(set().union(*M))==15
induced={}
for g in projectivities(5):
    images=[canon([(g[a],g[b]) for a,b in m]) for m in matchings]
    assert all(m in M for m in images)
    induced[g]=tuple(M.index(m) for m in images)
assert len(set(induced.values()))==120
t=(1,2,3,4,0,5);m=(0,2,4,1,3,5);j=(5,1,3,2,4,0)
assert induced[t]==(2,3,4,0,1)
assert induced[m]==(1,3,0,2,4)
assert induced[j]==(1,0,3,2,4)
print('F5 pentad:15pairs;all120projectivities preserve it and induce120distinct actions;all three printed generator cycles verified')

diags=[(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1)]
def line(v): return min(v,tuple(-x for x in v))
diags=list(map(line,diags))
cube_actions=set()
for p in permutations(range(3)):
    for signs in product([-1,1],repeat=3):
        if (-1)**parity(p)*signs[0]*signs[1]*signs[2]!=1:continue
        images=[line(tuple(signs[i]*v[p[i]] for i in range(3))) for v in diags]
        cube_actions.add(tuple(diags.index(x) for x in images))
assert len(cube_actions)==24
print('Cube rotations:24determinant-one signed permutations;faithful S4action on4body diagonals')
print('PASS')
