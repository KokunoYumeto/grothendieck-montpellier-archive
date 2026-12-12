#!/usr/bin/env python3
# GPT-6 Astra (OpenAI), ChatGPT Pro mode.
import json,itertools,numpy as np
from pathlib import Path
D=Path(__file__).parent

def rank(mat,p):
 a=mat.copy()%p;r=0
 for c in range(a.shape[1]):
  piv=np.flatnonzero(a[r:,c])
  if not len(piv):continue
  q=r+int(piv[0]);a[[r,q]]=a[[q,r]];a[r]=(a[r]*pow(int(a[r,c]),-1,p))%p
  ii=np.flatnonzero(a[r+1:,c])+r+1
  if len(ii):a[ii]=(a[ii]-a[ii,c,None]*a[r,None,:])%p
  r+=1
  if r==a.shape[0]:break
 return r

def matrices(case,maxn):
 k=case['k'];m=case['multiplication'];s=case['source'];t=case['target'];N=len(m)
 C={0:[(a,) for a in range(k)],1:[(a,) for a in range(k,N)]}
 for n in range(2,maxn+1):C[n]=[seq+(a,) for seq in C[n-1] for a in range(k,N) if t[seq[-1]]==s[a]]
 mats={}
 for n in range(1,maxn+1):
  ix={seq:i for i,seq in enumerate(C[n-1])};d=np.zeros((len(ix),len(C[n])),dtype=np.int64)
  for col,seq in enumerate(C[n]):
   if n==1:faces=[((t[seq[0]],),1),((s[seq[0]],),-1)]
   else:
    faces=[(seq[1:],1),(seq[:-1],(-1)**n)]
    for i in range(1,n):
     z=m[seq[i]][seq[i-1]]
     if z<k:continue
     faces.append((seq[:i-1]+(z,)+seq[i+1:],(-1)**i))
   for face,sgn in faces:d[ix[face],col]+=sgn
  mats[n]=d
 for n in range(2,maxn+1):assert not np.any(mats[n-1]@mats[n])
 return C,mats

if __name__=='__main__':
 results=[]
 for i,c in enumerate(json.loads((D/'multiobject_results.json').read_text())['nonzero_H3_cases']):
  C,mats=matrices(c,6);res={'case':i,'table':c,'dimensions':[len(C[n]) for n in range(7)],'homology':{}}
  for p in [2,3,101]:
   rr={n:rank(mats[n],p) for n in range(1,7)}
   res['homology'][str(p)]={'ranks':rr,'betti_0_to_5':[len(C[0])-rr[1]]+[len(C[n])-rr[n]-rr[n+1] for n in range(1,6)]}
  print({k:v for k,v in res.items() if k!='table'},flush=True);results.append(res)
 (D/'survivor_results.json').write_text(json.dumps(results,indent=2)+'\n')
