import csv
from pathlib import Path
p=Path('deliverables/audit/PART_E_root_forms_rows.tsv')
with p.open() as f:
 r=csv.DictReader(f,delimiter='\t'); fields=r.fieldnames; rows=list(r)
data='''002|pass|Class distinctions and the tentative tame-to-spatial/faithful implications are kept separate from the proved reconstruction theorem.
003|pass|Boolean distributivity, atomic support and uniqueness of a locus are distinguished; private administrative content is omitted.
004|pass|The conditional class diagram is treated as a programme, with no deduction of the unverified inclusions.
005|pass|The formal point/interval construction gives all incidence and refinement formulas with endpoint types distinguished.
006|pass|The endpoint-collapse exception is excluded by open refinement in the proof of orthogonality heredity.
007|pass|Compatibility is proved by endpoint intersection cases and finite prefigures are positional chains.
008|pass|Finite-figure scope and the need for exterior ray symbols in complements are explicit.
009|pass|The ray construction uses nonminimal and nonmaximal endpoints, distinct from later endpoint-deletion rays.
010|pass|The five-point order example refutes naive support inclusion as a test for abstract ray refinement, even without global extrema.
011|pass|Ray positional separation and the left/right endpoint tests are included in the enlarged-store calculation.
012|pass|All ordinary open refinements are tested; the immediate-predecessor warning prevents replacing them by interval tests alone.
013|revision requested|Generalized endpoint flag is described, but the explicit no-unused-vertices condition is requested with the ordinary-flag encoding.
014|revision requested|Complement and composition are present; the endpoint-status table is requested to make lost and returning vertices explicit.
015|pass|The composition identity is proved once and used to remove retained internal vertices, with raw shadows distinguished from supports.
016|revision requested|The general complementary-shadow formula and its endpoint qualifications are requested with the earlier exact cosupport unit.
017|pass|Bounded ordered segments and deletion of chosen endpoint markers supply the uniform four-type bookkeeping.
018|revision requested|The revised endpoint convention needs the explicit degree-one extremal status table.
019|revision requested|The semi-evanescent return under double complement needs an explicit finite computation or table.
020|revision requested|Endpoint-status duality and complementary-shadow formula need the requested complete statements; no unqualified equality is accepted.
021|revision requested|Recovering a raw open shadow must distinguish full-refinement-maximal isolated points from open-maximal retained endpoints.
022|pass|The finite Boolean theorem includes complements relative to the full flag and explains the closed-union and intersection mechanisms.
023|pass|The 2^(2n+1) count uses n intervals; common finite flags are limited to finite commensurable families.
024|pass|Removing the lower endpoint keeps its incident intervals as left rays, including minimal remaining endpoints.
025|pass|The singleton-endpoint and both-endpoints-deleted conventions retain formal nonzero ray and whole-region objects.
026|pass|The empty-base whole-region object and four endpoint choices are explicit and not confused with an empty workshop.
027|revision requested|The induced open-shadow substore and its point-poset reconstruction are requested, with the existing diamond separating polar support.
028|revision requested|The corrected predecessor/successor conditions are already present; the lexicographic-sum reconstruction needs explicit treatment.
029|pass|Disjoint-union orders, cross orthogonality and componentwise figure/support operations are stated.
030|revision requested|Failure of the categorical coproduct is worked; decomposition by refinement-connected components still needs the cross-disjointness hypothesis.
031|revision requested|Carrier closure is stated, but the open-shadow substore proof needs the common-figure uniqueness argument.
032|revision requested|The triangle carrier counterexample is fully computed; the positive open-shadow exchange proof is requested alongside it.
033|pass|Compatibility plus disjointness retains carriers by the common-face rule and self-irreflexivity argument.
034|pass|Compactology is extra data, with finite principal ideals and full-refinement closure; local finiteness uses strong-disjointness tests.
035|pass|The locally finite workshop has the principal-local-finiteness admission condition; maximal compatible compact objects are defined by finite test counts.
036|pass|Testing principal figures gives finite ideals; formal rays distinguish the geometric choice from maximal algebraic compactology.
037|pass|Compact figures belong to the compact substore, whereas the full locally finite workshop is based on all objects.
038|pass|The terminology change is explained once at the section entrance and the chosen elementary-object convention is stable.
039|pass|An elementary object is distinguished from its whole principal incidence figure.
040|pass|Literal subset figures and separate-sort deployment are distinguished; the added reconstruction unit handles the latter.
041|pass|Residual supports are open-refinement-lower and are explicitly not assumed incidence-lower.
042|pass|Orthogonality of supports is stronger than empty intersection; the complete ortholattice operations are typed.
043|pass|Constructible support is closure of a bounded subfamily; arbitrary lattice-operation closure requires extra axioms.
044|pass|Deployment labels carry an independent incidence order, not the ambient support-lattice order.
045|pass|The nonzero orthogonal target labels give uniqueness of the support-containment carrier.
046|pass|Spatiality requires a monotone carrier map and top preservation for open refinement, with sufficiency imposed explicitly.
047|pass|The reconstruction target is typed as nonzero pairwise orthogonal support labels with an incidence order.
048|pass|Deployment injectivity supplies antisymmetry; the untyped weaker source formulation is rejected.
049|pass|Principal subdeployments recover carriers and exchange, while label orthogonality gives heredity; the strong face condition is retained.
050|pass|The shortened comparable-pair axiom is not used without the stronger typed target.
051|pass|The complete ortholattice definition and universally orthogonal radical are explicit.
052|pass|The principal-ideal polar formulas reconstruct every complete ortholattice, including the empty orthoset for the one-element lattice.
053|pass|Spatial figures have a separate arbitrary incidence order and nonzero pairwise orthogonal labels.
054|pass|Principal incidence subfigures, monotone containment maps and top-label disjointness define the universal workshop.
055|pass|The universal construction excludes zero labels and has every nonzero singleton deployment available.
056|pass|The computed support lattice identifies labels and turns deployment into the original ordered family.
057|pass|Incidence closure of the chosen family is distinct from the join-density needed to recover the base lattice.
058|pass|Both incidence-lower admission and join-dense top labels are explicit hypotheses of reconstruction.
059|pass|The beta lower-label map converts polars into complement by join-density, giving the inverse support identification.
060|pass|Principal subdeployments recover each original label and its incidence order; the chain/fork example shows why the order is necessary.
061|pass|Relations and their union extensions are defined, with orthogonality preservation separated from descent.
062|pass|The induced closed-support map is defined for every relation, without claiming functorial descent automatically.
063|pass|A two-point source with no orthogonal pair refutes the proposed automatic closure-descent identity.
064|pass|Complement preservation is separated from descent and only the valid one-sided inclusion is used.
065|pass|Injective direct image into a larger set preserves relative complement but fails ambient complement by the missing exterior point.
066|pass|The stronger faithful-density route requires equality after closure, not mere containment in a singleton support.
067|pass|Dense singleton coverage and preserved/reflected orthogonality are stated in full and shown to imply a lattice isomorphism.
068|pass|The exposition explains why the isomorphism repair is stronger than the intended general correspondence theorem.
069|pass|Pointwise orthogonality adjunction transfers all polar tests and proves descent without an orthogonality-preservation assumption.
070|pass|Closed test fibres characterize existence and their polars give the unique saturated adjoint; Boolean specialization is relation transpose.
071|pass|Join maps are determined by singleton-generated supports, with generator relations retained.
072|pass|The arbitrary-generator assignment is refuted, and the exact closure-relation condition replaces it.
073|pass|An adjoint of the induced lattice map is not substituted for generator agreement of the original relation.
074|pass|Saturated transpose is unique and involutive by equality of all orthogonality tests.
075|pass|Descent equivalence and the separate complement-preservation condition are treated in the corrected theorem and Boolean classification.
076|revision requested|Radical deletion is present; the complement-graph description needs the extra choice among isolated vertices and its singleton example.
077|pass|Deletion/adjoining of the universal radical is explicit and illustrated, separately from merging duplicate singleton supports.
078|pass|Complete ortholattice axioms and De Morgan operations are stated once and reused.
079|revision requested|The canonical singleton-support comparison needs its explicit preorder formula and separation qualification.
080|revision requested|Principal-ideal representation is proved; recovery of the canonical comparison and complement solely from orthogonality needs a short explicit connection.
081|pass|Faithful orthogonality plus join-density is the exact presentation criterion with both inverse maps stated.
082|pass|The lower-label inverse is closed by converting polar tests to complements and using join-density.
083|pass|The second inverse is proved by testing every extra generator against the polar of the original closed support.
084|pass|Trace injectivity and closure extension are stated as the equivalent smaller-presentation criterion.
085|revision requested|The lower-approximant detection test requires explicit membership in the dense subset; requested with the ray-density justification.
086|revision requested|The proof that dense orthogonality tests recognize a join needs the complement argument in the requested criterion paragraph.
087|pass|Trace equality forces equality with the join of lower generators; the duplicate-object example evaluates failure and success.
088|revision requested|The compatible-preorder variant of the detection criterion is requested explicitly, without confusing it with topological density.
089|pass|The Boolean relation example computes transpose through the empty-intersection condition on source and target pairs.
090|pass|Point, subset and support adjunction are related with both necessary descent identities retained.
091|pass|Universal quantification extends point adjunction; polarity invariance handles saturation.
092|pass|The converse uses descent before replacing raw images by values on closed supports.
093|pass|Generator agreement follows by applying descent to a singleton, and the relation/map reconstructions are explicit.
094|pass|Uniqueness is asserted for saturated values and support maps, not arbitrary raw representatives.
095|pass|The corrected correspondence theorem retains closed fibres, descent and generator agreement as distinct equivalent conditions.
096|pass|The proof sequence uses closed inverse images, singleton polar tests, and polarization to construct the transpose.
097|pass|Arbitrary joins plus singleton agreement recover descent by generation of each support.
098|pass|The orthogonality cograph has closed rows and columns and is clearly distinguished from the raw relation graph.
099|pass|Saturated composition is target closure of relational composition and agrees with composition of join maps.
100|pass|The identity is singleton closure; associativity and involutive contravariant transpose follow from the lattice-map correspondence.
101|pass|The coordinatewise OR product uses correctly typed coordinates; explicit finite obstructions separate product supports from all closed-section relations.
102|pass|Pointwise joins make the hom-poset complete; the Boolean-source case is an atomwise power with its own complement.
103|pass|Atomwise complement differs from complement of a whole direct image, and a worked relation exhibits the difference.
104|pass|Graph factorization is computed by projections and the general analogue is separately constrained by finite hom-space obstructions.
105|pass|The Boolean property table gives exact projection/row conditions and distinguishes nonempty meets from preservation of top.
106|pass|The table includes nonempty disjoint rows, totality and zero reflection, with finite example calculations.
107|pass|The general ortholattice failure of meet preservation is demonstrated rather than importing Boolean equivalences unconditionally.
108|pass|Top versus transpose zero reflection is proved, and complement preservation on both transpose maps gives inverse order adjunctions.
109|pass|Comparable-pair decomposition and the three orthogonal pieces are stated with the two required decomposition identities.
111|pass|The ten-element failure and a non-Boolean orthomodular example distinguish automatic orthomodularity from distributivity.
113|pass|The ten-element set family is listed and its failed decomposition computed without reproducing the misleading diagram edge.
115|pass|Admissible orthogonal families are characterized by complement preservation, with injectivity from nonzero orthogonal generators.
116|pass|A nonzero exterior piece is included and the zero exterior is omitted; the relative Boolean unit is kept distinct.
117|pass|The universal finite spatial support axiom is equated with orthomodularity, not with global Boolean distributivity.
118|pass|Residual labels use the corrected parent a and the join of its refining children.
119|pass|The joint Boolean criterion includes both decomposition equalities and admissibility of nonzero residual pieces, including exterior.
120|pass|A finite refinement flag requires one Boolean block for all levels, beyond separate pairwise assertions.
121|pass|The initial level A0 is retained in the residual family and zero residuals are omitted.
122|pass|The ten-element example refutes residual admissibility without adjacent decomposition equalities; the corrected criterion is proved.
123|pass|The unproved transitivity of strengthened commensurable refinement is not presented as an automatic order.
124|pass|Faithful versus fully faithful external support is distinguished; the global-completion problem motivates the partial calculus.
125|pass|Constructible supports retain an intrinsic identity while operations are limited to jointly commensurable families.
126|pass|The partial Boolean-algebra route is explained with its operation domains and the distinction from full polar completion.
127|pass|Localization at subdivision remains a question in the general workshop setting, with no unjustified poset or lattice embedding claim.
128|pass|The remaining programme names subdivision, tame workshops, saturation and morphisms as separate tasks with their current status.
130|revision requested|The new substore unit must cross-reference carrier-closed inclusions and explain that an admitted figure is an induced maquette.
131|revision requested|Strict residual full-refinement closure and broad residual compatibility need explicit treatment at the recorded morphism destination; support embedding needs separate density.
132|pass|The interval-to-endpoints pullback refutes elementary-or-null preservation; injective direct image is limited to relative complement.
133|pass|A partial function gives the common support action, with a three-point domain example and no automatic workshop descent claim.
134|pass|Null incidence is correctly treated as a relation that may fail transitivity, while null open refinement remains a least-element order.
135|pass|The kernel is open-lower; a two-object example refutes automatic polar closedness.
136|pass|Pointed composition and the exact excision universal property are stated; the general construction remains open.
137|pass|Maquette deletion is proved universal, retaining the induced transitive order in the three-element chain example.
138|pass|Fibrewise and total support coverage are compared under joint Boolean hypotheses; the countermodel separates mere absence of a witness.
139|pass|The independently recomputed four-object model refutes the locus/maximality converse under divisibility, and the canceled quotient condition is excluded.
140|pass|A two-chain identification distinguishes transitive quotient order from direct lifting of comparable pairs; the canceled proposal is not adopted.'''
morph=set(range(61,76))|set(range(89,109))|set(range(130,138))|{140}
for line in data.splitlines():
 n,v,e=line.split('|',2); sec='sec:workshop-morphisms' if int(n) in morph else 'sec:workshops'
 rows.append(dict(zip(fields,['READING',f'156-9/156-9_scan{n}.tex',sec,v,'Full French page read independently: '+e])))
assert len(data.splitlines())==135
assert len({(r['record'],r['row_key']) for r in rows})==len(rows)
with p.open('w') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
print(len(rows),'per-page rows; both late cotes fully independently read')
