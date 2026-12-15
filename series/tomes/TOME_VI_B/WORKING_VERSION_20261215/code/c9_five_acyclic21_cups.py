#!/usr/bin/env python3
"""Extend the fresh five-chain census to20 and21 arrows; keep its full stream."""
from c9_five_chain_cups import PAIRS,TRIPLES,weak_compositions,check,orbit_key
from itertools import product,combinations
from pathlib import Path
import hashlib,json,time

B=Path(__file__).resolve().parents[1]
def main():
 summary={'method':'Fresh Cartesian typed-product enumeration with a preliminary strict associativity check, followed by every identity-inclusive associativity equation, normalized differentials, full F2 H2 basis and all ordered product primitives. Historical code unavailable and not claimed rerun. No previously completed18/19-arrow run is repeated.',
  'credit':'GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI_C9',
  'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
  'checker_sha256':hashlib.sha256((B/'code/c9_five_chain_cups.py').read_bytes()).hexdigest(),
  'pair_order':PAIRS,'levels':{}}
 for total in (20,21):
  start=time.monotonic();raw=good=assoc=allproducts=0;profiles=[];survivors={}
  stream=B/f'work_notes/c9_five_acyclic{total}_tables.jsonl'
  with stream.open('w') as f:
   for excess in weak_compositions(total-15,10):
    h=dict(zip(PAIRS,(x+1 for x in excess)));h.update({(i,i):1 for i in range(5)})
    if not(h[0,1]>=2 and h[3,4]>=2 and(h[1,2]>1 or h[2,3]>1)):continue
    profile=tuple(h[p] for p in PAIRS)
    slots=[(i,j,k,a,b) for i,j,k in TRIPLES for a in range(h[i,j]) for b in range(h[j,k])]
    ix={s:j for j,s in enumerate(slots)}
    equations=[]
    for i,j,k,l in combinations(range(5),4):
     for a,b,c in product(range(h[i,j]),range(h[j,k]),range(h[k,l])):
      equations.append((ix[i,j,k,a,b], [ix[i,k,l,u,c] for u in range(h[i,k])],
                        ix[j,k,l,b,c], [ix[i,j,l,a,v] for v in range(h[j,l])]))
    pr=pg=0
    for values in product(*(range(h[i,k]) for i,j,k,a,b in slots)):
     raw+=1;pr+=1
     if any(values[lefts[values[ab]]]!=values[rights[values[bc]]]
       for ab,lefts,bc,rights in equations):continue
     r=check(h,slots,values);assert r is not None
     good+=1;pg+=1;assoc+=r['associativity_equations'];allproducts+=len(r['ordered_products'])
     dim=r['chain_dimensions'];rank=r['boundary_ranks']
     betti1=dim[1]-rank[0]-rank[1];betti2=dim[2]-rank[1]-rank[2]
     assert betti2==len(r['H2_basis'])
     row=dict(profile=profile,composition=list(values),betti1=betti1,betti2=betti2,
              H2_basis=r['H2_basis'],ordered_products=r['ordered_products'])
     f.write(json.dumps(row,separators=(',',':'))+'\n')
     if betti1==0 and betti2==1:
      key=(profile,orbit_key(h,slots,values))
      if key not in survivors:survivors[key]=row
    profiles.append({'profile':profile,'raw_assignments':pr,'associative_tables':pg})
  expected={20:(100,1426,56),21:(385,27546,472)}[total]
  assert (len(profiles),good,len(survivors))==expected
  level={'profile_count':len(profiles),'profiles':profiles,'raw_assignments':raw,
   'associative_tables':good,'H1_zero_H2_one_orbits':len(survivors),
   'zero_squares_on_these_orbits':len(survivors),
   'typed_associativity_checks_all_tables':assoc,'all_ordered_basis_products':allproducts,
   'survivor_certificates':list(survivors.values()),
   'table_stream':str(stream.relative_to(B)),'table_stream_sha256':hashlib.sha256(stream.read_bytes()).hexdigest(),
   'elapsed_seconds':time.monotonic()-start}
  summary['levels'][str(total)]=level
  print(json.dumps({k:v for k,v in level.items() if k not in ('profiles','survivor_certificates')}) ,flush=True)
 summary['status']='PASS'
 dest=B/'work_notes/c9_five_acyclic21_cups.json'
 dest.write_text(json.dumps(summary,indent=2)+'\n')
 print(dest,flush=True)
if __name__=='__main__':main()
