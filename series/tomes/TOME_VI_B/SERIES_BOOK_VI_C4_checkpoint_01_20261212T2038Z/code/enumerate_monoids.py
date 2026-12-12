#!/usr/bin/env python3
# GPT-6 Astra (OpenAI), ChatGPT Pro mode.
# Independently derived enumeration of rectangular-minimal-ideal extensions.
import itertools, json, hashlib, datetime
from pathlib import Path
D=Path(__file__).parent
T=list(itertools.product(range(2),repeat=2))
I=lambda i,j:1+2*i+j
perms=[]
for rp,cp,xp in itertools.product(itertools.permutations(range(2)), repeat=3):
 p=[0]+[I(rp[i],cp[j]) for i in range(2) for j in range(2)]+[5+xp[0],5+xp[1]]
 perms.append(p)
def key(m):
 return min(tuple(m[p[a]][p[b]] for a in range(7) for b in range(7)) if p==list(range(7)) else tuple(p.index(m[p[a]][p[b]]) for a in range(7) for b in range(7)) for p in perms)
def sign(f):return f[1]-f[0]
counts={'action_assignments':0,'product_assignments':0,'associative_labeled':0,'H2_zero_labeled':0,'sphere_labeled':0}
classes=set();sphere={};hist={}
for fs,gs,ft,gt in itertools.product(T,repeat=4):
 counts['action_assignments']+=1
 m=[[None]*7 for _ in range(7)]
 for a in range(7):m[0][a]=m[a][0]=a
 for i,j,k,l in itertools.product(range(2),repeat=4):m[I(i,j)][I(k,l)]=I(i,l)
 for x,f,g in [(5,fs,gs),(6,ft,gt)]:
  for i,j in itertools.product(range(2),repeat=2):m[x][I(i,j)]=I(f[i],j);m[I(i,j)][x]=I(i,g[j])
 # Associativity with an ideal factor says the two transformation actions compose.
 fl=[(0,1),(0,0),(0,0),(1,1),(1,1),fs,ft]
 gr=[(0,1),(0,0),(1,1),(0,0),(1,1),gs,gt]
 choices=[]
 for a,b in [(5,5),(5,6),(6,5),(6,6)]:
  lf=tuple(fl[a][fl[b][i]] for i in range(2));rg=tuple(gr[b][gr[a][j]] for j in range(2))
  choices.append([c for c in range(7) if fl[c]==lf and gr[c]==rg])
 for products in itertools.product(*choices):
  counts['product_assignments']+=1
  for (a,b),c in zip([(5,5),(5,6),(6,5),(6,6)],products):m[a][b]=c
  # The action test settled triples involving the ideal; verify every triple as an independent guard.
  if any(m[m[a][b]][c]!=m[a][m[b][c]] for a,b,c in itertools.product(range(7),repeat=3)):continue
  counts['associative_labeled']+=1
  k=key(m);classes.add(k)
  chi=[1,sign(fs),sign(ft)];psi=[1,sign(gs),sign(gt)]
  delta=[psi[i]-chi[i] for i in [1,2]]
  from math import gcd
  h2=gcd(abs(delta[0]),abs(delta[1]))
  hist[str(h2)]=hist.get(str(h2),0)+1
  if h2!=1:continue
  counts['H2_zero_labeled']+=1
  # Coordinates of (x-chi(x))(y-chi(y)) in augmentation-ideal basis.
  d2=[]
  for a,b in itertools.product(range(2),repeat=2):
   z=m[5+a][5+b]
   coeff=[int(z==5),int(z==6)]
   coeff[b]-=chi[1+a]
   coeff[a]-=chi[1+b]
   out=[delta[a]*int(j==b)-coeff[j] for j in range(2)]
   d2.append(out)
  if any(any(col) for col in d2):continue
  counts['sphere_labeled']+=1
  sphere[k]={'table':[list(k[7*i:7*i+7]) for i in range(7)]}
counts['associative_isomorphism_classes']=len(classes)
counts['sphere_isomorphism_classes']=len(sphere)
result={'attribution':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','scope':'All seven-element monoids whose minimal ideal is the fixed 2 by 2 rectangular band; no multiobject categories are enumerated here.','counts':counts,'H2_gcd_histogram_labeled':hist,'sphere_classes':[sphere[k] for k in sorted(sphere)]}
(D/'monoid_results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
