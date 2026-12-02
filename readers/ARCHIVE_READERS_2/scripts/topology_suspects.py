from pathlib import Path
import csv
R=Path('/workspace/scratch/11746215f628');S=R/'archive_work/french';P=R/'final_work/reports/topology_SUSPECT_READINGS.tsv'
HEAD=['page','line','text as it stands','why it looks misread','most likely reading','misreading or slip','certainty']
rows=list(csv.DictReader(P.open(),delimiter='\t')) if P.exists() else []
def add(page,line,why,reading,kind,certainty):
 txt=(S/page.split('_scan')[0]/(page+'.tex')).read_text().splitlines()[line-1]
 rows.append(dict(zip(HEAD,[page,line,txt,why,reading,kind,certainty])))
add('156-3_scan003',33,'mathematics: the preceding definition makes the relative tame position reflexive; the stated disjunction with s≠t would instead include every distinct pair.','s=t ou {s;t}∈S_0','likely transcription misreading','high')
add('156-3_scan006',4,'language: hyp.thèses is a malformed word; an o may have become a dot.','hypothèses','likely transcription misreading','medium')
add('156-3_scan009',14,'mathematics: the premise a>a is impossible and x appears in the conclusion without the expected comparison in the premise.','x>a','likely transcription misreading','high')
add('156-3_scan009',17,'mathematics: a,y≤z<a is contradictory; the dual of the preceding axiom requires x,y≤z<a.','x,y≤z<a','likely transcription misreading','high')
add('156-3_scan010',36,'mathematics: an element S of Modf(L) is a finite subset of L, not a subset of the set P_f(L).','S∈P_f(\\mathcal L)','likely slip of the pen','medium')
add('156-3_scan011',15,'mathematics: C(S) excludes the elements of S, but the listed closed intervals contain their endpoints in S. The earlier component formula uses open intervals.',']s_1,s_2[, …, ]s_{n-1},s_n[','likely transcription misreading','high')
add('156-3_scan011',27,'mathematics: L_{<s_1} is empty if s_1 is least, and L_{>s_n} is empty if s_n is greatest; the text labels these as possibly nonempty.','si s_1 n’est pas plus petit élément; si s_n n’est pas plus grand élément','likely transcription omission','high')
add('156-3_scan014',5,'mathematics/language: four elements x,y,u,v are listed immediately before trois.','quatre','likely slip of the pen','high')
add('156-3_scan016',26,'mathematics: the two subsets receive the same primed name; the following displayed relation distinguishes an unprimed/subscripted epsilon from epsilon prime.','ε, ε′','likely transcription misreading','medium')
add('156-3_scan019',36,'mathematics: x is quantified but the later inequality and pair use an unbound a.','x≠y; {x,y}∈Drap_2','likely transcription misreading','high')
add('156-3_scan027',12,'mathematics: the removal parameter is a subset of the boundary on scan026:50, whereas here it is an element of the boundary.','α⊂∂T','likely transcription misreading','medium')
add('156-3_scan028',37,'mathematics: x is existentially quantified but the first lower set uses a; the symmetric condition on scan029:14 uses x in both places.','T⊂L_{≤x}','likely transcription misreading','high')
add('156-3_scan029',28,'mathematics: the set is being described through its variable x, but the first comparison uses the fixed endpoint a instead.','T⊂L_{<x}','likely transcription misreading','high')
add('156-3_scan032',18,'mathematics: the three cases distinguish whether the first component is bounded below and the last bounded above; the first case repeats above for the first component.','T_1 non minoré','likely transcription misreading','high')
add('156-3_scan033',26,'mathematics: the claimed complement relation immediately used to infer involution needs X′∧X=∅, while the displayed X′′∧X would equal X under that involution.','X′∧X=∅','likely transcription misreading','high')
add('156-3_scan034',13,'mathematics: after the pair Fr X,Fr Y, the union repeats Fr X; this makes the asserted consequence vacuous.','Fr X∪Fr Y','likely slip of the pen','high')
add('156-3_scan035',27,'mathematics: the greatest element of the interval M_{≤A} is A, while the displayed right side remains X after the subscript has been changed from X to A.','1_{M_A}=A','likely slip of the pen','high')
add('156-3_scan035',36,'mathematics: the discussion is in M_A, but the Y under consideration is introduced as belonging to M_Y.','Y∈M_A','likely transcription misreading','high')
add('156-3_scan040',19,'mathematics: the successive pieces of the ordered subdivision list ]t_1,t_3[ after {t_2}; the expected adjacent interval is ]t_2,t_3[. This also conflicts with their disjointness. ',']t_2,t_3[','likely transcription misreading','high')
by={(r['page'],str(r['line'])):r for r in rows}
with P.open('w') as f:
 w=csv.DictWriter(f,fieldnames=HEAD,delimiter='\t');w.writeheader();w.writerows(by.values())
