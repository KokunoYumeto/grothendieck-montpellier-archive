#!/usr/bin/env python3
"""Post-comparison completion: Poincare signs and opposite quadratic signs."""
from pathlib import Path
from datetime import datetime,timezone
import itertools,json,hashlib
import sympy as s
checks=[]
def check(name,c,kind='positive',detail=None):
    ok=bool(c);checks.append({'name':name,'kind':kind,'passed':ok,'detail':detail});assert ok,name

def extmul(A,B):
    C={}
    for a,ca in A.items():
        for b,cb in B.items():
            if a&b:continue
            inv=sum(1 for i in range((a|b).bit_length()) for j in range(i)
                    if (a>>i)&1 and (b>>j)&1)
            c=a|b;C[c]=C.get(c,0)+(-1)**inv*ca*cb
    return {m:s.expand(c) for m,c in C.items() if c!=0}

for n in [4,6]:
    P={((1<<i)|(1<<(n+i))):s.Integer(1) for i in range(n)}
    F={m:c/2 for m,c in extmul(P,P).items()}
    pairs=list(itertools.combinations(range(n),2));full=(1<<n)-1
    cols=[]
    for i,j in pairs:
        a=full^((1<<i)|(1<<j))
        Z=extmul(F,{a:s.Integer(1)})
        cols.append(s.Matrix([Z.get(full|((1<<(n+k))|(1<<(n+l))),0) for k,l in pairs]))
    M=s.Matrix.hstack(*cols)
    check(f'Poincare square Fourier map n={n}',M.det() in [1,-1],
          detail={'rank':M.rank(),'dimension':len(pairs),'determinant':str(M.det())})
    check(f'Poincare mixed Koszul coefficient n={n}',all(
          F[((1<<i)|(1<<j)|(1<<(n+i))|(1<<(n+j)))] == -1 for i,j in pairs))
    check(f'one Poincare power has wrong degree n={n}',all(
          not any((mask&full)==full for mask in extmul(P,{full^((1<<i)|(1<<j)):1}))
          for i,j in pairs),'negative_control')

def cmul(A,B,q):
    C={};n=len(q)
    for a,ca in A.items():
        for b,cb in B.items():
            inv=sum(1 for i in range(n) for j in range(i) if (a>>i)&1 and (b>>j)&1)
            z=a^b;c=(-1)**inv*ca*cb
            for i in range(n):
                if (a>>i)&1 and (b>>i)&1:c*=q[i]
            C[z]=C.get(z,0)+c
    return {m:s.simplify(c) for m,c in C.items()}
ev=[0,3,5,6]
def left(A,q):
    return s.Matrix.hstack(*[s.Matrix([cmul(A,{b:1},q).get(z,0) for z in ev]) for b in ev])
def E(v,q):
    A={1<<i:v[i] for i in range(3)}
    return s.Matrix.hstack(*[s.Matrix([cmul(cmul(A,{b:1},q),{1:1},q).get(z,0)
                              for z in ev]) for b in ev])
q0=[1,1,-1];v=s.symbols('x y z');E0=E(v,q0);J0=left({3:1},q0)
for sign in [1,-1]:
    q1=[sign*2,sign*2,-sign*3]
    J1=left({3:s.Rational(sign,2)},q1)
    target=E(v,q1);total=s.zeros(4);hodge=True;conjugation=True
    r0=s.sqrt(sign*2);r1=s.sqrt(sign*3)
    for e0,e1 in itertools.product([-1,1],repeat=2):
        roots=[e0*r0,e0*r0,e1*r1]
        F=s.diag(*[s.prod(roots[i] for i in range(3) if (b>>i)&1) for b in ev])
        hodge &= s.simplify(F*J1-J0*F)==s.zeros(4)
        corrected=roots[0]*F.inv()*E0*F
        conjugation &= s.simplify(corrected-E([v[i]/roots[i] for i in range(3)],q1))==s.zeros(4)
        total+=(e0*r0+e1*r1)*corrected/4
    check(f'all signed roots preserve normalized circle sign={sign}',hodge)
    check(f'all parity-corrected Clifford conjugations sign={sign}',conjugation)
    check(f'exact signed average sign={sign}',s.simplify(total-target)==s.zeros(4))
    if sign==-1:
        F=s.diag(1,-2,-s.sqrt(6),-s.sqrt(6))
        unsignedJ=left({3:s.Rational(1,2)},q1)
        check('opposite sign without epsilon in J fails',F*unsignedJ-J0*F!=s.zeros(4),'negative_control')

here=Path(__file__).resolve()
payload={'utc':datetime.now(timezone.utc).isoformat(),
 'phase':'Post-comparison completion after reading all source proof bodies and then the fresh C attempt. Not part of either first freeze.',
 'model':'Inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed',
 'code_sha256':hashlib.sha256(here.read_bytes()).hexdigest(),
 'scope':'Exact exterior and Clifford identities. The rank3 Hodge-circle model has an algebraic(1,1)line; it is not asserted to be a geometric transcendental K3 example. Earlier unequal rank2 positive-form control was an algebra identity only, not a rank2 Hodge-polarization model.',
 'positive_count':sum(c['kind']=='positive' for c in checks),
 'negative_control_count':sum(c['kind']=='negative_control' for c in checks),
 'all_passed':all(c['passed'] for c in checks),'checks':checks}
out=here.parent.parent/'records'/'CH03_CONDITIONAL_KS_POSTCOMPARISON_CONTROLS.json'
out.write_text(json.dumps(payload,indent=2)+'\n')
print(json.dumps({k:payload[k] for k in ['positive_count','negative_control_count','all_passed','code_sha256']}))
