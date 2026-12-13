"""Bind the independent mathematical review to the reviewed chapter and candidates.

This script records the reviewer's conclusions; it is not a proof checker.
"""
from pathlib import Path
import csv, hashlib, json, re
from collections import Counter
from datetime import datetime, timezone
from format_regular_audit_math import mathify

BASE = Path(__file__).resolve().parents[2]
BOOK = BASE / 'TOME_IV'
WORK = BASE / 'work_analysis/regular_figures'
RECORDS = BOOK / 'records'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; independent worker /root/prompt_scope_audit'

REASONS = r'''rf:prop:klein-normalizer|Diagonalization and rescaling give the exact conjugacy, centralizer and normalizer maps; the faithful action on four opposite-face pairs identifies S4, including characteristic three. Beauville Theorem4.2(3), full proof, was directly inspected.
rf:thm:six-point-reconstruction|The map G/N to G/H has its actual stabilizer fibre. The frozen independent finite-point-sum argument gives H=N outside characteristic five; the five explicit Klein groups give the five-element fibre and faithful S5 action in characteristic five. The opposite-pair partition recovers the normalizer.
rf:prop:octahedral-face-stabilizers|The eight selected triples and four opposite pairs give stabilizers C3 and S3; their intersection with V4 is trivial, as the printed permutation action directly shows.
rf:rem:octahedral-translation-control|The explicit characteristic-five translation conjugates V0 to the displayed V1 and destroys uniqueness. The characteristic-three substitution is separately evaluated and does not preserve the six-point set.
rf:def-period-functor|The definition explicitly requires both global closure and geometric exact order, specifies all commutative rings and includes the zero-ring convention. It is used with these exact conditions.
rf:thm-period-rings|The frozen reconstruction proves the full coefficient ideal of global closure, primitive factor localization, canonical inverse localization maps and every residue-characteristic order. Equality is of the indicated opens in one affine scheme, preserving nilpotents.
rf:thm-poly-adjoint-supports|The independent signed-adjoint calculation proves the global-sign kernel, all three stabilizers and pairwise intersections, actual coset-to-support maps, point equality and partition fibres. The norm and CRT counts give precisely the stated injectivity thresholds.
rf:def-poly-weak|The definition specifies selected affine subspaces, all further nonzero base changes, extension and thinness, connected full flags, and a single global permutation of each selected set. No unstated residue connectivity is added.
rf:thm-poly-five|The statement-first proof and independent exact computation give 25/75/25 objects, group order300,300 full flags and two six-cycles in a vertex residue. Field coefficients, affine spanning and unit witnesses transport the exact assertion to every nonzero F5-algebra.
rf:thm-poly-seventyeight|Independent matrix enumeration gives PSL order1092,156 initial vertices,78 folded vertices,546 edges,364 faces and2184 full flags. The distance-five pairing and explicit nonincidence witness prevent new incidences; the full group and both residue components are checked.
rf:thm-poly-integral|The earlier strict independent proof checks all nine integral orbit systems,9907 forbidden-equality/containment unit ideals, thinness, connected residues, spanning and the full affine groups. The identity and exterior-power change-of-basis maps compare the two checking methods over arbitrary algebras.
rf:def-ring-etale-polygon|The definition retains nonsplit finite-etale groups and torsors and all cyclic automorphisms in descent. A generator or cycle graph is not silently supplied. Its geometric frame condition is retained in every use.
rf:thm-ring-integral-descent|The frozen strict-henselian and cyclotomic reconstruction proves every local and global degree, including nonsplit forms, p=2 and p=3 exceptions. The finite-flat mu_n construction is proved with its stated alternative definition; no classification of forms is inferred.
rf:lem-poly-rigidity|Thin adjacency propagates a fixed full flag throughout the connected flag graph; extension fixes every object. Grothendieck70 scan118 condition(19) states the combinatorial rigidity, with (20)-(22) the regular-group consequence; the printed argument supplies the standard proof.
rf:prop-poly-residue|Under g phi identified with g, automorphisms act on the left and residue moves multiply on the right. Components are exactly gk P_H, the actual fibre of G/P_H to G/K_H. Vince's recognition and inverse-construction proofs were inspected.
rf:prop-ring-pinned|The fibrewise orbit-span argument constructs the unique global flag frame and makes each displacement line free; unit determinants extend the coordinates over nonreduced bases. Coefficient equations and adjacent closure are exact. The final rank-one paragraph completes m=1 without extra hypotheses.
rf:prop-ring-faithful-open|Every face matrix is a direct summand; the displayed minors test precisely the undesired geometric inclusions and equalities. Finite group relations and finitely many minors give finite presentation. The m=1 pair of distinct sections is included by the same exact test.
rf:prop-ring-infinite-notfinite|Over \(\mathbb C\), the parameter image excludes all root-of-unity traces and is not constructible, contradicting Chevalley for finite type. Over an algebraic closure of Fp, finitely many generator coefficients lie in one finite field, preventing a transitive action on infinitely many faithfully realized flags.
rf:rem-ring-moduli-groupoid|The printed forgetful functors and the tetrahedral S4 automorphisms prove the exact failure of faithfulness after passing to isomorphism classes. The parameter scheme remains attached to the specified pinned functor.
rf:lem-period-closure|The two coordinate differences have coefficient ideal exactly (F_d), by the explicit recurrence and Cassini identity, including d=1,2. Hua42.1 and its entire proof were directly compared after the independent freeze.
rf:lem-period-trace|The recurrence T^j+T^-j proves the invariant Laurent subring statement. Reciprocal cyclotomic coefficients give the unique integral monic trace polynomial of degree phi(n)/2; the primary trace-polynomial source and Grothendieck78 scan115 were read.
rf:prop-period-factorization|The injective substitution U=T+T^-1 converts the claimed product into the exact cyclotomic factorization of T^n-1 after removing T-1 and, for even n,T+1. Thus it is a proved transport of the classical identity, with no cancellation in a specialized ring.
rf:lem-period-open|A missing proper divisor of the exact geometric order is detected by its closure factor in the residue field. Maximal-ideal and unit criteria give both directions of the displayed localization condition.
rf:lem-period-primitive|Factoring F_n as Psi_n times all proper-period factors gives both canonical maps between the localized quotient rings. Their compositions fix the coordinate U and all inverted elements, proving the stated scheme isomorphism with nilpotents retained.
rf:lem-period-cyclotomic-reduction|The primary proposition and proof on Grothendieck78 scans118-119 give the full reduction identity. Monic cyclotomic factorization and Frobenius prove it; separability of T^m-1 gives exactly the primitive m-th roots. The final source-line typographical slip is not copied as a mathematical identity.
rf:prop-period-affine-orders|The eigenvalue case gives order m when m>2; the displayed nilpotent matrices give p,2p or4 in the remaining characteristics. No division by a vanishing trace discriminant occurs.
rf:ex-period-small-rings|Direct substitution of Psi3,Psi4,Psi5,Psi6 and the proved open conditions gives the four rings. Completing the square at characteristic five gives precisely F5[epsilon]/epsilon^2, not its reduction.
rf:ex-period-nilpotent-scope|At alpha=-1+epsilon over Q[epsilon]/epsilon^2, F3(alpha)=epsilon is nonzero although every geometric fibre has order three. The all-ring closure lemma gives the claimed failure directly.
rf:ex-period-disconnected-scope|The two Q components have orders three and six, so the product has order six but fails the componentwise exactness condition. This is a checked negative control for the precise functor.
rf:prop-ring-invariant-quadric|The printed factor cancellation uses a unit coefficient for internal linear factors and lowest homogeneous degree for 1+ell0. Comparing all quadratic coefficients proves uniqueness over arbitrary rings. Tridiagonal expansion gives both determinant identities, including the explicitly proved m=1 case.
rf:prop-ring-quadric-loci|The exact polar/half-discriminant criterion is compared to Dolgachev-Duncan Propositions2.1-2.2 and proofs. Monicity gives flatness and the fibrewise criterion applies after nonreduced base change. The centre equation and singular tridiagonal obstruction give both directions, with m=1 treated explicitly.
rf:ex-ring-golden-quadrics|The printed coordinate change and t^2+t-1 reductions give both forms and discriminants; the unit and norm calculations locate their singular fibres. Centre and universal-incidence conclusions use the exact preceding propositions and integral theorem, not an identification by counts.
rf:ex-ring-tetrahedral-loci|Substitution b0=b1=1 yields direction discriminant2, compactification discriminant-3 and polar determinant4. The affine-frame unit coordinates prove universal selected incidence despite these degeneration loci.
rf:rem-ring-known-specializations|The human finite descriptions and corrected trace-product identity are directly read on Grothendieck83 scans6,8,12,16,59-61. The two printed twelve-row maps, all neighbours and generator permutations were independently executed. Because the formal block includes these comparison maps, its whole-statement tier is assembled(d), with the original models still credited as known.
rf:lem-poly-unit-obstruction|A coefficient ideal is the unit ideal precisely when its simultaneous vanishing cannot occur in any nonzero quotient algebra. The integral lattice computation supplies the required exact ideal test, not a sample-prime inference.
rf:lem-poly-flat-tests|Unimodular face frames and their inverse matrices identify the quotient coordinates. The equivalent exterior-power coordinates are related by an invertible exterior-power map; the vanishing and unit-ideal criteria consequently coincide over all base rings.
rf:prop-poly-finite-calculation|The strict independent certificate checks all9907 forbidden tests, all selected relations and residues. A fresh program additionally verifies the exact BFS bounds6,9,9,15,15,15,15,9,9 and closure of each last ball in the printed presentation.
rf:ex-poly-tetrahedron|The four vertices form an affine frame, the three generators give adjacent transpositions, and the remaining incidence data are exactly two- and three-element subsets. A missing barycentric coordinate equal to one prevents every forbidden containment after nonzero base change.
rf:lem-poly-five-group|The explicit anisotropic form has the stated twelve-element orthogonal group; independent affine enumeration gives its semidirect product with25 translations and verifies the generator image is the complete group of order300.
rf:lem-poly-five-incidence|Direct circle-centre equations give exactly the selected hexagons, two planes through each selected line and the stated point-plane incidences. The independent finite certificate enumerates all objects and their complete containment relation.
rf:prop-poly-five-flags|The two residue components are the displayed six-cycles; the point stabilizer acts regularly on its twelve incident flags. Thin connected flag rigidity and affine spanning identify the entire affine automorphism group, not merely a subgroup of order300.
rf:lem-poly-field-basechange|A forbidden field relation has a nonzero coefficient, hence a unit in every nonzero field-algebra. An affine frame makes any preserving affine map's coefficients equal to its unique field-defined permutation extension. Thus no additional base-ring automorphisms appear.
rf:lem-poly-matrix-map|The exact matrices satisfy the stated orders and the displayed word is the upper unipotent. Own enumeration verifies generation, the1092 group,156 cosets and seven-step link cycle, without relying on a named group identification alone.
rf:lem-poly-pair-distance|All24 displayed double-coset rows, their distances and the sphere counts1,7,21,56,63,8 were freshly checked. The explicit five-step path and the involution's distance-five pairing agree with the independent frozen enumeration.
rf:lem-poly-fold-incidence|Distance five prevents identification inside a triangle and unwanted edge/vertex incidences. The printed paired-edge witness and disjointness of the paired edges exclude the remaining potential new containment. Hence the folded flags correspond exactly as asserted.
rf:prop-poly-fold-group|The theta formula is independent of the coset representative by the printed normalization identity. Its switches together with the left action generate2184 distinct flag actions; faithfulness and connected thin flags give the claimed full group after folding.
rf:lem-poly-simplex|Coordinate differences equal to one separate every forbidden selected face inclusion over any nonzero ring. The affine coordinate vertices span, and the coefficient-permutation map supplies the exact universal simplex realization.
rf:lem-poly-adjoint-chart|The basis determinant is a unit when2 is inverted. Direct conjugation gives every displayed matrix and q-invariance. The neighboring group lemma supplies R0R1=X,R1R2=Y and their product R0R2=XY, closing the old chart source scope.
rf:lem-ring-adjoint-group|The determinant of the signed adjoint is the global determinant sign; a kernel element is scalar and then has square one. Primitive-column completion and CRT give the order, while elementary unipotents and the explicit lifts prove generation and the listed relations.
rf:lem-poly-adjoint-quotients|The image of M(v) is the free summand Av and its entries generate the unit ideal, giving equality exactly modulo mu2. Projective equality gives exactly all unit multiples. The printed quotient chain, scalar group kernel and level15 counts96/48/24 and1440/720 complete the old source statement in full.
rf:prop-ring-lines|The exact line equation gives idempotent parameters; CRT gives all of them and the transitive stabilizer. Direct intersection with the point stabilizer yields the stated involution and size, including composite N.
rf:prop-ring-planes|The plane equations give the norm torus and its anticommuting coset. The use of one global determinant sign is essential and is retained in the pairwise-intersection calculation; the stated point orbit and stabilizer sizes then follow.
rf:lem-ring-norm-count|The split/nonsplit norm count over the residue field, its smooth lifts and the separate3-power calculation prove multiplicativity and every prime-power formula. The elementary inequalities give equality only at3,5,7.
rf:ex-ring-support-levels|Substitution in the proved group, norm and support-fibre formulas gives every table entry. The level9 trivial scalar kernel with a three-element plane fibre and the level15 four idempotents check that the distinct quotient maps are not silently identified.
rf:prop-ring-farey-degree|Surjectivity of SL2 reduction and its exact prime-power orders give the full ratio, with the common global-sign quotient cancelling for levels>2. The explicit degrees15 to3=120 and8 to4=8 follow.
rf:rem-ring-stanier-degree|The cited author's Lemma2.1 and entire proof were read directly. Its proposed matrix at n15,m3 has determinant7, providing an explicit failed control. The corrected index formula is proved, while the separate coprime central-double-cover argument is read and preserved at its actual scope.
rf:lem-ring-rotation-character|The two faithful inverse eigencharacters of the geometric cyclic action give b=epsilon times the cyclotomic character. Unramified finite-etale descent makes b trivial on inertia, proving the exact global-sign containment without assuming a split rotation generator.
rf:lem-ring-wild-descent|The Eisenstein cyclotomic inertia calculation rules out all but the stated small cases. In the residual p=2,n=2m possibility, separable distinct reduced eigenvalues and Cayley-Hamilton force order m, excluding m>1. This is independently derived in the frozen proof.
rf:prop-ring-small-etale-polygons|The three displayed rotations, reflections and section lists are directly verified; determinant-one consecutive frames and unit coordinate differences give constant etale torsors over the stated bases. The square and hexagon retain the stated exceptional-characteristic cycle orders.
rf:prop-ring-finite-flat-polygons|The free rank-n algebra, coordinate units and independent basis terms1,t,t^(n-1) prove the finite-flat orbit and universal affine span. Rotation and inversion are explicit affine maps. The tame etale locus is Grothendieck78 scan48's construction; the wild single-point fibre has the stated different fibre condition.
rf:rem-ring-cycle-descent|The printed forgetful map is accompanied by the exact criterion for a cyclic generator relabelling to preserve its graph: exponent plus or minus one. This gives rational trace degrees3,4,6 and explains explicitly why the mu5 cyclic-group descent does not supply that extra graph datum.
'''

reason_map = {k:mathify(v) for k,v in (line.split('|',1) for line in REASONS.strip().splitlines())}
known_labels = {'rf:prop:klein-normalizer','rf:lem-poly-rigidity','rf:prop-poly-residue','rf:lem-period-trace','rf:prop-period-factorization','rf:lem-period-cyclotomic-reduction'}
definition_labels = {'rf:def-period-functor','rf:def-poly-weak','rf:def-ring-etale-polygon'}
known_rows = {'IV-I-05038','IV-I-05422','IV-I-05425','IV-I-05437','IV-I-05481','IV-I-05485','IV-I-05628','IV-I-05631','IV-I-05641','IV-I-05708','IV-I-05712','IV-V-00041','IV-V-00042','IV-V-00043'}
main_labels = {'rf:prop:klein-normalizer','rf:thm:six-point-reconstruction','rf:thm-period-rings','rf:thm-poly-adjoint-supports','rf:thm-poly-five','rf:thm-poly-seventyeight','rf:thm-poly-integral','rf:thm-ring-integral-descent'}

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def readtsv(path): return list(csv.DictReader(path.open(),delimiter='\t'))
def writetsv(path, rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t');w.writeheader();w.writerows(rows)

chapter=BOOK/'chapters/03_regular.tex'
text=chapter.read_text()
math_text=''.join(x for x in text.splitlines(keepends=True) if not x.lstrip().startswith('\\resultid{'))
assert sha(chapter)=='761af2175dcef72311f9c03aaefb00769b1326a97fbcd96f62ec2585a5ed1ac2'
assert hashlib.sha256(math_text.encode()).hexdigest()=='b23e82ee833d45fbd65c726c4964243f510d4366d82d3503a2ad233495dee866'
statements=json.loads((WORK/'CHAPTER_PRINTED_STATEMENTS.json').read_text())
assert len(statements)==61 and set(reason_map)=={x['label'] for x in statements}
crosswalk={x['chapter_label']:x for x in json.loads((WORK/'CHAPTER_STATEMENT_CROSSWALK.json').read_text())}
at=datetime.now(timezone.utc).isoformat()
verdicts=[]
for x in statements:
    label=x['label']; tier='a' if label in known_labels else 'd'
    status='known, cited' if label in known_labels|definition_labels else 'proved'
    origin='known construction specified as a definition' if label in definition_labels else ('known' if label in known_labels else 'refining a known result')
    statement=''.join(z for z in x['statement_tex'].splitlines(keepends=True) if not z.lstrip().startswith('\\resultid{'))
    source=crosswalk.get(label,{})
    verdicts.append(dict(label=label,number=x['number'],page=x['page'],status=status,mathematical_status=status,tier=tier,access_tier=tier,origin=origin,reason=reason_map[label],statement_sha256=hashlib.sha256(statement.encode()).hexdigest(),statement_sha256_convention='Exact formal block from final candidate with complete resultid annotation lines removed',proof_labels=';'.join(x.get('proof_labels',[])),statement_faithfulness='Whole printed statement reviewed at its declared hypotheses; source-row coverage separately audited',formal_or_ai_check='Strict same-model statement-only main reconstructions, followed by exposed proof comparison and fresh exact calculations; supporting statements checked in the complete chapter',human_expert_review='none recorded',checked_by=WHO,checked_at=at,human_source_locators=json.dumps(source.get('human_sources',[]),ensure_ascii=False),ai_contribution_locators=json.dumps(source.get('ai_contribution_sources',[]),ensure_ascii=False)))
writetsv(RECORDS/'regular_statement_verdicts.tsv',verdicts)

rows=readtsv(WORK/'CHAPTER_ROW_CANDIDATES.tsv')
assert len(rows)==143 and Counter(r['coverage'] for r in rows)=={'full':104,'partial':34,'not printed':5}
eligible=[r['row_id'] for r in rows if r['coverage']=='full']
assert known_rows <= set(eligible)
row_verdicts=[]
for r in rows:
    status=('known, cited' if r['row_id'] in known_rows else 'proved') if r['coverage']=='full' else 'undecided'
    assert r['proposed_status']==status,(r['row_id'],r['proposed_status'],status)
    row_verdicts.append(dict(row_id=r['row_id'],status=status,coverage=r['coverage'],printed_labels=r['printed_labels'],reason=r['reason'],approved=r['coverage']=='full'))
assert Counter(r['status'] for r in row_verdicts)=={'proved':90,'known, cited':14,'undecided':39}
candidate_receipt=json.loads((WORK/'CHAPTER_CANDIDATE_RECEIPT.json').read_text())
for name,h in candidate_receipt['candidate_file_hashes'].items(): assert sha(WORK/name)==h,(name,h)
assert candidate_receipt['chapter_sha256']==sha(chapter)
assert len(readtsv(WORK/'CHAPTER_OCCURRENCE_TO_PRINTED.tsv'))==622

freeze_paths=[BASE/'work_analysis/regular_figures_independent/REMAINING_MAIN_REPROOF_FROZEN.md',BASE/'work_analysis/regular_figures_independent/REMAINING_MAIN_FREEZE_RECEIPT.json',BASE/'work_analysis/regular_figures_independent/check_remaining_finite.py',BASE/'work_analysis/regular_figures_independent/remaining_finite_certificate.json',BASE/'work_analysis/integral_models_independent/REPROOF_FROZEN.md',BASE/'work_analysis/integral_models_independent/check_nine_models.py',BASE/'work_analysis/integral_models_independent/independent_certificate.json']
receipt=dict(approved_for_admission=True,checked_by=WHO,checked_at=at,chapter='TOME_IV/chapters/03_regular.tex',chapter_sha256=sha(chapter),mathematical_text_sha256=hashlib.sha256(math_text.encode()).hexdigest(),mathematical_text_hash_convention='UTF-8 chapter with only complete lines whose lstrip starts with \\resultid{ removed; all other bytes retained',eligible_inventory_row_ids=eligible,eligible_row_statuses={r['row_id']:r['status'] for r in row_verdicts if r['approved']},held_inventory_row_ids=[r['row_id'] for r in row_verdicts if not r['approved']],eligible_count=104,eligible_status_counts={'proved':90,'known, cited':14},held_count=39,candidate_count=143,source_occurrence_count=622,printed_formal_statement_count=61,printed_tier_counts=dict(Counter(x['tier'] for x in verdicts)),printed_status_counts=dict(Counter(x['status'] for x in verdicts)),verdict_table=verdicts,row_verdicts=row_verdicts,verdict_table_sha256=sha(RECORDS/'regular_statement_verdicts.tsv'),candidate_receipt_sha256=sha(WORK/'CHAPTER_CANDIDATE_RECEIPT.json'),candidate_file_hashes=candidate_receipt['candidate_file_hashes'],gates={'0':'passed for the exact61 printed blocks, with human-source access and external AI contribution distinguished','3':'passed with strict independent main reconstructions and explicit failed controls; no formal or different-model verification claimed','5':'passed with bounded direct primary-source comparisons and recorded whole-statement searches; no priority assertion'},strict_freezes={str(p.relative_to(BASE)):sha(p) for p in freeze_paths},post_exposure_certificate={'path':'TOME_IV/records/regular_review_certificate.json','sha256':sha(RECORDS/'regular_review_certificate.json'),'code_sha256':sha(BOOK/'code/check_regular_review.py')},root_source_receipt={'path':'TOME_IV/records/sources/regular_root_sources.json','sha256':sha(RECORDS/'sources/regular_root_sources.json'),'scope':'Root actual reads retained as root reads, not relabelled as independent-reviewer reads'},scope_repairs=['IV-I-05428: explicit projective quotient, scalar group kernel and15-level counts','IV-I-05738/05736/05740/05732: full m>=1 range and direct rank-one proof','IV-I-05426: adjacent group lemma closes old matrix-product clause'],exposure='Integral-model statement-first proof frozen23:06:19UTC, then comparison23:09:39UTC. Remaining main statement-only derivation frozen00:01:47UTC before opening Chapter3 proofs. All chapter, source and row comparisons in this receipt occur after those freezes. Same model, separate worker; no human expert review or new Lean execution claimed.',historical_checks='Source checks remain historical records. Current approval applies only to the exact printed scopes and104 listed rows. All39 partial/unprinted rows remain undecided.',audit_document='TOME_IV/records/GATES_REGULAR.md')
receipt['scope_repairs']=[mathify(s) for s in receipt['scope_repairs']]
receipt['inventory_context_review']={'path':'TOME_IV/records/REGULAR_CONTEXT_REVIEW_RECEIPT.json','sha256':sha(RECORDS/'REGULAR_CONTEXT_REVIEW_RECEIPT.json'),'approved':True}
receipt['formatting_addendum']={'preserved_first_receipt':'TOME_IV/records/REGULAR_AUDIT_RECEIPT_PRE_FORMAT_20261211T002910.json','changes':'Definition access tiers corrected to permitted tier(d), with known,cited status unchanged; new mathematical review prose rendered in LaTeX. No mathematical verdict or eligible row changed.'}
(RECORDS/'REGULAR_AUDIT_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:receipt[k] for k in ['approved_for_admission','chapter_sha256','mathematical_text_sha256','eligible_count','eligible_status_counts','held_count','printed_tier_counts','printed_status_counts']},indent=2))
