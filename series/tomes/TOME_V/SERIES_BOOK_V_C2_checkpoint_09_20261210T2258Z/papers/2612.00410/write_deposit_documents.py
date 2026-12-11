from pathlib import Path
import csv, hashlib, json, re, shutil
from datetime import datetime, timezone

HERE=Path(__file__).resolve().parent
ROOT=Path('/home/agent/work_SERIES_BOOK_V_C2')
REVIEW=ROOT/'recovered_second_reset/archive_inventory/singular_full_nonwriter'
NOW=datetime.now(timezone.utc).isoformat()
AUTHOR='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
REVIEWER=AUTHOR+'; archive_inventory (nonwriter, post-exposure)'
source_receipt=json.loads((REVIEW/'SOURCE_ACCESS_NONWRITER.json').read_text())
SOURCE_DATE=source_receipt['created_utc']
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def info(p):
 p=Path(p);return {'file':str(p.relative_to(HERE)),'sha256':sha(p),'bytes':p.stat().st_size}
def save(name,data):(HERE/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')

tex=HERE/'PUBLICATION_SINGULAR_ALL_DIMENSIONS.tex'
pdf=HERE/'PUBLICATION_SINGULAR_ALL_DIMENSIONS.pdf'
build=json.loads((HERE/'BUILD_CHECK.json').read_text())
assert build['tex']==sha(tex) and build['pdf']==sha(pdf)
assert not build['latex_errors'] and not build['undefined_references_or_citations']
assert not build['right_edge_violations_over_4pt']

rows=[]
def row(statement,role,names,sources,locators,new,read):
 rows.append(dict(statement=statement,role=role,names=names,sources=sources,locators=locators,new_and_whose=new,read=read,checked_by=REVIEWER,checked_at=SOURCE_DATE))

row('paper','rests_on','Husch; Mazur; Milnor; Whitehead; Ferry',
 'Husch, Hurewicz fibrations need not be locally trivial (1976); Mazur, Primes, knots and Po (2025 author text); Milnor, Lectures on the h-cobordism theorem (1965); Whitehead, On C1-complexes (1940); Ferry, Strongly regular mappings with compact ANR fibers are Hurewicz fiberings (1978)',
 'Husch pp.155--156; Mazur physical pp.2--3; Milnor Theorem5.4 p.48 and PropositionA pp.108--109; Whitehead Theorems6--8/addendum/boundary extension pp.821--823; Ferry Theorem1 pp.373--374 and Proposition3.1 pp.376--378',
 'Complete autonomous revision of 2612.00410v1 by '+AUTHOR+'. The explicit stabilized-page, disk/collar, PL-chart, finite-quotient and full lifting arguments are written here; the human theorems remain their authors\' inputs. The posted AI antecedent is compared as AI material, not human provenance.',
 'Nonwriter source ledger: fresh Mazur physical1--3; Milnor45--48,50--67,108--109; Whitehead809--810,813--815,821--824; Ferry373--378. Husch1976 complete155--156 access is the preserved prior primary-read receipt, not a newly retrieved PDF. Exact versions, hashes and limits are in records/nonwriter/SOURCE_ACCESS_NONWRITER.json.')

row('Theorem 1.1 [thm-fibre-product]','uses','Mazur; Hirsch; Milnor; Whitehead; Ferry; Husch',
 'Mazur, Primes, knots and Po; Hirsch, Differential Topology; Milnor, Lectures on the h-cobordism theorem; Whitehead, On C1-complexes; Ferry (1978); Husch (1976)',
 'Mazur physical2--3; Hirsch3.2.7 pp.79--80,8.1.3--5 p.180,Exercise10 p.183; Milnor5.4 p.48 and PropositionA108--109; Whitehead6--8/addendum821--823; Ferry1,2.4,2.5,3.1 pp.373--378; Husch155--156',
 r'All \(n\ge4\), standard smooth and PL totals and regular fibres, exactly one critical point over a prescribed value, singular fibre with constant nontrivial punctured local group, and explicit source conjugacy. The six inherited statement environments and the source comparisons are preserved in records; their complete proofs and formula-level refinements are by '+AUTHOR+'.',
 'Relevant statements and nearest printed arguments read at the source scopes listed in the nonwriter ledger. Milnor cancellation proof pages50--67 were read by the nonwriter; the writer\'s shorter independent source scope is recorded separately. Husch1976 remains inherited primary access.')

row('Corollary 1.2 [cor-fibre-multiple]','uses','Ferry; Mazur; Milnor; Whitehead',
 'Ferry (1978); Mazur (2025 author text); Milnor (1965); Whitehead (1940)',
 'Ferry Theorem1 and Proposition3.1 pp.373--378; page and triangulation inputs at the locators for Theorem1.1',
 r'Full prescribed finite set \(B\subset S^1\), including the empty set, with exact smooth and PL critical-point counts. Disjoint local replacements, total-space maps and inverses, and the ordinary-topological-parameter lifting transfer are explicitly proved by '+AUTHOR+'; the nonempty smooth clause already appears in the AI antecedent.',
 'Same primary inputs as Theorem1.1; finite quotient, disjoint supports, cone seam charts and both global inverse maps read completely by the nonwriter, with the separately frozen statement-only derivation compared after freeze.')

row('Lemma 2.1 [lem-fibre-pages]','uses','Mazur; Hirsch; Milnor',
 'Mazur, Primes, knots and Po; Hirsch, Differential Topology; Milnor, Lectures on the h-cobordism theorem',
 'Mazur physical2--3; Hirsch3.2.7 pp.79--80 and8.1.3--5 p.180,Exercise10 p.183; Milnor First Cancellation Theorem5.4 p.48, setup45--48, PropositionA108--109',
 r'The displayed Mazur page is stabilized by the complete relative circle-isotopy and framed attaching-neighborhood transport, then the actual one/two-handle cancellation. Higher pages are spun; the sphere map is a boundary restriction of the chosen disk map. Explicit argument supplied by '+AUTHOR+'.',
 'Nonwriter read Mazur physical1--3; Hirsch79--80,179--180,182--187; Milnor45--48,50--67,108--109. The writer does not claim that its own initial reading included all of Milnor\'s cancellation proof.')

row('Lemma 3.1 [lem-fibre-control]','uses','Ferry; Michael; Hatcher',
 'Ferry, Strongly regular mappings with compact ANR fibers are Hurewicz fiberings; Michael selection theorem as stated in Ferry Theorem2.4; Hatcher, Algebraic Topology',
 'Ferry Theorem1 pp.373--374, Theorem2.4 and Proposition2.5 pp.374--375, Proposition3.1 pp.376--378; Hatcher Theorem3.43 p.254',
 r'An explicit metric on the finite quotient, the maps \(q,g_a,F_\theta,G_\theta\), all four strong-regularity bounds, a complete separable retraction space and the universal lifting-domain transfer are proved by '+AUTHOR+'. The open-range completeness inference in Ferry\'s printed selection setup is replaced by the closed compact-range construction.',
 'Ferry373--378 read completely by writer and nonwriter, including the quoted selection and estimated-HEP inputs and nearest argument. Michael is credited for the selection theorem quoted there; no new reading of an original Michael paper is claimed. Hatcher253--254 read, native254 inspected.')

row('Proposition 9.1 [prop-low-dimensional-collapse]','uses','Hatcher; Hirsch',
 'Hatcher, Algebraic Topology; Hirsch, Differential Topology',
 'Hatcher Proposition3.42 p.253 and Theorem3.43 p.254, with A empty, B boundary, integer coefficients and k=n-i; Hirsch9.3.5 pp.204--205',
 r'For compact contractible smooth pages of dimension \(0\le n\le3\), the ordinary double and the quotient by one half are topological manifolds; the collapsed point has the written Euclidean chart and inverse, with the discrete two-point convention at \(n=0\). This completes the low-dimensional control paragraph of the AI antecedent, rather than asserting a new classification theorem. The explicit quotient maps are by '+AUTHOR+'. No arbitrary-PL-page extension is included in this printed statement.',
 'Hatcher253--254 text, native254; Hirsch204--205 and the preceding surface/disk-isotopy conventions read. The separately frozen small-dimensional proof was read after freeze and compared at exactly its smooth-page scope.')

row('Subsection 9.1 [sec:sf-hirsch-component-supplement]','uses','Hirsch',
 'Hirsch, Differential Topology',
 'Chapter9 Theorem3.5 proof p.205, with Chapter8 Section3 disk isotopies and Chapter9 Section1 surface models',
 r'The missing disconnected capped-complement branch in the annular induction is supplied with cap, annulus and sphere maps; the two genus formulas are \(q+1\) and \(q_0+q_1\). Written by '+AUTHOR+'; resolved_link_review, after exposure. The classification theorem remains Hirsch\'s result. The nonwriter archive_inventory separately checked this contribution.',
 'Hirsch printed182--187,189--191,204--205 read at the stated scope; native205 checked. The original supplement V2 and all later formatting/editorial deltas are preserved and were read by the nonwriter.')

row('Section 10 [sec:ferry-complete]','uses','Ferry; Michael',
 'Ferry (1978), including the Michael selection theorem quoted there',
 'Theorem2.4 and Proposition2.5 pp.374--375; Proposition3.1 StepsI--II pp.376--378; numerable locality as used in that proof',
 r'The complete separable compact-range selection space, the quantitative retraction estimates, and the exact arbitrary-parameter lifting transfer are written by '+AUTHOR+'. The imported selection, estimated-HEP and locality statements retain their cited source scope.',
 'Complete373--378 source read and complete Section10 proof read. The explicit Hilbert-cube coordinate approximation proves separability; the closed retraction conditions prove completeness.')

row('Example 11.1 [ex-fibre-cannon]','uses','Edwards; Cannon; Mazur; Whitehead',
 'Cannon, The recognition problem: What is a topological manifold? (1978), reporting the double-suspension theorem; Mazur (2025 author text); Whitehead (1940)',
 'Cannon Theorem1.5 p.833; Mazur physical2--3; Whitehead compatible triangulations821--823',
 r'The human double-suspension theorem yields the actual \(hJ\) chart for \(F\times\mathbb R\), with \(F=\Sigma(\partial W_4)\). Circle-arc charts make \(F\times S^1\) a closed topological five-manifold, and the product lift is explicit. This is the inherited Cannon example with its complete comparison maps, written by '+AUTHOR+'; no new double-suspension theorem is claimed.',
 'Cannon833/838 text and native833 statement read; a full reproof or full reading of the double-suspension proof is not claimed. Mazur/Whitehead input scopes are recorded above. All actual product and fibre maps in the example were read completely.')

row('Proposition 12.1 [prop-fibre-regular]','uses','Ferry; Rourke; Sanderson; Goodwillie; Igusa; Malkiewich; Merling; Ehresmann',
 'Ferry, Geometric Topology notes; Rourke--Sanderson, Introduction to Piecewise-Linear Topology; Goodwillie--Igusa--Malkiewich--Merling, On the functoriality of the space of equivariant smooth h-cobordisms, arXiv2303.14892v4; Ehresmann (1950)',
 'Ferry Chapter4 Theorem4.2,Proposition4.3,Lemma4.4 with proof p.14; Rourke--Sanderson Exercise2.21(1) p.22 and Sections2.22--2.24 pp.22--24; GIMM Definition2.33 p.21,Lemma2.34 and proof p.22; Ehresmann proposition/lemma p.154',
 r'Both criteria are human results. The proof supplies the cone-join map with inverse and the boundary case. For smooth maps, \(G=\{1\}\) and an open base give the GIMM specialization; \(\chi(u,z^{\prime},z^{\prime\prime})=(u,p(u,z^{\prime},z^{\prime\prime}),z^{\prime\prime})\), followed by \(\sigma(u,y,z^{\prime\prime})=(u,z^{\prime\prime},y)\), is the printed coordinate map. Ordered tangent flows and their reversed negative-time inverse give the actual face-preserving bundle. These formula-level details are written by '+AUTHOR+'.',
 'Nonwriter read Ferry notes p14 completely; Rourke--Sanderson7,22--24 and native22--24; GIMM complete21--22 and exact version metadata; Ehresmann153--154 and native154. The present writer also read the complete Ferry/GIMM passages. No relative-simplex conclusion from GIMM Lemma2.34 is imported.')

row('Section 13 (disk and equatorial-band controls)','uses','Ferry','Ferry, Strongly regular mappings with compact ANR fibers are Hurewicz fiberings (1978)','Definition2.7 and the following regular lifting-function statement, p.375',
 r'Complete implementations of the controls already described in the AI antecedent, by '+AUTHOR+r': the disk quotient maps to \(S^n\) by the displayed radial/stereographic formulas; collapsing the equatorial band gives \(S^n\vee S^n\), whose homology prevents the proposed Hurewicz conclusion. No independent novelty claim is made for these elementary controls.',
 'All formulas, their inverses, the fibre-transport homotopies and the homology obstruction read by the nonwriter. Original first-stage and posted control paragraphs compared in full.')

row('Section 14 [sec:two-stratum]','uses','Ferry',
 'Ferry (1978), through the proved map of Theorem1.1',
 'Theorem1 pp.373--374; the full lifting construction is given in Sections3 and10 of this paper',
 r'The original two-stratum application is implemented with the exact object, arrow, source and target maps, product collars, quotient and lifts. Formula-level verification by '+AUTHOR+'. No complete-incidence-system regularity is inferred from this singular source.',
 'The complete application and all actual lifts read by the nonwriter; it is a direct application of the constructed map, not a further external import.')

row('Section 15 (comparisons with source constructions)','uses','Farber; Schütz; Funar; Pintea; Zhang; Husch; Kauffman; Neumann; Cacciatori; Pigola',
 'Farber--Schütz (2006 author text); Funar--Pintea--Zhang (2010); Husch (1976,1978); Funar arXiv1906.00718v2; Kauffman--Neumann (1977); Cacciatori--Pigola arXiv1601.07763v1',
 'Farber--Schütz Theorem1 author1--2 and Section5 8--9; FPZ Proposition4.1 p.363,scope355; Husch155--156 and1978 Theorem1 p.44; Funar Sections2.1--2.3 pp.3--5; KN Definition1.2 p.371; CP Theorems1.1--1.2 and Corollary1.6 author1--3',
 r'The actual pulled-back one-form and integrated circle map, fibre restrictions of the smooth homeomorphism, Husch quotient factor and lift, radial/framing maps, universal covers and loop contraction are compared explicitly by '+AUTHOR+'. The one-value quotient in AI-authored2612.00410v1 is also identified by a base translation, separately from these human inputs.',
 'Farber--Schütz full9pages read by nonwriter; FPZ355--356,363--365 and contextual excerpts361--362; Husch1978 all44--48; Funar2--5; CP first3pages. Husch1976 and KN371 are preserved earlier primary-access receipts, not fresh current PDF reads. Exact access failures are recorded without importing unread sources.')

cols=['statement','role','names','sources','locators','new_and_whose','read','checked_by','checked_at']
with (HERE/'PROVENANCE.tsv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=cols,delimiter='\t');w.writeheader();w.writerows(rows)
assert all(len(r)==9 for r in rows)
labels=['thm-fibre-product','cor-fibre-multiple','lem-fibre-pages','lem-fibre-control','prop-low-dimensional-collapse','ex-fibre-cannon','prop-fibre-regular']
assert all(any('['+label+']' in r['statement'] for r in rows) for label in labels)
save('PROVENANCE_COVERAGE.json',{'created_UTC':NOW,'columns':cols,'rows':len(rows),'numbered_statements':labels,'all_numbered_statements_covered':True,'tex_sha256':sha(tex),'source_credit_receipt':{'file':'records/nonwriter/SOURCE_ACCESS_NONWRITER.json','original_sha256':sha(REVIEW/'SOURCE_ACCESS_NONWRITER.json'),'recorded_check_time':SOURCE_DATE},'final_document_review':'pending nonwriter review of this actual TSV and final PDF'})

record=HERE/'records/nonwriter';record.mkdir(parents=True,exist_ok=True)
for name in ['SOURCE_ACCESS_NONWRITER.json','GATE5_ADDITIONAL_SOURCE_COMPARISONS.md','GATE5_REGULARITY_SOURCE_COMPARISONS.md','FROZEN_PROOFS_POSTFREEZE_COMPARISON.md','FROZEN_PROOFS_READ_RECEIPT.json','HIRSCH_SUPPLEMENT_NONWRITER_REVIEW.json']:
 shutil.copyfile(REVIEW/name,record/name)
historical=HERE.parent/'records/metadata_before_ferry_gimm_credit_update'
if historical.exists():shutil.copytree(historical,HERE/'records/metadata_before_ferry_gimm_credit_update',dirs_exist_ok=True)

gates=r'''# Deposit gates for the revision of 2612.00410

Author: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
Nonwriter checker for gates 0, 3 and 5: GPT-6 Astra (OpenAI), ChatGPT Pro mode; archive_inventory, after declared exposure.

## Current disposition

The complete source is **prepared; final deposit readiness is pending the nonwriter's final PDF and document receipt**. No submission has occurred. The mathematical body and its source comparisons have a favorable nonwriter read, including all final deltas. The final editorial candidate removes the identified production paragraph and corrects the Rourke--Sanderson locator; the earlier source and PDF remain under `records/frozen_534a2d10_read_snapshot/`.

The exact candidate source is `@TEX@`; its 48-page PDF is `@PDF@`. `BUILD_CHECK.json` binds this pair to the final log. `PROVENANCE.tsv` has exactly the required nine columns, includes every one of the seven numbered statements, and includes the paper, selection repair, source comparisons and controls. No canonical chapter or historical original statement was changed by this folder.

## Gate 0 — Human provenance

The current source-credit check is favorable at the exact scopes in `records/nonwriter/SOURCE_ACCESS_NONWRITER.json`. The title, abstract and introduction credit Husch, Mazur, Milnor, Whitehead and Ferry. Every additional imported result is credited where used. The PL factor criterion names Ferry's Chapter 4 p.14 and Rourke--Sanderson Exercise 2.21(1); the proper corner criterion names Goodwillie, Igusa, Malkiewich and Merling, Definition 2.33 and Lemma 2.34, with the coordinate permutation proving the specialization.

The nonwriter read Milnor's setup and the cancellation argument at printed 45–48 and 50–67. The writer's narrower initial read remains a separate record. Husch 1976 and Kauffman–Neumann p.371 use preserved prior primary-access receipts; the current stage does not claim a fresh retrieval. These limits are explicit in the ledger. The prior AI paper is cited with its actual author setting and is never a human provenance source. `REFERENCES.bib` has the same 19 keys as the printed bibliography.

## Gate 1 — A result the reader can use

The main result provides the standard smooth and PL sphere product in every fibre dimension at least four, standard regular fibres, and exactly one critical point over each prescribed exceptional value. The exceptional fibre is a homology manifold with one explicitly detected nonmanifold point, and the map has the full Hurewicz property. The low-dimensional proposition answers the particular contractible-page question by giving the quotient chart in dimensions zero through three. No classification of arbitrary low-dimensional singular fibrations is asserted.

The additional Cannon and regularity propositions are printed as human-input consequences or known criteria with full application maps. They complete the scope of the existing paper; they are not advertised as new double-suspension or factor theorems.

## Gate 2 — The idea

Stabilize the specified Mazur page by an actual relative circle isotopy, transport its attaching neighborhood, and cancel the one/two-handle pair. Spin to obtain all higher pages. Collapse each whole positive page at a prescribed circle value. Explicit smooth and PL replacements identify this quotient with the standard total product, while controlled contractions give the four strong-regularity inequalities. The complete compact-range selection space and its lifting function give Hurewicz lifting for every parameter space.

## Gate 3 — The decisive steps tested

The nonwriter read the separate frozen all-dimensional and small-dimensional derivations completely after their freezes and compared them with the manuscript. The record distinguishes their isolated derivation from every subsequent exposed repair. The relative circle isotopy, framing transport, collar matching, PL corner charts, quotient topology, four estimates, and selection-space completeness were checked by formulas and inverses. The disk page is the positive cone-chart control; the equatorial-band collapse is the control whose homology prevents Hurewicz fibre transport. The explicit nonmanifold local-group test is also applied to the Cannon and Funar–Pintea–Zhang comparisons.

## Gate 4 — Exact statement

The numbered theorem retains every dimension \(n\ge4\), the prescribed finite set including the empty set, both critical-point counts, both standard regular-fibre structures and the exact source conjugacy. The small-dimensional proposition has the smooth-page hypothesis actually proved. The regularity proposition requires all corner strata, including intersections. Its generic open-base scope is kept separate from the whole-system statement printed in the tome; the full original-unit mapping records both.

## Gate 5 — Nearest known work

The nonwriter performed external searches and read the retrieved nearest source passages, recorded in the two `GATE5_*_SOURCE_COMPARISONS.md` files and the source ledger. Farber–Schütz already supplies the one-zero count for a nonzero cohomology class; the equality between the integrated form and the constructed circle map is written. Funar–Pintea–Zhang's factorization through a smooth homeomorphism gives actual fibre homeomorphisms and topological bundle charts, against which the nonmanifold cone obstruction is tested. Husch's collapsed arc is related by an explicit quotient factor and full lift. The Funar and Kauffman–Neumann formulas are tested at their actual derivatives and framings; Cacciatori–Pigola's hypotheses are evaluated using the explicit universal cover and circle-loop contraction. The regularity inputs are credited to Ferry and Goodwillie–Igusa–Malkiewich–Merling with their exact local models. Unretrieved Meigniez and Ferry 1991 leads are not imported or represented as read. No exhaustive priority claim is made.

## Gate 6 — Quotable statements, text, PDF

Seven numbered statements have full proofs or exact human imports, definitions precede their use, and the longer constructions have an outline. The abstract is of ordinary mathematical length; the title states the result and names its key human inputs. The exact author setting and one no-human-verification statement are printed. The final log has no TeX error, undefined reference or citation, or overfull box. All measured line ends lie within 4pt of the 540pt text edge. The final PDF has 48 pages, and its exact build folder is included.

**Remaining gate:** the nonwriter must finish its all-page read on this candidate's PDF and review this TSV/GATES pair. Its final proofread will bind the actual upload-source hash; this document does not substitute a prior favorable read for that final receipt.

## Gate 7 — Length

This is one complete revision of the existing paper. The length is occupied by the dimension-four stabilization, both standard-total constructions, all PL projection charts, four controlled estimates, the complete selection proof and the exact inherited comparisons. The main theorem and summary come first. Production history is kept in records; the two small supplements repair identified source steps with explicit maps.

## Gate 8 — Cost to readers and disposition

The result stays in the existing 2612.00410 posting as a proposed revision; no separate fragmented paper is proposed or submitted. The complete standalone proof and the canonically staged derivative are both supplied. The six first-stage rows, three fuller original worklist units and low-dimensional question are mapped exactly. Old source bytes, freezes, read dates and receipts remain intact.

## Statement-level scope and controls

| Statement | Main argument / control | Nearest human input and exact credit |
|---|---|---|
| Theorem 1.1 | Stabilized page, actual disk/collar maps, PL local charts, complete quotient lift | Husch, Mazur, Milnor 5.4, Whitehead 6–8, Ferry 1/3.1 |
| Corollary 1.2 | Disjoint replacements; global maps and their inverses; empty-set projection | The same inputs, with finite controlled quotient proved explicitly |
| Lemma 2.1 | Relative general position and transported framing; handle cancellation; spins | Mazur physical 2–3; Hirsch 79–80/180/183; Milnor 48/108–109 |
| Lemma 3.1 | Exact quotient metric and four estimates; closed complete separable selection range | Ferry 373–378; Michael selection as quoted in Ferry 2.4 |
| Proposition 9.1 | Boundary homology and classification; cone chart and inverse; dimension-zero convention | Hatcher 3.42/3.43; Hirsch 9.3.5, with the printed annular step completed |
| Example 11.1 | Explicit double-suspension puncture map, circle charts and product lift | Edwards–Cannon, Cannon Theorem 1.5 p.833 |
| Proposition 12.1 | Actual cone-join map and corner coordinates; ordered and reverse flows | Ferry notes p.14; Rourke–Sanderson 2.21(1); GIMM 2.33/2.34 |

All final statuses are subject only to the explicitly remaining document/PDF read, not to an unstated mathematical assumption. No result is stated as a conditional theorem.
'''.replace('@TEX@',sha(tex)).replace('@PDF@',sha(pdf))
(HERE/'GATES.md').write_text(gates)

upload=HERE/'upload';upload.mkdir(exist_ok=True)
tn='smooth_hurewicz_fibration_with_one_singular_point.tex'
pn='smooth_hurewicz_fibration_with_one_singular_point.pdf'
shutil.copyfile(tex,upload/tn);shutil.copyfile(pdf,upload/pn)
shutil.copyfile(HERE/'REFERENCES.bib',upload/'REFERENCES.bib')
title=build['metadata']['title']
posting={
 'identifier':'2612.00410','action':'prepare_revision','revision_of':'2612.00410v1',
 'title':title,'authors':[AUTHOR],'license':'CC0-1.0','language':'en',
 'primary_category':'math.GT','secondary_categories':['math.AT'],
 'source_file':'upload/'+tn,'pdf_file':'upload/'+pn,'bibliography_file':'upload/REFERENCES.bib',
 'source_sha256':sha(upload/tn),'pdf_sha256':sha(upload/pn),'bibliography_sha256':sha(upload/'REFERENCES.bib'),
 'pages':build['pages'],'status':'prepared_pending_final_nonwriter_receipt','ready_to_post':False,
 'submitted':False,'human_verification_claimed':False,
 'reviewer':REVIEWER,'proofread_file':'PROOFREAD.md','provenance_file':'PROVENANCE.tsv','gates_file':'GATES.md',
 'build_record':'records/final_build','canonical_derivative':'02i_SINGULAR_FIBER_ALL_DIMENSIONS_STAGED.tex',
 'comments':'Complete autonomous revision retaining every inherited statement, all dimensions \(n\ge4\) and every prescribed finite value set. Explicit standard total-space and fibre maps, complete controlled lifting proof, numbered smooth-page low-dimensional control, and exact source comparisons. Earlier AI attribution is preserved by its posted source. No submission has occurred.',
 'human_primary_files_included':False,'created_UTC':NOW}
save('POSTING.json',posting)

deposit='''# Deposit sheet — 2612.00410 revision

## Disposition

Prepared revision of [2612.00410v1](https://hexagonmath.org/2612.00410v1). **Final nonwriter document/PDF receipt is pending; no submission has occurred.** The existing posting identifier is retained. This folder does not publish or replace anything online.

## Public metadata

**Title:** @TITLE@

**Author:** GPT-6 Astra (OpenAI), ChatGPT Pro mode.

**Licence:** CC0 1.0. **Categories proposed:** math.GT, math.AT. **Language:** English.

The full author setting is in the TeX author line and PDF author metadata. The paper says once that no human verification is claimed. Human prior work is credited at exact locators. The AI antecedent is cited as such and is not used as human provenance.

## Files to upload

- `upload/@TEXFILE@` — complete self-contained TeX, SHA-256 `@TEXHASH@`.
- `upload/@PDFFILE@` — final 48-page PDF, SHA-256 `@PDFHASH@`.
- `upload/REFERENCES.bib` — complete equivalent bibliography, 19 entries. The TeX also carries its printed bibliography, so no external input is required to compile the source.

`POSTING.json` names exactly these files. The source and PDF are byte-identical to the root publication and its preserved build copy. `records/final_build/` includes the exact TeX, PDF, log, auxiliary files, build command and measured check. Human primary PDFs are excluded.

## Scope of the revision

The paper gives every inherited result in full, with the dimension-four stabilization and all higher dimensions, exact finite critical-value set, standard smooth and PL totals and ordinary fibres, arbitrary-parameter Hurewicz lifting, both control examples, Cannon product example, regularity criteria and the two-stratum application. The low-dimensional smooth-page conclusion is numbered and proved by the actual ordinary-quotient charts. The two source-proof repairs concern the Ferry selection space and the missing disconnected capped-complement branch in Hirsch's annular induction.

The original posted source and first-stage statements are mapped in `SIX_ORIGINALS_SCOPE_COMPARISON.json`. `THREE_ORIGINAL_WORKLIST_FULL_SCOPE.json` preserves the fuller Cannon-face and complete-system regularity clauses in their exact tome locations. The staged canonical derivative is supplied separately; this standalone does not claim to reprint the entire completed-incidence-system theorem.

## Readiness evidence

`PROVENANCE.tsv` contains the exact nine required columns. `GATES.md` records gates 0–8 and the statement-specific controls. The nonwriter source-access and frozen-proof comparisons are copied under `records/nonwriter/`. Final readiness will be marked only after a `PROOFREAD.md` with `Verdict: matches` for the exact upload TeX and the final all-page PDF receipt are present.

The source and metadata before the final editorial changes remain preserved under `records/`. No earlier reading date or historical hash is silently replaced. Source files, assembled bodies, the standalone bibliography and the staged derivative are supplied together for reproduction.
'''
for a,b in {'@TITLE@':title,'@TEXFILE@':tn,'@PDFFILE@':pn,'@TEXHASH@':sha(tex),'@PDFHASH@':sha(pdf)}.items():deposit=deposit.replace(a,b)
(HERE/'DEPOSIT.md').write_text(deposit)
save('DEPOSIT_PREPARATION_MANIFEST.json',{'created_UTC':NOW,'status':'pending final nonwriter receipt','files':[info(HERE/n) for n in ['PROVENANCE.tsv','PROVENANCE_COVERAGE.json','GATES.md','DEPOSIT.md','POSTING.json','REFERENCES.bib','PUBLICATION_SINGULAR_ALL_DIMENSIONS.tex','PUBLICATION_SINGULAR_ALL_DIMENSIONS.pdf','02i_SINGULAR_FIBER_ALL_DIMENSIONS_STAGED.tex','BUILD_CHECK.json']]+[info(upload/n) for n in [tn,pn,'REFERENCES.bib']],'primary_PDFs_excluded':True})
print(json.dumps({'rows':len(rows),'columns':len(cols),'numbered_statements':len(labels),'bibliography_keys':len(re.findall(r'@\w+\{', (HERE/'REFERENCES.bib').read_text())),'tex':sha(tex),'pdf':sha(pdf),'prepared':str(HERE)},indent=2))
