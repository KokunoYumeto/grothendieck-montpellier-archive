"""Exact arithmetic for the newly located literal Chapter 3 clauses."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
from dataclasses import dataclass
import sympy as sp

ROOT=Path(__file__).resolve().parents[1]
@dataclass(frozen=True)
class F:
    a:int=0
    b:int=0
    def __post_init__(self):
        object.__setattr__(self,'a',self.a%19)
        object.__setattr__(self,'b',self.b%19)
    def __add__(self,o):
        o=o if isinstance(o,F) else F(o)
        return F(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return F(-self.a,-self.b)
    def __sub__(self,o):return self+-o
    def __mul__(self,o):
        o=o if isinstance(o,F) else F(o)
        return F(self.a*o.a-self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def __pow__(self,n):
        if n<0:return self.inv()**(-n)
        r=F(1);v=self
        while n:
            if n&1:r=r*v
            v=v*v;n//=2
        return r
    def inv(self):
        assert self!=F()
        d=pow((self.a*self.a+self.b*self.b)%19,-1,19)
        return F(self.a*d,-self.b*d)
    def __truediv__(self,o):
        o=o if isinstance(o,F) else F(o)
        return self*o.inv()

def neg(p):return None if p is None else (p[0],-p[1])
def add(p,q):
    if p is None:return q
    if q is None:return p
    x,y=p;z,w=q
    if x==z and y==-w:return None
    s=(3*x*x+1)/(2*y) if p==q else (w-y)/(z-x)
    xx=s*s-x-z
    return xx,s*(x-xx)-y
def mul(n,p):
    if n<0:return mul(-n,neg(p))
    r=None
    while n:
        if n&1:r=add(r,p)
        p=add(p,p);n//=2
    return r
def on_curve(p):return p is None or p[1]*p[1]==p[0]**3+p[0]
def serial(p):return None if p is None else [[p[0].a,p[0].b],[p[1].a,p[1].b]]
def rational_serial(p):
    if p is None:return 'O'
    assert p[0].b==p[1].b==0
    return [p[0].a,p[1].a]

terms=[];total=None;checks=[]
for b in range(19):
    u=F(10,b);ep=u**180;p=(u**9,u**4)
    assert u+u**19==F(1) and ep in (F(1),F(-1)) and on_curve(p)
    v=p if ep==F(1) else neg(p)
    terms.append(v);total=add(total,v)
    checks.append({'b':b,'epsilon':1 if ep==F(1) else -1,'point':serial(p),'signed_point':serial(v)})
assert total==(F(17),F(16))
assert on_curve(total)
pair_table=[];partial=None
for b in range(10):
    c=terms[0] if b==0 else add(terms[b],terms[19-b])
    partial=add(partial,c)
    pair_table.append({'b':b,'contribution':rational_serial(c),'partial_sum':rational_serial(partial)})
assert partial==total
order=next(n for n in range(1,41) if mul(n,total) is None)
four=mul(4,total)
order4=next(n for n in range(1,41) if mul(n,four) is None)
assert (order,order4)==(10,5)
assert mul(5,total) is not None and four is not None

b,t=sp.symbols('beta t')
G=sp.Matrix([[b*b,b,b],[b,b*b,b],[b,b,b*b]])
assert sp.expand(G.charpoly(t).as_expr()-(t-b*(b+2))*(t-b*(b-1))**2)==0
gram_ranks={str(v):G.subs(b,v).rank() for v in [0,1,-2,2,-4]}
assert gram_ranks=={'0':0,'1':1,'-2':2,'2':3,'-4':3}
assert 6+12+gram_ranks['1']==19 and 6+12+gram_ranks['-2']==20 and 6+12+gram_ranks['2']==21
sequence=[(1,0),(0,2),(0,1),(0,0)]
assert all(sum(a)<=2**i for i,a in enumerate(sequence))
assert all(not all(sequence[j][c]<=sequence[i][c] for c in (0,1)) for i in range(len(sequence)) for j in range(i))
def counts(n,a,b):
    q=2*n;u=a-1;v=b;s=u+v
    m0=sum(s**m+(u-v)**m for m in range(1,q+1))//2
    m1=sum(s**m-(u-v)**m for m in range(1,q+1))//2
    o=m1+4*u*v;e=m0+2*(u*u+v*v)+2;j=2**o
    return {'M0':m0,'M1':m1,'E':e,'O':o,'J':j,'P':e+j}
projective_line=counts(1,2,0);elliptic=counts(1,2,2)
assert projective_line['P']==7 and elliptic['P']==16402
negative_controls={
    'three_matching_basis_fails_beta_1':G.subs(b,1).det()==0,
    'three_matching_basis_fails_genus_1':G.subs(b,-2).det()==0,
    'omit_odd_group_variables_changes_P':elliptic['E']+2**elliptic['M1']!=elliptic['P'],
    'claim_delta_order_5_fails':mul(5,total) is not None,
    'claim_four_delta_zero_fails':four is not None,
}
assert all(negative_controls.values())
out={'saved_utc':datetime.now(timezone.utc).isoformat(),'actor':'root, GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed','code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'Fermat':{'field':'F19[i], i^2=-1','terms':checks,'paired_table':pair_table,'delta':rational_serial(total),'order':order,'four_delta':rational_serial(four),'four_delta_order':order4},'Gram':{'eigenvalues':'beta(beta+2), beta(beta-1) twice','ranks':gram_ranks},'controlled_sequence':sequence,'counts':{'projective_line':projective_line,'elliptic':elliptic},'negative_controls':negative_controls,'limits':'Finite exact controls; not a computation of Chow groups or a replacement for the characteristic-zero non-torsion theorem. The general identities have separate proofs.'}
path=ROOT/'records/CH03_LITERAL_EXACT_CONTROLS.json'
assert not path.exists(), 'Preserve the first saved control output.'
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'paired_table':pair_table,'delta':rational_serial(total),'order':order,'four_delta':rational_serial(four),'four_delta_order':order4,'counts':out['counts'],'negative_controls':negative_controls},indent=2))
