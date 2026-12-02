from motives_reviewlib import *
fix('10_scan126:4',(r'corresp\deleted{p}o\unsure{n|r} as',r'corresp\deleted{p}o\unsure{n|r}ds as'))
fix('10_scan127:24',(r'coa\deleted{g}l\`{g}ebra',r'coa\deleted{g}lgebra'))
fix('10_scan134:9',('more generals and clevers','more general and clever'))
save()
from motives_suspectlib import *
whole('10_scan126',26,'mathematics: the normalized tensor element under discussion is sigma; epsilon is the counit and is not an element of the completed tensor product. The second clause uses epsilon in place of sigma.',r'\sigma\in1+U^+\widehat\otimes U^+',cert='high')
add('10_scan126',4,r'corresp\deleted{p}o\unsure{n|r}','language: the verb as read stops at correspon, with its final d missing.','correspond',cert='high')
add('10_scan128',4,r'\uline{b\deleted{i}}\deleted{m}\inserted{co}\uline{odules}','language: applying the recorded corrections gives bcoodules, which is not the term bicomodules or comodules. The underlying correction or its transcription appears incomplete.','bicomodules or comodules; scan needed')
whole('10_scan129',6,'mathematics: the base of B in the preceding construction is k-prime, and the twisting datum is its torsor P (or corresponding module L); G denotes the new functor, so twisting by G has no defined meaning here.','k-prime→B; twisting using P',cert='medium')
whole('10_scan132',3,'mathematics: in the example U=k(G) is commutative for every finite group G. Commutativity of G is equivalent to cocommutativity of the diagonal on U, or commutativity of the dual A.',r'\Delta_U (or A) commutative in place of U commutative',cert='high')
add('10_scan134',7,'du premier membre','mathematics: End(F(X) tensor F(Y)) is the tensor product of the endomorphism algebras; this is the second member of the written isomorphism, not the first.','du deuxième membre',cert='high')
whole('10_scan135',5,'mathematics: the map starts from A and is constructed using its iterated reduced diagonal, but its target uses the otherwise undefined I-plus in place of A-plus; n and m also alternate in the same definition.',r'A^+ in place of I^+; use one iteration index',cert='medium')
save_suspects()
