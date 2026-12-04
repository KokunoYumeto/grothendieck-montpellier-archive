#!/usr/bin/env python3
"""Root reader's explicitly authored finite-group and specialization records."""
from pathlib import Path
import csv,hashlib
P=Path(__file__).resolve().parents[1];R=P/'records'
def read(name):
 with (R/name).open() as f:return list(csv.reader(f,delimiter='\t'))
def write(name,rows):
 with (R/name).open('w',newline='') as f:csv.writer(f,delimiter='\t').writerows(rows)
def add(name,rows):
 z=read(name);keys={r[0] for r in rows}
 write(name,[z[0]]+[r for r in z[1:] if r[0] not in keys]+rows)
add('LITERATURE_ROOT_ADDITIONS.tsv',[
['Milne,J.S. (2017). Algebraic groups.',
 'Chapter11, Propositions11.3–5,11.11–19 and11.40–46; finite Hopf duality, perfect-field structure and Dieudonne modules.',
 'sec:finite-flat-bridge','https://www.jmilne.org/math/Books/iAG2017.pdf; printed209–215,223–230 read; SHA503f1a7d511632af05541c52fb2bf6fc36f5a75b0323f2f9110f03dcce11fd67. Classical classification retained as background; source formula order versus length and finite torsion dual corrected.'],
['Conrad,B. (2016). Structure of solvable groups over fields.',
 'Examples1.4/2.4, pp2 and7–8; explicit wound additive form over an imperfect field.',
 'sec:finite-flat-bridge','https://math.stanford.edu/~conrad/249BW16Page/handouts/solvgp.pdf; pp1–2 and7–8 read; SHA8939f2f8ea22683b306a5e62198257749ee45bd298e8a312788b20b1dcc3ac72. Leading-coefficient obstruction independently calculated.'],
['Zink,T. (1984). Cartier theory of commutative formal groups.',
 'Theorems3.28,4.23,4.39,4.43–45,5.36/5.38; evaluation, structure equations, Cartier-ring base change and Witt decomposition.',
 'sec:finite-flat-bridge','https://imag.umontpellier.fr/~romagny/articles/zink.pdf; authorized English translation pp61–66,71–74,79–84,100–104 read, including every used proof. SHA6b44a5067eda5ee78786f4d687515f9b6d422eef35e668fd04d78f868149a648. Rennes mirror failed503; Montpellier copy fetched successfully.'],
['Yang,Y. (2026). Cartier base change and specialization of smooth formal groups.',
 'TheoremsA/B/C; Proposition4.1,Theorem4.2,Proposition5.2,Corollaries5.4–5 andSection6.',
 'sec:finite-flat-bridge','https://arxiv.org/pdf/2611.41437v1; all17pages read; SHA4ebd855763b1cb9c61fcb02a4d9d7e5ff9b18304b2d23f0b3150594a7324be24. Complete finite-kernel and module proofs, examples and appendix read; main claims remain unrefereed.']
])
add('FIELD_ROOT_ADDITIONS.tsv',[
['Yang;arXiv2611.41437v1','2026-11-30','Unrefereed human-authored preprint; author declares checked AI assistance',
 'Include specialization inequalities, truncated base change, failures of full Witt base change and explicit families',
 'sec:finite-flat-bridge','All17pages read. Both semicontinuity arguments followed; finite intersections, Legendre limits, Tor induction and valuation counterexamples checked. Polynomial law and Cartier-chain changes calculated; no formal certificate or independent full theorem check claimed.'],
['Booher;arXiv2601.14006v1','2026-01-20','Unrefereed preprint; selected introduction and background inspected',
 'Exclude algorithm theorem from this bridge; explicit specialization is the continuation used',
 'sec:finite-flat-bridge','PDF p1 and4–8 read; algorithm sections4–5 not read in full, so no algorithm result imported. SHA c330164cc39649e16931b2a12e0cfa50cd78228cc636fe63133f8ff996d00753.'],
['Hoff–Lau;arXiv2601.12565v2','2026-05-27','Preprint; primary author publication page considered',
 'Record adjacent sheared-display classification lead without theorem reliance',
 'sec:finite-flat-bridge','Author page https://makoba.gitlab.io/publications/ read; no PDF proof read; third-party generated criticism not used.'],
['Madapusi–Mondal;arXiv2509.01573v1','2025-09-01','Unrefereed preprint; primary abstract considered',
 'Exclude derived finite-flat F-gauge classification from proof reliance in this classical formal-group bridge',
 'sec:finite-flat-bridge','Primary abstract read; no proof inspected and no equivalence or purity claim imported.'],
['Studnia;arXiv2611.37466','2026-11','Unrefereed preprint; search metadata and abstract lead only',
 'Exclude finite-level CM endomorphism criterion; not needed for the explicit group-law comparison',
 'sec:finite-flat-bridge','No primary proof obtained or theorem used; considered as a search lead only.'],
['Rosengarten2026;doi10.1007/s00209-026-04125-1','2026','Published paper; publisher search lead only',
 'Exclude extensions-of-unirational-groups result; imperfect-field example is proved directly from the classical source',
 'sec:finite-flat-bridge','Publisher metadata considered; no proof read and no current extension theorem asserted.']
])
z=read('FIELD_ROOT_ADDITIONS.tsv')
for r in z[1:]:
 if r[0]=='Gardner–Madapusi;arXiv2412.10226':
  r[2]='Unrefereed preprint; primary abstract and version history verified'
  r[5]='Primary version history confirms v4 April20,2026. Downloaded cached PDF is v3 April15,2025,136pages; only its first page read. Neither v3 nor v4 proof is used; no equivalence of its target with Lau’s target over every base is asserted.'
write('FIELD_ROOT_ADDITIONS.tsv',z)
add('CHECK_EVENTS_ROOT_CURRENT.tsv',[
['Yang2026:TheoremsABC','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','targeted proof check',
 'All17pages read and original Zink evaluation/structure/base-change proofs consulted. Finite-cokernel rank comparison, Hilbert–Samuel exponent, uniform isogeny error, standard-factor formulas and convex duality traced. Truncated Tor proof and two infinite-product failures reconstructed. Explicit p2 inverse, associativity, generic coordinates and torsion orders checked. General converse not claimed.'],
['sec:finite-flat-bridge:classical-groups','2026-12-04','GPT-6 Astra Pro;/root;inherited reasoning setting','used and rechecked in this run',
 'Three rank-p Hopf algebras and tangent/restricted Lie data computed. Alpha-p pairing multiplication and factorial range checked. Imperfect carry extension and wound curve have explicit splitting obstruction. Covariant Cartier and contravariant crystal slope conventions separated; finite torsion dual uses fraction-field quotient.'],
['Yuan1968:Remark2.11:invariant-ring','2026-12-04','GPT-6 Astra Pro;/root;non-author of module-divisor section','independent re-proof',
 'PASS independent diagnosis: read original printed49–50 and visually inspected original p50. In char2 the displayed derivation kills x^3+y^5, whose odd exponents exclude membership in E[x²,y²,z²]. Only Remark2.11 displayed kernel computation and its consequences are contradicted; main theorems with their Hom hypothesis and Section3.1 are not refuted.'],
['Ladegaillerie1974:Theorem7.1:boundary-scope','2026-12-04','GPT-6 Astra Pro;/root;non-author of graph-embedding section','independent re-proof',
 'PASS scope diagnostic after paired raw132/026 reading: standard meridian-longitude bouquet in a closed torus induces H1 and H¹ isomorphisms over every nonzero ring, but H2 distinguishes it. Thus homology criterion requires nonempty boundary/H2=0 when closed surfaces are admitted. Also interior-embedding convention needed for standard two-sided tubular model; boundary circle of annulus is a homotopy equivalence. No definite error attributed to unavailable original convention.']
])
z=read('IDEAS_ROOT.tsv')
for r in z[1:]:
 if r[0]=='W-R36':
  r[1]='119/202–203,223–225'
  r[3]='Finite group schemes retain infinitesimal and imperfect-field structure; Cartier modules distinguish formal groups from p-divisible groups and make current specialization inequalities computable.'
  r[4]='Compute the three order-p Hopf algebras and duality, an imperfect nonsplit extension and wound group, and a two-variable family specializing multiplicative times additive to length-two Witt, including torsion dimensions and polygons.'
write('IDEAS_ROOT.tsv',z)
with (P/'audit/ROOT_LITERATURE_READINGS.md').open('a') as f:
 f.write('\n## Finite groups and Cartier specialization,4December2026\nRaw119202203223224225French/English freshly read, correcting oldR36range204205226228. Yang2611.41437v1ALL17pages, including all Sections2–6 and AppendixA, read. Its covariant slope is 1-d/h; do not identify it with contravariant crystalline slope. Zink1984 English translation pp61–66,71–74,79–84,100–104 read; outer truncation80–83 was reread separately in full. Theorem4.45 specifically removes Cartier-ring completion under finite-presentation hypothesis; do not confuse this with failed Witt-ring tensor base change. Milne2017 printed209–215,223–230 read; source11.45 order/length typo repaired using11.46, torsion dual must use K/W. Conradpp1–2,7–8 read. Booherp1,4–8 only; no algorithm theorem reliance. GMdownload is OLDv3April2025, first page only; currentv4April2026primarymetadata verified, neither proof used. Other adjacent leads excluded individually.\n')
with (P/'audit/ROOT_SEARCH_LOG.md').open('a') as f:
 f.write('\n##4December2026,finite groups and formal specialization\nQueries included formal groups Cartier specialization November2026; p-divisible groups classification2026 sheared displays; finite flat group schemes2026 F-gauges; Studnia CM finite-level2026; Rosengarten extensions unirational groups2026; Thomas Zink Cartiertheorie kommutativer formaler Gruppen pdf1984. YangNovember30primaryabstract and all17page source selected; BooherJanuarypaper/background only, HoffLauMayauthorpage, MadapusiMondal2025abstract, StudniaNovemberlead and Rosengartenpublisherlead excluded from theorem reliance. ZinkRennesmirror503; Montpelliertranslatorcopy fetched and proof ranges read. GMv4date verified but cachedv3 explicitly distinguished.\n')
(P/'audit/YUAN_INVARIANT_RING_INDEPENDENT.md').write_text('''# Independent check of Yuan1968,Remark2.11
Reader:GPT-6 Astra Pro,/root;4December2026; not author of module-divisor section.
Source:Shuen Yuan,On logarithmic derivatives,Bulletin de la SMF96(1968),41–52,printed49–50 read;original image50 visually inspected.
In characteristic2, the displayed E-derivation has D(x)=y^4,D(y)=x²,D(z)=xyz. Thus D(x³+y⁵)=3x²y⁴+5y⁴x²=0. Distinct monomials form an E-basis; x³ andy⁵ have odd exponents, so their sum is not in E[x²,y²,z²]. The asserted equality of this subring with kerD is false. This does not refute Theorems2.6/2.9 under their endomorphism-generation hypothesis, nor the separate Section3.1 counterexample.
''')
(P/'audit/GRAPH_SPINE_SCOPE_INDEPENDENT.md').write_text('''# Independent scope check of the spine criterion
Reader:GPT-6 Astra Pro,/root;4December2026; not author of graph-embedding section.
Paired raw132/026 read directly. If closed surfaces are admitted under the phrase surface with boundary, the standard cellular bouquet K=S1∨S1⊂T² satisfies H1(K;A)≅H1(T²;A) and H¹(T²;A)≅H¹(K;A) for every nonzero ring A. But H2(K;A)=0,H2(T²;A)=A. It is not a homotopy equivalence. Nonempty boundary (equivalently H2=0 for connected compact oriented surfaces) is therefore necessary for the homology formulation.
For standard two-sided tubular embeddings also retain the convention K⊂interior X. A boundary circle of an annulus is a homotopy equivalence but cannot be sent by a surface homeomorphism to an interior core. These are scope diagnostics; the unavailable original terminology is not assumed to permit either counterexample.
''')
with (P/'WORK_LOG.md').open('a') as f:
 f.write('\n##18:55UTC\nRoot completed28thsection, finite flat/formal groups, after full Yang17page reading and selected full Zink proof ranges. Additional ownership transfers confirmed: middle takes sec:galois-invariants,milnor-witt,witt-cancellation,normal-bases; documents takes sec:profinite-representations with classical andNovember2026sources supplied. Root independent Yuan invariant-ring and graph-spine scope checks recorded. Next fixed checkpoint19:05UTC.\n')
print('Finite-group, specialization and independent-check records saved.')
