#!/usr/bin/env python3
"""All projective mod-3 balanced forms and their literal actor hulls."""
import itertools,json,pathlib,collections
from explore_relations import WORDS,rel,hnf,snf,aug
from flint import fmpz_mat

def norm(v):
    v=tuple(x%3 for x in v)
    if not any(v):return v
    a=next(x for x in v if x)
    return tuple((x*pow(a,-1,3))%3 for x in v)
def matmul(a,b):
    return [[sum(a[i][t]*b[t][j] for t in range(2))%3 for j in range(2)]for i in range(2)]
def transpose(a):return list(map(list,zip(*a)))
def flat(a):return tuple(x for row in a for x in row)
def orbit(v):
    m=[list(v[:2]),list(v[2:])]
    perms=[p for p in WORDS if len(set(p))==3]
    return {norm(flat(matmul(transpose(aug(p)),matmul(m,aug(q))))) for p in perms for q in perms}
def main():
    forms=sorted({norm(v)for v in itertools.product(range(3),repeat=4)if any(v)})
    relations={(i,j):rel(f,g)for i,f in enumerate(WORDS)for j,g in enumerate(WORDS)}
    outputs=[]
    for v in forms:
        acts=[(i,j)for (i,j),rows in relations.items()if all(sum(a*b for a,b in zip(row,v))%3==0 for row in rows)]
        rows=[row for a in acts for row in relations[a]]
        inv=snf(rows)
        outputs.append({"form":v,"rank_mod_three":1 if (v[0]*v[3]-v[1]*v[2])%3==0 else 2,
                        "orbit_representative":min(orbit(v)),"orbit_size":len(orbit(v)),
                        "actor_indices":acts,"hull_order":len(acts),"integral_h2_invariants":inv,"rational_h2_rank":4-len(inv)})
    out={"definitions":"All nonzero 2 by 2 matrices over F3 modulo scalar; every actor among T3 x T3 satisfying A_tau^t L=L A_sigma; row/column permutations used only for orbit labels.",
         "projective_line_count":len(forms),"hulls":outputs}
    p=pathlib.Path(__file__).with_name("mod_three_hulls.json")
    p.write_text(json.dumps(out,indent=2))
    reps=[x for x in outputs if tuple(x["form"])==tuple(x["orbit_representative"])]
    for x in reps:
        print({k:v for k,v in x.items()if k!="actor_indices"})
    print("Line/orbit counts",len(forms),len(reps))
if __name__=="__main__":main()
