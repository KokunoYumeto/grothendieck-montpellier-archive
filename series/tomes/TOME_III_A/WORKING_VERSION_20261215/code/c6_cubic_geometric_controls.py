"""Fresh exact checks for the cubic geometric proof; no profinite inference."""
from pathlib import Path
from itertools import permutations, combinations
import json
import sympy as sp

def red(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)
def inv(word): return tuple(-x for x in reversed(word))
def substitute(word, images):
    return red(y for x in word for y in (images[x-1] if x>0 else inv(images[-x-1])))
def compose(left,right): return tuple(substitute(w,left) for w in right)
def artin(word,n=4):
    ident=tuple((j,) for j in range(1,n+1)); answer=ident
    for k in word:
        i=abs(k); images=list(ident)
        if k>0:images[i-1]=(i,i+1,-i);images[i]=(i,)
        else:images[i-1]=(i+1,);images[i]=(-(i+1),i,i+1)
        answer=compose(answer,tuple(images))
    return answer
checks={}
for i in [1,2,3]:checks[f'artin_inverse_{i}']=artin([i,-i])==artin([])
for i in [1,2]:checks[f'braid_relation_{i}']=artin([i,i+1,i])==artin([i+1,i,i+1])
checks['disjoint_artin_generators']=artin([1,3])==artin([3,1])
a=[1];b=[2];c=[3];w3=[1,2]*3;Omega=[1,2,3]*4
checks['w3_c_squared']=artin((w3+c)*2)==artin(Omega+a*2)
checks['c_w3_squared']=artin((c+w3)*2)==artin(Omega+a*2)
checks['ba2b_central_shift']=artin(b+a*2+b)==artin(w3+[-1,-1])
checks['omitted_a_squared_fails']=artin((w3+c)*2)!=artin(Omega)
# Quartic-to-cubic map, tested as a polynomial identity modulo its equation.
x,t,A,B=sp.symbols('x t A B');quartic=x**4+2*A*x*x+4*B*x-A*A/3
X=(t+x*x+A)/2;Z=X-A/3;Y=X*x+B/2;d=(4*A**3+27*B**2)/108
res=sp.rem(sp.Poly(sp.expand(Y*Y-Z**3-d),t),sp.Poly(t*t-quartic,t)).as_expr()
checks['quartic_to_mordell']=sp.simplify(res)==0
checks['wrong_mordell_sign_fails']=sp.simplify(sp.rem(sp.Poly(sp.expand(Y*Y-Z**3+d),t),sp.Poly(t*t-quartic,t)).as_expr())!=0
q=sp.symbols('q');negative_t=-sp.series(sp.sqrt(1+2*A*q*q+4*B*q**3-A*A*q**4/3),q,0,4).removeO()/q**2
checks['second_infinity_point']=sp.limit(Z.subs({x:1/q,t:negative_t}),q,0)==-A/3 and sp.limit(Y.subs({x:1/q,t:negative_t}),q,0)==-B/2
checks['j_coordinate']=sp.simplify(1728*4*A**3/(4*A**3+27*B**2)-1728*A**3/(27*d))==0
# Exact linear-algebra test of the finite orbit character, over F_3.
edges=list(combinations(range(6),2))
def weight(edge):
    i,j=edge
    if i<3 and j<3:return [1,1,1]
    if i>=3:return [0,0,0]
    return [int(k==j-3) for k in range(3)]
V=[[weight(e)[i] for e in edges] for i in range(3)]
def rowspace(matrix):
    m=[list(x) for x in matrix];pivot=0
    for col in range(len(m[0])):
        p=next((k for k in range(pivot,len(m)) if m[k][col]%3),None)
        if p is None:continue
        m[pivot],m[p]=m[p],m[pivot];scale=pow(m[pivot][col]%3,-1,3)
        m[pivot]=[(x*scale)%3 for x in m[pivot]]
        for k in range(len(m)):
            if k!=pivot:
                coeff=m[k][col];m[k]=[(x-coeff*y)%3 for x,y in zip(m[k],m[pivot])]
        pivot+=1
        if pivot==len(m):break
    return tuple(tuple(x) for x in m if any(x))
base=rowspace(V);kernel_preservers=[];character_preservers=[]
for p in permutations(range(6)):
    W=[[weight(tuple(sorted((p[i],p[j]))))[k] for i,j in edges] for k in range(3)]
    if rowspace(W)==base:kernel_preservers.append(p)
    for scale in [1,2]:
        if all((scale*W[k][j]-V[k][j])%3==0 for k in range(3) for j in range(15)):
            character_preservers.append((p,scale))
checks['six_sphere_relations']=all(all(sum(weight(e)[k] for e in edges if v in e)%3==0 for k in range(3)) for v in range(6))
checks['kernel_stabilizer_exact']=len(kernel_preservers)==36 and all(set(p[:3])==set(range(3)) for p in kernel_preservers)
checks['character_and_multiplier_exact']=len(character_preservers)==6 and all(p[3:]==(3,4,5) and scale==1 for p,scale in character_preservers)
wrong=(3,1,2,0,4,5);W=[[weight(tuple(sorted((wrong[i],wrong[j]))))[k] for i,j in edges] for k in range(3)]
checks['cross_triple_permutation_fails']=rowspace(W)!=base
assert all(checks.values()),checks
out={'scope':'Exact Artin automorphism, polynomial reduction and finite row-space controls; no global or profinite theorem is inferred from these tests.','checks':checks,'passed':sum(checks.values()),'total':len(checks),'kernel_preservers':len(kernel_preservers),'character_preservers':len(character_preservers)}
p=Path(__file__).with_suffix('.json');p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
