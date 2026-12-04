from pathlib import Path
import csv
r=Path('CAMP_WORK/records')
def add(name,rows):
 with (r/name).open('a',newline='') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)

add('SOURCES_READ_DOCUMENTS.tsv',[
 ['sec:cartier-divisors','Cote33 scan123 and cote58 scans049,047; every supplied French line reread beside English before writing. Missing prior definition of relative rational functions is retained as a gap.','Stacks01WQ Definition31.14.1 and full Lemma31.14.2;056P Definition31.19.2 and full Lemma31.19.1;062Y full Lemma31.19.9;0AFW full section and Lemma15.119.2 splitting proof;02SE full section, particularly full proofs0BE8 and0BE9.']])
add('LITERATURE_READ_DOCUMENTS.tsv',[
 ['The Stacks Project Authors. (2026). Effective Cartier divisors. Section31.14,Tag01WQ.','Definition31.14.1 and Lemma31.14.2, with complete local-generator/nonzerodivisor proof.','sec:cartier-divisors','https://stacks.math.columbia.edu/tag/01WQ.'],
 ['The Stacks Project Authors. (2026). Relative effective Cartier divisors. Section31.19,Tag056P.','Definition31.19.2; full base-change proof Lemma31.19.1; full fiber criterion Lemma31.19.9,Tag062Y, including local finite-presentation and flatness hypotheses.','sec:cartier-divisors','https://stacks.math.columbia.edu/tag/056P; https://stacks.math.columbia.edu/tag/062Y.'],
 ['The Stacks Project Authors. (2026). Picard groups of rings. Section15.119,Tag0AFW.','Full Lemma15.119.2 tensor-invertibility and finite locally free rank-one equivalence; splitting via a finite preimage of1. Entire short section read.','sec:cartier-divisors','https://stacks.math.columbia.edu/tag/0AFW.'],
 ['The Stacks Project Authors. (2026). The Weil divisor class associated to an invertible module. Section31.28,Tag02SE.','Complete section read; full proofs Lemmas31.28.6–7,Tags0BE8–0BE9, normal injectivity ofPic→Cl and local factoriality criterion.','sec:cartier-divisors','https://stacks.math.columbia.edu/tag/02SE; https://stacks.math.columbia.edu/tag/0BE8; https://stacks.math.columbia.edu/tag/0BE9.']])
add('FIELD_READ_DOCUMENTS.tsv',[
 ['Stacks01WQ;056P;062Y','2026-12-04','maintained primary reference; relied definitions and complete proofs read','in book','sec:cartier-divisors','Distinguished relative flat Cartier divisor from absolute vertical divisor, and nonreduced relative fiber from failure of relative flatness. Missing source R_X/S definition not reconstructed.'],
 ['Stacks0AFW;02SE;0BE8;0BE9','2026-12-04','maintained primary reference; complete relied proofs read','in book','sec:cartier-divisors','Matched rank-one splitting to raw58/049–047; distinguished Picard from Weil classes and checked nonprincipal ideal and cone examples directly.']])
who='GPT-6 Astra Pro; /root/read_documents; inherited reasoning setting'
checks=[
 ('W:CARTIER:sheaf-quotient','source rereading and local construction','Read33/123 fully. Distinguished sections of quotient sheaf from quotient of global sections; P1 rational point uses equations t and1 and has nonprincipal degree1. Missing relative-rational-sheaf convention explicitly retained.'),
 ('W:CARTIER:relative','primary proof reading and exact examples','Read full056P base-change and062Y fiberwise proofs. OnSpec k[t,x], x and x²−t are relative Cartier, the latter rank2 flat with nonreduced central fiber; t is absolute Cartier but not relative. Tensor exact sequence proves arbitrary base-change preservation.'),
 ('W:CARTIER:projective-ideal','used and rechecked in this run','Read58/049–047 French beside English. Finite inverse identity gives dual-basis splitting. Conversely a projective submodule ofK embeds in a free direct sum; evaluation at one nonzero vector forces finite coordinate support, giving finite generation and inverse.'),
 ('W:CARTIER:Pic','primary proof reading and generic-fiber check','Read complete0AFW rank-one/tensor-invertible proof. Generic rank-one projective embeds inK; isomorphisms are scalar homotheties and local generators make tensor multiplication an isomorphism. No Weil-class identification without hypotheses.'),
 ('W:CARTIER:quadratic-ideal','independent exact calculation','ForR=Z[s],s²=−5,I=(2,1+s), I²=(2) follows from2=2(1+s)−(1+s)²−4. Dual basis2,1+s with−1,(1−s)/2 pairs to1. Index2 and norm a²+5b² rule out principality; class order exactly2.'),
 ('W:CARTIER:Weil','primary proof reading and independent local example','Read02SE all statements/proofs, especially0BE8–0BE9. Conek[x,y,z]/(xy−z²),char≠2,is normal invariant subring ofk[u,v]; P=(x,z) height1 has two independent degree1 classes inP/mP at vertex, so its Weil divisor is not Cartier.'),
 ('EDITORIAL:CARTIER:placement','outline-to-source correction','RD18 owns both58/047 and its proof58/049. Corrected old reading-row destination fromlocal-models tocartier-divisors, updated linear cross-reference and removed049 fromRD39 source list; no mathematical material omitted.')]
add('CHECK_EVENTS_READ_DOCUMENTS.tsv',[[i,'2026-12-04',who,t,o] for i,t,o in checks])
add('SEARCH_DOCUMENTS.tsv',[
 ['2026-12-04','RD18','classical primary verification; system2','site:stacks.math.columbia.edu relative effective Cartier divisors; site:stacks.math.columbia.edu Picard groups rings; site:stacks.math.columbia.edu "The Weil divisor class associated to an invertible module"','Located01WQ,056P,062Y,0AFW,02SE,0BE8,0BE9.','Full relied proofs read and exact locators cited; no inferred restoration of missing relative rational-function convention.']])

p=r/'READING_58.tsv'
rows=list(csv.reader(p.open(),delimiter='\t'))
for row in rows[1:]:
 if row[1] in ('58_scan047.tex','58_scan049.tex'):row[4]='sec:cartier-divisors'
with p.open('w',newline='') as f:csv.writer(f,delimiter='\t',lineterminator='\n').writerows(rows)
p=Path('CAMP_WORK/READING/58.md')
s=p.read_text().replace('`sec:local-models` for 022,024,026,047,049','`sec:local-models` for 022,024,026, `sec:cartier-divisors` for 047,049')
p.write_text(s)
p=Path('CAMP_WORK/sections/25_linear_algebra.tex')
s=p.read_text().replace('Section~\\ref{sec:local-models}.','Section~\\ref{sec:cartier-divisors}.')
p.write_text(s)
p=r/'SOURCES_READ_DOCUMENTS.tsv'
s=p.read_text().replace('whose mathematics is in sec:local-models','whose mathematics is in sec:cartier-divisors')
p.write_text(s)
p=r/'DOCUMENTS_THEMES.tsv'
s=p.read_text().replace('RD18\t33:123;58:047\t','RD18\t33:123;58:047,049\t').replace('RD39\t91:119,123,121;58:049,051,053\t','RD39\t91:119,123,121;58:051,053\t')
p.write_text(s)
print('Cartier section records and own placement corrections completed.')
