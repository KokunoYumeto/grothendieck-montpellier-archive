# K = beta_! X, X = (Delta[1] x S)/(1 x S), S = Delta[1]/boundary.  Non-degenerate simplices of X and faces.
# Element of K(T): (x, surjection T -> {0..dim x}). Check: every H: h_2 x K -> K with H(0,-)=id is the projection.
import itertools
# simplices: name -> (dim, dict subset -> (name, tuple of images)) ; s1=(v,v,*), s2=(v,*,*)
V={'v':0,'st':0}
faces={'l':{(0,):('v',),(1,):('v',)},'a':{(0,):('v',),(1,):('st',)},'e':{(0,):('v',),(1,):('st',)}}
dim={'v':0,'st':0,'l':1,'a':1,'e':1,'s1':2,'s2':2}
# restriction of a simplex x along a map m: tuple of vertices of [dim x] (not nec. monotone) -> normal form (y, tuple)
edge={'s1':{(0,1):'l',(1,2):'a',(0,2):'e'},'s2':{(0,1):'a',(0,2):'e',(1,2):None}}
vert={'s1':['v','v','st'],'s2':['v','st','st'],'l':['v','v'],'a':['v','st'],'e':['v','st'],'v':['v'],'st':['st']}
def nf(x,m):
    im=tuple(sorted(set(m)))
    if len(im)==dim[x]+1: return (x,tuple(m))
    if len(im)==1: return (vert[x][im[0]],tuple(0 for _ in m))
    y=edge[x][im]
    if y is None: return ('st',tuple(0 for _ in m))
    return (y,tuple(im.index(t) for t in m))
nd=['v','st','l','a','e','s1','s2']
def K(T): # all elements of K on a set with T elements
    out=[]
    for x in nd:
        for m in itertools.product(range(dim[x]+1),repeat=T):
            if len(set(m))==dim[x]+1: out.append((x,m))
    return out
def restr(el,idx): return nf(el[0],tuple(el[1][i] for i in idx))
# H on 2 x S for S=[2], simplices s1,s2: element of K(6), positions 0..2 = {0}xS, 3..5 = {1}xS
cand={}
K6=K(6)
for s in ('s1','s2'):
    cand[s]=[el for el in K6 if restr(el,(0,1,2))==(s,(0,1,2))]
print({s:len(c) for s,c in cand.items()})
sols=[]
for c1 in cand['s1']:
    for c2 in cand['s2']:
        r=lambda c,i,j:restr(c,(i,j,i+3,j+3))
        # a = s1|{1,2} = s2|{0,1}; e = s1|{0,2} = s2|{0,2}; s2|{1,2} degenerate: must factor through 2 x point
        if r(c1,1,2)!=r(c2,0,1): continue
        if r(c1,0,2)!=r(c2,0,2): continue
        # degenerate face: H on 2 x {1,2} = pullback of H on 2 x {1}
        p=restr(c2,(1,4)); q=restr(c2,(1,2,4,5))
        if nf(p[0],(p[1][0],p[1][0],p[1][1],p[1][1]))!=q: continue
        # vertices v (s1:0,s1:1,s2:0) and * (s1:2,s2:1,s2:2)
        if not (restr(c1,(0,3))==restr(c1,(1,4))==restr(c2,(0,3))): continue
        if not (restr(c1,(2,5))==restr(c2,(1,4))==restr(c2,(2,5))): continue
        sols.append((c1,c2))
print('homotopies starting at the identity:',len(sols)); print(sols)
