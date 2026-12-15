#!/usr/bin/env python3
"""Exact arithmetic controls for the two released strict-gate witnesses."""
from datetime import datetime, timezone
from pathlib import Path
from math import comb
import hashlib
import json

root=Path(__file__).resolve().parents[1]
out=root/"records/independent/GCT_UNIFORM_SECOND_COMPARISON_CONTROLS.json"
if out.exists():
    raise SystemExit("Refusing to overwrite a frozen comparison control file.")
started=datetime.now(timezone.utc).isoformat(timespec="microseconds")

def cutoff(m):
    candidates=[]
    for b in range(1,m+1):
        q=(m-1)//b
        val=(b*m-b*(b-1)//2+(q+1)*m-b*q*(q+1)//2+(b-1)*q-1)
        candidates.append((val,b))
    return min(candidates)

def tree(m,k,s):
    candidates=[]
    for p in range(k-1):
        q=k-2-p
        for u in range(s):
            v=s-1-u
            val=comb(m+p,p)*comb(5-k+u,u)+comb(m+q,q)*comb(5-k+v,v)-1
            candidates.append((val,p,q,u,v))
    return min(candidates)

def old_c(r):
    return 3 if 17<=r<=34 else 1

records=[]
for m,n,d,lam,expected in [
    (17,35,7,(191,26,26,2),(114,(1014,368,53))),
    (35,50,7,(108,96,96,50),(328,(40424,4667,715))),
]:
    nm,b=cutoff(m)
    trees=[tree(m,k,lam[k-1]) for k in (2,3,4)]
    assert nm==expected[0]
    assert tuple(v[0] for v in trees)==expected[1]
    checks={
      "partition": all(lam[i]>=lam[i+1]>0 for i in range(3)),
      "size": sum(lam)==n*d,
      "m_at_least_17":m>=17,
      "square_threshold":n*n>2*m*m-m+1,
      "below_upper_cutoff":n<nm,
      "degree_at_least_6":d>=6,
      "old_fourth_row":lam[3]>=old_c(n)+1,
      "old_first_row":lam[0]>=d*(n-m)+old_c(m)+1,
      "old_mixed_trees":all(n<t[0] for t in trees),
    }
    assert all(checks.values())
    exclusions={
      "new_fourth_row_exclusion":lam[3]<=3,
      "new_first_row_exclusion":lam[0]<=d*(n-m)+3,
    }
    assert any(exclusions.values())
    records.append({
      "m":m,"n":n,"d":d,"lambda":lam,
      "N_m":nm,"minimizing_b":b,
      "T_k_values":[t[0] for t in trees],"T_k_minimizers":[t[1:] for t in trees],
      "old_c_m":old_c(m),"old_c_n":old_c(n),
      "old_first_row_minimum":d*(n-m)+old_c(m)+1,
      "new_first_row_minimum":d*(n-m)+4,
      "old_gate_checks":checks,"new_exclusions":exclusions,
    })
finished=datetime.now(timezone.utc).isoformat(timespec="microseconds")
data={
 "model_credit":"GPT-6 Astra (OpenAI), ChatGPT Pro mode",
 "phase":"Post-FINAL inherited-proof-exposed comparison",
 "started_utc":started,"completed_utc":finished,
 "records":records,
 "scope":"Exact arithmetic of the two strict-gate examples; ambient positivity is proved in the comparison text, and the all-size theorem does not depend on these finite controls.",
}
out.write_text(json.dumps(data,indent=2)+"\n")
print(json.dumps(data,indent=2))
print("SHA256 "+hashlib.sha256(out.read_bytes()).hexdigest())

