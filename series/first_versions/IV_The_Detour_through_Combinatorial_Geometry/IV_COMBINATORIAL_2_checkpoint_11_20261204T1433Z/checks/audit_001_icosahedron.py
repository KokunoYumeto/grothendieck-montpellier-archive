"""Independent finite checks for the first-section audit.

The proof in the book is geometric. This certificate verifies its exact
coordinate table, facet incidence and permutation actions separately.
"""
from itertools import combinations, permutations
from pathlib import Path
from collections import Counter
import hashlib
import re
import sympy as sp

r = sp.sqrt(5)
c, s = r / 5, 2 * r / 5
a, C = (r - 1) / 4, (r + 1) / 4
S, b = sp.sqrt(10 - 2 * r) / 4, sp.sqrt(10 + 2 * r) / 4
cosines = [1, a, -C, -C, a]
sines = [0, b, S, -S, -b]
u = sp.Matrix([1, 0, 0])
upper = [sp.Matrix([c, s * x, s * y]) for x, y in zip(cosines, sines)]
points = [u] + upper + [-u] + [-p for p in upper]
names = ['u'] + [f'p{i}' for i in range(5)] + ['-u'] + [f'-p{i}' for i in range(5)]

def zero(x):
    return sp.simplify(sp.expand(x)) == 0

def equal_vec(x, y):
    return all(zero(t) for t in x - y)

gamma = sp.Matrix([[c, -s*C, -s*S], [s, c*C, c*S], [0, -S, C]])
assert all(zero(x) for x in gamma.T * gamma - sp.eye(3))
assert zero(gamma.det() - 1)
expected = [1, 9, 10, 2, 0, 5, 7, 3, 4, 8, 6, 11]
for i, target in enumerate(expected):
    assert equal_vec(gamma * points[i], points[target]), (i, target)
print('Exact gamma images:', ', '.join(f'{names[i]}->{names[j]}' for i,j in enumerate(expected)))

H=sp.Matrix([[c,s,0],[s,-c,0],[0,0,-1]])
halfturn=[1,0,5,9,10,2,7,6,11,3,4,8]
assert H*H==sp.eye(3) and zero(H.det()-1)
assert equal_vec(H*(u+upper[0]),u+upper[0])
assert (H-sp.eye(3)).rank()==2
for i,target in enumerate(halfturn):
    assert equal_vec(H*points[i],points[target]),(i,target)
F=sp.diag(1,1,-1)
assert equal_vec(F*u,u)
for i in range(5):
    assert equal_vec(F*upper[i],upper[(-i)%5])
print('Exact half-turn and cap reflection: all twelve H images verified; fixed axis u+p0; reflection reverses pentagonal indices.')

edges = set()
counts = Counter()
for i,j in combinations(range(12),2):
    d = sp.simplify(points[i].dot(points[j]))
    case = next(t for t in [c, -c, -1] if zero(d-t))
    counts[str(case)] += 1
    if zero(d-c):
        edges.add((i,j))
assert sorted(counts.values()) == [6,30,30]
assert len(edges) == 30
assert all(sum(i in e for e in edges)==5 for i in range(12))

def edge(i,j):
    return tuple(sorted((i,j)))

faces = {f for f in combinations(range(12),3) if all(edge(i,j) in edges for i,j in combinations(f,2))}
def pi(i): return 1 + i % 5
def mi(i): return 7 + i % 5
listed = set()
for i in range(5):
    listed.update(tuple(sorted(t)) for t in [(0,pi(i),pi(i+1)), (6,mi(i),mi(i+1)),
                                            (pi(i),pi(i+1),mi(i+3)), (mi(i),mi(i+1),pi(i+3))])
assert faces == listed and len(faces) == 20
face_edges = Counter(edge(i,j) for f in faces for i,j in combinations(f,2))
assert set(face_edges) == edges and set(face_edges.values()) == {2}
for vertex in range(12):
    link = {edge(*[x for x in f if x!=vertex]) for f in faces if vertex in f}
    neighbors = {x for e in edges if vertex in e for x in e if x!=vertex}
    assert len(link)==5 and len(neighbors)==5
    assert all(sum(x in e for e in link)==2 for x in neighbors)
print('Distance and incidence checks: 30 short pairs, 30 long pairs, 6 antipodal pairs; 20 triangles; two faces per edge; pentagonal links.')

R = tuple([0] + [pi(i+1) for i in range(5)] + [6] + [mi(i+1) for i in range(5)])
GAMMA = tuple(expected)
NEG = tuple(range(6,12))+tuple(range(6))
def compose(x,y): return tuple(x[y[i]] for i in range(12))
def closure(generators):
    identity=tuple(range(12))
    seen={identity}; pending=[identity]
    while pending:
        g=pending.pop()
        for h in generators:
            t=compose(h,g)
            if t not in seen:
                seen.add(t); pending.append(t)
    return seen
rotations=closure([R,GAMMA])
full=closure([R,GAMMA,NEG])
assert len(rotations)==60 and len(full)==120
oriented={(g[0],g[1]) for g in rotations}
assert len(oriented)==60 and oriented=={(i,j) for e in edges for i,j in [e,e[::-1]]}
assert len([g for g in rotations if g[0]==0])==5
assert len([g for g in full if g[0]==0])==10
triples={(g[0],g[1],g[2]) for g in full}
assert triples=={t for f in faces for t in permutations(f)} and len(triples)==120
print('Permutation checks: 60 rotations; 120 full symmetries; regular oriented-edge and ordered-face-triple actions; pole stabilizers 5 and 10.')

root=Path(__file__).resolve().parents[2]
chapter=root/'deliverables/chapters/001_icosahedron.tex'
text=chapter.read_text()
def words(text):
    text = re.sub(r'%[^\n]*', ' ', text)
    text = re.sub(re.escape('\\') + r'[A-Za-z]+\*?', ' ', text)
    text = re.sub(r'\$[^$]*\$', ' ', text)
    return re.findall(r'[^\W\d_]+', text.lower())
ww=words(text)
grams={' '.join(ww[i:i+10]) for i in range(len(ww)-9)}
hits=[]
for language in ['his_french','his_english']:
    for page in (root/'source'/language).rglob('*.tex'):
        w=words(page.read_text(errors='replace'))
        overlap=grams.intersection(' '.join(w[i:i+10]) for i in range(len(w)-9))
        if overlap:
            hits.append((str(page.relative_to(root/'source')),sorted(overlap)))
assert not hits, hits
print('Unmodified series_done.py ten-word normalization: zero matches against all supplied French and English source pages.')
print('Audited chapter SHA256:',hashlib.sha256(chapter.read_bytes()).hexdigest())
print('PASS')
