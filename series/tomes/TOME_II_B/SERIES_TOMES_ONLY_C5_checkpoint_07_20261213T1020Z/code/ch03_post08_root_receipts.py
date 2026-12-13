"""Preserve bounded root readings and post-freeze proof comparisons."""
from pathlib import Path
import hashlib,json
from datetime import datetime,timezone
R=Path(__file__).resolve().parents[1]
B=R.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
now=datetime.now(timezone.utc).isoformat()
actor='root; GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed'
sources=[
 ('CH03-Vial2013Fibrations','tmp_sources/ch03_vial_fibrations_author.pdf','https://www.math.uni-bielefeld.de/~vial/algcycles-fibrations.pdf','Author preprint, complete pp12–14: setup, Proposition5.1, Lemma5.2, Theorem5.3 and local proof. The DOI metadata identifies the published2013 article, whose pagination is different.','Only the cited blowup/projector and fibration scope; not a new complete audit of every theorem.'),
 ('CH03-RosenShnidman2014','tmp_sources/ch03_rosen_shnidman1402.2233v2.pdf','https://arxiv.org/abs/1402.2233v2','Original v2,12October2014; Proposition2.3 p6 and complete section3 p8, including Theorem3.2 and proof. Introduction/GRH statements onpp1–3 also exposed.','Nonisogenous NS decomposition used. The order-four automorphism counterexample corrects the product automorphism sentence, while its needed trivial NS action survives. The conditional arithmetic classification elsewhere is not imported.'),
 ('CH03-Gu2026','tmp_sources/gu_2611_27800.pdf','https://arxiv.org/abs/2611.27800','Primary PDFpp1–6,9–10 previously opened; exact title, Heisenberg family, Theorem1.1 and Corollary1.2 pp1–2, Proposition2.1 p3 reopened before the Kummer subsection was finalized.','Every smooth Heisenberg-invariant quartic and K3s with the stipulated full-H2 rational Hodge isometry. Not every Picard-rank16 surface. The conditional double-cubic corollary is not made unconditional. No claim to a full ten-page proof audit.'),
 ('CH03-Jannsen2006','tmp_sources/ch03_jannsen2006_author.pdf','https://epub.uni-regensburg.de/556/1/05-2006.pdf','Root opened physical3 and10, authorpp2 and9, including Theorem0.2 and Corollary3.9/full local proof. The worker broader exact read is in CH03_NILPOTENCE_FAMILY_PRIMARY_RECEIPTS.json.','Homological ideal in the introduction and numerical ideal in Section3 distinguished. All powers retained; no common nilpotence exponent asserted.'),
 ('CH03-Voisin2014','tmp_sources/ch03_voisin2014_published.pdf','https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/JDG-97-1-A8-Voisin.pdf','Root opened complete printed167,168,171,172, including precise family setup, Theorems3.5–3.6 and the final argument. Worker read Prop1.3 and all local lemmas/proofs at scopes in its primary receipt.','Conditional general-moduli Kuga–Satake premise retained; actual Chow retraction for every smooth member of the specified family. No full Catanese construction audit claimed.'),
 ('BCE-Yin2015','tmp_sources/yin2015_k3_primary_bivariant.pdf','https://arxiv.org/abs/1404.0171','Root reopened publishedpp503 and507 for Theorem1.1 and the normal forms in section3.2, after earlier exact source review.','The rank-one quartic larger ring has unconditional range43; the narrow ring range45. These are distinct from the critical44/46-factor determinants.'),
]
out={'recorded_utc':now,'read_by':actor,'chronology':'These readings occurred before this receipt, with their proof-comparison chronology preserved in the named first-save files; receipt creation time is not a claim that every source was first opened now.','sources':[{'citation_key':key,'path_outside_deliverable':path,'sha256':sha(B/path),'url':url,'opened':opened,'limits':limits} for key,path,url,opened,limits in sources]}
p=R/'records/CH03_ROOT_POST08_PRIMARY_RECEIPTS.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n')
files=['chapters/03_nilpotence_kuga_satake.tex','chapters/03_kummer_examples.tex','chapters/03_incidence_repair.tex','chapters/03_diagonal_graphs.tex','chapters/03_chow_finite_criteria.tex','chapters/03_spink_fermat.tex']
review={'recorded_utc':now,'actor':actor,'kind':'Exposed full-prose reviews and post-freeze comparisons; not a claim of a second blind reproof','chapter_hashes':{s:sha(R/s) for s in files},'scope':[
 'Full critical-projector/retraction prose checked after root bounded first derivation and separate worker first freeze. D0 and normalized partial-trace coefficient retained; compression of a nilpotent is not assumed nilpotent.',
 'Both Kummer exterior-power proofs retained: finite-dimensional parity dimension and signed Cauchy partitions. The t2 isomorphism corrects both inverse composites only after independent finite-dimensionality is established.',
 'Full corrected incidence prose checked after root and separate-worker first freezes. Chow scalarity precedes Hodge read-off; beta2,beta3 are eliminated before the beta1-only formulas. No circular finite-dimensionality assumption.',
 'The root and worker agree on−2 incidence coefficient, cusp obstruction, factors2/4/6, rank16 transcendental dimension6, and the divisor-square test−8/−2. Source canonical3240–3420 and local728–800 read only after root freeze.',
 'The Moretti worker integral proof was fully read after root first attempt. Its Tate decomposition and exact divisor cancellation resolve the support defect identified in the naive pointwise argument. Primary existence/premise closure remains separate.',
 'The full definitions-first Quot middle proof was read after root first attempt. Both Euler cancellations, length selection, extractionF=−delta²+2c1(U)delta−c2(U), and degree-two blowup integral6 checked. The nonorthogonal control is restricted to that isolated integral, not the full original insertion.',
 'Literal equality-locus/join, four-factor Gram eigenvalues, controlled sequence values, coordinate counts and Fermat sum proofs authored from the supplied definitions. Finite exact controls preserved. Subset counting, tangent excess bundle, projective-plane determinant, and six-coset Young normalization made explicit.'
 ],'first_attempts':{
 'incidence_root':'records/CH03_INCIDENCE_ROOT_FIRST_SAVE.json','incidence_worker':'records/CH03_INCIDENCE_BIVARIANT_FIRST_SAVE.json','critical_root':'records/derivations/ch03_critical_retraction_root_precomparison.md','kummer_root':'records/derivations/ch03_kummer_root_statement_first.md','moretti_quot_root':'records/CH03_MORETTI_QUOT_ROOT_FIRST_SAVE.json','literal_root':'records/CH03_LITERAL_ROOT_FIRST_SAVE.json'},'remaining_gates':['Full Chapter3 per-occurrence admission and known-input inventory','Family extension and precise Hodge-embedding applications','Global proposed project-owned Kuga–Satake/Bloch proofs','Two-edition build and visual checks for these new texts'],'human_review':False}
p=R/'records/CH03_ROOT_POST08_REVIEW.json';assert not p.exists();p.write_text(json.dumps(review,indent=2)+'\n')
with (R/'DECISIVE_STEPS.md').open('a') as f:f.write('''

## Chapter3 critical projectors, Kummer and incidence — 5December2026

The critical alternating relation is an idempotent on a tensor power; zero realization plus nilpotence on that exact power kills it. A zero partial trace alone does not. Retraction uses the finite geometric-series inverse of vu, with its projected error proved nilpotent; compression of a nilpotent endomorphism is not generally nilpotent. The exact controls include this false inference and the zero-th exterior boundary.

For the product Kummer, the summand h1(E1)⊗h1(E2) has even dimension four. Independently, the Cauchy decomposition of its fifth exterior power has no partition inside a two-by-two box. The two actual Chow composites are corrected only after finite-dimensionality of both objects is known. Nonisogeny kills Hom(E1,E2), but does not force both elliptic automorphism groups to have order two; the order-four j=1728 example fixes the mistaken inference while preserving the NS conclusion.

The incidence proof first establishes exact Chow scalarity. The raw ordered-support map fails on a cusp; reduced incidence closure supplies the correct correspondence, whose self-intersection is−2. The exceptional components are removed by divisor tests before beta1-only scalar formulas are used. The remaining Hodge class has two coefficients, killed by the two corrected diagonal scalars. A nonzero scalar then gives a literal Chow left inverse through the blown-up abelian fourfold. Root and separate-worker first attempts were frozen before inherited comparison; the exact reruns preserve14positive/6negative results.

The integral2N argument requires more than fibrewise constancy of a degree-two family. The worker's integral Tate decomposition of the incidence cycle keeps all divisor-supported terms. Its quadratic identity cancels those terms by the integral BV divisor identity, without dividing by two. The formal proof has been reviewed; geometric existence and normalization remain source obligations.

The Quot local coefficient becomes tractable only after retaining the full moving Euler ratio. A trivial summand kills every length distribution except(2,0), or(0,2) after reversal. The trace splitting of O^[2] reduces the ratio to a single linear denominator. Extraction gives−delta²+2c1(U)delta−c2(U); the ordered blowup has exceptional square pushing to−Delta and cover degree two, giving six in each order. The source's four-Chern/parity route is distinct and retained by the worker. These exact local calculations do not prove virtual localization or the global Bloch assertion.
''')
with (R/'records/HOW_THE_RUN_WORKED.md').open('a') as f:f.write('''

## 5December2026, post-checkpoint08 proof integration

The root's Kummer first attempt suggested Kimura dimensions; comparison retained the inherited signed-Cauchy method as a second proof. Reading the product-surface source revealed that nonisogeny does not exclude order-four elliptic automorphisms. The counterexample was derived explicitly and checked on its Weierstrass equation; the needed NS action was then proved independently.

Two separately frozen incidence derivations reached the same normalization and exceptional-first elimination. Both were compared with the inherited proof only afterward. The polished text preserves actual Chow scalarity and states the generic Hodge premise separately. A direct eigenline argument supplies its very-general consequence without a larger similitude-group assertion.

The occurrence audit then found literal clauses missing from otherwise general results. Root received definitions without their local calculations and froze its own proofs and finite-field plan. Exact F19² arithmetic produced the ten-row conjugate-pair table, delta19=(17,16), and the orders10/5. The same pass supplied the Gram eigenvalues,19/20/21 dimensions, L(1,d),L(2,1), and the7/16402 variable counts. The geometric equality locus was distinguished from its smooth excess product. The previously saved Young normalization finding was printed with a complete six-coset calculation.

For the Moretti/Quot tail, root first recorded the naive odd-involution mechanism and its divisor-support gap. The worker's prior integral decomposition resolved that gap. Its separate definitions-first Quot calculation derived the two sixes before opening the source simplification. Root reviewed the full calculation and corrected the wording of its nonorthogonal control so that it applies only to the isolated Hilbert-square integral. These comparisons do not substitute for the remaining project-owned global proofs.
''')
with (R/'NEW_FINDINGS.md').open('a') as f:f.write('''

## Chapter3 additions under review — not yet a chapter admission

- `corr:ch03-young-normalization`: the exact S4 calculation gives Y²=12Y. It refutes the printed factorial denominator576 and the possible replacement16; the unnormalized tensor criterion is unchanged. This is a bounded primary-source correction, not a new hook theorem or priority claim.
- `corr:ch03-nonisogenous-automorphisms`: an order-four automorphism of y²=x³−x refutes the assertion that nonisogenous elliptic factors force Aut(E1×E2)=C2². The factorwise-unit description and trivial NS action are proved; no failure of the cited counting conclusion is asserted.
- `prop:ch03-incidence-normalization`, `lem:ch03-incidence-scalars`, `thm:ch03-incidence-nonvanishing`: explicit cusp and−2 coefficient corrections, exact Chow scalar identities and exceptional-first nonvanishing proof. The finite theorem has precise geometric/rank/Hodge premises. Source-local repairs already present in inherited project work are not claimed as newly discovered here.
- `lem:ch03-critical-alternating-projector` and `prop:ch03-chow-retraction-criterion`: exact critical tensor-power and typed nilpotent-inverse mechanisms, with false trace/compression inferences excluded.
- `prop:ch03-product-kummer`: both distinct exterior-power proofs and the actual Chow-isomorphism correction are retained; the classical Kummer and blowup decompositions are credited.

The other Chapter3 main constructions and individual IDEA dispositions remain in the occurrence-level admission work. This list is being extended and is not a substitute for that complete inventory.
''')
print(json.dumps({'recorded_utc':now,'primary_sources':len(sources),'prose_hashes':len(files)}))
