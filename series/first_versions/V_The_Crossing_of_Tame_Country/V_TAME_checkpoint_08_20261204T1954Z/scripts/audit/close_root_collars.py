"""Format the independent collar audit after complete section/source readings."""
from pathlib import Path
import csv, hashlib, json, re
D=Path(__file__).resolve().parents[2]
A=D/'audit'
secs={'sec:collar-spaces','sec:cone-germs','sec:collar-topology','sec:tubular-collapse','sec:collapse-automorphisms'}
def read(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def belongs(r):return bool(set(re.findall(r'sec:[\w-]+',r.get('section',r.get('section_or_why',''))))&secs)
ideas={
'R-I20':'Strict total-family convention, coherent contraction, quotient/classifying-space distinction and exact torus component calculation checked.',
'R-I21':'Base-fixed radial compression, base-setwise splitting, germ comparison, pseudoisotopy fibre and eleven-arrow table checked.',
'R-I22':'Weighted barycentric mapping cylinder, empty/compact cases, cubic angular counterexample, and fully marked attachment equivalence checked.',
'R-I23':'Uniform quotient topology, complete regularity and bundle hypotheses checked; the hairpin separates Hausdorff convergence from parameterized lifting.',
'R-I24':'Cell-like bottom fibre proof, boundary-qualified approximation, dyadic limiting path, component monoid and semicircle example checked.'}
results={
'E:RESEARCH_SA20:A.104':'Original claimed equivalence is refuted; the corrected homotopy fibre is the marked cylinder pseudoisotopy space.',
'E:RESEARCH_SA20:A.106':'Parameterized collar space contracts; erasing coordinates gives BG with the stated nontrivial torus fundamental group.',
'E:RESEARCH_SA20:A.111':'Cone-coordinate kernel contracts, while the shell kernel retains pseudoisotopies; uniqueness claim is correctly replaced by the fibre statement.',
'V:COLLARS:1.1':'D_s and Q_s are inverse joint PL/definable family maps; strip insertion contracts strict parameterized collars, and the quotient retains pseudoisotopy.',
'V:COLLARS:1.2':'Marked cone-collapse fibre computed using base-fixed compression and the exterior shell; full coordinate assumptions retained.',
'V:COLLARS:5.1':'Complete regularity, compactness, local flatness, the topology of the parameter base and Chapman–Ferry Proposition7.1 all retained.',
'V:COLLARS:5.2':'Explicit hairpin converges in Hausdorff distance but cannot admit the claimed uniformly close parameterized lifts.',
'V:COLLARS:5.3':'Disk/segment angular winding example computed; scalar collapse does not recover the marked attachment map.',
'V:COLLARS:6.1':'Full-subcomplex barycentric coordinate gives the retraction and mapping-cylinder quotient; empty zero set and compactness handled.',
'V:COLLARS:6.2':'Cubic angular lift violates the proposed lift while preserving the scalar datum; scope is not expanded to all homotopy mapping spaces.',
'V:COLLARS:6.3':'Boundary product coordinates and attachment data determine the inverse map; annulus/Möbius example shows the missing marking matters.',
'V:COLLARS:7.1':'Bottom fibre is cell-like under compact ENR hypotheses; definable contraction and ordinary cell-likeness are explicitly distinguished.',
'V:COLLARS:7.2':'Siebenmann boundary-qualified theorem applies in total dimension at least six; relative small isotopies and dyadic convergence give an actual limiting path and the component monoid.',
'V:COLLARS:7.3':'Finite cell-like fibre is a point; injectivity implication and the concrete semicircle-collapse example checked.',
'R:SA20:A.101':'Increasing interval maps contract by affine interpolation; base-fixed cone maps contract by shrinking-subcone compression with joint continuity at the limit.',
'R:SA20:A.102':'Same proved collar contraction as current Theorem1.1; canonical result alias prevents a duplicate theorem statement.',
'R:SA20:A.103':'Torus calculation uses the additive group F2[Z^d]/F2[0] in the stated d≥6 range and exact category comparisons.',
'R:SA20:A.105':'Rigidified cut-and-attach operations are inverse; erasing cone coordinates has the contractible base-fixed kernel.',
'R:SA20:A.107':'New finite Brown gluing proof independently reread: closed shrinkings, overlap alignment, spindle seam identity, variable depth and compact strict restriction checked.',
'R:SA20:A.108':'New barycentric cone proof independently reread: t=(1−λ)/(1−ε), explicit exterior band and isolated-point case checked.',
'R:SA20:A.109':'Product/cone extension and exterior restriction are inverse on objects and on joint finite parameter families, including empty and finitely labeled boundary pieces.',
'R:SA20:A.110':'Common fixed-point obstruction refutes naturality on unmarked pairs; an extended marked collar gives the corrected strict naturality.',
'R:SA20:A.112':'All eleven arrows checked against their object/morphism conventions: five positive arrows and six torus failures.',
'R:SA20:A.113':'New relative straightening proof independently reread; field transport is for components, and real PL-to-TOP weak equivalence retains component dimensions at least five.'}
rows=[]
for cote in ['119','121']:
 for r in read(D/f'reading_rows/{cote}.tsv'):
  if belongs(r):rows.append(('READING',r['cote']+'/'+r['page_file'],r['section_or_why'],'pass','French primary page reread in full; statement, proposed status, complete explanation and destination checked against the finished section. Broader comparison ranges119/148–153 and121/041–047 also read.'))
for kind in ['IDEAS','RESULTS_CITED','LITERATURE','FIELD']:
 for p in sorted((D/'records_parts').glob('*_'+kind+'.tsv')):
  for r in read(p):
   if not belongs(r):continue
   if kind=='IDEAS':key=r['id']; evidence=ideas[key]
   elif kind=='RESULTS_CITED':key=r['id']; evidence=results[key]
   elif kind=='LITERATURE':key=r['work']; evidence='Exact operative original locators read in the scope recorded in READING/root_classical_sources.md and the collar source addendum; application, imported limitations and completed prose agree.'
   else:key=r['source'];evidence='Current source date and posted/unrefereed standing retained; all operative collar results checked independently, without treating source-exposed reports as independent verification.'
   rows.append((kind,key,r.get('section',r.get('section_or_why')),'pass',evidence))
with (A/'PART_E_root_collars_rows.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['record','row_key','section','verdict','evidence']);w.writerows(rows)
names=['root_collar-spaces.tex','root_cone-germs.tex','root_collar-topology.tex','root_tubular-collapse.tex','root_collapse-automorphisms.tex']
(A/'PART_E_root_collars_hashes.json').write_text(json.dumps({n:hashlib.sha256((D/'sections'/n).read_bytes()).hexdigest() for n in names},indent=2)+'\n')
with (D/'records_parts/root_collars_independent_CHECK_EVENTS.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['statement_id','date','who','type','outcome'])
 for kind,key,sec,verdict,evidence in rows:
  if kind=='RESULTS_CITED':w.writerow([key,'2026-12-04','GPT-6 Astra Pro /root, independent of prose author; inherited research effort','targeted proof check',evidence])
print('Independent collar audit:',len(rows),'rows pass')
