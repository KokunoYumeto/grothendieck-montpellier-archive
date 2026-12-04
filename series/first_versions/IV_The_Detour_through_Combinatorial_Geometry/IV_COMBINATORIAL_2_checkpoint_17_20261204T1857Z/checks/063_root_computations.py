"""Independent root certificate for unit 063; no writer-check imports.

Finite exhaustive checks support, but do not replace, the mathematical audit.
All arithmetic here is integral or rational. Sources and proofs are recorded
separately in work/063_root_source_reading.md.
"""
from itertools import product, permutations, combinations
from fractions import Fraction
from pathlib import Path
import json

records = []

def record(name, assertion, **data):
    assert assertion, (name, data)
    records.append(dict(name=name, status="PASS", **data))

def top(f):
    out, running = [], 0
    for x in sorted(f, reverse=True):
        running += x
        out.append(running)
    return tuple(out)

def weak(f, g):
    return all(a <= b for a, b in zip(top(f), top(g)))

def pairing(f, g):
    return sum(a*b for a, b in zip(sorted(f), sorted(g)))

def levels(f):
    return [frozenset(i for i, x in enumerate(f) if x >= a)
            for a in sorted(set(f)) if a > 0]

def chain(sets):
    return all(a <= b or b <= a for a in sets for b in sets)

def cyclic(f, g):
    n = len(f)
    return tuple(sum(f[y]*g[(x-y) % n] for y in range(n))
                 for x in range(n))

def indicator(n, a):
    return tuple(int(i in a) for i in range(n))

v4 = list(product(range(3), repeat=4))
eq_count = 0
for f, g in product(v4, repeat=2):
    dot = sum(x*y for x, y in zip(f, g))
    r = pairing(f, g)
    assert dot <= r
    eq = dot == r
    assert eq == chain(levels(f)+levels(g))
    eq_count += eq
record("rearrangement and joint-level equality", True,
       function_pairs=len(v4)**2, equality_pairs=eq_count)

decreasing = sorted(set(tuple(sorted(f, reverse=True)) for f in v4))
for f, g in product(v4, repeat=2):
    dual = all(pairing(h, f) <= pairing(h, g) for h in decreasing)
    assert weak(f, g) == dual
record("all top-k inequalities and finite dual tests", True,
       function_pairs=len(v4)**2, test_profiles=len(decreasing))

f = (3, 2, 1)
box_vertices = set()
for p in permutations(f):
    for mask in product((0, 1), repeat=3):
        box_vertices.add(tuple(a*b for a, b in zip(p, mask)))
for c in product(range(-2, 3), repeat=3):
    support = max(sum(a*b for a, b in zip(c, v)) for v in box_vertices)
    assert support == pairing(tuple(max(x, 0) for x in c), f)
record("convex downward permutation hull support function", True,
       directions=125, distinct_box_vertices=len(box_vertices))

# Explicit C4 / C8 families: P is the three-element interval, not a subgroup.
families = {}
for k in range(8):
    a = k//2
    base = [{0}, {3, 0, 1}, set(range(4))] if k % 2 == 0 else [{0, 1}, set(range(4))]
    families[k] = [frozenset((x+a) % 4 for x in s) for s in base]
assert sum(map(len, families.values())) == 20
for k, fam in families.items():
    assert chain(fam)
    for a in fam:
        assert a == frozenset((k-x) % 4 for x in a)
record("all C4 labelled generators satisfy nesting and reflection", True,
       labels=8, generators=20)

for k, l in product(range(8), repeat=2):
    shift = k//2-l//2
    shifted = [frozenset((x+shift) % 4 for x in a) for a in families[l]]
    assert chain(families[k]+shifted)
record("one translation aligns each entire pair of C4 families", True,
       ordered_label_pairs=64)

for k in range(8):
    for t in (0, 2):
        lhs = families[(k+2*t) % 8]
        rhs = [frozenset((x+t) % 4 for x in a) for a in families[k]]
        assert lhs == rhs
record("C4 exact two-torsion kernel and covariance", True,
       covariance_cases=16, kernel=[0, 4], involutions=[0, 2],
       all_cardinalities=sorted({len(a) for fam in families.values() for a in fam}))

count = 0
for k, l in product(range(8), repeat=2):
    output_levels = []
    for a, b in product(families[k], families[l]):
        v = cyclic(indicator(4, a), indicator(4, b))
        ls = levels(v)
        assert all(c in families[(k+l) % 8] for c in ls)
        assert max(v) == min(len(a), len(b))
        output_levels.extend(ls)
        count += 1
    assert chain(output_levels)
record("C4 generator products in the precise target cone", True,
       products=count, target_order_families=64)

v, w = (1, 1, 0, 0), (1, 0, 1, 0)
v2, w2 = cyclic(v, v), cyclic(w, w)
v3, w3 = cyclic(v2, v), cyclic(w2, w)
record("C4 pair and triple concentration counterexample",
       v2 == (1, 2, 1, 0) and w2 == (2, 0, 2, 0)
       and v3 == (1, 3, 3, 1) and w3 == (4, 0, 4, 0)
       and top(v2)[1] == 3 < 4 == top(w2)[1],
       square_lists=[v2, w2], cube_lists=[v3, w3])

f3 = list(product(range(3), repeat=3))
ordered3 = sorted(set(tuple(sorted(f, reverse=True)) for f in f3))
common_cases = 0
for v1, v2 in product(ordered3, repeat=2):
    for u1 in set(permutations(v1)):
        for u2 in set(permutations(v2)):
            lhs = tuple(a+2*b for a, b in zip(u1, u2))
            rhs = tuple(a+2*b for a, b in zip(v1, v2))
            assert weak(lhs, rhs)
            assert top(rhs) == tuple(a+2*b for a, b in zip(top(v1), top(v2)))
            common_cases += 1
record("weighted common-output-order summation", True, comparisons=common_cases)
record("missing target order fails",
       not weak((2, 0), (1, 1)) and weak((1, 0), (0, 1)),
       source_sum=[2, 0], target_sum=[1, 1])

# Permutations act by composition p(q(i)); enumerate S3 without an imported group.
s3 = list(permutations(range(3)))
si = {g:i for i, g in enumerate(s3)}
mul = lambda p, q: tuple(p[q[i]] for i in range(len(p)))
inv = lambda p: tuple(p.index(i) for i in range(len(p)))
smul = [[si[mul(g, h)] for h in s3] for g in s3]
sinv = [si[inv(g)] for g in s3]
def group_conv(f, g, table):
    out = [0]*len(f)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[table[i][j]] += a*b
    return tuple(out)

subsets = [frozenset(i for i, bit in enumerate(bits) if bit)
           for bits in product((0, 1), repeat=6)]
peak_equalities = 0
for a, b in product(subsets, repeat=2):
    f, g = indicator(6, a), indicator(6, b)
    conv = group_conv(f, g, smul)
    exact = max(conv) == min(len(a), len(b))
    criterion = any(chain([a, frozenset(smul[s][sinv[j]] for j in b)])
                    for s in range(6))
    assert exact == criterion
    for s in range(6):
        assert conv[s] == sum(f[i]*g[smul[sinv[i]][s]] for i in range(6))
    peak_equalities += exact
record("nonabelian S3 ordered convolution and peak criterion", True,
       set_pairs=4096, evaluations=24576, extremal_pairs=peak_equalities)

reflections = 0
for a in subsets:
    f = indicator(6, a)
    for s in range(6):
        left = tuple(f[smul[sinv[i]][s]] for i in range(6))
        right = tuple(f[smul[s][sinv[i]]] for i in range(6))
        if f == left:
            assert f == right
            reflections += 1
record("both nonabelian self-reflection identities", True,
       verified_fixed_functions=reflections)

for f in product(range(3), repeat=6):
    for k in range(1, 7):
        positions = sorted(range(6), key=lambda x:f[x], reverse=True)[:k]
        test = indicator(6, {sinv[x] for x in positions})
        assert group_conv(f, test, smul)[si[(0, 1, 2)]] == top(f)[k-1]
record("nonabelian third-indicator top-k identity", True,
       functions=729, evaluations=4374)

def perm_sign(p):
    return (-1)**sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))
a4 = [p for p in permutations(range(4)) if perm_sign(p) == 1]
ai = {g:i for i, g in enumerate(a4)}
e = (0, 1, 2, 3)
am = [[ai[mul(g, h)] for h in a4] for g in a4]
avi = [ai[inv(g)] for g in a4]
h = [g for g in a4 if mul(g, g) == e]
assert len(h) == 4 and all(mul(s,t) in h for s,t in product(h,repeat=2))
t1, t2, t3, c = (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0), (1, 2, 0, 3)
record("A4 involutions form a noncentral exact kernel",
       mul(mul(c,t1),inv(c)) == t3 and mul(t1,t2) == t3 and t1 != t3,
       ambient_order=12, kernel_order=4)
labels = list(product(a4, h))
afam = lambda label: ([frozenset([ai[label[1]]]), frozenset(range(12))]
                      if label[0] == e else [frozenset(range(12))])
label_mul = lambda a,b:(mul(a[0],b[0]), mul(a[1],b[1]))
acount, covcount = 0, 0
for a in labels:
    fa = afam(a)
    for s in fa:
        assert s == frozenset(am[ai[a[0]]][avi[x]] for x in s)
    for t in h:
        lhs = afam(label_mul((e,t),a))
        rhs = [frozenset(am[ai[t]][x] for x in s) for s in fa]
        assert lhs == rhs
        covcount += 1
    for b in labels:
        target = afam(label_mul(a,b))
        for sa,sb in product(fa,afam(b)):
            prod = group_conv(indicator(12,sa),indicator(12,sb),am)
            assert all(level in target for level in levels(prod))
            acount += 1
        assert any(chain(fa+[frozenset(am[t][x] for x in s) for s in afam(b)])
                   for t in range(12))
record("all A4 sparse nonempty core axioms", True,
       labels=48, ordered_label_pairs=2304, generator_products=acount,
       covariance_cases=covcount, cardinalities=[1,12])

for n in range(6):
    cn = (4**n-1)//3
    fn = (cn+1,cn,cn)
    for m in range(6):
        cm = (4**m-1)//3
        gm = (cm+1,cm,cm)
        target = cyclic(fn,gm)
        assert target == ((4**(n+m)-1)//3+1, (4**(n+m)-1)//3, (4**(n+m)-1)//3)
        for pf,pg in product(set(permutations(fn)),set(permutations(gm))):
            assert sorted(cyclic(pf,pg)) == sorted(target)
record("C3 spike-power class closure and pair rearrangements", True,
       exponent_pairs=36, exponents="0 through 5")

def xor_conv(a,b,n):
    return tuple(sum(int(x in a)*int((z^x) in b) for x in range(n)) for z in range(n))
record("binary three-by-five original table",
       sorted(xor_conv({0,1,2},{0,1,2,3,4},8),reverse=True) == [3,3,3,3,1,1,1,0],
       group="F2^3", profile=[3,3,3,3,1,1,1,0])
scratch_count=0
for mode in ('cyclic','xor'):
    op=(lambda x,y:(x+y)%4) if mode=='cyclic' else (lambda x,y:x^y)
    tab=[[op(x,y) for y in range(4)] for x in range(4)]
    for a,b in product(range(4),repeat=2):
        out=group_conv(indicator(4,set(range(4))-{a}),indicator(4,set(range(4))-{b}),tab)
        assert sorted(out,reverse=True)==[3,2,2,2]
        assert out[op(a,b)]==3
        scratch_count+=1
    sub={0,2} if mode=='cyclic' else {0,1}
    x=next(x for x in range(4) if x not in sub)
    out=group_conv(indicator(4,sub),indicator(4,sub|{x}),tab)
    assert sorted(out,reverse=True)==[2,2,1,1]
record("both order-four scratch-table models", True,
       co_singleton_products=scratch_count,two_by_three_models=2)

# A misread coefficient candidate was rejected on magnified source inspection.
# This check verifies the actual parity decomposition and distinguishes the
# hypothetical wrong coefficient; it does not assert an error in the paper.
p=3
f=tuple(Fraction(1,p) for _ in range(p))
gaps=tuple(f[i]-(f[i+1] if i+1<p else 0) for i in range(p))
odd=tuple(sum(gaps[r-1] for r in range(1,p+1,2) if i<r) for i in range(p))
hypothetical_wrong_even=tuple(gaps[-1] if i<p-1 else 0 for i in range(p))
correct_even=tuple(sum(gaps[r-1] for r in range(2,p,2) if i<r) for i in range(p))
record("MWW v4 actual parity coefficient; proposed slip rejected",
       tuple(a+b for a,b in zip(odd,hypothetical_wrong_even)) != f
       and tuple(a+b for a,b in zip(odd,correct_even)) == f,
       hypothetical_wrong_sum=[str(a+b) for a,b in zip(odd,hypothetical_wrong_even)],
       original=[str(x) for x in f], locator="author v4 p.15: actual coefficient is a_(p-1), correctly printed")

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps(dict(author="root independent reviewer",unit="063",
    records=records,total_records=len(records),all_pass=True),indent=2)+"\n")
print(json.dumps(dict(records=len(records),all_pass=True,output=str(out))))
