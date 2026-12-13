"""Exact target control for the independently frozen strict-five frame obstruction.

GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not separately exposed,
TOME_II_B, same-model reproof, no human verification.
Only Python integers are used for exterior coefficients and Hermitian inertia.
"""
from math import comb
import json

Z=(0,0)
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,c): return (a[0]*c,a[1]*c)
def conj(a): return (a[0],-a[1])
def sub(a,b): return add(a,scale(b,-1))
def sign(a,b): return -1 if sum((b&((1<<i)-1)).bit_count() for i in range(4) if a&(1<<i))%2 else 1
def fadd(a,b,c=1):
    out=a.copy()
    for m,z in b.items(): out[m]=add(out.get(m,Z),scale(z,c))
    return {m:z for m,z in out.items() if z!=Z}
def fscale(a,c): return {m:scale(z,c) for m,z in a.items() if z!=Z and c}
def wedge(a,b):
    out={}
    for x,c in a.items():
        for y,e in b.items():
            if not x&y: out[x|y]=add(out.get(x|y,Z),scale(mul(c,e),sign(x,y)))
    return {m:z for m,z in out.items() if z!=Z}
def form(terms): return {(1<<a)|(1<<b):(re,im) for a,b,re,im in terms}
h=form([(0,2,1,0),(1,3,1,0)])
gamma=[form([(0,2,1,0),(1,3,-1,0)]),form([(0,3,1,0),(1,2,1,0)]),
       form([(0,3,0,1),(1,2,0,-1)]),form([(0,1,1,0),(2,3,1,0)]),
       form([(0,1,0,1),(2,3,0,-1)])]
hp=[{0:(1,0)},h,wedge(h,h)]
def top(f):
    z=f.get(15,Z)
    assert z[1]==0
    return -z[0]
assert top(hp[2])==2
for i in range(5):
    for j in range(5): assert top(wedge(gamma[i],gamma[j]))==(-2 if i==j else 0)

def update(theta,beta,cK=1):
    return [fadd(fscale(theta[q],cK),wedge(beta,theta[q-1]) if q else {}) for q in range(3)]
def initial(s): return [fscale(hp[q],comb(s,q) if q<=s else 0) for q in range(3)]
def scalar_line(theta,alpha,N):
    ap=[{0:(1,0)},alpha,wedge(alpha,alpha)]
    coeff=[0]*(N+1)
    for q in range(3):
        p=2-q
        for ell in range(p+1):
            coeff[N-2+q+ell]+=comb(N,p)*comb(p,ell)*top(wedge(wedge(theta[q],ap[p-ell]),hp[ell]))
    return coeff
def translated(coeff,p):
    return [sum(coeff[k]*comb(k,j)*p**(k-j) for k in range(j,len(coeff))) for j in range(len(coeff))]

bases=[]
for b in range(4):
    bases.append([(j,mask) for j in range((3-b)//2+1) for mask in range(16) if mask.bit_count()==3-b-2*j])
assert [len(x) for x in bases]==[8,7,4,1]
def grams(omega):
    blocks=[]
    for b,basis in enumerate(bases):
        M=[[Z for _ in basis] for _ in basis]
        for row,(j,x) in enumerate(basis):
            for col,(jp,y) in enumerate(basis):
                q=b+j+jp-1
                if not 0<=q<=2: continue
                pu=(y&3).bit_count();pv=(y>>2).bit_count();jy=((y&3)<<2)|(y>>2)
                if x&jy: continue
                om=15^(x|jy)
                # epsilon_3=-1, star_S(u0u1v0v1)=-1: the two signs cancel.
                sg=(-1)**(b*(b-1)//2+pv+pu*pv)*sign(om,x)*sign(om|x,jy)
                M[row][col]=scale(omega[q].get(om,Z),sg)
        assert all(M[i][j]==conj(M[j][i]) for i in range(len(M)) for j in range(len(M)))
        blocks.append(M)
    return blocks

def inertia(input_matrix):
    a=[row[:] for row in input_matrix];n=len(a);prev=1;counts=[0,0,0];divisions=0
    def swap(i,j):
        if i==j:return
        a[i],a[j]=a[j],a[i]
        for row in a: row[i],row[j]=row[j],row[i]
    for k in range(n):
        pidx=next((i for i in range(k,n) if a[i][i]!=Z),None)
        if pidx is None:
            pair=next(((i,j) for i in range(k,n) for j in range(i+1,n) if a[i][j]!=Z),None)
            if pair is None: counts[2]+=n-k;break
            swap(k,pair[0]);j=pair[1];alpha=(1,0) if a[k][j][0] else (0,1)
            for r in range(k,n):a[r][k]=add(a[r][k],mul(alpha,a[r][j]))
            for c in range(k,n):a[k][c]=add(a[k][c],mul(conj(alpha),a[j][c]))
            pidx=k
        swap(k,pidx);p,im=a[k][k];assert im==0 and p
        counts[0 if p*prev>0 else 1]+=1
        for i in range(k+1,n):
            for j in range(i,n):
                z=sub(scale(a[i][j],p),mul(a[i][k],a[k][j]));assert z[0]%prev==z[1]%prev==0
                a[i][j]=(z[0]//prev,z[1]//prev);a[j][i]=conj(a[i][j]);divisions+=1
        for i in range(k+1,n):a[i][k]=a[k][i]=Z
        prev=p
    return {'inertia':counts,'exact_divisions':divisions}

multiplicities=[comb(14,b)-(comb(14,b-2) if b>=2 else 0) for b in range(4)]
def inspect(omega):
    blocks=[inertia(x) for x in grams(omega)]
    return {'blocks':blocks,'full_inertia':[sum(multiplicities[b]*blocks[b]['inertia'][j] for b in range(4)) for j in range(3)]}

positive=inspect(initial(6));assert positive['full_inertia']==[798,18,0]
bad_L=form([(0,2,-5,0),(1,3,1,0)])
failed=inspect(update(initial(5),bad_L));assert failed['full_inertia'][2]>=comb(16,3)-comb(16,1)

coefficients=[[-420,0,0,0,0],[60,-480,0,0,0],[60,80,-560,0,0],[60,80,112,-672,0],[60,80,112,168,-840]]
beta=[]
for row in coefficients:
    f=fscale(h,21)
    for i,c in enumerate(row):f=fadd(f,gamma[i],c)
    beta.append(f)
theta=[{0:(1,0)},fscale(h,10**8),{}];certificates=[]
for i in range(5):
    N=8-i
    raw=fadd(beta[i],h,-3360)
    cert=translated(scalar_line(theta,raw,N),3360)
    assert all(c>0 for c in cert)
    certificates.append({'stage':'lambda' if i==4 else i+2,'degree':N,'strictly_positive_translated_coefficients':[str(c) for c in cert]})
    if i<4:theta=update(theta,beta[i],3360)

baseline=inspect(update(theta,h))
target=inspect(update(theta,beta[4],3360))
result={'provenance':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, reasoning effort not separately exposed, TOME_II_B, same-model reproof, no human verification',
        'd':9,'s':5,'n':4,'k':3,'block_dimensions':[len(x) for x in bases],'multiplicities':multiplicities,
        'positive_control':positive,'outside_cone_failed_control':failed,'predicted_failed_nullity_lower_bound':comb(16,3)-comb(16,1),
        'cleared_common_denominator':3360,'first_factor_scale':10**8,'prefix_and_lambda_certificates':certificates,
        'h_baseline':baseline,'lambda_target':target,'expected_full_inertia':[798,18,0],
        'candidate_failure':target['full_inertia']!=[798,18,0],
        'scope':'The analytic adapted-frame obstruction is separate from the S2 pairing outcome; this is one exact target control.'}
print(json.dumps(result,indent=2))
