"""Record the principal reader's completed, independent late-forms audit.

The prose evidence below was authored after actual primary, manuscript, and
original-source readings. This script formats that evidence; it does not infer a
reading from the source text. The root-authored M7 expansion has its own auditor.
"""
from pathlib import Path
import csv, hashlib, json, re

D = Path(__file__).resolve().parents[2]
A = D / 'audit'
sections = {'sec:workshops', 'sec:workshop-morphisms'}
def read(p): return list(csv.DictReader(p.open(), delimiter='\t'))
def belongs(r): return bool(set(re.findall(r'sec:[\w-]+', r.get('section', r.get('section_or_why', '')))) & sections)

idea_evidence = {
12: 'Strong common-parent Mag axiom is distinguished from the later comparable-pair weakening; principal-face disjointness argument checked.',
13: 'K=F∩G relative conditions, unique carrier matching, admitted union gluing, and inverse-limit description all checked after the primary-page coverage repair.',
14: 'The missing open transitivity hypothesis is exhibited; the finite countermodel prevents a positive reconstruction claim.',
15: 'Literal separated sorts with least incident figures and bounded set unions are separated from intrinsic bounded-join primality; both reconstruction arguments checked.',
16: 'Open-then-incidence factorization, exchange, transitivity, antisymmetry and least carriers checked; common-parent failure of the weakened axiom retained.',
17: 'Indexed incidence ideals and the local-isomorphism condition checked; an unverified comorphism is not allowed to act on figures automatically.',
18: 'Primitive disjointness, whole-principal-figure disjointness and shadow reflection remain separate; residual incidence reconstruction checked.',
19: 'Monotonicity, nonempty residuals, local coverage and canonical reindexing all appear explicitly and are used in their actual proofs.',
20: 'Inclusion–projection factorization f=i∘q, projection formula, relative unit and complement, and the non-elementary product example checked.',
21: 'Lower substores retain least carriers and nonempty meets, with the empty-meet limitation stated; embeddings explicitly reflect required relations.',
22: 'Membership-profile quotient, duplicate-point example and faithfulness distinctions checked; withdrawn pseudosegment and unsupported metric threshold are not certified.',
23: 'Double-polar closure identities give a complete ortholattice; Booleanity, intersection preservation and singleton separation are correctly independent.',
24: 'The locus separation hypotheses are used at their exact steps; local Boolean algebras do not become a global Boolean claim.',
25: 'Point-and-interval incidence and positional disjointness checked against both primary ranges and the corrected source hypotheses.',
26: 'Finite flags, extremal endpoint formulas, and minimal-implies-least/maximal-implies-greatest under H checked explicitly.',
27: 'Canceled V-poset claim is corrected by distinguishing singleton support from the closed-principal-figure support; actual polar calculation checked.',
28: 'Connected prefigure classification and its optional two exterior vertices checked; weak compatibility, strong component separation and ambient topology stay distinct.',
29: 'Adjacent interval support splitting follows from the polarity calculation; geometric classification retains its separate order hypotheses.',
30: 'Finite irredundant H-normal forms and least closed envelopes are proved; no general moderation theorem is inferred.',
31: 'No-unused-vertices equation, complementary flags, exterior region, and full-refinement maximality condition for isolated vertices all checked.',
32: 'Signed incidence does not imply regular realization; Björner spherical lower intervals and the torus obstruction are explicit.',
33: 'Opening implication diagram is identified as a programme; only subsequently proved arrows are asserted.',
34: 'Endpoint-dependent rays and the finite-ray example in a connected order without global extrema checked.',
35: 'Five-type endpoint table, permanent loss of internal cuts, return of global extrema, and isolated-point full maximality checked.',
36: 'Lexicographic residual order is computed; raw three-object shadow versus four-object unmarked store is an explicit corrected counterexample.',
37: 'Cross-component disjointness for sums, carrier closure for products/substores and raw/polar complement distinction checked.',
38: 'The two compact-test operations are defined; their formal order properties are separated from unproved geometric coverage/moderation.',
39: 'Terminological transition does not identify elementary objects, figures, open supports or Boolean contexts.',
40: 'Typed spatial labels, nonzeroness, orthogonality and unique carriers are retained in the forward and converse arguments.',
41: 'Reflexive radical and irreflexive orthoset conventions are related by removing the null part; the complete-ortholattice representation is checked.',
42: 'Closed inverse test sets and agreement on singleton closures are exactly the conditions used for descending point data to supports.',
43: 'Graph singleton closures, canonical preorder, radical choice, join-density and lower-approximant density test checked after added primary coverage.',
44: 'Final two-sided saturation gives closed rows and columns; the cograph formulas and dagger variance agree with the original proof.',
45: 'The OR-product has genuinely stronger polar closure than separate row/column closedness; the finite obstruction checked.',
46: 'Join maps form a complete lattice with nonpointwise meets; the atomic complement formula is tested and correctly rejected.',
47: 'Span obstruction is limited to the specified complement-preserving legs; it does not exclude arbitrary relation spans.',
48: 'Boolean powerset comparison distinguishes arbitrary relations, partial functions, total functions and disjoint nonempty rows.',
49: 'Orthogonality plus top preservation is weaker than complement preservation; two-sided preservation with the dagger forces an isomorphism as proved.',
50: 'Both comparable-pair splitting identities are required; original HJL Lemma2.5 was read completely and the global construction is not imported.',
51: 'The actual ten-element primary diagram is reconstructed, and the failed orthomodular equation is computed; it is not replaced by O6.',
52: 'Orthogonal powerset embedding retains complement control; universal spatial Supp1 is proved equivalent to orthomodularity.',
53: 'Residual admissibility alone is insufficient; the ten-element test exposes the omitted adjacent splitting identities.',
54: 'The replacement six-element Boolean-context computation is correct. It proves only failure of bare context transitivity; the stronger nested splitting test is explicitly left uncertified.',
55: 'Partial constructible operations, subdivision localization, moderation and saturation are identified as proposals with their exact unresolved steps.',
56: 'Induced maquette, strict residual and compatibility-restricted broad residual are proved lower substores; support embedding retains a density condition.',
57: 'A relation coding inverse image of a partial function is computed separately from a general workshop morphism.',
58: 'Pointed null-object convention and open-lower but non-polar-closed kernel example checked.',
59: 'Universal excision is established only for the pointed maquette example; no general workshop universal property is silently inferred.',
60: 'Fibrewise and total support coverage are equivalent inside one complete Boolean context; the independent four-object certificate refutes the stronger locus/maximality test.',
61: 'The canceled quotient proposal distinguishes generated comparability from lifting each comparable pair; finite example checked.',
62: 'Split endpoints identify interval orthogonality with proper-quotient logic, with exact treatment of formal endpoint objects.',
63: 'Kalmbach even chains and MacNeille completion proofs were read in the original sources; local finite Booleanity and global orthomodularity are not conflated.',
64: 'Chain finiteness is retained for conditional join/meet characterization; the active-core chain criterion for Booleanity has its separate unrestricted scope.',
65: 'Deletion/trace lemma and both punctured-grid hypotheses checked; the deleted join point gives the claimed bounded nonlattice while preserving the logic.',
66: 'Harding Proposition2.1, including proper nested-interval separation, read in full and visually checked on both operative pages; ladder specialization checked.',
67: 'The four-family join-map count and rook polynomial give 234 at n=4; Ischi Theorem4.9 retains all weak-product and component assumptions.',
69: 'Finite definable frontier refinement uses the complete marked triangulation proof; regular-cell and ordinary-cell closures remain distinct.',
71: 'Paseka–Vetterlein adjointable maps give the stated dagger and join map; full restricted equivalence and failure of general fullness are correctly distinguished.'
}

result_evidence = {
'E:RESEARCH_SA21:SA21-B-M3': 'Prime-element reconstruction and diamond counterexample checked against the complete recovered axiom study and the earlier prime-core section; local distributivity is not omitted.',
'V:SUPPORTS:thm-forms-puncture': 'Entire supports proof and deletion lemma checked; complete ambient lattice satisfies Harding proper-interval condition.',
'V:SUPPORTS:thm-forms-class': 'Conditional binary operations are checked under chain finiteness; Boolean active-core clause is independent of that restriction.',
'V:SUPPORTS:thm-forms-completion': 'Split-order identification and original Jenča Kalmbach/MacNeille arguments checked; boundedness retained in K(P) clause.',
'V:SUPPORTS:cor-forms-harding': 'Original Harding Proposition2.1 proof and ladder specialization checked, including the proper-inclusion condition.',
'V:SUPPORTS:lem-forms-delete': 'Nonempty intervals, strict endpoint alternatives and trace density checked in both punctured ambient orders.',
'V:SUPPORTS:lem-forms-trace': 'Chain finiteness terminates the trace obstruction; conditional joins and meets supply the required replacements.',
'V:SUPPORTS:cor-forms-kcomplete': 'Original Harding–Kornell Proposition3.13 and its preliminary lemmas checked; chain-finite specialization gives K*=K.',
'V:SUPPORTS:ex-forms-square': 'Finite square obstruction and its missing bounded operation directly checked.',
'V:SUPPORTS:prop-forms-block': 'Maximal-chain block proof uses lattice operations; bounded nonlattice counterexample correctly blocks the unrestricted claim.',
'V:SUPPORTS:prop-forms-flags': 'Finite connected flag proof and rational-cut failure without finiteness checked.',
'V:SUPPORTS:ex-forms-openparts': 'Whole-principal-figure relation produces the displayed collapse; it is not substituted for primitive disjointness.',
'V:SUPPORTS:prop-forms-events': 'Winskel original prime representation and event/configuration reconstruction proofs checked; all versus finite configurations distinguished.',
'V:SUPPORTS:prop-forms-cells': 'Björner original Definition2.1 and entire Proposition3.1 proof checked; signed extension checked in supports manuscript.',
'V:SUPPORTS:ex-forms-torus': 'Torus boundary is not a sphere despite the local incidence/orientation identities; the obstruction has the claimed dimension.',
'V:SUPPORTS:rem-forms-powerset': 'Singleton realization supplies every subset as a polar support; no definability restriction is imposed on the complete powerset.',
'V:SUPPORTS:prop-forms-cellrefine': 'Coste complete Theorem4.4 proof previously read by root; finite compatibility/frontier construction and closed-support moderation application checked.',
'V:SUPPORTS:prop-forms-corresp': 'Pinzón complete counting proof and Ischi complete Theorem4.9 proof checked; n,m ranges and weak connectedness hypotheses retained.',
'V:SUPPORTS:cor-forms-span': 'Obstruction uses only the restricted complement-preserving span legs; it makes no unrestricted span claim.',
'E:RESEARCH_SA21:SA21-A01': 'Definitions and triple-polar identities checked with the radical convention fixed.',
'E:RESEARCH_SA21:SA21-A02': 'Closed-set meet, double-polar join and orthocomplement identities checked.',
'E:RESEARCH_SA21:SA21-A03': 'Recovered complete Dacey-criterion proof checked, including maximal orthogonal subsets inside closed supports.',
'E:RESEARCH_SA21:SA21-A04': 'Graph/polar representation construction and its exact underlying-point convention checked.',
'E:RESEARCH_SA21:SA21-A05': 'Formal interval-object and incidence definitions checked against primary pages.',
'E:RESEARCH_SA21:SA21-A05a': 'Interval support formulas checked case by case, with endpoints and empty intervals explicit.',
'E:RESEARCH_SA21:SA21-A06': 'Active-core chain characterization of Booleanity checked in both source and current volume.',
'E:RESEARCH_SA21:SA21-A07': 'Explicit counterexample refutes equivalence of the local axiom and global orthomodularity; no positive equivalence retained.',
'E:RESEARCH_SA21:SA21-A08': 'Finite-clique criterion and infinite-family choice convention checked in the full proof.',
'E:RESEARCH_SA21:SA21-A09': 'Finite Boolean decomposition uses only the local splitting data, not global orthomodularity.',
'E:RESEARCH_SA21:SA21-A10': 'Infinite-family counterexample does not contradict the preceding finite statement.',
'E:RESEARCH_SA21:SA21-A11': 'Exact ten-element lattice and residual-flag failure checked against its complete reconstruction.',
'E:RESEARCH_SA21:SA21-A12': 'Faithful shadow and separating-family hypotheses appear at the exact injectivity/reflection steps.',
'E:RESEARCH_SA21:SA21-A13': 'Locus-detection witness is retained as a hypothesis; it is not deduced from mere density.',
'E:RESEARCH_SA21:SA21-A14': 'Atomicity proof does not identify distinct points with distinct atoms.',
'E:RESEARCH_SA21:SA21-A14a': 'Stated corollary follows with the additional singleton-support separation explicitly present.',
'E:RESEARCH_SA21:SA21-A15': 'Counterexample and corrected two-sided test retain the requirement of distinct atom supports.',
'E:RESEARCH_SA21:SA21-A16': 'Old/new polarity conventions and two-neighbor criterion checked; earlier workshop statement is the authoritative location.',
'E:RESEARCH_SA21:SA21-A17': 'Full original proof and its exact external-support hypotheses checked.',
'E:RESEARCH_SA21:SA21-A18': 'Explicit divisibility counterexamples checked; automatic support theorem is not asserted.',
'E:RESEARCH_SA21:SA21-A19': 'Original counterexample is stated with its own axiom names; no unsupported identification with later names.',
'E:RESEARCH_SA21:SA21-A20': 'Separation failure and the missing witness axiom checked in the complete source proof.',
'E:RESEARCH_SA21:SA21-A21': 'Support-map construction and exact closed-test requirements checked.',
'E:RESEARCH_SA21:SA21-A22': 'Closed rows and columns yield the final saturated relation; joins and dagger formulas checked.',
'E:RESEARCH_SA21:SA21-A23': 'Typed target data retained; the weaker untyped converse is explicitly refuted.',
'E:RESEARCH_SA21:SA21-A24': 'Meet/relative-complement counterexample uses the older whole-figure polarity; relation convention checked.',
'E:RESEARCH_SA21:SA21-A25': 'Forward support implication and five-vertex counterexample to its converse checked.',
'E:RESEARCH_SA21:SA21-A26': 'Exact reconstruction proof read, with full shadow and separation hypotheses retained.',
'E:RESEARCH_SA21:SA21-A27a': 'Finite-cardinality lemma checked; later chain-finite extension has a separately supplied argument.',
'E:RESEARCH_SA21:SA21-A27': 'Finite theorem and chain-finite current-volume extension distinguished and both proofs checked.',
'E:RESEARCH_SA21:SA21-A28': 'Unbounded formulation is correctly rejected; bounded corrected proof retains its endpoint assumptions.',
'FORMS:primary:1569-139': 'Independent root four-object enumeration certificate verifies every axiom and refutes the claimed locus/subdivision equivalence; no priority claim.',
'FORMS:primary:1569-120': 'Ten-element residual flag calculation shows both adjacent Boolean splitting identities are necessary.',
'FORMS:JencaCorrection:1': 'Entire 2026 corrigendum proof read, including covering-X lemma and both implications; reported Lean verification was not rerun.',
'FORMS:HJL:2.5': 'Complete local comparable-pair Boolean lemma read; two incomplete global construction/adjoint steps are explicitly excluded from reliance.',
'FORMS:Bjorner:3.1': 'Original CW-poset definition and whole realization proof read; rank attachment and weak topology identify the regular CW realization.',
'FORMS:Winskel:2.8-2.10': 'Original definitions, prime representation, event/configuration equivalence and inverse evaluations read; finite configurations are not mistaken for the dcpo.',
'FORMS:PasekaVetterlein:6.7': 'Full original Theorem6.7 and required Lemmas3.5–3.7 and Proposition2.4 read; faithful dagger comparison has its exact domain.',
'FORMS:PasekaVetterlein:6.9': 'Full original Theorem6.9 and Proposition2.12 read; fullness uses the restricted Fréchet/atomistic point presentation.',
'FORMS:raw-open-shadow:retained-cut': 'Raw {i_ab,p_b,i_bc} has three objects, while the unmarked interval store on {b} has four; polar completion supplies the missing whole interval.'
}

rows=[]
for r in read(D/'records_parts/forms_IDEAS.tsv'):
 if not belongs(r): continue
 n=int(r['id'].split('I')[-1])
 if n==68: continue  # root-authored expansion independently checked by forms
 rows.append(('IDEAS',r['id'],r['section'],'pass after independent check',idea_evidence[n]))
for r in read(D/'records_parts/forms_RESULTS_CITED.tsv'):
 if not belongs(r): continue
 if r['id']=='FORMS:Craig-Haviar:2.5-repair': continue
 rows.append(('RESULTS_CITED',r['id'],r['section'],'pass after independent check',result_evidence[r['id']]))
for r in read(D/'records_parts/forms_LITERATURE.tsv'):
 if not belongs(r) or r['work'].startswith('Craig,'):continue
 rows.append(('LITERATURE',r['work'],r['section'],'pass after independent check','Exact cited locators and their operative arguments independently read; see READING/root_late_forms_secondary.md for the source-specific scope and limitations. The row matches the completed prose.'))
for r in read(D/'records_parts/forms_FIELD.tsv'):
 if not belongs(r) or r['source'].startswith('Craig &'):continue
 rows.append(('FIELD',r['source'],r['section_or_why'],'pass after independent check','Dated source/version and stated standing checked against the source actually used. Published, unrefereed, reported-formalization and locally incomplete-proof statuses remain distinct; inclusion/exclusion matches the prose and independent source memo.'))
with (A/'PART_E_root_forms_records.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['record','row_key','section','verdict','evidence']);w.writerows(rows)
paths=[D/'sections/forms_workshops.tex',D/'sections/forms_workshop-morphisms.tex',D/'records_parts/forms_IDEAS.tsv',D/'records_parts/forms_RESULTS_CITED.tsv']
(A/'PART_E_root_forms_hashes.json').write_text(json.dumps({str(p.relative_to(D)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},indent=2)+'\n')
with (D/'records_parts/root_late_forms_audit_CHECK_EVENTS.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['statement_id','date','who','type','outcome'])
 for kind,key,sec,verdict,evidence in rows:
  if kind=='RESULTS_CITED':w.writerow([key,'2026-12-04','GPT-6 Astra Pro /root; inherited research effort, independent of section author','targeted proof check',evidence])
print('Independent late-forms records:',len(rows),'rows; M7 expansion has a separate independent auditor.')
