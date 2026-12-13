#!/usr/bin/env python3
"""Records-only exact crosswalk of the frozen154 Chapter2 occurrences.

Presence of a label and identity of source IDs do not approve a theorem.
Related IDs are not treated as exact aliases. No master file is modified.
"""
import csv,hashlib,json,re
from pathlib import Path
from collections import defaultdict
ROOT=Path(__file__).resolve().parents[1]
REC=ROOT/"records"
WORK=ROOT.parent
def read(p):
    with p.open(newline="") as f:return list(csv.DictReader(f,delimiter="\t"))
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,rows):
    with p.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter="\t",lineterminator="\n")
        w.writeheader();w.writerows(rows)

# n|step|family|actual or proposed labels|status|evidence shorthand|exact remaining scope
DATA=r"""
1|1|Integral definitions and coefficient conventions|eq:albanese-family-evaluation;eq:albanese-quotient-definition|definition and typing checked|BASIC|Separate N,CH/N,P and usual tau; never rationalize silently.
2|1|Correspondence ideal, endpoints and cellular targets|prop:albanese-correspondence-ideal|worker statement-first proof and source comparison|BASIC|Integral Picard and Albanese endpoints; projective spaces/complete flags are additional consequences.
3|1|Divisibility and square-zero algebraically trivial ideal|prop:albanese-correspondence-ideal;prop:albanese-rectangle|worker statement-first proof and source comparison; exposed printed check|BASIC,REF|Two algebraically trivial factors, or alg times usual-tau; no numerical-factor strengthening.
4|1|Mumford and complex/finite-field rectangles|prop:albanese-rectangle;planned:known:mumford-zero-cycles;planned:prop:finitefield-rectangles|independent rectangle argument and canonical comparison; imported Mumford separately credited|ALB|Retain specified generic rectangle, infinite order, universal additivity reduction and finite-field integral vanishing as separate clauses.
5|1|Parameter multiplier and tau invariance|prop:albanese-parameter-multiplier|worker statement-first proof and source comparison|BASIC|One positive multiplier; genuine cycle, dependence only on usual-tau class; no automatic division.
6|1|Point-map saturation and integral transposition limits|ex:integral-point-division;prop:pointgroup-algebraic-multiple;ex:ordinary-frobenius-duality;lem:divisible-domain-multiplier;prop:algebraic-multiple-family-category;prop:algebraic-multiple-inverses|exposed mathematical referee complete at printed restricted scope|BASIC,REF|Albanese-factorization condition, no2u=id on E(C), prime-to-p descent and Frobenius obstruction; supersingular extra scope separate. General higher-P inverse closure is not proved by formal saturation; only abelian/polynomial cases printed.
7|2|Actual integral complementary transposition|prop:integral-family-transpose|formal ideal typing and cylinder consequence checked|CYL,SIX|i+j=n+1; depends only on actual integral u_Z, not every up-to-multiple point map.
8|1|Miniversal cycle and bounded dimension criterion|known:regular-representative-dimension|miniversal statement-first; dimension criterion exposed known-result comparison|BASIC|Regular surjective targets; a fixed miniversal degree bounds the isogeny tower.
9|1|Torsors, components and two quadrics|planned:prop:cycle-family-torsor;planned:prop:two-quadrics-torsor|primary source packet; not newly re-proved by this worker|PACKET|Verify exact2026 version; distinguish geometrically connected/components, Baer sum, and perfect-field rationality iff rational line.
10|2|Bloch torsion and Albanese realization inputs|eq:bloch-torsion-class|opened primary classical inputs|CYL,CLASSICAL|ell invertible in k; correspondence/specialization compatibility; exact Albanese/Tate realization.
11|2|N-torsion annihilation and integral cylinder|lem:bloch-kills-albanese-ideal;thm:integral-albanese-cylinder|statement-first proof and source comparison|CYL,ALB|Specialize the whole witnessed torsion relation along a regular flag; actual integral zero premise.
12|2|Rationalized-premise counterexample|ex:rationalized-albanese-cylinder|explicit finite-field counterexample checked|CYL,ALB|E over Fbar5, u=id on a torsion group but l-adic H1 transpose=id.
13|3|Finite Walker target and support-sequence construction|eq:morphic-walker-ordinary;planned:known:walker-factorization|exact primary factorization and functoriality opened|SIX,PRIMARY|Finite-dimensional coniveau Jacobian and finite isogeny; Suzuki2021 is not the torsion support-bound theorem.
14|3|Full morphic quotient and general abelian-family detector|prop:morphic-albanese-detection|recorded sixfold comparison and complete exposed general-target referee|SIX,REF|Exact full target, surjectivity and general-family equivalence checked in current printed proof; not inferred only from the finite factor or elliptic case.
15|3|Elliptic countable-period detector|lem:elliptic-countable-periods|statement-first fixed-elliptic proof saved|SIX|Countable inverse image of torsion; purity/strictness and countable period group, not finite representability.
16|3|Existential sixfold whole-family theorem|thm:albanese-sixfold-family|independent existential proof before effective comparison|SIX|Zero full integral Betti class; nonzero rational family map in codim4 on a complex sixfold.
17|4|Specified quadric geometry and degree14 equation|lem:quadric-primitive-cycle;thm:effective-albanese-sixfold|exact post-comparison geometry and monomial computation|SIX|Displayed planes meet in P2; zeta squared is−2;65892 monomials and65891 normalized coefficients.
18|4|Effective connectivity and Lawson survival|prop:effective-lawson-survival|primary effective input and exact numerical test complete|SIX|Degree14 vanishing through10; d≥11 suffices through9; every smooth-base scope and full relation-space descent retained.
19|4|Specified generic elliptic point and explicit sixfold|thm:effective-albanese-sixfold;lem:generic-albanese-family-test|strongest marked-point proof complete after source comparison and exposed referee|SIX,WALK,REF|Every embedding; auxiliary coefficients may require a dominant model with positive relative dimension.
20|4|Transpose noninjectivity and numerical-factor failure|prop:integral-family-transpose;cor:general-p-transpose-fails;ex:albanese-numerical-factor|post-comparison consequences and exposed referee checked|SIX,REF|Actual cycle maps, complementary codimensions4 and3; alg times hom can survive in P tensorQ; general quotient-map transpose failure distinct from valid abelian-source direction.
21|5|Nonproper evaluation and open movement|lem:suslin-albanese-kernel;thm:all-albanese-parameters|statement-first argument and primary closure|ALB|Ordinary Albanese invariant under dense opens; semiabelian Albanese can change; move with fixed Suslin class.
22|5|All-n torsion lifts and divisible Suslin Albanese kernel|lem:suslin-albanese-kernel|statement-first proof and exact primary closure|ALB|All n including p powers; curve preserving one finite-etale cover; do not replace by a prime-to-p theorem.
23|5|Integral equality of all parameter classes|thm:all-albanese-parameters|statement-first proof and canonical comparison|ALB|Affine,quasiprojective,separated finite-type,projective; ordinary or semiabelian convention; integral all characteristics.
24|6|Integral projective-bundle formula and family propagation|prop:albanese-projective-bundle|statement-first derivation and primary formula|ALB,PRIMARY|Rankr≥1; inverse correspondence maps; counterexample range i≥4,d≥i+2.
25|6|Rational eightfold and propagation|thm:rational-albanese-families|statement-first derivation and canonical comparison|ALB|Rational targets i≥5,d−i≥3; exceptional left inverse; P not birationally invariant in unrestricted degrees.
26|7|Integral surface generators all characteristics|prop:albanese-surface-generators|statement-first proof and exact integral-section input|ALB|Actual Albanese isomorphism including p kernel; high-degree smooth sections through finite support; known complex Saito scope credited.
27|8|Large one-motivic sheaf quotient|thm:chow-albanese-sheaf|statement-first formal proof and exact ABV closure|SHEAF|B=Z[1/e], char0 integral; original Chow-presheaf presentation; no finite-dimensional representability.
28|9|Saito product kernels and zero-cycle-generated closure|prop:albanese-product-kernels|exposed derivation, exact primary closure and printed referee|WALK,REF|kerWalker=A*H and N=<H*H>0; primed and unprimed Saito quotients differ.
29|9|Fixed-target family criteria and generic-point test|thm:fixed-target-family-converse;lem:generic-albanese-family-test|derived before canonical comparison; both printed methods exposed-refereed; root generic-point argument credited|WALK,REF|Integral/rational whole-family equivalence over C; torsion-valued complex family zero; finite-field exception.
30|9|Whole defect, divisible part, stable invariants and degree transfer|thm:albanese-defect|statement-first proof, primary closure and exposed printed referee|ALB,WALK,REF|D2 and D(n−1) only, dimension-adjusted; quotient keralpha; whole group stronger than older finite-kernel invariants.
31|9|Small CH0 support and integral Walker quotients|prop:surface-support-defect|statement-first proof, canonical comparison and exposed referee; exact corrected diagonal input now printed|ALB,WALK,REF,DIAG|Both codim2 and one-cycle conclusions; integerM kills ordinary defect after resolved-support decomposition; retain exact corrected Murre primary citation and orientation.
32|10|Specified72-coefficient fourfold and even degree|thm:albanese-fourfold-even-degree|post-comparison primary verification and exposed full printed referee|FOUR,PRIMARY,REF|Exact order2, generic-model bridge, mβ notin2B, transcendental Legendrej, Suzuki2020 support≤3 theorem; individual class.
33|11|Three bounded-K0 criteria|prop:bounded-k-classes|statement-first proof, inherited comparison and exposed printed referee|BP,REF|Fixed source plus finite Hilbert polynomials; universal-kernel boundedness and fixed translateA.
34|11|Integral leading-Chern factorial and surface K0|eq:integral-leading-chern;cor:leading-k-surface|formal independent consequences, inventory primary closure and exposed printed referee|BP,CHERN,REF|Use exact Stacks0FED/0FDQ plus localization; source divisor-sign typo recorded; i≥1 sign(−1)^(i−1)(i−1)! and integral surface endpoint distinct.
35|11|Bounded-cycle implications and cancelled converse|prop:bounded-cycle-consequences;planned:discussion:cancelled-k-equivalence|positive implications exposed-refereed; remaining cancelled/undefined scope pending|PACKET,BP,REF|Fixed effective translate,finite numerical classes,K3 obstruction; cancelled converse and undefinedK-equivalence remain boundaries.
36|11|Rational-base pencil restriction|prop:rational-base-pencil|statement-first proof, inherited comparison and exposed printed referee|BP,REF|Shift i−1 for displayed geometry; rational base required; scan132 sketches supply no additional theorem.
37|12|Divisor numerical,Euler and usual-tau equivalence|planned:known:matsusaka-divisors|classical source obligation; not freshly verified by this worker|PACKET,CLASSICAL|Use suppliedSGA6 XIII4.6; preserve every-coherent-sheaf Euler quantifier; line bundles only.
38|12|Higher-codimension usual-tau counterexamples|planned:prop:usual-tau-counterexamples|known Bloch/Ceresa source obligation|PACKET,CLASSICAL|Explicit Fermat-quartic CM abelian threefold,Qbar scope,and all n≥3,2≤i≤n−1 propagation must be retained.
39|12|Finite-field usual-tau boundary|planned:lem:finitefield-usual-tau|torsion/divisibility reasoning saved; indexed aliases retained|ALB|OverFbar, usual tau equals Chow torsion; do not assert general numerical equality.
40|13|Very-general quintic Griffiths group|planned:known:clemens-quintic|known input preserved, not re-proved here|PACKET,CLASSICAL|Exact Clemens0.2/Griffiths0.1 scope; infinite rational dimension; not identical to specified generic coefficients.
41|13|Letter A,A′,A″ counterexamples|planned:thm:letter-lefschetz-failures|source statements located; fresh integration proof pending|PACKET|Rational cycles modulo algebraic equivalence; print actual maps/ranges and affine localization separately.
42|13|Divisor-to-curve Lefschetz and Griffiths cokernel|planned:prop:divisor-curve-lefschetz|statement/source obligation; fresh proof pending|PACKET|Smooth projective complex n≥2; L^(n−2) injective with exact Griffiths cokernel.
43|13|Universal surjectivity range for A|planned:thm:universal-algebraic-lefschetz-range|complete statement recovered; truncated proof opening exposed|C1|Complete incidence-blowup induction; finite source/infinite target for every1≤i<n/2; positive i=0 or2i=n.
44|13|Specified generic quintic and marked lines|planned:thm:specified-quintic-lines|complete statement recovered; truncated proof opening exposed|C1|114 monomials,113 free coefficients,skew lines,all embeddings; complete local-period proof missing from4000-character witness.
45|13|Exact geometric-generic hyperplane Gysin image|planned:prop:generic-hyperplane-gysin|complete statement read before proof marker|C1|Prove im(i*)=L A^r over characteristic0 with rational algebraic quotient; no claim for every special section.
46|13|Universal non-top A′ and A″ failures|planned:thm:universal-hyperplane-affine-failures|complete statement recovered; truncated proof opening exposed|C1|All c<n<2c,explicit degree4c+2 construction,all embeddings; retain positive top range and generic-Gysin dependency.
47|13|Tautological and low-dimensional cases|planned:prop:letter-low-dimensional-cases|full available source statement read|C1|Vanishing Griffiths groups removes one obstruction, not all algebraic Lefschetz surjectivity.
48|13|Middle primitive form and exact Griffiths radical|planned:prop:middle-primitive-griffiths-radical|complete statement read before proof marker|C1|Complex2m-fold; signed form(−1)^m degree; radical ker(L:Gm→Gm+1); derive Hodge–Riemann step.
49|13|Vacuous primitive positivity on V×P1|planned:ex:vacuous-primitive-positivity|full combined elementary source proof exposed|C1|Primitive kernel zero though Griffiths nonzero; fixed-variety versus universal quantifiers distinct.
50|13|Universal cycle injectivity,tau=numerical,and finite rank ranges|planned:thm:universal-cycle-ranges|full combined source argument exposed|C1|Exactlyr in{0,1,n}; finite generation and necessary image-criterion clauses retained.
51|13|Jacobson radical and nonsemisimple algebraic motives|planned:prop:algebraic-correspondence-radical|full combined source argument exposed|C1|Prove aba=0 for everyb; nilpotence alone insufficient; retain categorical splitting obstruction.
52|13|Universal finite semisimple correspondence algebra range|planned:thm:algebraic-correspondence-dimension-range|statement and explicit-curve proof opening exposed|C1|Exactlyn≤1; surface counterexample needs complete Gross–Schoen/Ceresa input and14-coefficient quartic specialization.
53|13|Fully quantified image criterion equivalent to universalD|planned:thm:cohomological-image-criterion|full statement recovered; proof opening exposed|C1|I(X,r) iff universalD_C andG^r=0; arbitrary sources,degrees,correspondences; endpoint/projective-space versions; do not claimD.
54|13|Product stabilization of primitive radical|planned:prop:primitive-product-radical|complete exact statement available|C1|Alternating polynomial, d>n zero case, product polarizationh+t and positive rescalings.
55|13|Beauville-graded test for abelian stabilizations|planned:prop:abelian-stabilized-positivity|complete exact statement available|C1|All even A×Pd and all ample classes iff G_(s)=0 fors≤0; algebraic quotient, not ordinary Chow.
56|13|Exceptional polynomial of the blowup primitive radical|planned:prop:blowup-primitive-polynomial|complete exact statement available|C1|Gm(M)=Gm+1(M)=0; q_N(−u),domainG^(m−c+1)(Z); verify lines convention and Chern signs.
57|12|Raw zero-section intersection with both signs|planned:ex:raw-zero-section-intersection|separate exact formula obligation|PACKET|ComputeTheta² and normal contribution−2degreeM; Chapter1 primitive example does not settle it.
58|13|Withdrawals,conditional consequences and reused backs|planned:discussion:historical-boundaries|non-theorem source obligations|PACKET|Explicit boundary or precise later destination; no promotion of crossed-out Kunneth equivalence,incomplete sketches or printed backs.
59|2|Inherited review events and aggregate entries|metadata:no-new-theorem|metadata only|PACKET|Link to actual theorem clauses; preserve chronology; no new proof credited.
60|9|Individual ordinary torsion obstruction versus families|thm:albanese-fourfold-even-degree;thm:fixed-target-family-converse|exact distinction checked via Suzuki, family derivation and exposed printed referee|FOUR,WALK,REF|Individual codim3 torsion examples do not decide zero-cylinder whole-family converse.
61|1|Fibrewise-zero cycle-functor counterexample|ex:zero-fibres-nonzero-family|dimension and bundle example checked in exposed source|BASIC|p_T*alpha onT×P1 in codim1; onT×P2 multiply by hyperplane for codim2.
"""
EVIDENCE={
"BASIC":"records/CH02_BASIC_ALB_COVERAGE.tsv;records/derivations/ch02_picard_albanese_source_comparison.md",
"ALB":"records/derivations/ch02_albanese_statements_first.md;records/derivations/ch02_albanese_primary_closure.md;records/derivations/ch02_albanese_source_comparison.md",
"CYL":"records/derivations/cylinder_independent.md;records/derivations/cylinder_comparison.md",
"SIX":"records/derivations/sixfold_independent.md;records/derivations/sixfold_comparison.md",
"WALK":"records/derivations/ch02_walker_product_and_family_closure.md",
"SHEAF":"records/derivations/ch02_sheaf_formal_statement_first.md;records/derivations/ch02_sheaf_primary_closure.md",
"FOUR":"records/derivations/ch02_fourfold_primary_comparison.md;records/derivations/ch02_fourfold_independent_application_before_source.md;records/derivations/ch02_fourfold_independent_application_comparison.md;records/CH02_FOURFOLD_INDEPENDENT_PRIMARY_INPUTS.json;records/CH02_FOURFOLD_INDEPENDENT_CHECKS.json",
"BP":"records/derivations/ch02_bounded_pencil_statement_first.md;records/derivations/ch02_bounded_pencil_source_comparison.md",
"PRIMARY":"records/CH02_NEW_PRIMARY_RECEIPTS.json",
"CLASSICAL":"records/CH02_CLASSICAL_SOURCES.tsv",
"CHERN":"records/CH02_PRIMARY_INPUT_FOLLOWUP.md;records/CH02_SOURCE_ERROR_RECEIPTS.md",
"REF":"records/CH02_EXPOSED_REFEREE.md",
"DIAG":"records/CH02_DIAGONAL_PRIMARY_RECEIPT.json;records/CH02_DIAGONAL_PRIMARY_CLOSURE.md",
"PACKET":"records/CH02_SOURCE_MAP.tsv;records/STATEMENTS_ONLY_CH02.tsv",
"C1":"source/index/ENTRIES_TOME.tsv:5695–5712;original SA06 paths unavailable"
}
F={}
for line in DATA.strip().splitlines():
    n,step,title,targets,status,ev,gap=line.split("|")
    key=f"CH02-A{int(n):02d}"
    F[key]=dict(atomic_family_id=key,integration_step=step,family=title,mathematical_home="Chapter2",target_labels=targets,mathematical_status=status,evidence=";".join(EVIDENCE[x] for x in ev.split(",")),remaining_scope_and_gate=gap)
assert len(F)==61
# Source-section membership does not decide the mathematical chapter.
# These are pending whole-book obligations, not Chapter2 admissions.
LATER={**{n:"Chapter4" for n in list(range(41,51))+[54,55,56,57]},
       51:"Chapter5",52:"Chapter5",53:"Chapter5;Chapter4 input standardD"}
for n,home in LATER.items():
    a=F[f"CH02-A{n:02d}"];a["mathematical_home"]=home
    primary="ch05" if n in {51,52,53} else "ch04"
    a["target_labels"]=";".join(t.replace("planned:","planned:"+primary+":",1) for t in a["target_labels"].split(";"))
    a["mathematical_status"]="pending at "+home+"; "+a["mathematical_status"]
    a["remaining_scope_and_gate"]="Not admitted in Chapter2. Complete at its mathematical home: "+a["remaining_scope_and_gate"]
F["CH02-A40"]["mathematical_home"]="Chapter2 known Griffiths obstruction;Chapter4 reuse"
F["CH02-A58"]["mathematical_home"]="Chapter2 boundaries;Chapter4/5 clause-specific later homes"
M={}
def rows(prefix,values):
    for i,arr in enumerate(values,1):M[f"{prefix}{i:02d}"]=[f"CH02-A{x:02d}" for x in arr]
rows("CH02-R-",[[2],[3],[4],[4],[5],[6],[6],[6],[7],[8],[8],[61],[9],[9],[9],[10],[11],[11],[12],[13],[14],[18],[17,18,19],[7,20],[20],[33],[34],[35],[36],[37],[38],[38],[39],[40],[41],[42],[43],[49],[57]])
rows("CH02-I-",[[57],[1,2,3],[5,6,7],[11,12,16,19],[8,9,61],[33,34,35],[4,36],[37,38,39],[40,41,42,45,46],[43,49]])
rows("CH02-D",[[1],[1],[1],[2,24],[20,23],[2,3],[5],[5,6],[6],[7],[8],[8],[8,61],[9],[9],[10,11],[10,11],[10],[13],[13],[14],[29,60],[17,18],[19],[33],[35],[34],[35],[36],[1,37,38,39],[40,41],[41],[41,45,46],[41,45,46],[58],[48,49,54,55,56],[53,58],[58]])
cm={"a":[40],"b":[41],"c":[42],"d":[47],"e":[49],"f":[43],"g":[44],"h":[45],"i":[46],"j":[48],"k":[50],"l":[51],"m":[52],"n":[53],"o":[54],"p":[55],"q":[56]}
for k,v in cm.items():M["CH02-SA-C-1"+k]=[f"CH02-A{x:02d}" for x in v]
M["CH02-SA-C-1f-review"]=["CH02-A59","CH02-A43"]
em={"a":[1,2,3,5],"b":[11],"c":[29],"d":[2,29,60],"e":[10,11],"f":[12],"g":[5,8],"h":[60,32],"i":[60],"j":[31],"k":[29,60,32],"l":[31],"m":[28,29],"n":[29],"o":[28],"p":[26],"q":[31],"r":[32],"s":[27],"t":[14],"u":[17,18,19,20]}
M["CH02-SA-E-3"]=["CH02-A59","CH02-A01","CH02-A02","CH02-A03","CH02-A05"]
for k,v in em.items():M["CH02-SA-E-3"+k]=[f"CH02-A{x:02d}" for x in v]
M["CH02-SA-E-3e-review"]=["CH02-A59","CH02-A11"]
rows("CH02-AP-",[[21,22,23],[11],[24,16,19],[25],[21],[22],[12],[26],[27],[4],[30],[28,29],[31],[32]])
rows("CH02-LIB-",[[17,18,19],[17],[18],[14],[15,19],[28,19]])
rows("CH02-HEIGHT-",[[38],[39]])
rows("CH02-APD-",[[21,23],[21,22],[27],[28,30]])

def main():
    map_path=REC/"CH02_SOURCE_MAP.tsv"; packet_path=REC/"STATEMENTS_ONLY_CH02.tsv"
    source=read(map_path);packet=read(packet_path)
    keys={r["map_id"] for r in source}
    assert len(source)==154 and len(keys)==154
    assert keys==set(M),f"missing {keys-set(M)} extra {set(M)-keys}"
    assert all(a in F for arr in M.values() for a in arr)
    inv=read(ROOT/"INVENTORY.tsv");index=defaultdict(list)
    for r in inv:index[r["source_id"]].append(r["row_id"])
    entries={r["eid"]:r for r in read(WORK/"source/index/ENTRIES_TOME.tsv")}
    pk={r["source_label"]:r for r in packet}
    chapter_path=ROOT/"chapters/02_cycle_equivalence.tex"
    chapter=chapter_path.read_text();chapter_hash=digest(chapter_path)
    labels=set(re.findall(r"\\label\{([^}]+)\}",chapter))
    out=[]
    for r in source:
        atoms=[F[x] for x in M[r["map_id"]]]
        related=[x.strip() for x in r["related_source_ids"].split(";") if x.strip()]
        # These documented duplicate height unit/paper pairs alone are exact aliases.
        aliases=related if r["map_id"].startswith("CH02-HEIGHT-") else []
        targets=list(dict.fromkeys(t for a in atoms for t in a["target_labels"].split(";")))
        candidates=list(dict.fromkeys([r["source_id"],r["source_id"].split(":")[-1]]+related))
        matches=[pk[x] for x in candidates if x in pk]
        complete=[p for p in matches if p["record_role"]!="index_reconstruction_notice_not_a_theorem"]
        scope=r["title_or_summary"]
        completeness="frozen scope description; exact source locator retained"
        if complete:
            scope="\n\n".join(p["exact_statement_tex"] for p in complete)
            completeness="complete statement in frozen statements-only packet; definition context retained there"
        elif r["source_id"] in entries:
            text=entries[r["source_id"]]["text"]
            scope=text
            if len(text)>=4000:completeness="full surviving4000-character combined indexed witness retained; witness is truncated, not recovery of the missing full proof"
            else:scope=text;completeness="complete available indexed excerpt, possibly combining statement and proof/discussion"
        if r["map_id"].startswith("CH02-LIB-"):
            scope=r["title_or_summary"];completeness="complete reconstructed library statement with definitions; full proof object separately available"
        if r["map_id"].startswith(("CH02-AP-","CH02-APD-")):
            availability="canonical supplied paper available"
            exposure="Canonical body read after saved derivations, after14:20:18UTC; see comparison chronology."
        elif r["map_id"].startswith("CH02-LIB-"):
            availability="full library proof object available"
            exposure="Full six library proofs read after saved independent existential derivation."
        elif r["map_id"].startswith("CH02-SA-"):
            availability="original SA06 path absent; surviving indexed excerpt only"
            exposure="No fresh blind-proof claim. Exact read scope in ch02_albanese_source_comparison.md."
            if r["map_id"] in {"CH02-SA-C-1h","CH02-SA-C-1j"}:exposure="Statement cut before explicit proof marker in latest extraction; proof not read in that extraction."
            if r["map_id"] in {"CH02-SA-C-1f","CH02-SA-C-1g","CH02-SA-C-1i","CH02-SA-C-1m","CH02-SA-C-1n"}:exposure="Surviving4000-character combined excerpt read; proof opening exposed and remainder unavailable."
        else:
            availability="readable draft/packet witness available; does not imply original archive recovery"
            exposure="Per-derivation exposure records govern; this join adds no proof independence."
        presence={t:("planned" if t.startswith("planned:") else "metadata" if t.startswith("metadata:") else "present_locator_not_admission" if t in labels else "not_currently_present") for t in targets}
        out.append(dict(map_id=r["map_id"],source_id=r["source_id"],record_role=r["record_role"],atomic_family_ids=";".join(M[r["map_id"]]),integration_steps=";".join(dict.fromkeys(a["integration_step"] for a in atoms)),mathematical_homes=" | ".join(dict.fromkeys(a["mathematical_home"] for a in atoms)),target_labels=";".join(targets),target_presence_json=json.dumps(presence,ensure_ascii=False),statement_packet_ids=";".join(p["statement_id"] for p in matches),scope_text=scope,scope_completeness=completeness,source_body_availability=availability,direct_inventory_rows=";".join(index[r["source_id"]]),exact_alias_rows_json=json.dumps({x:index[x] for x in aliases if index[x]},ensure_ascii=False),related_rows_not_equivalences_json=json.dumps({x:index[x] for x in related if index[x] and x not in aliases and x!=r["source_id"]},ensure_ascii=False),mathematical_status=" | ".join(dict.fromkeys(a["mathematical_status"] for a in atoms)),remaining_scope_and_gate=" | ".join(a["remaining_scope_and_gate"] for a in atoms),print_gate="All clauses require complete printed placement and exposed review at their mathematical home; later Chapter4/5 clauses are not admitted in Chapter2; label presence is not admission.",evidence=";".join(dict.fromkeys(a["evidence"] for a in atoms)),exposure=exposure,readable_locator=r["readable_locator"],original_statement_locator=r["original_statement_locator"],source_sha256=r["source_sha256"],related_source_ids=r["related_source_ids"],current_chapter_sha256=chapter_hash))
    write(REC/"CH02_OCCURRENCE_JOINS.tsv",out)
    atom_rows=[]
    for key,a in F.items():
        row=dict(a);row["occurrence_ids"]=";".join(r["map_id"] for r in source if key in M[r["map_id"]])
        row["direct_inventory_rows"]=";".join(dict.fromkeys(x for r in source if key in M[r["map_id"]] for x in index[r["source_id"]]))
        atom_rows.append(row)
    atom_rows.sort(key=lambda r:(int(r["integration_step"]),r["atomic_family_id"]))
    write(REC/"CH02_ATOMIC_INTEGRATION_PLAN.tsv",atom_rows)
    later=[]
    for r in out:
        for key in r["atomic_family_ids"].split(";"):
            a=F[key]
            if a["mathematical_home"].startswith(("Chapter4","Chapter5")):
                later.append(dict(map_id=r["map_id"],source_id=r["source_id"],atomic_family_id=key,mathematical_home=a["mathematical_home"],target_labels=a["target_labels"],exact_available_scope=r["scope_text"],scope_completeness=r["scope_completeness"],remaining_gate=a["remaining_scope_and_gate"],readable_locator=r["readable_locator"],original_statement_locator=r["original_statement_locator"],admission_status="pending whole-book obligation; not admitted in Chapter2"))
    write(REC/"CH02_LATER_CHAPTER_TRANSFERS.tsv",later)
    result=dict(source_rows=len(source),joined_rows=len(out),unique_map_ids=len(keys),atomic_families=len(F),later_family_occurrences=len(later),later_unique_source_occurrences=len({r["map_id"] for r in later}),later_distinct_families=len({r["atomic_family_id"] for r in later}),rows_with_direct_master_id=sum(bool(r["direct_inventory_rows"]) for r in out),rows_with_exact_alias_join=sum(bool(json.loads(r["exact_alias_rows_json"])) for r in out),source_map_sha256=digest(map_path),statement_packet_sha256=digest(packet_path),chapter_sha256=chapter_hash,masters_modified=False,admission_status_changed=False,original_SA06_recovered=False)
    (REC/"CH02_OCCURRENCE_JOIN_CHECK.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
if __name__=="__main__":main()
