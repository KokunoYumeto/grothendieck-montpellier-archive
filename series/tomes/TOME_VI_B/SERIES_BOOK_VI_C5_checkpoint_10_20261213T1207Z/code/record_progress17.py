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

V=R.parent/'paths'
changes={}
for q in (R/'DIAGRAMS_RECEIPT.json',V/'PATHS_RECEIPT.json'):changes.update(json.loads(q.read_text())['original_changes'])
def add(p,s):
 p=B/p
 with p.open('a') as f:f.write('\n\n## §§4.28–29 · 10 December 2026 · '+NOW+'\n\n'+s.strip()+'\n')
add('TOME_PLAN.md','''Sections 4.28 and 4.29. First replace the source, compare the two diagram models and bound the tests; next pass from words to the specified operations on paths. Chapter 4 remains in progress. Additional pathway work on the marked comparison and the distinction between the actual and ind-models is not counted in the following allocation. The section and complementary paragraph labels are in INVENTORY.tsv.

'''+'\n'.join('- '+k+' ('+x['row']+'): '+x['label'] for k,x in changes.items()))
add('NOTATION.md',r'''In §4.28 a subscript on a diagram localization specifies the testing category. Strict and coherent arrows between constants are different sets. In §4.29 the earlier letters \(\tau,\sigma,\rho\) may be \(w,v,u\); \(I_w\) has vertices \(0,\ldots,|w|\), arrows following the signs. The minus sign requires an arrow in the wide subcategory \(\Sigma\). The marking on verticals is a separate convention. \(C\) is the fibred \(\mathrm{Ch}_\Sigma(X)\), \(C(a,b)\) its strict fibre, and \(C^\Sigma\) its marked-vertical form. \(E_t\) is the fibred total over the opposite integers, \(C_\infty(t)\) the categorical colimit in the direct order. The roof is \(\beta_t=Bi_t(Bq_t)^{-1}\). \(R\) in descent denotes reachability, but \(L,R,P\) together are the left, right and symmetric models. Composition reads in traversal order for words and ordinary function order for maps. See 4.146–156 and records/independent_paths_match/mapping.tsv for the source labels.''')

add('DECISIVE_STEPS.md','''4.132: the alternating fence separates component comparison from fibrancy. A distance of five cannot be replaced by four. The five-vertex adverse control and the original replay are recorded in records/diagrams. 4.135–137: counting strict functors out of a two-generator group costs only a pair of target arrows. A nonzero higher class yields continuum many coherent classes by independent sphere restrictions, retaining the zero class as control. No finiteness of the presentation is inferred. The larger one-shape comparison uses the successor bound and the strict inequality from Cantor.

4.148: contraction must be natural in the order of choices and actual arrows, not merely a separate path for each pair. The clamp and the allocation order give such contractions. 4.151: the square glues at a fixed vertex, moving the outside blocks only. The one-sided and two-sided restrictions agree under the roof by a cartesian arrow. Independent checks include 128176 prefix tests and 1880 transition-square vertices. Radius one at both inputs lands in the dual fence. 4.152: the general fibre assertion needs the comma transitions; evaluation alone would fail for [1] at (1,0). 4.156: the maximum is marked; 0,1,0,1 into the positive interval refutes the analogous marked retraction without the marking condition. See prefix_replay.json and independent_collar_methods/collar_controls.json.''')

add('REFEREE.md','''Local reviews, same model, not the future whole-volume report. (1) Is a strict mapping object computed by fibrancy of the target alone? No, 4.131–132, with a simultaneous witness. (2) Does existence of a local representative imply the displayed category is local? No, see VII 136 in the concordance. (3) Is a finite-substage homotopy automatically compatible on the union? No; 4.148 uses change of basepoint and a section, and the double-index proof controls pairs. (4) Does the interval contraction preserve the marked-vertical action? No, the two maps from ++ to + give the obstruction after 4.147. (5) Is the second cancellation at VII 63 original to this proof? No; explicit editorial credit, printed p.42, and the corrected bilingual alignment. For the precise before/after limits of the frozen work see the two comparison records.''')
add('OPEN_DECISIONS.md','''No new open docket inferred from historical E.26 and E.27. Both have affirmative prior answers. E:DER_LOCALIZERS:B1 remains open for a general class. The ideas involving definability and unbounded right maps have not passed the proof gates. Results on the actual path comparisons do not settle a general colimit-shape criterion or every statement on restricted ladders. The 107 rows in independent_paths_match/hold.tsv record overlap only. See the holds for the missing clause in each. The prescribed results URLs still collide with the literal GitHub test in the supplied checker. The checker is not changed.''')
add('records/HOW_THE_RUN_WORKED.md','''Root: GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI, TOME_VI_B. The two chapter extensions and their resulting changes are documented under records/diagrams and records/paths. Independent same-model checks were frozen before comparison as described there. Editorial transcriptions and source lookups are recorded separately from independent proof events. Hooking a historical assertion to a later proof is a decision for its original ID, not a new theorem. A later draft in an independent folder is not a new inventory verdict. The 68 library links correspond to 63 distinct destinations in both PDFs. No full-volume certification yet.''')

for sub in ('cofinal_independence','constant_ind','b1_next'):
 q=H/sub
 if q.exists():
  t=R.parent/('independent_'+sub);t.mkdir(exist_ok=True)
  for p in q.iterdir():
   if p.is_file() and p.suffix in ('.py','.tex','.log','.sha256','.json','.jsonl','.tsv','.md','.txt'):
    shutil.copy2(p,t/p.name)
d=B.parent/'README.md'
d.write_text('''# Book VI · ongoing edition

Start with TOME_VI_B/TOME.pdf or TOME_VI_B/TOME_WITH_HIS_TEXT.pdf. The two books use the same mathematical source. For build instructions see TOME_VI_B/code/build_editions.py. For the precise state, read the newest numbered outgoing message, PROGRESS_LEDGER.md, and TOME_VI_B/REPORT.md. The reports distinguish work incorporated in the book from unfinished independent drafts. Subsequent checkpoints supersede these working counts. Tome B is unfinished; the stipulated order has not yet brought Tome A into production.
''')

