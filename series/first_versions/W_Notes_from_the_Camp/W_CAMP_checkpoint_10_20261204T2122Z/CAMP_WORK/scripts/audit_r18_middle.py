"""Manually authored independent r18 audit; run once."""
import csv,hashlib
from middle_independent_audit import rows,BASE

p=BASE/'records/READING_119.tsv'
data=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(data[0])
for v in data:
    if v['page_file']=='119_scan063.tex':v['section_or_why']='sec:tannakian-polarizations;sec:tate-triples'
    if v['page_file'] in [f'119_scan{n:03}.tex' for n in range(66,70)]:v['section_or_why']='sec:tate-triples'
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
p=BASE/'records/LITERATURE_ROOT.tsv'
data=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(data[0])
for v in data:
    if v['work'].startswith('Deligne, P., & Milne'):
        v['where_read']+=' Independent middle audit additionally read complete printed38–50, including the abbreviated4.27 proof; the monograph now supplies a direct polar-decomposition uniqueness argument.'
    if v['work'].startswith('Milne, J. S. (2002)'):
        v['section']='sec:abelian-motives-current'
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)

rows(
 ['READING_119.tsv','119_scan062.tex','sec:tannakian-polarizations','REPAIRED','Complete FR/EN paired page independently reread','r18 complete including amendments','Parity and double-adjoint formulas, positive trace, compatibility and scalar extension check. The sign-class count is now explicitly in the complex sesquilinear setting.','Clarified base extension for positive square roots; added compatible nonisometric rational lines.'],
 ['READING_119.tsv','119_scan063.tex','sec:tannakian-polarizations','PASS','Complete FR/EN paired page independently reread','r18 direct sum/tensor, semisimplicity, scalar-extension and filtered-union paragraphs','The splitting proof uses mixed positivity on the off-diagonal morphism. Line-valued forms continue in r19.','Added sec:tate-triples for Remark1.5.'],
 ['READING_119.tsv','119_scan064.tex','sec:tannakian-polarizations','PASS','Complete FR/EN paired page independently reread','r18 Hodge elements, centre torsor and C2 example','The compact inner-form criterion, H1/H2 formulas, parity z² and symmetric obstruction are retained. The source overstatement about an arbitrary central factor preserving the same polarization is correctly rejected by the C2 calculation.','None'],
 ['READING_119.tsv','119_scan065.tex','sec:tannakian-polarizations','PASS','Complete FR/EN paired page independently reread','r18 complete classification and real fibre-functor paragraph','The historical connected/abelian restriction is identified; the later general compact-band classification and band-preserving rigidity are correctly stated.','Added complete polar-decomposition proof of positive real fibre-functor uniqueness.'],
 ['IDEAS_ROOT.tsv','W-R19','sec:tannakian-polarizations','REPAIRED','119/062–065 paired reading','r18 complete','The sign counterexample, SL2/SU2 matrix calculation and C2 twist all check. Compatibility versus isometry over a proper subfield is now explicit.','Clarified R-square roots and complex isotypic counting; supplied uniqueness mechanism.'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Saavedra1971Polarizations','sec:tannakian-polarizations','PASS','All four supplied public offprint pages119/062–065 independently reread','r18 complete','All homogeneous mathematical strands are preserved, with line-valued extension cross-referred to r19 and the faulty central-factor identification corrected.','None'],
 ['LITERATURE_ROOT.tsv','DeligneMilne2022 — polarizations','sec:tannakian-polarizations','PASS','Complete printed38–50 independently read, all arguments and examples','r18 complete','4.6(b,c) fail for h and -h exactly as stated by the monograph. The corrected mixed-adjoint criterion, semisimplicity, unitary normalization, compact-band classification, Hodge criterion and symmetric realization check. Standard structure of compact real forms is an explicit classical input.','Expanded independent read scope; source4.27 abbreviated uniqueness is filled by the monograph polar decomposition.'],
 ['LITERATURE_ROOT.tsv','MilneTannakian2026 — VI polarizations','sec:tannakian-polarizations','PASS','Complete printed251–263 independently read','r18 complete','The same compatibility defect is independently reproduced; the classification proof uses compatible positive cones and remains valid at the stated scope. Matrix identities BC=I and fixed SU2 shape are verified directly.','No claim that the broader source has been validated in every assertion.'],
 ['LITERATURE_ROOT.tsv','Milne2002Polarizations — locator only','sec:tannakian-polarizations','REPAIRED','No new primary reading claimed for this article in r18','r18 full citation and content comparison','Its substantive quotient/standard-conjecture treatment is in r20, not the present chapter; the r20 source proof audit remains pending.','Removed r18 locator, retained sec:abelian-motives-current.'],
 ['FIELD_ROOT.tsv','Milne Tannakian categories — homogeneous polarization scope','sec:tannakian-polarizations','PASS','Primary November7 draftVI251–263 and Deligne–Milne2022pp38–50 directly compared','r18 complete; ROOT_SEARCH_LOG family query','The current draft is a synthesis, with the exact source compatibility problem retained as a qualification. No priority claim is made for the elementary countercheck.','None'])

with (BASE/'records/FETCHED_SOURCES_MIDDLE.tsv').open('a',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    for name,url,scope in [
      ('Milne_2026_Tannakian.pdf','https://www.jmilne.org/math/Books/tcbook.pdf','Independent r18 audit: complete printed251–263, including VI4.5 countercheck, compatible polarizations, compact normalization/classification and symmetric fibre theorem.'),
      ('Deligne_Milne_2022_Tannakian.pdf','https://www.jmilne.org/math/xnotes/tc2022.pdf','Independent r18 audit: complete printed38–50, all source paragraphs and proofs. Proposition4.6(b,c) sign counterexample checked;4.27 uniqueness abbreviation supplemented by a direct polar-decomposition proof in the book.')]:
        p=BASE/'literature_cache'/name;b=p.read_bytes();w.writerow(['CAMP_WORK/literature_cache/'+name,url,hashlib.sha256(b).hexdigest(),len(b),scope])
