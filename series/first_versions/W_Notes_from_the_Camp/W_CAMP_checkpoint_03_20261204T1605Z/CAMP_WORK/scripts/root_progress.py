#!/usr/bin/env python3
"""Persist the root writer's explicitly authored section and check records."""
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1]
def put(name,head,rows):
    with (P/'records'/name).open('w',newline='') as f:
        w=csv.writer(f,delimiter='\t');w.writerow(head);w.writerows(rows)
units=[
('sec:banach-algebras','r01_banach_algebras.tex','W-R15','63/070,072','Remling, Banach algebras, pp.67–74; Hassen2606.03708, abstract only.',
 'Spectral-radius criterion, noncommutative counterexample, explicit inverse bound, two limit criteria, connected finite-dimensional unit group and winding components all recalculated.'),
('sec:integrated-representations','r02_integrated_representations.tex','W-R14','63/068','Dawson, Dewage, Mitkovski and Ólafsson2025, AppendixA.2.',
 'Vectorwise integration avoids false operator-norm continuity; uniform boundedness required for global L1; translation convolution and triangular kernel computed; local convex completeness and equicontinuity specified.'),
('sec:smooth-approximation','r03_smooth_approximation.tex','W-R22','119/163–165','Dyatlov2022, Theorems1.11–1.14, pp.19–23.',
 'Bump endpoints, support, derivative estimates, modulus error, tent-function peak and mass, Bernstein variance and antiholomorphic-circle obstruction checked.'),
('sec:complex-analysis','r04_complex_analysis.tex','W-R23;W-R24;W-R26','119/166–177,184–185','Tao2016, Notes3, §§1–3.',
 'Primitive-period equivalence, shrinking-rectangle estimate, quotient-kernel argument, uniform Taylor expansion, Morera order, Cauchy estimates and maximum-modulus equality checked without circular use of analyticity.'),
('sec:winding-homotopy','r05_winding_homotopy.tex','W-R25','119/174,178–183','Tao2016, Notes3, §§1–3.',
 'Index integrality, zero on unbounded component, parameter-edge increments, grid cancellation, primitive along the homotopy and slit-plane counterexample to the row-union connectivity inference checked.'),
('sec:residues','r06_residues.tex','W-R27','119/186–192','Tao2016, Notes4, Lemma1, Exercises5–11, Theorems12 and22.',
 'Laurent coefficient estimates, negative-tail global convergence, finite singular set on compact homotopy image, full principal-part subtraction, parameter-invariant differential residue and all three worked integrals checked.'),
('sec:completion','r07_completion.tex','W-R01;W-R02;W-R03;W-R05','62/020,022–026,041–049,051–055','Stacks10.51.2 and10.97.1–10.97.6, tags00IN and0BNH.',
 'Rees finite-generation proof, strictness counterexample, coefficientwise total-order completion, complete Nakayama, exact inverse limits, tensor identification and failure of faithfulness at x=1 checked against raw pages and official full proofs.'),
('sec:filtered-enveloping','r08_filtered_enveloping.tex','W-R04','62/045,047','Etingof2024, Section13, Theorems13.1–13.2 and Lemma13.11, pp.74–77.',
 'Normal-ordering proof read through all three symmetric-group relations; Heisenberg products independently calculated; increasing filtration and finite-generation hypothesis separated from complete decreasing filtration.')
]
put('SOURCES_ROOT.tsv',['section','cotes_scans','works'],[(s,c,w) for s,f,i,c,w,k in units])
put('COMPLETED_ROOT.tsv',['section','file','ideas','date','status'],[(s,'sections/'+f,i,'2026-12-04','Complete draft; awaiting independent Part E audit') for s,f,i,c,w,k in units])
put('CHECK_EVENTS_ROOT_SECTIONS.tsv',['statement_id','date','who','type','outcome'],[(s+':claims-and-computations','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','used and rechecked in this run',k) for s,f,i,c,w,k in units])
print('Recorded',len(units),'completed root units.')
