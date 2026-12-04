import csv
from pathlib import Path
from middle_independent_audit import rows
base=Path(__file__).resolve().parents[1]
fix63={**{f'63_scan{p:03}.tex':'sec:elliptic-formulary' for p in [16,17,18,19,20,21,26,87,88,89]},'63_scan022.tex':'sec:elliptic-formulary;sec:elliptic-moduli',**{f'63_scan{p:03}.tex':'sec:elliptic-moduli' for p in [23,24,25]}}
fix93={'93_scan010.tex':'sec:elliptic-formulary;sec:elliptic-moduli',**{f'93_scan{p:03}.tex':'sec:elliptic-moduli' for p in [11,12,13]}}
for cote,fix in [('63',fix63),('93',fix93)]:
 p=base/'records'/f'READING_{cote}.tsv'; r=list(csv.DictReader(p.open(),delimiter='\t')); fields=list(r[0])
 for item in r:
  if item['page_file'] in fix:item['section_or_why']=fix[item['page_file']]
 with p.open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(r)
for cote,page,assessment,status in [
 ('63','016','The exact family hypotheses, geometric smooth/node/cusp alternatives and cotangent line are retained.','REPAIRED'),
 ('63','017','Rank n and the n=1 gap, base change, successive quotients and relative dualizing line are correctly explained.','REPAIRED'),
 ('63','018','Pole orders and normalized signs give the cubic relation; coordinate transformations and the degree-three embedding agree.','REPAIRED'),
 ('63','019','The six-versus-seven monomial count, differential and all b/d identities check; nodal/cuspidal pullbacks clarify dualizing versus Kahler differentials.','REPAIRED'),
 ('63','020','Integral discriminant and all coefficient/invariant transformation polynomials agree; the malformed derivative shorthand in the raw page is not propagated.','REPAIRED'),
 ('63','021','Intrinsic Hodge weights and the unique six-invertible short equation are correct, with the explicit j=1728 example.','REPAIRED'),
 ('63','022','The fine rigidified chart, integral discriminant identity and remaining x-translation are treated across r10/r11.','REPAIRED'),
 ('63','026','Smooth/nodal/cuspidal criterion and the projective j-map are correct; the characteristic-two proof is attributed with an exact source locator.','REPAIRED'),
 ('63','087','The earlier field-based Tate witness is correctly identified and its pole normalizations and coefficient weights are preserved.','REPAIRED'),
 ('63','088','The integral invariant formulas and recovery of the original differential are correct; j-related identities follow from the displayed discriminant equation.','REPAIRED'),
 ('63','089','Direct cubic substitution confirms the repaired 2a2r term and all other coordinate and scaling formulas.','REPAIRED'),
 ('93','003','The second witness confirms the precise relative genus-one hypotheses and authorship.','PASS'),
 ('93','005','The pole filtration and the regular differential line appear explicitly with correct ranks and signs.','PASS'),
 ('93','006','The normalized weight-two and weight-three choices, cubic embedding and coordinate changes are explained.','PASS'),
 ('93','007','The unique relation, differential and auxiliary invariant identities are reproduced in fresh mathematical exposition.','PASS'),
 ('93','008','All polynomial transformations match the algebraically checked formulas; the missing derivative subscript is not asserted.','PASS'),
 ('93','009','Rigidification and g2/g3 formulas are correct; the fine-chart claim includes singular integral fibers as the source does.','PASS'),
 ('93','010','The universal short equation and integral identity are in r10; the two-invertible ordinary chart continues in r11.','REPAIRED'),
 ('93','014','The geometric singularity classification and homogeneous j-map are present, including the small-characteristic scope.','PASS')]:
 rows([f'READING_{cote}.tsv',f'{cote}_scan{page}.tex','sec:elliptic-formulary',status,f'{cote}/{page} full FR/EN','r10 complete; r11 first subsection where needed',assessment,'Reassigned obsolete or incomplete section locator to actual formulary/moduli section(s).' if status=='REPAIRED' else 'None'])
rows(
 ['IDEAS_ROOT.tsv','W-R08','sec:elliptic-formulary','PASS','63/016–026,087–089;93/003,005–015 full FR/EN','r10 complete; r11 normal forms','Pole-order construction, singular fibers, all integral transformations and the advertised short-equation worked example are substantive and correct.','None'],
 ['IDEAS_READ_EARLY.tsv','W-EARLY-41','sec:elliptic-formulary','PASS','93/003,005–011 full FR/EN','r10 complete; r11 ordinary normal form','The example computes c4,c6,Delta and the rigidified g2,g3 presentation as promised; the additional c4-invertible chart is in the next section.','None'],
 ['LITERATURE_ROOT.tsv','Deligne1968Formulaire — r10 scope','sec:elliptic-formulary','PASS','Both raw formulary witnesses read in full for r10 ranges','r10 complete','Primary-source claims are limited to the exact formulary calculations represented by the raw witnesses. This audit does not claim another full reading of all19 public-source pages.','None'],
 ['FIELD_ROOT.tsv','Deligne1968;Mathlib;arXiv2507.06754 — r10 scope','sec:elliptic-formulary','PASS','Both raw formulary witnesses, r10 ranges','r10 complete','Uses classical proof-read formulas, with low-characteristic issues handed to r11. The adjacent counting lead and formal-library metadata are not imported as unseen proofs.','None'])
