#!/usr/bin/env python3
"""Finite Schur dimensions and explicit elliptic automorphism controls."""
from pathlib import Path
from fractions import Fraction
from math import comb
import sympy as sp
import json,datetime,hashlib
R=Path(__file__).resolve().parents[1]
checks=[]
def check(name,condition,kind='positive',**detail):
 assert condition,name
 checks.append(dict(name=name,kind=kind,passed=True,**detail))
def parts(n,top=None):
 if n==0:yield ();return
 for x in range(min(n,top if top is not None else n),1-1,-1):
  for y in parts(n-x,x):yield (x,)+y
def transpose(p):return tuple(sum(x>=i for x in p) for i in range(1,max(p,default=0)+1))
def schur_even(p,dimension):
 ans=Fraction(1)
 for i,row in enumerate(p):
  for j in range(row):
   hook=row-j+sum(p[k]>j for k in range(i+1,len(p)))
   ans*=Fraction(dimension+j-i,hook)
 return int(ans)
def schur_odd2(p):return schur_even(transpose(p),2)
for n in range(9):
 count=sum(schur_odd2(p)*schur_odd2(transpose(p)) for p in parts(n))
 check('Schur-Cauchy exterior dimension '+str(n),count==(comb(4,n) if n<=4 else 0),value=count)
fits5=[p for p in parts(5) if max(p,default=0)<=2 and len(p)<=2]
fits4=[p for p in parts(4) if max(p,default=0)<=2 and len(p)<=2]
check('no five-box shape fits2x2',fits5==[])
check('four-box boundary shape survives',fits4==[(2,2)] and schur_odd2((2,2))==1)
wrong=sum(schur_odd2(p)**2 for p in parts(3))
check('omitting transpose changes exterior dimension',wrong!=comb(4,3),'negative',wrong_value=wrong,correct_value=comb(4,3))
x,y,z=sp.symbols('x y z');F=y*y*z-x*x*x+x*z*z
phi=lambda a:tuple(sp.expand(t.subs({x:-x,y:sp.I*y,z:z},simultaneous=True)) for t in a)
a=(x,y,z);a1=phi(a);a2=phi(a1);a4=phi(phi(a2))
check('order4 automorphism preserves cubic zero locus',sp.expand(F.subs({x:-x,y:sp.I*y,z:z},simultaneous=True))==-F)
check('fourth power identity',a4==a)
check('second power is inversion not identity',a2==(x,-y,z) and a2!=a,'negative')
check('origin fixed',tuple(t.subs({x:0,y:1,z:0}) for t in a1)==(0,sp.I,0))
betti=[1,4,6,4,1];even=[a if i%2==0 else 0 for i,a in enumerate(betti)];even[2]+=16
check('Kummer Betti decomposition',even==[1,0,22,0,1] and sum(even)==24)
check('nonisogenous Kummer transcendental rank',22-(2+16)==4)
check('quartic and narrow cutoff distinction',2*(22-1+1)==44 and 2*(22-1)+1==43 and 2*22+1==45)
res={'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'positive_count':sum(x['kind']=='positive' for x in checks),'negative_count':sum(x['kind']=='negative' for x in checks),'all_passed':True,'checks':checks,'scope':'Exact finite representation-dimension, polynomial-automorphism and integer controls. They do not compute a Chow group or prove general motivic nilpotence.'}
(R/'records/CH03_KUMMER_EXACT_CONTROLS.json').write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({k:v for k,v in res.items() if k!='checks'},indent=2))
