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











Z=Path(__file__).resolve().parents[1]/'records/strataDE32'
N=B/'records/strata32';N.mkdir(exist_ok=True)
scope="""prop:de32-tests|r|On a small poset both lifting tests reduce to weak contractibility of explicit intersections with a fibre, including the empty-source convention.|Maltsiniotis2020
prop:de32-readings|r|The incoming comparison must retain the upstairs object. For open sieves the point above another belongs to the closure of the lower point.|GrothendieckDerivateursXII
prop:de32-diamond|o|The four-point diamond is minimal over the interval for simultaneous properness and smoothness without opcartesian lifts. Its cone projection also fails local triviality.|Maltsiniotis2020
thm:de32-ambient|o|The comparison for finite products agrees with proper direct image for the stated coefficients. A point of the edge already separates the two operations for a general map.|Lurie2009HigherTopos HaineBC32
prop:de32-cisinski|k|The strongly proper and smooth factorization represents a locally constant fibration by a specified comparison on the fibres.|Cisinski2006 Quillen1973
thm:de32-alternation|r|Alternating free replacements preserve weak equivalence on each fibre of a weak fibration, and always give both homotopy lifting tests at the limit.|Cisinski2006 Quillen1973
prop:de32-limit|o|A fully faithful inclusion of finite bifibrations can destroy a universal lift. Preservation of the two classes of lifts suffices in a filtered diagram.|Quillen1973
prop:de32-types|r|The horizontal map fixes the order of the fibre comparison in XI and the factorization in XVI restricts its second factor. The fork detects failure after one replacement.|Cisinski2006"""
(Z/'scope.txt').write_text(scope+'\n')
src={
'D.3':('prop:de32-tests','D.tex 49–62 agrees in each direction. The comma proof gives the full small-poset result. Nonempty disconnected lifts fail.'),
'D.5':('prop:de32-diamond','D.tex 101–110. The endpoints separate the three implications. The strict base change for the inclusion at zero is the map from a pair to a singleton. The same example checks failure of constructibility.'),
'D.6':('prop:de32-diamond','D.tex 112–121. The proper smooth fibration has a contractible outgoing category without a least element. The cone calculation at the vertex distinguishes local product structure. Minimality is added over the one-arrow base only.'),
'D.7':('prop:de32-tests','D.tex 123–128. The empty case is vacuous. Zigzags give exactly a union of components for a map satisfying both tests. The closure tests are equivalences for full inclusions.'),
'D.8':('thm:de32-ambient','D.tex 130–139. The minimum pulls a diagram back from the Alexandrov model. On a product stratum it factors through the first projection. Applying proper base change twice avoids an unjustified point-detection assumption on arbitrary stable coefficients. Updated published locator for Haine.'),
'D.9':('prop:de32-readings','D.tex 142–147. Two original formulas have their mathematical types corrected. The alternative letters on the manuscript are retained in the reader edition. The two-element order and the discrete category on two objects distinguish the conventions.'),
'E.2':('prop:de32-cisinski','E.tex 41–46 agrees. Cisinski 5.3.14, with 5.3.13, 6.4.8 and 6.4.16, supplies this factorization. Quillen B applies after the comma comparison on every strict fibre.'),
'E.3':('thm:de32-alternation','E.tex 48–63 agrees. Both the stagewise argument and the final comparison over the base are given. The total assertion already appears in prop:raw-comma-alternation. Only the additional lifting and fibre statements are proved here.'),
'E.4':('prop:de32-limit','E.tex 65–73. The growing lower chain loses its largest element. The independent dual form loses a least upper object. The correction requires preservation of both classes of lifts as a sufficient condition.'),
'E.12':('prop:de32-types','E.tex 247–255. The normalized types agree. The superscript letters in XI are not determined securely by the scan. The fork excludes a strict inference. The former question E.11 itself has a separate negative solution in thm:strict-local-system-negative.')}
save(Z/'PLACEMENT.tsv',[dict(eid='E:STRATA:'+k,label=v[0],comparison=v[1]) for k,v in src.items()])
(Z/'addition.bib').write_text(r"""@article{HaineBC32,
 author={Haine, Peter J.},
 title={From nonabelian basechange to basechange with coefficients},
 journal={Journal of Pure and Applied Algebra},
 volume={229}, year={2025}, pages={107993},
 doi={10.1016/j.jpaa.2025.107993},
 url={https://math.berkeley.edu/~phaine/files/basechange-published.pdf},
 annotation={Corollary 3.2 p.~21, Proposition 3.8 p.~22, Examples 3.14 and 3.18 pp.~24--25.},
 keywords={verified}}
""")

