#!/usr/bin/env python3
"""Build a non-applying Chapter 3 editorial proposal.

Writes only records/CH03_EDITORIAL_*; never changes production files,
masters, original sources, or the frozen consolidated packets.
"""
from __future__ import annotations
import csv, hashlib, io, json, os, re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
WORK = BASE.parent
REC = BASE / "records"
PREFIX = "CH03_EDITORIAL_"
SETTINGS = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning effort not separately exposed; no override"
FROZEN_RECEIPT_SHA = "420e329b079641db9d392bf606f0b99df737fd29c4ab9ddc78273701efe7f020"
INPUTS, OUTPUTS = {}, {}

def sha(x):
    return hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()

def read(path):
    p=Path(path)
    if not p.is_absolute(): p=BASE/p
    b=p.read_bytes()
    INPUTS[str(p.relative_to(WORK))]=sha(b)
    return b.decode()

def table(path):
    return list(csv.DictReader(io.StringIO(read(path)),delimiter="\t"))

def unique(xs):
    return list(dict.fromkeys(x for x in xs if x))

def split(s):
    return [v.strip() for v in s.split(";") if v.strip()]

def write(suffix,s):
    p=REC/(PREFIX+suffix)
    q=REC/(PREFIX+suffix+".tmp")
    with q.open("w",encoding="utf-8",newline="") as f: f.write(s)
    os.replace(q,p)
    OUTPUTS[p.name]=sha(p.read_bytes())

def tsv(suffix,rows,fields=None):
    fields=fields or unique(k for r in rows for k in r)
    b=io.StringIO(newline="")
    w=csv.DictWriter(b,fields,delimiter="\t",lineterminator="\n")
    w.writeheader(); w.writerows(rows); write(suffix,b.getvalue())

OPENING=r"""The point class and the diagonal give a distinguished collection of
cycles on every power of a smooth projective variety. Their cohomology
classes obey finite-dimensional linear algebra; rational equivalence
can retain further information. We ask exactly when every cohomological
relation among these cycles is already a rational Chow relation.
The marking is a rational zero-cycle of degree one. A rational
coefficient relation is distinguished from an arbitrary relation over
the coefficient field of the chosen Weil cohomology.

\chapterresults{
\textbf{Finite tests and effective bounds.}
Theorem~\ref{thm:ch03-finite-criterion} replaces injectivity on every
power by finitely many rational cycle identities, without an algebraic
parity assumption: a marked augmentation reduces the problem to pure
covariant forms, where equivariant lifting is exact.
For a rational cohomology table, Theorem~\ref{thm:ch03-uniform-bound}
gives a total computable bound depending only on the dimension and
the even and odd Betti dimensions; an exactly presented coefficient
algebra gives Corollary~\ref{cor:ch03-presented-coefficient-bound}.

\textbf{A separate parity-assisted construction.}
Under algebraicity of the cohomological parity projector,
Theorem~\ref{thm:parity-assisted-weil-criterion} gives a finite
full-motive criterion over an arbitrary Weil coefficient field.
Projective mixed tensors replace semisimple lifting, and insertion
of the specified parity operator changes the relevant supertrace
into a nonzero ordinary dimension.

\textbf{Geometric markings.}
On an abelian variety over an algebraically closed field, the
degree-one rational marks giving injectivity on every power are
exactly actual point classes, unique modulo torsion
(Theorem~\ref{thm:ch03-abelian-marks}); Fourier logarithms reduce
the group-like identity to a divisor in $\Pic^0$.
A free finite quotient carries a corresponding section of the
rational degree-one Albanese map, by averaging the translation
cocycle and identifying the invariant abelian factor
(Theorem~\ref{thm:ch03-quotient-albanese}).

\textbf{Curves, surfaces and K3 determinants.}
For a curve, $\Gamma_3=0$ is the exact all-power criterion; for a
complex surface with $b_1=0$, one must also require Kimura finite
dimensionality (Theorems~\ref{thm:ch03-curve-criterion}
and~\ref{thm:ch03-regular-surface-criterion}).
The local contractions and the first matching relation explain
both statements: for a canonically marked projective complex K3,
the remaining narrow-ring test is the determinant on $46$ factors,
while injectivity through $45$ factors is unconditional
(Theorem~\ref{thm:ch03-k3-determinant}
and Corollary~\ref{cor:ch03-k3-stable-range}).

\textbf{Incidence and actual retractions.}
A dominant rational Hilbert-square incidence family satisfying
Proposition~\ref{prop:ch03-incidence-integral-annihilator} gives
the integral annihilator $2N\Gamma_3=0$, where $N$ is its evaluation
degree; two distinct incidence arguments retain this integer.
For the specified super-Kummer geometry, the corrected six-operator
calculation and fixed exterior specialization give actual Chow
retractions, retaining the known conclusions of
\citet[Theorem~9.7 and Corollary~9.8]{CH03-FloccariFu2026}
at their exact geometric and rational quadratic-embedding hypotheses
(Theorems~\ref{thm:ch03-incidence-nonvanishing}
and~\ref{thm:ch03-super-kummer-rational-extension}).

\textbf{Prescribed Kuga--Satake cycles.}
Under $\operatorname{Hg}(V)=\operatorname{SO}(V,q)$, one actual
nonzero algebraic input is equivalent to realization of every
specified full Clifford target
(Theorem~\ref{conditional:ch03-kuga-satake-recovery}).
Independent maps on the two multiplicity slots recover the exact
tensor; proper Hilbert spaces then give the componentwise
specialization theorem under its very-general existence premise
(Theorem~\ref{conditional:ch03-kuga-satake-specialization}).}

The proofs have seven structural steps.
\begin{enumerate}
\item \textbf{Compute the cycle calculus.}
Reduce a diagonal graph along a spanning tree; every remaining
edge inserts the geometric Euler class. Point conditions and
compatible equality loci give the marked-partition formulas.
Pairing with the full complementary cohomology basis computes
every fixed-power relation without assuming that the restricted
tautological pairing is perfect.
\item \textbf{Pass to a rational finite presentation.}
The group-like mark splits off the unit and makes its complement
an ideal with positive realized degrees. A rational schematic orbit
ideal is finitely generated; lifting within each pure covariant
degree and imposing the rectangular Young relation gives all its
tensor consequences. Controlled monomial sequences bound
elimination degrees when the coefficient data are exactly presented.
\item \textbf{Keep the full-motive route distinct.}
Induction from the even subgroup supplies projective mixed-tensor
replacements. The chosen algebraic parity permits cancellation by
a nonzero categorical trace. The example on $E\times\PP^1$ shows
why an algebraic parity correspondence need not belong to the
narrow marked-diagram category.
\item \textbf{Identify the admissible geometric marks.}
On an abelian variety, the finite logarithm of a group-like Fourier
transform is primitive and therefore lies in $\Pic^0$; this gives
an actual point. On a free finite quotient, averaging produces
torsion translation displacements, distinguished-cycle descent
gives the relations, and the invariant-morphism and Picard-norm
arguments both identify the rational Albanese coordinate.
\item \textbf{Isolate the dimension obstruction.}
Contract $\Gamma_3$ to obtain the point, divisor and Euler
identities. Jacobian polarization supplies the odd matching
relation for curves; normalized alternating projectors supply
the orthogonal determinant for regular surfaces. The
Beauville--Voisin identities leave only that determinant on a K3;
its first occurrence explains the $45/46$ boundary and the smaller
transcendental test after adjoining divisors.
\item \textbf{Produce Chow identities from incidence.}
For a rational Hilbert-square family, retain evaluation degree
while comparing double and triple incidences. In the Hilbert-cube
construction, normalize the semismall correspondences and
eliminate exceptional components before the scalar test.
Specialize a fixed exterior relation first; only then use a
polarized adjoint and nilpotence to split the motive through
the abelian fourfold at the chosen point.
\item \textbf{Recover and specialize the exact Clifford tensor.}
The full Hodge-group hypothesis forces the spin multiplicity
calculation. Independent rational weight-one maps on the two
target slots, followed by sign averaging, recover the prescribed
multiplication without requiring an algebraic K3 endomorphism.
Keeping the full flat cycle class and its scheme multiplicities
allows proper Hilbert spaces to specialize algebraicity to every
fibre under the stated very-general premise.
\end{enumerate}

The general K3 determinant and the classification of all pairs
$(X,o)$ satisfying the all-power property remain open here.
The conditional Clifford theorems retain their actual-input
existence premise; the finite criteria do not supply a decision
procedure for rational equivalence.
"""


# Each item separates the ownership of a statement from its known inputs.
# A different proof of an external result is explicitly described as such.
FINDINGS = [
("finite-rational-criterion","Finite rational tests without parity","project-owned theorem",
 ["thm:ch03-finite-criterion"],
 r"Proved: injectivity of the point-and-diagonal cycle map on every power is equivalent to finitely many rational Chow identities, without assuming an algebraic parity projector.",
 "Pure covariant tensor theorems remain externally credited; this is the geometric finite criterion."),
("effective-power-cutoff","A computable single-power bound","project-owned theorem and coefficient refinement",
 ["thm:ch03-uniform-bound","cor:ch03-presented-coefficient-bound"],
 r"Proved for a rational cohomology table: one explicitly bounded power tests all powers, with a bound depending only on the dimension and even and odd Betti dimensions; the exactly presented coefficient extension is stated separately.",
 "Finite existence over unspecified coefficient fields is not an effective Chow decision algorithm."),
("full-motive-parity","The full-motive parity criterion","project-owned distinct construction",
 ["thm:parity-assisted-weil-criterion","lem:mixed-projective-tensors"],
 r"Proved under algebraicity of cohomological parity: projective mixed tensors give a finite full-motive criterion over any Weil coefficient field, with the parity insertion required for trace cancellation.",
 "Ordinary-even and pure-covariant methods remain distinct; no mixed-supergroup semisimplicity claim."),
("full-pairing-presentation","Complete fixed-power presentations","project-owned graded geometric formulation and exact computations",
 ["prop:ch03-contraction-matrix","prop:ch03-projective-abelian-matrices","ex:ch03-three-matching-gram"],
 r"Proved: the full cohomological contraction matrix gives every linear relation among pointed diagonal classes, even when their restricted pairing is degenerate; the projective-space, abelian and four-factor matching matrices are explicit.",
 "Hua's ungraded model, graph rule and low-factor antecedents retain exact credit; this entry concerns the graded formulation and complete explicit presentations."),
("abelian-mark-classification","All abelian degree-one marks","project-owned classification",
 ["thm:ch03-abelian-marks"],
 r"Proved over algebraically closed fields with rational Chow coefficients: all-power injectivity, the group-like point identity, and being the class of an actual point are equivalent; the point is unique modulo torsion.",
 "O'Sullivan, Fourier and Picard inputs remain known, cited; both logarithmic arguments are retained."),
("quotient-albanese-section","Marks on a free finite quotient","project-owned additional rational-Albanese deduction",
 ["thm:ch03-quotient-albanese","prop:ch03-picard-norm-invariants"],
 r"Proved: for a free finite quotient of an abelian variety, admissible actual point classes give a section of the rational degree-one Albanese map, including when the characteristic divides the group order; invariant-morphism and Picard-norm arguments identify the same section.",
 "Fu–Vial quotient/marking descent remains known; the exact Albanese parametrization is the additional statement."),
("curve-surface-criteria","The geometric three-factor criterion","project-owned exact narrow-ring synthesis",
 ["thm:ch03-curve-criterion","thm:ch03-regular-surface-criterion"],
 r"Proved: $\Gamma_3=0$ is the exact all-power criterion for smooth projective curves, whereas for a smooth projective complex surface with $b_1=0$ it must be combined with Kimura finite dimensionality; an ample square then fixes the marking.",
 "Known Gross–Schoen, Kimura and invariant-theory inputs credited. The pg=0 surface criterion is not a proof of the global Bloch assertion."),
("k3-determinant-boundary","The narrow K3 boundary","project-owned narrow-ring refinement of known K3 relations",
 ["thm:ch03-k3-determinant","cor:ch03-k3-transcendental","cor:ch03-k3-stable-range"],
 r"Proved for a projective complex K3 with the Beauville--Voisin marking: injectivity through $45$ factors is unconditional, while all-power injectivity is equivalent to a determinant on $46$ factors and to Kimura finite dimensionality; the general determinant remains open.",
 "Beauville–Voisin local identities and Yin's larger-ring equivalence are external results; the smaller transcendental test uses divisor classes."),
("products-not-diagram-parity","Products do not force diagrammatic parity","project-owned theorem and counterexample",
 ["prop:ch03-products-parity"],
 r"Proved with rational Betti coefficients: the all-power property is stable under products, but does not force parity into the narrow marked-diagram category; $E\times\PP^1$ has an algebraic parity graph outside that category.",
 "Both the endomorphism-span and odd-derivation obstruction arguments are retained."),
("integral-incidence-bound","An integral modified-diagonal annihilator","project-owned integral refinement with two proofs",
 ["prop:ch03-incidence-integral-annihilator"],
 r"Proved under the exact rational Hilbert-square incidence hypotheses: $2N\Gamma_3=0$ in the integral Chow group, and several families replace $N$ by their greatest common divisor; $N$ is evaluation degree, not the degree two over the parameter surface.",
 "Moretti incidence existence, Pell/square degrees and nodal families remain known; rational small-diagonal vanishing alone is not this integral annihilator."),
("full-ks-recovery","Recovery of a prescribed full Clifford target","project-owned conditional theorem",
 ["conditional:ch03-kuga-satake-recovery","prop:ch03-full-clifford-generation"],
 r"Proved for $21$-dimensional primitive K3 cohomology with $\operatorname{Hg}(V)=\operatorname{SO}(V,q)$: one actual nonzero algebraic input, the specified surface-cover input, and realization of every prescribed full Kuga--Satake target are equivalent; existence of the initial input is not asserted.",
 "Spin, Clifford and abelian-Hodge inputs remain externally credited; the conditional theorem is project-owned."),
("ks-quadratic-data","Exact quadratic-data changes","project-owned conditional refinement and distinct proofs",
 ["prop:ch03-ks-quadratic-data","rem:ch03-ks-trace-dual-descent"],
 r"Proved from one admissible-form realization: signed rational forms, both full parity spaces, odd right multipliers, polarizations and prescribed normalizations can all be changed without assuming an algebraic K3 endomorphism.",
 "Connected-lift and trace-dual/Galois methods are retained; coefficient maps act independently on the two target slots."),
("ks-component-specialization","Componentwise specialization of full cycles","project-owned conditional theorem",
 ["conditional:ch03-kuga-satake-specialization","conditional:ch03-kuga-satake-all-degrees"],
 r"Proved under the specified very-general actual-input premise: every member of that polarized component has every prescribed full Clifford cycle, including at Picard jumps; all degrees require the premise in every required component and degree.",
 "Full flat cycle classes and scheme multiplicities are retained; density of special examples is not substituted for the premise."),
("quot-local-six-twelve","The two ordered middle coefficients","project-owned conditional local computation",
 ["prop:ch03-quot-middle-six-twelve"],
 r"Proved from the explicitly stipulated fixed and moving Euler expression: the two ordered length-two contributions have coefficients $6$ and $6$, hence total $12$; this local statement does not establish a global surface zero-cycle theorem.",
 "No unintegrated global surface, low-K² positivity, universal Chow relation or global motivic consequence is listed as established."),
("young-normalization-correction","The Young normalization","proved correction of a known formula",
 ["corr:ch03-young-normalization"],
 r"Corrected: the specified $(2,2)$ Young operator satisfies $Y^2=12Y$; the printed factorial normalization does not give an idempotent, while the known unnormalized tensor criterion is unchanged.",
 "Classical hook and tensor-kernel statements remain externally credited; no priority claim."),
("spink-boundary-correction","The zero-relation boundary index","proved correction of a known endpoint",
 ["corr:ch03-spink-boundary"],
 r"Corrected in the cited version of Spink's relation theorem: the no-relation case has index $m+1$, rather than $0$, with that paper's definition of $G_\ell$; the geometric relation theorem is unchanged.",
 "Known Spink theorem is not reclassified as new; only the endpoint sentence is corrected."),
("elliptic-aut-correction","Nonisogenous elliptic factors","proved counterexample and corrected external assertion",
 ["corr:ch03-nonisogenous-automorphisms"],
 r"Corrected: nonisogeny does not force the origin-preserving product automorphism group to be $(\mathbf Z/2\mathbf Z)^2$; an order-four factor automorphism disproves that assertion, while the needed trivial action on the two factor N\'eron--Severi classes remains true.",
 "Rosen–Shnidman v2 proof ofTheorem3.2 p8; neither their necessary NS input nor their counting conclusion is refuted."),
("incidence-repair","Normalized incidence and the exceptional-first proof","project-owned repair and different proof of a known conclusion",
 ["prop:ch03-incidence-normalization","thm:ch03-incidence-nonvanishing","thm:ch03-super-kummer-rational-extension"],
 r"Corrected: the multiplicity-one incidence has $Z^tZ=-2\Delta$, and the raw support map fails at the specified cusp; eliminating exceptional pieces first gives the six-operation theorem under its geometric, rank and Hodge hypotheses, while the subsequent specialization retains the known Floccari--Fu conclusions.",
 "The all-super-Kummer and rational quadratic-embedding conclusions are FF9.7/9.8; the local repair and fixed-exterior/pointwise proof are distinguished from them."),
("moretti-degree-completion","Exact quadratic degree in the arithmetic application","completed proof of a known external conclusion",
 ["known:ch03-moretti-quadratic-points"],
 r"The conclusion remains Moretti's theorem: after a finite extension, degree-exactly-two points are Zariski dense on the stated geometric-Picard-rank-one K3 surface; the printed Hilbert-irreducibility completion supplies exact degree two and preserves the extension hypothesis.",
 "Explicitly a completion of the known theorem's displayed argument, not a new arithmetic theorem."),
]


# The sixteen fully stated topics below are not silently identified with their
# manuscript antecedents. Modern geometric developments receive explicit bridges.
# Fields: source id, target labels, current mathematical/exemplar disposition,
# source locator disposition, exact current reading ranges, remaining action,
# manuscript/modern ownership explanation, suggested nearby prose.
IDEAS = [
("B-SK:regular-surface",
 ["lem:ch03-seven-term-contractions","lem:ch03-even-dimension-threshold","thm:ch03-regular-surface-criterion","eq:ch03-projective-plane-determinant"],
 "Fully stated and proved at the complex regular-surface scope; the P2 determinant and normalized partial-trace example are present.",
 "missing local cote/page",
 "03_geometric_criteria.tex:21-69,245-366;03_diagonal_graphs.tex:604-630",
 "Add a nearby manuscript-question locator; no new mathematical statement is needed.",
 "The manuscript supplies the point/diagonal problem, not the later Kimura criterion.",
 r"\sourceplace{11}{051, 053, 055, 057}"+"\n"+r"The local product rules on these pages leave a separate dimension question. For a complex surface with $b_1=0$, Theorem~\ref{thm:ch03-regular-surface-criterion} answers it exactly: the seven-term relation supplies the local identities, and Kimura finite dimensionality supplies the remaining determinant. The normalized partial trace explains the exterior bound; on $\PP^2$ the determinant already vanishes by the explicit product calculation."),
("B-SK:canonical-K3-mark",
 ["sec:ch03-k3","thm:ch03-k3-determinant"],
 "Known canonical mark, divisor products, c2 and seven-term relation are stated/cited; the requested elliptic two-factor and relative three-factor mechanism and invariant vertical example are absent.",
 "missing local cote/page",
 "03_k3.tex:1-47; fresh Beauville–Voisin primary pp.418-423",
 "Add the short, explicitly credited Beauville–Voisin mechanism proposed separately; retain known, cited status.",
 "Beauville–Voisin is external literature; the present task adds its needed explanation, not a new proof claim.",
 r"\sourceplace{11}{055, 057}"+"\n"+r"The marked-diagonal calculations become geometric on a complex projective K3 through the known Beauville--Voisin class. The rational and elliptic curve construction below explains why that class satisfies the local identities; the further dimension determinant is a separate condition."),
("B-SK:K3-dimension",
 ["thm:ch03-k3-determinant","cor:ch03-k3-transcendental","cor:ch03-k3-stable-range","sec:ch03-kummer-examples"],
 "Fully stated, including 46/45 narrow boundary, divisor-enlarged transcendental test, and rank-one quartic H×H/4 with 44/43 boundary. The universal determinant is expressly open.",
 "missing local cote/page",
 "03_k3.tex:16-203;03_kummer_examples.tex:145-166;03_chow_relations.tex:102-110",
 "Add a source-question bridge at the K3 determinant discussion; do not identify the narrow and divisor-enlarged rings.",
 "The geometric consequence develops the manuscript question; Beauville–Voisin and Yin are credited separately.",
 r"\sourceplace{11}{051, 053, 057}"+"\n"+r"For the K3 instance of the point-and-diagonal problem, the local identities leave one determinant on $46$ factors. Theorem~\ref{thm:ch03-k3-determinant} proves the equivalence, not universal vanishing. Adjoining divisor classes removes the algebraic Tate summands: the rank-one quartic then has critical arity $44$, whereas its narrow ring still has critical arity $46$."),
("B-SK:geometric-splittings",
 ["lem:ch03-critical-alternating-projector","known:ch03-all-powers-nilpotence","prop:ch03-chow-retraction-criterion","known:ch03-voisin-conditional-kuga-satake","prop:ch03-product-kummer"],
 "Fully stated: actual Chow retraction, all-power nilpotence scope, failure of weaker homological/low-power/density premises; Kummer h1⊗h1 and exterior5 example are present.",
 "missing local cote/page",
 "03_nilpotence_kuga_satake.tex:1-239;03_kummer_examples.tex:5-119",
 "Add a local source-question bridge and retain all distinct insufficient-premise clauses.",
 "Known Jannsen/Voisin results and the project-owned formal deductions have distinct ownership.",
 r"\sourceplace{11}{053, 057}"+"\n"+r"Solving the all-power relation problem by a geometric decomposition requires an actual Chow retraction. Proposition~\ref{prop:ch03-chow-retraction-criterion} proves the determinant consequence under that hypothesis. A cohomological splitting, nilpotence confined to a lower power, or unrelated dense special loci does not supply it; the product Kummer calculation gives an explicit case where the required retraction is available."),
("B-SK:integral-incidence",
 ["known:ch03-moretti-rational-incidence","known:ch03-moretti-primitive-families","prop:ch03-incidence-integral-annihilator","known:ch03-incidence-degree-functional","known:ch03-moretti-explicit-degrees"],
 "Fully stated: integral2N and gcd, rational family hypotheses, separate evaluation degree, explicit Pell/square degrees and both nodal series; no finite-dimensionality conclusion.",
 "missing local cote/page",
 "03_moretti_incidence.tex:1-51,111-276,316-406",
 "Add a bridge explicitly calling this a later geometric development, retaining known Moretti existence/formula credit.",
 "The manuscript contains no Moretti theorem; the integral refinement has two project-owned arguments.",
 r"\sourceplace{11}{055, 057}"+"\n"+r"A later geometric way to test the marked-diagonal relations uses a rational surface in the Hilbert square. Under Proposition~\ref{prop:ch03-incidence-integral-annihilator}'s exact incidence hypotheses, the evaluation degree $N$ gives $2N\Gamma_3=0$ integrally. Moretti's constructions provide the cited families and degrees; this annihilator alone gives no Chow-motive retraction."),
("B-SK:Hilbert-cube",
 ["prop:ch03-incidence-normalization","ex:ch03-incidence-divisor-square","thm:ch03-incidence-nonvanishing","thm:ch03-super-kummer-rational-extension"],
 "Fully stated: partition constants1,-2,3; exact six operations; A=0 and2A+6C=0; divisor-square g1=-8degD² versus printed-4, g2=-2; cusp failure and conditional pointwise retraction.",
 "missing local cote/page",
 "03_incidence_repair.tex:1-467;03_super_kummer_extension.tex:1-222",
 "Add a geometric-development bridge; preserve known FF conclusions separately from intermediate normalization repair.",
 "No manuscript attribution of super-Kummer or FF theorem; known conclusion, repaired/different proof.",
 r"\sourceplace{11}{053, 057}"+"\n"+r"The passage from diagonal calculations to a Chow retraction has a further geometric realization in the super-Kummer family. The known conclusion is retained at the hypotheses of Theorem~\ref{thm:ch03-super-kummer-rational-extension}; the corrected incidence normalization, divisor-square test and exceptional-first six-operation proof explain precisely how that conclusion is obtained."),
("B-SK:conditional-KS",
 ["conditional:ch03-kuga-satake-recovery","prop:ch03-full-clifford-generation","prop:ch03-ks-quadratic-data","conditional:ch03-kuga-satake-specialization","conditional:ch03-kuga-satake-all-degrees"],
 "Fully stated conditionally: actual input/cover/full target equivalence, independent multiplicity slots, sign averaging, all changes of prescribed data, componentwise premise and all-degree quantifier.",
 "missing local cote/page; source itself identifies a separate modern development",
 "03_conditional_kuga_satake.tex:1-80,519-590,930-1189,1193-1249",
 "Add a bridge identifying the manuscript question as motivation only; repeat the actual-input premise.",
 "Project-owned conditional theorem; neither an author manuscript assertion nor an unconditional Kuga–Satake existence theorem.",
 r"\sourceplace{11}{053}"+"\n"+r"The request for all relations on powers also leads to the following separate question about prescribed Clifford tensors. Under the full orthogonal Hodge-group hypothesis, Theorem~\ref{conditional:ch03-kuga-satake-recovery} proves recovery from one actual nonzero algebraic input. Its existence remains a premise; specialization across a component requires the very-general existence hypothesis stated in Theorem~\ref{conditional:ch03-kuga-satake-specialization}."),
("B-SK:pg-zero-Quot",
 ["sec:ch03-quot-middle","prop:ch03-quot-middle-six-twelve","sec:ch03-unresolved"],
 "Partly stated: the conditional ordered6+6 calculation and its non-global scope are explicit; the full proposed fixed-determinant/two-output route, low-K² example and its global/motivic pending status are not stated in the integrated chapter.",
 "missing local cote/page; source says neighbouring regular-surface problem",
 "03_quot_coefficient.tex:1-74,76-210;03_chow_relations.tex:100-118;unintegrated global draft is not printed evidence",
 "Add the separately proposed pending-scope paragraph; do not admit global Bloch, low-K² globalization or motivic consequences.",
 "Project-owned proposed global argument remains pending; the proved local coefficient is narrower.",
 r"\sourceplace{11}{053, 057}"+"\n"+r"The regular-surface relation problem also motivates a proposed fixed-determinant Quot approach to zero-cycles. Only the local statement of Proposition~\ref{prop:ch03-quot-middle-six-twelve} is established here from its stipulated expression. The global cycle construction, two-output recursion and the deduction of a universal Chow relation remain separate obligations, as specified at the end of the chapter."),
("B-CG:pairing-relations",
 ["prop:ch03-pairing-presentation","cor:ch03-pairing-dimensions","ex:ch03-three-matching-gram"],
 "Fully stated: all local relations, orthogonal determinant versus odd all-plus matching, Specht/multinomial dimensions, both eigenvalues and the distinct19/20/21 examples.",
 "earlier cote/page exists in the same unit, but no local statement-specific locator",
 "03_diagonal_graphs.tex:451-630;sourceplace22,107,271",
 "A compact local bridge makes the specific pair-relation answer explicit; no mathematical addition.",
 "Classical invariant theory remains credited; explicit reduction/dimensions are the present answer to the relation question.",
 r"\sourceplace{11}{051, 053, 057}"+"\n"+r"The product tables leave their linear dependencies undetermined. For a single middle cohomology piece, Proposition~\ref{prop:ch03-pairing-presentation} gives the complete answer: the orthogonal determinant and the odd all-plus matching relation have different signs, and Corollary~\ref{cor:ch03-pairing-dimensions} counts the resulting independent classes. The three-matching Gram block makes the first rank changes explicit."),
("B-CG:abelian-marks",
 ["known:ch03-distinguished-abelian","thm:ch03-abelian-marks"],
 "Fully stated with both distinct logarithmic arguments and all-characteristic Fourier transfer: group-like rational mark iff actual point modulo torsion.",
 "missing local cote/page; source itself calls this geometric development",
 "03_abelian_markings.tex:1-193",
 "Add local source-question bridge and distinguish O'Sullivan's known input from classification.",
 "Known distinguished-cycle theorem plus project-owned mark classification.",
 r"\sourceplace{11}{055}"+"\n"+r"The manuscript's marked equality loci make the choice of point class part of the relation problem. On an abelian variety, Theorem~\ref{thm:ch03-abelian-marks} classifies all rational degree-one choices: the group-like identity forces an actual point class, unique modulo torsion. O'Sullivan's distinguished-cycle theorem supplies injectivity for that class; the two logarithmic arguments prove the converse."),
("B-CG:curve-criterion",
 ["thm:ch03-curve-criterion","cor:ch03-hyperelliptic-marks"],
 "Fully stated: exact Gamma3 criterion, point/canonical contractions, two matching methods, all marks at genera0/1, canonical constraint at genus≥2, hyperelliptic Weierstrass example.",
 "missing local cote/page",
 "03_geometric_criteria.tex:1-243",
 "Add a nearby source-question locator; preserve the canonical constraint as necessary, not generally sufficient.",
 "Known Gross–Schoen hyperelliptic vanishing and Kimura inputs separately credited.",
 r"\sourceplace{11}{051, 053, 055, 057}"+"\n"+r"For curves, the relation problem has the exact answer in Theorem~\ref{thm:ch03-curve-criterion}: all powers are controlled by $\Gamma_3$. Its contractions force $o=K_C/(2g-2)$ when $g\ge2$; this necessary marking condition is not a general vanishing theorem. A Weierstrass mark gives the known hyperelliptic case, while the Jacobian and motivic arguments supply the remaining matching relation."),
("B-CG:products-and-parity",
 ["prop:ch03-products-parity"],
 "Fully stated: rational Betti product stability; actual algebraic parity onE×P1 outside narrow3-dimensional generated endomorphism span; distinct odd-derivation control retained.",
 "missing local cote/page; manuscript states coordinate/external-product closure, not this parity theorem",
 "03_products_parity.tex:1-202",
 "Add a source-question bridge retaining the stronger modern conclusion's rational Betti scope.",
 "Own product/diagram-category statement; it is not the standard general algebraicity conjecture for parity.",
 r"\sourceplace{11}{057}"+"\n"+r"Closure under external products in the diagonal calculus leads to the separate geometric product question. Proposition~\ref{prop:ch03-products-parity} proves stability of all-power injectivity with rational Betti coefficients. Its $E\times\PP^1$ example also shows that an algebraic parity graph can lie outside the narrow category generated by the mark and diagonals."),
("B-CG:Fermat-failure",
 ["ex:ch03-fermat","ex:ch03-fermat-character-control"],
 "Fully stated: known Fermat modified-diagonal nonvanishing, distinct odd-pushforward calculation, exactdelta19=(17,16), order10 and4delta order5; finite arithmetic alone not a global proof.",
 "missing local cote/page",
 "03_spink_fermat.tex:124-266",
 "Add source-question bridge and retain explicit external known-result credit; not a new Fermat theorem.",
 "Bloch1984 and Ellenberg–Logan–Srinivasan provide the known nonvanishing.",
 r"\sourceplace{11}{051, 053}"+"\n"+r"The point-and-diagonal question also has negative geometric answers. The Fermat-quartic example is a known rational Chow obstruction despite cohomological vanishing; the cited Ceresa theorem supplies the global nonvanishing. The separate finite-field character calculation records the stated torsion orders and is not used as a substitute for that theorem."),
("IIB-CH01",
 ["cor:ch03-low-factor-tables","def:ch03-pointed-partitions"],
 "Fully stated: rational source, positive dimension, all one/two/three-factor tables, P1dependence and1,2,1dimensions; spans not universal bases; extra third index corrected.",
 "explicit nearby cote/page and status already present",
 "03_diagonal_graphs.tex:1-32,86-111,213-284",
 "No mandatory new sentence; proposed reader passage illustrates the existing explanation.",
 "Hua's ungraded antecedents explicitly credited; source wording retained only in reader edition.",
 ""),
("IIB-CH02",
 ["prop:ch03-graph-product","lem:ch03-connected-excess-bundle","prop:ch03-coordinate-operations","prop:ch03-chow-graph-reduction"],
 "Fully stated: pointed partition/join, tree/onecycle/higher cases, marked suppression, equality ofe=k+1-s-s′, actualexcessbundle, all coordinate operations and composition, twoChowpremises.",
 "explicit manuscript locators in diagonal unit; the later Chow-premise bridge relies on that preceding source context",
 "03_diagonal_graphs.tex:86-211,286-324;03_chow_finite_criteria.tex:139-193",
 "Optional single local reminder at the Chow extension; the source question and its status are already explained.",
 "Known ungraded rule versus geometric graded/Koszul extension is distinguished.",
 r"The rule on cote~11, pp.~055 and~057 becomes a Chow identity only with the two normalizations in Proposition~\ref{prop:ch03-chow-graph-reduction}. The cohomological tree, single-cycle and higher-excess cases do not by themselves prove either normalization."),
("IIB-CH03",
 ["prop:ch03-contraction-matrix","prop:ch03-projective-abelian-matrices","thm:ch03-finite-criterion"],
 "Fully stated: fullambientmatrix not restrictedduality, exactPNranksequences includingnonpalindromicP3; rational schematicorbit/covariantfiniteforms with complete hypotheses.",
 "fixed-power discussion has preceding source marker; later finite-criterion unit lacks its own local cote/page",
 "03_diagonal_graphs.tex:326-449;03_chow_finite_criteria.tex:1-104,346-622",
 "Add a short local locator at the transition from fixed-power matrices to finite criteria.",
 "Finite rational form criterion is a modern answer to the manuscript's unfinished relation heading.",
 r"\sourceplace{11}{051, 053, 055, 057}"+"\n"+r"The listed generators leave open the complete relation problem. The full ambient contraction matrix answers it in each fixed power, including the nonpalindromic projective-space example. Theorem~\ref{thm:ch03-finite-criterion} then gives finitely many exact rational form tests for all powers; neither step assumes perfect duality inside the small generated ring."),
("IIB-CH04",
 ["lem:ch03-elimination-bound","ex:ch03-controlled-sequence-values","ex:ch03-orbit-coordinate-counts","thm:ch03-uniform-bound","cor:ch03-presented-coefficient-bound","rem:ch03-finite-bound-scope"],
 "Fully stated: computablecontrolledsequence, inverse-supermatrix/exteriormodule/markerelimination, L(1,d),L(2,1),P7/16402; coefficientextension and absenceofChowdecision explicitly separate.",
 "missing local cote/page",
 "03_chow_finite_criteria.tex:624-1018",
 "Add a manuscript-question bridge; retain effective-input and nondecision qualifications.",
 "Own effective bound answering the all-power problem, with known elimination inputs cited.",
 r"\sourceplace{11}{053, 055, 057}"+"\n"+r"For the all-power problem, finite existence and a computable cutoff are different statements. Theorem~\ref{thm:ch03-uniform-bound} supplies the latter from a rational cohomology table, and Corollary~\ref{cor:ch03-presented-coefficient-bound} states the extra data needed for presented coefficients. The controlled-sequence examples and the counts $7$ and $16402$ explain the size of the bound; they do not decide rational equivalence."),
]

BV_MECHANISM=r"""\proofidea
The known Beauville--Voisin identities are obtained from rational and
elliptic curves. Points on rational curves have one common class,
and divisor intersections are multiples of it. On an elliptic curve,
the two-factor identity is reduced through its symmetric square to
a projective-bundle calculation; the torsion ambiguity is removed
by the Albanese theorem for torsion.

For the three-factor identity, first reduce to Picard rank one and
take a generically finite one-parameter family of genus-one curves
with a section mapping to a rational curve. The seven-term cycle
on the relative cube vanishes over the generic point. Localization,
permutation symmetry and elliptic inversion force its vertical
pushforward to be a multiple of
\[
 z=o_1H_2H_3+H_1o_2H_3+H_1H_2o_3 .
\]
The same pushforward is the degree of the covering family times
$\Gamma_3(S,o)$. The latter has zero cohomology class, whereas $z$
has a nonzero cohomology class, so the remaining scalar is zero.
This is the mechanism of Beauville--Voisin's proof, not an additional
Chow relation beyond their theorem
\citep[section 2.1, Lemma 2.5 and Proposition 2.6, pp.~418--420;
Lemma 3.6 and sections 3.7--3.11, pp.~421--423]{BCE-BeauvilleVoisin2004}.
"""

PENDING_SCOPE=r"""\paragraph{The proposed global surface route.}
A further proposed approach for surfaces with $p_g=0$ starts with a
fixed-determinant Quot space. It aims to construct a global localization
relation with two marked outputs, establish a universal recursion for
those outputs, and extract a nonzero diagonal coefficient. These are
separate assertions: the conditional coefficient calculation in
Proposition~\ref{prop:ch03-quot-middle-six-twelve} proves the two
ordered values $6$ and $6$, but does not construct the required
global virtual class or establish its Chow relation.

The proposed small-$K^2$ specialization chooses no auxiliary
point insertions or powers of the ample-divisor incidence, and
chooses $p$ tangent incidence factors; its parameter count aims
at a virtual dimension exceeding $p+2$. These numerical choices
do not by themselves prove the required global identity.
The claimed degree isomorphism for $p_g=q=0$, its integral
Albanese extension for $p_g=0$, and the further claimed motivic
consequences remain pending here, with their geometric hypotheses
retained.
None is used as an established result in this chapter.
"""

HIS = [
dict(id="ch03-low-factor-relations",cote="11",page_file="11_scan051.tex",
 first_line="23",last_line="32",why="The original two-factor multiplication table and its two distinct linear/typing qualifications",
 commentary=r"The product identities hold in the stated cohomological setting, but the displayed list need only span: on $\PP^1$, $\delta=y_1+y_2$. On two factors the top product is $y_1y_2$; the extra third index in the recorded table has no place. Corollary~\ref{cor:ch03-low-factor-tables} gives the corrected tables while retaining the distinction between multiplication rules and linear independence."),
dict(id="ch03-compatible-equality-loci",cote="11",page_file="11_scan055.tex",
 first_line="17",last_line="25",why="The equality-locus/join assertion with its set-theoretic qualification",
 commentary=r"Marks must be propagated along the joined equivalence classes. If two different prescribed points reach the same class, the intersection is empty; otherwise Lemma~\ref{lem:ch03-equality-loci} identifies the scheme-theoretic equality locus for separated $X$. Multiplication of its cycle classes is a further question: Proposition~\ref{prop:ch03-graph-product} supplies the excess factor."),
dict(id="ch03-euler-excess",cote="11",page_file="11_scan057.tex",
 first_line="7",last_line="16",why="The proposed diagonal/Euler/zero trichotomy and its visible verification marks",
 commentary=r"For $k$ coordinates and two connected partitions with $s,s'$ nonempty blocks, the excess rank in units of $\dim X$ is $e=k+1-s-s'$. Lemma~\ref{lem:ch03-connected-excess-bundle} identifies the actual bundle as $T_X^{\oplus e}$. Thus $e=0$ gives the diagonal, $e=1$ the Euler multiple of the point class, and $e\ge2$ vanishes by degree. The Chow version additionally needs $c_{\dim X}(T_X)=\chi(X)o$ and $\Delta_*o=o\boxtimes o$, as stated in Proposition~\ref{prop:ch03-chow-graph-reduction}."),
]

HIS_PLACEMENTS = [
("ch03-low-factor-relations","cor:ch03-low-factor-tables","after the proof and source explanation, before Coordinate operations",
 "CH03-LEAF-002;CH03-LEAF-004;CH03-LEAF-005","IIB-CH01"),
("ch03-compatible-equality-loci","lem:ch03-equality-loci","after its proof and before Pointed partitions",
 "CH03-LEAF-011;CH03-LEAF-013","IIB-CH01;IIB-CH02"),
("ch03-euler-excess","lem:ch03-connected-excess-bundle","after its proof and before Low-factor tables",
 "CH03-LEAF-018;CH03-LEAF-019;CH03-LEAF-020;CH03-LEAF-021","IIB-CH02"),
]


FINDINGS.insert(3,(
 "geometric-diagonal-calculus","The geometric Euler factor","project-owned graded geometric refinement of known ungraded calculus",
 ["lem:ch03-equality-loci","prop:ch03-graph-product","lem:ch03-connected-excess-bundle","prop:ch03-coordinate-operations","prop:ch03-chow-graph-reduction"],
 r"Proved: compatible equality loci and the connected excess bundle give the precise diagonal/Euler/zero multiplication rule and coordinate calculus; its Chow extension retains the two separate point and top-Chern normalizations.",
 "Hua's ungraded antecedents remain credited; this entry concerns the geometric and graded refinements, not priority for the elementary graph rule." ))
FINDINGS.insert(5,(
 "pairing-dimension-formulas","Orthogonal and odd matching dimensions","project-owned exact geometric presentation and computations",
 ["prop:ch03-pairing-presentation","cor:ch03-pairing-dimensions"],
 r"Proved for the stated single-middle-piece models: local identities and the first orthogonal determinant or odd all-plus matching relation generate every cohomological relation, with exact Specht and multinomial dimension formulas.",
 "The classical first and second invariant-theory theorems remain external known inputs." ))
FINDINGS.insert(12,(
 "critical-projector-retraction","The critical projector and a Chow retraction","project-owned conditional formal deductions",
 ["lem:ch03-critical-alternating-projector","prop:ch03-chow-retraction-criterion"],
 r"Proved: nilpotence of the critical homologically zero alternating idempotent in its own tensor-power endomorphism ring kills it, and an actual abelian Chow retraction supplies the determinant; weaker homological or low-power premises are not substituted.",
 "Jannsen's all-power nilpotence criterion and known abelian finite dimensionality remain credited; these are the precise formal deductions." ))
# Retain the distinct earlier pure-even method within the finite-criterion entry.
FINDINGS[0][3].append("thm:ch03-pure-even-criterion")
PENDING_SCOPE=PENDING_SCOPE.replace(
 "The proposed small-$K^2$ specialization chooses no auxiliary\npoint insertions or powers of the ample-divisor incidence, and\nchooses $p$ tangent incidence factors; its parameter count aims\nat a virtual dimension exceeding $p+2$.",
 r"""In the proposed small-$K^2$ calculation, write $N=n_1+n_2$ for
the two point-subscheme lengths and $m_P=P(P-K)/2$ for the
divisor virtual dimension. The proposed reduction restricts the
detected pairs to $N=0$, $m_H=0$, $m_T=p$, with virtual dimension
$v>p+2$.""")

def get_inputs():
    root=read("chapters/03_chow_relations.tex")
    files=["chapters/03_chow_relations.tex"]+[m+".tex" for m in re.findall(r"\\input\{([^}]+)\}",root)]
    assert "chapters/03_surface_zero_cycles.tex" not in files
    texts={f:read(f) for f in files}
    labels={}
    for f,s in texts.items():
        for m in re.finditer(r"\\label\{([^}]+)\}",s):
            assert m[1] not in labels, m[1]
            labels[m[1]]={"file":f,"line":s[:m.start()].count("\n")+1,"offset":m.start()}
    envs=table("records/CH03_CONSOLIDATED_FORMAL_ENVIRONMENTS.tsv")
    formal={}
    for r in envs:
        if r["source_file"] in files:
            for label in [r["label"]]+split(r["aliases"]):
                formal[label]=r
    return files,texts,labels,formal

def proof_anchor(label,texts,labels):
    entry=labels[label]; text=texts[entry["file"]]
    if label=="thm:ch03-finite-criterion":
        needle=r"\begin{proof}[Proof of Theorem~\ref{thm:ch03-finite-criterion}]"
        pos=text.index(needle)
    elif label=="conditional:ch03-kuga-satake-recovery":
        needle=r"\begin{proof}[Proof of Theorem~\ref{conditional:ch03-kuga-satake-recovery}]"
        pos=text.index(needle)
    elif label=="rem:ch03-ks-trace-dual-descent":
        needle=r"\label{"+label+"}"
        pos=text.index(needle)
    else:
        pos=text.index(r"\begin{proof}",entry["offset"])
        needle=text[pos:text.find("\n",pos)]
    a="proof:ch03-editorial-"+label.replace(":","-")
    return dict(result_label=label,proposed_proof_label=a,source_file=entry["file"],
                source_sha256=sha(text),insert_after_line=text[:pos].count("\n")+1,
                exact_anchor_line=needle,insert_tex=r"\phantomsection\label{"+a+"}",
                status="proposed only; not present in the chapter or current aux")

DISPLAY=re.compile(
 r"\\\[.*?\\\]|\\begin\{(?:equation|align|gather|multline|eqnarray|tikzcd|diagram|displaymath|CD)\*?\}.*?\\end\{(?:equation|align|gather|multline|eqnarray|tikzcd|diagram|displaymath|CD)\*?\}|\$\$.*?\$\$",
 re.S)
def words(s):
    s=re.sub(r"%[^\n]*"," ",s)
    s=DISPLAY.sub(" ",s)
    s=re.sub(r"\$[^$]*\$"," ",s)
    s=re.sub(r"\\[A-Za-z]+\*?"," ",s)
    return re.findall(r"[^\W\d_]+",s.lower())

def quote_matches(main,source,n):
    a=words(main); b=words(source)
    slots={tuple(b[i:i+n]):i for i in range(len(b)-n+1)}
    return [{"main_word_index":i,"source_word_index":slots[tuple(a[i:i+n])],
             "words":" ".join(a[i:i+n])}
            for i in range(len(a)-n+1) if tuple(a[i:i+n]) in slots]

def public_header(rows):
    places=[]
    for r in rows:
        m=re.fullmatch(re.escape(r["cote"])+r"_scan(\d+)\.tex",r["page_file"])
        assert m, r
        places.append("cote~"+r["cote"]+", p.~"+m[1])
    return r"\begin{hisblock}{Grothendieck, Montpellier archive, "+"; ".join(places)+".}"

def excerpt(source,r):
    lines=source.replace("\r\n","\n").split("\n")
    a,b=int(r["first_line"]),int(r["last_line"])
    assert 1<=a<=b<=len(lines)
    return "\n".join(x for x in lines[a-1:b] if not x.lstrip().startswith("%")
                     and not x.lstrip().startswith(r"\scanpage"))

def balance(s):
    braces=0
    for m in re.finditer(r"(?<!\\)[{}]",s):
        braces+=1 if m[0]=="{" else -1
        if braces<0:return False
    if braces:return False
    stack=[]
    for m in re.finditer(r"\\(begin|end)\{([^}]+)\}",s):
        if m[1]=="begin":stack.append(m[2])
        elif not stack or stack.pop()!=m[2]:return False
    return not stack

def main():
    now=datetime.now(timezone.utc).isoformat()
    protected_paths=[
      "INVENTORY.tsv","CHECK_EVENTS.tsv","LIBRARY_LINKS.tsv",
      "records/INVENTORY_AMENDMENTS.jsonl","HIS_PASSAGES.tsv",
      "records/CH03_COMPLETE_PROPOSAL_RECEIPT.json",
      "records/CH03_TAILS_SUPPLEMENT_RECEIPT.json",
      "code/ch03_consolidate_proposal.py",
    ]+[str(p.relative_to(BASE)) for p in sorted(REC.glob("CH03_CONSOLIDATED_*"))]
    protected={p:sha((BASE/p).read_bytes()) for p in protected_paths}
    assert protected["records/CH03_CONSOLIDATED_RECEIPT.json"]==FROZEN_RECEIPT_SHA
    files,texts,labels,formal=get_inputs()
    production={p:sha((BASE/p).read_bytes()) for p in files+
      ["TOME.tex","TOME_references.bib","tools/hislayer.sty","HIS_PASSAGES.tsv"]}
    production.update({str(p.relative_to(BASE)):sha(p.read_bytes()) for p in (BASE/"his").glob("*.tex")})
    occurrences=table("records/research/CH03_ALL_IDEA_OCCURRENCE_DECISIONS.tsv")
    leafs=table("records/research/CH03_MANUSCRIPT_CLAUSE_CENSUS.tsv")
    assert len(occurrences)==51 and len(leafs)==30
    assert len({r["occurrence_id"] for r in occurrences})==51
    by_id=defaultdict(list)
    original_tables={}
    for r in occurrences:
        by_id[r["source_id"]].append(r)
        p=r["source_file"]
        if p not in original_tables: original_tables[p]=table(WORK/p)
        a=original_tables[p][int(r["source_line"])-2]
        assert a["id"]==r["source_id"],r
        assert a["what_the_reader_learns"]==r["statement"],r
        assert a["example_and_what_it_computes"]==r["example"],r
        assert a["cotes_scans"]==r["cotes_scans"],r
    assert len(by_id)==17 and all(len(v)==3 for v in by_id.values())
    assert set(by_id)=={x[0] for x in IDEAS}
    assert all(len({(r["statement"],r["example"]) for r in rs})==1 for rs in by_id.values())

    # Substantive judgments below are manual; literal joins only validate provenance.
    idea_audit=[];idea_links=[];insertions=[]
    for ix,(sid,targets,disposition,source_state,ranges,action,ownership,snippet) in enumerate(IDEAS,1):
        for target in targets: assert target in labels,target
        source_rows=by_id[sid];first=source_rows[0]
        if sid=="B-SK:canonical-K3-mark": coverage="known result present; requested proof mechanism/example missing"
        elif sid=="B-SK:pg-zero-Quot": coverage="local proved clause present; proposed global/low-K² route and pending status missing from printed tail"
        else: coverage="mathematical idea and specified example present at stated scope"
        idearow=dict(destination_id="CH03-EDITORIAL-IDEA-"+str(ix).zfill(2),source_id=sid,
            occurrence_count=len(source_rows),exact_recorded_idea=first["statement"],
            exact_recorded_example=first["example"],cotes_scans=first["cotes_scans"],
            current_math_coverage=coverage,current_clause_judgment=disposition,
            current_source_locator=source_state,
            actual_targets=";".join(targets),
            target_locations=";".join(labels[t]["file"]+":"+str(labels[t]["line"]) for t in targets),
            current_prose_read_scope=ranges,ownership_boundary=ownership,
            required_or_optional_action=action,
            proposal_status="editorial proposal only; no admission or current-check event")
        idea_audit.append(idearow)
        insertions.append(dict(destination_id=idearow["destination_id"],source_id=sid,
            target=targets[0],source_file=labels[targets[0]]["file"],
            placement="at the topic transition before the indicated result; exact root placement review required",
            current_locators=source_state,proposed_tex=snippet,
            additional_fragment="BV_MECHANISM_PROPOSED.tex" if sid=="B-SK:canonical-K3-mark" else
                "PENDING_SCOPE_PROPOSED.tex" if sid=="B-SK:pg-zero-Quot" else "",
            applied="no"))
        for r in source_rows:
            idea_links.append(dict(r,editorial_destination=idearow["destination_id"],
                original_record_fields_checked="id;what_the_reader_learns;example_and_what_it_computes;cotes_scans",
                original_file_sha256=INPUTS[r["source_file"]],
                current_clause_judgment=disposition,current_source_locator=source_state))
    tsv("IDEA_AUDIT.tsv",idea_audit)
    tsv("IDEA_OCCURRENCE_LINKS.tsv",idea_links)
    tsv("IDEA_INSERTIONS.tsv",insertions)
    write("BV_MECHANISM_PROPOSED.tex",BV_MECHANISM)
    write("PENDING_SCOPE_PROPOSED.tex",PENDING_SCOPE)
    write("OPENING_PROPOSED.tex",OPENING)

    anchors={};finding_rows=[];findings_main=[];findings_repairs=[]
    for fid,title,owner,targets,sentence,limit in FINDINGS:
        for t in targets:
            assert t in labels and t in formal,t
            if t not in anchors:anchors[t]=proof_anchor(t,texts,labels)
        proofrefs=[]
        for t in targets:
            kind=formal[t]["kind"].capitalize()
            proofrefs.append(kind+r"~\ref{"+t+r"}, proof on page~\pageref{"+anchors[t]["proposed_proof_label"]+"}")
        rendered=r"\textbf{"+title+".} "+sentence+" See "+("; ".join(proofrefs))+".\n"
        (findings_repairs if fid in {"young-normalization-correction","spink-boundary-correction",
           "elliptic-aut-correction","incidence-repair","moretti-degree-completion"} else findings_main).append(rendered)
        evidence=unique(v for t in targets for v in split(formal[t].get("evidence","")))
        statuses=unique(formal[t].get("mathematical_status","") for t in targets)
        finding_rows.append(dict(finding_id=fid,title=title,ownership=owner,
            proposed_status_sentence=sentence,exact_current_mathematical_status=" | ".join(statuses),
            result_labels=";".join(targets),
            current_statement_locations=";".join(labels[t]["file"]+":"+str(labels[t]["line"]) for t in targets),
            proposed_proof_pageref_labels=";".join(anchors[t]["proposed_proof_label"] for t in targets),
            known_input_or_priority_limit=limit,existing_evidence=";".join(evidence),
            publication_text=rendered.strip(),
            status="proposal for integrated argument; no master admission; no absolute priority certification"))
    finding_tex=(r"\section*{Point classes, diagonals and finite cycle criteria}"+"\n\n"+
        "\n".join(findings_main)+
        "\n"+r"\paragraph{Corrections and additional arguments for known results.}"+"\n\n"+
        "\n".join(findings_repairs))
    write("NEW_FINDINGS_PROPOSED.tex",finding_tex)
    tsv("NEW_FINDINGS_STATUS.tsv",finding_rows)
    tsv("PROOF_ANCHORS_PROPOSED.tsv",list(anchors.values()))

    # All selected pages are reopened in both supplied, line-aligned editions.
    pages={};source_reads=[]
    for n in (51,53,55,57):
        for language in ("his_french","his_english"):
            p=WORK/"source"/language/"11"/f"11_scan{n:03}.tex"
            s=read(p);pages[(language,n)]=s
            matching=[r for r in HIS if r["page_file"]==p.name]
            source_reads.append(dict(cote="11",page_file=p.name,language=language,
                source_path=str(p.relative_to(WORK)),first_line=1,last_line=len(s.splitlines()),
                sha256=sha(s),read_scope="entire supplied page, this editorial task; not a new scan-image inspection",
                selected_ranges=";".join(r["first_line"]+"-"+r["last_line"] for r in matching),
                selection_decision="selected mathematical excerpt" if matching else
                    "read for generator indexing and blank relations heading; no additional quotation needed",
                privacy="mathematics only; no private or personal content selected",
                pagination="archive scanpage number; final margin contains the separate handwritten folio"))
    tsv("SOURCE_READS.tsv",source_reads)
    existing_his=table("HIS_PASSAGES.tsv")
    assert {r["id"] for r in HIS}.isdisjoint(r["id"] for r in existing_his)
    assert all(re.fullmatch(r"[A-Za-z0-9_-]+",r["id"]) for r in HIS)
    tsv("HIS_PASSAGES_PROPOSED.tsv",HIS,["id","cote","page_file","first_line","last_line","why","commentary"])
    leafby={r["clause_id"]:r for r in leafs}
    placements=[]
    for pid,target,where,joins,ideas in HIS_PLACEMENTS:
        assert target in labels
        source_leafs=[leafby[x] for x in split(joins)]
        placements.append(dict(id=pid,target=target,source_file=labels[target]["file"],
            placement=where,marker=r"\hispassage{"+pid+"}",
            exact_census_clauses=joins,source_ids=ideas,
            original_eids=";".join(unique(x for r in source_leafs for x in split(r["eids"]))),
            inventory_rows=";".join(unique(x for r in source_leafs for x in split(r["inventory_rows"]))),
            admission="proposal only; excerpt verifies source meaning, not theorem proof"))
    tsv("HIS_PLACEMENTS.tsv",placements)
    read(WORK/"source/tools/fill_his.py")
    read("tools/hislayer.sty")
    previews=[];extraction=[]
    for r in HIS:
        n=int(re.search(r"scan(\d+)",r["page_file"])[1])
        fr=excerpt(pages[("his_french",n)],r)
        en=excerpt(pages[("his_english",n)],r)
        for k,t in (("French",fr),("English",en)):
            assert balance(t),(r["id"],k)
            extraction.append(dict(id=r["id"],language=k,
                source_file="source/"+("his_french" if k=="French" else "his_english")+"/11/"+r["page_file"],
                first_line=r["first_line"],last_line=r["last_line"],text_sha256=sha(t),
                exact_selection="fill_his.py CRLF/split/range/comment/scanpage convention",
                privacy_check="mathematical formulas and verification annotations only"))
        previews.append("\n".join([public_header([r]),r"\begin{hisfrench}",fr,r"\end{hisfrench}",
            r"\begin{hisenglish}",en,r"\end{hisenglish}",r"\end{hisblock}",r"\begin{hiscommentary}",
            r["commentary"],r"\end{hiscommentary}",""]))
    preview="\n".join(previews)
    assert balance(preview)
    write("HIS_PREVIEW.tex",preview)
    tsv("HIS_EXTRACTION_VALIDATION.tsv",extraction)


    # Every current formal environment gets a deliberate editorial disposition.
    direct={t:fid for fid,_,_,ts,_,_ in FINDINGS for t in ts}
    known_external={
      "prop:ch03-pure-tensor-input","prop:ch03-finite-field-parity",
      "prop:ch03-minimal-rectangle-kimura","known:ch03-distinguished-abelian",
      "lem:ch03-torsion-translations","cor:ch03-hyperelliptic-marks",
      "known:ch03-spink-relations","ex:ch03-fermat","known:ch03-all-powers-nilpotence",
      "known:ch03-voisin-conditional-kuga-satake","known:ch03-heisenberg-abelian-motives",
      "known:ch03-moretti-rational-incidence","known:ch03-moretti-primitive-families",
      "known:ch03-moretti-constant-cycle","known:ch03-incidence-degree-functional",
      "known:ch03-moretti-explicit-degrees","known:ch03-modified-cohomology-threshold",
      "known:ch03-modified-products-marks","known:ch03-moonen-yin-bounds",
      "known:ch03-voisin-eventual-vanishing","known:ch03-hilbert-k3-modified-diagonal"}
    documentary={
      "def:ch03-pointed-partitions":"definition, not a new theorem",
      "def:ch03-prescribed-kuga-satake-target":"definition recording every target choice, not an existence theorem",
      "rem:ch03-finite-bound-scope":"explicit limitation on coefficient input and Chow decision",
      "rem:ch03-universal-cycle-proof-status":"literature proof-status qualification, not a new geometric theorem",
      "ex:ch03-fermat-character-control":"exact recomputation supporting the known arithmetic example; no new global nonvanishing claim"}
    coverage=[]
    for r in {v["label"]:v for v in formal.values()}.values():
        t=r["label"];file=Path(r["source_file"]).name;line=labels[t]["line"]
        if t in direct: home=direct[t];role="principal statement or named distinct method in findings"
        elif t in known_external:home="";role="known external result or exact known consequence; not listed as a new project theorem"
        elif t in documentary:home="";role=documentary[t]
        else:
            role="proof ingredient, example or refinement within a named project-owned argument; no separate novelty assertion"
            if file=="03_diagonal_graphs.tex":
                home="geometric-diagonal-calculus" if line<326 else "full-pairing-presentation" if line<451 else "pairing-dimension-formulas"
            elif file=="03_chow_finite_criteria.tex":
                home="finite-rational-criterion" if line<624 else "effective-power-cutoff"
            elif file=="03_parity_mixed_tensors.tex":home="full-motive-parity"
            elif file=="03_even_and_finite_field.tex":home="finite-rational-criterion"
            elif file=="03_abelian_markings.tex":home="abelian-mark-classification"
            elif file=="03_abelian_quotients.tex":home="quotient-albanese-section"
            elif file=="03_geometric_criteria.tex":home="curve-surface-criteria"
            elif file=="03_products_parity.tex":home="products-not-diagram-parity"
            elif file in {"03_k3.tex","03_kummer_examples.tex"}:home="k3-determinant-boundary"
            elif file=="03_nilpotence_kuga_satake.tex":home="critical-projector-retraction"
            elif file in {"03_incidence_repair.tex","03_super_kummer_extension.tex"}:home="incidence-repair"
            elif file=="03_conditional_kuga_satake.tex":
                home="full-ks-recovery" if line<591 else "ks-quadratic-data" if line>=895 and line<1194 else "ks-component-specialization"
            elif file=="03_moretti_incidence.tex":home="integral-incidence-bound"
            elif file=="03_quot_coefficient.tex":home="quot-local-six-twelve"
            else:raise AssertionError(("unassigned formal environment",t))
        coverage.append(dict(label=t,source_file=r["source_file"],actual_line=line,
            kind=r["kind"],editorial_role=role,finding_id=home,
            exact_current_mathematical_status=r["mathematical_status"],
            existing_evidence=r["evidence"],actual_exposure=r["actual_exposure_and_boundary"],
            note="No source-provenance classification is inferred from a label prefix; dispositions are explicitly enumerated or individually grouped above."))
    assert len(coverage)==103
    tsv("FORMAL_RESULT_COVERAGE.tsv",coverage)

    # Root's already-applied header repair is read, not repeated or modified.
    read("records/PASSAGE_HEADER_HISTORY.jsonl")
    read("code/passage_headers.py");build=read("code/build.py");parallel=read("code/build_parallel.py")
    header_rows=[]
    for r in existing_his:
        body=read("his/"+r["id"]+".tex");actual=body.splitlines()[0]
        expected=public_header([x for x in existing_his if x["id"]==r["id"]])
        assert actual==expected,(r["id"],actual,expected)
        header_rows.append(dict(id=r["id"],actual_heading=actual,expected_public_heading=expected,
            status="root correction already applied; content and commentary retained by root receipt",
            retains_metadata="HIS_PASSAGES.tsv retains cote/page_file/first_line/last_line",
            future_build_guard="both build scripts run passage_headers.py immediately after supplied fill_his.py"))
    for name,s in (("build.py",build),("build_parallel.py",parallel)):
        assert "passage_headers.py" in s and s.index("fill_his.py")<s.index("passage_headers.py"),name
    assert r"\newcommand{\hisneedspace}" in read("tools/hislayer.sty")
    tsv("HIS_HEADER_AUDIT.tsv",header_rows)
    write("HIS_HEADER_REPAIR_PLAN.md",
"""# Reader passage headings — exact audit and maintenance plan

The supplied filler renders the internal page filename, line range and repository URL.
Root has now corrected all five existing generated headings and added a postprocessing
step after the supplied filler in both build scripts. This packet does not edit either
program, the original source editions, existing passages or the metadata table.

The public form is: Grothendieck, Montpellier archive, cote 11, p. 051.
For a passage spanning pages, preserve their reading order and print one cote/page
locator per row. The displayed number is the archive's page/scan number, not an
unverified reconstruction of the handwritten folio. The selected pages also carry
separate marginal folio numbers, which remain in the exact source transcriptions.

The precise file and line ranges remain in HIS_PASSAGES.tsv. Regeneration must run
the original fill_his.py and then the root-owned code/passage_headers.py.
The latter verifies the expected first line and changes only that heading.
The existing root history records the before/after hashes and equality of all text
after the first newline. No further production repair is proposed unless that guard
fails on a later build. New passages in this packet use the same public-heading
postprocessing in their review preview, while their French and English bodies follow
the supplied filler's extraction conventions exactly.

Root has also installed the minimum-space rule in tools/hislayer.sty. Its existence
is verified here; the reader's rendered-page inspection remains root's separate
record, not an inspection performed by this editorial script.

Integration checks: three unique new passage IDs; seven metadata columns unchanged;
all ranges valid in both editions; commentary immediately follows its passage;
generated body text equal to the selected source lines; no filename, line range or
repository URL in the displayed heading; no quotation marker added to the main edition.
""")

    bv=WORK/"tmp_sources/beauville_voisin2004_primary_bivariant.pdf"
    expected_bv="4860f32a7875f805a8a17f2e98d20441d4ac8eb7a91f1529a9586899254f60a7"
    assert sha(bv.read_bytes())==expected_bv
    primary=dict(author="Beauville, A., and Voisin, C.",year=2004,
        title="On the Chow ring of a K3 surface",journal="Journal of Algebraic Geometry 13, 417–426",
        bibliography_key="BCE-BeauvilleVoisin2004",
        file=str(bv.relative_to(WORK)),sha256=expected_bv,
        opened_scope="PDF physical pages1–8 / printed417–424 text layer, this editorial task; required complete proof passages printed418–423",
        used_exact_locators="section2.1; Lemma2.5; Proposition2.6; Lemma3.6; sections3.7–3.11",
        used_scope="complex projective K3; rational/elliptic curve construction of canonical point and local seven-term identity",
        omitted_scope="No full-paper audit claimed. The opening of section4/Proposition4.2 on pp423–424 was seen incidentally; continuation not claimed.",
        editorial_caution="Write the symmetric sum o1 H2 H3+H1 o2 H3+H1 H2 o3; do not reproduce the repeated summand in the printed shorthand.",
        purpose="fill the specified known-proof-mechanism IDEA gap; no new result or proof-priority claim",
        actor="/root/inventory; "+SETTINGS)
    write("PRIMARY_READ_RECEIPT.json",json.dumps(primary,ensure_ascii=False,indent=2)+"\n")

    # Technical validation is not a mathematical proof check.
    main_fragments={"OPENING":OPENING,"NEW_FINDINGS":finding_tex,"BV_MECHANISM":BV_MECHANISM,
                    "PENDING_SCOPE":PENDING_SCOPE}
    main_fragments.update({"IDEA-"+str(i):row["proposed_tex"] for i,row in enumerate(insertions,1) if row["proposed_tex"]})
    known_new_labels={r["proposed_proof_label"] for r in anchors.values()}
    reference_rows=[]
    bib=read("TOME_references.bib")
    bibkeys=set(re.findall(r"@\w+\s*\{\s*([^,\s]+)",bib))
    for name,s in main_fragments.items():
        assert balance(s),name
        for t in re.findall(r"\\(?:eqref|ref|pageref)\{([^}]+)\}",s):
            assert t in labels or t in known_new_labels,(name,t)
            reference_rows.append(dict(fragment=name,target=t,
                status="proposed proof anchor; insert before compiling" if t in known_new_labels else "existing integrated label"))
        for cite in re.finditer(r"\\cite\w*\s*(?:\[[^\]]*\]\s*)*\{([^}]+)\}",s):
            for key in cite[1].split(","):assert key.strip() in bibkeys,(name,key)
        assert not re.search(r"IDX-\d|CH03-F\d|CH03-IDEA-|source/|records/|checkpoint|worker|\.tex\b|\.tsv\b",s),name
    tsv("REFERENCE_VALIDATION.tsv",reference_rows)
    quotes=[]
    for name,s in main_fragments.items():
        for (language,n),source in pages.items():
            size=10 if language=="his_french" else 25
            matches=quote_matches(s,source,size)
            quotes.append(dict(fragment=name,source=language+"/11/"+f"11_scan{n:03}.tex",
                threshold_words=size,matches=len(matches),match_details=json.dumps(matches,ensure_ascii=False)))
    assert not any(r["matches"] for r in quotes),"main prose has a source quotation candidate"
    tsv("QUOTE_AUDIT.tsv",quotes)

    for p,h in protected.items():assert sha((BASE/p).read_bytes())==h,p
    for p,h in production.items():assert sha((BASE/p).read_bytes())==h,p
    validation=dict(
        original_idea_occurrences=51,distinct_idea_destinations=17,
        exact_original_record_field_matches=51,paired_manuscript_census_clauses=30,
        substantive_idea_gaps=["B-SK:canonical-K3-mark: known proof mechanism/example absent",
            "B-SK:pg-zero-Quot: global route/low-K² example/pending consequences absent from integrated tail"],
        main_proposal_quotation_candidates=0,quote_scope="four reopened pages in each of two languages; not a whole-book quotation audit",
        selected_reader_passages=3,exact_language_extractions=6,
        proof_page_anchors_proposed=len(anchors),current_labels_all_resolve=True,
        findings_entries=len(finding_rows),integrated_formal_environments_disposed=len(coverage),
        root_existing_his_headers_validated=len(header_rows),
        root_both_build_scripts_normalize_headers=True,root_minimum_space_rule_present=True,
        no_global_Bloch_result_admitted_or_listed_as_established=True,
        no_production_or_master_change=True,no_new_mathematical_check_event=True,
        limits="Editorial/content scope audit. No typeset review or mathematical admission is performed by this generator.")
    write("VALIDATION.json",json.dumps(validation,ensure_ascii=False,indent=2)+"\n")
    report=f"""# Chapter3 editorial completion proposal

Saved {now}. Editorial proposals only; all original consolidated packets and masters
remain unchanged. The integrated Chapter3 input graph is pinned in the receipt.
The unintegrated global surface draft is excluded from the opening and established
findings, including after the separate root universality delta.

## Opening and findings

CH03_EDITORIAL_OPENING_PROPOSED.tex offers two depths: six main-result paragraphs
followed by seven precise structural steps. It includes the finite rational and
effective criteria, distinct full-motive parity construction, abelian/quotient marks,
curve/regular-surface/K3 boundaries, incidence, and conditional full Clifford tails.
Known FF conclusions and initial KS existence premises are explicit.

CH03_EDITORIAL_NEW_FINDINGS_PROPOSED.tex contains {len(finding_rows)} entries with
descriptive titles and exact statuses. External statements do not become project-owned
because a new proof is supplied. Corrections and additional arguments for known results
form a separate group; the full primary credit and present proof receipts are in the
status table. There is no claim of absolute literature priority. The103-row formal-result
coverage annex assigns every integrated environment to an entry, an expressly known
external input, a definition, or a documentary/scope qualification.

Condition9 asks for the **page of the proof**, not merely the theorem page.
Therefore the proposed findings use {len(anchors)} new proof anchors with an exact
source hash, insertion line and existing anchor text in
CH03_EDITORIAL_PROOF_ANCHORS_PROPOSED.tsv. These labels are proposed, not already
printed. Insert the reviewed labels before compiling the proposed findings; do not
substitute statement-page references silently. No chapter labels have been inserted
by this task. The phantomsection gives the proof page its own hyperlink destination.

## The17 IDEA destinations and51 preserved occurrences

Every original IDEA row was checked at its exact file/row against all four substantive
fields; each of the17 distinct records has three occurrences, retained individually.
The audit judges the actual clauses and the requested example, not target-label presence.

Fifteen topics have their mathematical idea and specified example stated at the reviewed
scope. Two need content:
1. **Canonical K3 mark:** the result is known and cited, but its rational/elliptic construction,
relative cube and invariant vertical remainder explanation are absent. The proposed short
credited mechanism uses a fresh bounded opening of Beauville–Voisin printed418–423.
2. **Proposed pg-zero Quot route:** the local6/12 proposition is printed and conditional.
The global fixed-determinant/two-output route, low-K² example and pending global/motivic
consequences still need a clearly headed paragraph. The proposal marks all those global
claims pending and does not use them in the chapter.

Existing cote/page markers occur only in the diagonal-calculus unit. Two ideas have
explicit local source context, two have an earlier but incomplete local bridge, and
thirteen need a nearby locator. The17-row audit gives the precise dispositions rather
than counting a distant chapter-level marker as complete. The insertion proposals
expressly distinguish the manuscript's point/diagonal question from later Kimura,
Moretti, FF, KS and Quot developments. They do not attribute those modern theorems
to the author of the manuscript.

## Reader passages and actual source reads

Both supplied line-aligned editions of cote11 pages051,053,055,057 were reopened in full:
eight files, with exact hashes and read ranges recorded. No new facsimile inspection is
claimed. Three mathematical excerpts are proposed:
- page051, lines23–32: two-factor multiplication, spanning versus basis, extra-index correction;
- page055, lines17–25: equality loci, joined partitions and compatibility of prescribed marks;
- page057, lines7–16: connected excess, Euler coefficient and the visible verification marks.

The original French/English text is unchanged. The main edition receives no quotation.
The seven-column passage table and exact source-extraction semantics match the supplied
filler; all six extracts have balanced TeX braces/environments. The preview is reader-only,
not an actual production input. No personal or private passage was selected.

Root has already repaired all five old passage headings and made the repair part of both
build scripts, with a minimum-space guard in the reader layer. This task validates the
exact public cote/page form, retains file/line provenance in metadata, and proposes the
same form for the three new passages. The header audit/plan records root's action rather
than claiming this task changed it or independently inspected the rendered pages.

## Mechanical validation and limits

All existing references and citation keys resolve; proposed proof anchors are separated
from existing labels. No10-word French or25-word English quotation candidate was found
against the eight reopened source-page texts in the proposed main-edition prose.
This is a bounded editorial check, not a whole-book quotation test or a proof certificate.
No master status, statement, inherited check, current check, production chapter, front matter,
bibliography, existing passage or frozen proposal has been changed. Integration, TeX layout
and chapter admission remain root decisions.
"""
    write("REPORT.md",report)
    for p,h in protected.items():assert sha((BASE/p).read_bytes())==h,p
    for p,h in production.items():assert sha((BASE/p).read_bytes())==h,p
    receipt=dict(at_utc=now,actor="/root/inventory",configuration=SETTINGS,
        action="separate reviewable editorial proposals only",
        frozen_consolidated_receipt=FROZEN_RECEIPT_SHA,
        prior_frozen_and_master_before_after_equal=protected,
        production_before_after_equal=production,
        input_hashes=INPUTS,output_hashes=OUTPUTS,
        code_sha256=sha(Path(__file__).read_bytes()),validation=validation,
        no_mathematical_admission=True,no_status_changes=True,
        source_originals_copied="only three expressly selected paired reader excerpts; no whole source page or external primary copied",
        external_primary_opening=primary,
        followup="Root may integrate approved prose/markers/anchors and then typeset; frozen consolidated packet remains unchanged.")
    write("RECEIPT.json",json.dumps(receipt,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"receipt_sha256":sha((REC/(PREFIX+"RECEIPT.json")).read_bytes()),
                      "outputs":len(OUTPUTS),"ideas":17,"occurrences":51,"findings":len(finding_rows),
                      "reader_passages":3,"proof_anchors":len(anchors),
                      "production_unchanged":True},indent=2))

if __name__=="__main__":
    main()





