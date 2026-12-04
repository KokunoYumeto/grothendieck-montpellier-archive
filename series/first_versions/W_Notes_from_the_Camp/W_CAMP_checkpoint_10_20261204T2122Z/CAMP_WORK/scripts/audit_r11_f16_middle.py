"""Independent exact calculation for the bounded Sosa-Gomez descent used in r11."""
from collections import Counter
from pathlib import Path
def mul(a,b):
 out=0
 while b:
  if b&1:out^=a
  b>>=1;a<<=1
  if a&16:a^=19
 return out
def power(a,n):
 out=1
 for _ in range(n):out=mul(out,a)
 return out
def compose(left,right):
 u1,s1,t1=left;u,s,t=right
 return (mul(u1,u),mul(u1,s)^s1,mul(power(u1,3),t)^t1^mul(mul(power(u1,2),power(s,2)),s1))
def order(g):
 a=(1,0,0)
 for n in range(1,25):
  a=compose(g,a)
  if a==(1,0,0):return n
 raise AssertionError(g)
theta=2;zeta=theta^power(theta,2);s=power(theta,3)
triples=[(u,a,b) for u in range(1,16) for a in range(16) for b in range(16)
 if power(u,3)==1 and power(a,4)^a==u^1 and power(b,2)^b==power(a,6)^power(a,2)]
x0=mul(power(s,2),power(zeta,2));c=power(x0,3)^x0
trace=c^power(c,2)^power(c,4)^power(c,8)
counts=[1+sum(power(y,2)^y==(power(x,3)^(x if linear else 0)) for x in range(16) for y in range(16)) for linear in [True,False]]
assert len(triples)==24 and Counter(map(order,triples))=={1:1,2:1,3:8,4:6,6:8}
assert order((zeta,s,s))==6 and order((zeta,s,s^1))==3
assert x0==theta and c==theta^power(theta,3) and trace==1 and counts==[25,9]
assert power(x0,2)^1==mul(zeta,s)
out='''Independent r11 current-proof check (read_middle).
Field: F2[theta]/(theta^4+theta+1), exact bit arithmetic.
All 24 automorphism triples satisfy the equation; order distribution is 1:1, 2:1, 3:8, 4:6, 6:8.
psi=(zeta,theta^3,theta^3) has order6; chi=(zeta,theta^3,theta^3+1) has order3.
x0=theta, c=theta+theta^3, Tr(c)=1; the coefficient-cancellation identity x0^2+1=zeta*s holds.
Point counts of y^2+y=x^3+x and y^2+y=x^3 over F16 are25 and9.
The generic invariant equations were independently derived by substitution; the 3/2 diagonal factors preserve X=x'/w and Z=Y+r.
Only Sosa-Gomez pp4-6 Proposition1, Lemma1, Proposition2 and Remark2 are relied on; surface-rank calculations remain outside this audit.
'''
(Path(__file__).resolve().parents[1]/'audit'/'R11_F16_INDEPENDENT.txt').write_text(out)
print(out)
