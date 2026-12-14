from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'












v=B/'records/weak27'
p=B/'chapters/weak_localizers.tex'
t=p.read_text()
mark=r'\section{An open implication for intrinsic cofibrations}'
assert t.count(mark)==1 and 'A reduction to relative folds' not in t
t=t.replace(mark,(v/'folds.tex').read_text()+'\n\n'+mark)
t=t.replace('common source admitting no finite dimensional CW model. Whether','common source admitting no finite dimensional CW model. Equivalently,\nthe unresolved step is universality of the relative folds above. Whether')
p.write_text(t)
a='A split intrinsic weak cofibration suffices for the remaining test via its relative fold. The CP-infinity calculation excludes the proposed bounded cone argument and the four point lattice excludes a purely formal pushout comparison. Neither is asserted to refute the absolute implication.'
q=B/'CHECK_EVENTS.tsv';z=rows(q)
z.append(dict(statement_id='rem:wk27-scope',date=NOW,who=BASE+'root, coeffverify28 and wrestricted28',type='targeted proof check',outcome=a+' See records/weak27/folds.tex, records/independent_implicit28 and records/independent_restricted28/DIAMOND.md.',original_statement_id='E:RESIDUE:B.10'))
save(q,z)
for file,key,col in [('INVENTORY','printed_label','reason'),('PROVENANCE','statement','new_and_whose'),('SOURCE_TIERS','printed_label','basis')]:
 q=B/(file+'.tsv');z=rows(q)
 for r in z:
  if 'rem:wk27-scope' in r[key]:
   r[col]+=' '+a
   if file=='PROVENANCE':
    r['locators']+=' Hatcher, §3.1 pp. 203–204, Proposition 3.10 p. 210, Theorem 3.19 p. 220.'
    r['sources']+='; Hatcher2002'
    r['names']+='; Allen Hatcher'
 save(q,z)
q=B/'LITERATURE.tsv';z=rows(q)
for r in z:
 if r['key']=='Hatcher2002':
  r['scope']+=' Chapter 7 finite cone obstruction, §3.1 pp. 203–204, Proposition 3.10 p. 210 and Theorem 3.19 p. 220.'
save(q,z)
extra='The three unnumbered arguments following Corollary 7.33 are additional work in the current run. '+a+' The relative-fold reduction and the ideal obstruction are due to coeffverify28. The four-object limitation was supplied by wrestricted28. The earlier tentative vector-space construction fails the opposite-composites test and is not used. I checked the fibrewise path pullback, strictification by simplex categories and the successive extension by zero. These tests also work when the starting space has multiple components. In the finite construction, products with positive-degree classes vanish on each attaching base because each class extends to its own cone. The diagonal obstruction is already visible on a finite projective space of dimension at least the proposed bound. For the Boolean lattice each of the two marked maps fails to be intrinsic when applied to the other.'
for q in [v/'COMPARISON.md',B/'NEW_FINDINGS.md',B/'DECISIVE_STEPS.md',B/'REPORT.md',B/'records/HOW_THE_RUN_WORKED.md',B/'OPEN_DECISIONS.md']:
 with q.open('a') as g:g.write('\n\n### The remaining fold comparison\n\n'+extra+'\n')
shutil.copy2(B/'build/BUILD_AUDIT.json',v/'BEFORE_FOLDS_BUILD.json')
js(v/'FOLDS.json',dict(at=NOW,sha256=sha(p),scope=extra))
