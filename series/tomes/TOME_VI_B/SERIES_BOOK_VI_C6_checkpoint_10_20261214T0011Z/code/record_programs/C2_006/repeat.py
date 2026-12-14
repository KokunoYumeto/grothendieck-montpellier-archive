"""Independent implementation from the definitions. Python 3, stdlib only.
By GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), worker blind31, SERIES_BOOK_VI_C2, 2026-12-11.
Run python3 -B b/records/C2_006/repeat.py from the workspace root with input/006 present.
Inputs are hashed before use. Results are derived before loading either saved JSON.
"""
from base import *
from itertools import product,combinations,groupby
from collections import Counter
import platform, time
from functools import cache
start=time.monotonic()
def log(s):print(s,flush=True)
def checksource():
 rows=[]
 for h in Path('input/006/SHA256SUMS.txt').read_text().splitlines():
  gold,f=h.split(' *')
  p=Path('input/006')/f
  assert p.is_file() and sha(p)==gold
  rows.append(dict(file=f,bytes=p.stat().st_size,sha256=gold,lines=len(p.read_text().splitlines()),checked='yes'))
 assert len(rows)==7
 put('FILES.tsv',rows)
 log('verified all seven archived hashes')
def close(V,E):
 r=set(E)|{(v,v) for v in V}
 for k in V:
  r.update((i,j) for i in V for j in V if (i,k) in r and (k,j) in r)
 return r
def verts(w):return range(len(w)+1)
@cache
def interval(w):
 return close(verts(w),[(i,i+1) if sign=='+' else (i+1,i) for i,sign in enumerate(w)])
@cache
def maps(u,v):
 # finite functors preserving endpoints and numerical order
 P,Q=interval(u),interval(v)
 if not u:return [(0,)] if not v else []
 choices=((0,)+m+(len(v),) for m in product(verts(v),repeat=len(u)-1))
 return [a for a in choices if tuple(sorted(a))==a and all((a[i],a[j]) in Q for i,j in P)]
def hom(u,v):
 fs=maps(u,v)
 return fs,[(i,j) for i,f in enumerate(fs) for j,g in enumerate(fs) if all((a,b) in interval(v) for a,b in zip(f,g))]
def detail(u,v):
 f,a=hom(u,v)
 return dict(objects=f,arrows=a,object_count=len(f),arrow_count=len(a))
def opp(s):return s.translate(str.maketrans('+-','-+'))
def rev(s):return opp(s[::-1])
def push(nlinks):
 # two intervals with four tagged vertices, a single joint or both pairs of endpoints
 labels=range(4)
 rel=[(1,2)] if nlinks==1 else [(0,2),(1,3)]
 R=close(labels,rel+[(b,a) for a,b in rel])
 return len({min(j for j in labels if (i,j) in R) for i in labels})
def natural(u,f,g):
 # X=[1] is thin. Thus any square existing there commutes.
 X=interval('+')
 return all(all((k[i],k[j]) in X for i,j in interval(u)) for k in (f,g)) and f[0]==g[0] and f[-1]==g[-1] and all((a,b) in X for a,b in zip(f,g))
def slicecheck():
 T=dict(i0=(0,0),i1=(1,1),f=(0,1),g=(0,1))
 def comp(b,a):
  assert T[a][1]==T[b][0]
  if T[b][0]==T[b][1]: return a
  if T[a][0]==T[a][1]: return b
  raise AssertionError('no composable non-identity pair')
 obs=sorted(k for k in T if T[k][1]==1)
 arr=[(a,b,h) for a,b in product(obs,repeat=2) for h in T if T[h]==(T[a][0],T[b][0]) and comp(b,h)==a]
 def pred(V,E,x,y):return [i for i in V if (i,x) in E and (i,y) in E]
 return dict(T_arrows=T,T0_common_predecessor_for_0_1=pred([0,1],T.values(),0,1)[0],slice_objects=obs,slice_arrows=arr,common_predecessors_of_f_g=pred(obs,{(a,b) for a,b,_ in arr},'f','g'))
def run_c2():
 weights=[]
 for w in [(3,0,2),(1,1,1),()]:
  expanded=[i for i,n in enumerate(w) for _ in range(n)]
  weights.append(dict(weight=w,domain_size=len(w),total=len(expanded)))
 straight={u+':'+v:detail(u,v) for e in '+-' for u in [2*e] for v in [e,e*2]}
 n=straight['--:--']
 i=n['objects'].index(max(n['objects']))
 test=dict(initial=all((i,j) in n['arrows'] for j in range(n['object_count'])),final=all((j,i) in n['arrows'] for j in range(n['object_count'])))
 mt=[]
 for e,l,r in product('+-',range(1,6),[1,2]):
  f,a=hom(e+opp(e)*l+e,e*r)
  reference=straight[2*e+':'+e*r]
  assert all(len(set(t[1:-1]))==1 for t in f)
  assert [(t[0],t[1],t[-1]) for t in f]==reference['objects'] and a==reference['arrows']
  mt.append(dict(epsilon=e,ell=l,target_length=r,objects=len(f),arrows=len(a)))
 a,b=(0,0,0),(1,1,1)
 p,q=(0,1,0),(1,0,1)
 rt=dict(upper_constant_to_trip=natural('+-',a,p),lower_trip_to_constant=natural('-+',q,b),lower_printed_direction=natural('-+',b,q),printed_lower_endpoints_fixed=(q[0],q[-1])==(a[0],a[-1]))
 rc=dict(original_objects=len(maps('+','++')),correct_objects=len(maps(rev('+'),rev('++'))),swapped_objects=len(maps(rev('++'),rev('+'))))
 po=dict(one_point_gluing=push(1),two_point_gluing=push(2),concatenated_interval=len(verts('++')))
 X=[(0,0),(1,1),(0,1)]
 moves=list(dict.fromkeys(X+[(b,a) for a,b in X if a==b]))
 v=[0,1]
 ex=dict(same_underlying_component=(1,0) in close(v,X+[(b,a) for a,b in X]),admissible_edge_moves=moves,reverse_pair_reachable=(1,0) in close(v,moves))
 return dict(weight_totals=weights,reversal=rev('+-++-'),straight_cases=straight,negative_hurried_map=test,middle_block_cases=mt,round_trip_contractions=rt,reversal_covariance=rc,pushout_object_counts=po,slice_counterexample=slicecheck(),restricted_path_component_example=ex)
def extra_types():
 # Simultaneous positive/negative controls and independent checks of both contractions.
 W=[''.join(t) for n in range(5) for t in product('+-',repeat=n)]
 def runs(w):return ''.join(x for x,_ in groupby(w))
 num=arrows=edges=homotopies=cases=0
 for u,v in product(W,repeat=2):
  cases+=1
  f,E=hom(u,v);E=set(E)
  assert bool(f)==(not v or len(runs(u))>len(runs(v)) or (len(runs(u))==len(runs(v)) and u[0]==v[0]))
  rr,aa=hom(rev(u),rev(v))
  h=[rr.index(tuple(len(v)-x for x in t[::-1])) for t in f]
  assert len(rr)==len(f) and {(h[i],h[j]) for i,j in E}==set(aa)
  # Determine transition allocation from the letters themselves.
  alloc=[a for a in product(range(len(u)),repeat=len(v)) if a==tuple(sorted(a)) and ''.join(u[i] for i in a)==v]
  assert {tuple(sum(j<i for j in a) for i in verts(u)) for a in alloc}==set(f)
  num+=len(f);arrows+=len(E)
  for t in f:
   d=[j-i for i,j in zip(t,t[1:])]
   assert ''.join(a*k for a,k in zip(u,d))==v
   if v:assert v[-1]==(v[0] if len(runs(v))%2 else opp(v[0]))
   edges+=len(d)
   A=[];B=[]
   for k in verts(v):
    for a,b,L in [(f,[t]*len(f),A),([t]*len(f),f,B)]:
     op=[f.index(tuple(max(i,min(j,k)) for i,j in zip(x,y))) for x,y in zip(a,b)]
     assert all((op[i],op[j]) in E for i,j in E)
     if L:assert all((i,j) in E if v[k-1]=='+' else (j,i) in E for i,j in zip(L[-1],op))
     L.append(op)
   assert A[0]==list(range(len(f))) and B[0]==[f.index(t)]*len(f) and A[-1]==B[-1]
   homotopies+=1
  if u and v and u[0]==v[0]:
   b=len(v)-len(v.lstrip(v[0]))
   R=[f.index((0,)+tuple(max(b,j) for j in t[1:])) for t in f]
   assert all(R[R[i]]==R[i] and ((i,R[i]) in E if u[0]=='+' else (R[i],i) in E) for i in range(len(f)))
   assert all((R[i],R[j]) in E for i,j in E)
 # An unrestricted positive edge gives the internal non-marked transformation used at 4.147.
 assert natural('++',(0,0,1),(0,1,1)) and not natural('++',(0,1,1),(0,0,1))
 log(f'Additional signed-word checks through length 4. {cases} word pairs, {num} maps, {arrows} transformations, {edges} source edges counted with multiplicity, {homotopies} chosen-map contractions. Both orientations, degenerate and empty cases, allocation, reversal, marking countertest, first-run operator verified.')
def pairs():
 xs=range(8)
 sub=lambda x,y:x&y==x
 pairs=[(a,b) for a,b in product(xs,repeat=2) if sub(a,b)]
 trace=[]
 for (a,b),(c,d) in product(pairs,repeat=2):
  good=sub(a,c) and sub(b,d)
  wrong=sub(a,b) and sub(c,d)
  trace.append(dict(Xi=a,Yi=b,Xj=c,Yj=d,componentwise=int(good),literal=int(wrong)))
 put('PAIR_ORDER.tsv',trace)
 return dict(objects=len(pairs),comparisons=len(trace),correct_and_printed=sum(t['componentwise'] and t['literal'] for t in trace),printed_false_positives=sum(t['literal'] and not t['componentwise'] for t in trace))
def truth():
 names=['A','B','C','D','A0','B0','C0','D0','F']
 edges=[(j,j+1) for j in (0,1,2,4,5,6)]+[(j,j+4) for j in range(4)]+[(7,8)]
 table=[];valid=[]
 for x in product([0,1],repeat=len(names)):
  errors=['>'.join((names[i],names[j])) for i,j in edges if x[i]>x[j]]
  table.append(dict(**dict(zip(names,x)),failures=','.join(errors) or '-'))
  if not errors:valid.append(x)
 put('RECTANGLE.tsv',table)
 d=[x for x in valid if x[3] and not x[0]]
 assert d and any(x[-1]==0 for x in valid)
 log('Assignments satisfying graph and D but not A = '+str(len(d))+'. No localizer realization tested.')
 return dict(valid_assignments=len(valid),D_true_A_false_forces_F=all(x[-1] for x in d),all_false_corners_F_true_valid=(0,)*8+(1,) in valid)
def triangle():
 # P encoded by nonempty proper vertex masks, S by nonempty totally ordered sets in P.
 P=[1,3,2,6,4,5]
 sub=lambda a,b:a&b==a
 S=[s for l in range(1,len(P)+1) for s in map(frozenset,combinations(P,l)) if all(sub(a,b) or sub(b,a) for a,b in combinations(s,2))]
 # Place vertices of P and the adjacent edges of its cycle in induced cyclic order.
 cyclic=[s for i,p in enumerate(P) for s in (frozenset({p}),frozenset({p,P[(i+1)%len(P)]}))]
 assert set(S)==set(cyclic)
 S=cyclic
 def steps(m,n):
  result=[]
  for i,j in zip(m,m[1:]+m[:1]):
   val=(j-i)%n
   assert val in (0,1,n-1)
   result.append(-1 if val==n-1 else val)
  return result
 def deg(m,n):
  t=sum(steps(m,n));assert t%n==0
  return t//n
 assert deg([0,1,2,3,4,5],6)==1 and deg([5,4,3,2,1,0],6)==-1
 assert all(any({p}==s for s in S) for p in P)
 assert all(sub(P[i],P[j])==(i==j or (i%2==0 and (i-j)%6 in (1,5))) for i,j in product(range(6),repeat=2))
 out=[]
 def extend(m):
  i=len(m)
  if i==len(P):
   if not S[m[0]]<=S[m[-1]]:return
   # Independent check of all order inequalities, including equality.
   assert all(not sub(p,q) or S[m[a]]<=S[m[b]] for a,p in enumerate(P) for b,q in enumerate(P))
   out.append(dict(images=','.join(map(str,m)),steps=','.join(map(str,steps(m,len(S)))),image_size=len(set(m)),degree=deg(m,len(S))))
   return
  for j,s in enumerate(S):
   if i==0 or (s>=S[m[-1]] if sub(P[i-1],P[i]) else s<=S[m[-1]]):extend(m+[j])
 extend([])
 put('TRIANGLE.tsv',out)
 last=[P.index(max(s,key=lambda x:x.bit_count())) for s in S]
 assert all(not x<=y or sub(P[last[i]],P[last[j]]) for i,x in enumerate(S) for j,y in enumerate(S))
 log('Source cyclic face masks '+str(P)+', target chain masks '+str([sorted(s) for s in S])+', last index sequence '+str(last)+', degrees of identity and reflected cycle controls 1 and -1.')
 # Recompute matrix trace from inclusion, no circulant shortcut.
 def mul(A,B):
  return [[sum(a*b for a,b in zip(x,y)) for y in zip(*B)] for x in A]
 def gram(A):return mul(A,list(zip(*A)))
 def tr(A):return sum(x[i] for i,x in enumerate(A))
 M=[[int(a<=b) for b in S] for a in S]
 G=gram(M); total=tr(mul(mul(G,G),G))
 C=[x[1::2] for x in M[::2]]; CC=gram(C)
 A=[[x+(i==j) for j,x in enumerate(r)] for i,r in enumerate(CC)]
 ts=[tr(mul(mul(A,A),A)),3*tr(mul(A,CC)),3*tr(CC),len(A)]
 assert total==sum(ts)==len(out)
 log(f'Matrix traces from actual inclusions {ts}, sum {total}, independent of order-map recursion.')
 return dict(source_objects=len(P),target_objects=len(S),monotone_maps=len(out),image_size_distribution=dict(Counter(str(t['image_size']) for t in out)),degree_distribution=dict(Counter(str(t['degree']) for t in out)),last_vertex_map_degree=deg(last,len(P)))
def brown():
 M=sorted(interval('+'))
 def tests(i,p):
  a,b=i;c,d=p
  if (a,c) in M and (b,d) in M:
   return [dict(left=i,right=p,top=(a,c),bottom=(b,d),diagonal=(b,c),filler=int((b,c) in M))]
  return []
 squares=[t for i,p in product(M,repeat=2) for t in tests(i,p)]
 put('BROWN.tsv',squares)
 R=[p for p in M if all(t['filler'] for t in squares if t['right']==p)]
 L=[i for i in M if all(t['filler'] for t in squares if t['left']==i and t['right'] in R)]
 assert L==M and R==[(i,i) for i in [0,1]] and any(not t['filler'] for t in squares)
 atom=(0,1)
 loc=close([0,1],M+[(b,a) for a,b in M])
 assert atom[::-1] not in M and set(loc)==set(product([0,1],repeat=2))
 return dict(model_arrows=M,fibrations=R,lifting_squares=sum(t['right'] in R for t in squares),missing_actual_arrow='→'.join(map(str,atom[::-1])),inverse_exists_after_localization=atom[::-1] in loc)
def gluing():
 weak=lambda a,b:bool(a)==bool(b)
 def cover(a,b):return [a&b,a,b,a|b]
 a,b={'a'},{'b'};e=set()
 x=cover(a,b)
 pp=dict(upper_inclusion_weak=weak(x[0],x[1]),lower_inclusion_weak=weak(x[2],x[3]))
 def square(x,y,f):
  assert all({f[j] for j in a}<=b for a,b in zip(x,y))
  good,bad=[ [i for i,(a,b) in enumerate(zip(x,y)) if weak(a,b)==ok] for ok in [True,False] ]
  assert len(bad)==1
  return dict(weak_indices=good,nonweak_index=bad[0])
 # Forward single-square implication control, every ordered pair of subsets of {a,b}.
 assert all(not weak(i,l) or weak(r,u) for i,l,r,u in [cover(c,d) for c,d in product([e,a,b,a|b],repeat=2)])
 return dict(Loc6prime_b=pp,Loc6b=square(x,cover(a,a),{'a':'a','b':'a'}),Loc6c=square(cover(e,b),x,{'b':'b'}))
def fork():
 V=range(3)
 Q=close(V,[(0,1),(0,2)])
 initial=[u for u in V if all((u,v) in Q for v in V)]
 no=[[u,v] for u,v in combinations(V,2) if not any((u,t) in Q and (v,t) in Q for t in V)]
 assert len(initial)==len(no)==1 and all((initial[0],v) in Q for v in V)
 # Opposite order is filtered, giving a direction control.
 assert all(any((t,u) in Q and (t,v) in Q for t in V) for u,v in product(V,repeat=2))
 return dict(initial_object=initial[0],no_common_successor=no[0])
def run_c4():
 return dict(pair_order=pairs(),triangle_subdivision=triangle(),boolean_rectangle=truth(),brown_unchanged_endpoints=brown(),emptiness_gluing=gluing(),fork=fork())
def compare(d,result):
 gold=json.loads((src/f'{d}_computations_output.json').read_text())
 if d=='c4':
  assert 'Finite data' in gold.pop('scope')
  assert 'zero-one' in gold['fork'].pop('total_W1_dependency')
 fresh=json.loads(json.dumps(result))
 def diff(a,b,key):
  if isinstance(a,dict):
   assert a.keys()==b.keys(),(key,a.keys(),b.keys())
   return sum(diff(a[k],b[k],key+'.'+k) for k in a)
  if isinstance(a,list):
   assert len(a)==len(b)
   return sum(diff(x,y,key+'.'+str(i)) for i,(x,y) in enumerate(zip(a,b)))
  assert type(a)==type(b) and a==b,(key,a,b)
  return 1
 n=diff(fresh,gold,d)
 log(f'{d}: matched every one of {n} computed scalar leaves, including ordering of objects and arrows.')
 for k,v in fresh.items():
  if k=='middle_block_cases':log('Collapsed middle blocks checked = '+str(len(v)))
  elif k=='straight_cases':log('Straight map counts '+str({s:(r["object_count"],r["arrow_count"]) for s,r in v.items()}))
  else:log(f'{k} = {v}')
if __name__=='__main__':
 assert __debug__,'keep assertions enabled'
 log(datetime.now(timezone.utc).isoformat()+' UTC. '+platform.python_version()+'. Independent definition-level reruns after reading the saved outputs.')
 checksource();a=run_c2();extra_types();b=run_c4()
 compare('c2',a);compare('c4',b)
 log('PASS. c4.scope and c4.fork.total_W1_dependency are scope notes only. No original computation code accompanied message 006.')
 log('elapsed %.4f seconds'%(time.monotonic()-start))
