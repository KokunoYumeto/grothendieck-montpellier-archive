"""Independent finite checks of literal scope/formula issues in arXiv2605.04646v2.

These are editorial candidates, not new results to be asserted in the book.
The usable preservation statement retains the hypotheses of Theorem3.16.
"""
from itertools import product, permutations, combinations
from pathlib import Path
import json

def subgroup(elements,mul,gens,one):
    out={one};todo=[one]
    while todo:
        a=todo.pop()
        for b in gens:
            c=mul(a,b)
            if c not in out:out.add(c);todo.append(c)
    assert out<=set(elements)
    return frozenset(out)

def cosets(G,H,mul):return {frozenset(mul(g,h) for h in H) for g in G}

# Theorem4.4(d): two rank-one thin input geometries, but the kernel of the
# second input action moves the two wreath coordinates.
G=list(product(range(2),repeat=4))
one=(0,0,0,0)
def mul(g,h):
    x,y,c,d=g;u,v,e,f=h
    if c:u,v=v,u
    return x^u,y^v,c^e,d^f
assert all(mul(mul(a,b),c)==mul(a,mul(b,c)) for a,b,c in product(G,repeat=3))
GK=frozenset(g for g in G if g[0]==g[1]==0)
Gi=frozenset(g for g in G if g[3]==0)
GI=GK&Gi
assert (len(GK),len(Gi),len(GI))==(4,8,2)
Xs,Ys=cosets(G,GK,mul),cosets(G,Gi,mul)
incidence={(X,Y) for X in Xs for Y in Ys if X&Y}
assert len(Xs)==4 and len(Ys)==2 and len(incidence)==8
assert all(sum((X,Y) in incidence for Y in Ys)==2 for X in Xs)
assert all(sum((X,Y) in incidence for X in Xs)==4 for Y in Ys)
assert subgroup(G,mul,list(GK|Gi),one)==frozenset(G)
base=(next(iter(Xs)),next(iter(Ys)))
orbit={(frozenset(mul(g,x) for x in base[0]),frozenset(mul(g,y) for y in base[1])) for g in G}
assert orbit==incidence
# IPO is automatic here: both B_I and B have the full two-point orbit.
O={frozenset():frozenset((0,1)),frozenset((0,)):frozenset((0,1))}
assert all(O[M]&O[N]==O[M&N] for M,N in product(O,repeat=2))

# Proposition4.3: even with trivial input Borels, its complement product
# disagrees with Definition4.2 / Definition3.10 in coordinate dimension.
S3=list(permutations(range(3)))
def pc(a,b):return tuple(a[b[i]] for i in range(3))
id3=(0,1,2);s1=(1,0,2);s2=(0,2,1)
B1=subgroup(S3,pc,[s2],id3);B2=subgroup(S3,pc,[s1],id3)
orbits=[{b[0] for b in Bi} for Bi in (B1,B2)]
definition_orders=[(2**len(O))*len(Bi) for O,Bi in zip(orbits,(B1,B2))]
printed_orders=[(2**(3-len(O)))*len(Bi) for O,Bi in zip(orbits,(B1,B2))]
assert definition_orders==[4,8] and printed_orders==[8,4]

# Lemma2.4: RC1/RC2 do not force the Borel to be trivial.
V=list(product(range(2),repeat=3));zero=(0,0,0)
add=lambda a,b:tuple(x^y for x,y in zip(a,b))
H0=frozenset(v for v in V if v[1]==0)
H1=frozenset(v for v in V if v[0]==0)
Borel=H0&H1
assert len(Borel)==2
assert subgroup(V,add,list(H0|H1),zero)==frozenset(V)
assert H0&H1!=frozenset((zero,))

# Theorem5.2(d): A=C2^3 with its independent involutions is a self-dual
# string C-group. Reversal is outer because A is abelian. Its order16
# semidirect product cannot embed in Aut(A)=GL(3,2), whose order is168.
gens=[(1,0,0),(0,1,0),(0,0,1)]
subsets=[frozenset(i for i in range(3) if mask&(1<<i)) for mask in range(8)]
subs={I:subgroup(V,add,[gens[i] for i in I],zero) for I in subsets}
assert all(subs[I]&subs[J]==subs[I&J] for I,J in product(subsets,repeat=2))
tau=lambda v:(v[2],v[1],v[0])
assert tau(gens[0])==gens[2] and tau(gens[1])==gens[1]
automorphisms=[]
for cols in product(V,repeat=3):
    def apply(v):
        z=zero
        for i,c in enumerate(cols):
            if v[i]:z=add(z,c)
        return z
    image=tuple(apply(v) for v in V)
    if len(set(image))==8:automorphisms.append(image)
assert len(automorphisms)==168 and 168%16!=0

report={
 'status':'candidate source corrections; independent second-reader check requested',
 'theorem4_4_thinness':{'input_alpha_degree':2,'input_beta_degree':2,
   'beta_group_order':4,'beta_borel_order':2,'IPO':True,'wreath_group_order':16,
   'parabolic_orders':[len(GK),len(Gi)],'borel_order':len(GI),
   'rank_one_residue_sizes':[len(GK)//len(GI),len(Gi)//len(GI)],
   'incidence_graph':'K_4,2','connected':True,'flag_transitive':True,'thin':False},
 'proposition4_3_complement':{'A':'C2','B':'S3','Omega_size':3,
   'input_borels_trivial':True,'definition_parabolic_orders':definition_orders,
   'printed_formula_orders':printed_orders},
 'lemma2_4_borel':{'G':'C2^3','RC1':True,'RC2':True,'borel_order':2,
   'empty_generated_subgroup_order':1,'printed_c_d_e':False},
 'theorem5_2_d_center':{'A':'C2^3','string_intersection_property':True,
   'reversal_outer':True,'semidirect_order':16,'automorphism_group_order':168,
   'embedding_impossible_by_lagrange':True}}
Path(__file__).with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report))
