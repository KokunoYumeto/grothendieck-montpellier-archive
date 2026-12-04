#!/usr/bin/env python3
"""Exact remaining source checks for unit 113, independent of author code.

Optional original-paper checks require the externally stored originals.
No original source text is copied into this certificate or its report.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXT = ROOT / 'external_sources/quadratic/113'
rows = []

def check(name, value, **details):
    assert value, (name, details)
    rows.append(dict(check=name, status='PASS', **details))

# Three displayed conjugation entries, with n=q*r and det(W)=q.
q,r,A,B,C,E,a,beta,gamma,d,h=s.symbols('q r A B C E a beta gamma d h')
n=q*r
W=s.Matrix([[q*A,B],[n*C,q*E]])
x=s.Matrix([[a,h*beta],[h*n*gamma,d]])
y=W*x*W.adjugate()/q
want=[A*B*(d-a)+h*(q*A*A*beta-r*B*B*gamma),
      n*C*E*(a-d)+h*n*(q*E*E*gamma-r*C*C*beta),
      d+r*B*C*(d-a)+h*n*(A*C*beta-B*E*gamma)]
constraint=q*A*E-r*B*C-1
for (i,j),v in zip([(0,1),(1,0),(1,1)],want):
    rem=s.rem(s.Poly(s.expand(y[i,j]-v),A),s.Poly(constraint,A)).as_expr()
    check('conjugation entry '+str((i+1,j+1)),s.simplify(rem)==0)

# The coarse matrix shape does not guarantee subgroup preservation.
S=s.Matrix([[1,s.Rational(1,2)],[0,1]])
U=s.Matrix([[1,0],[8,1]])
Z=S*U*S.inv()
check('level-eight necessary shape is not sufficient',
      Z==s.Matrix([[5,-2],[8,-3]]) and int(Z[1,1])%8 not in [1,7])

# Local order stability: all entries, before taking their valuations.
t,u,P,J=s.symbols('t u P J',nonzero=True)
G=s.Matrix([[t,u],[0,1]])
E12=s.Matrix([[0,1],[0,0]])
E21=s.Matrix([[0,0],[1,0]])
E22=s.Matrix([[0,0],[0,1]])
for name,Q,V in [
 ('upper',E12,s.Matrix([[0,1/t],[0,0]])),
 ('lower',P*E21,s.Matrix([[-P*u,-P*u*u/t],[P*t,P*u]])),
 ('diagonal',J*E22,s.Matrix([[0,-J*u/t],[0,J]]))]:
    check('local stable-lattice generator '+name,G.inv()*Q*G==V)
for nu in range(0,12):
    for j in range(0,nu+1):
        k=min(j,nu//2)
        for F in range(-2,nu+3):
            for i in range(1,nu+3):
                # t=p^(i-F), u is a unit times p^(-F).
                vals=[F-i,nu-F,nu-F-i,nu+i-F,j-i,j]
                criterion=0<=F<=nu and i<=min(j,F,nu-F)
                assert (min(vals)>=0)==criterion
check('tree inequalities from every matrix entry',True,
      ranges='0<=nu<=11, 0<=j<=nu, -2<=F<=nu+2, 1<=i<=nu+2')

for p in [3,5,7,11,13]:
    unrestricted=lambda x: 1 if x==0 else p**(x-1)*(p+1)
    assert unrestricted(1)-1==p
    assert unrestricted(2)-unrestricted(1)==p*p-1
    assert unrestricted(2)==p*(p+1)
check('inert exact-conductor examples',True,primes=[3,5,7,11,13])

# Exact label extraction is an audit of two tables, not a reconstruction
# of the authors' modular-curve or automorphism algorithms.
label=re.compile(r'\b\d+\.\d+\.\d+\.[a-z]+\.\d+\b')
tables={}
available=all((EXT/f).exists() for f in
              ['DLM2026.txt','DLM2026_v2.txt','DLM2026_v2_source/main.tex'])
if available:
    for version,fn in [('v1','DLM2026.txt'),('v2','DLM2026_v2.txt')]:
        text=(EXT/fn).read_text()
        start=text.index('Table 4: Curves with many modular automorphisms')
        cut=text.index('In Table 5 we list',start)
        for number,part in [(4,text[start:cut]),(5,text[cut:])]:
            values=label.findall(part)
            tables[(version,number)]=set(values)
            check(f'DLM {version} Table {number} unique labels',
                  len(values)==len(set(values)),count=len(values),
                  genus_counts=dict(sorted(Counter(int(x.split('.')[2]) for x in values).items())))
    check('DLM Table 4 unchanged and contains 977 labels',
          tables['v1',4]==tables['v2',4] and len(tables['v2',4])==977)
    check('DLM current exceptional-table revision',
          len(tables['v1',5])==286 and len(tables['v2',5])==139
          and tables['v2',5]<tables['v1',5]
          and len(tables['v1',5]-tables['v2',5])==147,
          old=286,current=139,removed=147,added=0)
    check('DLM Example 5.4 labels removed from current census',
          all(z in tables['v1',5] and z not in tables['v2',5]
              for z in ['32.48.2.b.1','32.48.2.b.2']))
    tex=(EXT/'DLM2026_v2_source/main.tex').read_text()
    tex=re.sub(r'(?<!\\)%[^\n]*','',tex)
    for number,loc in [(4,'tab: many modaut'),(5,'tab: non-modular aut')]:
        start=tex.index('\\label{'+loc+'}')
        end=tex.index('\\end{longtable}',start)
        values=label.findall(tex[start:end])
        check(f'DLM current Table {number} PDF versus author TeX',
              len(values)==len(set(values)) and set(values)==tables['v2',number],
              count=len(values),comments_excluded=True)
    hashes={fn:hashlib.sha256((EXT/fn).read_bytes()).hexdigest()
            for fn in ['DLM2026.pdf','DLM2026_v2.pdf','DLM2026_v2_source/main.tex']}
else:
    hashes={}

out=dict(status='PASS',checks=len(rows),records=rows,
         optional_original_tables_available=available,original_hashes=hashes)
(HERE/'113_quadratic_source_certificates.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ['records','original_hashes']},indent=2))
