"""New post-loss matrix control; no identity with the lost 15:09 or 15:18 code."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1]
R=A/'records/C5_root/cubic_matrix_recovered_v2'
N=7
I=tuple(tuple(int(i==j) for j in range(N)) for i in range(N))
def mul(a,b):
 return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(i,j+1)) if j>=i else 0 for j in range(N)) for i in range(N))
def inv(a):
 b=[list(r) for r in I]
 for i in range(N-1,-1,-1):
  assert a[i][i]==1
  for j in range(i+1,N):b[i][j]=-sum(a[i][k]*b[k][j] for k in range(i+1,j+1))
 return tuple(tuple(r) for r in b)
def cat(*parts):
 out=[]
 for p in parts:
  for a in p:
   if out and out[-1]==-a:out.pop()
   else:out.append(a)
 return tuple(out)
def reverse(w):return tuple(-i for i in reversed(w))
def com(p,q):return cat(p,q,reverse(p),reverse(q))
def pure(i,j):
 prefix=tuple(range(j-1,i,-1));return cat(prefix,(i,i),reverse(prefix))
def words(p,q):
 c=com(p,q);d=com(p,c);e=com(q,c)
 u=com(p,d);v=com(q,d);w=com(q,e)
 return [com(p,u),com(q,u),com(q,v),com(q,w),com(c,d),com(c,e)]
def matrices(target):
 out=[]
 for a in range(1,5):
  m=[list(r) for r in I]
  for k,b in enumerate(target):
   if b==a:m[k][k+1]=1
  out.append(tuple(tuple(r) for r in m))
 return tuple(out)
def action(word,mats):
 mats=list(mats)
 for token in word:
  i=abs(token)-1;a,b=mats[i:i+2]
  if token>0:mats[i],mats[i+1]=mul(mul(a,b),inv(a)),a
  else:mats[i],mats[i+1]=b,mul(mul(inv(b),a),b)
 return tuple(mats)
def coefficient(word,target):return action(word,matrices(target))[0][0][N-1]
x12,x13,x23,x24,x34=(pure(i,j) for i,j in [(1,2),(1,3),(2,3),(2,4),(3,4)])
pairs=[(x12,cat(x23,x24)),(cat(x13,x23),x34),(x23,x34),(cat(x12,x13),cat(x24,x34)),(x12,x23)]
signs=[1,1,-1,-1,-1]
targets=[(1,1,1,2,4,3),(1,1,2,1,3,4)]
expected=[
 [[0,1,0,0,0,0],[-1,0,0,0,0,0],[0,0,0,0,0,0],[2,-2,0,0,2,0],[0,0,0,0,0,0]],
 [[0,0,0,0,-1,0],[-1,0,0,0,0,0],[0,0,0,0,0,0],[7,-3,0,0,1,0],[0,0,0,0,0,0]]]
def main():
 assert not R.exists()
 start=datetime.now(timezone.utc).isoformat();checks=0
 for target in targets:
  mats=matrices(target)
  for m in mats:assert mul(m,inv(m))==I and mul(inv(m),m)==I;checks+=1
  for i in [1,2,3]:
   assert action((i,-i),mats)==mats;checks+=1
   assert action((-i,i),mats)==mats;checks+=1
  for i in [1,2]:
   assert action((i,i+1,i),mats)==action((i+1,i,i+1),mats);checks+=1
  assert action((1,3),mats)==action((3,1),mats);checks+=1
 observed=[]
 for ti,target in enumerate(targets):
  table=[]
  for j,(p,q) in enumerate(pairs):
   row=[]
   for k,e in enumerate(words(p,q)):
    value=signs[j]*coefficient(e,target)
    assert value==expected[ti][j][k],(ti,j,k,value,expected[ti][j][k])
    checks+=1;row.append(value)
   table.append(row)
  observed.append(table)
 sums=[[sum(t[j][i] for j in range(5)) for i in range(6)] for t in observed]
 assert sums==[[1,-1,0,0,2,0],[6,-3,0,0,0,0]];checks+=1
 assert [(sums[0][i]+sums[1][i])%2 for i in range(6)]==[1,0,0,0,0,0];checks+=1
 negative=[]
 mutant=[sum((-observed[0][j][i]) if j==3 else observed[0][j][i] for j in range(5)) for i in range(6)]
 assert mutant!=sums[0];negative.append({'mutation':'drop fourth-factor negative sign','rejected':True,'sum':mutant})
 wrong=coefficient(reverse(words(*pairs[1])[0]),targets[0])
 assert wrong!=expected[0][1][0];negative.append({'mutation':'invert weight-five commutator','rejected':True,'coefficient':wrong})
 wrong=coefficient(words(*pairs[0])[4],targets[0])
 assert wrong!=expected[1][0][4];negative.append({'mutation':'swap selected Magnus word','rejected':True,'coefficient':wrong})
 result={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; root',
 'started_utc':start,'completed_utc':datetime.now(timezone.utc).isoformat(),
 'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'assertions':checks,'negative_controls':negative,'signed_tables':observed,'sums':sums,
 'arithmetic':'Exact integers in unitriangular 7 by 7 matrices, under actual Artin generator words and inverses.',
 'historical_scope':'New control after loss; no claim to recover historical code or to add an independent theorem reconstruction.',
 'mathematical_scope':'Sixty signed coefficient identities, elementary action laws and two parity readouts. Finite tests do not prove the universal GT conclusion.'}
 R.mkdir(parents=True);(R/'EXECUTION.json').write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps({k:v for k,v in result.items() if k!='signed_tables'},indent=2))
if __name__=='__main__':main()

