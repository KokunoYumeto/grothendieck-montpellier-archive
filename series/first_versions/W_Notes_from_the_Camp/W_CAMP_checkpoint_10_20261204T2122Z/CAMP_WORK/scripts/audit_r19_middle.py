"""Manually authored independent r19 audit; run once."""
import csv,hashlib
from middle_independent_audit import rows,BASE

p=BASE/'records/READING_119.tsv'
data=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(data[0])
for v in data:
    if v['page_file']=='119_scan068.tex':
        v['main_statement']='Graded polarizations form a torsor under the2-torsion of Z0(R), satisfy rigidity, and the note gives a compact-kernel-band criterion under its connected-or-abelian hypothesis. Its additional claim that ordinary neutrality requires w(-1) to be a central square is false: the neutral polarizable GL2 Tate triple has kernel SL2 and parity -I, which is not a square in its real centre.'
    if v['page_file']=='119_scan069.tex':v['section_or_why']='Printer colophon on otherwise blank verso; no mathematical development required.'
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
p=BASE/'records/IDEAS_ROOT.tsv'
data=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(data[0])
for v in data:
    if v['id']=='W-R20':v['cotes_scans']='119/066–069,076–077'
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)

rows(
 ['READING_119.tsv','119_scan063.tex — line-valued extension','sec:tate-triples','PASS','Complete FR/EN paired page independently reread','r19 graded-pairing definition','Remark1.5 is developed by the target T^-n, with both weights and parity checked explicitly.','Locator repaired in r18 audit.'],
 ['READING_119.tsv','119_scan066.tex','sec:tate-triples','REPAIRED','Complete FR/EN paired page independently reread','r19 complete including amendments','The central grading, weight-2 Tate object and kernel gerbe/trivialization are explicit. Initial group reconstruction now clearly assumes a k-valued fibre in the neutral case.','Added neutral-case qualifier.'],
 ['READING_119.tsv','119_scan067.tex','sec:tate-triples','REPAIRED','Complete FR/EN paired page independently reread','r19 quotient proof and graded positivity','The fpqc square-root factorization, exact mu2 kernel, equal-weight full faithfulness, all-weight reconstruction and Tate normalization check. Pointwise epsilon alone was insufficient in characteristic2.','Defined epsilon as w restricted to mu2; retained pointwise sign language only in characteristic not2.'],
 ['READING_119.tsv','119_scan068.tex','sec:tate-triples','REPAIRED','Complete FR/EN paired page independently reread','r19 compact-band classification and GL2 example','The2-torsion torsor and band-preserving rigidity are retained. The neutral GL2 example satisfies algebraic connectedness and has noncentral J²=-I but no central real square root.','Qualified false neutrality necessity in the reading row and made the exact correction explicit in prose. Added general compact-band/rigidity bridge.'],
 ['READING_119.tsv','119_scan069.tex','sec:tate-triples','PASS','Complete FR/EN paired page independently reread','r19 provenance only','The verso contains a printer colophon and no mathematical strand. No result or example is invented for it.','Restored an explicit documentary exclusion instead of a mathematical section locator.'],
 ['READING_119.tsv','119_scan076.tex — motivic sign portion','sec:tate-triples','PASS','Complete FR/EN paired page independently reread','r19 final subsection','The Koszul sign is cancelled only after the required cohomological projectors are available. The conditional standard-conjecture status and distinction between extension-valued and rational fibre functors are explicit.','Locator repaired in r17 audit.'],
 ['READING_119.tsv','119_scan077.tex — motivic continuation','sec:tate-triples','PASS','Complete FR/EN paired page independently reread','r19 final subsection; r17 isocrystal section','The crystalline realization is contextualized by the actual isocrystal example in r17; the r19 sign discussion refers to its preceding page076.','Added076 to W-R20 provenance.'],
 ['IDEAS_ROOT.tsv','W-R20','sec:tate-triples','REPAIRED','119/066–069,076–077 full paired reading','r19 complete','All planned weight, parity, quotient and sign calculations are present. The determinant tensor-square value2 and quaternionic norm determinant |z|²+|w|² check.','Added omitted076 provenance and clarified general-characteristic parity.'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Saavedra1971Tate','sec:tate-triples','PASS','All three public mathematical offprint pages066–068 and blank069 paired reread','r19 complete','The literal central-square necessity is rejected by an independently rederived example satisfying its connected-band hypothesis. Other classification statements are used in their corrected modern scope.','Exact source qualification visible in book and reading row.'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Saavedra1971Gerbes — motive signs','sec:tate-triples','PASS','Complete074–077 public offprint paired reread','r19 final subsection','The graded commutativity modification and historical standard-conjecture hypothesis match the actual source.','Literature description corrected in r17 audit.'],
 ['LITERATURE_ROOT.tsv','MilneTannakian2026 — VI Tate triples','sec:tate-triples','PASS','Complete printed264–271 independently read;263 including homogeneous target proof read in r18 audit','r19 complete','The quotient construction, polarization correspondence, target with quaternionic odd part and Hodge factor are checked. The source pointwise mu2 description needs characteristic not2; its central-square neutrality necessity fails. The book supplies the valid scheme formulation and exact counterexample.','No claim that the full Saavedra thesis proof of2-equivalence was independently read; local group construction and descent are checked here.'],
 ['FIELD_ROOT.tsv','Milne Tannakian categories — Tate scope','sec:tate-triples','PASS','Primary November7 draftVI264–271 and supplied1971note directly read','r19 complete; ROOT_SEARCH_LOG family query','A current synthesis is used with explicit source qualifications. The classical graded theory is not advertised as a new2026 discovery.','None'])

p=BASE/'literature_cache/Milne_2026_Tannakian.pdf';b=p.read_bytes()
with (BASE/'records/FETCHED_SOURCES_MIDDLE.tsv').open('a',newline='') as f:
    csv.writer(f,delimiter='\t',lineterminator='\n').writerow(['CAMP_WORK/literature_cache/Milne_2026_Tannakian.pdf','https://www.jmilne.org/math/Books/tcbook.pdf',hashlib.sha256(b).hexdigest(),len(b),'Independent r19 audit: complete printed264–271. Checked quotient and positivity mechanisms, target/Hodge construction; pointwise mu2 language qualified in characteristic2, central-square necessity independently refuted by neutral polarizable GL2. The quoted full Saavedra thesis is not claimed read.'])
