from pathlib import Path
from datetime import datetime,timezone
import csv,json,re,shutil,hashlib
B=Path(__file__).resolve().parents[1];H=Path('/tmp/SERIES_BOOK_VI');R=B/'records/diagrams'
NOW=datetime.now(timezone.utc).isoformat()
BASE='GPT-6 Astra (OpenAI), ChatGPT Pro mode; SERIES_BOOK_VI; TOME_VI_B; ';WHO=BASE+'root'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,a):
 with p.open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=list(a[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(a)
def js(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
A=B/'records/height';I=H/'source_b/index'











def add(n,h,t):
 p=B/(n+'.md')
 marker='## '+h+'\n'
 if marker in p.read_text():return
 with p.open('a') as g:g.write('\n\n'+marker+'\n'+t.strip()+'\n')




D=B/'records/independent_next32'
title='Ordinary reconstruction, 9.41–9.45, and constructible coefficients, 10.1–10.42'
add('TOME_PLAN',title,"""Chapter 9 ends with a bounded solution to the ordinary linear problem and a common choice of primitives. The chapter on constructibility begins from the two topologies and asks first what the linear and nonlinear categories determine. The crossing spaces then provide tests for gluing and change of base. Distinguish these actual comparisons from stabilization of an alternating diagram. See records/dimroot32/DIMENSION_RECEIPT.json and records/strata32/PLACEMENT.tsv for the individual matches. STRATA F remains in preparation.""")
add('DECISIVE_STEPS',title,r"""
The letter bound in 9.42 is a constraint on the occurrence of a relation inside a product. A letter with a differential expressing the first relation can occur next to one of degree p only from degree r+p+1. Cancellation recovers the number of generators in this last degree. The test in 9.44 changes the following differential by a commutator cycle. The Smith calculations over the integers, compared with rational and finite-field reduction through p=12, test both this cycle and the extra class when p=1. The ordinary input can distinguish these examples by scalar Ext. They would give a spurious refutation if the distinction between the two inputs were suppressed.

The cone comparison in 9.45 must use the same lifting choices at both occurrences of a relation. Replacing the two corrections independently would destroy the conclusion. The test in code/dimension32checks.py changes primitives in 648 ways and tests an independent left change outside the common line. See records/dimroot32/CHECKS.txt. Both the comparison through presentations and the comparison through minimal weak cokernels are printed.

""" + (D/'DECISIVE_STEPS.md').read_text() + r"""

Crossing arrows. The horizontal cut must still have the original incoming and outgoing colours at the prescribed times. Of 840 exact straightening tests 490 require restoration. The 2352 cut tests include colliding breakpoints. Test the terminal-complement assertion by taking the representable weight on the final complement point. Coend evaluation leaves exactly one arrow from each crossing to its universal crossing. The seven- and eleven-arrow positive cases and 33 ordinary pushouts were calculated separately. Changing the ordinary square to a coherent square introduces the relative winding number. Killing the diagonal leaves one free integer. The two flags in 10.7's section on filtrations have distinct Euler counts despite the pair comparisons. See records/independent_link32/checks.out and records/strata32/TESTS.txt.

The properness and smoothness tests in Chapter 10 require contractibility of the indicated lift categories. A cone supplies it. Deleting its tip leaves two isolated points. All 1,789 labelled order maps to the edge on up to four objects were checked. Among the 1,678 maps with four objects twelve have each asymmetric failure of universal lifts with both weak tests. There are none on fewer objects. The interval has both strict lifts. In the increasing chain one of the next-stage elements witnesses the failure of the old universal property, even though each stage has both properties. The dual tower interchanges the tests. See records/strataDE32/independent.txt through stage 15. In the direct image proof apply proper base change to the entire stratum and then to the point in its first factor. This avoids supposing arbitrary sheaves of stable coefficients detectable on stalks.
""".replace("in 10.7's section on filtrations","in Section 10.7"))
add('NOTATION',title,r"""
The letters p and r in the tensor presentation are the least permitted degree and the lower bound for relations, with homological differential of degree −1. J_i and the K_i of the alternative proof denote the same shifts of the scalar. The triple operation is taken modulo simultaneous changes of primitives. The notation for a group named D8 uses order eight.

For constructible diagrams, open sieves are lower subsets. The minimum label selects the least element in the support. The weak realization has the CW topology. An arrow in an ordinary crossing category is a commutative ladder. The homotopy link uses paths leaving at the initial instant. A comma category of ordinary arrows has no specified 2-cell. Incoming slices over y consist of an object x and a map from y to its image. The opposition in the other lift test interchanges initial and final objects. The notation X' to X over S in the discussion of XI dictates X'_s to X_s. See READING_FLAGS.tsv for the letters. The label concordances in records/strata32/PLACEMENT.tsv and both admission receipts include the newly numbered auxiliaries via their chapter numbers.
""")
add('OPEN_DECISIONS',title,"""F.8 remains open for the ordinary linear input in general. The algebra recovered is associative. Agreement of the two weaker graded invariants does not show equivalence of ordinary pairs. The unbounded claim requires additional compatibility. The normalization of the superscripts at XI p. 131 is a choice based on the type, with the uncertain reading retained. The four decisions are in READING_FLAGS.tsv. The finite weak comparison with arbitrary presentable coefficients and the infinite comparison with spaces have different scopes. The independent worker files on STRATA F and subsequent material are prospective and have no admission at this point.""")
add('GATES',title,"""For GALOIS F.8 we now have an affirmative answer in the cohomological interval [p+1,3p+2] over a field for pointed simply connected finite CW complexes. A solution outside this interval must handle higher compatibility than the operation of 9.45 or exhibit a pair with equivalent ordinary data. The one-degree extension obstruction concerns a weaker invariant only. No change to the other open decisions. The 51 new STRATA matches leave the 17 F items to be assessed.""")
add('REFEREE',title,"""Internal checks by instances of the same model, before a final independent reading. A radius uniform on the entire punctured open could fail. The revised proof uses variable widths and closed strips. The passage from a connected system to a cover only uses splitting covers for individual sections. The repeated relation in the cone calculation has a common correction. The control with different corrections fails. For the crossing example the proof of inequivalence uses the intrinsic subterminal object, so it no longer presupposes preservation of a chosen restriction functor. For the chain argument the conclusion only claims the given preservation criterion is sufficient. The remaining limitations are recorded in the comparison notes.""")
add('records/HOW_THE_RUN_WORKED',title,"""The records in dimroot32 and strata32 compare the independent derivations to the pinned texts. The records marked independent include the writers' preparation, with the identity and previous exposure of each checker recorded in the underlying files. These are checks by the same model and effort. The root had seen the statement and consequences of the terminal-complement criterion before the coend derivation in records/strataDE32/TERMINAL_BEFORE.md. The other proof of G.5 and G.6 is in records/independent_link32/G56_BEFORE.md, with its comparison. The proof by the two endpoint inclusions explains why the stagewise test suffices. The additional programs check algebra over the integers and small categories. The reruns of next32 and link32 gave exact comparisons with checks.out. The Latin font substitution warning has no missing glyph. See the production records for the page checks.""")
add('REPORT',title,"\n\n".join((B/('records/'+k+'/COMPARISON.md')).read_text() for k in ['dimroot32','strata32'])+"""
An initial pass was interrupted under memory pressure. It had one overflow of 0.47269 pt in the paragraph on connected covers. The revised copies of that argument on physical pages 933–934 and 949–950 were examined at enlarged scale. Contact sheets covered 107 and 109 pages including the new material, distributed earlier pages and the end matter. Both final logs have zero overfull boxes, zero missing characters and no unresolved references or citations. The distributed proof of the flag counterexample needed a proof locator. A fourth LuaLaTeX pass with that locator preserved every page content stream and the external links. See records/strata32/PROOF_LABEL.json. The production tests matched all 47 new numbers in both editions, 394 link annotations with 391 different results-library destinations and 360 integration notices in each. The coverage checker still reports six inventory problems.""")
e=rows(B/'CHECK_EVENTS.tsv')
for lab,dt,actor,method,msg,src in [
 ('prop:link32-terminal','2026-12-11T01:42:12+00:00','root','targeted proof check','Derived the terminal arrow directly by coend evaluation, with prior knowledge of the statement and two applications. See records/strataDE32/TERMINAL_BEFORE.md.','prop:link32-terminal'),
 ('thm:strata32-change','2026-12-11T01:46:21Z','fibrationblind29','independent re-proof','Same model. Two endpoint inclusions over an edge and a separate replacement argument. See records/independent_link32/G56_BEFORE.md and G56_AFTER.md.','E:STRATA:G.5'),
 ('cor:strata32-reflection','2026-12-11T01:46:21Z','fibrationblind29','independent re-proof','Same model. Exponential and tensor comparisons agree. Products with K are colimits indexed by K of a constant arrow, so stability also follows from reflectivity. See records/independent_link32/G56_BEFORE.md and G56_AFTER.md.','E:STRATA:G.6')]:
 if not any(x['statement_id']==lab and x['date']==dt for x in e):
  e.append(dict(zip(e[0],[lab,dt,BASE+actor,method,msg,src])))
save(B/'CHECK_EVENTS.tsv',e)
print(len(e))

