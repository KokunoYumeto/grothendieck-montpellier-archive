"""Manually authored independent r17 audit; run once."""
import csv,hashlib
from middle_independent_audit import rows,BASE

p=BASE/'records/READING_119.tsv'
data=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(data[0])
for v in data:
    if v['page_file']=='119_scan076.tex':v['section_or_why']='sec:fibre-gerbes;sec:tate-triples'
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
p=BASE/'records/IDEAS_MIDDLE.tsv'
data=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(data[0])
for v in data:
    if v['id']=='W-M067':v['section']='sec:topos-points;sec:fibre-gerbes'
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
p=BASE/'records/LITERATURE_ROOT_ADDITIONS.tsv'
data=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(data[0])
for v in data:
    if 'Tensor-catégories et dualité' in v['work']:
        v['statement_used']='Gerbes of fibre functors, general-base ind construction, motivic commutativity-sign modification and isocrystals; full four-page public offprint.'
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)

rows(
 ['READING_119.tsv','119_scan071.tex — torsor part','sec:fibre-gerbes','PASS','Complete FR/EN paired page independently reread','r17 complete278lines','Isom=Hom, faithful-flat representability, torsor equivalence and fppf/étale improvements are covered with the correct finite-presentation/smoothness hypotheses.','Locator repaired in r16 audit.'],
 ['READING_119.tsv','119_scan072.tex — fibre-functor part','sec:fibre-gerbes','PASS','Complete FR/EN paired page independently reread','r17 complete','The finite-dimensional fibre-functor stack and torsor description are developed, with scheme-valued finite projective fibres.','Locator repaired in r16 audit.'],
 ['READING_119.tsv','119_scan074.tex','sec:fibre-gerbes','PASS','Complete FR/EN paired page independently reread','r17 general-base paragraphs','Scalar extension by module objects and the Hom characterization of M tensor X match the source. The large representation category is not mistakenly called rigid.','Locator repaired in r16 audit.'],
 ['READING_119.tsv','119_scan075.tex','sec:fibre-gerbes','PASS','Complete FR/EN paired page independently reread','r17 gerbe equivalence and ind construction','The contravariant2-equivalence and Ind(C0) comparison are retained. The essential End(unit)=k qualification is supplied with an explicit identity/conjugation counterexample.','Locator repaired in r16 audit.'],
 ['READING_119.tsv','119_scan076.tex — algebraic-gerbe portion','sec:fibre-gerbes','REPAIRED','Complete FR/EN paired page independently reread','r17 finite-extension and proalgebraic paragraphs','Finite tensor generation is used for finite-presentation spreading and a closed point. The broader ind-category question is not claimed solved by this argument. Motive signs are handled separately in r19.','Added sec:tate-triples for the latter half of the page.'],
 ['READING_119.tsv','119_scan077.tex','sec:fibre-gerbes','PASS','Complete FR/EN paired page independently reread','r17 full slope1/2 worked example','MA=A sigma(M), the cyclic quaternion relation and reduced-norm parity calculation check. Faithfulness and categorical dimension contradict a Qp-valued fibre. The prodiagonalizable band is distinguished from neutral rational gradings.','None'],
 ['READING_66.tsv','66_scan003.tex topic14 — fibre-functor portion','sec:fibre-gerbes','PASS','Complete FR/EN page independently reread','r17 opening and complete gerbe treatment','Tensor fibre functors are explicitly distinguished from topos points. The stack portion receives a precise gerbe model; the other page topics are separate audits.','No whole-page pass is claimed here.'],
 ['IDEAS_ROOT.tsv','W-R18','sec:fibre-gerbes','PASS','119/071,074–077 complete paired reread','r17 complete','The square-root torsor has equation b²=a because the odd pairing is a^-1. Nontrivial torsors and nonneutral categories are distinguished. The isocrystal division algebra and slope-zero exception are consistent.','None'],
 ['IDEAS_MIDDLE.tsv','W-M067 — tensor-functor/stack portion','sec:fibre-gerbes','REPAIRED','66/003 topic14 paired','r17 complete; topos-points cross-reference','The tensor functor is additional data and its comparisons form a torsor/gerbe. The neighbourhood/topos construction is a separate component, not yet audited here.','Replaced obsolete programme locator by topos-points and fibre-gerbes.'],
 ['IDEAS_MIDDLE.tsv','W-M075 — gerbe portion','sec:fibre-gerbes','PASS','66/004 topic22 paired','r17 complete','Group reconstruction extends to fibre gerbes and general-base ind categories without conflating finite-rank dualizability and arbitrary representations.','Locator repaired in r16 audit.'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Saavedra1971Representations — fibre theorem','sec:fibre-gerbes','PASS','Public offprint119/070–073 complete paired reading','r17 torsor theorem','Theorem1.5,Corollary1.6 and Remark1.7 are used with their actual hypotheses.','None'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Saavedra1971Gerbes','sec:fibre-gerbes','REPAIRED','All four supplied offprint pages119/074–077 independently reread in both languages','r17 complete; r19 sign location identified','The source provides general-base gerbes, algebraicity and isocrystals. Its motive example concerns the commutativity constraint, not a Tate quotient.','Corrected erroneous Tate-quotient description to motivic sign modification.'],
 ['LITERATURE_ROOT.tsv','MilneTannakian2026 — fibre-gerbe scope','sec:fibre-gerbes','PASS','Complete printed117–120,159–161,202–204,217–223 independently read','r17 complete','II8.1 finite-stage flatness proof, IV10.2 proof10.5, and V2.1/2.5 reconstruction are checked. General-base Ind results use the source descent summaries; the full Saavedra thesis and Dieudonné classification are not claimed freshly read.','No source-proof overclaim; finite-length and finite-presentation hypotheses retained.'],
 ['FIELD_ROOT.tsv','Milne Tannakian categories — fibre-gerbe scope','sec:fibre-gerbes','PASS','November7 primary draft; exact proof ranges above','r17 complete; reconstruction-family search audited','The classical gerbe theorem is distinguished from recent synthesis and from stronger unrestricted ind-category questions. Adjacent derived/perverse-sheaf search leads are excluded from proof reliance.','None'])

p=BASE/'literature_cache/Milne_2026_Tannakian.pdf';b=p.read_bytes()
with (BASE/'records/FETCHED_SOURCES_MIDDLE.tsv').open('a',newline='') as f:
    csv.writer(f,delimiter='\t',lineterminator='\n').writerow(['CAMP_WORK/literature_cache/Milne_2026_Tannakian.pdf','https://www.jmilne.org/math/Books/tcbook.pdf',hashlib.sha256(b).hexdigest(),len(b),'Independent r17 audit: printed117–120,159–161,202–204,217–223 complete. II8.1 proof, IV10.2 proof10.5 and V2 gerbe proof checked; full IV10.1/10.3, full Saavedra thesis and classification of isocrystals not claimed independently reread.'])
