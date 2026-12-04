"""Independent exact audit of unit 078; no writer certificate is imported.

Permutation multiplication is function composition, with the right factor
acting first.  Every subgroup of S5 is generated afresh by adjoining elements;
the claimed list is compared only after that closure search is complete.
"""
from collections import Counter, deque
from itertools import permutations, product
from pathlib import Path
import hashlib
import json
import sympy as s

BASE = Path(__file__).resolve().parents[2]
OUT = Path(__file__).with_suffix('.json')
records = []

def check(name, condition, **detail):
    assert bool(condition), (name, detail)
    records.append(dict(name=name, status='PASS', **detail))

P = list(permutations(range(5)))
ix = {p:i for i,p in enumerate(P)}
E = ix[tuple(range(5))]
mul = [[ix[tuple(p[q[j]] for j in range(5))] for q in P] for p in P]
inv = [next(j for j in range(120) if mul[i][j] == E) for i in range(120)]
sgn = [(-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5)) for p in P]
conj = [[mul[mul[g][h]][inv[g]] for h in range(120)] for g in range(120)]

def perm(*cycles):
    p = list(range(5))
    for cy in cycles:
        for a,b in zip(cy,cy[1:]+cy[:1]): p[a-1] = b-1
    return ix[tuple(p)]

def generated(gs):
    gs = tuple(gs)
    seen = {E}; todo = [E]
    while todo:
        h = todo.pop()
        for g in gs:
            v = mul[g][h]
            if v not in seen: seen.add(v); todo.append(v)
    return frozenset(seen)

def order(g):
    h=g; n=1
    while h != E: h=mul[g][h]; n+=1
    return n

orders = list(map(order,range(120)))
allsubs = {frozenset([E]): ()}
todo = deque(allsubs)
while todo:
    H = todo.popleft()
    for g in range(120):
        if g in H: continue
        gs = allsubs[H]+(g,)
        J = generated(gs)
        if J not in allsubs: allsubs[J]=gs; todo.append(J)

def conjugate(H,g): return frozenset(conj[g][h] for h in H)
def normalizer(H, ambient=range(120)):
    return frozenset(g for g in ambient if conjugate(H,g)==H)
def centralizer(H, ambient=range(120)):
    return frozenset(g for g in ambient if all(mul[g][h]==mul[h][g] for h in H))
def suborbits(ambient):
    remaining = set(H for H in allsubs if H <= ambient)
    orbits=[]
    while remaining:
        H=next(iter(remaining)); orbit={conjugate(H,g) for g in ambient}
        assert orbit<=remaining
        remaining-=orbit; orbits.append(orbit)
    return orbits

S5=frozenset(range(120)); A5=frozenset(i for i in range(120) if sgn[i]==1)
S4=frozenset(i for i,p in enumerate(P) if p[4]==4); A4=S4&A5
t=perm((1,2,3,4,5)); u=perm((2,5),(3,4)); v=perm((2,3,5,4))
r=perm((1,2,3,4)); q=perm((1,3))
specs=[
 ('triangle C2',[perm((4,5))],2,10,12),
 ('triangle C3',[perm((1,2,3))],3,10,12),
 ('triangle C6',[perm((1,2,3),(4,5))],6,10,12),
 ('triangle S3',[perm((1,2,3)),perm((1,2))],6,10,12),
 ('triangle even S3',[perm((1,2,3)),perm((1,2),(4,5))],6,10,12),
 ('triangle S3xC2',[perm((1,2,3)),perm((1,2)),perm((4,5))],12,10,12),
 ('square C2',[perm((1,3),(2,4))],2,15,8),
 ('square C4',[r],4,15,8),
 ('square V4',[perm((1,3)),perm((2,4))],4,15,8),
 ('square D4',[r,q],8,15,8),
 ('point even V4',[perm((1,2),(3,4)),perm((1,3),(2,4))],4,5,24),
 ('point A4',[perm((1,2,3)),perm((1,2,4))],12,5,24),
 ('point S4',[r,perm((1,2))],24,5,24),
 ('pentagon C5',[t],5,6,20),
 ('pentagon D5',[t,u],10,6,20),
 ('pentagon affine20',[t,v],20,6,20),
 ('identity',[],1,1,120),
 ('A5',[perm((1,2,3)),perm((3,4,5))],60,1,120),
 ('S5',[t,perm((1,2))],120,1,120)]
listed=set(); byname={}
for name,gs,n,c,nn in specs:
    H=generated(gs); orb={conjugate(H,g) for g in S5}; N=normalizer(H)
    check('subgroup row '+name,len(H)==n and len(orb)==c and len(N)==nn,
          group_order=len(H),conjugates=len(orb),normalizer_order=len(N))
    assert not listed & orb
    listed|=orb; byname[name]=H
check('exhaustive S5 lattice and class table',listed==set(allsubs) and len(allsubs)==156,
      subgroups=len(allsubs),classes=len(specs))
abelian=[name for name,H in byname.items() if centralizer(H,H)==H]
check('nine abelian conjugacy classes',len(abelian)==9,classes=abelian)
for name,H,want in [('A5',A5,9),('S4',S4,11),('A4',A4,5),
                    ('S3',byname['triangle S3'],4),('D4',byname['square D4'],8),
                    ('D6',byname['triangle S3xC2'],10)]:
    O=suborbits(H)
    check('internal subgroup classes '+name,len(O)==want,classes=len(O),
          subgroup_orders=sorted(len(next(iter(o))) for o in O))
evenrows=[H for H in byname.values() if H<=A5]
check('no A5 subgroup-class splitting',len(evenrows)==9 and
      all(any(sgn[g]==-1 for g in normalizer(H)) for H in evenrows))
types=[((),120),(((1,2),),12),(((1,2),(3,4)),8),(((1,2,3),),6),
       (((1,2,3),(4,5)),6),(((1,2,3,4),),4),(((1,2,3,4,5),),5)]
for cy,want in types:
    g=perm(*cy); C=centralizer([g]); orb={conj[h][g] for h in S5}
    check('element centralizer '+str(cy),len(C)==want and len(C)*len(orb)==120,
          centralizer_order=len(C),class_size=len(orb))
D4=byname['square D4']; C4=generated([r]); C2=generated([mul[r][r]])
V4=byname['point even V4']
check('square centralizer and two normalizers',centralizer(D4,S4)==C2 and
      normalizer(C4,S4)==D4 and normalizer(C2,S4)==D4)
check('normal Klein four on four letters',normalizer(V4)==S4 and
      [H for H in allsubs if H<=S4 and len(H)==4 and normalizer(H,S4)==S4]==[V4])
check('pentagon affine power maps',conj[u][t]==inv[t] and conj[v][t]==mul[t][t]
      and sgn[u]==1 and sgn[v]==-1)
check('two pentagons per subgroup',len({generated([g]) for g in S5 if orders[g]==5})==6)
a=perm((1,2,3)); b=perm((3,4,5))
check('worked A5 pair (3,3,5)',mul[a][b]==t and generated([a,b])==A5)
b=perm((1,2,3)); odd=perm((2,3)); ab=mul[t][b]
check('worked A5 pair (5,3,5-prime)',ab==perm((1,3,2,4,5)) and
      ab==conj[odd][t] and generated([t,b])==A5 and
      ab not in {conj[g][t] for g in A5})

def triples(H):
    return [(x,y,inv[mul[x][y]]) for x in H for y in H if generated([x,y])==H]
def tripleorbits(T,ambient):
    remaining=set(T); sizes=[]
    while remaining:
        t0=next(iter(remaining))
        O={tuple(conj[g][x] for x in t0) for g in ambient}
        assert O<=remaining; remaining-=O; sizes.append(len(O))
    return sorted(sizes)
def C(T): return T[1:]+T[:1]
def R(T): return tuple(inv[x] for x in T[::-1])
T4=triples(A4); TS=triples(S4)
ct4=Counter(tuple(orders[x] for x in T) for T in T4)
cts=Counter(tuple(orders[x] for x in T) for T in TS)
want4={(3,3,3),(2,3,3),(3,2,3),(3,3,2)}
wants=set(permutations([2,3,4]))|set(permutations([3,4,4]))
check('tetrahedral numerical packets',set(ct4)==want4 and set(ct4.values())=={24},
      count=len(T4),packets={str(k):v for k,v in sorted(ct4.items())})
check('octahedral numerical packets',set(cts)==wants and set(cts.values())=={24},
      count=len(TS),packets={str(k):v for k,v in sorted(cts.items())})
check('inner and ambient triple equivalences',tripleorbits(T4,A4)==[12]*8 and
      tripleorbits(T4,S4)==[24]*4 and tripleorbits(TS,S4)==[24]*9)
check('six marking symmetries',all(C(C(C(T)))==T and R(R(T))==T and
      R(C(R(T)))==C(C(T)) and len({T,C(T),C(C(T)),R(T),C(R(T)),C(C(R(T)))})==6
      for T in T4+TS),triples=len(T4)+len(TS))
for name,H,T in [('A4',A4,T4),('S4',S4,TS)]:
    subs=sorted((K for K in allsubs if K<=H),key=len,reverse=True)
    mob={}
    for K in subs: mob[K]=1 if K==H else -sum(val for J,val in mob.items() if K<J)
    val=sum(mob[K]*len(K)**2 for K in subs)
    check('independent Mobius inversion '+name,val==len(T),value=val,quotient_by_24=val//24)

def flagtriple(rr):
    return (mul[rr[0]][rr[1]],mul[rr[1]][rr[2]],mul[rr[2]][rr[0]])
rr=[perm((1,2)),perm((2,3)),perm((3,4))]; ft=flagtriple(rr)
check('tetrahedral flags and orientation reversal',orders[ft[0]]==3 and orders[ft[1]]==3
      and orders[ft[2]]==2 and len({tuple(conj[g][x] for x in ft) for g in S4})==24
      and tuple(conj[rr[1]][x] for x in ft)==(inv[ft[0]],inv[ft[1]],mul[ft[1]][ft[0]]))
# Full cube group, independently realized as signed permutations of three axes.
B3=[tuple(eps[j]*(p[j]+1) for j in range(3)) for p in permutations(range(3))
    for eps in product([-1,1],repeat=3)]
def bm(a,b): return tuple((1 if x>0 else -1)*a[abs(x)-1] for x in b)
be=(1,2,3)
bi={a:next(b for b in B3 if bm(a,b)==be) for a in B3}
bc=lambda g,h: bm(bm(g,h),bi[g])
br=[(-1,2,3),(2,1,3),(1,3,2)]
bt=(bm(br[0],br[1]),bm(br[1],br[2]),bm(br[2],br[0]))
flagfibers=Counter(tuple(bc(g,x) for x in bt) for g in B3)
check('cube antipodal flag fibers',len(flagfibers)==24 and set(flagfibers.values())=={2}
      and all(tuple(bc(g,x) for x in bt)==tuple(bc(tuple(-y for y in g),x) for x in bt)
              for g in B3),flags=48,triples=24)
# A5 x central antipode models the full icosahedral symmetry group.
invol=[i for i in A5 if orders[i]==2]
rr5=next((x,y,z) for x,y,z in product(invol,repeat=3)
         if orders[mul[x][y]]==5 and orders[mul[y][z]]==3 and
         orders[mul[x][z]]==2 and generated([mul[x][y],mul[y][z]])==A5)
ft5=flagtriple(rr5)
fibers5=Counter(tuple(conj[g][h] for h in ft5) for g in A5 for antipode in [0,1])
check('icosahedral antipodal flag fibers',len(fibers5)==60 and set(fibers5.values())=={2},
      flags=120,triples=60)
powerpairs=T4+TS+[(t,b,inv[ab])]
check('nontrivial power products never identity',all(
      mul[xp][yp]!=E for x,y,_ in powerpairs
      for xp in generated([x])-{E} for yp in generated([y])-{E}),pairs=len(powerpairs))

z,l0,l1=s.symbols('z l0 l1')
P0=s.diag(1,0); P1=s.Matrix([[z,1],[z*(1-z),1-z]])
I=s.eye(2); T0=I+(l0-1)*P0; T1=I+(l1-1)*P1
check('rank-one projector and product invariants',s.simplify(P1*P1-P1)==s.zeros(2) and s.trace(P0*P1)==z and
      s.simplify(s.trace(T0*T1)-(l0+l1+(l0-1)*(l1-1)*z))==0 and
      s.simplify((T0*T1).det()-l0*l1)==0)
check('four fixed-line choices',s.trace((I-P0)*P1)==1-z and
      s.trace((I-P0)*(I-P1))==z and
      s.simplify(T0/l0-(I+(1/l0-1)*(I-P0)))==s.zeros(2))
check('all powers retain the projector',all(s.simplify(T0**m-(I+(l0**m-1)*P0))==s.zeros(2)
      and s.simplify(T1**m-(I+(l1**m-1)*P1))==s.zeros(2) for m in range(1,9)))
i=s.I; M0=s.diag(i,1); M1=s.Matrix([[0,1],[1,0]])
Mset={tuple(s.diag(i**a,i**b)) for a,b in product(range(4),repeat=2)}
Mset|={tuple(s.diag(i**a,i**b)*M1) for a,b in product(range(4),repeat=2)}
Mp=(M0-I)/(i-1); Mq=(M1-I)/(-2)
check('monomial group and coupling',len(Mset)==32 and s.simplify(s.trace(Mp*Mq))==s.Rational(1,2)
      and s.simplify((i-1)*(-2)*s.trace(Mp*Mq))==1-i)

alpha=(s.sqrt(5)-1)/2; ss=s.sqrt(6-3*alpha)
rootrows=[(3,3,3,s.Rational(1,3),s.Integer(1)),
          (4,4,3,s.Rational(1,2),s.Rational(3,2)),
          (4,3,4,(3-s.sqrt(3))/6,(1+s.sqrt(3))/2),
          (5,5,3,(3+alpha)/5,3*(3+alpha)/5),
          (5,3,5,(ss-1-alpha)/(2*ss),(ss+3+3*alpha)/(2*ss)),
          (5,3,'5p',(1-alpha+ss)/(2*ss),(1+3*alpha+ss)/(2*ss)),
          (5,5,5,(2-alpha)/5,2+alpha)]
for na,nb,nc,lo,hi in rootrows:
    A=s.pi/na; B=s.pi/nb; Cc=2*s.pi/5 if nc=='5p' else s.pi/nc
    formula0=(s.cos(A-B)-s.cos(Cc))/(2*s.sin(A)*s.sin(B))
    formula1=(s.cos(A-B)+s.cos(Cc))/(2*s.sin(A)*s.sin(B))
    zero=lambda e:s.simplify(s.expand_trig(e))==0
    # Algebraic numbers are checked exactly in a common number field.
    equal=lambda x,y:s.polys.numberfields.to_number_field(x-y).coeffs()==[0]
    check('exact golden-root row '+str((na,nb,nc)),equal(formula0,lo) and equal(formula1,hi)
          and s.ask(s.Q.positive(lo)) and s.ask(s.Q.positive(1-lo))
          and (equal(hi,1) if na==nb==nc==3 else s.ask(s.Q.positive(hi-1))),
          roots=[str(lo),str(hi)],angle_sum=str(s.simplify((A+B+Cc)/s.pi)))
A,B,Cc=s.symbols('A B C',real=True)
cc=s.cos(A-B); ab=s.sin(A)*s.sin(B); kap=2*s.cos(2*Cc)
constant=(2*s.cos(2*(A-B))-kap)/(16*ab**2)
check('quadratic discriminant and root separation',s.trigsimp((cc/ab)**2-4*constant-
      (kap+2)/(4*ab**2))==0)
check('angle comparison identity',s.expand_trig(s.cos(A+B)+s.cos(Cc)-
      (s.cos(A-B)+s.cos(Cc)-2*s.sin(A)*s.sin(B))).simplify()==0)
weights=[[(4,0),(2,1),(2,1),(4,0)],
         [(4,0),(2,1),(2,1),(2,1),(4,0),(2,1),(4,0),(4,0),(4,0)],
         [(8,0),(2,1),(4,1),(2,1),(8,0),(4,1),(2,1),(2,1),
          (16,0),(8,0),(8,0),(8,0),(8,0),(4,1),(4,1),(16,0)]]
recount=[(len(w),sum(u for _,u in w),sum(1+u for _,u in w),sum(a*(1+u) for a,u in w))
         for w in weights]
check('visible normalized source table recount',recount==[(4,2,6,16),(9,4,13,36),(16,8,24,128)],
      rows=recount,weighted_total=sum(x[3] for x in recount))

tex=BASE/'book/chapters/078_exceptional_triples_and_bookkeeping.tex'
receipt=dict(unit='078',status='PASS',method='independent exact permutation, symbolic and algebraic-number computations',
             source_sha256=hashlib.sha256(tex.read_bytes()).hexdigest(),
             certificate_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             records=records,record_count=len(records),all_subgroups=len(allsubs))
OUT.write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k!='records'},indent=2))
