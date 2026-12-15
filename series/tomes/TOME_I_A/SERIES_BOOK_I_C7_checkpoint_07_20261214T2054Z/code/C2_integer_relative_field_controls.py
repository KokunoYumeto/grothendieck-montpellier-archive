#!/usr/bin/env python3
"""Finite controls, not a proof: two birings on D × {e:e²=0} over F2."""
from pathlib import Path
import datetime,hashlib,json
import numpy as np

def mul_d(a,b):
    # D=F2[e,f]/(e²,f²); basis masks 0,1,2,3 name 1,e,f,ef.
    out=0
    for i in range(4):
        if not (a>>i)&1:continue
        for j in range(4):
            if (b>>j)&1 and not (i&j):out^=1<<(i|j)
    return out

D=np.array([[mul_d(a,b) for b in range(16)] for a in range(16)],dtype=np.uint8)
square_zero=[a for a in range(16) if mul_d(a,a)==0]
assert square_zero==list(range(0,16,2))
# A represented point is encoded by 8*d+s, where its square-zero component is 2*s.
n=128;ids=np.arange(n,dtype=np.uint8);addition=ids[:,None]^ids[None,:]
results=[]
for lam in [0,1]:
    table=np.zeros((n,n),dtype=np.uint8)
    for a in range(n):
        d,e=a>>3,(a&7)<<1
        for b in range(n):
            d1,e1=b>>3,(b&7)<<1
            second=mul_d(d,e1)^mul_d(d1,e)^(mul_d(e,e1) if lam else 0)
            assert second in square_zero
            table[a,b]=8*mul_d(d,d1)+(second>>1)
    assoc_fail=0;dist_fail=0
    # One outer index at a time avoids an unnecessary large broadcast allocation.
    for a in range(n):
        assoc_fail+=int(np.count_nonzero(table[table[a,:],:]!=table[a,table]))
        dist_fail+=int(np.count_nonzero(table[a,addition]!=(table[a,:,None]^table[a,None,:])))
    unit_fail=int(np.count_nonzero(table[8,:]!=ids))+int(np.count_nonzero(table[:,8]!=ids))
    comm_fail=int(np.count_nonzero(table!=table.T))
    projection_fail=0
    for a in range(n):
        for b in range(n):projection_fail+=int((table[a,b]>>3)!=mul_d(a>>3,b>>3))
    kernel_product=int(table[1,2]) # (0,e)*(0,f), with ef ≠ 0 in D.
    item={'lambda':lam,'represented_points':n,'D_elements':16,'square_zero_elements':8,
          'associativity_triples':n**3,'associativity_failures':assoc_fail,
          'distributivity_triples':n**3,'distributivity_failures':dist_fail,
          'commutativity_pairs':n*n,'commutativity_failures':comm_fail,
          'unit_failures':unit_fail,'coordinate_ring_map_failures':projection_fail,
          'product_of_kernel_e_and_f_encoded':kernel_product,
          'kernel_product_is_zero':kernel_product==0}
    assert all(item[k]==0 for k in ['associativity_failures','distributivity_failures','commutativity_failures','unit_failures','coordinate_ring_map_failures'])
    assert kernel_product==(0 if lam==0 else 4)
    results.append(item)
record={'executed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope':'Exhaustive finite-ring controls for the two explicit lambda multiplications. Not a universal classification or formal certificate.',
        'results':results,
        'negative_control':'lambda=1 is still a compatible natural algebra formula, but on this D its coordinate kernel is not square-zero. lambda=0 has the advertised square-zero kernel.'}
target=Path(__file__).resolve().parents[1]/'records/C2_INTEGRATION/INTEGER_RELATIVE_FIELD_CONTROLS.json'
target.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
