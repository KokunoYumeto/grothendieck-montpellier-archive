#!/usr/bin/env python3
"""Finite localization definitions and adverse embedded-nilpotent controls."""
from pathlib import Path
import datetime,hashlib,itertools,json
import sympy as sp
R=Path(__file__).resolve().parents[1];out=R/'records/NETWORK_MAIN_CONTROL.json';assert not out.exists()
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
local=[]
for prime,modulus in [(2,4),(3,9)]:
 S=[s for s in range(36) if s%prime];fracs=list(itertools.product(range(36),S))
 killed={a for a in range(36) if any(u*a%36==0 for u in S)}
 image=lambda f:(f[0]*pow(f[1]%modulus,-1,modulus))%modulus
 count=0
 for a,s in fracs:
  for b,t in fracs:
   actual=(a*t-b*s)%36 in killed
   assert actual==(image((a,s))==image((b,t)));count+=1
 local.append({'prime':prime,'expected_local_ring_modulus':modulus,'fractions':len(fracs),'fraction_equivalence_pairs':count,'localized_classes':len({image(f) for f in fracs}),'zero_kernel':sorted(killed),'all_equivalences_match':True})
forward={a:(a%4,a%9) for a in range(36)};assert len(set(forward.values()))==36
for a,b in itertools.product(range(36),repeat=2):
 assert forward[(a+b)%36]==((a+b)%4,(a+b)%9)
 assert forward[(a*b)%36]==((a*b)%4,(a*b)%9)
fibers={b:sum(a%4==b for a in range(36)) for b in range(4)}
assert fibers==dict.fromkeys(range(4),9) and forward[4][0]==0 and forward[4][1]!=0
x,e,z=sp.symbols('x e z');G=sp.groebner([e*e,x*e],x,e,modulus=3)
assert G.reduce(e)[1]!=0 and G.reduce(x*e)[1]==0
H=sp.groebner([e*e,x*e,1-z*x],z,x,e,modulus=3);assert H.reduce(e)[1]==0
local_unit_tests=0
for c0,c1,c2,c3,ce in itertools.product(range(3),repeat=5):
 if c0==0:continue
 b=c0+c1*x+c2*x*x+c3*x*x*x+ce*e
 rem=G.reduce(sp.expand(b*e))[1]
 assert rem!=0 and sp.Poly(rem,e,modulus=3)==sp.Poly(c0*e,e,modulus=3)
 local_unit_tests+=1
obj={'started_at':start,'completed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'worker':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; TOME_I_A; /root','method':'Fraction-equivalence definition of each finite localization; all residue pairs and ring operations; independent symbolic ideal normal forms for embedded nilpotent support.','positive_ring':r'\(A=\mathbf Z/36\mathbf Z\), primes \((2)\), \((3)\), local rings \(\mathbf Z/4\mathbf Z\) and \(\mathbf Z/9\mathbf Z\).','localizations':local,'compatible_germ_families':36,'global_elements':36,'all_family_reconstructions_unique':True,'operation_pairs':1296,'omitted_detector_control':{'drop_prime':'(3)','projection_fiber_sizes':fibers,'nonzero_kernel_witness':4,'injectivity_deliberately_fails':True},'embedded_nilpotent_control':{'ring':r'\(\mathbf F_3[x,e]/(e^2,xe)\)','e_nonzero':True,'e_killed_after_inverting_x':True,'minimal_prime_detection_deliberately_fails':True,'embedded_prime':r'\((x,e)\)','bounded_local_unit_multiplier_checks':local_unit_tests,'all_retain_nonzero_e':True,'exact_reason':r'\(b e=b(0,0)e\); a local unit at \((x,e)\) has nonzero constant term. Thus the embedded-point stalk detects what the generic stalk loses.'},'scope':'Finite controls of the detecting-stalk step and a known CRT case. They are not a proof of arbitrary compatible-germ reconstruction, continuity, or infinite-source assertions. No formal certificate.','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
out.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n');out.chmod(0o444);print(json.dumps({'fraction_equivalence_pairs':sum(x['fraction_equivalence_pairs'] for x in local),'families':36,'operation_pairs':1296,'embedded_unit_checks':local_unit_tests,'adverse_controls':2,'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'completed_at':obj['completed_at']}))
