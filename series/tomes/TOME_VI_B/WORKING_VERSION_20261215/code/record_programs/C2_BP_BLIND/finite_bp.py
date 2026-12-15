"""Independent bounded tests for the BP coefficient claims, Python 3.10+.

The two matrices act on an ordinary, ungraded finite vector space only.
The polynomial controls for delayed truncations use the genuine BP weights.
These tests do not check any infinite colimit or result about spectra.
"""
from itertools import product
from collections import Counter

def multiply(A,x):
    return tuple(sum(a*b for a,b in zip(row,x))%2 for row in A)
def words(A,x,w):
    for a in w:
        x=multiply(A[a],x)
    return x

def matrix_controls():
    # A product with three deficient edges suffices to force a repeated
    # nonzero vector among the start and three endpoints. By Cayley-Hamilton,
    # powers beyond one in a top run are linear combinations of powers 0,1.
    # Compare with all possible runs of at most two top edges, by pigeonhole.
    V=[(1,0),(0,1),(1,1)]
    mats=list(product(V+[(0,0)], repeat=2))
    def pathruns(k):
        for runs in product(range(k+1),repeat=3):
            yield sum(((1,)*n+(0,) for n in runs),())
    good=bad=tests=cancelled=allshifts=0
    for A in product(mats,repeat=2):
        failure=[any(any(words(A,v,w)) for w in pathruns(bound) for v in V) for bound in (1,2)]
        assert failure[0]==failure[1]
        bad+=failure[0]
        good+=not failure[0]
        for x in V:
            for n in range(1,6):
                for w in product(range(2),repeat=n):
                    tests+=1
                    y=words(A,x,w[:-1])
                    cancelled+=sum(a*b*y[0]*y[1] for a,b in A[w[-1]])
                    # Sum over intermediate basis indices, reducing only once.
                    def coefficient(last):
                        value=0
                        for vertices in product(range(2),repeat=n):
                            trail=vertices+(last,)
                            if x[trail[0]] and all(A[e][trail[i+1]][trail[i]] for i,e in enumerate(w)):
                                value+=1
                        return value%2
                    out=tuple(map(coefficient,range(2)))
                    assert out==words(A,x,w)
                    # Multiplication by *all* deficient variables is injective
                    # on surviving monomials. Only this word can reach the top.
                    if any(out) and 0 in w:
                        candidates=(u for u in product(range(2),repeat=n)
                                    if all(i+1-j==1 for i,j in zip(u,w)))
                        assert list(candidates)==[w]
                        allshifts+=1
    assert (good,bad,tests,cancelled)==(40,216,47616,4248)
    print('stationary/word checks',good,bad,tests,cancelled,'surviving all-gap shifts',allshifts)
    assert words([((1,1),(1,1))],(1,0),(0,0))==(0,0)

def pending():
    # Polynomial monomials are represented by a sorted tuple of repeated
    # variable indices. Enumerate the full distributive expansion of each
    # composite. Compare against advancing the pending labels step by step.
    pol={1:[(1,)],6:[(6,)]}
    pol.update({i:[(i,),(1,i-1,i-1)] for i in range(2,6)})
    wt=lambda a:sum(2*(2**j-1) for j in a)
    assert all(len(set(map(wt,p)))==1 for p in pol.values())
    last={a:max(i for i,P in pol.items() if any(a in m for m in P)) for a in sorted(pol)}
    assert list(last.values())==[5,3,4,5,5,6]
    def mon(*terms):
        return tuple(sorted(sum(terms,())))
    def valid(m,bound,closed):
        return all(power<4 or (last[index] if closed else index)>bound
                   for index,power in Counter(m).items())
    def labels(m,bound):
        return (tuple(i for i in m if last[i]<=bound),
                tuple(i for i in m if last[i]>bound))
    def advance(poly,i):
        accum=[]
        for (sc,z) in poly:
            for t in pol[i]:
                u=mon(z,t)
                if not valid(u,i,False):continue
                C,L=labels(u,i)
                if valid(mon(C,sc),i,True):
                    accum.append((mon(C,sc),L))
        return {r for r,k in Counter(accum).items() if k%2}
    def eval_at(poly,i):
        allterms=Counter(mon(a,b) for a,b in poly)
        return {r for r,k in allterms.items() if k%2 and valid(r,i,False)}
    def direct(j,i,u):
        accum=Counter(mon(u,*w) for w in product(*(pol[a] for a in range(j+1,i+1))))
        return {r for r,k in accum.items() if k%2 and valid(r,i,False)}
    checks=unequal=extra=extra_zero=0
    for j in range(1,5):
        for exps in product(range(4),repeat=j):
            u=sum(((i,)*a for i,a in enumerate(exps,1)),())
            A={labels(u,j)}
            B={(u,())}
            unequal+=A!=B
            for i in range(j+1,7):
                A=advance(A,i)
                B=advance(B,i)
                assert eval_at(A,i)==eval_at(B,i)==direct(j,i,u)
                if i>=max(last[t] for t in range(1,j+1)):assert A==B
                checks+=1
        # Extra tests include scalar powers above truncation and a future
        # variable entering coefficients before the label could occur.
        for idx in (1,j):
            for e in range(1,8):
                for q in range(1,5):
                    u=mon((idx,)*e,(j+1,)*q)
                    A={(u,())}
                    old=eval_at(A,j)
                    for i in range(j+1,7):
                        A=advance(A,i)
                        assert eval_at(A,i)==direct(j,i,u)
                        if not old and i>=max(last[t] for t in range(1,j+1)):
                            assert not A
                            extra_zero+=1
                        extra+=1
    assert (checks,unequal)==(788,318)
    print('pending polynomial composite checks',checks,unequal,'extra scalar checks',extra,'expired kernels',extra_zero)

def reorder():
    # m=3. Columns encode schedules mixing late and early uses, including
    # variables in the initial block and multiple truncations at one stage.
    blocks=((0,),(1,2),(3,),(),(4,))
    count=fail_early=fail_late=0
    for schedule in product([(),(0,),(1,),(2,),(3,),(4,),(2,3),(4,4)],repeat=4):
        def test(sch):
            P=Counter()
            for n,a in enumerate(sch,1):
                P.update(a)
                if any(P[i]>=3 for i in sum(blocks[:n+1],())):return None
            return P
        grouped=tuple(tuple(i for i in sum(schedule,()) if i in blocks[j] or (i==0 and j==1))
                      for j in range(1,5))
        assert test(schedule)==test(grouped)
        count+=1
        fail_early+=test(tuple(tuple(i for i in a if i in sum(blocks[:j+1],()))
                               for j,a in enumerate(schedule,1)))!=test(schedule)
        fail_late+=test(tuple(tuple(i for i in a if i not in sum(blocks[:j],()))
                              for j,a in enumerate(schedule,1)))!=test(schedule)
    assert fail_early and fail_late
    print('common monomial reorderings',count,'failed discard-early/late controls',fail_early,fail_late)
    for power in (1,2,3):
        # For each index count its surviving candidates for a further factor.
        residual=sum(power+1<3 for i in range(1,40))
        zero=any(power>=3 for i in range(1,40))
        print('lag-one multiplier',power,'residual',residual,'vanishing prefix',zero)
    n=0
    for p in (2,3,5,7):
        for i in range(1,15):
            d=p**i-1-(p-1)*p**(i-1)
            assert d==p**(i-1)-1 and (d==0)==(i==1)
            n+=1
    print('Putzstuck exponent comparisons',n)

if __name__=='__main__':
    matrix_controls()
    pending()
    reorder()
