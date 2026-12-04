import csv
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def write(name,header,rows,append=False):
 p=root/name
 with p.open('a' if append else 'w',newline='') as f:
  w=csv.writer(f,delimiter='\t')
  if not append:w.writerow(header)
  w.writerows(rows)
if __name__=='__main__':
 rows=[
 (2,'Begins the second Analysis situs draft with three nested kinds of objects.','Loci embed in multistrata, which embed in figures; the chosen multistrata are compared with generators of a topology or topos.','sec:figures-and-strata'),
 (3,'Defines deployment and the associated family of principal deployments.','A figure F has a lower set J(F) of incident multistrata, and its multideployment is the family of principal ideals below members of J(F).','sec:forms-order'),
 (4,'Warns against identifying an elementary figure with a singleton of multistrata.','The figure represented by X is the entire principal ideal below X, rather than the singleton {X}.','sec:forms-order'),
 (5,'Introduces large shadows using refinement and large multishadows using incidence.','The large shadow consists of multistrata refining F; the large multishadow is the family of large shadows of its incident multistrata, with two displayed formulas mistyped.','sec:figures-and-strata'),
 (6,'Restricts large shadows to loci and distinguishes small from large multishadows.','Small shadows are inverse images under L→M; their faithfulness is not assumed, and restriction of an arbitrary set-figure to L is only a partially defined operation.','sec:figures-and-strata'),
 (7,'Explains the information retained by a small multishadow.','The loci refining a figure need not be incident point strata; reconstruction from the multishadow requires a set-theoretic faithfulness hypothesis.','sec:figures-and-strata'),
 (8,'Lists incidence, refinement, subdivision, compatibility and disjointness.','Incidence implies refinement; compatibility means having a common incidence upper bound, while disjointness additionally requires zero meet.','sec:forms-order'),
 (9,'Proposes detecting figure disjointness on pairs of loci.','The shadow criterion requires both disjoint underlying locus sets and cross-compatibility of all their loci; this is an additional reflection property of the intended axioms.','sec:forms-compatibility'),
 (10,'Introduces symbols for compatibility and disjointness and emphasizes subdivision.','The two orders on multistrata do not alone encode compatibility; reconstruction must retain it, and the final paragraph calls subdivision refinement.','sec:forms-order'),
 (11,'Compares possible primitive data and marks a later change of viewpoint.','Incidence plus refinement, or refinement plus the stratum-incidence relation, are candidate data; the margin withdraws determination of refinement by incidence and subdivision.','sec:forms-refinement'),
 (12,'Corrects stratum-incidence reflexivity and explicitly defines strata by bounded-join primality.','Formula1.20 uses X≤sup F_i⇒X≤F_i for some i, the stronger prime condition missing from156-4; deployment recovers incidence by inclusion.','sec:forms-lattices'),
 (13,'Attempts to recover disjointness and subdivision from refinement and identifies loci.','Loci are nonzero refinement-minimal figures; subdivision is intended as refinement preserving cosupport, while the disjointness test using refinement infima and suprema is marked for checking.','sec:forms-refinement'),
 (14,'Chooses incidence and refinement as primitive and revises the first draft.','The earlier factorization G≤F′≼F is no longer assumed to capture every refinement; subdivision is instead to be derived from the two primitive orders.','sec:forms-refinement'),
 (15,'Reconstructs deployment from prime strata and the incidence order.','The map F↦{X∈M:X≤F} is intended to identify figures with admitted lower subsets of M; loci refer to the preceding minimality formula, with a wrong formula number.','sec:forms-order'),
 (16,'Distinguishes incidence deployment from a representation that preserves refinement.','The principal-ideal multideployment need not preserve refinement; large shadows are proposed to repair this, and the underlying family is only preadmissible at this stage.','sec:figures-and-strata')]
 write('reading_rows/156-6.tsv',['cote','page_file','what_the_page_does','main_statement','section_or_why'],[('156-6',f'156-6_scan{n:03}.tex',a,b,s) for n,a,b,s in rows])
 flags=[
 (4,'6','via F↦Depl(F) for the set-theoretic figure','via F↦Fig_M(F)','Deployment is a subset of M; the set-figure is the family of principal deployments.','sure'),
 (5,'19','Multomb(F)={X∈J(F) | Omb X}','Multomb(F)={Omb(X):X∈J(F)}','The displayed set-builder interchanges the output and indexing condition.','sure'),
 (5,'26','Multomb(X)={Y∈M:Y≪X}','Omb(X)={Y∈M:Y≪X}','The preceding prose says this is the shadow, and the right side is a subset of M rather than a family of subsets.','sure'),
 (10,'19','the relation ≼ of refinement','the relation ≼ of subdivision','The table on008 fixes these distinct terms.','sure'),
 (12,'18','F trianglelefteq F iff F triangleleft F or F=F','F trianglelefteq G iff F triangleleft G or F=G','The reflexive completion is a binary relation; the repeated F makes the proposed definition tautological.','sure'),
 (12,'41','X triangleleft calligraphic F','X triangleleft F','The right operand is the individual figure whose deployment is being defined.','sure'),
 (14,'27','above all reflexivity for ≪','above all antisymmetry for ≪','The previous draft easily has reflexivity but spends several pages on antisymmetry; the written word requires checking on the scan.','likely'),
 (15,'31','by1.25','by1.26','Formula1.26 defines refinement-minimal loci;1.25 defines subdivision.','sure')]
 write('flags/156-6.tsv',['cote','page_file','line','transcription','likely_reading','reason','confidence'],[('156-6',f'156-6_scan{n:03}.tex',l,t,v,r,c) for n,l,t,v,r,c in flags])
 events=[
 ('1564-lower-subfigure','Marked circle counterexample to004; the author supplies lower closure on028.'),
 ('1564-compatibility-atoms','Mutually saturated geometric partitions have equal intersecting atoms; abstract families need additional closure recovery.'),
 ('1564-infinite-admissibility','Infinite tails satisfy nonempty residuals and intersection coverage but omit infinity from every residual.'),
 ('1564-two-point-compatibility','Two admissible families on {a,b} have the same residual partition but their union has empty top residual.'),
 ('1564-M3-representation','The five-element diamond satisfies literal generation and compatibility but misses the lower subset {a,b} in its deployment image.'),
 ('1564-prime-representation','Bounded join primality is equivalent to deployment preserving bounded joins as unions; the finite case is local distributivity.'),
 ('1564-disjoint-product','M3 has five subfigures of a∨b but four pairs of subfigures of a and b.'),
 ('1564-components','Reconstructed the complete exceptional-component classification of set-theoretic multistrata, including the two-unused-point connecting construction.'),
 ('1564-C4-false','The isolated whole-set object and a point figure are incompatible despite lying in distinct incidence components.'),
 ('1564-C4bis','Finite figures on infinitely many independent points satisfy finite cross-component assembly but omit the infinite union.'),
 ('1564-polar-closure','Verified extensivity, monotonicity, idempotence, complete meets/joins and orthocomplementation; distributivity does not follow.'),
 ('1564-support-not-subdivision','Identity subdivision on a two-element incidence chain preserves support but is strictly smaller than same-support refinement.'),
 ('1564-C6-C8','Unrestricted uniqueness in C6 excludes mixed cycles; extension proves transitivity and antisymmetry of the composite refinement relation.'),
 ('1564-carrier-countermodel','Checked the six figures on d<a,y,z, all three nonidentity subdivisions and their restrictions; a refines y,z without a least carrier.'),
 ('1564-shadow-admissibility','Identity subdivision on a two-element chain gives coincident nonempty shadows and an empty higher residual.')]
 write('audit/156-4_CHECK_EVENTS.tsv',['statement_id','date','who','type','outcome'],[(i,'2026-12-04','GPT-6 Astra Pro; effort unavailable; root primary reader','independent re-proof',v) for i,v in events])
