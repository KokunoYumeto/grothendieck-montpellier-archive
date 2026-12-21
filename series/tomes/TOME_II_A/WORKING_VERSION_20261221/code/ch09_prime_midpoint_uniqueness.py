# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: for l<=13, each midpoint sequence gives exactly one optimal matching (reads midpoint_sequences.txt, written by ch09_prime_midpoints_c.py).
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_prime_midpoint_uniqueness.py    Needs: none (Python 3)
# For l <= 13: each recorded midpoint sequence gives exactly one optimal matching (full enumeration).
from collections import Counter
seqs={}
for line in open('midpoint_sequences.txt'):
    p=list(map(int,line.split()))
    if p[0]<=13: seqs[(p[0],p[1])]=p[2:]
def matchings(vs,ok):
    if not vs: yield []; return
    i=vs[0]
    for k in range(1,len(vs)):
        j=vs[k]
        if ok(i,j):
            for m in matchings(vs[1:k]+vs[k+1:],ok): yield [(i,j)]+m
res=Counter()
for (l,mask),seq in seqs.items():
    m=(l-1)//2; inv2=(l+1)//2
    D=set()
    for a in range(1,m+1):
        if mask>>(a-1)&1: D|={a,l-a}
    ok=lambda i,j: ((i-j)%l) in D
    order={t:k for k,t in enumerate(seq)}
    best=None; nbest=0
    for mm in matchings(list(range(1,l)),ok):
        ex=[0]*len(seq); other=0
        for i,j in mm:
            mid=((i+j)*inv2)%l
            if mid in order: ex[order[mid]]+=1
            else: other+=1
        key=tuple(ex)
        if best is None or key>best: best=key; nbest=1
        elif key==best: nbest+=1
    res[(l,nbest==1)]+=1
print(sorted(res.items()))
