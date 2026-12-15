#!/usr/bin/env python3
from pathlib import Path
from datetime import datetime, timezone
from itertools import combinations_with_replacement
from hashlib import sha256
from math import comb
import json
import sympy as sp

B=Path(__file__).resolve().parents[1]
R=B/"records"
u,v,p,q,x,y=sp.symbols("u v p q x y")
f=sp.Poly(sp.expand((u*x+v*y)**3*(p*x+q*y)),x,y)
coords=[sp.expand(f.coeff_monomial(x**(4-i)*y**i)/comb(4,i)) for i in range(5)]
pairs=list(combinations_with_replacement(range(5),2))
images=[sp.Poly(sp.expand(coords[i]*coords[j]),u,v,p,q) for i,j in pairs]
monomials=sorted(set().union(*(set(z.monoms()) for z in images)))
M=sp.Matrix([[z.coeff_monomial(m) for z in images] for m in monomials])
kernel=M.nullspace()
expected=sp.Matrix([1 if ij==(0,4) else -4 if ij==(1,3) else 3 if ij==(2,2) else 0 for ij in pairs])
assert M.rank()==14 and len(kernel)==1 and M*expected==sp.zeros(len(monomials),1)
assert kernel[0]==expected/3
cases=[]
for n in range(2,15):
    for m in range(n):
        corrected=[(2*(n-m-k),2*(m+k)) for k in range(1,n//2-m+1)]
        admissible=[(2*n-2*s,2*s) for s in range(m+1,n//2+1)]
        assert corrected==admissible
        assert all(a>=b>=0 and a+b==2*n for a,b in corrected)
        printed=[(2*(n-m-k),2*(m+k)) for k in range(1,n//2+m+1)]
        invalid=[pair for pair in printed if not(pair[0]>=pair[1]>=0)]
        assert [pair for pair in printed if pair not in invalid]==corrected
        cases.append({"n":n,"m":m,"corrected_partitions":corrected,
                      "printed_out_of_partition_indices":invalid})
out=R/"KADISH_LANDSBERG_PROP1_6_INDEX_ROOT_CONTROL_01.json"
record={"recorded_at_utc":datetime.now(timezone.utc).isoformat(),
    "credit":"GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root; TOME_I_B",
    "effort":"not exposed","example":{"n":4,"m":1,"source_dimension":15,
    "target_monomials":[list(m) for m in monomials],"source_pairs":pairs,
    "matrix":[[str(c) for c in row] for row in M.tolist()],
    "rank":14,"kernel_dimension":1,"kernel":[str(z) for z in expected]},
    "all_index_cases":cases,"case_count":len(cases),
    "all_checks_passed":True,
    "scope":"An indexing correction: the printed upper limit includes nonpartitions. If those symbols are silently declared zero, the surviving direct sum is already the corrected one. No stronger failure or change to the set-theoretic assertion is claimed.",
    "source_pdf_sha256":"599486883d141d224fd40155ff9533b09d500cc48c2f5281e10ab49636e1e7cd",
    "code_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
    "strict_movement_added":0}
serialized=json.dumps(record,ensure_ascii=False,indent=2)+"\n"
with out.open("x") as h:h.write(serialized)
out.chmod(0o444)
print(json.dumps({"case_count":len(cases),"rank":14,"kernel_dimension":1,
    "sha256":sha256(out.read_bytes()).hexdigest()},indent=2))
