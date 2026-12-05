#!/usr/bin/env python3
"""Classify the frozen 96-row gate list and prepare unapplied decisions.

No acceptance verdict in this file is loaded by build_inventory.py. The only
main-inventory additions are three pending current PE statements and literal
placement metadata for the four already recorded current consequences.
"""
import csv, json, pathlib, hashlib, re, collections
BASE=pathlib.Path(__file__).resolve().parents[1];REC=BASE/'records'
csv.field_size_limit(10**9)
def readtsv(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def writetsv(name,rows,fields):
    with (REC/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(rows)
def writejsonl(name,rows):
    (REC/name).write_text(''.join(json.dumps(r,ensure_ascii=False,sort_keys=True)+'\n' for r in rows))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
inv={r['source_id']:r for r in readtsv(BASE/'INVENTORY.tsv')}
gaps=readtsv(REC/'INVENTORY_CHAPTER01_ACCEPTANCE_GAPS.tsv');assert len(gaps)==96
P='E:DOSSIER_CRISTAUX_DESCENTES:'
spec={}
def put(suffix,category,status,labels,reason,gate='',chapter='01',math_target=''):
    sid=suffix if suffix.startswith(('E:','DRAFT_RESULT:','BODY:','S:','IDEA:','CURRENT_')) else P+suffix
    assert sid not in spec,sid
    spec[sid]=dict(classification=category,candidate_status=status,labels=labels,reason=reason,remaining_gate=gate,target_chapter=chapter,mathematical_target=math_target)
def doc(suffix,reason,labels='',status='documentary record; not printed separately'):
    put(suffix,'documentary not printed as a separate result',status,labels,reason)
def c2(suffix,reason,labels=''):
    put(suffix,'Chapter 2 handoff','',labels,reason,'Chapter 2 statement/proof/source work; not an unfinished algebraic Chapter 1 theorem','02')
def qualified(suffix,status,labels,reason,gate=''):
    put(suffix,'qualified theorem',status,labels,reason,gate)
def correction(suffix,status,labels,reason,gate=''):
    put(suffix,'current settled correction',status,labels,reason,gate)
def scope(suffix,labels,reason,target,gate):
    put(suffix,'actual mathematical scope completion','',labels,reason,gate,math_target=target)

# Each entry names its own statement and the particular reason for its fate.
c2('CL-SA15-002','Necessity of vanishing of the first crystalline Chern class for a line bundle carrying a locally free crystal is a crystal/cohomology assertion. The rational connection equivalence in Chapter 1 does not prove it.')
c2('CL-SA15-003','The proposed sufficiency of a first Chern obstruction requires its coefficient group and the crystal/stratification category. It is not a consequence of the algebraic PD envelope or Taylor transport.')
qualified('CL-SA15-005','proved','thm:pd-finite-initial;cor:pd-annihilator-length','Cote5/005 explicitly fixes W=W(k), k perfect, and inserts the universal W-algebra formulation. The accepted finite-ring theorem supplies that precise cutoff category; its finite-length normal form supplies the Artinian specialization. Retain the specified W(k)-structure rather than silently assert an unqualified intrinsic category.','Print the short W(k) local-Artinian/residue-k/maximal-ideal specialization and precise cutoff convention; no new general proof needed.')
qualified('CL-SA15-009','proved','cor:pd-annihilator-length','The standing W=W(k) from5/005 is a DVR with uniformizer p, so the exact scalar annihilator and length p^(nu+1) are precisely the checked corollary. This was an omitted standing-hypothesis comparison, not a remaining mathematical gap.')
scope('CL-SA15-018','prop:pd-valuation-boundary','The source threshold is for a real-valued/rank-one valuation and exceeds the printed DVR statement. Root has independently derived V1; the original phrase is qualified to this meaningful value group.', 'V1: factorial valuation and weak/strict thresholds for a real-valued nonarchimedean valuation v on a characteristic-zero field, v(p)=1; no discreteness or completeness.', 'Root V1 derivation exists in ROOT_CHAPTER01_SCOPE_COMPLETIONS.md; exact successor label and print/referee comparison pending.')
qualified('CL-SA15-025','known, cited','eq:pd-axioms;eq:pd-factorial','For PD ideals the finite multinomial expansion is repeated addition, the factorial identity is printed, and integer homogeneity is the scalar axiom restricted to integers. These are classical consequences of the stated axioms, not a new unproved theorem.','State the finite-sum and integer consequences explicitly at the axioms; exact Stacks/Roby credit already available.')
qualified('CL-SA15-033','proved','prop:pd-envelope-presentation-2;ex:pd-weaker-operation-list','The actual5/033 question concerns ordinary ring relations for the universal envelope. PE-2 proves the complete scalar/prime-power-addition/adjacent-power presentation. The fixed-ideal operation counterexample answers a different question; it is not used to refute the envelope assertion. The overwritten5/035 box belongs to its separate reading row.')
qualified('CL-SA15-050','known, cited','prop:pd-polynomial-laws','The precise forward finite-family refinement, permutation and multihomogeneity identities are the coefficients of a polynomial law under every scalar extension; Roby IV.1 gives their universal expansion. The source packet now states all indices and row-sum conditions.','Print the full finite-family coefficient/refinement statement with Roby IV.1 pp265–267; current quadratic illustration alone has narrower printed scope.')
qualified('CL-SA15-051','known, cited','prop:pd-polynomial-laws','A precise reconstruction theorem is available: Roby Proposition IV.4 p271 with setup270 requires commuting with every R-algebra endomorphism of R[T1,T2,...]. This is the meaningful all-specializations compatibility; bare symmetry/refinement is not silently declared sufficient.','Print the exact all-specializations reconstruction hypothesis and citation, or the equivalent explicit Gamma-module universal formulation.')
c2('CL-SA15-088','Points of the several infinitesimal, crystalline and stratification topoi are a site-theoretic question. The principal-parts algebra has no theorem identifying those points.')
qualified('CL-SA15-182','known, cited','prop:transport-formalization;prop:transport-contraction;prop:ar-quotient','The exact CL182 assertion has formalization into stratified pro-maps and stationary-section recovery, but no cartesian clause. The printed Liu bounded-shift setting and the separately stated Fiorot ordinary pro-coherent setting give precise qualified forms. Smooth separated finite type over C and coherence are retained for Fiorot; arbitrary-module AR formalization has its own convention. SA15-205 separately contains the additional cartesian claim.')
c2('CL-SA15-185','The bounded-below hypercohomology/formalization comparison and spectral sequence require realization and derived-limit hypotheses. CI-1 is explicitly a Chapter 2 handoff.')
c2('CL-SA15-186','The proposed flatness-only cohomology/base-change strengthening is not proved by the compatible contraction. Chapter 2 must retain or refute that sufficiency with exact coefficients and base-change maps.')
c2('CL-SA15-187','The relative de Rham resolution and infinitesimal hypercohomology comparison are CI-2/CI-5, distinct from the already proved coefficient-category Taylor equivalence.')
c2('CL-SA15-188','The claimed ordinary-abelian-scheme vanishing over an Artin base is broader than a field-valued elliptic diagnostic. Its cohomological scope belongs to CI-6 in Chapter 2.')
c2('SA15-1','The source asks for points of several topoi, rather than asserting equivalence with Zariski points. Preserve the actual question in the site chapter.')
c2('SA15-3','The line-bundle first-Chern necessity/sufficiency proposal has an uncertain coefficient/superscript in its source. Its mathematical formulation and status belong to the crystalline comparison chapter, with the separate reading flag retained.')
doc('SA15-4','This record settles the adjective zariskienne and preserves the uncertain Chern superscript and NS wording. It contains no extra transport theorem; the mathematical Chern proposal is retained separately in SA15-3/CL-SA15-002/003.')
qualified('SA15-6','proved','thm:pd-finite-initial;cor:pd-annihilator-length','The source explicitly works with Witt W(k) and its displayed maximal ideal J. Its ring presentation and universal W-algebra cutoff are proved; the local-Artinian/residue-k consequence should be stated with the chosen coefficient structure and cutoff.','Same short Artinian specialization as CL-SA15-005; do not identify arbitrary canonical-base PD compatibility with the actual cutoff problem.')
doc('SA15-9','A historical request for finite reductions/carry computations is superseded by the actual current coefficient-ring matrix, Smith-normal-form and adverse-control calculations. It is not itself an additional universal theorem.','thm:pd-finite-initial;thm:pd-normal-form')
doc('SA15-11','The record concerns factorial placement and the q_i versus remainder carry-letter slip. The corrected carry calculation is in the finite-ring proof; the literal reading history is preserved without reprinting a separate theorem.','thm:pd-finite-initial')
scope('SA15-20','prop:pd-valuation-boundary','Legendre and the threshold are mathematically clear on5/011–013. The current DVR theorem needs its real-valued extension, already derived as V1; the uniformizer reformulation remains restricted to5/047.', 'V1, including equality subsequence n=p^h and the distinction between positivity and divergence.', 'Root V1 proof ready; explicit successor statement and referee comparison pending.')
doc('SA15-21','The earlier digit-sum test proposal is now represented by the checked unit-coefficient, valuation and finite-ring computations. Its suggested checks are retained as history, not counted as new executions.','prop:pd-digit;prop:pd-valuation-boundary')
correction('SA15-22','proved','prop:pd-valuation-boundary;prop:pd-digit','The curated item already correctly diagnoses omitted factorial marks and incompatible digit bounds; it is a true diagnostic, not another false theorem. For digits indexed0 through nu, the explicit corrected bound is1<=s_p(n)<=(p-1)(nu+1); n=p^(nu+1)-1 supplies the upper-bound witness.','Print the short corrected digit-bound sentence and preserve the literal formula alternatives in the existing reading flags.')
doc('SA15-23','Correction-sheet ticks, cover headings and the Deligne-letter docket are documentary evidence. The unidentified target of markings on64–76 supplies no separately formulated Chapter 1 theorem and no proof certificate.')
qualified('SA15-31','known, cited','eq:pd-axioms;eq:pd-factorial;prop:pd-zero-product','The nonunital/ambient-ideal distinction is retained in the Beck section. Factorial, finite multinomial and integer-homogeneity consequences follow from the named classical PD axioms; ambient A-scalar compatibility remains an explicit extra convention.','Add the short finite-sum/integer consequence sentence with CL-SA15-025; no new main proof.')
doc('SA15-34','Checking free modules and arbitrary sums before quotient descent was a proposed proof route. The free algebra, scalar extension and arbitrary-module quotient are now the cited mathematical result at prop:pd-free, with current derivations separately recorded.','prop:pd-free')
doc('SA15-37','The term-by-term stability test on sums of scalar multiples of gamma_n(x_i) is a proof suggestion, fulfilled by the generated-PD-ideal argument. It is not a distinct theorem or an independently executed source certificate.','prop:pd-quotients;cor:pd-generated-envelope')
correction('SA15-40','proved','eq:pd-axioms;prop:pd-envelope-presentation-1;prop:pd-envelope-presentation-2','The item correctly identifies an actual domain defect at5/032:9. The scalar relation must use a in A and x in I, gamma_n(ax)=a^n gamma_n(x); envelope generators are indexed by the source ideal I and generate the target PD ideal J. The other overwritten/cancelled letters remain documentary readings.','Print the precise scalar-domain/indexing correction at the envelope discussion; its proof is already the scalar axiom and PE construction.')
qualified('SA15-48','proved','prop:pd-digit;prop:pd-envelope-presentation-2','The p-local generation and clean universal-envelope relation question on5/032–033 are fully treated by the digit theorem and PE-2. This does not claim that arbitrary operations on a fixed ideal satisfy iteration or assign a meaning to the separate5/035 final box.')
doc('SA15-49','The proposed digit/carry derivation of relations is a historical strategy for the now proved ordinary ring presentation PE-2. The record is not an additional fixed-ideal operation theorem.','prop:pd-envelope-presentation-2')
qualified('SA15-50','proved','prop:pd-envelope-presentation-3','The unambiguous principal-ideal representative-independence relations are exactly PE-3: (a^n-b^n)t^[n] for (a-b)lambda=0, with its precise p-local reduction. The uncertain strongest final boxed wording is separately retained by SA15-52, not treated as a mathematically open claim.')
doc('SA15-51','Substituting x=y+z with lambda z=0 was a proposed way to organize annihilator relations. PE-3 states and proves the precise principal-envelope relation family; no extra assertion remains in the proposed strategy.','prop:pd-envelope-presentation-3')
doc('SA15-52','This is the literal connector/factorial/overwritten-exponent/range reading record for5/035. The unambiguous mathematical question has PE-3, while the unidentified strongest ink expression is not invented. Its uncertainty is explicitly printed after PE-3 and retained in the reading flags.','prop:pd-envelope-presentation-3')
doc('SA15-61','The proposed recursive admissibility tests for gamma_p are superseded by the exact classical criterion and separately preserved current rederivation. They are not another mathematical statement beyond that criterion.','prop:pd-single-operation')
doc('SA15-62','The IM01 resolution of n! and remaining super/subscript changes are transcription evidence. The actual p-operation and valuation formulas are stated with their checked conventions; this row adds no theorem.','prop:pd-single-operation;prop:pd-valuation-boundary')
doc('SA15-64','The suggested n=2,p>2 normalization test is the explicit coefficient-one diagnostic at the digit statement. The original suggestion is retained separately from the present executed checks.','prop:pd-digit')
qualified('SA15-69','known, cited','prop:pd-polynomial-laws','The source requires arbitrary finite refinement/permutation identities and all-scalar-extension reconstruction. The new exact source packet fixes the refinement indices and supplies Roby IV.1/IV.4 instead of treating a quadratic example as the general theorem.','Print the coefficient refinement and precise reconstruction statements with the stated naturality hypotheses.')
doc('SA15-70','The three-summand test and evaluation after scalar extension are an attributed proof/testing proposal. The complete all-specializations theorem is separately stated for CL-SA15-051; a three-summand test alone is not represented as a reconstruction proof.','prop:pd-polynomial-laws')
doc('SA15-71','The source explicitly retains alternatives in summation constraints, final index and decorated-module/arrow marks at5/043. The mathematically corrected refinement formula is supplied separately; this record is not a new open coefficient theorem.','prop:pd-polynomial-laws')
doc('SA15-78','Representative independence was singled out as a proof step. The torsion-sensitive principal-ideal criterion now checks it and every remaining axiom at prop:pd-principal-sequence; the historical proposal is not printed as another result.','prop:pd-principal-sequence')
doc('SA15-80','The representative-independence block was cancelled and has an unfinished endpoint. Its viable mathematical content is superseded by the precise principal criterion and PE-3; the abandoned text supplies no additional asserted theorem.','prop:pd-principal-sequence;prop:pd-envelope-presentation-3')
qualified('SA15-203','known, cited','prop:adic-recovery;prop:pp-universal','The full recorded reconstruction expressly means compatible adic quotient systems under finite-generation/noetherian-coherent assumptions and expressly excludes arbitrary pro-objects. The stronger05GG theorem recovers these quotients locally, with the last coefficient action preserved. No unrelated full pro-category theorem is required for this exact row.')
doc('SA15-204','Scan7/059 completes the sentence on005 and is completed by006. This is a page-order/provenance correction, whose differential-operator mathematics is placed at prolongation/formalization. It is not another operator theorem.','prop:transport-prolongation;prop:transport-formalization')
scope('SA15-205','prop:transport-formalization;prop:transport-contraction;rem:transport-cartesian-scope','This item, unlike CL-SA15-182, explicitly adds cartesian identities for Q^i[M]. The component functor and contraction are proved, but the maps and intended ordinary-pro/bounded-shift coefficient category require the precise additional statement now being recovered.', 'Q: exact Q^i cartesian morphisms and coefficient category from7/003,006–009/059; use architecture statement-only packet, not an invented ordinary/AR identification.', 'Architecture recovery and fresh statement-only worker are handling this; no whole-row acceptance from the earlier component results.')
qualified('SA15-207','known, cited','prop:ar-quotient','The source reconstruction itself specifies the bounded-shift AR(C) convention. The printed theorem works for every abelian C, hence all O_X-modules; it answers abelianness and explicitly removes any need for quasi-coherence. No additional cartesian claim occurs in this row.')
doc('SA15-209','The proposed affine-line contraction test is superseded by the current signed compatible contraction proof and exact coface/homotopy adverse-control computations. Historical suggested tests are not relabelled as current executions.','prop:transport-contraction')
c2('SA15-210','Termwise formalization of a bounded-below differential complex, hypercohomology comparison and derived-limit interchange are CI-1 in Chapter 2. Chapter 1 proves only the actual coefficient contraction.')
c2('SA15-211','The source asks when formal-diagonal pullback commutes with cohomology and suggests flatness alone. That sufficiency is a cohomology/base-change problem, not an unproved component of the algebraic prolongation map.')
c2('SA15-212','The spectral sequence and its single-row degeneration require the named realization/convergence hypotheses. They remain the precise CI-1 consequence for Chapter 2.')
c2('SA15-213','The historical request to audit bicomplex, R-lim, Mittag–Leffler and boundedness applies to the Chapter 2 comparison. It is retained as that programme, not an extra Chapter 1 theorem.')
c2('SA15-214','The rational infinitesimal/de Rham hypercohomology comparison is CI-2/CI-5. A coefficient-category equivalence alone does not claim the cohomological theorem.')
c2('SA15-215','The full characteristic-p polynomial-line H0 and H1 formulas belong to the Poincare-lemma failure in Chapter 2. The Chapter 1 connection diagnostics do not replace these cohomology groups.')
c2('SA15-216','The explicit withdrawal of ordinary infinitesimal cohomology as a Weil theory, including its ordinary abelian examples, belongs to CI-6 and its exact cohomological scope.')
c2('SA15-217','The proposed cross-page comparison joins the early non-PD cohomology failure to later Gauss–Manin stratification restrictions. It is retained in Chapter 2 with a later Chapter 11 cross-reference, not treated as a standalone PD algebra theorem.')
c2('SA15-225','This is a coefficient/Leray and formalization spectral-sequence comparison, with a later weak-formal/Monsky–Washnitzer cross-reference. Its mathematical comparison belongs to Chapters2/13, not the finished algebraic Chapter 1 core.')
c2('SA15-234','The proposed audit concerns integral/torsion/rational invariants, base-change maps and two sites of liftings. Keep it with the site/comparison work in Chapters2/13; no new scalar PD assertion is present.')
doc('D12-11','The agreement ending is purely a diplomatic reading observation; it has no mathematical assertion, proof or independent Chapter 1 result to print.')
doc('D12-12','The uncertain early date and explicit1966 dates on later lecture leaves are source chronology. They are retained as documentary provenance and do not assert an additional PD theorem.')
correction('D12-626','false as stated; corrected statement proved','eq:pd-axioms;thm:pd-exp-log;ex:pd-weak-logarithm','The full dossier identifies two false local forms: gamma_n(x) in J even at n=0, and addition with gamma_i(x)gamma_j(x) instead of gamma_i(x)gamma_j(y). A proper square-zero ideal gives1 notin J; x=0,y=epsilon,n=1 refutes the wrong addition. Correct axioms, finite exp/log and weak-cutoff limits are already checked; the crystalline headings are documentary.','Print the two tiny source counterexamples explicitly at the corrected axioms; preserve the positive-index and y-variable conventions.')
qualified('ASSESSMENT:MP-SA15-64','known, cited','prop:ar-quotient;prop:transport-formalization','The requested category and bounded-order operators now have explicit bounded-shift definitions, the Serre-quotient theorem and finite-order formalization. The historical Artin–Riesz spelling is a transcription fact, not a different mathematical theorem.')
c2('ASSESSMENT:MP-SA15-65','The augmentation/contraction component is proved in Chapter 1, but commuting cohomology with the system and identifying flatness from a formalized de Rham resolution are the separate Chapter 2 programme.','prop:transport-contraction')
c2('ASSESSMENT:MP-SA15-66','The withdrawn p-adic cohomology hope requires the exact ordinary infinitesimal counterexamples and scope of CI-6. Preserve the withdrawal and prove the appropriate examples in Chapter 2.')
c2('ASSESSMENT:MP-SA15-82','The programme combines the proved finite-order formalization with diagonal-neighbourhood cohomology and a cover of the final topos object. The latter site/cohomology components belong to Chapter 2.','prop:transport-formalization')
doc('LINK:020','This is the exact literature link from7/059 to Liu Definition5.1/Remark5.3. The matched category theorem is cited at prop:ar-quotient; duplicating the link as a separate theorem would add no mathematics.','prop:ar-quotient')
doc('LINK:051','The source links factorial valuations on5/011–013 to the discrete valuation boundary on5/047. The statements are placed separately with weak existence and strict convergence thresholds; the link itself has no extra conclusion.','prop:pd-valuation-boundary')
doc('LINK:052','This link records how envelopes, truncations and quotient stability lead toward a restricted PD site. Chapter 1 contains the algebraic assertions; the site comparison remains Chapter 2. The cross-reference is not an additional theorem.','prop:pd-quotients;prop:pd-envelope-presentation-1')
doc('LINK:070','The historical locator names the whole Stacks polynomial-PD section. The current exact criterion is Lemma23.5.3/Remark23.5.4, Tag07GS, cited at prop:pd-single-operation; the earlier broader locator is retained as source history.','prop:pd-single-operation')
doc('LINK:071','This row is a Roby literature pointer for polynomial-law coefficients and reconstruction. The exact mathematical assertions have their own CL-SA15-050/051/SA15-69 rows, with precise IV.1/IV.4 scope; no extra theorem is inferred from this link.','prop:pd-polynomial-laws')
doc('LINK:072','This is a historical report that an earlier run opened Berthelot–Ogus Proposition3.28. The current DVR proof is recorded directly; current BO openings at2.11/2.15 are not falsely represented as a new opening of3.28.','prop:pd-valuation-boundary;cor:pd-dvr-quotient')
doc('LINK:096','The cross-page link distinguishes the weak PD-existence boundary from the strict nilpotence/convergence boundary. Those mathematical results are printed at their own labels; the paired-page reference is preserved as provenance.','prop:pd-valuation-boundary;cor:pd-dvr-quotient')
doc('LINK:107','The own-archive link reports finite/general handwritten checks separately from claimed machine proof. The mathematical normal forms are directly proved; the printed formalization paragraph preserves version limitations and claims no Lean execution. No external independent-verification credit follows.','thm:pd-normal-form;subsec:pd-beck-differentials')
doc('SOURCE:EGA0IV','The retained source ID names EGA0IV, but its actual text is a historical Roby1963 check event. Preserve both the mismatched key and actual event; it is not an EGA theorem or an additional polynomial-law assertion.','prop:pd-polynomial-laws')
c2('E:STACKS_EXT_01_LIBRARY:remark-differential-operators','Only its general principal-parts representation and rational smooth specialization are in Chapter 1. Its full statement additionally uses differential smoothness, the D-module/stratification correspondence, Hasse–Schmidt integrability and symbol algebra. Place those stronger coefficient-category comparisons with Chapter 2, retaining EGA16.10/BerthelotII4.1/Narvaez exact-source gates.','prop:pp-universal;thm:transport-rational')
doc('E:DOSSIER_DE_RHAM:REF:Sullivan1977','The source ID says Sullivan1977 while its actual text is an inherited Roby1963 source-opening event. The precise record is preserved; no Sullivan statement or new polynomial-law proof is inferred.','prop:pd-polynomial-laws')
doc('E:DOSSIER_DE_RHAM:REF:deRham1931','The source ID says deRham1931 while the actual event describes SGA4 XVII5.5.2 polynomial laws and Gamma. Keep the identity mismatch and event attribution; it is documentary evidence, not another theorem.','prop:pd-polynomial-laws')

for g in gaps:
    sid=g['source_id']
    if sid.startswith('IDEA:') and sid.endswith(':CR02'):
        c2(sid,'This physical CR02 record combines the Chapter 1 positive-characteristic transport diagnostic with formalization spectral sequences, comparison maps and ordinary infinitesimal cohomology. The cohomological parts are Chapter 2; retain this exact physical version '+sid+' rather than delete it as a duplicate.','ex:transport-higher;ex:transport-obstructed')
    if sid.startswith('BODY:') and '#CI-' in sid:
        ci=sid.rsplit('#',1)[-1]
        c2(sid,'This exact inline '+ci+' source group concerns '+g['source_statement']+' Its own packet places that mathematical statement in Chapter 2, beyond coefficient transport.')
    if sid.startswith('S:') and sid.endswith(':thm:infinitesimal-de-rham-Q'):
        c2(sid,'The complete source-body theorem is the smooth rational infinitesimal/de Rham cohomology comparison with locally Noetherian base and finite locally free crystal. It is CI-5, not the Chapter 1 arbitrary-module connection/stratification theorem.')
    if sid.startswith('BODY:') and sid.endswith('#DOC-1'):
        doc(sid,'This inline group reports formalization versions, not a new algebraic theorem. The accepted reported-formalization paragraph cites the2025/2026 papers and own archive, preserves unfinished/axiomatic formal-proof limitations, and claims no present Lean execution.','subsec:pd-beck-differentials','known, cited')
c2('DRAFT_RESULT:CLASSICAL:GROTH_CRYSTALS:4.1','This ledger theorem is the smooth separated finite-type rational infinitesimal/stratified/de Rham cohomology comparison. It is CI-5, with its own cohomological proof and source conditions reserved for Chapter 2.')
c2('DRAFT_RESULT:CLASSICAL:OGUS1975:4.7:n1','This exact Ogus ledger statement compares ordinary infinitesimal cohomology with mod-p etale cohomology for proper embeddable schemes. It belongs to Chapter 2/CI-6 and is not accepted from a connection example.')
qualified('DRAFT_RESULT:CLF2025:PD_GLUING','known, cited','prop:pd-quotients;subsec:pd-beck-differentials','The mathematical gluing/stable-quotient statement is printed and credited; the report that the2025 publication formalizes its infrastructure is explicitly a source-version report, with no present certificate execution. Both parts now have exact current placement.')
doc('DRAFT_RESULT:CLF2026:FORMAL_SCOPE','The source-version fact about incomplete Proposition3.6 and axiomatic free-basis Proposition3.7 is expressly cited in the accepted reported-formalization paragraph. It is a verified report about that publication, not evidence that an unexecuted Lean project was checked here.','subsec:pd-beck-differentials','known, cited')

additional_labels={r['source_id']:r['printed_label'] for r in readtsv(REC/'CHAPTER_01_ADDITIONAL_LABELS.tsv')}
for key,reason in [
 ('weaker-p-typical-relations','The accepted fixed-ideal counterexample is now explicitly printed with its operation/composition distinction from the universal envelope. It is not used to refute the source5/033 ring presentation.'),
 ('bounded-shift-formalization','The accepted faithful finite-order formalization statement now has its exact label, including the R-module rather than common left A-module chain-map qualification.'),
 ('zero-limit-not-ar-zero','The accepted multiplication-by-p inverse sequence example is now explicitly printed: zero limit does not imply AR-zero.'),
 ('inverse-limit-not-exact','The accepted p^nZ-to-Z-to-Z/p^n system is now explicitly printed as a failure of inverse-limit surjectivity, separately from the actual contraction.')]:
    sid='CURRENT_DERIVATION:CH01:'+key
    qualified(sid,'proved',additional_labels[sid],reason)
for sid in ['E:RESEARCH_SA17:B:finite-PD','E:VOL_III_B_CRYSTALS:lem-dieu-finite-detector']:
    extra=' The volume row additionally requires the complete generating polynomial and uniform PD nilpotence.' if 'VOL_' in sid else ' The SA17 row explicitly requires the uv nonvanishing diagnostic with gamma_p(xy)=0.'
    scope(sid,'prop:pd-binary-detector','The accepted body covers p=2 only. Root D1 now derives the all-prime operations and K^[2p+1]=0 from their statements, without reading the old source proof.'+extra,'D1: the full all-prime finite-detector polynomial, coincident degrees summed, uv nonzero, gamma_p(xy)=0 and uniform K^[2p+1]=0.','All-prime root derivation exists; add actual successor label and source/referee comparison before whole-eid acceptance or full library links.')

assert len(spec)==96,(len(spec),set(g['source_id'] for g in gaps)-set(spec))
assert set(spec)==set(g['source_id'] for g in gaps)
classified=[];ready=[];future=[]
for g in gaps:
    sid=g['source_id'];r=inv[sid];s=spec[sid];labels=[x for x in s['labels'].split(';') if x]
    isdoc=s['classification'].startswith('documentary');isc2=s['target_chapter']=='02'
    isready=not s['remaining_gate'] or isc2
    # Chapter2 rows are ready for a routing decision, never proof promotion.
    target_status=s['candidate_status'] if s['candidate_status'] else r['status']
    primary='not printed' if isdoc or isc2 else (labels[0] if labels else 'not printed')
    target=dict(chapter_key=s['target_chapter'],place=('Chapter 02 handoff' if isc2 else 'Chapter 01 / '+(labels[0] if labels else 'source provenance')),
      printed_label=primary,status=target_status,reason=s['reason'],
      current_run_status=('Chapter 2 handoff; current Chapter 1 components explicitly identified' if isc2 else ('Documentary disposition complete; no new mathematical proof asserted' if isdoc else 'Current exact mathematical scope matched; root row acceptance')),
      routing_status='individual source-scope disposition reviewed',routing_reason=s['reason'])
    if s['candidate_status']:
        try:ck=json.loads(r['checks'])
        except (ValueError,TypeError):ck={'retained_original_checks_text':r['checks']}
        if not isinstance(ck,dict):ck={'retained_original_checks':ck}
        ck['chapter01_scope_review']={'classification':s['classification'],'source_comparison':'records/INVENTORY_CHAPTER01_GAP_CLASSIFICATION.tsv','proof_boundary':'No new blind check by inventory agent; existing main/extra/PE frozen records, exact source checks and CHAPTER01_REFEREE final addendum apply only at their named scopes.','approval':'Root review required; this intended update has not been applied.'}
        target['checks']=json.dumps(ck,ensure_ascii=False)
    if labels:target['proof_location']='; '.join('chapters/02_divided_powers_transport.tex#'+x for x in labels)
    item={'source_id':sid,'set':target,'review_state':'PROPOSAL ONLY: root review required','classification':s['classification'],'mathematical_source_statement':g['source_statement'],'current_scope_explanation':s['reason'],'all_component_labels':labels,'remaining_gate':s['remaining_gate'],'ready_for_root_review':isready,'decision_type':'Chapter 2 routing only' if isc2 else ('documentary disposition' if isdoc else 'mathematical disposition')}
    (ready if isready else future).append(item)
    classified.append({'row_id':r['row_id'],'source_id':sid,'classification':s['classification'],'ready_for_root_review':'true' if isready else 'false','candidate_status':s['candidate_status'],'target_chapter':s['target_chapter'],'primary_label_if_approved':primary,'component_labels':s['labels'],'source_statement':g['source_statement'],'source_location':r['source_location'],'specific_reason':s['reason'],'remaining_gate':s['remaining_gate'],'actual_mathematical_target':s['mathematical_target'],'current_status_unchanged':r['status']})
writetsv('INVENTORY_CHAPTER01_GAP_CLASSIFICATION.tsv',classified,list(classified[0]))
writejsonl('INVENTORY_CHAPTER01_REMAINING_DECISIONS_PROPOSED.jsonl',ready)
writejsonl('INVENTORY_CHAPTER01_SCOPE_GATES_PROPOSED.jsonl',future)

# Three new current PE statements: new IDs describe this run, not old eids.
pepacket=REC/'BLIND_STATEMENTS_PD_ENVELOPE_PRESENTATION.md';text=pepacket.read_text()
sections=re.split(r'(?m)^## ',text)
pe_defs=[('PE-1','pd-envelope-ordinary-quotient','prop:pd-envelope-presentation-1','5/032, precise source-ideal indexing and quotient construction'),
 ('PE-2','pd-envelope-prime-power-presentation','prop:pd-envelope-presentation-2','5/032–033, clean ordinary ring-presentation question'),
 ('PE-3','pd-envelope-principal-ideal','prop:pd-envelope-presentation-3','5/035, unambiguous principal-ideal annihilator relations; final overwritten box excluded')]
pe_rows=[];pe_decisions=[]
addition_path=REC/'INVENTORY_CURRENT_ADDITIONS.jsonl';additions=[json.loads(s) for s in addition_path.read_text().splitlines()]
existing={r['source_id']:r for r in additions}
for pid,key,label,his_scope in pe_defs:
    sid='CURRENT_DERIVATION:CH01:'+key
    section=next(s for s in sections if s.startswith(pid+'.'))
    statement=section.split('\n',1)[1].strip()
    row=dict(row_id='TA-N'+hashlib.sha256(sid.encode()).hexdigest()[:12],source_id=sid,source='current derivation',kind='proposition',statement=statement,
      source_location='records/BLIND_STATEMENTS_PD_ENVELOPE_PRESENTATION.md#'+pid+'; source question '+his_scope,source_sha256=sha(pepacket),source_run='Current Tome II.A PE statement/reproof phase, 2026-12-05',source_labels=pid,
      source_recorded_status='Current statement packet; root derivation and separate statement-only reproof retained; later separate referee accepted exact786236e205... body',
      chapter_key='01',place='Chapter 01 / '+label,printed_label=label,
      status='current PE result proved and refereed; root row acceptance pending',current_run_status='Current PE proof and placement available; awaiting explicit root inventory approval',
      proof_location='chapters/02_divided_powers_transport.tex#'+label,
      checks=json.dumps({'root':'records/ROOT_PD_ENVELOPE_PRESENTATION.md','fresh_statement_only':'records/PD_ENVELOPE_STATEMENT_ONLY_REPROOF.md','fresh_hash':'d32ea28d096ef4c1fe0cad171e699a756e5c00a2ebd602f717702cdfa96e6c34','later_referee':'records/CHAPTER01_REFEREE.md final addendum, accepted body786236e205...','inventory_scope':'New current statement identity and exact historical question comparison only; no invented original eid or extra blind proof'},ensure_ascii=False),
      credited_to='Current explicit envelope presentation; free algebra/envelope inputs credited to Roby and Stacks; manuscript question cited; no historical priority claim',
      reason='The complete '+pid+' statement answers '+his_scope+'. It is a new current register row, distinct from each original indexed source question and from fixed-ideal operation assignments.',
      routing_status='exact current printed label; root row acceptance pending',routing_reason=his_scope)
    if sid not in existing:additions.append(row);existing[sid]=row
    pe_rows.append(row)
    proposed=dict(row);proposed['status']='proved';proposed['current_run_status']='Current PE proof, exact source scope, separate referee and visual/build records accepted by root';proposed['routing_status']='current statement and source-question scope accepted'
    allowed=['place','printed_label','chapter_key','status','current_run_status','checks','credited_to','reason','proof_location','routing_status','routing_reason']
    pe_decisions.append({'source_id':sid,'set':{k:proposed[k] for k in allowed},'review_state':'PROPOSAL ONLY: separate root approval required; not included in initial136 approval','classification':'qualified theorem','source_packet_sha256':sha(pepacket),'accepted_body_sha256':'786236e205115ca026550efb62e379c7d0774312394abe731f47df191ce1963e'})
for sid,label in additional_labels.items():
    if sid in existing:
        existing[sid]['printed_label']=label;existing[sid]['place']='Chapter 01 / '+label
        existing[sid]['proof_location']='chapters/02_divided_powers_transport.tex#'+label
        existing[sid]['routing_status']='exact label assigned in accepted body; root row acceptance pending'
writejsonl('INVENTORY_CURRENT_ADDITIONS.jsonl',additions)
writejsonl('INVENTORY_CHAPTER01_PE_ROWS.jsonl',pe_rows)
writejsonl('INVENTORY_CHAPTER01_PE_DECISIONS_PROPOSED.jsonl',pe_decisions)
pe_map=[
 {'source_id':P+'CL-SA15-033','packet_id':'PE-2','printed_label':'prop:pd-envelope-presentation-2','relation':'clean universal-envelope ring presentation answered positively','literal_scope':'5/033; does not assert arbitrary fixed-ideal operations satisfy iteration'},
 {'source_id':P+'SA15-48','packet_id':'PE-2','printed_label':'prop:pd-envelope-presentation-2','relation':'digit generation and complete prime-power ring relations','literal_scope':'5/032–033'},
 {'source_id':P+'SA15-49','packet_id':'PE-2','printed_label':'prop:pd-envelope-presentation-2','relation':'historical proof-strategy record superseded by actual proof','literal_scope':'not an additional theorem'},
 {'source_id':P+'SA15-50','packet_id':'PE-3','printed_label':'prop:pd-envelope-presentation-3','relation':'unambiguous principal annihilator and p-local relations proved','literal_scope':'5/035 unambiguous part only'},
 {'source_id':P+'SA15-51','packet_id':'PE-3','printed_label':'prop:pd-envelope-presentation-3','relation':'historical representative-independence strategy','literal_scope':'not a separate assertion'},
 {'source_id':P+'SA15-52','packet_id':'PE-3 boundary','printed_label':'prop:pd-envelope-presentation-3','relation':'literal overwritten-box reading retained separately','literal_scope':'No strongest final box reconstructed or certified'},
 {'source_id':P+'SA15-40','packet_id':'PE-1/PE-2','printed_label':'prop:pd-envelope-presentation-1;prop:pd-envelope-presentation-2','relation':'correct source-ideal indexing and scalar domain now explicit mathematically','literal_scope':'5/032:4,9,14; other I/J ink alternatives remain documentary'},
]
writetsv('INVENTORY_CHAPTER01_PE_SOURCE_MAP.tsv',pe_map,list(pe_map[0]))

counts={'frozen_whole_row_gaps':96,'classification_counts':dict(collections.Counter(r['classification'] for r in classified)),
 'ready_proposals':len(ready),'ready_types':dict(collections.Counter(r['decision_type'] for r in ready)),
 'scope_or_placement_gates':len(future),'new_PE_pending_rows':3,'PE_acceptance_applied':False,'other_statuses_applied':0,
 'important_limit':'A proof-ready extension is not called unproved: its exact print/referee gate is stated. Chapter2 handoffs retain every source row and current Chapter1 component. Documentary dispositions do not certify new proofs.'}
(REC/'INVENTORY_CHAPTER01_GAP_COUNTS.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2)+'\n')
md=['# Chapter 1: individual disposition of the 96 former whole-row gates','',
 'These are unapplied proposals. The earlier136 root-approved decisions are separate. The complete statements and precise locators remain in the TSV; this report groups the individually reasoned dispositions for review. A Chapter2 handoff is a subject assignment, not a proof status. A source-reading uncertainty is not used to conceal a meaningful mathematical target.','']
for category in dict.fromkeys(r['classification'] for r in classified):
    md+=['## '+category,'','| Row | Source | Disposition and exact reason | Remaining gate |','|---|---|---|---|']
    for r in classified:
        if r['classification']!=category:continue
        sid=r['source_id']
        if sid.startswith('BODY:'):sid='BODY '+sid.rsplit('#',1)[-1]
        elif sid.startswith('IDEA:'):sid='physical IDEA CR02 '+r['row_id']
        elif sid.startswith('S:'):sid='source-body '+sid.rsplit('.tex:',1)[-1]
        md+=['| '+r['row_id']+' | '+sid.replace('|','\\|')+' | '+r['specific_reason'].replace('|','\\|')+' | '+(r['remaining_gate'] or 'Root row review only').replace('|','\\|')+' |']
    md.append('')
(REC/'INVENTORY_CHAPTER01_GAP_REVIEW.md').write_text('\n'.join(md)+'\n')
print(json.dumps(counts,ensure_ascii=False,indent=2))
