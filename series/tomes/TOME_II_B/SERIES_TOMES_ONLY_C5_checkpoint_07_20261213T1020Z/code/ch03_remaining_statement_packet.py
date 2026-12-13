#!/usr/bin/env python3
"""Reproduce the documentary statement-only Chapter3 tail packet. No masters."""
import csv, hashlib, json
from pathlib import Path
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parents[2]
BOOK=ROOT/'TOME_II_B'
OUT=BOOK/'records/research'
DRAFT='source/draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_chow_surfaces_k3.tex'
MORETTI='tmp_sources/ch03_moretti2610.17536v1_source/hyperelliptic-K3-MMP_12.tex'
DCM='tmp_sources/ch03_dcm_math0005249v1_source/source.tex'
FF='source/library/arXiv_2607.07528/main.tex'
KS='tmp_sources/ch03_openai_ks_introduction.tex'
BLOCH='tmp_sources/ch03_openai_bloch_introduction.tex'
rows=[]
def add(n,atom,title,setup,statement,locator,reading,limit,label,status):
 rows.append(dict(packet_id=f'CH03-TAIL-{len(rows)+1:02d}',family_id=f'CH03-F{n:03d}',
 atom=atom,title=title,hypotheses_and_definitions=setup,statement_only=statement,
 exact_source_locator=locator,primary_reading_status=reading,scope_limit_or_remaining_gate=limit,
 proposed_tex_label=label,proposed_classification=status,master_action='none; root per-clause approval required'))

add(42,'all-powers','Jannsen all-powers criterion',
 'Rational Chow motive with the algebraic parity projectors in the cited criterion; numerical-triviality ideals in endomorphisms of tensor powers.',
 'Retain the criterion relating finite-dimensionality to algebraic parity and the appropriate numerical nilpotence condition on every tensor power. Exact alternative formulations must be checked in Corollary3.9 before printing.',
 DRAFT+':363–376; inherited primary lead Jannsen2006 Cor3.9, author pp9/11, https://epub.uni-regensburg.de/556/1/05-2006.pdf',
 'Inherited exact locator only; no fresh current-run primary receipt by inventory or proof_structure.',
 'This is a preserved lead, not a fully reconstructed primary theorem. Nilpotence only in End(h(S)) is insufficient.',
 'known:ch03-all-powers-nilpotence','known-source candidate; primary-statement gate')
add(43,'critical-projector','Critical alternating projector',
 'Complex projective K3 S; t=22-rho(S); a_(t+1) is the alternating idempotent on t2(S)^(tensor(t+1)).',
 'a_(t+1) is homologically zero; if composition-nilpotent in this exact endomorphism ring, it is zero. The unnormalized determinant satisfies D²=(t+1)!D. Its critical partial trace is zero.',
 DRAFT+':349–361','Exact local statement read; formal consequence, not a literature-priority claim.',
 'Homological vanishing is not nilpotence. The critical partial trace cannot lower the obstruction.',
 'lem:ch03-critical-alternating-projector','formal proof obligation at exact tensor-power scope')
add(44,'chow-retraction','Actual Chow retraction',
 'Maps u:M→N and v:N→M in rational Chow motives, N of abelian type; vu=lambda id+R, lambda nonzero, R nilpotent.',
 'vu is invertible and M is a Chow retract of N, hence finite-dimensional with the corresponding determinant vanishing.',
 DRAFT+':378–388','Exact local statement and finite geometric-series formula read.',
 'A homological splitting does not include Chow nilpotence. Mere algebraicity of a Kuga–Satake class does not supply the retraction.',
 'prop:ch03-chow-retraction-criterion','conditional formal consequence; exact premises retained')
add(45,'Voisin2014','Voisin conditional Kuga–Satake family theorem',
 'Smooth projective rationally connected X; rank(E)=dim(X)-2, det(E)=-K_X; a general section through two general points has smooth connected zero surface with q=0. Fix the polarized K3 genus induced by an ample line bundle on X.',
 'Assuming algebraicity of the Kuga–Satake correspondence for a general polarized K3 of that genus, the cited theorem supplies a Chow splitting into an abelian motive for every smooth K3 zero surface.',
 DRAFT+':390–400; inherited primary lead Voisin2014 setup(17)–(18), Prop1.3, Th3.5–3.6, printed167/171–172; author JDG-97-1-A8-Voisin.pdf',
 'Exact local hypotheses read; fresh current-run primary statement not yet opened.',
 'Retain primary gate. Separate this 2014 conditional family theorem from Voisin2015/2025 universal-cycle correction.',
 'known:ch03-voisin-conditional-kuga-satake','known conditional-source candidate; primary gate')

mr='Fresh author TeX statement and pinned PDF locator read; no full primary proof audit in this packet.'
ms='recent primary statement matched; full proof audit pending'
add(46,'A','Moretti Theorem A',
 'Complex projective K3 X with Picard rank one; projectivity is the global context at source line119 although TheoremA abbreviates complex K3. Hyperelliptic means irreducible curve with hyperelliptic normalization.',
 'For every finite number of general points of X, a hyperelliptic curve on X passes through them.',
 MORETTI+':119,122–124; arXiv2610.17536v1 TheoremA p1',mr,
 'No prescribed genus, primitive linear system, nodality, or arbitrary prescribed points is part of A.',
 'known:ch03-moretti-hyperelliptic-connection',ms)
add(47,'B','Moretti Theorem B',
 'K3 X over a number field with geometric Picard rank one.',
 'After some finite extension of the ground field, quadratic points are Zariski dense.',
 MORETTI+':130–142; TheoremB p1',mr,
 'The primary explicitly states degree-two points. The weaker degree-at-most-two consequence is valid; neither density of rational points nor a degree bound on the preliminary extension is stated.',
 'known:ch03-moretti-quadratic-points',ms)
add(48,'C','Moretti Theorem C',
 'Complex polarized K3(X,L), rho=1; universal length-two incidence over P⊂X^[2].',
 'A rational surface P in X^[2] exists whose incidence correspondence dominates X.',
 MORETTI+':144–149; TheoremC p2',mr,
 'Incidence domination is not a Chow-motive retraction and does not by itself prove finite-dimensionality.',
 'known:ch03-moretti-rational-incidence',ms)
add(49,'D-rational','Moretti Theorem D credits Beauville–Voisin',
 'Complex projective K3 X and its canonical integral degree-one point class c_X.',
 'The seven-term modified small diagonal Gamma3(X,c_X) vanishes in CH^4(X^3)_Q.',
 MORETTI+':150–160; TheoremD p2',mr,
 'Known Beauville–Voisin conclusion; the distinct incidence proof route must be retained without a novelty claim.',
 'known:ch03-moretti-bv-incidence','known, cited; distinct source proof route')
add(49,'D-integral','Integral incidence annihilator',
 'Picard-rank-one complex projective K3; rational incidence surface as above of positive incidence degree N, canonical mark; the local argument separately states a curve in the nonreduced-incidence image.',
 'The integral modified small diagonal is killed by2N. Several incidence degrees give the annihilator2gcd(N1,...,Nr).',
 MORETTI+':162, discussion p3; local formulation '+DRAFT+':439–501',
 'Primary integral-bound assertion opened; integral incidence proof not freshly audited.',
 'Keep the annihilator, degree, and incidence premises. Rational vanishing alone supplies no specified integral torsion order.',
 'prop:ch03-incidence-integral-annihilator','distinct integral source assertion; proof gate')
add(50,'E','Moretti Corollary E',
 'P from the preceding incidence construction; E_HC is the nonreduced Hilbert–Chow divisor.',
 'Each curve component of the image in X of P∩E_HC is constant-cycle. The source phrases every component as a constant-cycle curve; applicability includes the curve-image property.',
 MORETTI+':164–167; CorollaryE p3',mr,
 'E is a corollary, not a theorem. The required nonempty curve-image property must not be assumed for an arbitrary rational P.',
 'known:ch03-moretti-constant-cycle',ms)
add(51,'F','Moretti Proposition F',
 'Very general primitively polarized complex K3(X,L) of genus g; integer r≥1.',
 'If g=r(r+1), |L| has a rational covering family of nodal hyperelliptic curves of geometric genus2r; if g=(r+1)^2, the corresponding genus is2r+1.',
 MORETTI+':178–182; PropositionF p4',mr,
 'Preserve the distinct vector-bundle method, very-generality and primitive-system hypotheses; F is a proposition.',
 'known:ch03-moretti-primitive-families',ms)

add(52,'partition-calculus','de Cataldo–Migliorini incidence constants',
 'Smooth irreducible quasiprojective surface X over an algebraically closed field; rational Chow groups. For nu=1^a1...n^an, X^(nu)=product X^(a_i); hatGamma^nu is the reduced incidence quotient by the product of symmetric groups.',
 'For mu≠nu, transpose(hatGamma^nu)∘hatGamma^mu=0. For mu=nu it equals m_nu Delta, m_nu=(-1)^(n-length(nu)) product nu_i. The constants for(2,1) and(3) are-2 and3.',
 DCM+':253–280,294,846,865–869,888–893; arXivmath/0005249v1 Props5.1.3–5.1.4 p9',
 'Exact primary definitions and statements read, with selected adjacent proof text; no full decomposition-proof audit.',
 'Retain multiplicity-one incidence closures and finite quotient normalization.',
 'known:ch03-hilbert-incidence-normalization','known, cited; exact primary statements matched')
add(52,'motivic-sum','de Cataldo–Migliorini Hilbert-scheme motive',
 'Smooth irreducible projective surface X over an algebraically closed field; n≥0; rational effective Chow motives and preceding partition notation.',
 'h(X^[n]) is naturally the sum over partitions nu of h(X^(nu)) with Lefschetz shift n-length(nu); the normalized inverse uses1/m_nu. The following remark extends this motivic theorem to any field.',
 DCM+':1853–1896; Th6.2.1/Rem6.2.2 p18; Chow-groupTh5.4.1 at1580–1595,p15',
 'Exact theorem, immediate context and any-field remark opened; full proof not freshly audited.',
 'The source explicitly excludes integral Chow coefficients; quotient motives use rational averaging.',
 'known:ch03-dcm-hilbert-motive','known, cited; exact primary statements matched')
add(53,'definition','Super-Kummer definition',
 'K is a complex hyper-Kähler sixfold of generalized Kummer type; G≅(C2)^5 consists of automorphisms trivial on H² and H⁴; Y_K is the crepant blowup resolution of K/G.',
 'A K3 S is super-Kummer if S^[3] is bimeromorphic to some Y_K.',
 FF+':337–355,2981–2984; Definition9.1',
 'Exact supplied primary setup and definition freshly opened.',
 'This is a specified subfamily, not every hyper-Kummer K3 and not the inequality rho≥16.',
 'def:ch03-super-kummer','definition; exact source scope')
add(53,'Th9.7','Floccari–Fu Theorem9.7',
 'Projective super-Kummer K3 S in the preceding sense.',
 'h(S)_Q belongs to the thick tensor subcategory of rational Chow motives generated by an abelian fourfold of Weil type and discriminant1.',
 FF+':3077–3081; Theorem9.7',
 'Exact primary statement freshly opened; normalization issues require separate F055/F056 audit.',
 'No all-K3 conclusion. Keep exact fourfold/discriminant scope and the repaired-proof source diagnosis.',
 'known:ch03-super-kummer-abelian-motive','recent primary theorem; correction/reproof gate')
add(54,'Cor9.8','Floccari–Fu Corollary9.8',
 'Projective K3 S; rational quadratic embedding T(S)_Q→U_Q²⊕<-1>⊕<-b>, positive integer b≡3mod4.',
 'The same abelian-fourfold-generated rational Chow-motive conclusion holds.',
 FF+':3083–3090; Corollary9.8',
 'Exact supplied primary statement freshly opened; proof not freshly audited.',
 'Rational quadratic embedding is not a rank inequality; integral-lattice/isogeny extension is a distinct proof step.',
 'known:ch03-super-kummer-rational-criterion','recent primary corollary; correction/reproof gate')
add(55,'fault-tests','Incidence normalization and raw-support diagnosis',
 'Multiplicity-one(2,1) incidence Z from S² to S^[3], j(x,y)=x+2y; for the divisor test use D on S and beta=H_D². Near a curvilinear length-three point the raw exceptional divisor has cusp4b1³+27b0²=0.',
 'Z^tZ=-2Delta. The divisor-square scalar test is-8deg(D²), rather than-4deg(D²). The ordered double-support coordinate does not define a global morphism from the raw cusp divisor to S².',
 DRAFT+':670–698; FloccariFu_HilbertChow_repair.md; original scalar statement '+FF+':3240–3252',
 'Primary scalar statement and local correction assertions read; no independent correction proof claimed by this extraction.',
 'Keep the coefficient error and domain-of-definition error separate. A corrected Gamma formula cannot be applied to arbitrary beta without the exceptional-component premise.',
 'prop:ch03-incidence-normalization-correction','specific source-error assertion; independent proof gate')
add(56,'six-operations','Repaired six-operation nonvanishing assertion',
 'Very general rank16 super-Kummer setup: Y birational to S^[3], f:Bl_(B[2])B→Y for a Weil-type abelian fourfold B, Chow-ring-object birational correspondence phi; beta=phi_*f_*[Bl B] has nonzero cohomology. beta1,beta2,beta3 are DCM components. Required imported inputs include Riess, divisor annihilation on t2, very-general invariant line and specialization.',
 'The six operation types factoring through h(Bl B) are scalar on their specified surface or transcendental summands, with coefficients2,2,4,6 in the D,Dprime;T1;T2;L tests. If beta2=beta3=0, the two G_i scalars use-2 times the integrals against j*beta1. These six tests cannot all vanish for the indicated nonzero beta; a nonzero scalar factorization gives a Chow retraction.',
 DRAFT+':651–668,707–738,749–788; original scalar statement '+FF+':3240–3252',
 'Exact local assertions read. Inventory also encountered the local repair proof while extracting scope; no blind-proof claim.',
 'All six operator definitions, the exceptional-component restriction before G_i and extension from very-general members need proof. Correcting one numeral does not certify the full theorem.',
 'prop:ch03-super-kummer-incidence-repair','local repair assertion; independent proof/primary gates')

add(57,'target','Exact prescribed Kuga–Satake target',
 'Complex primitively amply polarized K3(S,h), h²=2d; V=h-perp⊂H²(S,Q), dimV=21, signature(2,19); T=NS(S)_Q-perp. Fix a rational quadratic polarization on T and all full even-Clifford data, parity right-multiplication identification, weight-one polarization/duality and chosen isogenous abelian realization A_S; W=H¹(A_S,Q).',
 'The prescribed kappa:T→W⊗W⊂H²(A_S×A_S,Q) is realized by an actual Gamma∈CH²(S×A_S×A_S)_Q inducing exactly this map on T with all chosen normalizations.',
 KS+':9–32; primary introduction§1.1 pp2–3',
 'Fresh official author-repository TeX and pinned PDF target opened.',
 'No simple-spin replacement; no merely motivated or absolute-Hodge class; no Chow retraction is supplied by the target definition.',
 'def:ch03-prescribed-kuga-satake-target','proposed-manuscript definition')
add(57,'Th1.1','Proposed conditional Kuga–Satake recovery',
 'Preceding target setup; Hg(V)=SO(V,q).',
 'The manuscript asserts equivalence of: actual alpha∈CH²(S×B)_Q for some abelian B with nonzero V→H²(B,Q); smooth connected projective surface Y and dominant generically finite morphism f:Y→S with nonzero trace of the image of wedge²H⁰(Y,Omega¹) in H⁰(Y,Omega²); realization of every stipulated prescribed full Kuga–Satake target. Then T=V and the cup-form primitive full-Clifford target is also realized.',
 KS+':36–55; Theorem1.1 p3','Fresh official primary exact statement opened; proof not audited.',
 'Existence of an initial actual cycle or cover remains an external unproved premise.',
 'conditional:ch03-kuga-satake-recovery','proposed conditional theorem; full proof audit pending')
add(58,'Th1.2','Proposed componentwise specialization',
 'A fixed degree2d primitive ample K3 moduli component; input(i)or(ii)above holds very generally in the relevant full period charts, outside countably many proper closed analytic subsets.',
 'Every member of the component satisfies prescribed full-target algebraicity for all stipulated standard data. Witness cycles, abelian varieties and covers need not vary in a family.',
 KS+':57–61; Theorem1.2 p3','Fresh official exact statement opened; specialization proof not audited.',
 'An unspecified dense set does not replace the very-general premise. Picard jumps, the full flat class and normalizations are part of the proof obligation.',
 'conditional:ch03-kuga-satake-specialization','proposed conditional theorem; full proof audit pending')
add(59,'Cor1.3','Proposed all-degree consequence',
 'The preceding very-general existence premise holds in the required polarized components in every degree.',
 'Every complex projective K3 has the prescribed full Kuga–Satake correspondence.',
 KS+':63–65,71; Corollary1.3 p3',
 'Exact primary statement and its short proof read; this does not audit Theorems1.1–1.2.',
 'Input in one component yields only that component; no unconditional existence or general Chow retraction.',
 'conditional:ch03-kuga-satake-all-degrees','conditional consequence of proposed theorems')
add(60,'Th1.1','Proposed Bloch theorem for p_g=q=0',
 'Smooth connected projective complex S with p_g=q=0; integral zero-cycles modulo rational equivalence.',
 'The manuscript claims degree:CH0(S)→Z is an isomorphism, without minimality, fundamental-group or construction hypotheses.',
 BLOCH+':3–29; Theorem1.1 p1','Fresh official exact statement opened; proposed proof not audited.',
 'Retain proposed status. Inherited PASS labels, coefficient experiments and source availability do not establish the theorem.',
 'proposed:ch03-bloch-pgqzero','proposed theorem; unresolved validation gate')
add(61,'Cor1.2','Proposed p_g=0 integral Albanese conclusion',
 'Smooth connected projective complex S with p_g=0; integral CH0.',
 'The manuscript claims alb:CH0(S)^0→Alb(S)(C) is an isomorphism, combining its proposed regular case with the classical non-general-type Bloch–Kas–Lieberman input.',
 BLOCH+':31–44; Corollary1.2 p1','Fresh official statement opened; no full proof audit or BKL-primary closure in this packet.',
 'Keep the dependency on the proposed theorem and the separate BKL input.',
 'proposed:ch03-bloch-albanese','proposed consequence; unresolved validation gate')
add(62,'Cor1.3','Conditional motivic and Hilbert-scheme consequences',
 'Smooth connected projective complex S with p_g=0, assuming the asserted zero-cycle theorem and exact established surface-motive criteria.',
 'Claimed consequences: t2(S)=0 and Kimura finite-dimensionality. If also q=0, h(S)_Q=1⊕L^(direct-sum b2)⊕L²; every S^m and S^[n] has pure-Tate rational motive, rational cycle maps are isomorphisms and odd cohomology vanishes, including m=n=0.',
 BLOCH+':223–269; Corollary1.3 p4','Fresh official exact statement and named motivic dependencies read; main proposed proof not certified.',
 'All-powers cycle injectivity follows from pure Tate, not finite-dimensionality alone. The p_g=0,q>0 branch does not assert pure Tate.',
 'conditional:ch03-bloch-motivic-consequences','conditional on proposed theorem and classical inputs')
add(63,'coefficients','Finite Quot coefficient subclaims',
 'Exact determinant-fixed Quot construction and two-output class in the proposed manuscript; k=K². For1≤k≤5 use(d,p)=(4,0)ifk=1 and(3,k-2)otherwise. For k=9 useL1=L2=0,D=3K,n=20,p=7 and the length-two contribution.',
 'Local finite claims: v=2d>p+2 in the first range, selected terms N=0,m_H=0,m_T=p; in the k=9 branch v=13,p+2-v=-4 and the length-two coefficient is6 per weight order, hence c_mid=12.',
 DRAFT+':1037–1056,1074–1105,1120–1141; original proof sections not reproduced',
 'Exact local coefficient assertions read; associated proof prose was encountered during extraction.',
 'The complete construction and class definitions remain indispensable. Finite arithmetic does not establish localization, two-output universality, nonzero global diagonal coefficient or Bloch’s conjecture.',
 'ex:ch03-quot-coefficient-controls','finite subclaims only; global proof gate retained')

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
OUT.mkdir(parents=True,exist_ok=True)
tsv=OUT/'CH03_REMAINING_STATEMENTS_ONLY.tsv'
with tsv.open('w',newline='')as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
intro=[
 '# Chapter 3: remaining statement and setup packet','',
 f'This documentary packet has {len(rows)} atomic entries refining {len(set(r["family_id"]for r in rows))} existing scope families F042–F063. These are occurrences and scope distinctions, not new-result counts or master admissions. Suggested labels are proposals. No source proof body is reproduced.','',
 '## Sources and exposure','',
 'Primary originals stay outside TOME. Moretti’s main document ends at line981; an older duplicate introduction after that line is excluded. Its E is a corollary and F a proposition. Primary statement reading is not a full proof audit.','',
 'Inventory has seen exact statements and nearby context, including Moretti’s introductory proof sketch, the short KS Cor1.3 proof, selected de Cataldo–Migliorini adjacent proof passages and local draft portions of the incidence repair and Quot calculation. No new statement-first derivation is claimed by inventory. A proof worker can use this proof-free packet before opening those bodies.','',
 'Jannsen2006 and Voisin2014 remain primary-statement gates. Proposed September2026 Kuga–Satake and Bloch claims remain proposed or conditional; inherited reading/PASS assertions have not become current proof events.','',
 'The distinct Voisin2015 universally-defined-powers proof problem concerns its Hilbert-scheme application, not the eventual-vanishing theorem in §3 and not Voisin2014. The higher-diagonal worker records the exact correction and independent Neguț–Oberdieck–Yin replacement.','']
for r in rows:
 intro += [f'## {r["packet_id"]} · {r["family_id"]} · {r["title"]}','',
 '**Hypotheses and definitions.** '+r['hypotheses_and_definitions'],'',
 '**Statement.** '+r['statement_only'],'',
 '**Exact locator.** '+r['exact_source_locator'],'',
 '**Reading scope.** '+r['primary_reading_status'],'',
 '**Remaining limit.** '+r['scope_limit_or_remaining_gate'],'',
 '**Proposed destination/status.** '+r['proposed_tex_label']+'; '+r['proposed_classification']+'.','']
md=OUT/'CH03_REMAINING_STATEMENTS_ONLY.md';md.write_text('\n'.join(intro))
sources=[MORETTI,DCM,FF,KS,BLOCH,DRAFT,
 'tmp_sources/ch03_moretti2610.17536v1.pdf','tmp_sources/ch03_dcm_math0005249v1.pdf',
 'tmp_sources/ch03_openai_ks20260910.pdf','tmp_sources/ch03_openai_bloch20260924.pdf']
receipt={'saved_utc':datetime.now(timezone.utc).isoformat(),'rows':len(rows),
 'families':len(set(r['family_id']for r in rows)),
 'sources':[{'path':s,'sha256':sha(ROOT/s)}for s in sources],
 'outputs':[{'path':str(p.relative_to(BOOK)),'sha256':sha(p)}for p in[tsv,md]],
 'master_files_modified':False,'source_originals_copied_into_deliverable':False,
 'exposure':'Exact primary statements plus introductory/adjacent excerpts and local draft repair/Quot proof passages disclosed in the packet. No blind derivation claimed.',
 'provenance':'Inventory agent, inherited GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed. No independent-model validation claimed.'}
(OUT/'CH03_REMAINING_STATEMENT_PACKET_RECEIPT.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'rows':len(rows),'families':receipt['families'],'outputs':receipt['outputs']},ensure_ascii=False))
