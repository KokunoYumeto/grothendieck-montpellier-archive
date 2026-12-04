#!/usr/bin/env python3
"""Root reader's individually authored K-theory and independent-check records."""
from pathlib import Path
import csv
P=Path(__file__).resolve().parents[1];R=P/'records'
def read(name):
 with (R/name).open() as f:return list(csv.reader(f,delimiter='\t'))
def write(name,rows):
 with (R/name).open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows(rows)
def add(name,rows):
 z=read(name);keys={r[0] for r in rows}
 write(name,[z[0]]+[r for r in z[1:] if r[0] not in keys]+rows)
z=read('LITERATURE_ROOT.tsv')
for r in z[1:]:
 if r[0].startswith('Weibel,'):
  r[0]='Weibel, C. A. (2013). The K-book: An introduction to algebraic K-theory.'
  r[1]='ChapterI Theorem2.7/Exercise2.8 pp12–14 and Theorem3.10/Example3.10.1 pp21–24; ChapterII §4 pp25–29, §§6–7 pp49–56, Theorem8.5/8.7.8/8.8.1 pp79–83: patching, Picard cusp, lambda operations, G0 homotopy and projective bundles.'
  r[3]='https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.I.pdf and Kbook.II.pdf; complete specified ranges read. ChapterI SHA f9662904b3f3477a05025175f1f8fd2d063156d6599f6b806137cbb2cc61fd76; ChapterII SHA529ea8a5853e9fa55279e7ad79047155409b10847bd924b56f708f0950ebc607. Earlier truncations recovered. Quillen/Mumford preliminary vanishing inputs identified.'
write('LITERATURE_ROOT.tsv',z)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
['Köck, B., & Turner, J. (2026). Exterior power operations on relative K-theory. IMRN2026(23),rnag290.',
 'Published Theorem6.4 and Proposition5.1; author-version Definitions1.1,2.3,3.3,5.3, Theorems4.2/5.4 and Proposition4.1, pp4–5,10–25.',
 'sec:k-theory-bridge','https://arxiv.org/pdf/2607.09538v2; all26pages read. SHA c7732d43c16e97afea3c52ac9e91296d963029c40a1831950fa1324be1ae5655. Publisher DOI10.1093/imrn/rnag290 verifies publication2December2026 and journal renumbering.'],
['Harris, T., Köck, B., & Taelman, L. (2017). Exterior power operations on higher K-groups via binary complexes. Annals of K-Theory2(3),409–449.',
 'Proposition5.11/Lemma5.13 and Theorem8.5/Corollary8.6/Theorem8.18; full proof ranges author-version pp18–22,26–33 with AppendixA pp34–35.',
 'sec:k-theory-bridge','https://arxiv.org/pdf/1607.01685v3; pp18–22,26–36 fully read; SHA58738e2b4b1066d3cc5f070b64eed3c73bb8a29892e9dbe6ebab3d1a35811a05. Southampton download failed401, recorded rather than claimed read. Schur-algebra field representation input remains named external theorem.']
])
add('FIELD_ROOT_ADDITIONS.tsv',[
['Köck–Turner2026; DOI10.1093/imrn/rnag290','2026-12-02','Published after refereeing; complete public author version read',
 'Include relative exterior-power theorem and redundant product axiom with constructions, proof mechanism and field-extension example',
 'sec:k-theory-bridge','All26pages of arXiv2607.09538v2 read. Published theorem6.4/proposition5.1 matched to preprint5.4/4.1. Kernel correction, difference formula, polynomial-functor identity, iterated kernels and K1 example rechecked; prerequisite HKT proofs read.'],
['Kim2026; arXiv2611.05111','2026-11-03','Preprint; abstract-level consideration only',
 'Exclude new analytic affinoid K-theory invariance theorem from this algebraic bridge',
 'sec:k-theory-bridge','Good-reduction affinoid setting differs from the noetherian polynomial-ring question. Primary full-text access not obtained; no proof reliance or proof-reading claim.']
])
add('CHECK_EVENTS_ROOT_CURRENT.tsv',[
['ROOT:K0-G0-lambda-computations','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','used and rechecked in this run',
 'Raw119/198–199,205,217–219,227–228 and mathematical lead63/097 reread in paired languages. Private letter content excluded. Dual-number Cartan map2 and periodic Tor, P1 lambda/Adams operations, G0 derived restriction and cusp patching/Picard obstruction computed. Full used Weibel ranges read.'],
['KoeckTurner2026:Theorem6.4-Proposition5.1','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','targeted proof check',
 'Complete26page preprint read; published metadata and renumbering verified. Image of diagonal is not a product ideal; corrected kernel representative gives lambda2(a-b)=lambda2a-ab+b²-lambda2b. Universal composition-to-product induction, polynomial-functor construction and higher-kernel compatibility checked. HKT supporting proof ranges read. Relative L*/k* example computes signed exterior and power Adams operations.'],
['NF-FITTING:Hadjirezaei2026:Theorem2.2','2026-12-04','GPT-6 Astra Pro;/root;nonauthor of candidate and orders section','independent re-proof',
 'PASS; full source definitions and Theorem2.2 proof pp25–28 read; original images27–28 viewed. R=Z[x],P=(x²+5),I=(2,1+sqrt(-5)) has exact presentation[[x+1,3],[-2,x-1]], first Fitting idealP and nonzero torsion localization. Claimed projective complement is killed by x²+5 and thus zero; I nonprincipal by norm2 impossibility. See audit/HADJIREZAEI_FITTING_INDEPENDENT.md; sourceSHA7d3c6792666f0b69ef6593c00502794d41470d4599325b32d2fdb830bbcbc067. Separate NEW_FINDINGS only.']
])
z=read('IDEAS_ROOT.tsv')
for r in z[1:]:
 if r[0]=='W-R31':r[1]='119/198–199,205,217–219,227–228;63/097(mathematical lead only)'
write('IDEAS_ROOT.tsv',z)
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:
 f.write('\n## K-theory bridge,4December2026\nWeibel I pp12–14,21–24 and II pp25–29,49–56,79–83 fully read; earlier truncations recovered. Köck–Turner2607.09538v2 all26pages read; source title-page Nov17 differs from v2 stamp Nov15, both recorded. Publisher verifies Dec2 publication and shifts section numbering by one. HKT1607.01685v3 pp18–22,26–36 fully read; its Lemma8.11 Euler sign is reversed in print, and Lemma5.6 states an invalid kl length bound, but only the valid boundedness is used. Monotone joint-injective simplex indices give the sufficient k+l bound. Neither typo affects the selected vanishing/composition mechanism. Original Hadjirezaei theorem independently checked as documented in its separate audit.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:
 f.write('\n##4December2026,K-theory\nQueries:algebraic K theory homotopy invariance exterior lambda operations2026November arxiv(recency45); Weibel Kbook Milnor patching theorem2.7PicardgroupMilnorsquare; site:academic.oup.com/imrn rnag290 Köck Turner exterior power operations relative K theory(recency30); Harris Köck Taelman Exterior power operations higher K groups binary complexes arxiv2017. Included Köck–Turner publishedDec2 and supporting2017 binary-complex proof. Kim2611.05111 affinoid good-reduction theorem considered abstract-only and excluded. Primary Southampton PDF401; primary arXiv alternate succeeded. PublishedKöck–Turner webpage direct open failed but primary search returned full theorem and publication history; paper proof read from arXivPDF.\n')
print('K-theory source and independent-check records saved.')
