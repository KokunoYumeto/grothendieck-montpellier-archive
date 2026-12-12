#!/usr/bin/env python3
# GPT-6 Astra (OpenAI), ChatGPT Pro mode.
# Independent exhaustive enumeration of directed, connected categories with at most seven morphisms.
import itertools as it,json,math,time,copy
from pathlib import Path
import numpy as np
D=Path(__file__).parent
P=101

def rank_mod(matrix):
 a=np.asarray(matrix,dtype=np.int64).copy()%P
 if a.ndim!=2:return 0
 rows,cols=a.shape;r=0
 for c in range(cols):
  piv=np.flatnonzero(a[r:,c])
  if not len(piv):continue
  q=r+int(piv[0]);a[[r,q]]=a[[q,r]]
  a[r]=(a[r]*pow(int(a[r,c]),-1,P))%P
  if r+1<rows:
   ii=np.flatnonzero(a[r+1:,c])+r+1
   if len(ii):a[ii]=(a[ii]-a[ii,c,None]*a[r,None,:])%P
  r+=1
  if r==rows:break
 return r

def rank_mod_scalar(matrix):
 a=[[int(x)%P for x in row] for row in matrix.tolist()]
 rows=len(a);cols=matrix.shape[1];r=0
 for c in range(cols):
  q=next((i for i in range(r,rows) if a[i][c]),None)
  if q is None:continue
  a[r],a[q]=a[q],a[r]
  inv=pow(a[r][c],P-2,P)
  a[r]=[(x*inv)%P for x in a[r]]
  for i in range(r+1,rows):
   z=a[i][c]
   if z:a[i]=[(x-z*y)%P for x,y in zip(a[i],a[r])]
  r+=1
  if r==rows:break
 return r

def local_monoids(n):
 perms=[(0,)+p for p in it.permutations(range(1,n))]
 result={}
 for vals in it.product(range(n),repeat=(n-1)**2):
  m=[[None]*n for _ in range(n)]
  for a in range(n):m[a][0]=m[0][a]=a
  for (a,b),c in zip(it.product(range(1,n),repeat=2),vals):m[a][b]=c
  if any(m[m[a][b]][c]!=m[a][m[b][c]] for a,b,c in it.product(range(1,n),repeat=3)):continue
  keys=[]
  for p in perms:
   pinv=[p.index(a) for a in range(n)]
   keys.append(tuple(pinv[m[p[a]][p[b]]] for a,b in it.product(range(n),repeat=2)))
  key=min(keys)
  if key not in result:result[key]=[list(key[n*a:n*a+n]) for a in range(n)]
 return list(result.values())

def comps(total,slots):
 if slots==1:
  yield(total,);return
 for x in range(total+1):
  for tail in comps(total-x,slots-1):yield(x,)+tail

def connected(k,counts):
 reached={0}
 while True:
  nxt=reached|{j for (i,j),v in counts.items() if i in reached and v}|{i for (i,j),v in counts.items() if j in reached and v}
  if nxt==reached:return len(nxt)==k
  reached=nxt

def homology23(k,s,t,m):
 N=len(m)
 non=[a for a in range(N) if a>=k]
 chains={0:[(a,) for a in range(k)],1:[(a,) for a in non]}
 for n in range(2,5):chains[n]=[seq+(a,) for seq in chains[n-1] for a in non if t[seq[-1]]==s[a]]
 ranks={};boundaries={}
 for n in [2,3,4]:
  index={x:i for i,x in enumerate(chains[n-1])}
  mat=np.zeros((len(index),len(chains[n])),dtype=np.int64)
  for col,seq in enumerate(chains[n]):
   faces=[(seq[1:],1),(seq[:-1],(-1)**n)]
   for i in range(1,n):
    z=m[seq[i]][seq[i-1]]
    if z<k:continue
    faces.append((seq[:i-1]+(z,)+seq[i+1:],(-1)**i))
   for face,sgn in faces:mat[index[face],col]+=sgn
  ranks[n]=rank_mod(mat)
  assert ranks[n]==rank_mod_scalar(mat),(n,mat.tolist())
  boundaries[n]=mat
 for n in [3,4]:assert not np.any(boundaries[n-1]@boundaries[n])
 return (len(chains[2])-ranks[2]-ranks[3],len(chains[3])-ranks[3]-ranks[4]), [len(chains[n]) for n in range(1,5)]

start=time.time();locals={n:local_monoids(n) for n in range(1,5)}
print('local monoids', {n:len(v) for n,v in locals.items()},flush=True)
counts_by_N_k={};bad=[];nonzero3=[];digest=__import__('hashlib').sha256()
for N,k in [(N,k) for N in range(3,8) for k in range(2,(N+1)//2+1)]:
 stats={'connected_type_matrices':0,'terminal_or_initial_types_skipped':0,'local_assignments':0,'cross_product_assignments':0,'associative_labeled_over_local_isotypes':0,'homology_checks':0,'H2_H3_histogram':{}}
 cells=[(i,j) for i in range(k) for j in range(i,k)]
 for extras in comps(N-k,len(cells)):
  nums={ij:x+int(ij[0]==ij[1]) for ij,x in zip(cells,extras)}
  if not connected(k,nums):continue
  # If a composite has no possible target, no category realizes this matrix.
  if any(nums[(i,j)] and nums[(j,l)] and not nums[(i,l)] for i in range(k) for j in range(i+1,k) for l in range(j+1,k)):continue
  stats['connected_type_matrices']+=1
  if any(all(nums.get((i,j),0)==1 for i in range(k)) for j in range(k)) or any(all(nums.get((i,j),0)==1 for j in range(k)) for i in range(k)):
   stats['terminal_or_initial_types_skipped']+=1;continue
  sizes=[nums[(i,i)] for i in range(k)]
  assert max(sizes)<=4,(k,nums)
  hom={(i,i):[i] for i in range(k)};s=list(range(k));t=list(range(k))
  for (i,j),num in nums.items():
   hom.setdefault((i,j),[])
   for _ in range(num-int(i==j)):
    hom[(i,j)].append(len(s));s.append(i);t.append(j)
  assert len(s)==N
  local_options=[locals[n] for n in sizes]
  triples=[(a,b,c) for a,b,c in it.product(range(k,N),repeat=3) if s[a]==t[b] and s[b]==t[c]]
  for ls in it.product(*local_options):
   stats['local_assignments']+=1
   m=[[-1]*N for _ in range(N)]
   for a in range(N):m[t[a]][a]=m[a][s[a]]=a
   for i,lm in enumerate(ls):
    hs=hom[(i,i)]
    for a,b in it.product(range(len(hs)),repeat=2):m[hs[a]][hs[b]]=hs[lm[a][b]]
   variables=[]
   for a,b in it.product(range(k,N),repeat=2):
    if s[a]!=t[b] or m[a][b]!=-1:continue
    out=hom[(s[b],t[a])]
    if len(out)==1:m[a][b]=out[0]
    else:variables.append((a,b,out))
   for vals in it.product(*(v[2] for v in variables)):
    stats['cross_product_assignments']+=1
    for (a,b,_),v in zip(variables,vals):m[a][b]=v
    if any(m[m[a][b]][c]!=m[a][m[b][c]] for a,b,c in triples):continue
    stats['associative_labeled_over_local_isotypes']+=1
    (h2,h3),dims=homology23(k,s,t,m)
    stats['homology_checks']+=1
    statkey=str(h2)+','+str(h3)
    stats['H2_H3_histogram'][statkey]=stats['H2_H3_histogram'].get(statkey,0)+1
    digest.update(json.dumps([N,k,s,t,m,h2,h3],separators=(',',':')).encode());digest.update(b'\n')
    if h3:nonzero3.append({'N':N,'k':k,'source':s,'target':t,'multiplication':copy.deepcopy(m),'H2_mod101':h2,'H3_mod101':h3,'chain_dimensions':dims})
    if h2==0 and h3==1:bad.append({'N':N,'k':k,'source':s,'target':t,'multiplication':copy.deepcopy(m),'H2_mod101':h2,'H3_mod101':h3})
 counts_by_N_k[str(N)+','+str(k)]=stats
 print('completed N,k',N,k,stats,'elapsed',round(time.time()-start,3),flush=True)
result={'attribution':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','scope':'All connected categories with at most seven morphisms, at least two objects, and no morphisms in both directions between distinct objects, up to topological ordering of objects and independent isomorphisms of endomorphism monoids. Categories with an initial or terminal object are omitted as contractible. Cyclic strongly connected cases require the separate mathematical proof.','coefficient_prime':P,'checks':{'all_boundary_squares_zero_over_integers':True,'all_ranks_agree_vector_and_scalar_elimination':True},'local_monoid_isomorphism_counts':{str(n):len(v) for n,v in locals.items()},'by_morphism_and_object_count':counts_by_N_k,'sphere_homology_survivors':bad,'nonzero_H3_cases':nonzero3,'complete_result_stream_sha256':digest.hexdigest(),'elapsed_seconds':time.time()-start}
(D/'multiobject_results.json').write_text(json.dumps(result,indent=2)+'\n')
print('SPHERE HOMOLOGY SURVIVORS',len(bad),'NONZERO H3 CASES',len(nonzero3),'stream SHA256',result['complete_result_stream_sha256'],flush=True)
