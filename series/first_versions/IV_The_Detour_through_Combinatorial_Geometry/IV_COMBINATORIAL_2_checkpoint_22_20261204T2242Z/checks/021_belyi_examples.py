"""Exact certificates for the worked examples in unit 021.

Symbolic fibre multiplicities are computed independently of the printed
passports. Full flag orbits and orientability use explicit permutations of
the signed coordinate axes, rather than a table of polyhedron names.
"""
from pathlib import Path
from itertools import permutations
from math import gcd
import json
import sympy as s

z = s.symbols('z')
records = {}

def passport(name, P, Q=1, extension=True, normalized=True, expected=None):
    P, Q = s.Poly(P, z, extension=extension), s.Poly(Q, z, extension=extension)
    assert P.gcd(Q).degree() == 0
    assert P.degree() > Q.degree()
    d = P.degree()
    def multiplicities(F):
        return sorted([m for f,m in F.sqf_list()[1] for _ in range(f.degree())], reverse=True)
    black = multiplicities(P)
    white = multiplicities(P-Q)
    poles = sorted(multiplicities(Q)+[P.degree()-Q.degree()], reverse=True)
    W = P.diff()*Q-P*Q.diff()
    assert W.degree() >= 0
    assert (P*Q*(P-Q)).rem(W.sqf_part()).is_zero
    assert len(black)+len(white)+len(poles) == d+2
    assert sum(black)==sum(white)==sum(poles)==d
    if normalized:
        assert P.eval(0)==0 and Q.eval(0)!=0
        assert s.simplify(P.eval(1)-Q.eval(1))==0
    result = {'degree':d, 'black':black, 'white':white, 'poles':poles,
              'genus':0, 'clean':all(e==2 for e in white),
              'weak_white':all(e<=2 for e in white)}
    if expected is not None:
        assert (black,white,poles)==expected, (name,result,expected)
    records[name]=result
    return result

Pfun,Qfun = s.Function('P')(z),s.Function('Q')(z)
rhs=(s.diff(Pfun,z,2)*Qfun**2-Pfun*s.diff(Qfun,z,2)*Qfun
     -2*s.diff(Pfun,z)*Qfun*s.diff(Qfun,z)+2*Pfun*s.diff(Qfun,z)**2)/Qfun**3
assert s.simplify(s.diff(Pfun/Qfun,z,2)-rhs)==0
records['general_second_derivative'] = True

a,b=s.symbols('a b', nonzero=True)
quadratic=a*z*z+b*z
critical=-b/(2*a)
assert s.simplify(quadratic.subs(z,critical)+b*b/(4*a))==0
q=s.Rational(1,2)*(z*z+z)
assert q.subs(z,0)==0 and q.subs(z,1)==1
assert s.diff(q,z).subs(z,-s.Rational(1,2))==0
assert q.subs(z,-s.Rational(1,2))==-s.Rational(1,8)
records['quadratic_counterexample']={'critical_point':'-1/2','critical_value':'-1/8'}

f=3*z*z-2*z**3
passport('weak_cubic',f,expected=([2,1],[2,1],[3]))
passport('clean_quadratic',2*z-z*z,expected=([1,1],[2],[2]))
passport('cleaned_cubic',4*f*(1-f),normalized=False,
         expected=([2,2,1,1],[2,2,2],[6]))
A=s.diff(2*z-z*z,z)/((2*z-z*z)*(2*z-z*z-1))
assert s.cancel(A-(2/(z-1)-1/z-1/(z-2)))==0
assert s.cancel(1/(2*z-z*z)-(1-(z-1)**2/(z*(z-2))))==0
records['logarithmic_derivative_quadratic']=True

w=(-1+s.sqrt(-2))/3
quartic=4*z**3-3*z**4
fw=s.expand(quartic.subs(z,w*z))
assert s.simplify(fw-(4*(w+2)*z**3+(1-4*w)*z**4)/9)==0
assert s.simplify(w**3-(w+2)/9)==0
assert s.simplify(w**4-(4*w-1)/27)==0
passport('marked_quartic',fw,extension=s.sqrt(-2),
         expected=([3,1],[2,1,1],[4]))
wc=s.conjugate(w)
assert s.expand(fw-quartic.subs(z,wc*z))!=0
records['quartic_markings_distinct']=True

T=16*z**5-20*z**3+5*z
P5=(T+1)/2
cp,cm=(1+s.sqrt(5))/4,(1-s.sqrt(5))/4
Fp=s.expand(P5.subs(z,z*z+cp))
Fm=s.expand(P5.subs(z,z*z+cm))
assert s.simplify(Fp.subs(s.sqrt(5),-s.sqrt(5))-Fm)==0
for name,p in [('Chebyshev_plus',Fp),('Chebyshev_minus',Fm)]:
    passport(name,p,extension=s.sqrt(5),normalized=False,
             expected=([4,2,2,1,1],[2,2,2,2,1,1],[10]))
arms=[sorted([k,k,5-k,5-k]) for k in [1,3]]
assert arms==[[1,1,4,4],[2,2,3,3]] and arms[0]!=arms[1]
records['Chebyshev_arm_lengths']=arms

passport('C3_first',z**3,expected=([3],[1,1,1],[3]))
passport('C3_second',1-(1-z)**3,expected=([1,1,1],[3],[3]))
passport('C3_third',z**3,3*z*z-3*z+1,expected=([3],[3],[1,1,1]))
pair_classes={min(((a,b),((2*a)%3,(2*b)%3)))
              for a in range(3) for b in range(3) if (a,b)!=(0,0)}
assert pair_classes=={(0,1),(1,0),(1,1),(1,2)}
c3=[]
for a,b in sorted(pair_classes):
    counts=[3 if x%3==0 else 1 for x in [a,b,-a-b]]
    genus=(2-sum(counts)+3)//2
    c3.append({'pair':[a,b],'cycle_counts':counts,'genus':genus})
assert sorted(x['genus'] for x in c3)==[0,0,0,1]
assert (1,(1+0)%3)==(1,1)
records['regular_C3']=c3

x=z
g=9*x*x-2*x+1
V=(1-5*x)**2*(1+x)**20*g**5
assert s.expand(s.diff(V,x)-1440*x**3*(x+1)**19*(5*x-1)*g**4)==0
assert s.diff(V,x,4).subs(x,0)/s.factorial(4)==-360
passport('Vidunas32',V,normalized=False,
         expected=([20,5,5,2],[4]+[1]*28,[32]))
norm=z*z*(6-z)**20*(9*z*z-8*z+24)**5/s.Integer(5)**30
assert s.cancel(V.subs(z,(1-z)/5)-norm)==0
assert norm.subs(z,0)==0 and norm.subs(z,1)==1
records['Vidunas_normalization']=True

axes=(1,2,3,-1,-2,-3)
def perm(fn):return tuple(axes.index(fn(a)) for a in axes)
one=tuple(range(6))
def mul(p,q):return tuple(p[q[i]] for i in range(6))
def subgroup(gens):
    result={one};stack=[one]
    while stack:
        p=stack.pop()
        for g in gens:
            q=mul(p,g)
            if q not in result:result.add(q);stack.append(q)
    return result
def transposition(a,i,j):
    if abs(a)==i:return (1 if a>0 else -1)*j
    if abs(a)==j:return (1 if a>0 else -1)*i
    return a
r0=perm(lambda a:-a if abs(a)==1 else a)
r1=perm(lambda a:transposition(a,1,2))
r2=perm(lambda a:transposition(a,2,3))
G=subgroup([r0,r1,r2]);assert len(G)==48
v4=[r0,r2,mul(r0,r2)]
def orientable(gens):
    colors={one:0};stack=[one]
    while stack:
        x=stack.pop()
        for g in gens:
            y=mul(x,g)
            if y in colors:
                if colors[y]==colors[x]:return False
            else:colors[y]=1-colors[x];stack.append(y)
    assert len(colors)==48
    return True
cube=[]
for a,b,c in permutations(v4):
    gens=[a,r1,b]
    assert subgroup(gens)==G
    vertices=48//len(subgroup([r1,b]))
    edges=48//len(subgroup([a,b]))
    faces=48//len(subgroup([a,r1]))
    ori=orientable(gens)
    cube.append({'outer_generators':[v4.index(a),v4.index(b)],
                 'vertices':vertices,'edges':edges,'faces':faces,
                 'chi':vertices-edges+faces,'orientable':ori})
petrie=next(x for x in cube if x['outer_generators']==[2,1])
assert petrie=={'outer_generators':[2,1],'vertices':8,'edges':12,'faces':4,
                'chi':0,'orientable':True}
assert sum(x['orientable'] for x in cube)==4
records['six_cube_operations']=cube

hole_checks=0
for q in range(2,21):
    for j in range(1,q+1):
        left=set(range(q));cycles=[]
        while left:
            start=min(left);cycle=[];t=start
            while t not in cycle:cycle.append(t);left.remove(t);t=(t+j)%q
            cycles.append(cycle)
        assert len(cycles)==gcd(q,j)
        assert {len(c) for c in cycles}=={q//gcd(q,j)}
        hole_checks+=1
records['hole_local_cycle_checks']=hole_checks

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'status':'PASS','checks':records},indent=2)+'\n')
print(json.dumps({'status':'PASS','example_records':len(records),
                  'cube_operations':len(cube),'hole_cycle_checks':hole_checks,
                  'report':str(out)},indent=2))
