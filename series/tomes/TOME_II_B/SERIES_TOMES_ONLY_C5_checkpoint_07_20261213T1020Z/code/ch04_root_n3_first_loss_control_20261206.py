"""Definition-built exact first-loss control; not a proof of the general theorem."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

def add(*xs):
    out={}
    for x in xs:
        for m,c in x.items(): out[m]=out.get(m,0)+c
    return {m:c for m,c in out.items() if c}
def scale(c,x): return {m:c*a for m,a in x.items() if c*a}
def wedge(x,y):
    out={}
    for a,c in x.items():
        for b,d in y.items():
            if a&b: continue
            inversions=sum((b&((1<<i)-1)).bit_count() for i in range(10) if a>>i&1)
            m=a|b;out[m]=out.get(m,0)+(-1)**inversions*c*d
    return {m:c for m,c in out.items() if c}
def power(x,n):
    out={0:1}
    for _ in range(n):out=wedge(out,x)
    return out
def j(x):
    out={}
    for m,c in x.items():
        z={0:c}
        for i in range(10):
            if m>>i&1:z=wedge(z,{1<<(i^1):1 if i%2==0 else -1})
        out=add(out,z)
    return out
def require(x):
    global assertions
    assertions+=1
    assert x

assertions=0
e=[{1<<(2*i):1} for i in range(5)]
f=[{1<<(2*i+1):1} for i in range(5)]
eta=[wedge(e[i],f[i]) for i in range(5)]
h=add(*eta)
cross=add(wedge(e[0],f[2]),wedge(e[2],f[0]))
theta=add(scale(2,eta[1]),scale(-5,eta[0]),cross)
omega=eta[0];Theta=wedge(omega,theta)
require(j(theta)==theta)
require(Theta==scale(2,wedge(eta[0],eta[1])))
require(bool(wedge(omega,e[1])))
require(wedge(Theta,e[1])=={})
require(wedge(Theta,f[1])=={})
def restrict(x,removed):return {m:c for m,c in x.items() if not m&removed}
require(restrict(theta,3)==scale(2,eta[1]))
# The old cone is the positive-semidefinite cone on the complement of pair 0.
# Its compressed direction is exactly 2 eta_1, with nonzero reference derivative.
require(wedge(Theta,power(h,3))=={1023:12})
require(wedge(omega,wedge(eta[1],power(h,3)))=={1023:6})
removed=12
child=restrict(omega,removed)
child_h=restrict(h,removed)
require(wedge(Theta,power(h,3))==scale(2,wedge(eta[1],wedge(child,power(child_h,3)))))
survivors=[]
for m in range(1024):
    x={m:1}
    require(wedge(Theta,x)==scale(2,wedge(eta[1],wedge(child,restrict(x,removed)))))
    if wedge(Theta,x):survivors.append(m)
require(len(survivors)==64)
require(survivors==[m for m in range(1024) if not m&15])
# Every quotient product and all pairings are transported, including signs.
for a in survivors:
    for b in survivors:
        x=wedge({a:1},{b:1})
        require(wedge(Theta,x)==scale(2,wedge(eta[1],wedge(child,x))))
# A coefficient-1 replacement is false for this actual admissible example.
require(Theta!=wedge(omega,eta[1]))
# Mere abstract limiting signatures do not justify a degree-one rank drop.
generic=[]
for epsilon in [F(1),F(1,2),F(1,10)]:
    A=-epsilon**2;B=epsilon;C=-F(1,2)
    schur=C-B*B/A;det=A*C-B*B
    require(A<0 and schur==F(1,2) and det<0)
    generic.append({'epsilon':str(epsilon),'negative_block':str(A),'schur':str(schur),'determinant':str(det)})
require(-F(1,2)<0)
root=Path(__file__).resolve().parents[1]
result={'actual_utc':datetime.now(timezone.utc).isoformat(),'status':'PASS',
 'assertions':assertions,'ambient_quaternionic_dimension':5,'prefix_length':2,'effective_weight':3,
 'actual_first_loss_pair':1,'positive_exact_factor':2,'quotient_dimension':64,
 'definition':'Interleaved e_i,f_i; j(e_i)=f_i and j(f_i)=-e_i; signed bitset exterior multiplication.',
 'admissibility':'theta1=eta0 is positive semidefinite. The preceding scalar polynomial is a positive multiple of the physical determinant on its complement; theta2 restricts there to 2 eta1, and its reference value is positive.',
 'failed_controls':['Replacing theta2 by eta1 without its positive factor gives a different exterior product.',
 'A generic indefinite matrix has a positive moving Schur complement and a negative limiting surviving quotient; it is not claimed to be an admissible exterior-product example.'],
 'generic_matrix_controls':generic,'scope':'Exact bounded control of first-loss identity, actual quotient multiplication and trace scaling; no general theorem follows from this finite test.',
 'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
dest=root/'records/CH04_ROOT_N3_FIRST_LOSS_EXACT_CONTROL_20261206.json'
with dest.open('x') as out:json.dump(result,out,indent=2);out.write('\n')
print(json.dumps(result,indent=2))
