"""Exact certificates for unit 062; no author program is imported.

Exhaustive graphs on <=3 vertices are compared with literal enumeration of
positional strategies and cycle/terminal semantics. This is separate from the
attractor and queue computations; finite checks do not certify the ordinal proof.
"""
from collections import deque
from itertools import product
from pathlib import Path
import hashlib, json

checks=[]
def check(name, value, detail=None):
    assert value, name
    checks.append({'name':name,'outcome':'PASS','detail':detail})

def attractor(R, owner, target, player=0):
    won=set(target); rank={x:0 for x in target}; stages=[set(won)]
    while True:
        new={x for x in range(len(R)) if x not in won and R[x] and
             (bool(R[x]&won) if owner[x]==player else R[x]<=won)}
        if not new:return won,rank,stages
        for x in new:rank[x]=len(stages)
        won|=new;stages.append(set(won))

def queue_attractor(R, owner, target, player=0):
    pred=[set() for _ in R]
    for x,ys in enumerate(R):
        for y in ys:pred[y].add(x)
    count=[len(ys) for ys in R];rank={x:0 for x in target};queue=deque(sorted(target));moves={}
    while queue:
        y=queue.popleft()
        for x in sorted(pred[y]):
            if x in rank:continue
            if owner[x]==player:
                rank[x]=rank[y]+1;moves[x]=y;queue.append(x)
            else:
                count[x]-=1
                if count[x]==0:rank[x]=rank[y]+1;queue.append(x)
    return set(rank),rank,moves

def finite_winners(R,target):
    # Every infinite path loses; a reachable directed cycle suffices to refute.
    state=[0]*len(R);good=[False]*len(R)
    def dfs(x):
        if state[x]==1:return False
        if state[x]==2:return good[x]
        state[x]=1
        good[x]=(x in target) if not R[x] else all(dfs(y) for y in R[x])
        state[x]=2
        return good[x]
    return {x for x in range(len(R)) if dfs(x)}

def safe_starts(R,target):
    result=set()
    for x in range(len(R)):
        reached={x};todo=[x]
        while todo:
            y=todo.pop()
            for z in R[y]-reached:reached.add(z);todo.append(z)
        if reached.isdisjoint(target):result.add(x)
    return result

def strategy_graphs(R, owner, player):
    controlled=[x for x in range(len(R)) if owner[x]==player and R[x]]
    for choices in product(*(sorted(R[x]) for x in controlled)):
        chosen=dict(zip(controlled,choices))
        yield [({chosen[x]} if x in chosen else set(R[x])) for x in range(len(R))]

def all_winning_starts(R,owner,target,player=0,safety=False):
    unions=set();regions=[]
    for graph in strategy_graphs(R,owner,player):
        region=safe_starts(graph,target) if safety else finite_winners(graph,target)
        unions|=region;regions.append(region)
    return unions,regions

def F(R,owner,target,X,player=0):
    return set(target)|{x for x in range(len(R)) if R[x] and
      (bool(R[x]&X) if owner[x]==player else R[x]<=X)}

models=0;strategies=0;alternation_models=0
for n in range(1,4):
    vertices=set(range(n))
    for bits in range(1<<(n*n)):
        R=[{y for y in range(n) if bits>>(x*n+y)&1} for x in range(n)]
        terminal={x for x in range(n) if not R[x]}
        nonterminal=sorted(vertices-terminal)
        for owners in product((0,1),repeat=len(nonterminal)):
            owner=[None]*n
            for x,i in zip(nonterminal,owners):owner[x]=i
            criterion=all(owner[x]!=owner[y] for x in nonterminal for y in R[x] if y not in terminal)
            criterion=criterion and all(len({owner[x] for x in nonterminal if t in R[x]})<=1 for t in terminal)
            extensions=[]
            for colors in product((0,1),repeat=len(terminal)):
                alpha=list(owner)
                for t,c in zip(sorted(terminal),colors):alpha[t]=c
                if all(alpha[y]!=alpha[x] for x in nonterminal for y in R[x]):extensions.append(alpha)
            assert bool(extensions)==criterion
            if extensions:
                nonisolated=[x for x in range(n) if R[x] or any(x in ys for ys in R)]
                assert all(len({alpha[x] for alpha in extensions})==1 for x in nonisolated)
            alternation_models+=1
            for targets in product((False,True),repeat=len(terminal)):
                target={t for t,b in zip(sorted(terminal),targets) if b}
                A,ranks,stages=attractor(R,owner,target)
                enum,regions=all_winning_starts(R,owner,target)
                assert A==enum and any(A<=reg for reg in regions)
                strategies+=len(regions)
                assert queue_attractor(R,owner,target)[:2]==(A,ranks)
                safe,saferegions=all_winning_starts(R,owner,target,1,safety=True)
                assert safe==vertices-A and any(safe<=reg for reg in saferegions)
                assert F(R,owner,target,A)==A
                for sb in range(1<<n):
                    X={x for x in range(n) if sb>>x&1}
                    if F(R,owner,target,X)==X:assert A<=X
                rankgraph=[set(ys) for ys in R]
                for x in A-terminal:
                    if owner[x]==0:rankgraph[x]={y for y in R[x] if y in A and ranks[y]<ranks[x]}
                    assert rankgraph[x] and all(y in A and ranks[y]<ranks[x] for y in rankgraph[x])
                assert A<=finite_winners(rankgraph,target)
                Bgraph=[set(ys) for ys in R]
                for x in vertices-A-terminal:
                    if owner[x]==1:Bgraph[x]-=A
                    assert Bgraph[x] and Bgraph[x]<=vertices-A
                assert vertices-A<=safe_starts(Bgraph,target)
                W1,_,_=attractor(R,owner,terminal-target,1)
                assert A.isdisjoint(W1)
                if finite_winners(R,terminal)==vertices:assert A|W1==vertices
                models+=1
check('all finite game models: strategy semantics, least fixed point, queue ranks, uniform strategies, safety, terminal awards',True,{'models':models,'winning_strategy_graphs':strategies,'vertices':'1 through 3'})
check('alternating terminal extension criterion and uniqueness off isolated terminals',True,{'controller_graphs':alternation_models})

names=['t','ell','p','q','r','w','d','u','v'];index={x:i for i,x in enumerate(names)}
edges=[[],[],['t','ell'],['p','t'],['q','u'],['r','q'],['p','ell'],['v'],['u']]
R=[{index[y] for y in ys} for ys in edges];owner=[None,None,0,1,0,1,1,0,1];target={0}
A,ranks,stages=attractor(R,owner,target)
check('nine-vertex stage table',ranks=={0:0,2:1,3:2,4:3,5:4},[sorted(names[i] for i in s) for s in stages])
W1,_,_=attractor(R,owner,{1},1)
check('finite opponent win and infinite draw separated',W1=={1,6} and set(range(9))-A-W1=={7,8})
check('extra fixed point retains the drawing cycle',F(R,owner,target,A|{7,8})==A|{7,8})

# Patching example: o=0,a=1,b=2,c=3,t=4.
R=[{1,2},{3,4},{3},{1,4},set()];owner=[1,0,0,0,None]
Sa=[{1,2},{3},{3},{4},set()];Sb=[{1,2},{4},{3},{1},set()]
def closure(R,start):
    reached={start};todo=[start]
    while todo:
        for y in R[todo.pop()]-reached:reached.add(y);todo.append(y)
    return reached
Ua=closure(Sa,1);Ub=closure(Sb,2)
check('strategy-compatible starting regions',Ua=={1,3,4} and Ub=={1,2,3,4})
check('both individual successor strategies win',1 in finite_winners(Sa,{4}) and 2 in finite_winners(Sb,{4}))
patch=[{1,2},{3},{3},{4},set()]
check('least-index patch wins without storing the first move',0 in finite_winners(patch,{4}))
union=[Sa[x]|Sb[x] for x in range(5)]
check('union of the local strategies permits a cycle',1 not in finite_winners(union,{4}))

# Two whole-region winning permissive strategies have a losing union.
R=[{1,2},{0,3},set(),set()];S1=[{1,2},{3},set(),set()];S2=[{2},{0,3},set(),set()]
check('no greatest permissive finite-win strategy',finite_winners(S1,{2,3})==set(range(4)) and finite_winners(S2,{2,3})==set(range(4)) and finite_winners(R,{2,3})=={2,3})
check('stability cannot be omitted even on a finite acyclic graph',finite_winners([{1},{2,3},set(),set()],{2})=={2})
check('a loop and an unawarded terminal are both safe but not winning',finite_winners([{0}],set())==set() and safe_starts([{0}],set())=={0} and finite_winners([set()],set())==set() and safe_starts([set()],set())=={0})

# Finite truncations certify every displayed finite stage, not the ordinal theorem.
for bound in range(1,31):
    R=[set()]+[{n-1} for n in range(1,bound+1)]+[set(range(bound+1))]
    A,ranks,_=attractor(R,[None]+[1]*(bound+1),{0})
    assert ranks=={n:n for n in range(bound+1)}|{bound+1:bound+1}
check('unbounded-chain finite stages through length 30',True,'No computational claim about an infinite ordinal induction.')

for maximum in (6,20,60):
    vertices=[(i,n) for i in (0,1) for n in range(maximum+1)];ix={v:i for i,v in enumerate(vertices)}
    R=[{ix[(1-i,n-k)] for k in (1,2) if n>=k} for i,n in vertices]
    owner=[i if n else None for i,n in vertices]
    W0,_,_=attractor(R,owner,{ix[(1,0)]})
    W1,_,_=attractor(R,owner,{ix[(0,0)]},1)
    assert W0|W1==set(range(len(vertices))) and W0.isdisjoint(W1)
    for z,(i,n) in enumerate(vertices):
        relativeP=z in (W1 if i==0 else W0)
        assert relativeP==(n%3==0)
check('counter-removal relative classes and exact turn-state awards',True,'All positions for maximum counter values 6, 20 and 60.')

for m in (1,2,7):
    C={(i,n) for i in range(3) for n in range(m+1)}
    edges={((i,n),((i+1)%3,n-1)) for i,n in C if n}
    assert all(v[0]==(u[0]+1)%3 and v[1]==u[1]-1 for u,v in edges)
check('cyclic player schedule with decreasing finite height',True)

# Exact source-local algorithm counterexample, isolated from the chapter.
def literal_DK_target_example(order):
    # Player i=0, both vertices owned by 1; target is {0,1}; edge 0->1.
    pred=[set(),{0}];count=[1,0];D=[0,0];Q=deque(order)
    while Q:
        v=Q.popleft()
        for u in list(pred[v]):
            pred[v].remove(u);count[u]-=1
            if count[u]==0:D[u]=1+D[v];Q.append(u)
    return D
check('source-local queue target overwrite, either initial order',all(literal_DK_target_example(order)==[1,0] for order in [(0,1),(1,0)]))
check('guarded queue preserves both initial target distances',queue_attractor([{1},set()],[1,1],{0,1})[1]=={0:0,1:0})

out=Path(__file__).with_suffix('.json')
out.write_text(json.dumps({'date':'2026-12-04','writer':'GPT-6 Astra Pro, quadratic writer','status':'PASS','checks':checks,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},indent=2)+'\n')
print(json.dumps({'status':'PASS','checks':len(checks),'exhaustive_models':models,'strategy_graphs':strategies,'alternation_models':alternation_models}))
