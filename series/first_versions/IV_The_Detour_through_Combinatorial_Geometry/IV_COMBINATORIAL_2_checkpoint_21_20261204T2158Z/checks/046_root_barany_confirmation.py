#!/usr/bin/env python3
from pathlib import Path
from fractions import Fraction as Q
import hashlib,json
R=Path(__file__).resolve().parents[2]; records=[]
# Coarser, independently chosen rational sqrt(3) bound and lower-order Taylor bounds.
rootlo=Q(433,250); assert rootlo*rootlo<3
for delta in [Q(1,10),Q(99,1000)]:
 cosupper=1-delta**2/2+delta**4/24
 sinupper=delta-delta**3/6+delta**5/120
 assert cosupper<1
 # Alternating series at 0<delta<=0.1 give both upper bounds. The cosine
 # difference is negative, so a lower bound for sqrt(3) yields an upper error.
 upper=rootlo*(cosupper-1)/4+sinupper/4-Q(229,1000)*delta
 assert upper<0
 records.append({'name':'rigorous triangle witness','delta':str(delta),'error_upper_bound_exact':str(upper),'error_upper_bound_decimal_for_orientation':float(upper),'triangle':'adjacent sides1,1; included angle pi/3+delta; third side>1 by strict cosine monotonicity'})
assert Q(1,4)-Q(1,10)/4==Q(9,40)>Q(22,100)
assert Q(1,2)-Q(1,10)==Q(2,5)>Q(22,100)
assert Q(22,100)/Q(565,1000)==Q(44,113)>Q(3,10)
# The incorrectly simplified quadratic coefficient is already too small
# using only sqrt(3)>433/250.
coefficient_lower=(rootlo/2+Q(1,20))/4
assert coefficient_lower>Q(2041,10000)
records.append({'name':'conservative replacement and displayed later contradiction','positive_delta_coefficient_lower':'9/40','negative_delta_coefficient_lower':'2/5','chosen_replacement':'11/50','ratio':'44/113 > 3/10','quadratic_coefficient_lower':str(coefficient_lower)})
paths=['external_sources/maps_046/BaranyDolbilin1988.pdf']+[f'tmp/046_primary/BaranyDolbilin1988_page{p:02}.png' for p in [2,4,5]]
d={'status':'CONFIRMED; findings only','reviewer':'root, distinct second reader','records':records,'record_count':len(records),'actual_pdf_pages_text_read':[2,4,5],'actual_pdf_pages_personally_viewed':[2,4,5],'sha256':{p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in paths},'scope':'Exact local Lemma1 counterexample and algebraic compatibility of0.22with the displayed p110contradiction. The entire stability theorem and Lemma2 proof are not claimed independently reread here.'}
(R/'book/checks/046_root_barany_confirmation.json').write_text(json.dumps(d,indent=2)+'\n');print(json.dumps({'status':'PASS','records':records},indent=2))
