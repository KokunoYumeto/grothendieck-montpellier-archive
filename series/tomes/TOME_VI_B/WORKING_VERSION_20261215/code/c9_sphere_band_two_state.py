#!/usr/bin/env python3
"""Definition-level action, functor, and nerve-chain controls for the sphere band.

Finite controls accompany the complete proofs in the tome. Modular ranks
are used only with integral d^2=0 and matching dimension bounds to obtain
the stated rational vanishing. No exhaustive category census is asserted.
"""
from itertools import product
from pathlib import Path
from datetime import datetime, timezone
import json
import numpy as np

B = Path(__file__).resolve().parents[1]
OUT = B / 'work_notes/c9_sphere_band_two_state_control.json'
N = ['1', '00', '01', '10', '11']
X = range(2)
functions = list(product(X, repeat=2))

def mul(g, f):
    if g == '1': return f
    if f == '1': return g
    return g[0] + f[1]

def compose(g, f):
    return tuple(g[f[x]] for x in X)

def boundaries(n):
    cols = list(product(N[1:], repeat=n))
    rows = [()] if n == 1 else list(product(N[1:], repeat=n-1))
    index = {x:i for i,x in enumerate(rows)}
    A = np.zeros((len(rows), len(cols)), dtype=np.int64)
    for j,s in enumerate(cols):
        faces = [(1,s[1:])]
        for i in range(1,n):
            faces.append(((-1)**i,s[:i-1]+(mul(s[i],s[i-1]),)+s[i+1:]))
        faces.append(((-1)**n,s[:-1]))
        for sign,t in faces:
            A[index[t],j] += sign
    return A

def rank_mod(A,p):
    A = A.copy() % p
    r = 0
    for c in range(A.shape[1]):
        nz=np.flatnonzero(A[r:,c])
        if not len(nz): continue
        i=r+int(nz[0]);A[[r,i]]=A[[i,r]]
        A[r]=(A[r]*pow(int(A[r,c]),-1,p)) % p
        ids=np.flatnonzero(A[r+1:,c])+r+1
        if len(ids):
            A[ids]=(A[ids]-A[ids,c,None]*A[r,None,:]) % p
        r+=1
        if r==A.shape[0]: break
    return r

actions=[]
for values in product(functions,repeat=4):
    a={'1':(0,1),**dict(zip(N[1:],values))}
    if all(a[mul(g,f)]==compose(a[g],a[f]) for g in N for f in N):
        actions.append(a)
expected=[{'1':(0,1),**{e:(0,1) for e in N[1:]}}]
for rows in product(X,repeat=2):
    expected.append({'1':(0,1),**{e:(rows[int(e[0])],)*2 for e in N[1:]}})
assert len(actions)==5 and all(a in expected for a in actions)
fixed=[{x for x in X if all(a[n][x]==x for n in N)} for a in actions]
free=[i for i,f in enumerate(fixed) if not f]
assert len(free)==2
equivariant={}
for i,a in enumerate(actions):
    for j,b in enumerate(actions):
        equivariant[i,j]=[f for f in functions if all(
            f[a[n][x]]==b[n][f[x]] for n in N for x in X)]
        for f in equivariant[i,j]:
            assert all(f[x] in fixed[j] for x in fixed[i])
        if i in free and j in free:
            labels_a=[a['00'][0],a['10'][0]]
            labels_b=[b['00'][0],b['10'][0]]
            assert labels_a[0]!=labels_a[1] and labels_b[0]!=labels_b[1]
            assert len(equivariant[i,j])==1
            f=equivariant[i,j][0]
            assert all(f[labels_a[k]]==labels_b[k] for k in X)

models=[]
for i,action in enumerate(actions):
    arrows={'is':('s','s'),**{n:('b','b') for n in N},
            **{f'x{x}':('s','b') for x in X}}
    def cmul(g,f):
        assert arrows[f][1]==arrows[g][0]
        if g=='is':return f
        if f=='is':return g
        if f.startswith('x'):return 'x'+str(action[g][int(f[1])])
        return mul(g,f)
    P={(g,f):cmul(g,f) for g in arrows for f in arrows
       if arrows[f][1]==arrows[g][0]}
    triple_count=0
    for f,g,h in product(arrows,repeat=3):
        if (g,f) in P and (h,g) in P:
            assert P[h,P[g,f]]==P[P[h,g],f]
            triple_count+=1
    retraction_equations=0
    naturality_equations=0
    representable={x:[h for h,(s,t) in arrows.items() if s==x and t=='b']
                   for x in ('s','b')}
    projection={h:P['00',h] for hs in representable.values() for h in hs}
    image={x:sorted({projection[h] for h in hs}) for x,hs in representable.items()}
    assert all(1<=len(hs)<=2 for hs in image.values())
    assert image['b']==['00','01']
    projection_equations=0
    for h in projection:
        assert projection[projection[h]]==projection[h]
        projection_equations+=1
    for f,(s,t) in arrows.items():
        for h in representable[t]:
            assert projection[P[h,f]]==P[projection[h],f]
            projection_equations+=1
        for u in image[t]:
            assert P[u,f] in image[s]
            projection_equations+=1
    if i in free:
        labels=[action['00'][0],action['10'][0]]
        r={'is':'1',**{n:n for n in N},
           'x'+str(labels[0]):'00','x'+str(labels[1]):'10'}
        for (g,f),h in P.items():
            assert r[h]==mul(r[g],r[f]);retraction_equations+=1
        eta={'s':'x'+str(labels[0]),'b':'1'}
        for f,(s,t) in arrows.items():
            assert P[r[f],eta[s]]==P[eta[t],f]
            naturality_equations+=1
    else:
        for x in fixed[i]:
            for n in N:
                assert P[n,'x'+str(x)]=='x'+str(x)
                naturality_equations+=1
    models.append(dict(action=i,arrows=len(arrows),products=len(P),
                       associativity_equations=triple_count,
                       idempotent_image=image,projection_equations=projection_equations,
                       retraction_equations=retraction_equations,
                       naturality_equations=naturality_equations))

d={n:boundaries(n) for n in range(1,6)}
for n in range(2,6):assert not np.any(d[n-1]@d[n])
ranks={str(p):{str(n):rank_mod(d[n],p) for n in range(1,6)} for p in (101,103)}
for r in ranks.values():
    assert [r[str(n)] for n in range(1,6)]==[0,4,11,53,203]
    assert r['4']+r['5']==256
# Rank over Q is at least rank modulo p. Integral d4*d5=0 bounds the
# rational rank sum by dim C4=256, so these lower bounds are exact and H4=0.

failures=[]
bad={'1':(0,1),**{e:(0,1) for e in N[1:]}}
bad['00']=(1,0)
for g,f in product(N,repeat=2):
    if bad[mul(g,f)]!=compose(bad[g],bad[f]):
        failures.append(dict(control='nonidempotent image',g=g,f=f,
                             image_product=bad[mul(g,f)],composite=compose(bad[g],bad[f])))
        break
assert failures
row_action=next(a for a in actions if a['00']==(0,0) and a['10']==(1,1))
for x in X:
    n='10' if x==0 else '00'
    assert row_action[n][x]!=x
    failures.append(dict(control='incorrect fixed state in row action',state=x,actor=n,
                         resulting_state=row_action[n][x]))
assert ranks['101']['2'] != 5  # Deliberately retaining the degenerate identity gives a wrong count.
failures.append(dict(control='identity counted as a normalized one-simplex',
                     claimed_dimension=5,actual_dimension=4))

report=dict(completed_at_utc=datetime.now(timezone.utc).isoformat(),
            author='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C9, root',
            scope='Five labeled two-state actions, all equivariant maps, five literal one-source collages, '
                  'and normalized nerve chains for the five-element band. No general category census.',
            all_assertions_passed=True,monoid_multiplication={g:{f:mul(g,f) for f in N} for g in N},
            actions=actions,fixed_points=[sorted(s) for s in fixed],
            equivariant_maps={f'{i}->{j}':fs for (i,j),fs in equivariant.items()},models=models,
            chain_dimensions={str(n):4**n for n in range(6)},modular_boundary_ranks=ranks,
            rational_h4_vanishes_by_matching_rank_bounds=True,
            rational_rank_argument='r_Q(d4)>=53, r_Q(d5)>=203, d4*d5=0 over Z, and dim C4=256; '
                                   'hence r_Q(d4)+r_Q(d5)=256 and H4(BN;Q)=0.',
            known_answer_checks='The two free actions give explicit retractions to the original band; '
                                'the three actions with fixed points give the explicit nullhomotopies.',
            failing_controls=failures)
OUT.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps({k:report[k] for k in ['all_assertions_passed','modular_boundary_ranks',
       'rational_h4_vanishes_by_matching_rank_bounds','models']},indent=2))
