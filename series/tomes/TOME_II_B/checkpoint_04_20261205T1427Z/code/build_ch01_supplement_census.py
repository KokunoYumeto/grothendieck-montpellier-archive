"""Rebuild the Chapter 1 scope census from the supplied source extraction.

These are manually adjudicated placement/source-credit decisions, not a proof
checker. Re-running after mathematical edits requires renewed human/agent review.
The script does not mutate the master inventory or any chapter. Input layout:
TOME_II_B/ and source/ are siblings. External originals stay outside the package.
"""
from pathlib import Path
import csv, json, re, hashlib, collections

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'TOME_II_B/records'
SRC = ROOT / 'source'

def read_tsv(p):
    with p.open(newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))

def write_tsv(name, rows, fields=None):
    fields = fields or list(rows[0])
    with (OUT/name).open('w', newline='') as f:
        w=csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

index=read_tsv(SRC/'index/ENTRIES_TOME.tsv')
idx={f'IDX-{i:05d}':r for i,r in enumerate(index,1)}
by_eid=collections.defaultdict(list)
for rid,r in idx.items(): by_eid[r['eid']].append(rid)
inventory=read_tsv(ROOT/'TOME_II_B/INVENTORY.tsv')
inv_by_source={r['source_id']:r for r in inventory}
placement=read_tsv(OUT/'CH01_INDEX_PLACEMENT_CANDIDATES.tsv')
placed={r['row_id']:r for r in placement}
ideas=[]
for p in sorted((SRC/'draft').rglob('IDEAS.tsv')):
    for line,r in enumerate(read_tsv(p),2):
        ideas.append(dict(path=str(p.relative_to(ROOT)),line=line,**r))
snapshot=ROOT/'TOME_II_B/chapters/01_correspondences.tex'
snaptext=snapshot.read_text()

def val(t,key):
    m=re.search(r'"'+re.escape(key)+r'"\s*:\s*"((?:[^"\\]|\\.)*)"', t)
    return json.loads('"'+m.group(1)+'"') if m else ''

def statement(r):
    t=r['text']
    return val(t,'statement') or val(t,'as_he_states') or t

fields=['decision_id','occurrence_type','source_id','inventory_rows','source_file','source_lines','exact_statement','cotes_scans','candidate138','target_destination','printed_labels','disposition','missing_clause_or_limit','reason','source_reading_status']
decisions=[]
def add(d):
    decisions.append({k:d.get(k,'') for k in fields})

# Each IDEA occurrence is retained. The judgments below concern mathematical
# scope, not an assertion that the underlying proof has been freshly rechecked.
idea_map={
 'IIB-C01':('Chapter 1','prop:correspondence-category; prop:abstract-kernel-category; prop:abstract-kernel-graphs-tensor; prop:abstract-graded-kernel-signs; cor:graph-variance','covered in snapshot','', 'The chapter gives the kernel composition, diagonal unit, graph functoriality and forward-graph dimension shift; its abstract axioms name the exchange and projection identities.'),
 'IIB-C02':('Chapter 1','prop:abstract-stable-kernel-families; prop:abstract-minimal-generators-with-units; thm:seed-extension; prop:cycle-class-generation; prop:epsilon-monoid-kernel-calculus; ex:odd-trace-kernel-obstruction; sec:unfinished-bivariant-monoids','covered with explicit unresolved-source qualification','The central-epsilon formulation supplies odd components with EVEN pushforward shifts. The unchanged odd-trace package is disproved by the printed exterior-algebra counterexample; a universal nonperfect odd-shift monoid theory and a uniquely intended recovery of omitted source axioms are not claimed.','Graph/external/action closure, transpose signs, disjoint-variable seed multiplication and additive generation are present; the point example and 2xy polarization calculation address the monoid and odd-seed cautions. GRADED_MONOID_EPSILON_INDEX_UPDATE.tsv and ODD_SHIFT_TRACE_INDEX_UPDATE.tsv distinguish the sufficient even-shift theorem from the actual failure of unchanged odd-trace convolution.'),
 'IIB-C03':('Chapter 1','prop:trace-adjoint; lem:homogeneous-trace-adjoint; prop:ordinary-tensor-trace; prop:gauge-isomorphism; ex:cartesian-trace-exchange','covered in snapshot','', 'Perfect and nonperfect trace-dual scope, homogeneous degrees, projection signs, ordinary product-trace tensor sign, the four-trace square and the gauge isomorphism are each printed.'),
 'IIB-C04':('Chapter 1','prop:finite-set-reconstruction; thm:special-bivariant-equivalence; known:hua-special-target; prop:coordinate-closure; prop:coordinate-kernel-converse; ex:dual-number-kernels; ex:partition-singleton; cor:partition-diagonal-not-tensor; ex:nonfaithful-cycle-realization','covered in snapshot','Hua’s stronger ungraded special-target/arbitrary-source statement is credited separately, and the unspecified genuinely degenerate diagonal axioms remain a formulation problem.','The finite-set construction, coordinate criterion, distinction from mu-delta=1, dual-number matrix and singleton counterexample are all explicit; faithfulness of an operator realization is not assumed. The added partition-diagonal corollary identifies the precise tensor-image obstruction.'),
 'IIB-C17':('Chapter 1','eq:abelian-exterior; prop:abelian-exterior-push; prop:abelian-image-recognition; prop:dual-abelian-pairing-twists; known:dual-abelian-functor; eq:mixed-divisors; ex:point-pontryagin; known:singular-cycle-class; prop:cycle-map-compatibility','covered in snapshot','','The Tate exterior description, lattice counterexample, isogeny scalars, self-dual divisor map and normalized mixed Poincare construction are present. The updated text now prints [a]*[b]=[a+b] and its residue-field-degree-one proof, the contravariant dual functor, and the separately sourced rational singular-cycle construction.'),
 'IIB-C17-SGA4':('Chapter 1','known:cech-comparison; known:relative-acyclicity; known:module-cohomology; known:direct-image-acyclicity; prop:site-acyclicity-full; prop:site-functor-acyclicity-full; ex:site-relative-acyclicity','covered in snapshot','', 'The source-site cofinality and represented-intersection hypotheses now appear in the full bridge; the C2-generator and flasque noninjective Z examples distinguish the three acyclicity notions.'),
 'IIB-C07':('Chapter 2: equivalence relations and intersection examples','','routed; not covered by Chapter 1','The class Theta=Delta-E×0-0×E and the zero-section normal-bundle family still need their own treatment.','The printed Chapter 1 class F1-F2 is a different divisor; its square -2 does not settle the IDEA’s diagonal-normalized class or its moving zero-section calculation.'),
 'IIB-C13':('Chapter 2: Picard–Albanese actions','','routed; not covered by Chapter 1','All four actions, numerical dependence, Albanese-kernel preservation and the acted-on duality sign remain later obligations.','A mixed NS quotient between abelian varieties does not construct all integral Picard–Albanese actions for general smooth projective varieties.'),
 'IIB-C14':('Chapter 4: degree-one inverse Lefschetz; Chapter 2 for Picard–Albanese prerequisites','','routed; not covered by Chapter 1','Mixed ample degree-one Lefschetz, both rational inverses and the exact exponent denominator are separate assertions.','The exterior description of an already given abelian homomorphism does not supply the required geometric inverse correspondence.'),
 'IIB-C16':('Chapter 2: integral Picard–Albanese comparison','','routed; not covered by Chapter 1','Finite Kummer limits, the NS-dual defect and the pro-l fundamental-group extension are not in the abelian-only exterior theorem.','The IDEA concerns the Albanese of a general variety and its integral defects; Milne’s torsionfree theorem for abelian varieties alone cannot absorb it.'),
 'IIB-C15':('Chapter 8: integral Hodge and Jacobian projectors','','routed; structural crosslink only','All first-projector, balanced-Chern, Jacobian-retraction and universal-cycle questions remain at their recorded integral scope.','The IDEA itself says cote11/051,053,055,057 are placement crosslinks only; the mathematical projectors are separate from formal additive-envelope object idempotents.'),
 'B-JP:construction-restrictions':('Chapter 8: integral Hodge and Jacobian projectors','','routed; structural crosslink only','Proper-support/divisor-product subgroups and both semihomogeneous Chern obstructions remain later obligations.','Coordinate closure in Chapter 1 gives no integral representability or Chern-class obstruction theorem; this occurrence uses cote11 only as a structural-cycle crosslink.'),
 'IIB-C23':('Chapter 4: Lefschetz operators and degree projectors','','routed; not covered by Chapter 1','Two cutoffs, actual degree projectors, primitive projectors and string projectors require the Lefschetz algebra argument.','The corner e_Y End(X⊕Y)e_X uses formal object idempotents, whereas this IDEA requires degree idempotents inside a specified homogeneous correspondence subring.'),
 'C-FOUR-01':('Chapter 9: Fourier kernels','','routed; not covered by Chapter 1','Derived convolution, biextension coherence and relative base-change hypotheses remain separate.','The normalized Poincare universal property cited for mixed divisors is only one prerequisite for the derived character-kernel monoidal construction.'),
 'C-FOUR-02':('Chapter 9: Fourier inversion','','routed; not covered by Chapter 1','Reduced support, regular-local acyclicity and the Koszul-duality inversion calculation are not proved here.','The Chapter 1 trace formalism does not establish a derived Poincare direct-image theorem on nonreduced parameters.'),
 'C-FOUR-03':('Chapter 9: Fourier polarizations','','routed; not covered by Chapter 1','Determinant line sign, Picard-component torsor map and transform index concentration remain distinct.','The self-duality of phi_L and the sign of c1(L) are different statements from the determinant of a Fourier-transformed line bundle.'),
 'C-FOUR-04':('Chapter 9: Chow Fourier transform; explicit Chapter 1 determinant crosslink','','routed; determinant clause not covered by Chapter 1','In particular the final 14/078 diagram det(e)=Tr_A⊗Tr_Adual with target Q_l(-2g) and its graded-evaluation sign are absent from Chapter 1.','The two products and opposite Tate twists are preliminary inputs only. The IDEA also requires GRR base factors, weight decomposition, inversion, Todd cancellation, determinant orientation, projectors and integral-factorial qualifications.'),
 'IIB-CH01':('Chapter 3: Chow relations on powers','','routed; not covered by E4 example','Low-factor tables, generator counts and the P1 dependence Delta12=omega1+omega2 are later statements.','This IDEA defines the general point-and-partial-diagonal ring and corrects a false universal basis reading; the fixed odd-seed example proves neither its tables nor its cohomological realization kernels.'),
 'IIB-CH02':('Chapter 3: Chow relations on powers','','routed; not covered by E4 example','The pointed-partition graph rule, all coordinate operations and the two extra Chow identities must be printed in Chapter 3.','The E4 decorated calculation was built for one seed-stability counterexample; it is not the universal connected graph/Euler rule, arbitrary join-of-partitions theorem or geometric excess calculation.'),
 'IIB-CH03':('Chapter 3: finite Chow relation tests','','routed; not covered by E4 example','Full cohomological contraction matrices and the finite super-orbit criterion retain all their coefficient and motivic hypotheses.','A single fixed-power exterior-algebra calculation cannot stand for every realization kernel or for a finite all-power Chow test.'),
 'IIB-CH04':('Chapter 3: effective power bounds','','routed; not covered by E4 example','The controlled-sequence, Groebner, supermatrix and coefficient-presentation steps remain unchecked here.','The enormous effective arity bound is a distinct source theorem with an input-data qualification; no claim about deciding rational equivalence follows from the Chapter 1 example.'),
 'B-CG:pairing-relations':('Chapter 3: curve and surface matching relations','','routed; not covered by Chapter 1','Orthogonal determinant relations, odd all-plus matching relations and rank formulas require their own proofs.','The Frobenius reconstruction supplies the ambient algebraic setting but not the complete invariant-theoretic relation ideal or its dimensions.'),
 'B-CG:abelian-marks':('Chapter 3: allowable marks on abelian varieties','','routed; not covered by Chapter 1','Distinguished cycles, group-like zero-cycles and finite Fourier-log classification remain later obligations.','The two algebra products in Chapter 1 do not classify degree-one Chow marks or prove all-power Chow injectivity.'),
 'B-CG:curve-criterion':('Chapter 3: modified diagonals of curves','','routed; not covered by Chapter 1','The seven-term criterion, canonical contractions, matching relations and Weierstrass argument remain separate.','No Chapter 1 proposition states the curve all-power Chow equivalence or determines the permitted canonical marking.'),
 'B-CG:products-and-parity':('Chapter 3: product stability and narrow parity obstruction','','routed; not covered by Chapter 1','Rational Betti product stability and the E×P1 generated-category counterexample are later results.','The Chapter 1 E4 odd-seed obstruction and its unfinished graded-monoid discussion concern different categories and do not prove this parity nonmembership statement.'),
 'B-CG:Fermat-failure':('Chapter 3: explicit failure of Chow lifting','','routed; not covered by Chapter 1','Bloch’s non-torsion Ceresa input and the arithmetic character computation require separate primary checks.','A nonfaithful degree-zero divisor on an elliptic curve does not establish the specified Fermat modified-diagonal counterexample.'),
 'B-SK:regular-surface':('Chapter 3: regular-surface Chow tests','','routed; not covered by Chapter 1','Gamma3=0, the dimension determinant and Kimura finite-dimensionality must remain distinct.','The finite-set Frobenius category is not an all-power Chow injectivity theorem for regular surfaces.'),
 'B-SK:canonical-K3-mark':('Chapter 3: Beauville–Voisin mark','','routed; not covered by Chapter 1','The rational-curve mark, elliptic two-factor formulas and relative small-diagonal proof remain later obligations.','The E4 example has no K3 geometry and cannot substitute for the relative geometric proof or its residual vertical term.'),
 'B-SK:K3-dimension':('Chapter 3: K3 determinant gate','','routed; not covered by Chapter 1','The narrow 46-factor determinant, divisor-enlarged 44-factor test and unconditional stable ranges require separate statements.','Removing Tate summands and comparing two different tautological rings are not consequences recorded in the abstract correspondence chapter.'),
 'B-SK:geometric-splittings':('Chapter 3: actual Chow retractions','','routed; not covered by Chapter 1','The claimed geometric retractions and determinant consequences remain to be checked as Chow statements.','A formal categorical retraction or a cohomological kernel identity does not supply the actual algebraic cycles requested in this IDEA.'),
 'B-SK:integral-incidence':('Chapter 3: Hilbert-square incidence','','routed; not covered by Chapter 1','The 2N modified-diagonal torsion bound and Pell/Mukai computation remain separate.','Rational Frobenius identities do not determine the integral incidence coefficient or imply finite-dimensionality.'),
 'B-SK:Hilbert-cube':('Chapter 3: Hilbert-cube Chow retractions','','routed; not covered by Chapter 1','The normalized semismall incidences and corrected excess coefficients need their own verification.','Coordinate base change in an axiomatic system does not prove the specific Hilbert-cube excess-intersection computation.'),
 'B-SK:conditional-KS':('Chapter 3: conditional Kuga–Satake construction; later Hodge crosslink','','routed; conditional status retained','Every algebraicity and specialization premise must be stated when this conditional result is developed.','The Chapter 1 abstract kernel axioms do not manufacture the full Clifford correspondence from a conjectural algebraic input.'),
 'B-SK:pg-zero-Quot':('Chapter 3: proposed regular-surface Quot route','','routed; proposed status retained','Two-output universality and coefficient nonvanishing are proposed obligations, not established here.','No source statement is upgraded from a proposed localization route merely because the same point-and-diagonal vocabulary occurs in Chapter 1.'),
}

selected_ideas=[]
for x in ideas:
    if x['id'] not in idea_map: continue
    target,labels,status,gap,why=idea_map[x['id']]
    sid=f"{x['path'].removeprefix('source/')}:{x['line']}:{x['id']}"
    inv=inv_by_source.get(sid)
    loc=f"{x['path']}:{x['line']}"
    duplicates=[z for z in ideas if z['id']==x['id'] and all(z[k]==x[k] for k in ['cotes_scans','section','what_the_reader_learns','example_and_what_it_computes'])]
    role='Collection-level occurrence' if x['path'].count('/')==3 else 'Unit-level occurrence'
    if '/202612' in x['path']: role='Historical unit occurrence'
    dupnote=f" {role} at {loc} is retained separately from {len(duplicates)-1} other exact content occurrence(s)."
    add(dict(decision_id='DEC-'+(inv['row_id'] if inv else hashlib.sha256(sid.encode()).hexdigest()[:16]),occurrence_type='IDEA occurrence',source_id=x['id'],inventory_rows=inv['row_id'] if inv else 'UNRESOLVED INVENTORY JOIN',source_file=x['path'],source_lines=str(x['line']),exact_statement=x['what_the_reader_learns']+'\nExample recorded: '+x['example_and_what_it_computes'],cotes_scans=x['cotes_scans'],candidate138='not an index row',target_destination=target,printed_labels=labels,disposition=status,missing_clause_or_limit=gap,reason=why+dupnote,source_reading_status='Exact IDEA statement and example read; semantic placement against frozen chapter; not an independent proof certification'))
    selected_ideas.append(x)

# All seventeen source-unit result records receive an individual decision. These
# are source occurrences, not seventeen newly discovered mathematical theorems.
ledger=SRC/'draft/HEXAGON_SERIES_II_MOTIVES_2_checkpoint_26_20261205T1021Z/work/book/b_correspondences/RESULTS_CITED.tsv'
ledgerrows=read_tsv(ledger)
ledger_notes={
 'B-COR:category':('prop:correspondence-category','Known correspondence theorem; retain exact Stacks attribution and its own literature row.'),
 'B-COR:trace-adjoint':('prop:trace-adjoint; lem:homogeneous-trace-adjoint','The finite-projective coefficient-ring statement is proved in the chapter; the source classical field version is not silently identified with that extension.'),
 'B-COR:exchange-scope':('ex:cartesian-trace-exchange','The four scalar traces explicitly witness failure of an unjustified abstract exchange assertion.'),
 'B-COR:finite-set-reconstruction':('prop:finite-set-reconstruction; thm:special-bivariant-equivalence','External-product isomorphisms, empty-object normalization, perfectness and compatible traces are stated; arbitrary nonspecial systems are excluded.'),
 'B-COR:partition-scope':('ex:partition-singleton','The partition-indexed example has the specified singleton value while a two-factor value differs; it is not the separate Hua constant-system example.'),
 'B-COR:stable-subtheories':('prop:abstract-stable-kernel-families; prop:cycle-class-generation','The full formerly pending composite is now printed: graph/external/action equivalence plus additive cycle generation under resolutions. The master row’s pending placement is stale bookkeeping.'),
 'B-COR:cech-comparison':('known:cech-comparison','The limit over covering sieves, low-degree edge range and higher actual-presheaf vanishing hypothesis are retained.'),
 'B-COR:acyclicity':('known:relative-acyclicity; prop:site-acyclicity-full','The full site criterion is now explicit, and the all-topos intrinsic criterion is kept separate.'),
 'B-COR:module-cohomology':('known:module-cohomology','The claim is equality of derived cohomology; preservation of injective objects by forgetting modules is expressly not inferred.'),
 'B-COR:acyclic-direct-image':('known:direct-image-acyclicity; prop:site-functor-acyclicity-full','Generator-compatible geometric direct image and the source-cover/cofinal nerve theorem are treated as different formulations with a proved bridge.'),
 'B-COR:abelian-exterior':('eq:abelian-exterior','The printed separably closed hypothesis is supported by Milne I.12.1 and improves the unnecessarily algebraically closed inherited row; l remains invertible.'),
 'B-COR:abelian-push':('prop:abelian-exterior-push','The complementary exterior exponent is 2g-i with a common twist -g; source fixed 2g-1 is confined to degree one.'),
 'B-COR:tate-faithfulness':('known:tate-injectivity','Only injectivity of Hom tensor Z_l into Tate-module Hom is invoked; no general surjectivity is credited.'),
 'B-COR:rational-image-scope':('prop:abelian-image-recognition','The rational image subspace is recovered while two explicit diagonal isogenies retain distinct integral lattices.'),
 'B-COR:mixed-divisors':('eq:mixed-divisors','The quotient is a short proved consequence of Poincare universality, rigidity and Pic0 behavior; no unlocated printed mixed-quotient theorem is fabricated.'),
 'B-COR:seed-extension':('thm:seed-extension; prop:oddseed-kernel-left-sign; ex:oddseed-coordinate-counterexample','Kernel-span minimality and multiplicative closure retain parity hypotheses; the odd-seed counterexample prevents overstatement.'),
 'B-COR:finite-structural-closure':('prop:coordinate-closure; prop:coordinate-kernel-converse','Both elementary-coordinate closure and the converse kernel criterion for linear subspaces are now explicit.'),
}
for n,r in enumerate(ledgerrows,2):
    sid=r.get('id',r.get('identifier',''))
    if not sid:
        sid=next(v for v in r.values() if v.startswith('B-COR:'))
    target,why=ledger_notes[sid]
    inv=inv_by_source[sid]
    add(dict(decision_id='DEC-'+inv['row_id'],occurrence_type='source result ledger',source_id=sid,inventory_rows=inv['row_id'],source_file=str(ledger.relative_to(ROOT)),source_lines=str(n),exact_statement=inv['statement'],cotes_scans='Source-unit RESULT_CITED record',candidate138='not an index row',target_destination='Chapter 1',printed_labels=target,disposition='statement placed; retain proof/source-review distinctions',missing_clause_or_limit='',reason=why,source_reading_status='Complete source ledger statement read; exact chapter scope compared'))

supplement_specs={
 'IDX-00005':('Chapter 3: low-factor tautological relations','','routed source correction','The ambient space of the diagonal must be X×X; no independent inspection of the historical ink is claimed in this census.','This is the explicit ambient-space correction in the two-factor diagonal table, not a Chapter 1 seed-stability assertion.'),
 'IDX-00006':('Chapter 3: low-factor tautological relations','','routed source correction','The two-factor table has y1y2, not a nonexistent third-factor y3.','This separate recorded correction concerns the low-factor tautological table and is retained independently from its later source-item aliases.'),
 'IDX-02643':('Chapter 1','known:additive-envelope-corners','covered supplement','The formal finite additive envelope is now constructed; no claim that the original geometric objects already form an additive category.','The lower-left matrix corner and compatible three-object block product are printed; object idempotents are not degree projectors.'),
 'IDX-02990':('Chapter 1','known:additive-envelope-corners','covered atomic alias','The distinction from cote16 degree projectors remains necessary.','This atomic row states the same additive-envelope corner identification as SA05-1007; it is retained individually rather than deleted by content deduplication.'),
 'IDX-02206':('Chapter 1 known-input scope; Chapter 2 equivalence definition','known:singular-cycle-class; prop:cycle-map-compatibility','construction/compatibility placed; equivalence definition routed','The root-opened SGA4half IV2.2.6/2.2.8/2.2.10 and Milne LEC23.1/23.4 support the rational Q_l construction and compatibility. Milne omits the long comparison proof; no full proof audit or integral all-prime conclusion is claimed.','The record expressly separates construction from rational-equivalence/product compatibilities and from realization independence. The printed standard-theorem paragraph supplies the construction source, with the homological-equivalence definition reserved for Chapter2.'),
 'IDX-02694':('Chapter 1 rational construction/compatibility; Chapter 2 chosen-equivalence definition','known:singular-cycle-class; prop:cycle-map-compatibility','recovered exact-ID editorial scope; construction placed; definition routed','source/volumes/VOL_III_A_MOTIVES/INVENTORY.tsv:949 has the exact E:DOSSIER_MOTIFS:SA05-1059 lead: rational cycle class by trace adjointness to restriction, rational-equivalence independence, multiplicativity, and cohomological equivalence as its kernel, cote12/100. The original items.json body remains absent.','This is an exact-ID editorial witness, not scope inferred from neighboring atoms. The rational construction and compatibility have the cited Chapter1 destination; the chosen-realization kernel definition remains in Chapter2. Retain the original literal index fragment and the weaker recovery grade.'),
 'IDX-02982':('Chapter 1 known cycle-map input','known:singular-cycle-class','known construction and trace characterization placed','Root opened SGA4half IV2.2.6 p141,2.2.8 p142,2.2.10 p143,2.3.1–2.3.2 pp144–145 and Milne LEC Lemma23.1 pp138–139/construction p139. The class uses supports/semipurity, not ordinary Poincare duality on singular Z.','The printed primary-backed paragraph resolves the construction bridge for smooth proper purely dimensional X over an algebraically closed field, with l invertible and rational Q_l coefficients; the historical sheet author remains unidentified.'),
 'IDX-02983':('Chapter 1 known cycle-map input','known:singular-cycle-class; prop:cycle-map-compatibility','axiomatic and rational-etale known statements placed','Root opened SGA4half IV2.3.8 p148 with proof149–150, Remarks2.3.9–2.3.10 p150, and Milne LEC Theorem23.4 p142. Milne explicitly omits its long comparison proof and flags a notation issue; the SGA chapter introduction excludes direct-push compatibility from its own scope.','Keep rational-equivalence/product compatibility separate from trace-dual uniqueness. SGA’s stronger algebraic-equivalence invariance is credited explicitly; the particular-realization source is additional to the abstract Weil axioms, with no integral all-prime Chern argument inferred.'),
 'IDX-02985':('Chapter 2: equivalence relations','','routed; not a missing Chapter 1 theorem','Chosen-theory homological equivalence and the boundary with numerical equivalence/l-independence must be stated in Chapter 2.','The source explicitly supplies a definition relative to a realization and does not prove standard conjecture D.'),
}
for rid,(target,labels,status,gap,why) in supplement_specs.items():
    r=idx[rid]
    add(dict(decision_id='DEC-'+rid,occurrence_type='index supplement',source_id=r['eid'],inventory_rows=rid,source_file='source/index/ENTRIES_TOME.tsv',source_lines=str(int(rid[4:])+1),exact_statement=statement(r),cotes_scans='See exact source record; cote11 additive envelope or cote12/100',candidate138='no',target_destination=target,printed_labels=labels,disposition=status,missing_clause_or_limit=gap,reason=why,source_reading_status='Exact available indexed statement read; original absent bodies not reconstructed'))
    if rid == 'IDX-02694':
        decisions[-1]['source_reading_status'] = 'Literal indexed stub and exact-ID alternate editorial lead at source/volumes/VOL_III_A_MOTIVES/INVENTORY.tsv:949 both opened; original item body not recovered'

older_chow={
 'IDX-05526':'The older scope record separates pure-even, parity-assisted and later unconditional constructions; each version retains its actual hypotheses and none decides Chow vanishing.',
 'IDX-05527':'The pure-even criterion uses Lambda^(d+1)h(X), which is a distinct finite presentation from the later scalar-form criterion; no automatic theorem-identity merge is made.',
 'IDX-05529':'The finite-field algebraicity of parity is a known Katz–Messing input with exact realization hypotheses, not a consequence of the Chapter 1 bivariant axioms.',
 'IDX-05531':'This older criterion assumes an external algebraic parity lift and uses the minimal rectangular Young relation; that assumption is part of this source occurrence.',
 'IDX-05533':'The later unconditional finite criterion leaves the actual universal Chow vanishing and the K3 determinant open; finite generation is not their proof.',
 'IDX-05534':'The arbitrary-Weil-field version distinguishes rational relations from scalar extension and finite existence from effective coefficient access.',
 'IDX-05563':'The parity-assisted minimal rectangle/Kimura equivalence and its Del Padrone–Mazza input are a separate additional claim; no full supercategory semisimplicity is inferred.',
}
for rid,why in older_chow.items():
    r=idx[rid]
    add(dict(decision_id='DEC-'+rid,occurrence_type='additional historical Chow statement',source_id=r['eid'],inventory_rows=rid,source_file='source/index/ENTRIES_TOME.tsv',source_lines=str(int(rid[4:])+1),exact_statement=r['text'],cotes_scans='cote11/051–057; RESEARCH_SA05 PartC.1',candidate138='no',target_destination='Chapter 3: Chow relations and finite criteria',printed_labels='',disposition='routed; source version retained; not admitted',missing_clause_or_limit='Statement read in full from supplied index; proof and primary-source dependencies require the Chapter 3 gate. A stronger canonical theorem does not automatically erase this occurrence.',reason=why,source_reading_status='Exact available statement/scope record read; no new proof certification'))

# Individual canonical statement destinations, including aliases in the index.
# No Chapter 3 result is marked proved in the current run by this routing.
canonical=read_tsv(OUT/'INVENTORY_STATEMENT_CANDIDATES.tsv')
chow=[x for x in canonical if '/chow_relations/' in x['source_file']]
canonical_scope={
 'thm-chow-finite-unconditional-criterion':'The finite list of motivic form identities, Young symmetrizer and coefficient-data qualification are far beyond Chapter 1 seed closure.',
 'cor-chow-finite-power-cutoff':'The existence of a single detecting power and the precise maximum B require the all-power criterion, not a finite-set reconstruction theorem.',
 'thm-chow-uniform-arity-bound':'A uniform total computable integer depends on a rational cohomology table; its arithmetic bound and Chow-decision limitation remain pending review.',
 'def-chow-def-pointed':'Pointed partitions of {0,...,k}, the distinguished block and d(P) define the general tautological ring; they are not the E4 seed-specific diagrams.',
 'prop-chow-graph-rule':'Every connected unmarked component contributes a diagonal, chi times points or zero according to cycle rank; the pinned component has the separate tree rule.',
 'prop-chow-matrix-presentation':'All realization-dependent relations are the kernel of the full contraction matrix, not merely the graph multiplication identities.',
 'prop-chow-modified-diagonal':'The seven-term class has cohomological degree 4n and vanishes exactly when all positive triple trace products vanish; it is not a universal relation generator.',
 'lem-chow-covariant-polynomial-lifting':'Exact equivariant lifting in a polynomial supermodule is a separate representation-theoretic input to the finite criterion.',
 'lem-chow-recursive-elimination-bound':'The controlled-sequence tree, terminating length and Groebner degree bound need their own verification before use.',
 'rem-chow-uniform-arity-scope':'Finite existence for arbitrary Weil fields differs from effective construction with a rational table or a presented coefficient algebra.',
 'prop-chow-pair-ranks':'Matching relations and Young-tableau rank formulas are general curve/surface assertions, not a single exterior-algebra example.',
 'prop-chow-other-dimensions':'The exact integer matrices for projective spaces and abelian varieties calculate all (k,d), a distinct dimension algorithm.',
 'prop-chow-chow-positive':'All-power Chow lifting for abelian origins and hyperelliptic Weierstrass points requires geometric known inputs not used in Chapter 1.',
 'prop-chow-abelian-point-classification':'The equivalence of all-power lifting, group-like zero-cycles and actual point classes modulo torsion is a separate theorem.',
 'prop-chow-curve-chow-criterion':'The all-power curve criterion and the canonical degree-one mark are not consequences stated in the abstract kernel chapter.',
 'prop-chow-surface-chow-criterion':'The regular-surface criterion has both a modified diagonal and a finite-dimensionality condition; no universal vanishing is admitted.',
 'prop-chow-product-parity':'Product stability uses rational Betti cohomology, while E×P1 disproves membership of parity in a narrow diagram category.',
 'ex-chow-fermat-counterexample':'The explicit quartic requires the non-torsion Ceresa input and is separate from the elementary nonfaithful elliptic divisor.',
 'thm-chow-quotient-albanese':'A free finite quotient A/G and torsion translations are essential setup; the conclusion is a set-theoretic section of a rational Albanese torsor, not an additive splitting.',
 'prop-chow-k3-gate':'The 46-factor determinant is equivalent to finite-dimensionality; the general K3 vanishing is not treated as established.',
 'cor-chow-k3-transcendental-gate':'Removing algebraic Tate summands changes both the permitted ring and the factor count; it cannot be folded into the narrow-ring theorem.',
 'cor-chow-k3-stable-range':'The unconditional narrow-ring bound k≤45 and min(d,k-d)≤22 is a separate range statement, not the full K3 conjecture.',
 'def-chow-bivariant-def':'This one definition belongs to Chapter 1; its empty-set normalization, even-top grading and exact product squares are already printed.',
 'thm-chow-bivariant-equivalence':'This one equivalence belongs to Chapter 1; current coverage is reviewed by the separate 138-row placements and does not settle tautological Chow relations.',
 'lem-chow-super-projective-tensors':'Projective-injective supermodules and terminating rational constructions are separate inputs; no semisimplicity of the full supercategory is silently assumed.',
}
for x in chow:
    lab=x['source_label']
    aliases=set()
    for rid,r in idx.items():
        if r['eid'].endswith(':'+lab) or (x['mapped_eids'] and r['eid'] in x['mapped_eids'].split(';')):
            aliases.add(rid)
    for e in [z.strip() for z in re.split(r'[;,]',x['mapped_eids']) if z.strip()]: aliases.update(by_eid.get(e,[]))
    invrow=x['inventory_row']
    if invrow: aliases.add(invrow)
    first=lab in {'def-chow-bivariant-def','thm-chow-bivariant-equivalence'}
    context=''
    if lab=='thm-chow-quotient-albanese':context='Setup (source lines1019–1031): A/k abelian over an algebraically closed field; a finite group G acts freely on its variety, f:A→X=A/G is finite etale; torsion translation means g(a)-a is torsion for every g. Alb^1(X)_Q is the rational degree-one Albanese torsor.\n'
    add(dict(decision_id='DEC-CANON-'+x['candidate_id'],occurrence_type='canonical paper statement',source_id=lab,inventory_rows='; '.join(sorted(aliases)),source_file='source/'+x['source_file'].removeprefix('source/'),source_lines=x['source_line'],exact_statement=context+x['statement'],cotes_scans='cote11/051–057; bivariant appendix cote11/038–048 where indicated',candidate138='some aliases' if any(z in placed for z in aliases) else 'no',target_destination='Chapter 1' if first else 'Chapter 3: Chow relations, geometric families, surfaces and K3',printed_labels=('def:special-bivariant-system' if lab=='def-chow-bivariant-def' else 'thm:special-bivariant-equivalence') if first else '',disposition='source occurrence mapped to existing Chapter 1 review' if first else 'routed only; not re-proved or admitted',missing_clause_or_limit='' if first else 'The source statement and needed setup were read; its proof and primary dependencies remain subject to the later chapter gate.',reason=canonical_scope[lab],source_reading_status='Exact canonical statement read; setup read where needed; no statement-first proof claim'))

# The general Hua rule is decomposed into its stated parts; the single index
# finding remains one provenance row and is not mistaken for one atomic theorem.
hua=ROOT/'tmp_sources/hua11_b59e1c7.tex'
hua_sha=sha(hua) if hua.exists() else '367c0822428db37f99fb7338669135fdda45bb7c27d08070d8ddb573aea86401'
hua_parts=[
 ('HUA11:commutative-model','5–15','A finite-dimensional commutative Frobenius algebra over a field with augmentation of nilpotent kernel, a normalized socle element y, integral(1)=0 and epsilon(y)=0 has diagonal Delta satisfying transfer, symmetry, m(Delta)=chi y, marked transfer and y²=0, with chi=dim A.','The printed model is ungraded/even; in a graded geometric realization Euler characteristic is a superdimension and signs need their own argument.'),
 ('HUA11:two-three-factor-tables','17–21','For two factors y1 delta=y2 delta=y1y2 and delta²=chi y1y2; for three factors the products of two pair diagonals give the small diagonal, delta y_i=y1y2y3, delta²=0 and delta_ij delta=chi y1y2y3.','These are the general low-factor identities requested by IIB-CH01, not the odd-seed model.'),
 ('HUA11:connected-multigraph','23–25','For a finite connected multigraph on nonempty V, with loops and repeated edges allowed, product delta_E is delta_V for |E|=|V|-1, chi times product y_v for |E|=|V|, and zero for |E|>|V|; connectedness forces |V|≤|E|+1.','This is a formal commutative-ring theorem with explicit diagonal and marked-point axioms; geometric excess and arbitrary Chow validity are separate.'),
 ('HUA11:coarse-join','54–58','For two partitions of k indices with s,s-prime blocks and coarse join, their diagonal product is the small diagonal when s+s-prime=k+1, chi times the point product when s+s-prime=k, and zero below k; one mark survives only the tree case and two marks give zero.','The manuscript bound/equality case and the editorial excess-one Euler restoration have distinct provenance.'),
 ('HUA11:general-marked-join','60–64','For an arbitrary join, multiply the component contributions: on a join block C with b,b-prime source blocks, the excess is |C|+1-b-b-prime. Unmarked components have tree/Euler/zero behavior; a component with one mark survives only excess zero, while two marks force zero.','The general join theorem is stronger than the coarse-join special case; the join is specified by its properties in the formalization.'),
 ('HUA11:coordinate-operations','66–74','For forgetting a last factor *, id tensor integral kills old classes, sends x y_* and x delta_i* to x, and pullback preserves old diagonal and point generators. This uses integral(1)=0, integral(y)=1 and diagonal counit.','The source expressly excludes a proof here of geometric excess, full external-product generation and unspecified extraordinary pullbacks.'),
]
for sid,lines,st,limit in hua_parts:
    add(dict(decision_id='DEC-'+sid,occurrence_type='opened primary Hua statement',source_id=sid,inventory_rows='IDX-05404 (compound finding; retain individually)',source_file='tmp_sources/hua11_b59e1c7.tex (external receipt; not copied into deliverable)',source_lines=lines,exact_statement=st,cotes_scans='Hua register pages50–56 correspond to source scans051–057',candidate138='no',target_destination='Chapter 3: Chow relations on powers',printed_labels='',disposition='routed; current E4 example is not coverage',missing_clause_or_limit=limit,reason='The exact named statement '+sid+' requires its general hypotheses and all factors/components; the existing plan assigns the mathematical subject to Chapter 3.',source_reading_status='Primary TeX section read in full after source exposure; SHA256 '+hua_sha+'; no independent Lean compilation or blind derivation claimed'))

finds=read_tsv(OUT/'INVENTORY_NEW_FINDINGS_CANDIDATES.tsv')
find_specs={
 'FIND-c0fe28e880171f65':('Chapter 9; explicit 14/078 crosslink','The ordinary determinant pairing equals the product of traces with twist -2g; graded evaluation introduces the separate (-1)^g sign.','No Chapter 1 label proves the determinant-versus-traces identity.'),
 'FIND-efeec5fbb0f6d3fd':('Chapter 9','Fourier interchanges Pontryagin and intersection products with the specified reverse sign; the relative proof also needs the complete GRR/Todd cancellation.','Chapter 1 defines the two products only; it is not the boxed Fourier formula proof.'),
 'FIND-ccb76fb48e54c5dc':('Chapter 9','The Fourier determinant line has lambda_M lambda_L=[-chi], whereas the inverse determinant line reverses this sign; a Picard-component torsor map is not a global group map.','The convention-dependent Fourier determinant is distinct from phi_L self-duality and the sign of c1(L).'),
 'FIND-f2f10565bac15814':('Chapter 8; Chapter 9 Poincare top-power prerequisite','The point representing the top Poincare divided power is (-1)^g[0], and an N-fold restriction formula changes by (-1)^{g(N-1)} if this sign is omitted.','The source credits a bounded known normalization correction; this census does not fresh-check Scavia–Suzuki.'),
 'FIND-c945a9b314c234c1':('Several later chapters; Chapter 1 primitive-normalization clause','This first-draft composite includes the primitive kernel, codimension range and sign among six exposition corrections.','Only the primitive-normalization clause is represented in Chapter 1; other CM, residual-plane, Artin, weight, Lefschetz and version clauses retain their own later destinations.'),
}
for x in finds:
    if x['candidate_id'] not in find_specs:continue
    dest,why,gap=find_specs[x['candidate_id']]
    add(dict(decision_id='DEC-'+x['candidate_id'],occurrence_type='NEW_FINDINGS source block',source_id=x['heading'],inventory_rows=x['inventory_row'],source_file='source/'+x['source_file'],source_lines=x['first_line']+'–'+x['last_line'],exact_statement=x['statement_or_source_block'],cotes_scans='14/078 or47 Fourier material; first-draft composite as stated',candidate138='not an index row',target_destination=dest,printed_labels='cor:primitive-intersection-sign' if x['candidate_id']=='FIND-c945a9b314c234c1' else '',disposition='routed or clause-limited; no whole-block coverage',missing_clause_or_limit=gap,reason=why,source_reading_status='Complete relevant source block read; inherited claims of primary/proof reading remain attributed to that earlier source'))

# Statements newly printed in this run may need their own row even where their
# input ideas are already mapped. Exact row identity remains for root to decide.
new_labels={
 'def:epsilon-graded-bivariant-monoid':'The central-epsilon definition is a chosen sufficient formulation of the source’s incomplete sign data; it needs a current-run definition identity.',
 'prop:epsilon-monoid-kernel-calculus':'The complete even-shift epsilon kernel application is distinct from the known balanced-C2 tensor construction credited to Bertram; use the actual saved derivation and five-row source update.',
 'ex:epsilon-exterior-monoid':'The nontrivial exterior-algebra model uses degree-tagged zeros and needs its own concrete example identity; forgetting addition is not a new general superalgebra result.',
 'cor:partition-diagonal-not-tensor':'The fold diagonal outside the singleton tensor-product image is a distinct explicit consequence of the partition system, not the general tautological-diagonal product theorem.',
 'lem:stable-intersections':'Intersection of stable families supplies the minimal-family construction; no current master row names this elementary lemma.',
 'prop:oddseed-kernel-left-sign':'The full homogeneous kernel-left product sign is a distinct printed assertion; an IDEA reference alone is not a theorem inventory row.',
 'ex:oddseed-coordinate-counterexample':'The specified E4 exterior-algebra counterexample and its geometric Betti input need their own statement destination; do not identify it with general tautological graph calculus.',
 'lem:represented-covering-nerve':'The minimal represented-intersection version is a proved variant of SGA4 V2.3.4; source proof was read before this bridge and cannot be called a blind reproof.',
 'cor:primitive-intersection-sign':'The concrete signed/unsigned primitive comparison and its dated source-version correction need a distinct current-run finding row with actual chronology.',
 'ex:odd-trace-kernel-obstruction':'For the explicitly unchanged ordinary-trace, left-test-adjoint, kernel-left/later-left package, the odd exterior model disproves diagonal identity and associativity. The saved derivation, exact controls, root integration and exposed referee review are recorded; no universal nonexistence or blind-reproof claim is made.',
 'prop:odd-trace-operator-normalization':'The finite-dimensional perfect Q-algebra kernel/operator isomorphism gives a changed action and composition for arbitrary trace dimensions, together with the stated normalized ordinary adjoint. This post-comparison construction and exposed referee Section14 are distinct from an addition-free or nonperfect odd-shift theorem; the raw tensor/graph/flip conventions are not asserted unchanged.',
}
pat=re.compile(r'\\begin\{(proposition|lemma|theorem|corollary|example|definition|correction|counterexample)\}(.*?)\\end\{\1\}',re.S)
for m in pat.finditer(snaptext):
    labs=re.findall(r'\\label\{([^}]+)\}',m.group(0))
    for lab in labs:
        if lab not in new_labels:continue
        before_proof=m.group(0).split('\\begin{proof}')[0]
        matches=[r['row_id'] for r in inventory if r['printed_label']==lab]
        add(dict(decision_id='DEC-CURRENT-'+lab,occurrence_type='current-run explicit statement',source_id=lab,inventory_rows='; '.join(matches),source_file='TOME_II_B/chapters/01_correspondences.tex',source_lines=str(snaptext.count('\n',0,m.start())+1),exact_statement=before_proof,cotes_scans='Current-run reconstruction or correction',candidate138='input aliases may occur; no exact label inventory row',target_destination='Chapter 1',printed_labels=lab,disposition='printed; exact inventory identity needs reconciliation',missing_clause_or_limit='Do not fabricate an inherited check or claim novelty. Attach the actual derivation/review provenance.',reason=new_labels[lab],source_reading_status='Statement compared in frozen chapter; parent owns mathematical admission and current-run checks'))

write_tsv('CH01_IDEA_AND_SUPPLEMENT_DECISIONS.tsv',decisions,fields)

# Exhaustive exact cote11 metadata census: both handwriting and reused GIT
# surfaces are included. This is intentionally a documentary scope census.
exact=[]
for rid,r in idx.items():
    if not re.search(r'"cote"\s*:\s*(?:11\b|"11"|\[[^]]*\b11\b)',r['text']): continue
    try: j=json.loads('{'+r['text']+'}')
    except Exception: j={}
    exact.append(dict(row_id=rid,**r,candidate138=rid in placed,source_kind=j.get('kind',r['kind']),statement=statement(r),scans=j.get('scans',[])))
extra_hua=[{'row_id':rid,**r,'candidate138':rid in placed,'source_kind':'Hua finding','statement':r['text'],'scans':[]} for rid,r in idx.items() if r['eid'].startswith('E:HUA_FINDINGS:11-')]
extra_corrections=[{'row_id':rid,**r,'candidate138':rid in placed,'source_kind':'recorded correction','statement':r['text'],'scans':[]} for rid,r in idx.items() if r['eid'].startswith('E:AG_CORRECTIONS:') and re.search(r'\b11[:/]',r['text'])]
all_c11=exact+extra_hua+extra_corrections
chowids={'MP-SA05-2003','MP-SA05-2004','MP-SA05-2005','SA05-2010','SA05-2011','SA05-2012','SA05-2013','SA05-2014','SA05-2018','SA05-C2007','SA05-C2008','SA05-C2009','SA05-C2010','SA05-C2011','SA05-C2012','SA05-C2013','SA05-C4001','11-tautological-diagonal-product-rule'}
lefs={'SA05-1003','SA05-1004','SA05-1029','SA05-C1082','SA05-C1083'}
gitids={f'SA05-{n}' for n in range(1037,1051)}|{f'SA05-C{n}' for n in range(1037,1060)}|{'MP-SA05-1015','MP-SA05-1016','MP-SA05-1017','MP-SA05-1018','MP-SA05-2006','SA05-2021','SA05-2022','SA05-2025','SA05-C2016','SA05-C2017','SA05-C2020','SA05-C2021','SA05-C4002'}
c11rows=[]
for x in all_c11:
    rid=x['row_id'];eid=x['eid'];sid=eid.split(':')[-1];t=x['text'];st=statement(x)
    sk=x['source_kind'];scan=x.get('scans',[])
    if rid in placed:
        p=placed[rid];scope='Chapter 1 exact placement reviewed separately';dest=p['target'];status=p['math_status'];why=p['reason'];gap=p['remaining_gap']
    elif sid in {'SA05-1007','SA05-C1085'}:
        scope='Chapter 1 supplement';dest='known:additive-envelope-corners';status='covered statement in snapshot';why=supplement_specs[rid][4];gap=supplement_specs[rid][3]
    elif sid in chowids or rid in {'IDX-00005','IDX-00006'}:
        scope='General tautological diagonals';dest='Chapter 3: Chow relations on powers';status='routed only; not admitted';why='This record states or asks for '+st+' Its general point/diagonal content belongs to the planned Chapter 3 and is not proved by the E4 example.';gap='Later chapter statement/proof/source gate remains open.'
    elif sid in lefs:
        scope='Lefschetz crosslink';dest='Chapter 4: Lefschetz operators';status='routed only; not admitted';why=st+' This is an operator/string/projector assertion, not a formal object-corner identity.';gap='Later chapter proof review required.'
    elif sid in gitids:
        scope='Reused GIT typescript';dest='Substantial residual appendix: reused GIT/configuration quotients (specific appendix not yet assigned)';status='outside Chapter 1; final destination planning pending';why=st+' The page is reused GIT material, not the handwritten kernel or diagonal argument.';gap='The general residual-appendix provision is available, but a specific mathematical appendix and current primary checks remain to be assigned.'
    elif sid in {'SA05-59','SA05-C1088'}:
        scope='Characteristic-p realization crosslink';dest='Tome A crystalline/Dieudonne comparison; Tome B realization cross-reference only';status='scope routing; no current verification';why=st+' This p-primary comparison is separate from the prime-to-p abelian calculation in Chapter 1.';gap='Retain actual Oda source and full hypotheses in the appropriate comparison chapter.'
    elif sid=='SA05-C1087':
        scope='Derived Fourier crosslink';dest='Chapter 9: Fourier kernels';status='routed only; not admitted';why=st+' The precise perfect-complex model is a later Fourier theorem, not an unspecified universal-construction solution.';gap='Actual relative perfectness/base-change inputs need the Fourier review.'
    elif sk=='reading question' and sid.startswith('D16-'):
        word=val(t,'his_words');cr=val(t,'check_reason')
        scope='Textual/provenance record';dest='Source reconciliation record; mathematical counterpart assigned separately';status='retain reading uncertainty; not a new theorem';why=f'At scans {scan}, the exact textual locus is {word}. Inherited disposition: {cr}';gap='No handwriting/scan inspection is claimed by this census; do not restore cancelled statements.'
    elif sid in {'SA05-1001','SA05-1051','D16-308','D16-309','D16-310','D16-311','D16-343','D16-344','11-leaves-undated-moutures-unordered','11-page-47-breaks-off'} or sk=='title, date or page count':
        scope='Documentary scope/provenance';dest='Source reconciliation record';status='documentary only';why=f'Scans {scan}: {st} This source-count/chronology statement is not counted as an additional mathematical theorem.';gap='No inferred archive chronology, missing continuation or re-executed inherited check.'
    else:
        scope='UNCLASSIFIED';dest='Needs exact manual scope decision';status='unresolved';why=st;gap='Census must not silently classify this row.'
    c11rows.append(dict(row_id=rid,eid=eid,source_kind=sk,exact_index_locator='source/index/ENTRIES_TOME.tsv:'+str(int(rid[4:])+1),historical_locator=x['statement_at'],source_statement=st,exact_cote_evidence='JSON cote=11 (possibly in occurrence/crosslink metadata)' if x in exact else ('Hua finding identifier begins 11-' if x in extra_hua else 'Correction table exact locator11:scan'),candidate138='yes' if rid in placed else 'no',scope_family=scope,target_destination=dest,disposition=status,missing_clause_or_limit=gap,reason=why,reading_status='Exact available indexed record read; source-proof certification not inferred'))
write_tsv('CH01_COTE11_SCOPE_CENSUS.tsv',c11rows)

stats={
 'snapshot_sha256':sha(snapshot),'snapshot_lines':len(snaptext.splitlines()),
 'ideas_all_occurrences':len(ideas),'ideas_all_distinct_ids':len({x['id'] for x in ideas}),
 'ideas_selected_occurrences':len(selected_ideas),'ideas_selected_distinct_ids':len({x['id'] for x in selected_ideas}),
 'ideas_direct_ch01_occurrences':sum(x['id'] in {'IIB-C01','IIB-C02','IIB-C03','IIB-C04','IIB-C17','IIB-C17-SGA4'} for x in selected_ideas),
 'decision_rows':len(decisions),'decision_types':dict(collections.Counter(x['occurrence_type'] for x in decisions)),
 'cote11_rows':len(c11rows),'cote11_in_candidate138':sum(x['candidate138']=='yes' for x in c11rows),
 'cote11_families':dict(collections.Counter(x['scope_family'] for x in c11rows)),
 'canonical_chow_statements':len(chow),'canonical_chapter3_statements':len(chow)-2,
 'unclassified_cote11_rows':[x['row_id'] for x in c11rows if x['scope_family']=='UNCLASSIFIED'],
}
(OUT/'CH01_CENSUS_COUNTS.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2))
print(json.dumps(stats,ensure_ascii=False,indent=2))
