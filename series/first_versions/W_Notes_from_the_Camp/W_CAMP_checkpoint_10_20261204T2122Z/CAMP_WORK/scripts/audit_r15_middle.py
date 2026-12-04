"""Manually authored nonauthor r15 audit; run once."""
import csv,hashlib
from middle_independent_audit import rows,BASE

p=BASE/'records/READING_63.tsv'
data=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(data[0])
for v in data:
    if v['page_file'] in ['63_scan054.tex','63_scan055.tex']:v['section_or_why']='sec:coefficient-computation'
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)
p=BASE/'records/LITERATURE_ROOT_ADDITIONS.tsv'
data=list(csv.DictReader(p.open(),delimiter='\t'));fields=list(data[0])
for v in data:
    if v['work'].startswith('Lauder,'):v['section']='sec:coefficient-computation'
with p.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(data)

rows(
 ['READING_63.tsv','63_scan053.tex — computation continuation','sec:coefficient-computation','PASS','Complete original English and EN counterpart read','r15 complete','The initial linear arithmetic costs and transition to coefficient computation are developed through exact sparse recurrences. The normalized5-adic part is in r14.','None'],
 ['READING_63.tsv','63_scan054.tex','sec:coefficient-computation','REPAIRED','Complete original English and EN counterpart read','r15 complete including additions','Euler support and leading N^(3/2) cost, dense comparison and prime-index sweep check. Added the omitted Jacobi weighted series and its larger delayed-reduction accumulator bound.','Added Jacobi/Euler comparison; corrected obsolete locator.'],
 ['READING_63.tsv','63_scan055.tex','sec:coefficient-computation','REPAIRED','Complete original English and EN counterpart read','r15 complete including exact-remainder example','Exact remainders and independent arithmetic versus structural certification are distinguished. The8-bit example explicitly shows how overflow changes the intended congruence. Historical personal and machine details are not needed for the mathematical argument.','Added exact overflow counterexample; corrected obsolete locator.'],
 ['IDEAS_ROOT.tsv','W-R13','sec:coefficient-computation','REPAIRED','63/053–055 complete paired reading','r15 complete','All promised support counts and exact finite data are verified. Added weighted-sparse accumulator analysis and made the integral Fredholm and inclusive Sturm cutoffs explicit.','Coverage and precision clarifications.'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Atkin1968 — r15 scope','sec:coefficient-computation','REPAIRED','Complete supplied53–55 reread','r15 sparse computation and exact remainders','All distinct mathematical computation strands are now retained, with a modern distinction between ring operations and bit cost.','Added Jacobi pass and safe accumulator analysis.'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','AtkinOBrien1967 — r15 cross-reference','sec:coefficient-computation','PASS','Primary446–450,457–459 independently read in r13 audit','r15 eta recurrence and finite-base explanation','The exact determinant base data were rederived in R13_ARITHMETIC_INDEPENDENT.txt; their use as finite bases in an all-index valuation induction is correctly distinguished from sampling.','None'],
 ['LITERATURE_ROOT.tsv','GarvanShomanov2026 — r15 cross-reference','sec:coefficient-computation','PASS','Complete18-page proof independently read in r13 audit','r15 eta recurrence and final comparison','The current theorem is cross-referenced accurately. Finite base data and separately proved valuation induction have distinct logical roles.','None'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Lauder2011','sec:coefficient-computation','REPAIRED','Published primary printed214–224 independently read in full','r15 complete spectral-truncation exposition','The bound, n and working precision, Coleman weight trick, level-one basis and logarithmic weight dependence agree with Algorithms1–2. Added strict radius range, actual integral scaling and interval-based diagonal comparison. Retained Note3.1/3.7 qualifications.','Removed incorrect extra r14 locator; made matrix integrality and inclusive Sturm cutoff explicit.'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Stein2007','sec:coefficient-computation','PASS','Primary printed171–174 complete statements/proofs independently read','r15 full Sturm mechanism and691example','The level-one polynomial-in-j proof, rescaled coset product, character power and prime-ideal integrality hypotheses check. The691certificate retains constant and q coefficients through B1.','None'],
 ['FIELD_ROOT_ADDITIONS.tsv','Atkin1968 — r15 scope','sec:coefficient-computation','REPAIRED','Full paired53–55 read','r15 final','Historical sparse arithmetic is correctly analyzed without treating historical hardware limits as current complexity bounds.','Added omitted weighted arithmetic strand.'],
 ['FIELD_ROOT_ADDITIONS.tsv','Lauder2011','sec:coefficient-computation','PASS','Complete primary214–224 read','r15 final','Only the proved algorithm with its actual basis and precision assumptions is used. Optional higher-slope eigenform procedures not proved to terminate in the source are not imported.','Explicit integral-matrix condition and diagonal-change qualification.'],
 ['FIELD_ROOT_ADDITIONS.tsv','Stein2007','sec:coefficient-computation','PASS','Complete primary171–174 read','r15 final','The modularity assumptions are prerequisites, not consequences of the finite coefficient test. No result from the next newform theorem is silently used.','None'],
 ['FIELD_ROOT.tsv','Garvan–Shomanov2504.10824 — r15 cross-reference','sec:coefficient-computation','PASS','Complete18-page proof read in r13 audit','r15 final comparison','The book does not conflate spectral truncation with the distinct alternating-matrix valuation proof.','None'])

with (BASE/'records/FETCHED_SOURCES_MIDDLE.tsv').open('a',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    for filename,url,scope in [
      ('Lauder_2011_Computations.pdf','https://doi.org/10.1112/S1461157011000155','Complete printed214–224 independently read during r15 nonauthor audit, including both correctness proofs and Notes1.5/3.1/3.7.'),
      ('Stein_2007_Modular.pdf','https://wstein.org/books/modform/stein-modform.pdf','Complete printed171–174 independently read; Lemma9.17, Theorem9.18, Corollaries9.19–20 with proofs.')]:
        p=BASE/'literature_cache'/filename;b=p.read_bytes();w.writerow(['CAMP_WORK/literature_cache/'+filename,url,hashlib.sha256(b).hexdigest(),len(b),scope])
with (BASE/'records/CHECK_EVENTS_MIDDLE.tsv').open('a',newline='') as f:
    csv.writer(f,delimiter='\t',lineterminator='\n').writerow(['AUDIT-r15','2026-12-04','GPT-6 Astra Pro; middle nonauthor auditor; inherited effort','Independent source and arithmetic audit','Complete paired raw/prose/record comparison. Both partition recurrences independently agree through243; all displayed table and precision data check. Missing weighted arithmetic repaired; integral Fredholm and Sturm cutoffs clarified.'])
