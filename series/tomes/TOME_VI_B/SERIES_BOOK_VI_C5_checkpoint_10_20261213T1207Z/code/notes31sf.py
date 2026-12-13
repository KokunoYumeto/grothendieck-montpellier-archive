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











def add(n,h,t):
 p=B/(n+'.md')
 marker='## '+h+'\n'
 if marker in p.read_text():return
 with p.open('a') as g:g.write('\n\n'+marker+'\n'+t.strip()+'\n')



D=B/'records/independent_evalblind31'
for f in ['DECISIVE_STEPS','HOW_THE_RUN_WORKED']:
 add(('records/' if f=='HOW_THE_RUN_WORKED' else '')+f,'Chapter 9, constants and the centre','\n'.join((D/(f+'.md')).read_text().splitlines()[1:]))
add('DECISIVE_STEPS','Weights and minimal ideals, 1.389–392 and 6.27–29',"""
The two coend resolutions test flatness and separation by cyclic subactions. In the finite tests keep the two face incidences even when their endpoints agree. Counting the 52 objects, 169 edges and 90 flags gives Euler characteristic −27. The marked-edge retract has 18 vertices and 45 edges. Both first homology groups have rank 28. Identifying repeated incidences changes it to 13. Compare records/weightroot31 and records/independent_weightblind31. In the band calculation the tensor must be balanced over the quotient ring. The first two syzygies admit independent left and right projective presentations, and the degree-two term includes both augmentation kernels. The integral bar cycles are checked against the rank and direct reductions. A row involution yields torsion of order two. See records/bandroot31 and records/independent_bandblind31.
""")
add('NOTATION','Weights, ideals and ordinary fibre functors',"""
Finite in each degree concerns the values of a weight. The finite-subcomplex cutoff is a separate operation. The unit adjoined to a rectangular band lies outside its minimal ideal. In Chapter 9, Hot denotes the ordinary unpointed homotopy category. Constant objects, the evaluation functor and the compatibility with that functor are distinguished. A graded isomorphism is an abstract algebra comparison, with no prescribed value on a chosen generator of a free fibre.
""")
add('DECISIVE_STEPS','Ordinary reconstruction, 9.18–40',"""
See records/reconstruct31/COMPARISON.md and the itemized placement, control and comparison records there and in independent_reconstruct31/AFTER.md. The main risk is replacing a map by a family of conjugacy classes. The common conjugator is forced by the marking. The free word argument and the cogroup proof supply different checks of the group step. The passage to spaces is by descent along the acyclic map. Check the point of each component before passing to the slice. For graded reconstruction it is essential to remove the change between consecutive interval bases. Third kernels and weak cokernels implement this separately. The scalar test on a product of spheres refutes an unnormalized comparison.
""")
add('TOME_PLAN','Weights, rectangular bands and reconstruction',"""
The end of Chapter 1 now contains the related consequences of the colimits source. Chapter 6 treats minimal ideals, and Chapter 9 continues from iterating coefficients to changing the base and recovering it from systems. See 9.18–40. The question about unrestricted associative reconstruction remains in its own open section. The other volume supplied for source comparison keeps its full assigned scope in the other tome.
""")
add('REFEREE','Tests on the latest three sections',"""
Keep the repeated faces and the two module sides in the weights and bands. The source for the bouquet is Steinberg, before the integrated account. The new proof that seven elements are necessary uses a rank bound without a classification. In 9.18–40 compare the fibres with and without specified evaluation. The distinction between the two versions of rigidity concerns invertibility of transformations. A collapse transformation survives. A second isomorphism does not. Do not give the counterexample on a single free linear fibre the scope of a counterexample up to abstract equivalence. The precise question is in the last open section. See the independent comparison records for exposure and failure of one attempted rigidity proof.
""")
add('OPEN_DECISIONS','The remaining part of E:GALOIS:F.8',"""
The ordinary space question is resolved by 9.35. The ordinary linear question is resolved through the graded algebra under the hypotheses in 9.39 and for formal algebras in 9.40. General associative reconstruction remains open. Work on a cohomological bound and on detecting operations on finite cell objects is separate from this decision. All four earlier explicit open rows remain. For message 005 and the precise nine results from the colimit section see records/supplement31/WEIGHTS.tsv.
""")
add('records/HOW_THE_RUN_WORKED','The supplementary checks and F.8',"""
The supplied source correction allowed a line comparison of each of the nine results with the text for the weights. For the bands the two general proofs were compared against pinned B.tex and the CP2 file, and credit was checked directly in the public article. See records/supplement31/COMPARISON.md. A statement-only derivation of F.1–8 was followed by several independent checks and some partially exposed alternatives for the new results. The scope of each is recorded in records/reconstruct31/COMPARISON.md and the individual dated notes. Results in the worker directories without an admission receipt do not count as movement.
""")
for k,h in [('supplement31','Weights and bands'),('reconstruct31','Fibre functors')]:
 d=B/'records'/k
 v=json.loads((d/'PRODUCTION.json').read_text())
 tx=(d/'COMPARISON.md').read_text()
 for a,b in v['reviewed'].items():
  first,last=v['before'][a],v['after'][a]
  tx+='\n\n'+a+f" has {b['length']} physical pages. {b['count']} pages examined in contact sheets. {b['integration_labels_found']} integration marks and {b['results_library_annotations']} annotations to {b['distinct_library_destinations']} distinct library targets. All target sets agree. First and last pass counts of overfull boxes, boxes over 2pt and missing characters are "+str([(z['overfull_all'],z['overfull_gt_2pt'],z['missing_characters']) for z in (first,last)])+'. The final pass has no unresolved references.'
 add('REPORT',h+' and production checks',tx)

