#!/usr/bin/env python3
"""Literal five-state actions for the two failed universal cup ansatz cases.

The source pair tables are fresh outputs of derive.py.  The finite action
lists use the structural image/kernel classification recorded in the proof.
Every proposed action is checked against every literal source product.
No assertion about a failed cup ansatz is made without another certificate.
"""
import json
import time
from pathlib import Path

OUT = Path(__file__).resolve().parent
START = time.time()
data = json.loads((OUT/'actors.json').read_text())
allactors = data['actors']
allmult = data['product']
failures = json.loads((OUT/'ansatz_failures.json').read_text())
assert len(failures) == 2

def compose(f, g):
    return tuple(f[g[i]] for i in range(len(g)))

def augmat(f):
    n = len(f)-1
    return tuple(tuple(int(f[j+1] == i+1) ^ int(f[0] == i+1)
                       for j in range(n)) for i in range(n))

def displacement(f):
    return tuple(int(f[0] == i+1) for i in range(len(f)-1))

def rank(cols):
    piv = {}
    for z in cols:
        while z:
            p = z.bit_length()-1
            if p in piv:
                z ^= piv[p]
            else:
                piv[p] = z
                break
    return len(piv)

def linear_solve(equations, nvars):
    aug = 1 << nvars
    piv = {}
    for coeff, rhs in equations:
        z = coeff | (aug if rhs else 0)
        while z:
            p = (z & -z).bit_length()-1
            if p == nvars:
                return None
            if p in piv:
                z ^= piv[p]
            else:
                piv[p] = z
                break
    free = [i for i in range(nvars) if i not in piv]
    def back(initial=0):
        sol = initial
        for p in sorted(piv, reverse=True):
            z = piv[p]
            v = int(bool(z & aug)) ^ ((z & sol).bit_count() % 2)
            if v:
                sol |= 1 << p
        return sol
    return back(), [back(1 << i) ^ back() for i in free]

def acts(case):
    # Nonconstant u_0,u_1 have images {0,2},{1,3}; state 4 is the
    # remaining label.  Its common u-kernel class is the bit z.
    for z in (0, 1):
        u0 = (0, 0, 2, 2, 2 if z else 0)
        u1 = (1, 1, 3, 3, 3 if z else 1)
        for ar, br in [(0,0), (0,1), (1,0), (1,1)] + ([(4,4)] if not z else []):
            a = (0, 1, 0, 1, ar)
            b = (0, 1, 0, 1, br)
            base = {0: tuple(range(5)), 1: a, 15: b, 24: u0, 25: u1}
            if case == 0:
                if ar == 4:
                    choices = [(d, 0) for d in (0, 1, 4)]
                else:
                    choices = [(d, e) for d in (0, 1) for e in (0, 1)]
                for d, e in choices:
                    g = (0, 0, d, d, e)
                    action = dict(base)
                    action[48] = g
                    action[20] = compose(g, u0)
                    yield action
            else:
                for w in (0, 1):
                    if ar == 4 and w:
                        continue
                    action = dict(base)
                    action[52] = (0, 0, 2, 2, 2 if w else 0)
                    action[53] = (1, 1, 3, 3, 3 if w else 1)
                    yield action

def compression(source, act):
    # Every old minimal actor has its literal constant state j.
    for a in range(72, 80):
        act[a] = (allactors[a][1][0],)*5
    oldlabels = source + list(range(72,80))
    for a in oldlabels:
        for b in oldlabels:
            assert compose(act[b], act[a]) == act[allmult[a][b]]
    outside_pos = {a: i for i, a in enumerate(source)}
    rowmaps = [tuple(allactors[a][0]) for a in source]
    colmaps = [act[a] for a in source]
    rowmaps += [(i,)*4 for i in range(4) for s in range(5)]
    colmaps += [(s,)*5 for i in range(4) for s in range(5)]
    def band(i, s):
        return 7+5*i+s
    table = [[0]*27 for _ in range(27)]
    for a in range(27):
        for b in range(27):
            if a < 7 and b < 7:
                old = allmult[source[a]][source[b]]
                table[a][b] = outside_pos[old] if old in outside_pos else band(allactors[old][0][0], allactors[old][1][0])
            elif a < 7:
                i,s = divmod(b-7, 5)
                table[a][b] = band(rowmaps[a][i], s)
            elif b < 7:
                i,s = divmod(a-7, 5)
                table[a][b] = band(i, colmaps[b][s])
            else:
                i,_ = divmod(a-7, 5)
                _,s = divmod(b-7, 5)
                table[a][b] = band(i,s)
    for a in range(27):
        for b in range(27):
            z = table[a][b]
            assert rowmaps[z] == compose(rowmaps[a], rowmaps[b])
            assert colmaps[z] == compose(colmaps[b], colmaps[a])
    # Associativity follows from the compression construction; check it
    # independently for these small literal tables as well.
    for a in range(27):
        for b in range(27):
            for c in range(27):
                assert table[table[a][b]][c] == table[a][table[b][c]]
    return rowmaps, colmaps, table

def homology(rowmaps, colmaps, table):
    A = [augmat(f) for f in rowmaps]
    B = [augmat(f) for f in colmaps]
    d1=[]
    def at0(i,k): return i*3+k
    def at1(i,a,k): return (i*6+a-1)*3+k
    for i in range(4):
        for a in range(1,7):
            for k in range(3):
                v=0
                for j in range(4):
                    if B[a][j][i]: v ^= 1 << at0(j,k)
                for l in range(3):
                    if A[a][l][k]: v ^= 1 << at0(i,l)
                d1.append(v)
    d2=[]
    for i in range(4):
        for a in range(1,7):
            for b in range(1,7):
                for k in range(3):
                    v=0
                    for j in range(4):
                        if B[a][j][i]: v ^= 1 << at1(j,b,k)
                    z=table[a][b]
                    if 1 <= z < 7: v ^= 1 << at1(i,z,k)
                    for l in range(3):
                        if A[b][l][k]: v ^= 1 << at1(i,a,l)
                    d2.append(v)
    # Verify the complete d1*d2 product, independently of ranks.
    for z in d2:
        v=0
        while z:
            low=z & -z
            v ^= d1[low.bit_length()-1]
            z ^= low
        assert v == 0
    r1,r2=rank(d1),rank(d2)
    null=linear_solve([(z,0) for z in d1],12)[1]
    assert len(null)==12-r1
    return 12-r1,72-r1-r2,r1,r2,null,A,B

def cup_primitive(rowmaps,colmaps,table,L,A,B):
    alpha=[displacement(f) for f in rowmaps]
    beta=[displacement(f) for f in colmaps]
    C0=[]
    for m in range(27):
        la=[sum(L[i][k]*alpha[m][k] for k in range(3))%2 for i in range(4)]
        bl=[sum(beta[m][i]*L[i][j] for i in range(4))%2 for j in range(3)]
        C0.append([[la[i]*bl[j] for j in range(3)] for i in range(4)])
    def equations():
        for m in range(27):
            for n in range(27):
                z=table[m][n]
                for i in range(4):
                    for j in range(3):
                        coeff=0
                        if 1<=z<7: coeff ^= 1 << ((z-1)*12+3*i+j)
                        if 1<=n<7:
                            for k in range(4):
                                if B[m][k][i]: coeff ^= 1 << ((n-1)*12+3*k+j)
                        if 1<=m<7:
                            for k in range(3):
                                if A[n][k][j]: coeff ^= 1 << ((m-1)*12+3*i+k)
                        rhs=C0[z][i][j]
                        rhs ^= sum(B[m][k][i]*C0[n][k][j] for k in range(4))%2
                        rhs ^= sum(C0[m][i][k]*A[n][k][j] for k in range(3))%2
                        rhs ^= (sum(L[i][k]*alpha[m][k] for k in range(3))%2) * (sum(beta[n][k]*L[k][j] for k in range(4))%2)
                        yield coeff,rhs
    solution=linear_solve(equations(),72)
    if solution is None: return None
    sol=solution[0]
    X={}
    for m in range(1,7):
        bits=[(sol >> ((m-1)*12+t))&1 for t in range(12)]
        if any(bits): X[str(m)]=bits
    # Independent direct verification of every matrix identity.
    C=[]
    for m in range(27):
        xx=X.get(str(m),[0]*12)
        C.append([[C0[m][i][j]^xx[3*i+j] for j in range(3)] for i in range(4)])
    for m in range(27):
        for n in range(27):
            z=table[m][n]
            for i in range(4):
                for j in range(3):
                    lhs=C[z][i][j]
                    lhs ^= sum(B[m][k][i]*C[n][k][j] for k in range(4))%2
                    lhs ^= sum(C[m][i][k]*A[n][k][j] for k in range(3))%2
                    rhs=(sum(L[i][k]*alpha[m][k] for k in range(3))%2)*(sum(beta[n][k]*L[k][j] for k in range(4))%2)
                    assert lhs==rhs
    return X

records=[]
counts=[]
unresolved=[]
for case,source in enumerate(failures):
    count={'case':case,'actions':0,'b2_exclusions':0,'b3_exclusions':0,'cup_primitives':0,'unresolved':0}
    for ai,action0 in enumerate(acts(case)):
        action=dict(action0)
        rowmaps,colmaps,table=compression(source,action)
        b2,b3,r1,r2,null,A,B=homology(rowmaps,colmaps,table)
        rec={'case':case,'action_number':ai,'source_outside':source,
             'outside_actions':[list(action[a]) for a in source],
             'b2':b2,'b3':b3,'rank_d1':r1,'rank_d2':r2}
        count['actions']+=1
        if b2 != 1:
            rec['exclusion']='b2';count['b2_exclusions']+=1
        elif b3:
            rec['exclusion']='b3';count['b3_exclusions']+=1
        else:
            L=[[(null[0]>>(3*i+j))&1 for j in range(3)] for i in range(4)]
            for m in range(27):
                for i in range(4):
                    for j in range(3):
                        assert sum(B[m][k][i]*L[k][j] for k in range(4))%2 == sum(L[i][k]*A[m][k][j] for k in range(3))%2
            X=cup_primitive(rowmaps,colmaps,table,L,A,B)
            rec['balanced_generator']=L
            if X is None:
                rec['exclusion']=None;count['unresolved']+=1
                unresolved.append(rec)
            else:
                rec['exclusion']='cup';rec['X']=X;count['cup_primitives']+=1
        records.append(rec)
    counts.append(count)
    print(json.dumps(count),flush=True)
summary={'utc_finished':time.strftime('%Y-%m-%d %H:%M:%S UTC',time.gmtime()),
         'elapsed_seconds':time.time()-START,'cases':counts,
         'total_actions':len(records),'unresolved':len(unresolved)}
(OUT/'five_state_certificates.json').write_text(json.dumps(records,separators=(',',':'))+'\n')
(OUT/'five_state_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
(OUT/'five_state_unresolved.json').write_text(json.dumps(unresolved,indent=2)+'\n')
print(json.dumps(summary,indent=2),flush=True)
