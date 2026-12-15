"""Exact finite controls for the sphere coefficient and literal cycle formulas.

The checks have finite scope. They do not certify the infinite theorem or
implement the finite-cycle compiler.
"""
from pathlib import Path
from itertools import permutations, combinations
from collections import Counter
import datetime, hashlib, json

R=Path(__file__).resolve().parents[1]
D=R/'records/C3_uniform_reader'; D.mkdir(exist_ok=True)
G=list(permutations(range(3))); one=(0,1,2)
def mul(g,h): return tuple(g[h[i]] for i in range(3))
def inv(g): return tuple(g.index(i) for i in range(3))
def act(g,p):
    s,h=p
    return mul(g,s),mul(mul(g,h),inv(g))
def phi(p):
    s,h=p
    return mul(mul(inv(s),h),s)
pairs={(s,h) for s in G for h in G}; remaining=set(pairs); orbits=[]
for g in G:
    for pair in pairs:
        assert phi(act(g,pair))==phi(pair)
while remaining:
    x=min(remaining);orb={act(g,x) for g in G}
    assert len(orb)==6 and {phi(y) for y in orb}=={phi(x)}
    assert (one,phi(x)) in orb
    orbits.append(orb);remaining-=orb
assert len(orbits)==6
assert {phi(min(o)) for o in orbits}==set(G)
identity_orbits=[o for o in orbits if any(h==one for s,h in o)]
assert len(identity_orbits)==1 and all(phi(x)==one for x in identity_orbits[0])
assert sum(1 for o in orbits if o!=identity_orbits[0])==5
wrong_label=next((g,p,act(g,p)) for g in G for p in sorted(pairs) if p[1]!=act(g,p)[1])
assert wrong_label[1][1]!=wrong_label[2][1]

def reduce_word(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return out
def inverse_word(w): return [-x for x in reversed(w)]
# Independent free-word evaluation from FC1's two displayed face rows.
face0={'A':[-1],'B':[-2],'C':[-3],'D':[2,-3],'s0x':[1]}
face1={'A':[],'B':[],'C':[],'D':[1],'s0x':[1]}
eta=[('B',1),('D',1),('C',-1),('s0x',-1),('A',-1)]
def evaluate(word,faces):
    total=[]
    for name,sgn in word:
        total+=faces[name] if sgn==1 else inverse_word(faces[name])
    return reduce_word(total)
assert evaluate(eta,face0)==[] and evaluate(eta,face1)==[]
bad=[x for x in eta if x[0]!='s0x']
assert evaluate(bad,face0)==[1] and evaluate(bad,face1)==[1]

# Normalized bar chains: the identity simplex is degenerate and hence zero.
def chain(items):
    c=Counter()
    for k,v in items:
        if k!='identity': c[k]+=v
    return {k:v for k,v in c.items() if v}
bar_boundary=chain([('identity',1),('u',-1),('s0x',1),('s0y',-1),('u',1),('identity',-1)])
assert bar_boundary=={'s0x':1,'s0y':-1}
opposite={k:-v for k,v in bar_boundary.items()}
assert {k:-v for k,v in opposite.items()}==bar_boundary

vertices=list(range(1,11));evaluations=0
for size in range(1,4):
    for face in combinations(vertices,size):
        for t in vertices:
            p=1
            for a in face: p*=(t-a)**2
            assert (p==0)==(t in face)
            assert p>=0
            evaluations+=1
assert (1-2)<0 # the unsquared factor fails the supporting-halfspace control
result={
 'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'who':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_V; SERIES_BOOK_V_C3; root',
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'group_control':{'group':'symmetric group on three letters','ordered_pairs':36,'action_tests':216,'orbits':6,'quotient_rank_after_identity_orbit':5,'inverse_representatives_verified':True,'deliberately_wrong_untransported_label_fails':True,'wrong_label_witness':wrong_label},
 'sphere_word_control':{'both_faces_freely_reduce_to_identity':True,'omitting_s0x_correction_fails_both_faces':True,'incorrect_face_word':[1]},
 'bar_control':{'boundary':bar_boundary,'sign_automorphism_square_identity':True},
 'supporting_polynomial_control':{'vertices':10,'faces_up_to_three_vertices':175,'exact_evaluations':evaluations,'all_pass':True,'unsquared_negative_control_fails':True},
 'limitations':'Finite group, free-word, chain and integer-polynomial controls only. They do not prove the naturality of the incoming Whitehead map, the full infinite monomial quotient, stabilization, termination of the compiler, or the general undecidability theorem. No formal proof certificate is claimed.'
}
(D/'FINITE_CONTROLS.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
