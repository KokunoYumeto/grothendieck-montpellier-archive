"""Produce separate human, project and provenance receipts. Run from the project workspace."""
from pathlib import Path
from datetime import datetime,timezone
out=Path(__file__).resolve().parent
def write(file,header,rows):
 with open(out/(file+'.tsv'),'w') as f:
  for r in [header,*rows]:
   assert len(r)==len(header) and all('\t' not in v and '\n' not in v for v in r)
   print(*r,sep='\t',file=f)
now=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
mode='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
credit=mode+', SERIES_BOOK_VI_C2, TOME_VI_B'
old=mode+', SERIES_BOOK_VI, TOME_VI_B'
by=credit+', texruntime (project attribution)'
g='A. Grothendieck'
x='GrothendieckDerivateursXII'
c='GrothendieckDerivateursXIIc33'
s='par:sa47-serre'
r='par:sa47-choices'
t='par:sa42-trunc'
h='par:sa45-closure'
l='par:sa42-low'
u='par:sa42-transport'
e='par:sa45-levels'
p='prop:sa42-product'
names={h:'Chapter 32 §3 (Two direct images and a boundary inclusion)',s:'Chapter 32 §4 (The two factorizations)',t:'Chapter 32 §4 (Truncations and the converse)',l:'Chapter 32 §5 (How little is needed in degree one)',u:'Chapter 32 §5 (Points supplied by a section)',e:'Chapter 32 §5 (Where the implications are strict)',r:'Chapter 32 §5 (The category of choices)',p:'Proposition 32.8 (Two ways to obtain simple connectivity)'}
methods=[
(h,x,'XII, Definition 2(c), ms.110 (scan 161), corollary ms.168–169 (219–220), printed p.114','Push a weak comparison under the common domain along a cofibration. The forward test concerns every such comparison.'),
(h,'PursuingStacks134Hot','Pursuing Stacks, arXiv:2111.01000v2 §48, p.132, Remark after Comp(I), PDF 143','Pull the usual class back along the category of elements functor. This is a verified parallel for the initials on XII ms.168.'),
(s,c,'XII, ms.228–231, 233–234, 239–240, scans 278–281, 283–284 and 289–290','Dualize the path analogy with an alternating interval. Attach the initial endpoint by the original functor and use the remaining endpoint as the first factor.'),
(s,'Serre1954K47','Exposé 1 §1 p.1-01, both constructions','Compare attachment of the endpoint at one to the target and projection of paths starting in a subspace to their free ends. The manuscript names a method without specifying this paper.'),
(s,'Thomason1980','Definition 4.1, Propositions 4.2–3 and Corollary 4.4, pp.313–314','Use the generated cosieve and its right adjoint, push out the pair, then apply weak stability to the attached single endpoint.'),
(t,x,'XII, Proposition 6, ms.78 (scan 129), compared with ms.265 (315)','Compare a cover to the one obtained by replacing a single open by the union. Two identity edges give the opposite-edge assertion.'),
(t,c,'XII, ms.263–267 and 272, notes 134,136,137, printed pp.171,173,176','Distinguish the strong relative localization reference from the Brown reference, and correct the chapter of the latter.'),
(t,'GrothendieckDerivateursXVI','XVI ms.3 and §3.2, Lemma 3.2.1 and Corollary 3.2.2, ms.20–21, printed pp.2,14–15','Forward stability of weak members under cobase changes gives intrinsic cofibrancy under the four hypotheses. The manuscript leaves a proof to supply.'),
(t,'BauesSA42','I, axioms C1–C3 p.6, Lemma 1.4 p.7, mapping cylinder 1.8 pp.8–9, Remark 1a.6 and §1b pp.12–14','Baues identifies Brown’s cofibrant axioms and proves the properness implication for cofibrant objects by mapping cylinders and pushouts.'),
(t,'BrownBiloc33','I §1 Factorization Lemma, proof p.421 and remark p.422','The mapping path factorization for fibrant objects is a separate comparison to the attribution in XVI.'),
(t,'RadulescuWk27','Lemmas 1.3.3, 1.4.1(1b), 1.4.2(1), 1.4.3(1), pp.5–10','Lemma 1.4.2(1) uses exactly the two spans here, with common left leg a cofibration. Relative factorization and stability of trivial cofibrations suffice to prove gluing. Apply again after each base change.'),
(l,c,'XII, ms.171–172 and 176, scans 221–222 and 226, printed pp.115–116,118','Compare the two degree-one tests by the fixed points of an action and by extending the identity torsor up to conjugacy. The degree-one list is Grothendieck’s.'),
(u,c,'XII, ms.173–175 and 177, scans 223–225 and 227, notes 113–114','Use the section arrow to move the transported basepoint and the nerve triangle to compare composites. A loop and its reversal transfer higher groups between components.'),
(e,c,'XII, ms.172,178, scans 222,228, printed pp.116,119','The initial equivalence fails in the indicated generality. The rectified theorem uses the shifted chain of implications.'),
(e,'Hatcher2002','Theorems 3.2, 3.15, Example 3.16, §3.H, Theorems 4.32,4.41, pp.195,216–217,328,333–334,366,376','Test the universal cover via equivariant cochains. The product of the two sphere classes obstructs a null attaching map.'),
(r,c,'XII, §VI.3, ms.191–201, especially 195–200, scans 241–251','Compose replacements and compare the two insertions under the identity. On fibres the extra weak-map test occurs on ms.199. The manuscript asks about independence on passing to the groupoid.'),
(r,'SegalMC','Proposition 2.1, p.106','Pass from each natural transformation to a homotopy by a cylinder over the interval category.'),
(r,'Quillen1973','§1, Proposition 2, book p.92','The same nerve homotopy is applied to the two comparisons after fixing one factor.'),
(p,'GrothendieckDerivateursAppendix','Appendix to XII, ms.1–4, 7–10, scans 327,329,331,333,339,341,343,345, printed pp.1–3 and 6','Cancel projections in the groupoid, then identify the route from the initial vertex by induction on the prefix. Distinguish the crossed height-one drawing from the retained parallel pair.')]
earlier={h:('D01 1381–1470, D02 403, D03 619, D04 145','root and linear33 corrected the locator of the intrinsic test and separated the role of the reverse implication.'),s:('D01 1701–1730, D02 415,435, D03 635,655, D04 267','slice46, root and linear33 compared the lecture and the endpoint condition, including the one-arch exception.'),t:('D01 2013–2046, D02 471, D03 697, D04 245','root and linear33 located the gluing assertion in XVI and recorded the correction of the implication from the cube.'),l:('D01 2057–2110, D02 407,411, D03 627,631','linear33 and root compared the degree-one criteria and the interpretation by loop components, with further checks credited to extblind41.'),u:('D01 2111–2152, D02 409, D03 629','linear33 and root distinguished the two remarks on the localizers and checked the composition of marked paths.'),e:('D01 2153–2254, D02 405, D03 625, D04 153','root supplemented linear33’s low degree comparison by the wedge inclusion and the coinduced module argument, with checks credited to extblind41.'),r:('D01 2527–2602, D02 413, D03 633, D04 265','root, with the source comparison by linear33, used naturality in the first factor for the contraction and applied the fibre test before passing to the groupoid.'),p:('D01 2635–2736, D02 483–487, D03 709–713, D04 27','linear33 gave the graph argument. Earlier checks by linear33, extblind41 and root covered the prefix indices and the typing of the private vertices.')}
added={h:'I located a parallel in §48 of Pursuing Stacks and distinguished the printed expansion from a conjectural precise reference.',s:'I verified the generated cosieve, product and restriction of its right adjoint and the weak retraction after the attachment.',t:'I corrected the manuscript leaf of the first note and checked the gluing step by relative factorization, including its applicability after further pushout.',l:'I compared the cancellation with the preceding clauses and checked the two tests separately on each component.',u:'I checked the direction of the section path and its two-simplex without giving the faded numerals extra force.',e:'I checked the withdrawal against the scan, the degree-three boundary case and the degree-two exception.',r:'I checked the contraction over the target projection and the restriction of uniqueness to the induced zigzags. A prior statement-only test also fixed the other factor.',p:'I compared the actual cancelled drawing, checked the prefix triangle in both orientations and corrected the distinction between printed and manuscript pagination.'}
persons={h:g,s:g+', J.-P. Serre, R. W. Thomason',t:g+', K. S. Brown, H. J. Baues, A. Rădulescu-Banu',l:g,u:g,e:g+', A. Hatcher',r:g+', G. Segal, D. Quillen',p:g}
refs={h:'Les Dérivateurs XII and Pursuing Stacks',s:'Les Dérivateurs XII, Les espaces K(Π,n), Cat as a closed model category',t:'Les Dérivateurs XII and XVI, Abstract homotopy theory and generalized sheaf cohomology, Algebraic Homotopy, Cofibrations in Homotopy Theory',l:'Les Dérivateurs XII',u:'Les Dérivateurs XII',e:'Les Dérivateurs XII and Algebraic Topology',r:'Les Dérivateurs XII, Classifying spaces and spectral sequences, Higher algebraic K-theory I',p:'Appendix to Les Dérivateurs XII'}
prov,projects=[],[]
for label,title in names.items():
 sub=[z for z in methods if z[0]==label]
 loc,claim=earlier[label]
 prov.append([title+' ['+label+']','completes' if label==r else 'uses',persons[label],refs[label],'. '.join(z[2] for z in sub),old+', 11 December 2026. '+claim+' '+by+', 11 December 2026. '+added[label],' '.join(z[3] for z in sub)+' See records/C2_LATE_CHOICES/READING.md.',by,now])
 projects.append([label,'SERIES_BOOK_VI, TOME_VI_B','11 December 2026',mode,loc,claim])
 projects.append([label,'SERIES_BOOK_VI_C2, TOME_VI_B','11 December 2026',mode,'32_cocones.tex '+label+' and records/C2_LATE_CHOICES/READING.md'+(' and C2_METHOD_1/reproof.md' if label==r else ''),added[label]])
write('PROVENANCE_candidate',Path('b/PROVENANCE.tsv').open().readline().rstrip().split('\t'),prov)
write('METHOD_CREDITS',['label','precedent','locator','method','status'],[[*z,'Compared at the stated scope in records/C2_LATE_CHOICES/READING.md.'] for z in methods])
write('PROJECT_METHODS',['label','work','date','model_with_setting','locator','method'],projects)
