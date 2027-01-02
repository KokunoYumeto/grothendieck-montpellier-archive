# Tome II.A, The Climb to the Motives (hexagon:2612.02921), Chapter 9: lem-p3a-ordinary-seventeen-every-field: parses the 35 printed degree-seventeen records and 7 weight vectors from the tome's TeX source (one folder up from anc/) and checks them.
# Recomputation by Claude Opus 5.5 (Anthropic) at effort max, 20-21 December 2026; dedicated to the public domain (CC0 1.0).
# Run: python3 ch09_degree17_records.py ../TOME.tex ../tome_part01.tex    Needs: none (Python 3)
# Parse and verify the 35 degree-seventeen certificate records printed in Ch. 9 (Tome II.A).
import re,sys
src=''.join(open(f,encoding='utf-8').read() for f in sys.argv[1:])
W={}
for m in re.finditer(r"\\CertWeight\{(\d+)\}\{([^}]*)\}",src):
    W[int(m.group(1))]=[int(x) for x in m.group(2).split(',')]
recs=[]
for m in re.finditer(r"\\CertBegin\{(\d+)\}\{(\d+)\}\{(-?\d+)\}\{(-?\d+)\}\{([^}]*)\}(.*?)\\CertEnd",src,re.S):
    b,wid,Wv,Dv,O,body=int(m.group(1)),int(m.group(2)),int(m.group(3)),int(m.group(4)),[int(x) for x in m.group(5).split(',')],m.group(6)
    vec={}
    for v in re.finditer(r"\\CertVector\{\\?(\w+)\}\{([^}]*)\}",body):
        vec[v.group(1)]=[int(x) for x in v.group(2).split(',')]
    recs.append((b,wid,Wv,Dv,O,vec))
print("weight vectors:",sorted(W),"records:",len(recs))
p=17
def support(b):
    S={0}
    for r in range(1,9):
        if b>>(r-1)&1: S|={r%p,(-r)%p}
    return S
def mask_of(S):
    m=0
    for r in range(1,9):
        if r in S: m|=1<<(r-1)
    return m
allmasks=set(); ok=True; probs=[]
for (b,wid,Wv,Dv,O,vec) in recs:
    w=W[wid]; s=vec['sigma']; u=vec['u']; v=vec['v']; tau=vec['tau']; e=vec['e']
    S=support(b)
    E=[(q,j) for q in range(p) for j in range(p) if (j-q)%p in S]
    chk=[]
    chk.append(sorted(s)==list(range(p)) and sorted(tau)==list(range(p)))
    chk.append(all(((s[q]-q)%p) in S for q in range(p)))
    pos={r:i for i,r in enumerate(tau)}
    sinv={s[q]:q for q in range(p)}
    good=True
    for (q,j) in E:
        slack=w[(2*q-j)%p]-u[q]-v[j]
        if slack<0: good=False
        if j==s[q] and slack!=0: good=False
        if j!=s[q] and slack==0 and not pos[q]<pos[sinv[j]]: good=False
    chk.append(good)
    ee=[0]*p
    for q in range(p): ee[(2*q-s[q])%p]+=1
    chk.append(ee==e)
    Wc=sum(w[(2*q-s[q])%p] for q in range(p)); chk.append(Wc==Wv==sum(u)+sum(v))
    chk.append(sum(w)==Dv and Wv<Dv)
    orb=sorted(set(mask_of({(t*x)%p for x in S}) for t in range(1,p)))
    chk.append(orb==sorted(O))
    if not all(chk): ok=False; probs.append((b,chk))
    if allmasks & set(O): ok=False; probs.append((b,'overlap'))
    allmasks|=set(O)
print("all checks:",ok, probs[:5])
print("masks covered:",len(allmasks), allmasks==set(range(1,256)))
# first record example: W=408-64-64+49+49=378
w1=W[1]; print("w^(1) == min(i,17-i)^2:", w1==[min(i,17-i)**2 for i in range(17)], "; D=",sum(w1))
