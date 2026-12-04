import csv
from pathlib import Path
p=Path('deliverables/audit/PART_E_root_forms_rows.tsv')
with p.open() as f:
 r=csv.DictReader(f,delimiter='\t'); fields=r.fieldnames; rows=list(r)
data='''050|pass|Indexed local residual coverage is distinguished from partition alone; the earlier carrier theorem supplies the full equivalence.
051|pass|Order recovery uses nonempty residuals and the incidence-local coverage condition, with infinite-tail counterexamples retained.
052|pass|The finite indexed criterion and the duplicate-label obstruction are explicitly worked in the indexed-figure subsection.
053|revision requested|Inverse-image construction needs the inclusion and surjection factorization and typed image formulas, beyond the existing residual survival example.
054|revision requested|Surjective inverse image is explained; the full inclusion direct-image operation and its unit convention are requested.
055|revision requested|Inclusion direct image, its left inverse, and the relative-unit identity are missing from the original draft and requested from the author.
056|revision requested|The projection formula and treatment of the ambient versus relative unit need explicit statement and a finite computation.
057|revision requested|Factorization through image, relative complement, and operation types need completion near the existing pullback paragraph.
058|pass|The interval restricted to endpoints explicitly retains two point carriers while its former top residual vanishes; whole-figure and elementary operations are distinguished.
059|revision requested|The product-with-fixed-figure operation needs a worked non-elementary image, rather than only the more general elementary-image discussion.
060|revision requested|Geometric substore restrictions and cofinal subdivision as a proposed condition are absent from the draft and requested.
061|revision requested|Inheritance by an incidence-lower subset and redundancy of the separate carrier-retention clause need the explicit proof.
062|revision requested|Associated subworkshop and preservation of admitted unions and nonempty intersections need explicit construction and typed bounds.
063|revision requested|Inheritance of locus hypotheses when all loci are retained is requested; the restrictive morphism proposal itself is present.
064|pass|The elementary join extension has compatibility and admission conditions, a finite counterexample to monotonicity alone, and the exact binary-intersection formula.
065|pass|Principal face isomorphisms are stated and used to preserve elementary structure; the unrestricted whole-figure pullback is kept separate.
066|pass|The restriction to each admitted figure is proved an order isomorphism while global injectivity and reflection are separately qualified.
067|revision requested|The implication from injectivity plus full-refinement reflection to open-refinement reflection needs the short carrier proof; support reconstruction needs an explicit cross-reference.
068|pass|All four external support axioms are stated, including nonempty residuals and the full principal partition.
069|pass|The indexed criterion constructs the principal set figure and proves incidence and disjointness preservation.
070|pass|The open-refinement proof excludes residuals of every proper target face and forces containment in the top residual.
071|revision requested|Normalization and the distinction between faithfulness and set realization need explicit definitions and the later retraction needs its mathematical qualification.
072|revision requested|Full-shadow support and failed reflection are covered; the proposed distance-threshold geometry must also be identified as unverified.
073|pass|The maquette construction and singleton residual mechanism are present; the pseudosegment faithfulness retraction is assigned to the preceding requested addition.
074|pass|Residual polarity is defined on elementary objects and distinguished from incidence-lower strong supports.
075|pass|The strong cosupport uses all faces; the canceled identification with residual cosupport is rejected, and the maquette powerset comparison is explained.
076|pass|Complete ortholattice operations are defined once with intersections, closed unions and involutive polarity; distributivity is not inferred.
077|pass|The locus comparison uses residual locus shadows and the stated detection hypothesis; missing superscript in the source is not propagated.
078|pass|The support comparison is proved by orthogonality tests and density, with the discrete-locus powerset case separated.
079|pass|The hoped-for full set representation is treated as a stronger false inference, not silently promoted to a theorem.
080|pass|The order embedding is proved by recovering membership from residual containment and testing against a polar presentation.
081|pass|The finite five-cycle realization supplies a worked failure of intersection preservation with shared auxiliary pair-points.
082|pass|The missing exterior witness is exposed by the two-object normalized faithful example and the positive full-faithfulness condition.
083|pass|Boundary and exterior witness cases are distinguished in the proof of exact constructible images.
084|pass|The formula for entire closed figures uses disjointness from every face, not only the top residual.
085|pass|Constructibility means double polarity of a subset of one admitted figure, and full faithfulness is relative to that workshop.
086|pass|The two-case witness proof establishes exact image of a constructible support under full faithfulness.
087|pass|The local Boolean calculus includes arbitrary joins, nonempty meets and relative complements, with the relative unit stated.
088|pass|The support axiom is isolated as an extra condition and explicit finite orthosets distinguish it from automatic lattice identities.
089|pass|The transition to interval stores, reconstruction and support-axiom countermodels follows the manuscript's three mathematical questions.
090|pass|Point and interval objects, endpoint incidence and open refinement are fully defined; density is needed only for literal residual realization.
091|pass|Formal interval symbols survive empty point interiors, and positional disjointness is distinguished from literal set disjointness in a partial order.
092|pass|The carrier, exchange and orthogonality axioms are checked by endpoint cases, and loci are the point symbols.
093|pass|The direct locus-detection criterion is retained; the two-point antichain refutes the unqualified endpoint-cut shorthand.
094|pass|Totality is proved equivalent to full-shadow faithfulness; density is separately required for reconstruction from loci.
095|pass|Compatibility of distinct objects is positional orthogonality, allowing a shared endpoint while excluding overlap of top pieces.
096|pass|Endpoint chains and consecutive selected intervals give the finite compatibility criterion.
097|pass|The full alternating interstitial flag is defined and the finite figure count and incidence components are computed.
098|revision requested|The classification is present through alternating paths, but the explicit positional ordering of connected blocks is requested with the prefigure addition.
099|revision requested|The flag-of-flags component parametrization needs the explicit converse and uniqueness argument beyond the current component observation.
100|revision requested|The 2^(n-1) figure count is worked; H is mentioned but its exact endpoint formula and proof need the requested addition.
101|revision requested|The four H-dependent interval support formulas need explicit general statements, not only the diamond example.
102|revision requested|The exterior interval witness proof under H is requested, including the extremal endpoint case.
103|pass|The five-object branching example corrects the canceled singleton computation and preserves the valid larger closed-interval counterexample.
104|revision requested|The connected prefigure parametrization F_T minus selected outer endpoints is requested explicitly.
105|pass|The two intervals with missing shared vertex and an isolated point compute closure vertices, component endpoints and the five degree types.
106|pass|The revised degree convention is separated from the earlier component-boundary convention; positional inequalities are given by the interval formulas.
107|revision requested|The two strengths of positional separation at a shared endpoint need explicit statements and examples.
108|revision requested|The converse component classification must include either order of the two pieces and the stronger missing-shared-point condition.
109|revision requested|The connected pair parametrization and distinction between closedness and ambient openness require fuller treatment.
110|revision requested|The extremal-point openness convention needs a stated topology or a qualified programme status; the empty prefigure must be included in the component classification.
111|pass|Support splitting over incidence components is separated from endpoint-dependent individual support formulas.
112|revision requested|The H-dependent elementary support formulas are requested; composition itself is already separately proved for arbitrary posets.
113|pass|An omitted point or gap interval supplies the separating witness used for component-support splitting.
114|pass|The argument tests a candidate on one side against the polar of that component; the order separation mechanism is explained.
115|pass|Equal cosupports prove interval composition in every poset, with no unnecessary endpoint hypothesis.
116|revision requested|Composition is proved, but the named irredundant reduction and its support interpretation need explicit definition.
117|revision requested|Uniqueness of the irredundant representative under H needs recovery from maximal interval and point objects and endpoint membership.
118|revision requested|Least closed constructible support and reappearance of a redundant vertex under closure need the missing construction and example.
119|pass|The five vertex types use retained membership, not the erroneous repeated closure formula in the source.
120|pass|The degree/retention table is explicit and the interval versus completed-segment distinction is respected.
121|pass|Composed skeleton, added endpoint flag and retained choices reconstruct the worked two-interval/isolated-point example.
122|pass|The skeleton paragraph partitions vertices into internal, outer-boundary and isolated classes and specifies the two retained choices.
123|pass|Separated skeleton segments and the empty skeleton for pure points are included in the full parametrization.
124|pass|Retained point and interstitial interval reconstruction formulas are stated and evaluated on the example.
125|revision requested|The general reconstruction is present; its irredundant specialization and uniqueness need the requested reduction paragraph.
126|revision requested|Complement within a fixed flag is illustrated, but the direct flag encoding and no-unused-vertices condition need explicit formulation.
127|revision requested|The exact cosupport formula, complementary flag positions plus two exterior positional regions, is requested with its no-unused-vertices hypothesis.'''
for line in data.splitlines():
 n,v,e=line.split('|',2)
 sec='sec:workshop-morphisms' if 60<=int(n)<=67 else 'sec:workshops'
 rows.append(dict(zip(fields,['READING',f'156-8/156-8_scan{n}.tex',sec,v,'Full French page read independently: '+e])))
assert len({(r['record'],r['row_key']) for r in rows})==len(rows)
with p.open('w') as f:
 w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
print(len(rows),'authored per-page audit rows; all 124 pages of156-8 accounted for')
