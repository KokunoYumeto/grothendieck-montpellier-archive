#!/usr/bin/env python3
"""Root's exact unitriangular-matrix extraction, separate from polynomial code.

A length-d word v determines a homomorphism to UT_(d+1)(Z): map each
letter X to I plus the sum of E_(i,i+1) over positions where v_i=X.
The (0,d) entry then extracts exactly the Magnus coefficient of v.
We evaluate Artin substitutions as an unreduced braid word, using ordinary
integer matrix products; no author's mathematical implementation is imported.
The author proof, program and expected coefficient were already read.
This is a distinct implementation after exposure, not a blind reconstruction.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

def now(): return datetime.now(timezone.utc).isoformat()
def eye(n): return tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
def mul(a,b):
    n=len(a)
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(i,j+1)) if i<=j else 0 for j in range(n)) for i in range(n))
def inv(a):
    n=len(a);b=[list(r) for r in eye(n)]
    assert all(a[i][i]==1 for i in range(n))
    for gap in range(1,n):
        for i in range(n-gap):
            j=i+gap;b[i][j]=-sum(a[i][k]*b[k][j] for k in range(i+1,j+1))
    result=tuple(map(tuple,b))
    assert mul(a,result)==eye(n)==mul(result,a)
    return result
def input_matrices(target,alphabet):
    n=len(target)+1;out=[]
    for letter in alphabet:
        a=[list(r) for r in eye(n)]
        for i,c in enumerate(target):
            if c==letter:a[i][i+1]=1
        out.append(tuple(map(tuple,a)))
    return tuple(out)
def reduce_word(word):
    stack=[]
    for i in word:
        if stack and stack[-1]==-i:stack.pop()
        else:stack.append(i)
    return tuple(stack)
def wi(w):return tuple(-i for i in reversed(w))
def wm(*words):return reduce_word(i for w in words for i in w)
def wc(u,v):return wm(u,v,wi(u),wi(v))
def components(u,v):
    c=wc(u,v);d=wc(u,c);e=wc(v,c)
    return (wm(d,e),wc(u,d),wc(v,d),wc(v,e))
def evaluate_word(w,inputs):
    out=eye(len(inputs[0]));inverses=tuple(inv(a) for a in inputs)
    for k in w:out=mul(out,inputs[k-1] if k>0 else inverses[-k-1])
    return out
def apply_braid(word,inputs):
    # T_(a b)(M)=T_b(T_a(M)) for composition a o b on the free group.
    current=list(inputs)
    for k in word:
        i=abs(k)-1;a,b=current[i:i+2]
        if k>0:current[i],current[i+1]=mul(mul(a,b),inv(a)),a
        else:current[i],current[i+1]=b,mul(mul(inv(b),a),b)
    return tuple(current)

started=now();controls=[]
x,y=input_matrices('xxxy','xy');z=inv(mul(x,y))
free_components=components((1,),(2,))
duality=[];hexagon=[]
for w in free_components:
    duality.append(mul(evaluate_word(w,(x,y)),evaluate_word(w,(y,x)))[0][4])
    hexagon.append(mul(mul(evaluate_word(w,(z,x)),evaluate_word(w,(y,z))),evaluate_word(w,(x,y)))[0][4])
assert duality==[0,1,0,-1]
assert hexagon==[3,2,-1,2]

inputs=input_matrices('aabcd','abcd');sigma=[(1,),(2,),(3,)]
for w in sigma:
    assert apply_braid(wm(w,wi(w)),inputs)==inputs
    assert apply_braid(wi(w),apply_braid(w,inputs))==inputs
for i in range(2):
    assert apply_braid(wm(sigma[i],sigma[i+1],sigma[i]),inputs)==apply_braid(wm(sigma[i+1],sigma[i],sigma[i+1]),inputs)
assert apply_braid((1,3),inputs)==apply_braid((3,1),inputs)

pure={}
for i in range(1,4):
    for j in range(i+1,5):
        conjugator=tuple(range(j-1,i,-1))
        pure[i,j]=wm(conjugator,(i,i),wi(conjugator))
a12,a13,a23,a24,a34=[pure[k] for k in [(1,2),(1,3),(2,3),(2,4),(3,4)]]
pairs=[(a12,wm(a23,a24)),(wm(a13,a23),a34),(a23,a34),(wm(a12,a13),wm(a24,a34)),(a12,a23)]
table=[];lengths=[]
for u,v in pairs:
    words=components(u,v)
    table.append([apply_braid(w,inputs)[0][0][5] for w in words])
    lengths.append([len(w) for w in words])
signs=[1,1,-1,-1,-1]
constraint=[sum(s*row[j] for s,row in zip(signs,table)) for j in range(4)]
assert table==[[1,0,1,0],[-2,-1,0,0],[0,0,0,0],[0,2,-1,0],[0,0,0,0]]
assert constraint==[-1,-3,2,0]
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
correct=[1,-1,-1,-1]
assert all(dot(row,correct)==0 for row in [duality,hexagon,constraint])
bad=[1,0,3,0]
assert dot(duality,bad)==0 and dot(hexagon,bad)==0 and dot(constraint,bad)==5
controls.append({'name':'Two-cycle and hexagon alone do not force the pentagon coefficient','candidate_beta_r_s_t':bad,'duality':dot(duality,bad),'hexagon':dot(hexagon,bad),'pentagon':dot(constraint,bad),'expected_rejection_observed':True,'scope':'Linearized necessary constraints, not an actual GT element.'})
assert dot(constraint,bad)%5==0
controls.append({'name':'Reduction modulo five conceals the obstructing integer five','integer_obstruction':5,'reduction_modulo_five':0,'consequence':'A mod-5 calculation alone cannot supply injectivity of multiplication by five on profinite integers.'})
reversed_signs=[1,1,1,-1,-1]
bad_table=[list(row) for row in table];bad_table[0][0]+=1
bad_constraint=[sum(s*row[j] for s,row in zip(signs,bad_table)) for j in range(4)]
assert bad_constraint!=constraint and dot(bad_constraint,correct)!=0
controls.append({'name':'A perturbed selected coefficient fails the known solution','perturbed_first_beta_coefficient':bad_table[0][0],'expected_rejection_observed':True})
result={'identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_III_C5 / TOME_III_A / root','started_at_utc':started,'completed_at_utc':now(),'status':'PASS','method':'Integer unitriangular matrices extract a selected word coefficient; explicit braid words apply the Artin action. No polynomial-algebra program is imported.','target_words':['xxxy','aabcd'],'duality_row':duality,'hexagon_row':hexagon,'pentagon_table':table,'pentagon_constraint':constraint,'braid_word_lengths':lengths,'negative_controls':controls,'exposure':'Author proof, full code and expected coefficients read before this separate implementation; no blindness or new independent reconstruction claimed.','scope':'Exact selected coefficient controls only. They support, but do not replace, the written universal argument, and do not decide B=0.','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
out=Path(__file__).resolve().parents[1]/'records/C5_root/structural_and_lowcentral_review_01/MATRIX_COEFFICIENT_CONTROL.json'
with out.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps(result,indent=2))
