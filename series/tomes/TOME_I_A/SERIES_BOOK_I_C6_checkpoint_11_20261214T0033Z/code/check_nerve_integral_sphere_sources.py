#!/usr/bin/env python3
"""Exact integral certificate, freshly generated from two glued triangles."""
import itertools,json
from pathlib import Path
from sympy import Matrix,zeros,ZZ
from sympy.matrices.normalforms import smith_normal_form

vertices=[('v',i) for i in range(3)]
edges=[('e',i,j) for i,j in itertools.combinations(range(3),2)]
triangles=[('t',i) for i in range(2)]
obs=vertices+edges+triangles
def dim(x):return {'v':0,'e':1,'t':2}[x[0]]
def contains(x,y):
    if dim(x)<=dim(y):return False
    if x[0]=='t':return True
    return y[1] in x[1:]
chains=[[tuple([x]) for x in obs]]
for n in [1,2]:
    chains.append([xs for xs in itertools.permutations(obs,n+1)
                   if all(contains(xs[i],xs[i+1]) for i in range(n))])
index=[{x:i for i,x in enumerate(c)} for c in chains]
bound={}
for n in [1,2]:
    d=zeros(len(chains[n-1]),len(chains[n]))
    for col,flag in enumerate(chains[n]):
        for j in range(n+1):
            d[index[n-1][flag[:j]+flag[j+1:]],col]+=(-1)**j
    bound[n]=d
assert bound[1]*bound[2]==zeros(8,12)
def vector(n,terms):
    v=zeros(len(chains[n]),1)
    for flag,value in terms:v[index[n][flag],0]+=value
    return v
def edge(i,j):return ('e',min(i,j),max(i,j))
c=vector(1,[((edge(0,1),('v',1)),1),((edge(0,1),('v',0)),-1),
            ((edge(1,2),('v',2)),1),((edge(1,2),('v',1)),-1),
            ((edge(0,2),('v',2)),-1),((edge(0,2),('v',0)),1)])
U=[]
for t in range(2):
    terms=[]
    for p in itertools.permutations(range(3)):
        sign=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        terms.append(((('t',t),edge(p[0],p[1]),('v',p[0])),sign))
    U.append(vector(2,terms))
    assert bound[2]*U[-1]==-c
z=U[0]-U[1]
assert bound[1]*c==zeros(8,1)
assert bound[2]*z==zeros(18,1)
assert max(abs(int(x)) for x in z)==1
cell1=Matrix([[-1,-1,0],[1,0,-1],[0,1,1]])
cell2=Matrix([[1,1],[-1,-1],[1,1]])
sd0=Matrix.hstack(*[vector(0,[( (v,),1)]) for v in vertices])
sd1=Matrix.hstack(*[vector(1,[((e,('v',e[2])),1),((e,('v',e[1])),-1)]) for e in edges])
sd2=Matrix.hstack(-U[0],-U[1])
assert bound[1]*sd1==sd0*cell1
assert bound[2]*sd2==sd1*cell2
assert sd2*Matrix([1,-1])==-z
def diag(d):
    s=smith_normal_form(d,domain=ZZ)
    return [abs(int(s[i,i])) for i in range(min(s.rows,s.cols)) if s[i,i]]
record={'author':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/sources',
 'exposure':'Required statement and predecessor/current arguments read first; fresh implementation, no inherited computation code.',
 'objects':len(obs),'normalized_chain_ranks':[len(c) for c in chains],
 'boundary_ranks':{str(n):bound[n].rank() for n in [1,2]},
 'nonzero_smith_diagonals':{str(n):diag(bound[n]) for n in [1,2]},
 'boundary_Ui_equals_minus_c':True,'z_cycle':True,'z_primitive':True,
 'subdivision_is_chain_map':True,'subdivision_top_cycle_equals_minus_z':True,
 'connecting_map_z_equals_minus_c':'With kernel inclusion c↦(c,−c), lift z to (U0,−U1); its boundary is (−c,c), giving −c.',
 'method':'All descending flags of the face poset of two triangles with their boundary identified, exact integer boundary matrices and Smith forms.'}
Path('SERIES_BOOK_I/TOME_I_A/records/NERVE_DEFECTS_INTEGRAL_SPHERE_CHECKS.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
