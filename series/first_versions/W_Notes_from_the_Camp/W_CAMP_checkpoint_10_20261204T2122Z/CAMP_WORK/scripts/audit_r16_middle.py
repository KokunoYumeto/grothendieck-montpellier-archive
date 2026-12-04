"""Manually authored independent r16 audit; run once."""
import csv,hashlib
from middle_independent_audit import rows,BASE

p=BASE/'records/READING_119.tsv'
data=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(data[0])
for v in data:
    if v['page_file'] in ['119_scan071.tex','119_scan072.tex']:
        v['section_or_why']='sec:tannakian-reconstruction;sec:fibre-gerbes'
    if v['page_file'] in [f'119_scan{n:03}.tex' for n in range(74,78)]:
        v['section_or_why']='sec:fibre-gerbes'
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
p=BASE/'records/IDEAS_MIDDLE.tsv'
data=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(data[0])
for v in data:
    if v[fields[0]]=='W-M075':v[fields[2]]='sec:tannakian-reconstruction;sec:fibre-gerbes'
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)

rows(
 ['READING_119.tsv','119_scan070.tex','sec:tannakian-reconstruction','PASS','Complete FR/EN paired page independently reread','r16 complete224lines','Monoid representations, coefficient relations and tensor transformation sheaves are developed with explicit abelian/exact/finite-fibre hypotheses.','None'],
 ['READING_119.tsv','119_scan071.tex — reconstruction part','sec:tannakian-reconstruction','REPAIRED','Complete FR/EN paired page independently reread','r16 complete; r17 identified for torsor continuation','Affine monoid reconstruction and the finite-dimensional restriction are covered; the fibre-functor/torsor portion continues in r17.','Added sec:fibre-gerbes to the page locator.'],
 ['READING_119.tsv','119_scan072.tex — reconstruction part','sec:tannakian-reconstruction','REPAIRED','Complete FR/EN paired page independently reread','r16 complete','The literal internal-Hom condition is correctly countered by finite nonnegative-graded spaces. Strong tensor compatibility and rigidity are explicit.','Added sec:fibre-gerbes for the torsor part.'],
 ['READING_119.tsv','119_scan073.tex','sec:tannakian-reconstruction','PASS','Complete FR/EN paired page independently reread','r16 complete','Finite-type/tensor-generator and faithful-flat/closed-immersion criteria are given in the correct contravariant direction. The GL2 examples distinguish full faithfulness from subquotient generation.','None'],
 ['READING_66.tsv','66_scan004.tex topic22 — reconstruction strand','sec:tannakian-reconstruction','PASS','Complete FR/EN page independently reread; topic22 selected','r16 complete','The programme request is developed through a full coefficient construction and worked grading examples; other topics on this page remain separate audit assignments.','No whole-page pass is claimed here.'],
 ['IDEAS_ROOT.tsv','W-R16','sec:tannakian-reconstruction','PASS','119/070–072 full paired reading','r16 complete','Coend relations, coalgebra structure, finite-stage reconstruction, bialgebra multiplication and duality inverse all check. Both Z and N grading calculations are exact.','None'],
 ['IDEAS_ROOT.tsv','W-R17','sec:tannakian-reconstruction','PASS','119/071–073 full paired reading','r16 complete','The two categorical criteria and the GL2/PGL2 and diagonal Gm calculations retain all hypotheses. Endomorphisms are understood scheme-theoretically, including over finite fields.','None'],
 ['IDEAS_MIDDLE.tsv','W-M075 — reconstruction portion','sec:tannakian-reconstruction','REPAIRED','66/004 topic22 paired','r16 complete','The promised weight/fibre reconstruction is explicit; gerbes continue in r17.','Replaced obsolete sec:research-programme locator by reconstruction and fibre-gerbes.'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Saavedra1971Representations','sec:tannakian-reconstruction','PASS','All four supplied public offprint pages119/070–073 FR/EN independently reread','r16 complete','The exact historic assertions are distinguished from the modern rigidity correction. The footnote definition of internal Hom really is too weak.','None'],
 ['LITERATURE_ROOT.tsv','MilneTannakian2026 — II reconstruction','sec:tannakian-reconstruction','PASS','Complete printed91–107 independently read, including both finite-stage arguments and II5.1 proof','r16 complete','The coend formulas and reconstruction argument agree with the source in the finite-length setting. Faithful flatness over a commutative Hopf subalgebra remains a named standard input, not a proof supplied by this audit.','Source preliminary II3.6 overstates noetherianity for finite intersections; only its valid finite-length application is used.'],
 ['FIELD_ROOT.tsv','Milne Tannakian categories — reconstruction scope','sec:tannakian-reconstruction','PASS','Front matter November7,2026 and complete II91–107 read; author source identified','r16 final paragraph; ROOT_SEARCH_LOG family query','A current synthesis of classical results is presented as such. The arXiv family query and unrelated excluded1-motive lead are recorded; no claim of an exhaustive literature search or of new reconstruction is made.','None'])

p=BASE/'literature_cache/Milne_2026_Tannakian.pdf';b=p.read_bytes()
with (BASE/'records/FETCHED_SOURCES_MIDDLE.tsv').open('a',newline='') as f:
    csv.writer(f,delimiter='\t',lineterminator='\n').writerow(['CAMP_WORK/literature_cache/Milne_2026_Tannakian.pdf','https://www.jmilne.org/math/Books/tcbook.pdf',hashlib.sha256(b).hexdigest(),len(b),'Independent r16 audit: complete printed91–107; both finite-stage proofs, coend/bialgebra/Hopf reconstruction and II5.1 proof. Broader preliminary II3.6 needs finite-length qualification for the displayed intersection argument.'])
