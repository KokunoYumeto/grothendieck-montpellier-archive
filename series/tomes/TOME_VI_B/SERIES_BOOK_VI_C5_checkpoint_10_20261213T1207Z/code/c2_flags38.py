from c2_ch36 import *
p=B/'READING_FLAGS.tsv'
rows=read(p)
assert len(rows)==169
data=r"""133|14|p_{\alpha+1}(f)|p_{\alpha'+1}(f)|The map starts at the successor of the chosen stage.
133|16|p_{\alpha+1}(f)|p_{\alpha'+1}(f)|The codomain of the first component in this composite fixes the index.
134|14|est dans }C'_0|The aggregate belongs to C''_0.|A family of pushouts need not be another single pushout.
136|3|p_1(f)|i_1(f) in the membership assertion.|The left factor is formed from the attachments.
137|29|elle satisfait 1.25|Use the conclusion of 1.24.|The context calls for the preceding factorization condition.
146|3|3.9.bis|(3.7 bis)|The example counts isomorphism classes as in the edition of XV p.20.
146|3|A\ge|A of size at most the bound.|Increasing stages must be essentially small and cover the category.
146|18|Hom}(A,X]|Hom(A,X), with the terms A_i at the initial level.|The smaller pieces have the required accessibility for the inner limit.
147|25|\times C_0|Use C_0 to the power of the number of comparable pairs for an upper estimate.|There is a choice of transition for each such pair.
147|33|\times s|Bound simultaneous choices by a power with exponent the size of I.|Each component requires a choice. Absorption gives the desired total with the corrected base.
152|21|ce que qui|ce qui|Duplicate connective in a relative clause.
156|16|4.2.2|4.2.3 for the diagram.|The latter is the lifting triangle, next to the equations.
159|11|b$'$) resp b)|b then b prime.|TC closed gives the first condition and TF closed gives its dual.
160|9|prop. 3.2|Proposition 4.2|This is the fixed-endpoint retract argument.
161|27|\longleftrightarrow TC|The lifting partner is F.|The factorization is by TC then F.
162|5|E'|C'|The first completed pair has left class C prime.
162|24|T\deleted{F}C',TF'|TC prime and TF prime.|The two retract closures of the trivial sides are meant.
163|32|problème\unsure{s}|problème|The inserted singular numeral governs the noun.|likely
164|7|$A$ est clos|C is left closed.|The preceding calculation concerns C, with the stated factorization assumption.
164|8|prop. 4.1. cor. 2|Proposition 4.2, Corollary 2.|Identification with the double polar requires factorization.
166|21|4.4.\unsure{7|Proposition 4.4.2.|The stability argument immediately precedes the corollary.
168|12|TF=\unsure|TF is the right polar of C.|The first closed pair fixes the side.
168|17|F_0\supset F|Retain the definition of F_0 as the right polar of TC_0.|The deletion on line 18 contains the definition used again on line 42."""
for entry in data.splitlines():
 n,j,t,r,why,*conf=entry.split('|');f='157-4_scan'+n+'.tex'
 assert t in (Path('input/B/his_french/157-4')/f).read_text().splitlines()[int(j)-1],(n,j,t)
 rows.append(dict(zip(rows[0],['157-4',f,j,t,r,why+' Mathematical or grammatical reading of the supplied TeX. No ink determination.',*([conf[0]]if conf else['sure'])])))
write(p,rows)
print(len(rows))
