"""Direct check from a four-corner boundary. No other finite code imported."""
from pathlib import Path
from collections import Counter
from hashlib import sha256
import datetime,json
D=Path(__file__).resolve().parents[1]/'records/root_hopf_check'
p=D/'witness56.txt'
assert sha256(p.read_bytes()).hexdigest()=='1f0599594b5168d59d9c15d7cb10f453c5712742b7bd3a499751c4d78f28dd51'
def mul(x,y):return y if x==4 else x if y==4 else (x//2)*2+y%2
def c(x,y):return 0 if 4 in (x,y) else (x%2)*(y//2)
LS=[0,0,2,0,2,0,2];RS=[0,1]
def coord(word):
 assert sorted(word)==list('LLLLLLLRR')
 a=b=0
 out=[(0,0)]
 for letter in word:
  a+=int(letter=='L'); b+=int(letter=='R')
  out.append((a,b))
 return out
def unpack(line):
 n,w,v,i,j,x,k,e=line.split()
 return int(n),w,list(map(int,v)),int(i)-1,int(j)-1,int(x),int(k),int(e)
def diff(A,B):return {q:A[q]-B[q] for q in A.keys()|B.keys() if A[q]!=B[q]}
def step(a,b):
 u,v=a;w,z=b
 if w>u:return ('L',u,v),(-1)**u,LS[u]
 return ('R',u,v),(-1)**(v+1),RS[v]
def edges(w,v):
 g=coord(w);assert v[0]==4 and len(v)==len(g)
 out=Counter()
 for q,(u,y) in enumerate(zip(g,g[1:])):
  key,sgn,t=step(u,y)
  h,hp=(v[q],v[q+1]) if sgn==1 else (v[q+1],v[q])
  assert hp==(mul(h,t) if key[0]=='L' else mul(t,h))
  out[(key,h,hp)]+=sgn
 return out
data=list(map(unpack,p.read_text().splitlines()))
assert len(data)==56
terms=[];change=Counter()
for row,nextrow in zip(data,data[1:]+data[:1]):
 n,w,v,i,j,x,k,e=row;_,wn,vn,*_=nextrow
 g=coord(w);gn=coord(wn)
 q=g.index((i,j))
 assert gn[q]==(i,j) and w[:q]==wn[:q] and w[q+2:]==wn[q+2:]
 assert v[:q+1]==vn[:q+1] and v[q+2:]==vn[q+2:]
 assert {w[q:q+2],wn[q:q+2]}=={'LR','RL'}
 a,b=LS[i],RS[j];X=mul(x,a);Y=mul(b,x);Z=mul(Y,a)
 ls,rs=(-1)**i,(-1)**(j+1)
 corners={(i+int(ls<0),j+int(rs<0)):x,(i+int(ls>0),j+int(rs<0)):X,(i+int(ls<0),j+int(rs>0)):Y,(i+int(ls>0),j+int(rs>0)):Z}
 for path,lab in [(g,v),(gn,vn)]:
  assert all(corners[path[z]]==lab[z] for z in range(q,q+3))
 bd=Counter()
 for h,z,uv,f in [(x,Y,('R',i+int(ls<0),j),1),(X,Z,('R',i+int(ls>0),j),-1),(Y,Z,('L',i,j+int(rs>0)),1),(x,X,('L',i,j+int(rs<0)),-1)]:
  bd[(uv,h,z)]+=f*k
 assert diff(edges(w,v),edges(wn,vn))==dict(bd)
 change.update(bd);assert -k*c(b,x)*c(x,a)==e;terms.append(e)
assert not any(change.values()) and sum(terms)==1
ans=dict(verified=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=len(data),contributions=terms,nonzero=[i+1 for i,d in enumerate(terms) if d],value=sum(terms),basis='Actual path arrows agree outside the square by the two lifting uniqueness properties. Edge counters only verify local signs and labels, not faithfulness of the projection.',control='Changing the sign on the only nonzero row reverses the evaluation and breaks its local boundary identity.')
(D/'ROOT_WITNESS56.json').write_text(json.dumps(ans,indent=2)+'\n');print(ans)

