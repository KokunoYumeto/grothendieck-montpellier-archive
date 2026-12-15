from c2_ch36 import *
D=A/'C2_XIII';F14='E:POLES:F.14'
names=['INVENTORY','CHECK_EVENTS','PROVENANCE','SOURCE_TIERS','METHOD_CREDITS','READING_FLAGS']
items=tables(*names);inv,ev,pr,ti,mc,fl=items
assert len(ti)==1571
base=[len(z)for z in items]
ixr={x['row_id']:x for x in inv};ixs={x['source_id']:x for x in inv}
target='targeted proof check';chk='independent re-proof';comp='computation or formal certificate'
human='Alexander Grothendieck, Montpellier 157-4, XIII'
gkey='GrothendieckDerivateursXIII'
project='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
def srcrows(folder,r):
 return read(A/('C2_'+folder)/(r+'.tsv'))
def plus(k,identifier,why,how=target,worker='coordinator'):
 ev.append(make(k,identifier,how,why,worker))
def credit(k,key,name,loc,why,role='uses',path='C2_XIII'):
 pr.append(dict(statement='Chapter 36 ['+k+']'if k!='lem:biloc33-finite'else'Chapter 12 [lem:biloc33-finite]',role=role,names=name,sources=key,locators=loc,new_and_whose=why,read='Verified at cited locus. See records/'+path+' and code/c2_add36.py.',checked_by=who+', coordinator',checked_at=now))
 mc.append(dict(label=k,precedent=key,locator=loc,method=why,status='Inspected at cited locus. See records/'+path+'.'))
 plus(k,key,'Credit review. '+loc+'. '+why)
new=[]
def replace(x):
 y=ixr[x['row_id']];assert y['source_id']==x['source_id'] and not y['status'],y['row_id']
 if y['checks'] and y['checks'] not in x['checks']:x['checks']=y['checks']+' '+x['checks']
 if not x['source_title']:x['source_title']=y['source_title']
 y.update(x);new.append(y)
for d,end in [('XIII_DIAGRAM',''),('XIII_SIZE','_candidate')]:
 for x in srcrows(d,'INVENTORY'+end):
  if x['row_id']=='B-02579':x.update(status='known, cited',credited_to='The π-Base contributors, Theorems 929 and 930, cited with the order and closed-set tests.')
  replace(x)
 for rows,key in [(ev,'CHECK_EVENTS'),(pr,'PROVENANCE'),(mc,'METHOD_CREDITS')]:
  rows.extend(srcrows(d,key+end))
def flagid(x):return (x['cote'],x['page_file'],x['line'])
for x in srcrows('XIII_FLAGS','READING_FLAGS_replace'):
 y,=[y for y in fl if flagid(x)==flagid(y)];y.update(x)
for folder in ['XIII_SIZE','XIII_FLAGS']:
 for x in srcrows(folder,'READING_FLAGS_candidate'):
  if flagid(x)in {flagid(j) for j in fl}:print('review duplicate',flagid(x))
  else:fl.append(x)
for k in ['CHECK_EVENTS','PROVENANCE','METHOD_CREDITS']:
 items[names.index(k)].extend(srcrows('BP_BLIND',k))
ev.extend(x for x in srcrows('F14_NEXT','CHECK_EVENTS') if x['statement_id'].startswith(('lem:f14-bp','prop:f14-bp','cor:f14-bp')))
bp=numbered(src('BP_BLIND','combined.tex')); lab=[m[3]for m in bp]
for k,why in zip(lab,[
 'Checked the right unit through i, not just the smaller initial segment. The ordinary product maps by the action to a surviving class. Relative nonvanishing also implies ordinary nonvanishing by the bar terms.',
 'A surviving path gives an actual unreduced class. Distinct words remain distinct if not killed. All successor tests act on vectors rather than matrix supports. Stabilization is simultaneous. Boundedness holds summand by summand after regrading. Lemma 4.1 of Dwyer and Palmieri p.420 needs the larger left tensor factor as shown by j=n_i. The cited endpoint and the spectral triangle survive the correction.',
 'The two orderings exhaust exactly the same marked factors. Interleaving gives even-degree comparison without interchanging an infinite product. Finite overflow drops stages. Repeated factors act nilpotently after truncation.',
 'An expiring label may postpone its use arbitrarily. A finite stage consumes all current labels, making the kernel die on homotopy. Empty blocks allowed. No splitting is required on spectra.']):
 plus(k,F14,why)
x=ixs[F14];x['printed_components']+='; '+'; '.join(lab);x['place']+=' and 29.25–28';x['checks']+=' '+who+', bpcheck, orbits_reader and coordinator, '+now+'. C2_BP_BLIND. Agreement for these telescopes. The unrestricted question stays open.'
k='lem:biloc33-finite'
why='Known conclusion by π-Base Theorems 929–930. Its ordered formulation distinguishes the two noetherianity tests and the sobriety test. The manuscript comparison and the additional minimal closed set argument are in Chapter 36.'
for x in [ixs[k],ixr['B-00018']]:
 x.update(status='known, cited',credited_to='π-Base contributors, Theorems 929–930. '+why)
 x['checks']+=' '+who+', texruntime and coordinator, '+now+'. See records/C2_XIII_DIAGRAM/COMPARISON.md and the three π-Base source receipts.'
 x['printed_components']+='; par:xiii-cover'
next(x for x in ti if x['printed_label']==k).update(tier='a',human_inputs_access='a. PiBaseXIII, Theorems 929 and 930.',basis=why,search_record='C2_XIII_DIAGRAM/SOURCE_RECEIPTS.tsv and COMPARISON.md')
credit(k,'PiBaseXIII','The π-Base contributors','Theorems 929–930, 9 September 2026',why,path='C2_XIII_DIAGRAM')
rgen='sec:xiii-generation';rs='subsec:xiii-small';ri='sec:xiii-intrinsic';rr='subsec:xiii-recognition';rm='prop:xiii-maximal';rd='ce:xiii-discrete';rc='prop:xiii-complete';re0='sec:xiii-exact';rp='prop:xiii-hom';ro='sec:xiii-open';rl='prop:xiii-small-tests';rf='par:xiii-fractions';rq='subsec:xiii-squares';ra='cor:xiii-right';rw='prop:xiii-projective'
opened='open, with the reduction to set-sized tests and the conditional constructions'
hy='proved under the hypotheses of the printed statement'
reject='false as stated, with the counterexample and the corrected statement'
known='known, cited'
def record(n,key,public,why,status='proved',more=[],owner=human):
 x=ixr['B-%05d'%n];e=x['source_id'];m=getentry(x)
 if not key:status='not printed, nonmathematical record'
 loc='Montpellier 157-4, scans '+','.join(map(str,m['scans'])) if m['scans']else 'SA32, editorial register'
 data=x.copy();data.update(statement=public,place='Chapter 36, '+(key or 'documentary apparatus')+', '+loc,printed_label=key or 'not printed',printed_components='; '.join([key]+more)if key else'',status=status,checks=who+', coordinator, '+now+'. Source comparison and targeted check. '+loc+'. See records/C2_XIII and C2_XIII_FLAGS plus CHECK_EVENTS at '+e+'.',credited_to=owner+'. '+('SA32 historical note.' if not key else 'See printed proof and METHOD_CREDITS for individual methods.'),reason=why,processing_state='Adjudicated at stated scope'if not status.startswith('open')else'Unresolved implication isolated at end of chapter')
 if n in (2566,3154):
  x["checks"]+=" "+data["checks"];x["printed_components"]+="; "+key;x["reason"]+=" Further generality verified in Chapter 36. "+why
 else:replace(data)
 plus(key or e,e,public+' '+why)
record(2564,rgen,'The lifting Galois correspondence and the small object factorization have the stated retract and composition properties.','At a limit of sufficient cofinality the domain appeared at an earlier stage. A lifting retract gives the converse.',known,owner=human+' and Quillen in Hovey 1.1.9, 2.1.14–15')
record(2565,ri,'Two intrinsic factorizations give the two universal equivalence criteria and relative base change.','Factor the change of base. Both weak comparisons survive the first factor, and the second preserves the tested arrow.',hy,['prop:biloc33-enough'])
record(2566,rr,'Filtered closure of weak maps controls intrinsic cofibrations and couniversally weak maps at limit stages.','Apply filtered closure to the test maps over the constant source and then retract the resulting squares.')
record(2567,rl,'Small tests give closed pairs, with a model structure under the indicated solution-set assumption. Recovery from the bounds alone is unresolved.','The enlarged first set gives nested pairs. No small selection from arbitrary intrinsic classes follows from stability.',opened,[rm,ro])
record(2568,rs,'For arbitrary full arrow classes the implication from filtered closure to accessibility would imply Vopěnka’s principle.','Identity arrows of a cosieve give the reduction. Negation of the principle gives failure in that generality. This is no disproof for the special W.',hy,owner='Hu and Makkai 2.1–2.2, Bourn and Rosický 2.2, 2.4–2.5')
record(2569,rs,'Intersections of set-generated left classes are set-generated. Full accessibility of a left class is insufficient for set generation. Intrinsic closure at the preliminary hypotheses remains unresolved.','Use the pseudopullback theorem and test embeddings of posets against the small subsets of a larger regular cardinal. The cancelled selection is not justified.',opened,[ro,rm],owner='Makkai and Rosický 3.2 and 3.8 and Rosický 3.7(2)')
record(2570,rd,'Every nonempty discrete category supplies a member of the barred intersection. At least two objects are needed for failure of universality.','The two collages give a union of components. The alternative fence argument gives enough injectivity to extend the assignment of values. Empty and singleton cases tested.',reject)
record(2571,rc,'Closed exact weak structures are proper closed model structures.','Use the two retractions and the earlier independent proof of retract closure of W. Neither one-sided equality alone suffices before closure.',hy,['prop:biloc33-exact','ce:xiii-fibres','par:xiii-parity'])
record(2572,rp,'Exactness gives representatives for cofibrant source and fibrant target and replacement up to isomorphism for a general localized arrow.','The combined congruence inverts each weak arrow and the two conversions work by completion. Diagram replacement does not give a compatible prescribed square.',hy,[rf,rq])
record(3133,rgen,'The two inequalities defining the lifting relation are equivalent.','The transposed order reverses inclusion. Applying the triple polar gives the single polar.',known)
record(3134,rgen,'A lifting class admits the indicated pushouts, composites and retracts and the other side the dual operations.','Solve by induction with the colimit at limits. A retraction transports both boundary equations.',known)
record(3135,ri,'The reference to Brown concerns one-sided factorization and does not entail the second lifting pair.','Compare the path object method on pp.419–421 with both pairs. No response to a speculative historical question inferred.',known,['prop:biloc33-brown'])
record(3136,rgen,'The cell construction gives factorizations even before the left class is enlarged by retracts.','Use a common regular rank. Serializing coproducts changes neither the universal property nor the right lifting test.',known)
record(3137,ri,'The universal test justifies closing the weak classes under the specified base changes and composition.','The two intrinsic factorizations suffice. Apply preservation to comparison maps over the same base.',hy,[re0])
record(3138,rr,'With weak maps retract closed, retracts may also be admitted in saturation.','A test at a retract is obtained by extending it over the retraction and returning by the section. The dual diagram tests pullback. Lifting persists.',hy,[re0])
record(3139,rs,'The proposed accessibility condition needs more than an accessibly embedded accessible left class if it is to yield a small lifting family.','The category of embeddings in posets fails the small-generation conclusion. No specific stronger two-polar definition is fixed on those pages.',reject,[ro])
flags=srcrows('XIII_FLAGS','FINDINGS')
for w in flags:
 n=int(w['row_id'][2:])
 keys={3141:rgen,3142:re0,3144:ri,3149:rr,3151:ri,3160:rm,3161:rm,3167:rr,3168:rr,3169:rl,3170:rd,3174:rm,3175:rm}
 key=keys.get(n)
 if n==3174:key=None
 record(n,key,w['reading'],w['action']+' '+w['locator'],known)
 plus(key or w['source_id'],w['source_id'],'Reading review. '+w['locator']+'. '+w['reading']+' '+w['action'],worker='blind31')
record(3152,rm,'The four-level comparison contains implications conditional on existence of the indicated pairs.','The summary repeats the recognition proposals. Separate the bound, right closure, maximal equality and stronger barred identity.',hy,[rd,ro])
record(3153,rq,'Either one-sided exactness gives both square tests and, in the pointed case, the two long sequences.','Cancellation yields exactness. The endpoint lift works in the completed structure in both variances.',hy,[rp])
record(3154,rr,'The transfinite stability comparison does not construct diagram factorizations.','Limits of the successive comparisons are filtered colimits. Diagram existence is treated separately for the two generated structures.',hy,[rw,ro])
record(3155,rs,'Set generation for the enlarged trivial class follows if both left classes in the intersection are set-generated.','The proof uses the pseudopullback of identities into the structure on all arrows. Filtered closure alone does not provide the solution sets used by Smith.',hy,[rl,ro])
record(3156,rd,'Thomason gives existence in II for nerves.','Theorem 4.9 and Corollary 5.5 give a proper closed structure. No equality with the maximal classes is inferred.',known)
record(3157,rl,'The nested small tests suffice for the two factorizations. Unrestricted recovery remains unresolved.','Shrinking the right class by adjoining J is harmless. A solution set at the chosen generators gives the extra exact conclusion.',opened,[ro])
record(3158,rm,'The choice of both maximal left classes requires the unbarred equality and the corresponding lifting pairs.','Taking the two polars tests the largest possible cofibration class only after the factorizations have been supplied.',hy,[ro])
record(3159,rd,'The equality between universal weak maps and the intersection of their right closure with intrinsic fibrations fails.','The terminal map of a discrete pair lies in the intersection by extension and disjoint union but fails the component test.',reject)
record(3172,rr,'The first bare bound already gives the universal bound on the right polar of the intrinsic cofibrations.','A right lifting class is pullback stable. Under intrinsic factorizations the manuscript also gets the result by the intersection criterion.')
record(3173,rm,'Right exactness with closed pairs forces the intrinsic intersection to be right closed.','Intersect rL with TF and apply right closure. Both inclusions use the universal criterion.',hy)
record(3176,re0,'Exactness concerns a composite, two one-sided equalities define biexactness and closedness concerns the two polar pairs.','The definitions have different consequences, as the fibre and parity examples demonstrate.',known,[rc])
record(3177,rc,'Both closed pairs and exactness imply retract closure of the weak maps and properness.','The historical finite convention suffices. The parity test excludes using only the two equations for the ordinary classes.',hy,['prop:biloc33-exact','par:xiii-parity'])
record(3178,'subsec:xiii-representation','The localization comparison holds before exactness. Actual representatives follow with exactness.','The replacement of the pullback diagonal compares lifts inside cofibrant objects. The dual fold compares extensions between bifibrant objects.',hy,[rp])
record(3179,rf,'Either one-sided equality gives the two homotopy calculations, adjoints and calculi of fractions.','The unit is the trivial cofibration into a fibrant object. Bijectivity into those targets gives the denominator and cancellation rules.',hy,[rp,'ce:xiii-paths'])
record(3180,rq,'The two square conclusions hold by exactness on the coefficient category, including the pointed consequences.','An actual fork arrow after replacement does not give the missing homotopy. Lift a cylinder endpoint and then take a strict pair.',hy,[rp])
record(3183,rl,'The revised recognition chart works from small tests and solution sets. Its reverse selection is unsettled.','Passing from a closed pair to small generators is a separate size condition.',opened,[ro])
record(3184,'sec:xiii-diagrams','Lifting adjunctions extend to diagrams. Degree bounds concern the whole diagram and uniform closed exact structures control derived right adjoints.','This source overview combines the sieve, common bound and derived comparison results. Each has its own hypothesis.',hy,['prop:xiii-complex',ra])
record(3185,ro,'The full selection and transfer are deferred. With uniform exact structures the homotopy conclusion holds.','The ordinary Kan adjunction gives the desired right derived functor on fibrant diagrams. This leaves the preliminary size conditions open.',opened,[ra])
record(3192,ra,'Closed exact pointwise diagram structures are proper model structures on their specified domain.','The extra left condition follows by retracts. Existence of a Kan extension is a separate assumption.',hy,['prop:biloc33-exact'])
record(3222,None,'An intended consultation with Thomason is mentioned.','Scan 081 gives no reply, result or bibliographic attribution.')
for n,public,why in [
(3296,'A small family of accessible-domain generators yields the relative cell factorization.','Polar stability and the limit-stage test on XV, pp.6–9, use the domain rank, not smallness of the target.'),
(3298,'The left class is the retract closure of the cellular class or any intermediate class.','A lift against the right factor makes a given left lifter a retract of the left factor. The two bounds force the same closure.'),
(3313,'One representative for each isomorphism class of generators gives identical polars.','Transport boundary maps and the diagonal along the two isomorphisms. No equality of the chosen factorizations is required.'),
(3338,'Small generation of the trivial cofibrations with small domains supplies the other pair.','This applies the second small object factorization to the specified generating set. It does not give that set from closure.')]:
 record(n,rgen,public,why,hy,[rl],owner='Grothendieck, Montpellier 157-4, XV and Quillen in Hovey 2.1.14–15')
for d,end in [('XIII_SUP',''),('XIII_SHIFT','_candidate')]:
 for rows,key in [(ev,'CHECK_EVENTS'),(pr,'PROVENANCE'),(mc,'METHOD_CREDITS')]:
  rows.extend(srcrows(d,key+end))
ev.extend(srcrows("XIII_EXACT","CHECK_EVENTS"))
for x in srcrows('XIII_SHIFT','INVENTORY_candidate'):replace(x)
for x in srcrows('XIII_SHIFT','READING_FLAGS_candidate'):
 if flagid(x) not in {flagid(y)for y in fl}:fl.append(x)
 else:print('duplicate shift',flagid(x))
C=(B/'chapters/36_lifting.tex').read_text()
labels=[m[3]for m in numbered(C)]
for key,loc,why in [
(rgen,'1–6, scans 003–006, 011–012','Polars, continuous cell attachments and the two inequalities defining lifting.'),
(ri,'7–11, scans 013–017','Intrinsicity tests both ordinary and iterated base change.'),
(labels[0],'10–11, scans 016–017','The three-element test isolates the necessity of a supply of intrinsic factorizations.'),
(rl,'14–21, 42–44, scans 020–027,049–051','Enlarging the ordinary generating set forces the nesting without presupposing maximal lifting classes.'),
(rm,'21–26, scans 027–032','The right intersection obstruction and the maximal choice use different closures.'),
(rd,'26, scan 032','The discrete terminal example is Grothendieck’s. Two independent extension tests fill the lifting step.'),
(rc,'27–29, scans 034–036','Keep ordinary classes and enlarge trivial classes, verifying lifts by retracts and base changes by intrinsicity.'),
('ce:xiii-fibres','27, scan 034, note 20','Tests failure of the marginal implication by the missing retract of the infinite fibre.'),
('par:xiii-parity','29, scan 036','Finite dimensions modulo two separate the two ordinary polar equalities from full closedness.'),
(rp,'29–32, scans 036–039','Replacement first, then the congruence with both homotopies, before using the completed pairs.'),
('ce:xiii-paths','30, scan 037, note 22','Distinguish the raw relation for designated paths from the union over broad paths.'),
(rq,'32–34, scans 039–041','Representability of arrows in the fork is distinguished from compatibility of homotopies.'),
(ro,'17–21 and 42–44, scans 023–027,049–051','The reverse selection and the transfer problem remain separate from the construction at specified tests.')]:
 credit(key,gkey,'Alexander Grothendieck','Montpellier 157-4, XIII, ms. '+loc,why,'idea')
for key,book,person,loc,why in [
 (rgen,'Hovey1999','Daniel Quillen and Mark Hovey','Lemma 1.1.9 p.5 and Theorem 2.1.14, Corollary 2.1.15 pp.32–33','Construct a left factor by all lifting problems and use the retract square for the converse.'),
 (rgen,'GrothendieckDerivateursXVwk','Alexander Grothendieck','Montpellier 157-4 XV ms.6–12,24–25,40–41','The isomorphic representative and the second generation condition serve different functions.'),
 (rs,'RosickyXIII','Jiří Rosický','Introduction p.1 and Example 3.7(2) p.4','Order embeddings in Pos. The bounded-subset construction tests arbitrary sets of embedding generators.'),
 (rs,'MakkaiCellXIII','Michael Makkai and Jiří Rosický','Theorem 3.2 pp.7–12, Remark 3.8 p.13','Use the pseudopullback of the identity functors to recover intersection with small generation.'),
 (rs,'HuMakkaiXIII','H. Hu and M. Makkai','Theorem 2.1 p.101 and 2.2 p.106','Add cone reflectivity for the accessible embedding.'),
 (rs,'BournXIII','Dominique Bourn and Jiří Rosický','Theorem 2.2 pp.3–4, Theorem 2.4 and Remark 2.5 p.5','Use the cosieve criterion and encode objects as identity arrows. Failure under the negation of Vopěnka does not decide the special weak class.'),
 (ri,'BrownBiloc33','Kenneth S. Brown','pp.419–421','Path factorization on the fibrant side gives no second lifting pair.'),
 (rl,'Beke2000','Jeff Smith as given by Tibor Beke','Theorem 1.7 pp.8–10','Recognition by solution sets and stability of the weak left class.'),
 (rd,'Thomason1980','Robert W. Thomason','Theorem 4.9 p.321 and Corollary 5.5 p.323','Existence and properness in Cat, separate from the identification of the two maximal pairs.'),
 (rc,'Hovey1999','Mark Hovey','Lemma 1.1.9 p.5','Use the lifting retract before assuming that the designated class contains its retracts.'),
 (rc,'QuillenLinear33','Daniel Quillen','Definitions 1.1.1 pp.14–15 and 1.5.1 pp.66–67, Propositions 1.5.1–2 pp.70–71','The full criterion includes a description of W. The right lift in the retyped proof on p.71 retracts a trivial fibration.'),
 (rp,'QuillenLinear33','Daniel Quillen','Definition 1.1.4, Lemmas 1.1.1–7 pp.19–25, Theorem 1.1 pp.26–29','Apply the homotopy theorem to the completion. Retain also the two replacement arguments under weak assumptions.'),
 (rf,'QuillenLinear33','Daniel Quillen','Corollaries 1 and 2 p.30','A map into a bifibrant object extends uniquely modulo the indicated relation. The dual source is the fibrant quotient.'),
 ('ce:xiii-paths','KurzRosickyXIII','Alexander Kurz and Jiří Rosický','Author version dated 5 October 2004, Definition 3.1 pp.5–6, Observation 3.3 pp.6–7, Example 3.6 pp.8–9','Dualize the graph example. Prescribe the edge itself. Adjacency alone misses the loop test.'),
 (rq,'QuillenLinear33','Daniel Quillen','Covering homotopy corollary p.20, Theorem 1.2 p.39 and Propositions 1.3.3–5 pp.46–54','Endpoint lift rectifies the homotopy. Iterate fibre and cofibre sequences in the pointed case.'),
 (rq,'Hatcher2002','Allen Hatcher','Theorem 1.7 pp.29–30','Loops detected by lifting to the line explain nonuniqueness in the weak pullback.')]:
 credit(key,book,person,loc,why)
for i,body0 in [
 (4,'Sealed C2_XIII_BLIND/attempt.md. Alternating fence forces an injection on components, including the zero-length zigzag. The other proof in C2_XIII/FIRST.md gives a summand by two projections with homotopies over B.'),
 (5,'C2_XIII_EXACT/ATTEMPT and ADDENDUM. Compare both retracts, then factor a change of source by C and TF. No split-pair axiom required.'),
 (6,'C2_XIII_EXACT/ATTEMPT. The omitted fibre of cardinality two retracts from a permitted fibre. The doubly reduced variant stays exact.'),
 (7,'C2_XIII_EXACT/ATTEMPT. Two explicit conversions and a mixed lift for transitivity. Factorization of a weak arrow only occurs after moving to bifibrant objects.'),
 (9,'C2_XIII/DIAGRAM_REPROOF.md. A free action on a pair gives a pointwise lift with no natural lift.'),
 (11,'C2_XIII/DIAGRAM_REPROOF.md. Order by predecessors. The cospan test follows from the three comparisons. Under opposite convention the cosieve becomes a sieve.'),
 (14,'C2_XIII/DIAGRAM_REPROOF.md. Transpose the two lifting problems then apply Brown on fibrant objects. Existing limits and both structures matter.'),
 (19,'C2_XIII/XIX_TEST.md. In characteristic p the alternating resolution has zero differential after Hom into the trivial module. Either bounded adjoint would force vanishing.'),
 (24,'C2_XIII_SHIFT/attempt.md. Independently interleaved diagrams over the successor ordinal and verified the cofinal family criterion. The reverse test uses the singleton stage in the power set of the small subsets.')]:
 plus(labels[i-1],labels[i-1],body0,chk,'blind31'if i in (4,24)else'bpcheck'if i in (5,6,7)else'coordinator')
plus('par:xiii-parity',ixr['B-03177']['source_id'],'All 62 factorizations passed, all 62 incorrect parity controls failed. Check includes 1615 lifting squares, 163 base and 163 cobase changes. The conclusion requires the full closedness hypothesis. See C2_XIII_EXACT/controls.py.',comp,'bpcheck')
plus('ce:xiii-paths',ixr['B-03179']['source_id'],'Seven designated versus nine broad pairs, two failures of transitivity. Of 2570 vertex-surjective maps, adjacency gives 1703 false positives. The missing prescribed edge is essential.',comp,'bpcheck')
plus('par:size13-ind','SGA4IAction','Checked French I 8.7.5(a) lines 3986–4004 and I 9.18(a,b) lines 6497–6527 in the corrected French tree. Use singleton top in the ordinal interval. Full faithfulness detects only diagrams in C. Part (b) uses only sufficiency. No existing Chapter 1–35 citation of that converse was located.')
app=[
 ('o','The three-term chain isolates the missing factorization at 1 to 2.'),
 ('r','The nested small sets and the Smith step use different hypotheses. The second adjustment shrinks the fibrations.'),
 ('r','The unbarred intersection tests compatibility. Its right closure is necessary, and the two explicit pairs suffice with the indicated factorizations.'),
 ('r','Grothendieck gives the example. The collage proof forces whole summands and the alternative fence proof suffices for extension.'),
 ('r','A retract transports lifting even without membership in the designated class. This completes both sides without changing the ordinary classes.'),
 ('o','Infinite or singleton fibres omit a required retract. Restricting complements too gives exactness on neither side while the composite is still all maps.'),
 ('r','Quillen applies after completion. The two replacement comparisons and the mixed homotopy argument give the weaker-hypothesis version.'),
 ('r','The directed graph of Kurz and Rosický is used oppositely in two different weak structures, with a prescribed-edge test.'),
 ('o','The right factor of the functorial coproduct construction fails on an arrow. A free action excludes a fixed lift.'),
 ('r','The relative sieve restriction needs only the two displayed limits and a closed right class.'),
 ('r','The inverse Reedy construction needs finite limits and colimits here. The matching tests identify the historical fork criterion.'),
 ('r','One corresponding intrinsic leg suffices on each side. The comparison passes through their common base.'),
 ('r','Strictification of arrows and saturation give the stated finite-product and conservativity tests.'),
 ('r','Admissibility on all existing shapes follows from the two model structures. The finite slice comparison uses the matching sieve.'),
 ('r','Towers and actions require the diagram test. The two-object truncation of the simplex category needs only evaluation.'),
 ('r','The common degree bound is essential. For unbounded complexes the two derived adjoints use the same pointwise marking.'),
 ('r','The two known transfers give opposite Kan adjoints and require distinct smallness hypotheses.'),
 ('o','Regular and trivial actions disprove the two literal tests. The needed inclusions remain valid.'),
 ('o','The cyclic resolution obstructs both bounded adjoints to the same restriction.'),
 ('r','The SGA rank comparison is combined with König’s obstruction to the asserted general GCH rule.'),
 ('r','Adjoining a single greatest element suffices without the exponent bound in the presentation argument.'),
 ('r','Ambient quantification is essential for the direct implication. The same-rank converse fails on the ordinal interval.'),
 ('r','The triple category and fresh apex yield closure under the stated presentation and accessibility assumptions.'),
 ('r','A cofinal family of small subsets gives a uniform change of rank. The power set of the poset of small subsets proves necessity, and the successor always works.')]
bpwhy=['A successive product survives the action and also the relative bar construction.','The filtration must follow coefficient vectors until the first exponent below the top, allowing transfinite stages.','Moving marked monomial factors between stages preserves the scalar telescope.','Delaying each truncation until last occurrence gives eventual factorization through the label evaluation.']
scope=[];findings=[]
def printed(m,n,level,why):
 typ,title,label,statement=m.groups()
 row=[x for x in mc if x['label']==label]
 assert row,(n,label)
 authors=' / '.join(dict.fromkeys(x['precedent']+' '+x['locator'] for x in row))
 rec='See records/'+('C2_BP_BLIND/COMPARISON.md and C2_F14_NEXT/SOURCES.md' if n.startswith('29')else'C2_XIII/COMPARISON.md, C2_XIII_DIAGRAM/COMPARISON.md, C2_XIII_EXACT/COMPARISON.md and C2_XIII_SIZE/comparison.md')+' and the itemized provenance and method records.'
 inv.append(dict(row_id='B-PRINTED-C2-'+n.replace('.','-'),source='printed statement',source_id=label,kind=typ,statement=statement.strip(),place='Chapter '+n.split('.')[0]+', '+n,printed_label=label,status='proved',checks=who+' '+now+'. '+rec,credited_to=authors+'. '+project+'. '+why,reason=why,processing_state='Checked at printed scope. See separate production records.',source_title=title,printed_components=label))
 ti.append(dict(printed_label=label,tier='d',scope=title,human_inputs_access='a. '+authors,basis=why,search_record=rec))
 scope.append('|'.join([label,level,why]));findings.append('- '+n+' ['+label+'] '+why)
 plus(label,label,'Statement-level comparison. '+why+' '+rec)
for i,m in enumerate(numbered(C)):printed(m,'36.'+str(i+1),*app[i])
for i,m in enumerate(bp):printed(m,'29.'+str(25+i),'o',bpwhy[i])
print(base,[len(t)for t in items],len(new),len(scope))
print('index decisions',collections.Counter('await' if not x['status'] else 'open' if x['status'].startswith('open') else 'decided'for x in inv if x['source']=='index'))
for rows in items:
 for z in rows:
  assert set(z)==set(rows[0]),z
if '--apply'in sys.argv:
 update(*zip(names,items))
 insert_scopes('\n'.join(scope))
 for name0,v,n0 in zip(names,items,base):write(D/('INSERTED_'+name0+'.tsv'),v[n0:])
 write(D/'ADJUDICATIONS.tsv',new)
 p=B/'NEW_FINDINGS.md';p.write_text('\n'.join(line for line in p.read_text().splitlines() if not line.startswith('- Lemma 12.27 [lem:biloc33-finite]'))+'\n')
 add('NEW_FINDINGS.md','## Spectral telescopes and lifting structures\n\n'+'\n'.join(findings)+'\n\nThe parity example at par:xiii-parity uses finite limits and colimits. The SGA 4 I 9.18(a) qualification at par:size13-ind leaves part (b) unaffected. Chapter 12, Lemma 12.27 is now attributed to the known π-Base results, with its special order test retained.')
