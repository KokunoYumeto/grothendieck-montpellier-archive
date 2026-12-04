from middle_independent_audit import rows
items=[
 ('020','PASS','The Rees graded submodule proof yields the exact Artin–Rees equality and the k[x]/(x^r) filtration-shift example.'),
 ('022','REPAIRED','Separated completeness had been conflated with Cauchy completeness. Added the separation hypothesis, nonseparated convention, quotient lifting proof, closed submodules and finite-module completeness.'),
 ('024','REPAIRED','The coefficient criterion and convergence example are correct; the added nonseparated Cauchy convention preserves the full source scope, and finite-free quotient completeness is explicit.'),
 ('026','PASS','The finite-order coefficient conditions, complete power-series construction and graded-surjectivity lifting are all treated.'),
 ('041','REPAIRED','Finite quotients and graded invariance were present; added the compatible quotient products defining the completed ring action on the completed module.'),
 ('043','PASS','Strict filtered exactness is proved by compatible corrections; the c00 example shows why continuity alone fails. Metrizable quotient/closure interpretation is explicit.'),
 ('045','REPAIRED','Completion kernel and induced subgroup closure are explained; added filtered-enveloping locator for the opening enveloping-algebra continuation.'),
 ('047','REPAIRED','Complete graded noetherianity is proved; added its explicit formal-power-series corollary and filtered-enveloping locator for the Lie-algebra application.'),
 ('049','REPAIRED','Finite generator lifting and complete Nakayama were correct; added the full gr(M)-noetherian⇒M-noetherian argument by induced submodule filtrations.'),
 ('051','PASS','The tensor comparison has no Jacobson hypothesis, while faithfulness does; the k[x]/(x−1) example separates them.'),
 ('053','REPAIRED','Added explicit completed-I-power/topology and noetherianity argument, closedness via Artin–Rees/Nakayama, intersection kernel and transporter kernel formulas.'),
 ('055','PASS','Exact finite-module completion, finite-presentation tensor comparison and ideal flatness criterion are each supplied in their proper order.')]
for page,status,assessment in items:
 sec='sec:completion;sec:filtered-enveloping' if page in ['045','047'] else 'sec:completion'
 rows(['READING_62.tsv','62_scan'+page+'.tex',sec,status,'62/'+page+' full FR/EN','r07 complete; r08 for045/047',assessment,'None' if status=='PASS' else assessment])
rows(
 ['IDEAS_ROOT.tsv','W-R01','sec:completion','PASS','62/020,055 full FR/EN','r07 complete','Artin–Rees finite generation and the exact shift-r ideal computation check.','None'],
 ['IDEAS_ROOT.tsv','W-R02','sec:completion','REPAIRED','62/022–026,041–045 supplied pages full FR/EN','r07 complete','Strictness and the c00 counterexample are correct; added the Cauchy/separated convention and completion scalar action to preserve raw scope.','Separated hypothesis and quotient argument rechecked using the indiscrete counterexample.'],
 ['IDEAS_ROOT.tsv','W-R03','sec:completion','REPAIRED','62/024–026,047–049 supplied pages full FR/EN','r07 complete','Successive corrections, complete Nakayama and the (t,x)-coefficient example check. Added general module noetherianity and formal-series corollary.','Rechecked coefficient summation and induced graded-submodule proof.'],
 ['IDEAS_ROOT.tsv','W-R05','sec:completion','REPAIRED','62/051–055 supplied pages full FR/EN','r07 complete','Tensor/flat/faithful distinction was sound. Added the explicit finite transporter computation and completed ideal topology from053.','Kernel maps prove intersections and colon under flat base change; Krull intersection follows from Artin–Rees and Nakayama.'],
 ['LITERATURE_ROOT.tsv','Stacks00IN,0BNH','sec:completion','PASS','62 completion pages full FR/EN','r07 complete','Every listed classical input is actually developed; independence audit checked the elementary proof chain, without claiming a fresh complete Stacks-source reading.','None'],
 ['FIELD_ROOT.tsv','Stacks00IN,0BNH; Denizler2026','sec:completion','PASS','62 completion pages full FR/EN','r07 complete','Classical finite-module result is used; Artinian duality lead is excluded, as recorded.','None'],
 ['FIELD_ROOT_ADDITIONS.tsv','Denizler2026; DOI10.3934/math.2026213','sec:completion','PASS','62 completion pages full FR/EN','r07 complete','Adjacent Artinian result does not enter the proof or bibliography claim as a read proof; publisher-versus-mirror date qualification is in the record.','None'],
 ['IDEAS_ROOT.tsv','W-R04','sec:filtered-enveloping','PASS','62/045,047 full FR/EN','r08 complete','Increasing degree proof, PBW ambiguity mechanism, Heisenberg products and infinite-dimensional abelian counterexample all check; finite coefficient-module scope is correctly separated from PBW isomorphism.','None'],
 ['LITERATURE_ROOT_ADDITIONS.tsv','Etingof2024 PBW pp74–77','sec:filtered-enveloping','PASS','62/045,047 full FR/EN','r08 complete','Skew symmetry, disjoint swaps and Jacobi are the stated proof mechanism; no factorial division is used for PBW, unlike symmetrization.','None'],
 ['FIELD_ROOT_ADDITIONS.tsv','Etingof2024 Lie groups and Lie algebras I and II','sec:filtered-enveloping','PASS','62/045,047 full FR/EN','r08 complete','The exact cited classical result and proof locators are used.','None'],
 ['FIELD_ROOT_ADDITIONS.tsv','arXiv2609.23522','sec:filtered-enveloping','PASS','62/045,047 full FR/EN','r08 complete','The Hom-Lie alpha-derivation extension is excluded and contributes no unsupported theorem.','None'])
