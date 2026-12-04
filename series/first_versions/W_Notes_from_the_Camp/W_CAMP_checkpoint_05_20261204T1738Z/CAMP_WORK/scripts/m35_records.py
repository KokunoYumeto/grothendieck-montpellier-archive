import csv,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from middle_records import add,check,done,BASE
add('LITERATURE',
 ['Laborde (1974), graded Skolem–Noether offprint','Semisimplicity proof and the precise even-unit and tensor-cancellation assertions subjected to independent counterexamples','sec:graded-brauer','HEXAGON_SERIES_W_CAMP/his_french/133/133_scan011.tex through133_scan013.tex, paired with English; all text reread before drafting.'],
 ['Elduque and Villa (2008), Proposition8 and Remarks9–10','Graded automorphisms implemented by homogeneous units using the signed super-inner formula; fixing both ordinary centers is sufficient for an even implementer','sec:graded-brauer','https://arxiv.org/pdf/0704.3127 ; pp.2–5, definitions and complete Proposition8 proof read; primary publisher metadata checked at https://doi.org/10.1016/j.jalgebra.2007.10.044'])
check('W-M037-even-conjugator','counterexample verification','A=M2(Q) with block grading, S=[0,1;1,0] odd, Ad(S) swaps e11,e22 while every even unit is diagonal. This disproves the literal field and semilocal statements under declared standard conventions.')
check('W-M037-tensor-cancellation','independent computation','V=Q^(1|1), W=Q^(2|0), A=C=End(V), B=End(W). Both tensor spaces have dimension2|2, whereas dimA1=2 and dimB1=0. Verified Koszul endomorphism tensor action and distinguished Morita-class cancellation.')
check('W-M037-graded-Skolem-Noether','primary proof comparison','Elduque–Villa Proposition8 uses both parity classes of the intertwiner and a signed inner formula. Independently derived the homogeneous ordinary implementer for End(k^(p|q)) and the restriction p=q for odd units; no general embedding theorem silently imported.')
done('sec:graded-brauer','sections/m35_graded_brauer.tex','W-M037','133/011–013','Laborde1974Skolem; ElduqueVilla2008')
with (BASE/'records/SEARCH_MIDDLE.tsv').open('a',newline='',encoding='utf-8') as f:
 csv.writer(f,delimiter='\t',lineterminator='\n').writerow(['2026-12-04','W-M037','arXiv/web newest follow-up','site:arxiv.org/abs graded Skolem Noether2026; graded central simple superalgebras parity Skolem Noether2026; Elduque Villa The existence of superinvolutions','Verified author and publisher bibliographies for the2008 paper; search also returned2026 Group gradings on classical Lie superalgebras and2017 Skolem–Noether algebras.','Use the directly checked Proposition8, not unexamined later classification or ungraded embedding results. The two elementary counterexamples are independent calculations, with no novelty claim.'])
