#!/usr/bin/env python3
"""Independent bounded witnesses for findings-only source candidates in unit069."""
from pathlib import Path
from collections import Counter
from itertools import product
import hashlib,json
R=Path(__file__).resolve().parents[2]; rec=[]
def conv(A,B,n):return [sum((a+b)%n==z for a in A for b in B) for z in range(n)]
def cap(r,t):return sum(min(x,t) for x in r)
def stab(A,n):return {h for h in range(n) if {(a+h)%n for a in A}==A}
def sums(A,B,n):return {(a+b)%n for a in A for b in B}
def add(name,**d):rec.append({'name':name,'status':'CONFIRMED, findings only',**d})
# Current p23: all hypotheses of the first displayed block, including both stabilizers.
n=10; A={0,1,5,6}; B={(-a)%n for a in A}; H={0,5}; t=3;s=u=1;r=conv(A,B,n)
assert stab(A,n)==stab(sums(A,B,n),n)==H
assert len(A)==(s+1)*len(H)==t+len(H)-u and t==s*len(H)+u
assert r==[4,2,0,0,2,4,2,0,0,2]
assert cap(r,t)==len(A)**2-(len(H)-u)*len(H)==14
assert t*(len(A)+len(B))-u*(len(H)-u)==23
add('Current v1 p23 missing minus t squared',group='C10',A=sorted(A),B=sorted(B),H=sorted(H),height=t,actual=14,printed_second_expression=23)
# Current p23: holes remain allowed by the printed critical-pair hypotheses.
G=list(product(range(2),repeat=2)); A=set(G)-{(0,0)}
f=lambda a,b:tuple(x^y for x,y in zip(a,b))
r=[sum(f(a,b)==z for a in A for b in A) for z in G]
assert r==[3,2,2,2] and len(G)<2*len(A)-1 and len(G)>2
assert cap(r,2)==8 and 2*(2*len(A)-len(G))==4
add('Current v1 p23 omission of holes in second block',group='C2 x C2',actual=8,printed=4,holes=2)
# Current p23 progression display: compare its two consecutive algebraic lines.
s,h,t=1,3,4; total=12
first=t*total-(2*s+1)*h+2*sum(j*h for j in range(1,s+1))*h
second=t*total-(2*s+1)*t*h+s*(s+1)*h*h
assert first==57 and second==30 and first-second==(2*s+1)*h*(t-1)
add('Current v1 p23 factor t absent from first progression line',parameters={'s':s,'h':h,'t':t,'a_plus_b':total},first_line=first,next_line=second)
# Current p18: textual symmetric-row and plain-p letters independently checked on the actual PDF.
tex=(R/'tmp/069_literature/GW2026_source/RunzePollard-017.tex').read_text()
lines=tex.splitlines()
add('Current v1 p18 Case1 local row and hole symbols',scope='Actual PDF personally viewed, full actual source independently read; B+a is the symmetric-row letter slip for a in B, and plain p is used where rho is defined.',actual_source_lines=[lines[i-1] for i in [716,717]])
# Accessible author PDF, not the independently typeset journal article.
A={0,1};B={0,1,2};assert stab(A,3)=={0} and stab(sums(A,B,3),3)==B
add('2010 author p2 stabilizer definition',group='C3',stabilizer_of_A=[0],printed_rhs_stabilizer=[0,1,2])
r=conv({0,1},{0,1},5); rr=[x for x in r if x]
assert rr==[1,2,1] and sum(min(x,1) for x in rr)==3 and sum(max(x,1) for x in rr)==4
add('2010 author p7 capped clique maximum',cliques=rr,actual=3,literal_maximum=4)
H={0,3,6,9};A1={1,4,7};B1=set()
actual=len(sums(A1,H,12))-len(A1)+len(sums(B1,H,12))-len(B1)
printed=len(sums(A1,H,12))-len(H)+len(sums(B1,H,12))-len(H)
assert actual==1 and printed==-4
add('2010 author p19 hole-count definition letters',scope='Illustrates only the displayed definition of the number of holes; no claim that this toy pair realizes every preceding terminal-case hypothesis.',actual_holes=actual,printed=-4)
# New root first reading: p5 Item6 permits already-present points.
A=H|{1};B=H;t=2;r=conv(A,B,12);C={x for x in range(12) if r[x]>=t}
assert C==H==sums(H,H,12) and cap(r,t)==12<2*(len(A)+len(B)-t)==14
assert len(A-H)+len(B-H)==t-1 and 1 not in H and 1 in A and A|{1}==A
assert cap(conv(A|{1},B,12),2)==12
add('Current v1 p5 Proposition2.1 item6 genuinely new point',group='C12',A=sorted(A),B=sorted(B),core=sorted(H),g=1,actual=12,asserted_lower_bound=14,independent_second_confirmation='work/069_item6_source_second_check.md')
# New root first reading: p10 Step1 bare support cardinality in place of capped total.
# This model satisfies (7), (8) AND the displayed large-core-sum branch.
A={0,3,5,6};B={0,1,2,4};t=2;r=conv(A,B,7);C=sums(A,B,7)
assert r==[4,2,2,2,2,2,2] and C=={x for x in range(7) if r[x]>=t}==set(range(7))
assert len(C)==len(A)+len(B)-1 and len(A-A)+len(B-B)==0 # zero deletions since cores equal the inputs
assert len(C)==7<14==t*len(C)==cap(r,t)
add('2010 author p10 Step1 support symbol in capped-total inequality',group='C7',A=sorted(A),B=sorted(B),core_A=sorted(A),core_B=sorted(B),height=2,ell=0,multiplicities=r,literal_left_side=7,first_rhs=14,correct_capped_total=14,scope='The Step1 alternative permits the large capped total. This is a local displayed-symbol defect, not failure of the main theorem; independent second reading pending.')
sources={}
for rel in ['tmp/069_literature/GW2026_v1.pdf','tmp/069_literature/GW2026_source/RunzePollard-017.tex','tmp/069_literature/Grynkiewicz2010_author.pdf']:
 p=R/rel;sources[rel]=hashlib.sha256(p.read_bytes()).hexdigest()
(R/'book/checks/069_root_source_candidates.json').write_text(json.dumps({'records':rec,'record_count':len(rec),'source_sha256':sources,'scope':'Findings only. No chapter amendment. No inference about unconsulted 2013 text or publisher-typeset 2010 text.'},indent=2)+'\n')
print(json.dumps({'records':len(rec),'status':'CONFIRMED as scoped; new p10 item awaiting second reader'},indent=2))
