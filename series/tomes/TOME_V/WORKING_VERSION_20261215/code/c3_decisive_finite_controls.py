"""Finite exact-arithmetic controls for named Chapter 3 proof steps.

These computations check explicit finite models. They do not certify the
topological comparison theorems or replace the printed proofs.
"""
from fractions import Fraction as Q
from itertools import permutations, product, combinations
from pathlib import Path
import datetime, hashlib, json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'records/C3_decisive_controls'
OUT.mkdir(exist_ok=True)
report = {'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'who': 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C3; root',
          'scope': 'Finite rational and combinatorial controls; no full formal proof certificate.'}

# Actual joint PL interval compression in the frozen comparison derivation.
def a(s, u): return min(u+s, (u+1)/2)
def b(s, t): return max(t-s, 2*t-1)
grid = [Q(i, 24) for i in range(25)]
checked = 0
for s in grid:
    for u in grid:
        assert b(s, a(s, u)) == u
        checked += 1
    lo = a(s, Q(0))
    for v in grid:
        t = lo+(1-lo)*v
        assert a(s, b(s, t)) == t
        checked += 1
    seam = 1-2*s
    if 0 <= seam <= 1:
        assert seam+s == (seam+1)/2
        assert a(s, seam)-s == 2*a(s, seam)-1
# A mixed finite difference is exactly nonzero for the bilinear substitute.
def bad_bilinear(s, u): return (1-s)*u+s
mixed = bad_bilinear(Q(1,2),Q(1,2))-bad_bilinear(Q(1,2),Q(1,4))-bad_bilinear(Q(1,4),Q(1,2))+bad_bilinear(Q(1,4),Q(1,4))
assert mixed == Q(-1,16)
report['interval_inverse'] = {'positive_equalities': checked,
    'arithmetic': 'fractions.Fraction', 'grid_denominator': 24,
    'maps': 'a_s(u)=min(u+s,(u+1)/2), b_s(t)=max(t-s,2t-1), with t in [a_s(0),1]',
    'negative_control_mixed_difference': str(mixed),
    'negative_control_meaning': 'The bilinear polynomial has a nonzero mixed coefficient. Its restriction to no nonempty open cell is affine; it cannot provide a finite jointly PL formula on a two-dimensional open parameter domain.'}

# Monomial matrices act on column vectors: e_i maps to (-1)^eps_i e_perm(i).
elements = list(product(permutations(range(3)), product(range(2),repeat=3)))
identity = ((0,1,2),(0,0,0))
def mul(x,y):
    p,e=x; q,f=y
    return tuple(p[q[i]] for i in range(3)),tuple((f[i]+e[q[i]])%2 for i in range(3))
def matrix(x):
    p,e=x
    return tuple(tuple(((-1)**e[c]) if r==p[c] else 0 for c in range(3)) for r in range(3))
def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)) for i in range(3))
def inverse(x):
    p,e=x; q=tuple(p.index(i) for i in range(3))
    return q,tuple(e[q[i]] for i in range(3))
pairs=0;bad_example=None
for x in elements:
    assert mul(x,inverse(x)) == identity == mul(inverse(x),x)
    for y in elements:
        assert matrix(mul(x,y)) == mm(matrix(x),matrix(y))
        pairs += 1
        p,e=x; q,f=y
        wrong=(tuple(p[q[i]] for i in range(3)),tuple((e[i]+f[i])%2 for i in range(3)))
        if bad_example is None and matrix(wrong)!=mm(matrix(x),matrix(y)):
            bad_example={'x':x,'y':y,'correct':mul(x,y),'incorrect_without_action':wrong}
assert bad_example is not None
report['monomial_matrix']={'group_order':len(elements),'all_products_checked':pairs,
    'two_sided_inverses_checked':len(elements),'actual_map':'(p,e) -> M with M[p(i),i]=(-1)^e_i',
    'negative_control':bad_example,'scope':'Signed 3-by-3 permutation matrices; checks the semidirect coordinate convention on this finite subgroup, not all spectral matrices.'}

# Literal indexing of Laurent K-theory generators TC4 and TC5.
d=6
subsets=lambda n:[tuple(s) for s in combinations(range(1,d+1),n)]
k2 = {(2-len(s),s) for k in range(3) for s in subsets(k)}
image2 = {(2,())}|{(1,s) for s in subsets(1)}|{(0,s) for s in subsets(2)}
k3_nonconstant = {(3-len(s),s) for k in range(1,4) for s in subsets(k)}
image3 = {(2,s) for s in subsets(1)}|{(1,s) for s in subsets(2)}|{(0,s) for s in subsets(3)}
assert image2 == k2 and image3 == k3_nonconstant
missing2=k2-({(1,s) for s in subsets(1)}|{(0,s) for s in subsets(2)})
missing3=k3_nonconstant-({(1,s) for s in subsets(2)}|{(0,s) for s in subsets(3)})
assert missing2 == {(2,())} and len(missing3)==d
report['torus_summand_indexing']={'dimension':d,'degree2_summands':len(k2),
    'degree3_nonconstant_summands':len(k3_nonconstant),
    'degree2_generation':'eta^2; eta e_i; e_i e_j',
    'degree3_generation':'eta^2 e_i; eta e_i e_j; e_i e_j e_k; constant K3 is retained separately in the quotient',
    'negative_control_omit_eta_squared':{'degree2_missing':sorted(missing2),'degree3_missing':sorted(missing3)},
    'scope':'Only summand enumeration and coverage. The K-theory splitting, unit map, and product compatibility are human-source inputs proved/applied in the printed text.'}

def disjunction_range(n,r,k):
    assert r<=n-4, 'Ordinary disjunction dimension restriction violated'
    return min(2*r-3,r+k-2,r+2)
assert disjunction_range(5,1,0)==-1
assert disjunction_range(6,2,0)==0
try:
    disjunction_range(5,2,0)
except AssertionError:
    rejected=True
else:
    rejected=False
assert rejected
report['dimension_bound']={'n5_r1_k0':-1,'n6_r2_k0':0,
    'negative_control_invalid_n5_r2_rejected':rejected,
    'scope':'Arithmetic and stated hypothesis guard only; no new connectivity theorem.'}
report['all_controls_passed']=True
report['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
(OUT/'RESULTS.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
