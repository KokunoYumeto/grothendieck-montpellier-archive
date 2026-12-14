from datetime import datetime,timezone
from pathlib import Path
import csv
stamp=datetime.now(timezone.utc).isoformat()
seal=Path("SEAL.txt").read_text().splitlines()[0]
add=Path("ADDENDUM_SEAL.txt").read_text().splitlines()[0]
who="GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, worker bpcheck"
ind="independent re-proof"
chk="targeted proof check"
comp="computation or formal certificate"
used="used and rechecked in this run"
ref="refuted, with the refined statement's id"
rows=[]
def addrow(sid,source,msg,typ=chk,at=stamp):
    name='ATTEMPT.md' if at==seal else 'ADDENDUM.md' if at==add else 'controls.txt' if typ==comp else 'COMPARISON.md'
    rows.append([sid,at,who,typ,msg+' See records/C2_XIII_EXACT/'+name+'.',source])
addrow('prop:xiii-complete','E:SA32:B-200109',r'Separate same-model calculation before proposed proofs. Lifting follows by retracts. For arbitrary changes of base the sealed addendum removes the conditional split-pair hypothesis by factoring the base map and applying \(\mathrm M^{\prime\prime}\) twice.',ind,add)
addrow('ce:xiii-fibres','XIIIa-B041',r'The sets factorization works at the empty target and on every fibre. Omitting the two-element fibre defeats right exactness. Optional omission of nonempty finite complements also defeats left exactness.',ind,seal)
addrow('prop:xiii-hom','E:SA32:B-200110',r'Finite zigzags become ordinary maps between bifibrant replacements. The mixed lifting argument proves transitivity. Restrict right homotopies and postcompose left ones to recover the original endpoints.',ind,seal)
addrow('subsec:xiii-squares','E:SA32:B-item-200546',r'For a cofibrant test object adjust a representative by lifting a single cylinder end. One intrinsic leg suffices for comparison with a fibrant span. The circle disproves uniqueness. The independent check covers the Hom comparison and its dual.',ind,seal)
addrow('prop:xiii-complete','E:SA32:B-item-200542',r'The split-pair condition is unavailable under the convention of scan 013. Both the intrinsic-class test and the change-of-source factorization prove stability using two out of three.')
addrow('ce:xiii-fibres','XIIIa-B041',r'Left exactness with retract closure of \(C,F,W\) alone fails to identify the designated \(TF\). The replacement in prop:xiii-complete works for the enlarged class.',ref)
addrow('ce:xiii-fibres','XIIIa-B044',r'The variant with empty or infinite complement already has the stated stability operations and is exact on neither side. Constructional stability therefore gives only the weak conclusion.',ref)
addrow('par:xiii-parity','XIIIa-B051',r'Under the finite convention dimension parity supplies both polar equalities and biexactness while \(0\to k\) is an inverted nonweak retract. Quillen requires the additional composite clause. The uncertain arbitrary-colimits reading is outside this counterexample.',ref)
addrow('par:xiii-parity','XIIIa-B051',r'Bounds over \(\mathbb F_2\) include \(31\) maps, \(62\) positive and \(62\) negative parity controls, \(1615\) lifting squares and \(163\) comparisons of each variance.',comp)
addrow('prop:xiii-complete','XIIIa-B052',r'Rechecked the definition and consequences in Quillen, pp. 66–71. Perfect structures still give saturation. The retypeset right-lifter argument uses a retract of a trivial fibration.')
addrow('prop:biloc33-exact','E:SA32:B-item-200543',r'Exactness with both closed pairs identifies both intersections by lifting and retracts. The uniform hypotheses on XIII, p. 57, suffice for this and the Brown argument using preservation of trivial fibrations.',used)
addrow('subsec:xiii-representation','E:SA32:B-item-200544',r'The two pullback projections agree after cofibrant replacement by their common weak section. In the dual argument the fold extends after fibrant replacement. The retypeset map to a fibrant replacement must be a trivial cofibration.')
addrow('prop:xiii-hom','E:SA32:B-item-200545',r'Completion allows either broad or designated path and cylinder at the indicated endpoints. The cylinder boundary in the retypeset p. 20 argument need only be a cofibration.')
addrow('par:xiii-fractions','XIIIa-B064',r'Extension through the unit gives the Ore square and cancellation into a bifibrant target. The dual source is the fibrant category and the fully faithful adjoint is on the left.')
addrow('ce:xiii-paths','XIIIa-B060',r'Corrected the edge test in the author preprint of Kurz and Rosický, Example 3.6. A specified loop can fail to lift despite adjacency. The complete graph projection passes the corrected criterion. Both designated counterexamples and the broad-path calculation survive.')
addrow('ce:xiii-paths','XIIIa-B060',r'Explicit multigraph morphisms give \(7\) designated and \(9\) broad pairs, with \(2\) transitivity failures. The two generator tests equal prescribed-edge lifting over \(2570\) cases. Adjacency has \(1703\) false positives.',comp)
addrow('subsec:xiii-squares','XIIIa-B068',r'Exactness alone supplies weak pullback and pushout exactness by lifting in the completion. The extra fork hypothesis is dispensable. This argument makes no uniqueness claim.',ref)
addrow('prop:xiii-glue','E:SA32:B-item-200546',r'Changing one intrinsic leg over a fixed base uses the universal test. Changing the opposite leg and the base uses intrinsicity. These comparisons justify the strict pullback model in subsec:xiii-squares.',used)
addrow('prop:xiii-complete','XIIIa-B074',r'For XIII, pp. 35–36 and 42, the assumption \(TF=r(C)\) gives the needed retract closure, so left exactness does imply right exactness there.')
addrow('prop:xiii-diagrams','XIIIa-B070',r'The proof of detection of isomorphisms on XIII, p. 55, retains strong saturation as an explicit premise. The ordinary arrow up to isomorphism supplied by exactness suffices. The two exterior equalities alone would not identify every inverted evaluation with a member of \(W\).')
addrow('par:xiii-parity','XIV.052',r'The zero-endomorphism implication needs retract closure of \(W\) or another reason to detect membership. In the finite example a representative of \(\Omega k\) is \(k\), whose zero endomorphism is weak while \(k\to0\) is not. The conclusion about the zero object in the localization and the ordinary closed-model examples survive.')
addrow('par:xiii-parity','XV4-030',r'The finite example also defeats the marginal Corollary 4, even with both exterior classes polar. Corollary 3 retains its extra containment of both retract closures. The later construction assumes \(r(C)\subseteq W\), which the example fails.')
with open('CHECK_EVENTS.tsv','w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['statement_id','date','who','type','outcome','original_statement_id'])
    w.writerows(rows)
