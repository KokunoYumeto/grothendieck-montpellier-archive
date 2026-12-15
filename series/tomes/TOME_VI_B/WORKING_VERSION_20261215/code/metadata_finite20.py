from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'




V=B/'records/finite20';V.mkdir(exist_ok=True);F=B/'records/independent_finite49_review';G=B/'records/independent_next_categorical'
D=B/'chapters/finite_models.tex';assert D.exists()

human={
'H':('Hatcher','Hatcher2002','§1.2, Theorem 2.35 pp.139–140, §2B, §3B and §4.1.'),
'F':('Fiedorowicz','Fiedorowicz1984','Theorem 4.7, p.321.'),
'W':('Fiedorowicz','Fiedorowicz2002','Lemma and construction, pp.33–34.'),
'S':('Sweeney','Sweeney2025vOne','Example 8.2, pp.13–14.'),
'N':('Sweeney','Sweeney2026vTwo','Theorem 2.7 and Corollary 2.8, p.7.'),
'K':('Hatcher','HatcherVBKT2017','Theorem 2.11 and Corollary 2.12, pp.54–55, Proposition 2.24 p.66, Thom map pp.113–114.'),
'A':('Atiyah','AtiyahCharacters','Proposition (6.11) and Theorem (7.2), pp.45–46.'),
'M':('Miller','SullivanMiller1984','Theorem B p.40 and Theorem 10.1 pp.84–85.'),
'X':('Miller','SullivanMiller1985Correction','Correction, pp.605–609: not the §10 argument.'),
'B':('Ben-Bassat','BenBassatFiniteModel','Theorem C, p.3, proof p.14 and Conjecture 7.1 p.17, arXiv v1.'),
'T':('Tanaka as credited by Carcacía-Campos','CarcaciaCamposFiniteModel','Carcacía-Campos v1, Theorem 6.2 p.24 and Figure 5 p.25. Model from Tanaka, Example 3.8, credited there; only the former text is used.'),
'C':('Cianci and Ottina','CianciOttinaFiniteModel','Theorems 5.7, 5.10, Corollary 5.8, pp.17–20 of arXiv v1.'),
'P':('Barmak and Minian','BarmakMinianFiniteModel','Corollary 2.15, p.7 of arXiv v1.'),
'L':('Lück and Oliver','LuckOliverProper2001','Corollary 2.7, p.595, not the subsequent prime-specific assertion.'),
'D':('Baumslag, Dyer and Heller','BaumslagDyerHellerDiscrete1980','Proposition 4.1 and formulas (4.5)–(4.6), pp.14–16.'),
'E':('Evens','Evens1961','Theorem 8.1 p.238, trivial action on F₂.'),
'R':('Serre','Serre1953Spaces','Theorem 2, p.203; excess strictly below degree.'),
'Q':('Quillen','Quillen1973','Theorem A, p.93.')}

RR=B/'records/overlaps20'
lit=rows(B/'LITERATURE.tsv')
readings={}
for key,(n,k,l) in human.items():
 x=next(z for z in lit if z['key']==k)
 x['access_tier']='a'
 title='records/finite20/COMPARISON.md'
 if title not in x['reading_record']:
  x['reading_record']=title+('; '+x['reading_record'] if x['reading_record'] and not x['reading_record'].startswith('Metadata registration') else '')
 if x['scope'].startswith('Metadata registration'):x['scope']=l
 elif l not in x['scope']:x['scope']+=' '+l
 readings[k]=dict(author=n,locator=l)
save(B/'LITERATURE.tsv',lit)
for name in ('receipt.json','receipt2.json'):shutil.copy2(H/'primary20'/name,V/name)
js(V/'Source_access.json',dict(locators=readings,web_result_char_count_sha256_and_locators={"finluck20":[27247,"92b0752d52080fbdb3da702cf208bf29858093804522465664f9252418672ccc",["turn611786602view0","turn611786602view1","turn611786602view2","turn611786602view3"]],"findluck20":[18775,"ca1d2ff38d651aec8da1aaa327cac0e4700593493574b0d6736b11981609bbb8",["turn282884375view0","turn611786602view0","turn282884375view1","turn611786602view1","turn282884375view2","turn611786602view3"]],"evensText20":[18447,"aebc3d96e8216023b58c96bfde4bd656c259eae177492ba4687cf7f8c0a0fedc",["turn537713473view0","turn537713473view1","turn535709575search0"]],"search20fin":[22937,"4c1b945d9a74d494be2a91276738a187fb4187be543943c0eaa7f6d0af7ece1d",["turn529542908search6","turn529542908search0","turn529542908search1","turn529542908search2","turn529542908search3","turn529542908search8","turn529542908search4"]],"finbib20":[21509,"d12f5e813c22c764da7ef8d8cc5c50d47dc550140620bc0a2a0fd45f1d21f9c9",["turn938077342search12","turn938077342search13","turn938077342search0","turn938077342search1","turn938077342search2","turn938077342search14","turn938077342search15","turn938077342search16","turn938077342search19","turn938077342search3","turn938077342search4","turn938077342view0","turn938077342view1","turn938077342view2","turn938077342view3"]],"tanaka20":[13981,"26b3aa6ba03926a7de3487e334aed8a7765b6b44914903d439e5cf178c9ebcd1",["turn466042188search0","turn466042188search1","turn466042188search16","turn466042188search2","turn466042188search3","turn466042188search18","turn466042188search19","turn466042188search4","turn466042188search5","turn466042188search6","turn466042188search7","turn466042188search22","turn466042188search24","turn466042188search25","turn466042188search8","turn466042188search9","turn466042188search10","turn466042188search11","turn466042188search12","turn466042188search13","turn466042188search14"]],"finBibcheck20":[21546,"6a87d42239f199f698edadefa37c2a83cbb9f41d9ef5927f281b1c27be5d1cb6",["turn674072098search0","turn674072098search1","turn674072098search35","turn674072098search36","turn674072098search2","turn674072098search37","turn674072098search38","turn674072098search3","turn674072098search4","turn674072098search5","turn674072098search39","turn674072098search40","turn674072098search6","turn674072098search41","turn674072098search7","turn674072098search8","turn674072098search9","turn674072098search10","turn674072098search11","turn674072098search12","turn674072098search13","turn674072098search14","turn674072098search15","turn674072098search16","turn674072098search17","turn674072098search18","turn674072098search19","turn674072098search20","turn674072098search21","turn674072098search22","turn674072098search23","turn674072098search24","turn674072098search25","turn674072098search26","turn674072098search27","turn674072098search28","turn674072098search29","turn674072098search30","turn674072098search31","turn674072098search32","turn674072098search42"]]},note='Web hashes cover returned searchable text only (restricted excerpts), not original PDF bytes. For the latter see receipt.json and receipt2.json. Access failures in those two direct requests are separate from the successful text accesses recorded here.'))
def append(p,tx):
 assert tx not in p.read_text()
 with p.open('a') as o:o.write('\n\n'+tx.strip()+'\n')


(V/'COMPARISON.md').write_text(r"""# Finite models, chapter 6

GPT-6 Astra (OpenAI), ChatGPT Pro mode, SERIES_BOOK_VI, TOME_VI_B, 10 December 2026. This is an AI check. No human review of this book is recorded.

## Scope

DECISIONS.tsv assigns each of the 50 previously pending receipts an exact place. G.9 and G.10 remain at their original labels. The seven-element sphere is invoked by its lemma. We count only 49 decisions plus one explicit unresolved question. Inherited checks, runs and the two matching subsequent integration records are preserved in INHERITED.json. The integration had already corrected the G.17 size bound and excluded the integral degree-two Eilenberg–Mac Lane space. The other matching later text is the skeletal filtration statement. We use F^{n+1} equal to the intersection, never an assertion that the intersection is zero. No unrestricted classification has been inferred from a finite-dimensional case.

Read the per-entry records in records/independent_next_categorical/comparison.tsv (G), crosschecks.tsv and table_comparison.tsv, then records/independent_finite49_review/comparison.tsv (35 FINMON receipts) with its receipt.md and source records. The worker separation of the same model derived the finite-category cases, the cyclic obstruction, the size and fundamental-group reductions and the small-category programs before seeing the original proof sequence; the targeted and computation-only exceptions are listed in CHECK_EVENTS.tsv. In particular this is not a blind second derivation of the apex proof or the Bockstein argument. The worker's earlier support proof used the binary cup square. The root's integral argument used the rectangular presentation after hearing the rectangular strategy, not the supplied code. The explicit all-primes Bockstein lower bound was independently checked from the coefficient sequence. The two table checks use different coefficient and labelling tests. No multiplication table is deduced from the cohomology it is meant to test.

## Human texts and separate project history

Source_access.json, receipt.json and receipt2.json, together with both primary.tsv files, give the sources and exact limits. Direct reading of the text includes Fiedorowicz Theorem 4.7 p.321, Barmak–Minian v1 Corollary 2.15 p.7 (not another version's numbering), Cianci–Ottina v1 Theorem 5.7 p.17, Corollary 5.8 p.18, Theorem 5.10 p.20, and Carcacía-Campos Theorem 6.2 pp.24–25. The latter identifies the model as Tanaka's Example 3.8; we credit Tanaka through that exact passage. We did not use Tanaka's paywalled text as if read. The article by Carcacía-Campos proves the theorem for acyclic categories. Passage from arbitrary finite categories is a different problem. Ben-Bassat v1 Theorem C (pp.3,14) concerns finite simply connected CW complexes. The separate Conjecture 7.1 on p.17 is refuted by the projective plane; his theoretical proof of Theorem C is a human source, and none of the external AI-written computational files in his repository is used. Hatcher, Vector Bundles and K-Theory, version 2.2 (2017), pp.54–55, 66–68 and 113–114, gives the comparison tools for the finite lens test. Atiyah's 1961 paper, pp.45–46, yields the other route through completion. Restrict to a cyclic primary component on which the character is not the trivial character. A regular character of a quotient need not be faithful on the original group.


The open published text of Lück and Oliver at https://www.academia.edu/53860567/The_completion_theorem_in_K_theory_for_proper_actions_of_a_discrete_group (published p.595, regular-bundle argument) and their preprint at https://paperzz.com/doc/7085412/the-completion-theorem-in-k-theory-for-proper were checked through the text service after direct byte access failed. The numbering changes from 2.8 to 2.7. The least common multiple of the stabilizer orders and a positive further sum give positive rank. The action need only be proper with bounded stabilizer orders and finite dimension. For Evens use the original article text at https://www.researchgate.net/publication/240291660_The_Cohomology_Ring_of_a_Finite_Group, lines 1048–1056, Theorem 8.1 p.238. Set both base rings to F₂. Serre, Theorem 2 p.203, uses excess strictly below the degree for Z/2, distinct from his next theorem over the integers. Baumslag–Dyer–Heller pp.14–16 give the two conjugating extensions. The proof uses only the field diagonal and a passage through all primes.

We searched the B index, the attached human library and earlier papers by the relevant monoid, model, order and cohomology terms. In the prior AI work compare our_papers/prepared/E_II_SMALLMONOIDS/paper.tex lines 36–41 and 64 (already the small-sphere monoid orders), and our_papers/public/2611.01042v1/classifying_spaces_finite_monoids.tex lines 87–101, 211ff., 819–889, also in field/hexagon. The latter was checked separately at https://hexagonmath.org/2611.01042v1 and https://hexagonmath.org/pdf/2611.01042v1 pp.1–4 and 12. Its authorship note records GPT-6 Astra (OpenAI), ChatGPT Pro mode, on 10 November 2026 for the finite-dimensional case, and Claude Fable 5.2 (Anthropic), effort max, on 12 November for the general monoid result. These records distinguish earlier work from the present comparison; no human provenance is inferred from an AI paper.


Web queries included finite monoids with bounded homology and nontrivial universal group, 49 arrows in finite posets, finite categorical models of the projective plane, local groups and nilpotence of restriction, Sweeney's small monoids, Ben-Bassat's conjecture, the primary articles of Evens and Serre, and the project library. We found no matching human statement of the combined minimum among arbitrary finite categories, the all-primes arrow estimate as a single theorem, or the exact finite-category nilpotence exponent used here. None is claimed as a priority result. The independent computations support the specific finite assertions, not the classification of arbitrary unbounded types.

## Referee checks

The empty category is excluded in the quantitative exponent statement. An isomorphism class of mutually accessible objects in the lifted category is not a singleton in general. Chain stabilizers are intersections of the vertex stabilizers: an ordered chain admits no nontrivial order permutation. The quotient does not assert an equivalence on higher homotopy. The proof of a finite CW model from bounded integral homology uses the simple connectivity just proved; in general the identical argument with ordinary chains would be insufficient. For the induction the important functor is the exact induction on the free local-group set, not the assertion that a tensor comparison is an isomorphism for every diagram. Only its value on the unit is required.
""")
(RR/'COMPARISON.md').write_text(r"""# The 55 inventory comparisons

See the source-by-source mapping and chronologically separate before.tsv and proofs.tsv in records/independent_exact_match19. The supplied index returns no result tag for these rows. Fifty archive entries and five earlier mathematical statements were compared. The 55 receipts are not 55 distinct theorems. Eight were fully covered, twenty need their stated formal consequences, twenty-six need additional arguments, and the last is a false length bound. All are now represented by their named arguments. The conjecture inside the higher-homotopy question is distinguished from its resolution. The coherent homotopy-colimit calculation does not imply that arbitrary independent factorizations suffice in an unspecified model category.

Root inspected the two original scans 278 and 307, Montpellier 157-3, at full-page and enlarged scale. SCAN.json records exact bytes and scope. The first error concerns an English reconstruction, not Grothendieck: n≥2 counts pairs in the 2n-arrow alternating fence. For n=1 the common target would force a right adjoint to select both endpoints. For n≥2 the two disjoint cosieves have right adjoints and give the mapping cylinder factorization. The supplied transcription's uncertain letter for the last endpoint is recorded in READING_FLAGS.tsv and has not been edited. On scan 307 the left/right issue occurs in the manuscript itself, not only in its translation. The presheaf with empty value at the terminal object and singleton value at the other object rules out left adjointness. The descending adjunction of the source row is correct and is proved directly from units and counits.
""")


from collections import Counter
files=['LIBRARY_UNITS.jsonl','LIBRARY.tsv','STACKS_INTEGRATION.jsonl','AG_OPEN_RECORDS.md','ENTRIES_TOME.tsv']
lib=[json.loads(l) for l in (I/files[0]).read_text().splitlines()]
si=[json.loads(l) for l in (I/files[2]).read_text().splitlines()]
op=re.findall(r'^## (.+)$',(I/files[3]).read_text(),re.M)
assert set(op)=={x['id'] for x in si if x.get('gap',{}).get('kind')=='open'}
ix=rows(I/files[4]);ht=rows(I/files[1])
assert {x['id'] for x in lib}=={x['eid'] for x in ht}
report=dict(as_of=NOW,who=WHO,reason='Telegram 001, Tome VI.B. Historical inputs only: no backfilling from decisions made by this run.',sha256={n:sha(I/n) for n in files},index=len(ix),library_units=len(lib),actions=Counter((x.get('clean') or {}).get('action','no action recorded') for x in lib),units_with_precleanup_statement=sum('statement_before_cleanup' in x for x in lib),changed_statement=sum('statement_before_cleanup' in x and x['statement_before_cleanup']!=x['statement'] for x in lib),nonblank_fault=sum(bool((x.get('clean') or {}).get('fault')) for x in lib),nonblank_same_as=sum(bool(x['same_as']) for x in lib),survivor_rows=sum(bool(x['survivor']) for x in ht),integration=len(si),different_integration_ids=len({x['id'] for x in si}),integration_actions=Counter(x['action'] for x in si),integration_origin=Counter(x['origin'] for x in si),integrated_gaps=Counter(x['gap']['kind'] for x in si if 'gap' in x),removed_hypotheses=sum(bool(x.get('hypotheses_removed')) for x in si),integration_open_ids=op)
print({k:v for k,v in report.items() if k not in ('sha256','integration_open_ids')})
js(V/'INDEX_COUNTS.json',report)


append(B/'TOME_PLAN.md',"""## Chapter 6 — Finite categories as models of spaces

The minimum problems require us to distinguish objects, morphisms including identities, and one-object categories. After the small models we take the two general obstructions separately: the groupoid image controls bounded homology, and restriction to local groups controls unbounded cup products. The last paragraph fixes the remaining question. Keep the dimension obstruction, the local group argument and the small census separate from the further work on projective spaces and general realization.""")
append(B/'NOTATION.md',r"""## Finite models and two manuscript conventions

For Chapter 6 a finite category is finite on arrows, identities included. The order of a monoid is its number of elements. The numbers of vertices and edges of a poset nerve count distinct elements and strictly comparable pairs, so the arrow count is their sum. In the support calculation use $p$ for the prime and $v,e$ for vertices and unoriented edges. In the representation argument $F^j$ means vanishing on the $(j-1)$-skeleton. In the restriction argument $G_e$ is the unit group of the idempotent corner at $e$ and $J$ the simultaneous restriction kernel. See records/finite20/DECISIONS.tsv for the individual source labels. On 157-3 ms.228, $n$ counts pairs of arrows. On ms.257 the presheaf has domain $I^{op}$; evaluating it at a terminal object of $I$ is right adjoint to constants.""")
append(B/'DECISIVE_STEPS.md',r"""## Finite categories and their local groups

* 6.4–6 and 6.16–19. A cyclic primary element must remain visible after pullback along a larger cyclic group. Use the regular representation minus its rank and the filtration by finite skeleta. A nontrivial primary character is visible on sufficiently large lens skeleta. Inflation of a degree-one mod-two class along $C_4\to C_2$ has square zero; the direct attempt with an arbitrary polynomial cohomology generator therefore fails. Keep the correction on stabilization in 6.13. The one-object case really uses that a monoid is a single endomorphism monoid. The nine-arrow projective category prevents extending its conclusion to arbitrary finite categories.
* 6.8–12. The $p$-Bockstein survives on the support; a minimal support permits only a one-dimensional space of cycles there. Repeated use of each edge gives $e\ge3v-3$. The poset size bound applies to the full induced subcomplex, which still detects the Bockstein. The eight orbit and Smith computations in code/support49.py and records/independent_finite49_review/support_doublecheck.py agree on 4,703 pairs. The cubical quotient yields a factor two. Deletion controls yield only units.
* 6.21–23. Count tables with fixed identity before the orbit quotient. See seven.log, seven_verify.log, compare_tables.log and six.log. Of 18,507,440 tables, 1,590,150 have nontrivial group; there are 1,846 such classes up to isomorphism and opposite. The order-six tests on six candidates give a nonzero square only on 190, with nonzero restriction to its involution. Class 152 has the same first three boundary ranks, but its square is zero.
* 6.24–26. Check induction on the trivial module, not arbitrary tensor products. The finite group case has zero kernel. With trivial local groups the test reduces to the full positive-degree ideal and cannot apply without finiteness (the infinite projective space). In characteristic two the monomials of a Moore determinant are all distinct; repeating a variable makes the determinant vanish. The alternative comparison uses Serre and Evens. The all-fields expansion in the current register is a targeted check. A worker previously exposed to the induction argument is not a blind second reader of it.
* The adjunction argument tests both orientations on $0\to1$. The alternating fence tests $n=1$ against $n=2$; in the first case the common sink has two incomparable predecessors. See records/overlaps20/COMPARISON.md.""")
append(B/'REFEREE.md',"""## Chapter 6, the fence and the adjunction

See records/finite20/COMPARISON.md, records/overlaps20/COMPARISON.md and their per-entry lists. We separated two different left/right issues, the 2n-arrow count, and the lower bound for posets from the lower bound for categories. The groupoid-image argument only concludes triviality of endomorphism images. The all-fields result still calls for an additional same-model derivation with no exposure to the apex argument. The unbounded characterization is unresolved. Correcting a preprint conjecture does not invalidate its theorem on simply connected finite complexes.""")

append(B/'OPEN_DECISIONS.md',"""## Finite models and strict diagrams, 10 December 2026

E:CATHOT:G.17 remains open in the generality stated in the last paragraph of Chapter 6. The 49-arrow threshold and the obstruction to K(Z,2) were already in the later supplied material. The two obstructions in 6.25 and 6.26 are not the missing classification. Historical counts have been recalculated under telegram 001 in records/finite20/INDEX_COUNTS.json. Clean action, survivor flag, integration action and present mathematical status are four different fields.

The reader collar_methods reports two blocked attempts to consult sources, detailed in records/independent_ind_strict/VERIFICATION.md. The strict proofs and independent direct corollary are held separately for evaluation; the latter has no original-proof comparison. See also records/independent_cat_colimit/POST_FREEZE_SCOPE.md. Work continues on B.""")
append(B/'records/HOW_THE_RUN_WORKED.md',"""## Registers through the first finite-model chapter

Tome VI B, GPT-6 Astra (OpenAI), ChatGPT Pro mode, 10 December 2026. Earlier mathematical assignments are preserved as received. Our check of 55 overlapping rows distinguished matches, logic, missing arguments and a false lower bound. For the 50 finite-model rows, proofs from individual statements, checks based on prior exposure, programs and replays have different event types. The register for G.17 is explicitly open. INDEX_COUNTS.json verifies the historical counts against the five B inputs, without using cross-book numbers. Production audit: records/finite20/PRODUCTION.json.""")

pr=json.loads((H/'root_production_review/v20/sheet_index.json').read_text())
pr.update(reviewed_by=WHO,visual_recorded_at=NOW,first_failure='Illegal parameter in the URL fragment at the first printed results-library link of Chapter 6. Escaped the fragment separator in all 26 insertions; first_pass_unescaped_url.log. See fix_finite20_urls.py.',sample_fr='Examen des deux jeux de planches : pages liminaires, parties anciennes modifiées, chapitre 6, tableaux, bibliographie et p. 31 du lecteur agrandie. Le renvoi long du passage 157-3 tient sur sa ligne. Le premier essai avait échoué sur le signe dièse dans les adresses ; les 26 destinations du chapitre sont vérifiées dans les deux éditions.',result='No clipped tables, text outside the type block, collisions or misplaced chapter heading visible on the eight sheets and magnified page 52 (reader PDF). Page lists are physical page numbers. See code/render_finite20.py.')
js(V/'PRODUCTION.json',pr)
print(NOW,len(readings))

