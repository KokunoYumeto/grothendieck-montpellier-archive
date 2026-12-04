#!/usr/bin/env python3
"""Root writer's Riemann--Roch source records."""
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
z=read('IDEAS_ROOT.tsv')
for r in z[1:]:
 if r[0]=='W-R41':r[1]='119/206–207,230'
write('IDEAS_ROOT.tsv',z)
z=read('LITERATURE_ROOT_ADDITIONS.tsv')
for r in z[1:]:
 if r[0].startswith('Milne,J.S. (2013).'):
  r[2]+=';sec:riemann-roch'
  r[1]+=' Proper fixed-point-free deck-action trace used for equivariant Euler formula.'
write('LITERATURE_ROOT_ADDITIONS.tsv',z)
z=read('LITERATURE_ROOT.tsv')
for r in z[1:]:
 if r[0].startswith('Weibel,'):
  r[1]+=' II8.8–8.10 pp82–84: Chern character, cycle comparison and RR statement.'
  r[2]+=';sec:riemann-roch'
  r[3]+=' AdditionalIIp84 read in full, extending earlier82–83 reading.'
write('LITERATURE_ROOT.tsv',z)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
 ['Borel,A.,and Serre,J.-P. (1958). Le théorème de Riemann–Roch. Bulletin de la SMF86,97–136.',
  'Sections6–7,9,11,13: Chern/Todd definitions, proper morphism formula, projection and divisor/root computation, blowup assembly.',
  'sec:riemann-roch','https://www.numdam.org/item/BSMF_1958__86__97_0.pdf; originalpp111–115,118–119,124–125,128–129 selected full sections read, plus introduction. Sections14–16 auxiliary blowup proofs not claimed read. SHA95ca3ce0ef82b5b6c1e878b234a17d13ce31d04990135d08901014fe68733950.'],
 ['Navarro Garmendia,A.,and Navarro Garmendia,J. (2026). The Riemann–Roch theorem as a consequence of duality.',
  'Proposition2.4,Corollary2.5,Lemmas4.1–2,Theorem4.4,Corollaries4.5–6: negative tangent dual, transposed pushforward, orientation comparison and Todd/Adams formulas.',
  'sec:riemann-roch','https://arxiv.org/pdf/2611.41601v1; all7pages read; SHA56643c203e07ca083bdb7cfac89779586e30859a841e5fb2beeb5704f8c38b97. Explicitly exposition of existing results, no new theorem claimed by authors.'],
 ['Navarro Garmendia,A.,and Navarro Garmendia,J. (2026). The Riemann–Roch formula away from the small primes.',
  'Theorem1.1 andExample1.2; full §§2–5 finite-cycle isomorphism, normalized pushforward, Adams compatibility and unit-ideal weight separation.',
  'sec:riemann-roch','https://arxiv.org/pdf/2611.41663v1; all16pages read; SHA998cc6304d11cdca16961d8794775848407c19be89a9b5a8690f65521c8b9804. Human-authored preprint discloses ChatGPT discussion/drafting and Fable5.2 review.'],
 ['The Stacks Project Authors. (2026). Pseudocoherent modules and perfect complexes.',
  'Definition15.66.1,Lemma15.66.5 andLemma15.76.2: bounded-above finite free models and finite-Tor characterization of perfection.',
  'sec:riemann-roch','https://stacks.math.columbia.edu/tag/064N and https://stacks.math.columbia.edu/tag/0658; first five lemmas/proofs of064N and complete0658 proof read; no whole-chapter claim.']
])
add('FIELD_ROOT.tsv',[
 ['arXiv2611.41601v1','2026-11-30','Preprint exposition of classical results','Include duality explanation; do not list as a new RR theorem','sec:riemann-roch','All7pages read; exact negative-tangent Thom orientation and transposition proof traced. Authors explicitly disclaim original result.'],
 ['arXiv2611.41663v1','2026-11-30','Human-authored preprint; ChatGPT/Fable5.2 assistance disclosed','Include large-prime torsion formula as claim with full proof explanation','sec:riemann-roch','All16pages read; finite Chern windows, support filtration, Adams normalization and integer unit-ideal argument verified; no rational-injectivity shortcut.'],
 ['Navarro Higher Integral Riemann–Roch companion manuscript2026','2026-11-30','Unpublished manuscript cited in2611.41663; original not obtained','Exclude any higher-K theorem claim','sec:riemann-roch','Reference11 and introduction considered only; the included theorem concernsK0, not unavailable companion higher-K statements.'],
 ['Navarro Integral Riemann–Roch via Adams operations companion2026','2026-11-30','Unpublished manuscript cited in2611.41663; original not obtained','Exclude explicit-multiplier theorem not proof-read','sec:riemann-roch','Reference12 and introduction considered only; no formula attributed beyond included localizedK0 theorem.'],
 ['Stacks02UO RR statement','2026-12-04','Maintained reference statement without proof in this section','Use primary full expositions instead as proof sources','sec:riemann-roch','Full short page inspected; its future-proof placeholder is not treated as an available argument.']
])
add('CHECK_EVENTS_ROOT.tsv',[
 ['RR-DUAL-1','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','All2611.41601v1 read; Yoneda dual, proper/smooth operations, virtual Thom sign and Todd correction checked. Named six-operation identification remains classical input.'],
 ['RR-INTEGRAL-2026','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','targeted proof check','All2611.41663v1 read; m=n+d,N=max(n,m+1),negative-degree case, filtered ring isomorphism, denominator ring and weight unit ideal checked. Finite polynomial identity evaluated before Chow torsion; example15*7-4*26=1 checked.'],
 ['RR-EXAMPLES','2026-12-04','GPT-6 Astra Pro; /root; inherited reasoning setting','computation or formal certificate','P1 andP2 characteristic-class coefficients and all-integer coherent dimensions calculated; divisor Koszul sign, curve-family12lambda=kappa1,even Chern relation, dual-number infiniteTor and degree3genus2cover virtual representation checked. No formal proof certificate asserted.']
])
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:
 f.write('\n## 19:29–19:36UTC, 4December2026: Riemann–Roch\nRaw119/206207230 paired and66/002topics4/10 French read (English002 absent). BothNovember30Navarro papers completely read:2611.41601v1 seven pages and2611.41663v1 sixteen pages. Borel–Serre original selected §§6–7,9,11,13 (pp111–115,118–119,124–125,128–129) plus introduction read; its §§14–16 auxiliary blowup proofs not claimed read. WeibelII84 extends earlier82–83; Stacks064N definitions/firstfivelemmas and0658 full proof read. New localized formula explained fully, classical duality note not mislabelled new theorem. Primary arXiv abstract opens failed but exactPDFs retrieved/read with SHA ledger. Stacks02UO only statesRR and offers no proof; not used as proof reference.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:
 f.write('\n## 4December2026,Riemann–Roch current searches\nQueries:2611.41601 duality; RiemannRoch Grothendieck2026 newproof;2611.41663 smallprimes; BorelSerre1958; StacksRR; pseudocoherent perfect Tor. Found two November30Navarro sourcePDFs, read both entirely and included with distinct exposition/new-claim statuses. Unavailable companion higher-integral and explicit-multiplier manuscripts individually considered/excluded. No conclusion that the search is exhaustive.\n')
print('Recorded Riemann–Roch readings and checks.')
