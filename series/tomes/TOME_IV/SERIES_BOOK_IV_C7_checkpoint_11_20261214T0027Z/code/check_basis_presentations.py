#!/usr/bin/env python3
"""Exact finite presentations, basis graphs and boundary counterexamples.

New program, written from definitions and formal statements, without reading
the supplied proof environments, legacy programs or their output.
"""
from itertools import product, combinations
from collections import deque
from pathlib import Path
import json, hashlib, datetime
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

class Ring:
    def __init__(self,name,els,zero,one,add,mul,expected):
        self.name,self.els,self.zero,self.one=name,els,zero,one
        self.add,self.mul,self.expected=add,mul,expected
        self.neg={a:next(b for b in els if add(a,b)==zero) for a in els}
        self.units={a for a in els if any(mul(a,b)==one for b in els)}
    def sub(self,a,b):return self.add(a,self.neg[b])
    def vadd(self,a,b):return tuple(self.add(x,y) for x,y in zip(a,b))
    def vneg(self,a):return tuple(self.neg[x] for x in a)
    def scale(self,u,a):return tuple(self.mul(u,x) for x in a)
    def det(self,a,b):return self.sub(self.mul(a[0],b[1]),self.mul(a[1],b[0]))
    def primitive(self,a):
        return any(self.add(self.mul(a[0],x),self.mul(a[1],y))==self.one for x,y in product(self.els,repeat=2))

def zn(n):return Ring('Z/'+str(n),list(range(n)),0,1,lambda a,b:(a+b)%n,lambda a,b:a*b%n,[n,n])
def prodp(p):
    E=list(product(range(p),repeat=2))
    return Ring('F'+str(p)+'xF'+str(p),E,(0,0),(1,1),lambda a,b:tuple((x+y)%p for x,y in zip(a,b)),lambda a,b:tuple(x*y%p for x,y in zip(a,b)),[p]*4)
def f4mul(a,b):
    z=0
    while b:
        if b&1:z^=a
        b>>=1;a<<=1
        if a&4:a^=7
    return z
F4=Ring('F4',list(range(4)),0,1,lambda a,b:a^b,f4mul,[2]*4)

def unit_span(R):
    S={R.zero};todo=[R.zero]
    for a in todo:
        for u in R.units:
            b=R.add(a,u)
            if b not in S:S.add(b);todo.append(b)
    return S

def analyse(R):
    V=[a for a in product(R.els,repeat=2) if R.primitive(a)]
    index={v:i for i,v in enumerate(V)}
    adj={v:set() for v in V};triangles=set();rels=set()
    def relation(terms):
        row=[0]*len(V)
        for v,c in terms:row[index[v]]+=c
        row=tuple(row)
        if next((x for x in row if x),0)<0:row=tuple(-x for x in row)
        if any(row):rels.add(row)
    for a in V:relation([(a,1),(R.vneg(a),1)])
    for a,b in combinations(V,2):
        if R.det(a,b) not in R.units:continue
        adj[a].add(b);adj[b].add(a)
        s=R.vadd(a,b);assert s in index
        relation([(s,1),(a,-1),(b,-1)])
        triangles.add(tuple(sorted((a,b,R.vneg(s)))))
    C=[];seen=set()
    for a in V:
        if a in seen:continue
        c={a};todo=[a];seen.add(a)
        for b in todo:
            for d in adj[b]:
                if d not in seen:seen.add(d);c.add(d);todo.append(d)
        C.append(c)
    M=sp.Matrix(sorted(rels));D=smith_normal_form(M,domain=sp.ZZ)
    diagonal=[abs(int(D[i,i])) for i in range(min(D.shape))]
    free=len(V)-sum(x!=0 for x in diagonal)
    torsion=[x for x in diagonal if x>1]
    expected=sorted(R.expected*len(C))
    assert free==0 and sorted(torsion)==expected,(R.name,free,torsion,expected)
    # Each relation vanishes under the specified vector map, not just in an
    # abstract group of the expected order. Equal finite orders imply q is an iso.
    for row in rels:
        val=(R.zero,R.zero)
        for c,v in zip(row,V):
            for _ in range(abs(c)):
                val=R.vadd(val,v if c>=0 else R.vneg(v))
        assert val==(R.zero,R.zero)
    e1=(R.one,R.zero);e2=(R.zero,R.one)
    assert e1 in index and e2 in index
    for r in R.els:
        # These differences explicitly generate every coordinate vector under q.
        assert (r,R.one) in index and (R.one,r) in index
        assert R.vadd((r,R.one),R.vneg(e2))==(r,R.zero)
        assert R.vadd((R.one,r),R.vneg(e1))==(R.zero,r)
    return {'ring':R.name,'ring_size':len(R.els),'unit_count':len(R.units),'unit_additive_span_size':len(unit_span(R)),'vertices':len(V),'edges':sum(map(len,adj.values()))//2,'triangles':len(triangles),'component_sizes':sorted(map(len,C)),'presentation_relations':len(rels),'free_rank':free,'torsion_invariants':torsion,'canonical_vector_map':'relations checked; explicit differences of primitive vectors generate all coordinates; equal finite orders'},V,triangles,adj

cases=[];data={}
for R in [*(zn(n) for n in range(2,10)),F4,prodp(2),prodp(3)]:
    result,V,T,adj=analyse(R);cases.append(result);data[R.name]=(R,V,T,adj)
    print(result['ring'],result['vertices'],result['component_sizes'],result['torsion_invariants'])

R,V,Ts,adj=data['F2xF2']
swap=lambda a:tuple((x[1],x[0]) for x in a)
assert len(unit_span(R))==2<len(R.els)
assert {swap(v) for v in V}==set(V)
assert {tuple(sorted(swap(v) for v in T)) for T in Ts}==Ts
assert all(R.det(swap(a),swap(b))==R.det(a,b) for a in V for b in adj[a])
e1=(R.one,R.zero);e2=(R.zero,R.one);a=((1,0),(0,1))
assert swap(e1)==e1 and swap(e2)==e2 and swap(a)!=a
assert R.det(a,R.vadd(e1,e2))==R.one

R,V,Ts,adj=data['F4']
square=lambda x:R.mul(x,x)
T=lambda a:(a[0],R.add(a[1],square(a[0])))
F=lambda a:tuple(square(x) for x in a)
allvec=list(product(R.els,repeat=2))
assert all(T(T(a))==a for a in allvec)
assert all(T(R.vadd(a,b))==R.vadd(T(a),T(b)) for a,b in product(allvec,repeat=2))
a=(1,1);b=(2,3)
assert R.det(a,b)==1 and R.det(T(a),T(b))==0
assert {F(v) for v in V}==set(V)
assert {tuple(sorted(F(v) for v in t)) for t in Ts}==Ts
assert F(R.scale(2,(1,0)))!=R.scale(2,F((1,0)))

out={'run':'TOME_IV','model':'GPT-6 Astra (OpenAI), ChatGPT Pro mode','worker':'/root/regular_figures','executed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'status':'PASS','provenance':'Fresh program from definitions/formal statements; source example blocks contain short proofs, but source proof environments and legacy programs/outputs were not read before writing or execution. Main theorem reconstruction separately records proof-overview exposure.','cases':cases,'controls':{'F2_product_swap_preserves_triangles_and_basis_determinants_but_not_componentwise_matrix':True,'F4_additive_involution_fails_basis_triangle':True,'F4_Frobenius_preserves_triangles_but_fails_unit_equivariance':True},'scope':'Exact finite group presentations by integer Smith normal form; relation images checked under canonical q; finite cases supplement, not replace, the all-ring proofs.'}
Path(__file__).with_name('finite_presentation_checks.json').write_text(json.dumps(out,indent=2)+'\n')
