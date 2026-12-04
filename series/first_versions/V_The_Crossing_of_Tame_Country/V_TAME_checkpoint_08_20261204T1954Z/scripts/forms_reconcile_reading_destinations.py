"""Apply authored page-range destinations after outline review.

Only section_or_why changes. Every other original ledger cell is checked equal.
Run after any regeneration by the earlier per-cote writing scripts.
"""
from pathlib import Path
import csv
import re

ROOT=Path('/workspace/scratch/ee2aa507d31a/deliverables')
# cote, first, last, destination, outline unit(s), authored placement reason
RANGES=[
('156-8',2,3,'sec:workshops','W01;W06','Cover and class diagram introduce the workshop hierarchy; a marginal morphism pointer does not change the main destination.'),
('156-8',4,7,'sec:workshops','W15','The oriented-maquette preliminaries are the primary source for signed-cell realization; only the supplied scans in this range are mapped.'),
('156-8',8,17,'sec:workshops','W01;W05','Strong axioms, carriers, gluing, loci, and local reconstruction form the workshop foundations.'),
('156-8',18,23,'sec:workshops','W02;W03','Set models and intrinsic workshop/configuration axioms require the primality/distributivity comparison.'),
('156-8',24,33,'sec:workshops','W01;W15','Polyhedral variants and revised primitive axioms belong to the workshop comparison, with the strong/weak axiom distinction preserved.'),
('156-8',34,35,'sec:workshops','W02','Maquettes and indexed-figure realization supply the local structural criterion.'),
('156-8',36,38,'sec:workshop-morphisms','M01','These pages explicitly introduce tentative comorphisms and derive preservation of figures, unions, intersections, and restrictions.'),
('156-8',39,40,'sec:workshops','W02','The full-shadow criterion concerns reflection of elementary disjunction.'),
('156-8',41,41,'sec:workshop-morphisms','M01','The page tests multishadow and inverse-image constructions as comorphism examples.'),
('156-8',42,54,'sec:workshops','W02','External support axioms and the full indexed-admissibility proof are developed in the outline’s indexed-figure workshop unit, not duplicated in the earlier figures section.'),
('156-8',55,59,'sec:workshops','W02','Pullback, residual deletion, the projection comparison, and products are the concrete operations in W02; the loss of elementary type is their main point.'),
('156-8',60,67,'sec:workshop-morphisms','M01','Subworkshop inclusions, extension from elementary values, local ideal isomorphisms, and injectivity versus reflection define the restricted morphism calculus.'),
('156-8',68,73,'sec:workshops','W02','The external-support theorem and its normalization/faithfulness conditions complete the realization discussion.'),
('156-8',74,81,'sec:workshops','W04;W05','Internal polar support, locus restriction, and external-shadow failures belong to the support-lattice reconstruction.'),
('156-8',82,89,'sec:workshops','W05','Separation and full faithfulness govern the local Boolean support calculus.'),
('156-8',90,96,'sec:workshops','W07','The point-and-interval construction and exact order hypotheses are defined here.'),
('156-8',97,102,'sec:workshops','W07;W08','Finite endpoint flags encode the figures and their explicit support formulas.'),
('156-8',103,110,'sec:workshops','W07','The endpoint counterexample and connected-prefigure classification continue the interval model.'),
('156-8',111,115,'sec:workshops','W08','The component splitting proof and interval composition establish the finite flag support calculus.'),
('156-8',116,118,'sec:workshops','W13','Irredundant representatives and constructible supports motivate the later partial calculus.'),
('156-8',119,127,'sec:workshops','W07','Five vertex types, skeleton/flag data, reconstruction, and cosupport finish the interval-prefigure parametrization; these are not the oriented-cell pages.'),
('156-9',2,4,'sec:workshops','W06','The class diagrams and proposed tame/spatial conditions organize the workshop programme.'),
('156-9',5,20,'sec:workshops','W07','Interval, ray, endpoint, and polygon duality constructions continue the interval-model unit.'),
('156-9',21,23,'sec:workshops','W08','The complete finite flag supplies the local Boolean calculus and commensurability.'),
('156-9',24,28,'sec:workshops','W07','Deleting global endpoints and reconstructing induced interval substores complete the endpoint conventions.'),
('156-9',29,33,'sec:workshops','W06','Sums, carrier-closed substores, and strict residual substores are workshop constructions.'),
('156-9',34,37,'sec:workshops','W13','Compactology and local finiteness are additional structure, not consequences of the complete support lattice.'),
('156-9',38,41,'sec:workshops','W06','Terminology changes distinguish strata from multistrata before the spatial reconstruction.'),
('156-9',42,50,'sec:workshops','W04;W06','Internal supports, ordered deployments, and the typed spatial reconstruction stay in the support/workshop foundations.'),
('156-9',51,52,'sec:workshops','W04','The spatios definition and its self-representation establish the complete ortholattice dictionary.'),
('156-9',53,60,'sec:workshops','W06','Universal spatial figures, incidence-closed images, and join-dense labels classify spatial workshops.'),
('156-9',61,75,'sec:workshop-morphisms','M02','The successive relational descent, adjunction, and transpose attempts constitute the first correspondence calculus.'),
('156-9',76,88,'sec:workshops','W04','Disjunctors, radicals, canonical support, and density criteria rebuild the support foundation; scan088’s closing transition is treated with the following morphism unit.'),
('156-9',89,100,'sec:workshop-morphisms','M03','The corrected saturation/pretranspose criteria, composition, and category equivalence belong to saturated correspondences.'),
('156-9',101,104,'sec:workshop-morphisms','M04','Correspondence objects, product orthogonality, and graph factorization motivate the tensor and span obstructions.'),
('156-9',105,108,'sec:workshop-morphisms','M05','Boolean map laws and two-sided complement preservation are compared here.'),
('156-9',109,117,'sec:workshops','W11;W12','Orthomodularity, the ten-element obstruction, and admissible Boolean families supply the local support axioms; only supplied scans are mapped.'),
('156-9',118,122,'sec:workshops','W11;W12','Refining label families and residual flags require the missing adjacent splitting identities.'),
('156-9',123,128,'sec:workshops','W13;W15','The partial constructible calculus, transitivity problem, localization, and tame agenda conclude the support discussion.'),
('156-9',130,132,'sec:workshop-morphisms','M06','The supplement starts with inclusions and inverse/direct-image models for workshop morphisms.'),
('156-9',133,137,'sec:workshop-morphisms','M06','Partial maps, null objects, kernels, and excision are the unresolved morphism constructions.'),
('156-9',138,139,'sec:workshops','W14','The subdivision equivalences and missing locus witness are the distinct support-detection problem.'),
('156-9',140,140,'sec:workshop-morphisms','M06','The fully canceled final page concerns the discarded quotient-order requirement, retained in M06 as a lifting question.'),
]

changes=[]
counts={}
for cote in ['156-8','156-9']:
    p=ROOT/'reading_rows'/f'{cote}.tsv'
    with p.open(encoding='utf-8',newline='') as f:
        reader=csv.DictReader(f,delimiter='\t')
        fields=reader.fieldnames
        old=list(reader)
    new=[]
    for row in old:
        num=int(re.search(r'_scan(\d+)\.tex$',row['page_file']).group(1))
        matches=[r for r in RANGES if r[0]==cote and r[1]<=num<=r[2]]
        assert len(matches)==1, (cote,num,matches)
        choice=matches[0]
        r=dict(row)
        r['section_or_why']=choice[3]
        assert all(r[k]==row[k] for k in fields if k!='section_or_why')
        if r['section_or_why']!=row['section_or_why']:
            changes.append((cote,row['page_file'],row['section_or_why'],r['section_or_why'],choice[4],choice[5]))
        new.append(r)
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(new)
    assert len(new)==len(old)
    counts[cote]={s:sum(r['section_or_why']==s for r in new) for s in sorted({r['section_or_why'] for r in new})}

with (ROOT/'audit'/'forms_reading_destination_ranges.tsv').open('w',encoding='utf-8',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['cote','first_scan','last_scan','section','outline_units','reason']);w.writerows(RANGES)
if changes:
    with (ROOT/'audit'/'forms_reading_destination_changes.tsv').open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerow(['cote','page_file','old_section','new_section','outline_units','reason']);w.writerows(changes)
print({'changed_rows_this_run':len(changes),'final_counts':counts,'non_destination_cells_unchanged':True})
