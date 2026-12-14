"""Definition-level finite controls of the Hopf square-zero obstruction.
Independent checker script; no target or root control code is imported.
"""
from itertools import product
import json,datetime,hashlib
from pathlib import Path
start=datetime.datetime.now(datetime.timezone.utc).isoformat()
rows=[]
for p in [2,3,5]:
 for n in [0,1,2,3]:
  V=list(product(range(p),repeat=n));bad=0;first=None
  for u in V:
   for v in V:
    c=tuple((u[i]*v[j]+v[i]*u[j])%p for i in range(n) for j in range(n))
    if any(c):bad+=1;first=first or {'u':u,'v':v,'cross_tensor':c}
  predicted=(n==0 or (n==1 and p==2));assert (bad==0)==predicted
  rows.append({'characteristic':p,'square_zero_dimension':n,'tested_pairs':len(V)**2,'nonzero_required_cross_tensors':bad,'first_obstruction':first,'passes_all_pairs':predicted})
# Degree <q interpolation over a nontrivial finite coefficient field.
inter=[]
for p,c in [(2,1),(3,2)]:
 # p=2: T^2=T+1; p=3: T^2=2.
 def add(x,y):return ((x[0]+y[0])%p,(x[1]+y[1])%p)
 def scale(a,x):return ((a*x[0])%p,(a*x[1])%p)
 C=list(product(range(p),repeat=2));accepted=0
 for coeff in product(C,repeat=p):
  values=[]
  for a in range(p):
   value=(0,0)
   for x in reversed(coeff):value=add(scale(a,value),x)
   values.append(value)
  base_values=all(v[1]==0 for v in values);base_coeff=all(v[1]==0 for v in coeff)
  assert base_values==base_coeff
  accepted+=base_values
 inter.append({'base_order':p,'coefficient_field_order':p*p,'polynomials':len(C)**p,'accepted_base_coefficient_polynomials':accepted})
out={'start':start,'end':datetime.datetime.now(datetime.timezone.utc).isoformat(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'hopf_cross_tensor_tests':rows,'interpolation_tests':inter,'failures':0,'limits':'Finite definition-level controls only. The full universal proof is the separate symbolic review; these tests do not prove the theorem for arbitrary fields or algebras.'}
R=Path(__file__).resolve().parents[1];(R/'records/C2_INTEGRATION/INTEGER_FIELD_DISTINCT_CONTROLS.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'pairs':sum(r['tested_pairs'] for r in rows),'polynomials':sum(r['polynomials'] for r in inter),'failures':0}))
