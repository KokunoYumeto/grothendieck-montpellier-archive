import csv
from pathlib import Path
rows=[
(74,'proof of transitivity','The proof uses C6, neither C5 nor C7','Use subdivision extension C7 to interchange subdivision followed by incidence','The displayed diagram produces the opposite factorization from the definition of refinement; restriction alone does not supply the required extension.','sure'),
(76,'opening paragraph','C6','C5, where subdivision invariance of disjointness is intended','The paragraph refers to the invariance axiom, not the unique restriction axiom.','likely'),
(77,'11','largest F′ of G','largest G′ of G','F′ denotes the target subfigure; the sought restricted subfigure of G was named G′.','sure'),
(79,'carrier argument','X belongs to G_i','X equals G_i','The G_i are figures whose join is the irreducible figure X; irreducibility forces equality with one term.','likely'),
(80,'boundary definition','union over Y′≤Y','union over Y′<Y','Including Y itself makes the boundary equal Y and destroys the following criterion.','sure'),
(80,'end of carrier argument','Y=Y′','Y≤Y′, with equality only if Y′ is also minimal','The comparison shows that the chosen minimal carrier is contained in an arbitrary carrier.','sure'),
(81,'corollary hypotheses','G≼F','G≤F','The prose specifies a subfigure of F and the proof uses incidence.','likely'),
(81,'deleted extension proof','by C6','by C7','The operation extends a subdivision up an incidence inclusion.','likely'),
(84,'reduction to irreducibles','F≼G, i.e. every X≤F satisfies X≤G','F≤G','Irreducible membership determines the incidence order, not subdivision.','sure'),
(89,'margin','axiome d’invention','axiome d’induction','The context is the existence of a minimal carrier under finite descending chains; verification on the scan is required.','possible'),
(89,'residual shadow definition','union over B strictly contained in A','union over B in Φ strictly contained in A','The family membership condition is necessary: taking all proper subsets of A generally exhausts it.','sure')]
p=Path('/workspace/scratch/ee2aa507d31a/deliverables/flags/156-4.tsv')
with p.open('a',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerows(('156-4',f'156-4_scan{n:03}.tex',line,t,l,r,c) for n,line,t,l,r,c in rows)
