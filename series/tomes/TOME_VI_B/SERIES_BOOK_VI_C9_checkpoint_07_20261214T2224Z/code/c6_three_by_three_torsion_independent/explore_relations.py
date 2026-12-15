#!/usr/bin/env python3
"""Independent definitions and exact relation-lattice exploration for B633."""
import itertools, json, collections, pathlib
from flint import fmpz_mat

WORDS=list(itertools.product(range(3), repeat=3))
def aug(f):
    return [[int(f[j]==i)-int(f[0]==i) for j in (1,2)] for i in (1,2)]
def rel(f,g):
    af,ag=aug(f),aug(g)
    out=[]
    for p,q in itertools.product(range(2),repeat=2):
        row=[0]*4
        for i in range(2): row[2*i+q]+=ag[i][p]
        for j in range(2): row[2*p+j]-=af[j][q]
        out.append(row)
    return out
def hnf(rows):
    if not rows:return ()
    h=fmpz_mat(rows).hnf()
    return tuple(tuple(int(h[i,j]) for j in range(4)) for i in range(h.nrows()) if any(h[i,j] for j in range(4)))
def snf(rows):
    if not rows:return []
    s=fmpz_mat(rows).snf()
    return [abs(int(s[i,i])) for i in range(min(s.nrows(),s.ncols())) if s[i,i]]
def main():
    types=collections.Counter()
    defects=[]
    distinct={}
    for i,f in enumerate(WORDS):
        for j,g in enumerate(WORDS):
            rows=rel(f,g)
            key=hnf(rows)
            inv=snf(rows)
            types[tuple(inv)]+=1
            distinct.setdefault(key,[]).append((i,j))
            if any(d%3==0 for d in inv):
                defects.append({"row":f,"column":g,"invariants":inv,"hnf":key})
    out={"definition":"A_f(i,j)=[f(j)=i]-[f(0)=i]; rows are coefficients of A_g^t L-L A_f; indices i,j=1,2.",
         "single_actor_smith_counts":{str(k):v for k,v in sorted(types.items())},
         "distinct_single_actor_relation_lattices":len(distinct),"single_actor_three_defects":defects}
    path=pathlib.Path(__file__).with_name("single_actor_relations.json")
    path.write_text(json.dumps(out,indent=2))
    print(json.dumps({k:v for k,v in out.items() if k!="single_actor_three_defects"},indent=2))
    print("Three-primary single actor cases:",len(defects))
if __name__=="__main__":main()
