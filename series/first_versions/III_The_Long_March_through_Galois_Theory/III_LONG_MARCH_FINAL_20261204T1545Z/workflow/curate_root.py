"""Curate proof checks, source maps and restoration metadata for the coordinating author's sections."""
from pathlib import Path
import csv,hashlib,os
base=Path(__file__).resolve().parents[1];d=base/'deliver';r=d/'planning/root'
def read(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(p,cols,rows):
 with p.with_suffix('.new').open('w',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(cols);w.writerows(rows)
 os.replace(p.with_suffix('.new'),p)
results=read(r/'RESULTS_CITED.tsv');ideas=read(r/'IDEAS.tsv');lit=read(r/'LITERATURE.tsv')
c=read(r/'CHECK_EVENTS.tsv')[:2]
events={
'external-Hua-fixed-Borel':'Read the proof of Theorem 2.1 and the post-Theorem 3.1 generalization; checked the distinction by the vanishing order-four Fourier minor.',
'COVER-A':'Reconstructed the degree-two and characteristic degree-four cusp counts, the inverse image of the deck group in Aut(V), the normalizer condition for extension, and the incompatible two fillings. Checked the four-letter word certificate and when the cohomology theorem applies.',
'COVER-B':'Compared the determinant on genuine and conjugate peripheral systems, including the one-cusp case. Checked the exponent g+n−1 and passage to open stabilizers of the finite sets.',
'COVER-C':'Read proof that one nonzero actual primary component and a discrepancy of bounded exponent suffice. Verified finiteness of the root subgroup and openness after restriction.',
'COVER-D':'Checked the CM matrix on h=(1,−ι), primitivity, the distinction from central cusp inertia, and cancellation of a central error by b^(k/ψ).',
'APP-A':'Read the two Weyl-projection proof and checked the adjustment by a principal power, the kernel and freeness. Evaluated |K|=32 and 18 orbits at n=4.',
'APP-B':'Read the construction using mutually orthogonal pinned roots and an invariant regular cocharacter, then checked why existence of a fixed torus by itself does not pick a Borel.',
'APP-C':'Checked the failed 4×4 Fourier minor directly; reviewed the variable-Borel quantifier, the classical isotropic-flag obstruction, short-weight argument, height test and G2 extremal test.',
'APP-D':'Reconstructed the cross-ratio obstruction from two k-split eigenbases and the Fourier construction over a cyclotomic field.',
'APP-E':'Reproduced the two-adic branch distinction and finite counts 8 and 192 with an exact-integer verifier.',
'APP-short':'Read the extremal weight argument and checked that only the indicated extreme lines require multiplicity one.',
'APP-sixty':'Checked the height congruence makes the two eigenvalues agree, hence kills the two-by-two minor pairing the chosen long-root lines.',
'CT-boundary':'Read the two length normalizations in the original PDF and its raw mathematical text, plus the Rouché step in §4.4. The authors’ analytic estimates were not independently reproduced.',
'CT-abelian':'Read the proof at the end of §3.2. Checked where commutators vanish under a putative character and where the approximate-line result is invoked.',
'GRH-Dirichlet':'Read the formal public statement, star inequality and terminal one-sided reduction; read the certifications. No local full-kernel replay is claimed.',
'Pagano-five':'Read the final proof assembly in §6.7 and checked conversion of the first moment to subgroup counts. The long regional estimates were not independently reproduced.',
'Pagano-three':'Read the proof assembly in §7.2 and checked the reflection and Cauchy–Schwarz implications separately. The regional estimates are reported as claims.',
'CY-transport':'Checked the unique shift and its cocycle, the difference between the field descent action and its repointed permutation.',
'CY-twenty':'Enumerated all 35 two-planes with exact binary arithmetic and checked seven rotational orbits, genera and three paired multiplier orbits.'}
for k,v in events.items():
 c.append(dict(zip(c[0],(k,'2026-12-04','GPT-6 Astra, ChatGPT Pro, coordinating author; effort not exposed','computation or formal certificate' if k in ('APP-E','CY-twenty') else 'targeted proof check',v))))
for i in ideas:
 if i['id']!='HOMOTOPY-SQUARE':
  c.append(dict(zip(c[0],(i['id'],'2026-12-04','GPT-6 Astra, ChatGPT Pro, coordinating author; effort not exposed','used and rechecked in this run',i['example_and_what_it_computes']))))
write(r/'CHECK_EVENTS.tsv',list(c[0]),[list(x.values()) for x in c])
sources=[]
for p in sorted((d/'book/root').glob('*.tex')):
 lab='sec:'+p.stem;ideas_here=[i for i in ideas if i['section']==lab]
 scans='; '.join(dict.fromkeys(i['cotes_scans'] for i in ideas_here))
 if p.stem=='boundary':scans+='; 148:002–004'
 if p.stem=='cover-restrict':scans+='; 140-2:355–356,361–363,483,487–488'
 texts=[x['work']+' ('+x['statement_used'].split('. ')[0]+')' for x in lit if lab in x['section'].split(', ')]
 texts+=list(dict.fromkeys(x['paper']+' ('+x['identifier']+')' for x in results if x['section']==lab))
 if not scans:scans={'arithmetic-bounds':'140-3:525–526, multiplier; 140-4:136–139, cyclotomic action; contemporary comparison','making':'All fourteen supplied cotes; edition colophon and publication data'}.get(p.stem,'Comparative statement, as identified in the section')
 if not texts:texts=['The bilingual Montpellier edition, cited scans; constructions and examples rederived in this section']
 sources.append([lab,scans,'; '.join(texts)])
sources.extend([['sec:reference','All fourteen attached cotes and the separate Long March edition','Montpellier archive project, transcription and editorial statement, December 2026.'],['sec:new-findings','Cote and scan at the destination of each proof reference','The individually identified papers in the result concordance and the cited recent works.'],['sec:reader','132:002–004 and 138:004–029','The comparison of finite covers and cyclic quotient dessins developed in the book.']])
write(r/'SOURCES.tsv',['section','cotes_scans','works'],sources)
