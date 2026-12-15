"""From the workspace root, python3 -B b/records/C2_006/integrate.py.
The default writes only local candidate registers. --apply is reserved to the coordinator.
Requires actual chapters after insert.py and refine.py. No external requests.
GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind31.
"""
from base import *
import sys
assert __debug__
B=here.parents[1]
date=datetime.now(timezone.utc).isoformat()
project='GPT-6 Astra (OpenAI), ChatGPT Pro mode'
who=project+' (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, blind31'
old=project+' (SA32 project attribution), SA32, agent c, 157-2 and 157-4 supplements, individual settings unreported'
hist='2026-11-27'
proof='targeted proof check';comp='computation or formal certificate'
counter='false as stated, with the counterexample and the corrected statement'
qualified='proved under the hypotheses of the printed statement'
cited='known, cited'
root='records/C2_006/'
def read(k):return list(table(B/(k+'.tsv')))
names=('INVENTORY','CHECK_EVENTS','PROVENANCE','METHOD_CREDITS','READING_FLAGS')
allrows={k:read(k)for k in names}
cand={k:[] for k in names}
inv={r['row_id']:r for r in allrows['INVENTORY']}
def get(n):return inv['B-%05d'%n]
ix=indexed()
def data(n):return load(ix[get(n)['source_id']])
def chapter(name):return (B/'chapters'/(name+'.tex')).read_text()
w=chapter('weak_localizers');l=chapter('36_lifting')
ms=chapter('total_action_criterion');fr=chapter('weights_excision')
tr=chapter('endpoint_supplements')
tex='\n'.join(p.read_text() for p in (B/'chapters').glob('*.tex'))
a='par:c006-';b='par:m19-collage';c='cex:total-right-zeros';t='prop:paths-triangle'
def label(key):return key if ':' in key else a+key
def number(k):
 return 1 if k in (b,c) else 36 if k==a+'endpoints' else 7 if k.startswith(a) else 4
def excerpt(k):
 if k==b:return 'In particular Grothendieck'+ms.split('In particular Grothendieck',1)[1].split('\n\n')[0]
 if k==c:return 'For the live corollary on 157-4'+fr.split('For the live corollary on 157-4',1)[1].split(' On \\(V^',1)[0]
 text=(tr if k==t else l if k==a+'endpoints' else w)
 p=text.split('\\label{'+k+'}',1)[1].strip()
 if k==t:return p.split(r'\end{proposition}')[0].strip()
 if k==a+'endpoints':return p.split('For the further question on XIII')[0].strip()
 return re.split(r'\n\\(?:paragraph|section|subsection|begin\{(?:proposition|theorem|lemma))',p)[0].strip()
def event(k,oid,body,kind=proof,earlier=False):
 assert '\\label{'+k+'}' in tex,k
 cand['CHECK_EVENTS'].append(dict(statement_id=k,date=hist if earlier else date,who=old if earlier else who,type=kind,outcome=body,original_statement_id=oid))
new={}
def decide(ids,key,reason,status='proved',more=(),credit=''):
 k=label(key);passage=excerpt(k);assert passage in tex and 80<len(passage)<8000,(k,passage[:65],len(passage))
 assert '\\section' not in passage and '\\label{' not in passage and '\\end{proof}' not in passage
 for n in ids:
  z=get(n).copy();y=data(n)
  assert n not in new and z['printed_label']=='not printed' and not z['status'],n
  lid=z['source_id']
  loc='Montpellier 157-4, scans '+', '.join(map(str,y['scans']))
  z.update(statement=passage,place='Chapter '+str(number(k))+', '+k+'. '+loc,printed_label=k,status=status,checks=(z['checks']+' '+who+' '+date+'. Targeted statement, proof and source check. See '+root+'CROSSWALK.tsv, REPEAT.log and LOCAL.log.').strip(),credited_to='Alexander Grothendieck, '+loc+'. '+credit+' Historical check scopes for SA32 and additions by '+project+', SERIES_BOOK_VI_C2, TOME_VI_B are distinguished in '+root+'COMPARISON.md and the event and method records.',reason=reason,processing_state='Adjudicated at the stated scope. Production tracked separately.',printed_components='; '.join([k]+[label(x)for x in more]))
  cand['INVENTORY'].append(z);new[n]=z
  event(k,lid,'SA32 supplement received in C2 message 006. '+loc+'. '+reason+' See '+root+'COMPARISON.md.')
  if status==counter:event(k,lid,'Corrected statement at '+k+'. '+reason,"refuted, with the refined statement's id")
decide([3896],'components','The component multiplicity is constant over each target component. Reduction modulo four gives unique lifts and two disconnected points in each strict fibre.')
decide([4111],'components','The author retracts the factorization converse. The component construction satisfies F while the connected double covering fails the perfect-map test.',counter)
decide([3898,4108],'minimum','The implications survive intersections. Moderate cancellation includes the split rule, and filtered closure gives the same minimum with sequential closure.',more=['prop:wk27-minimum','prop:rigid-filtered'],credit='D.-C. Cisinski, Theorem 6.1.18, p. 242.')
decide([4113],'minimum','Contrary to the suspicion on 341 the bare minimum is filtered closed and admits intrinsic factorizations by the right proper model structure.',counter,['prop:wk27-minimum','prop:rigid-filtered','prop:hot30-sharp'],'D.-C. Cisinski, Theorem 6.1.18. R. W. Thomason, Corollary 5.5.')
decide([3927,4115],'rectangle','The nine-node Boolean test has sixteen models. The all-false rectangle with F true satisfies all internal converses. No assertion of categorical realizability.')
decide([3899,3901,4119,4120],'pairs','With filtered closure the bounded-pair enlargement criterion is equivalent to generation at the successor rank. Alternation compares arbitrary adapted presentations with the canonical one. The order must be componentwise.',qualified)
decide([3902],'witness','Finite Kan data are supported on finitely many original arrows. Iterated countable enlargement handles all component and based homotopy problems.',more=['pairs','lem:wk27-access','prop:rigid-filtered'],credit='Kan replacement as in Cisinski, Propositions 2.1.39 and 2.3.19. Countable-pair reconstruction by SA32 agent c, C4-M5.')
decide([3903],'list','The two possible classes under the fibre test are separated by reverse excision. Full (6) leaves only the total class, excluded by the containment proviso.',more=['thm:wk27-perfect','prop:finite-failure-reverse-excision'])
decide([4121],'list','The countable generation survives. The additional list including reverse gluing fails by comparing the two-cone cover with the point covered twice.',counter,['witness','pairs','prop:finite-failure-reverse-excision'])
decide([3904],'loops','The total class disproves unconditional connectedness. Under component preservation it follows immediately, and path witnesses yield countable bounds for the component test.',more=['witness'])
decide([3905,4123],'loops','Transport a chosen representative on the final coslice. The countable diagonal uses directed posets with the specified suprema and a filtered-colimit preserving loop model. The proof verifies an explicit simplicial replacement.',qualified,['witness'])
decide([3911,4134],'model','The single-square argument and full filtered closure recover the relative axiom independently. The accessible Thomason presentation gives strong saturation and a model derivator. No circular presheaf recovery is needed.',more=['lem:wk27-span','thm:wk27-relative'],credit='Cisinski, Theorem 5.2.15 and Groth, Theorem 1.34 and Proposition 1.36.')
decide([3912],'model','The inclusion of fibrations is exactly right properness, by testing a weak map against the base identity and changing base to its target. The homology example disproves automatic right properness.',more=['thm:fib30-ring','thm:fib30-proper'],credit='Grothendieck XV 7.4(5) and Cisinski, Theorem 5.2.15.')
decide([3916],'model','The proper category model is Thomason’s 1980 paper. The author dates learning the Dwyer map construction to 1983.',cited,credit='R. W. Thomason, Definition 4.1, Theorem 4.9 and Corollary 5.5.')
decide([3917,4140],'model','The accessible structure is left proper. Right properness needs properness of the localizer, which fails for constant integral homology. A proper extension would give both intrinsic factorizations.',qualified,['thm:fib30-ring','thm:fib30-proper','thm:wk27-relative'],'Thomason, Theorem 4.9 and Corollary 5.5. Cisinski, Theorem 5.2.15.')
decide([3913,4136],'endpoints','The literal unchanged-endpoint claim fails on the two-element lattice. Replacement and a saturated test give the corrected detection argument. Arbitrary decomposition fails for general relative categories, independently of the model case.',counter,['prop:xiii-hom','prop:xiii-diagrams','ce:mc-detection'],'Grothendieck XIII, scan 040, Quillen’s homotopy theorem and Groth, Theorem 1.34 and Proposition 1.36. Agent c, C4-M10 supplies the two-element example.')
decide([3914,3915,4137],'constant','Presheaf variance gives the opposite category. The twisted-arrow projections identify it naturally in the localization. Apply the relative product comparison and Yoneda. Evaluation at the initial object gives the second counit, and inversion by Hom tests is saturated.',more=['prop:wk27-left','prop:wk27-split'],credit='Grothendieck XVI, pp. 111–116 and Maltsiniotis, Proposition 1.1.21.')
decide([3920,4143],'empty','The nonemptiness functor detects the class. The reverse square, intersection and piece failures are separate witnesses. The empty-source factorization proves the cancelled existential test.',more=['pairs','prop:wk27-sums'],credit='G. Maltsiniotis, Example 1.1.30, p. 28. Distinct reverse witnesses in SA32, C4-M11.')
decide([3922,4145],b,'Adjoining the incoming disjoint sum uses tagged precomposition. The tags remain distinct for equal chosen objects.',more=['prop:total-action-collage'])
decide([4129],t,'The last-element map is homotopic to the subdivision homeomorphism. Six steps cannot wind around the twelve-cycle. Recursion and matrix trace give 456 maps.',credit='Grothendieck XVI, ms. 93 and 95. Quillen, §1, Proposition 2. Agent c, C4-M8 counted the reverse maps.')
decide([4144],c,'The live inclusive W1 corollary fails for the fork, using the precise low truncation criterion. The filtered-input converse holds for fundamental localizers.',counter,['prop:final-truncations','par:match-filtered-inputs'],'The fork test is in SA32 C4-M12, which used the low truncation theorem at statement scope.')
assert len(cand['INVENTORY'])==len(new)
print('Decisions',len(new),sorted(new))
# Distinguish overlap with the actual passages from headings and related claims.
direct=sorted(int(n[-5:])for n,z in inv.items() if isdirect(z['source_id']))
assert len(direct)==122
ranges={1:'5–8',2:'9–15',3:'16–25',4:'26–35',5:'36–47',6:'48–55',7:'56–61',8:'62–67',9:'68–73',10:'74–79',11:'80–89',12:'90–95',13:'96–103',14:'104–110'}
sections={}
def group(ms,ids,scope):
 for n in ids:
  assert n not in sections,n
  sections[n]=('c4_mathematical_checks.md '+', '.join('C4-M%d L%s'%(m,ranges[m])for m in ms)if ms else 'report_c4.md L25–69, index context only',scope)
group([1],[3892,4106],'The weaker unit is universal for W. The stronger unit needs its own weak fibration hypothesis. No identification with the all-type replacement.')
group([1,2],[3893,4107],'Only the implication graph and premise change. The alternating construction and full biconditionals still require verification.')
group([2],[3894,4109,4117],'Scan 323 uses composition. Scan 337 states 7F. The latter implication under bare axioms does not follow from the graph.')
group([],[3895,4110],'Existing forward result. No new direct proof of gluing in the supplements.')
group([3],[3896,4111],'Author’s component example with an explicit eight-to-four categorical covering here.')
group([2,3],[3897,4112,4114],'The factorization example decides no internal separation. No decision on all truncation tests under bare axioms.')
group([7],[3898,4108,4113],'Intersections and Cisinski 6.1.18, with the split-rule check. The current text also supplies 7F at the minimum.')
group([4,5],[3899,4119],'Scope extended here. The historical canonical case alone does not establish the equivalence for arbitrary adapted presentations.')
group([6],[3900,4118,4122],'The diagonal and connectedness qualifications alone do not check the entire perfect replacement reduction of 5.1 or 5.5.')
group([4],[3901,4120],'Componentwise order and bounded unions. Present text supplies the interleaving needed for the converse.')
group([5],[3902],'Countable witnesses. No transfer from finite accessibility for simplicial sets.')
group([5,7],[4121],'Countable generation survives, full reverse gluing does not. The old report had only the statement of the reverse witness.')
group([7],[3903],'The reverse witness and the fibre criterion are proved separately in this book.')
group([5,6],[3904],'Total class obstruction to connectedness and countable path supports.')
group([6],[3905,4123],'Final coslice and diagonal under countable continuity. The book verifies a specific loop model.')
group([],[3906,4124],'Current loop proof obtains connectedness directly. The narrower comments in M6–7 supply no new proof of this theorem.')
group([],[3908,4128],'An existential choice of factors need not be shared by two classes simply by intersecting their statements. No general intersection claim is admitted.')
group([],[3909,4130],'Separate the existence, exactness and variance questions. Coverage incomplete.')
group([],[3910,4131],'Chapter 7 resolves forward gluing and left Kan extensions for relative localizers. The exact left-square scope still needs separate matching.')
group([14],[3911,4134],'Uses the full filtered recognition statement. The book proves it independently and uses the Cat presentation.')
group([9],[3912,3917,4140],'Properness distinguished from model existence. The counterexample uses the internal ring theorem.')
group([10],[3913,4136],'Counterexample concerns fixed endpoints. The general decomposition failure uses Chapter 34. The model and representative hypotheses are separate.')
group([14],[3914,3915,4137],'Yoneda with constants and the evaluation counit. The book retains relative Theorem A and treats the presheaf opposite explicitly.')
group([9],[3916],'The Thomason date is a separate check of scans 399–400 and the original publication.')
group([14],[3918,4141],'No proof of the entire table, especially the sequential margin.')
group([],[3919,4142],'Cancelled diagrams do not determine the intended endpoint, even though the relative pushout formula is available.')
group([11],[3920,4143],'Weakness by emptiness. Three different reverse witnesses and the cancelled existential factorization.')
group([12],[3921,4144],'Fork in the live inclusive W1 corollary. The earlier agent reused the low truncation criterion only at statement scope.')
group([13],[3922,4145],'Tagged representable sum and precomposition. No consequence for totality inferred.')
group([13],[3923,4146],'Unfixed symbol and missing global object. No homology theorem formulated.')
group([],[3924,4147],'A general base-change law cannot supply the missing antecedent square or determine the glyph.')
group([],[3925,4132],'Existence and prescribed projection are different tests. The precise right Kan scope remains separate.')
group([14],[3926,4133,4138],'Only the initial-object step is directly checked. No unrestricted one-sided Brown assertion.')
group([2],[3927,4115],'Logical enumeration only. The all-false rectangle permits F true.')
group([7,8],[3928,4125,4127],'Minimum rules out a smaller fundamental localizer. Distinct torsion and simple structure questions remain.')
group([7],[4126],'Long list resolved on the displayed fibre-test reading. No admission of every claimed equivalence involving unsuffixed (7).')
group([8],[3907,4129],'Last-element degree and reverse enumeration. No dependence on the absent scan 370.')
group([9],[4135],'The general implication fails. The additional specific presheaf path formula remains separate.')
group([3,14],[4139],'Recovery and component examples are available. The whole list of fibration equivalences has different scope.')
def section(n):
 if n in sections:return sections[n]
 num=int(get(n)['source_id'][-3:])
 if num<=203:return 'c2_mathematical_checks.md §1 L5–14','Signed transition allocation and nerve monoid. The extra comonoid interpretation is outside the current claim.'
 if num==204:return 'c2_mathematical_checks.md §§1–3','Raw length arithmetic is adjacent only. No separate historical check inferred.'
 if num==205:return 'c2_mathematical_checks.md §3 L35–40','One common vertex and functorial gluing. Two endpoints give only two objects in the one-edge test.'
 if num<=210:return 'c2_mathematical_checks.md §2 L15–34','Fixed-end contractions, evaluation and restricted components. The wide-class converse has a separate proof in the book.'
 if num==211:return 'c2_mathematical_checks.md §§1,4','Run compression in the current text. No separate historical proof inferred.'
 if num==212 or n in (4102,4105):return 'c2_mathematical_checks.md §7 L69–89','Ind formulas or root reuse only. No automatic derived total-space comparison.'
 if num<=216:return 'c2_mathematical_checks.md §4 L41–56','Existence and connectedness, hurried-map and reversal corrections. The old supplement had only the stronger contractibility statement.'
 if num==217:return 'c2_mathematical_checks.md §5 L57–60','Whiskering with arbitrary vertical arrows keeps endpoints fixed. Interior markings require a separate test.'
 return 'c2_mathematical_checks.md §§6–7 L61–89','Strictification up to equivalence, reachability and the literal slice obstruction. The stack convention and fully faithful transition issue need their own arguments.'
walk=[]
for n in direct:
 z=new.get(n,get(n));y=data(n);k=z['printed_label']
 locus,scope=section(n)
 linked=y.get('items',[]) or [data(j)['id'] for j in direct if y['id'] in data(j).get('items',[])]
 walk.append(dict(row_id=z['row_id'],eid=z['source_id'],linked=', '.join(linked) or 'none',source='Montpellier '+str(y['cote'])+' scans '+','.join(map(str,y['scans'])),supplement=locus,extent=scope,decision='new' if n in new else 'existing' if z['status'] else 'deferred',printed=k,components=z['printed_components'],status=z['status']))
 if n not in new and z['status']:event(k,z['source_id'],'006 scope reconciliation. '+locus+'. '+scope+' See '+root+'CROSSWALK.tsv.', 'used and rechecked in this run')
put('CROSSWALK.tsv',walk)
assert len(walk)==122
for n in [2502,2503,2504,4148,4149,4150]:
 z=get(n)
 event(z['printed_label'],z['source_id'],'Supplement scope comparison, c2_mathematical_checks.md '+('§1 L5–14. The signed transition data support the weighted substitution check.' if n<3000 else '§7 L69–89. Component formula checked. Roof and total-space comparison are cited back to root. No independent derived assertion by agent c.'),'used and rechecked in this run')
# The files document earlier activities, without the individual execution settings.
def oldevent(n,key,s,computational=False):
 event(label(key),get(n)['source_id'],'SA32 final return delivered by C2 message 006. '+section(n)[0]+'. '+s,comp if computational else proof,True)
for n,key,msg in [
 (3872,'par:all-type-signed','Indexing direction and unique decomposition by descendants.'),
 (3877,'cor:all-type-components','Signed evaluation and fixed-end contractions.'),
 (3876,'lem:all-type-action','One-vertex amalgam and gluing.'),
 (3884,'lem:all-type-order','Connectedness cases. Contractibility was read at statement scope.'),
 (3887,'lem:all-type-action','Endpoint-fixed induced transformations.'),
 (3889,'prop:reach23-ind','Split replacement and countable chain.'),
 (3890,'counter:reach23-slice','Parallel-arrow counterexample with identity fibration.'),
 (4105,'prop:diagram-preorder','Component formula for arbitrary test and finite parameter comparison.'),
 (3896,'components','Author’s factorization and covering.'),
 (3898,'minimum','Minimum by intersection, split rule, and Cisinski 6.1.18.'),
 (3901,'pairs','Bounded order and closure only.'),
 (3902,'witness','Kan replacement and countable witness construction.'),
 (3903,'list','Corrected alternatives using reverse failure as a supplied statement.'),
 (3905,'loops','Basepoint transport and countable intersection, conditional on the model.'),
 (3907,t,'Last map and reverse degree obstruction.'),
 (3912,'model','Right properness requirement and Cisinski 5.2.15.'),
 (3913,'endpoints','Counterexample with fixed objects.'),
 (3914,'constant','Yoneda and the product test.'),
 (3915,'constant','Evaluation at the initial object.'),
 (3920,'empty','Relative axiom, examples and existential factorization.'),
 (3921,c,'Application of the supplied low truncation theorem.'),
 (3922,b,'Collage construction.')]:oldevent(n,key,msg)
for n,key,msg in [
 (3872,'par:all-type-signed','Weight totals and reversal.'),
 (3876,'lem:all-type-action','One-point versus two-point pushout.'),
 (3877,'cor:all-type-components','Round trips and restricted reachability.'),
 (3884,'lem:all-type-order','Four straight cases, negative hurried map and twenty collapsed middle blocks.'),
 (3886,'lem:all-type-action','Reversal covariance counts.'),
 (3890,'counter:reach23-slice','Five-arrow slice and absence of common predecessor.'),
 (3927,'rectangle','512 truth assignments.'),
 (3901,'pairs','729 comparisons of 27 pairs.'),
 (3907,t,'456 reverse maps and degree histogram.'),
 (3913,'endpoints','Two-element lattice and four lifting squares.'),
 (3920,'empty','Three distinct finite reverse gluing witnesses.'),
 (3921,c,'Initial vertex and missing common successor only.')]:
 oldevent(n,key,msg,True)
 event(label(key),get(n)['source_id'],msg+' Recomputed from definitions. Every corresponding saved scalar agrees. See '+root+'repeat.py and REPEAT.log.',comp)
for n,k,s in [(3884,'lem:all-type-order','961 pairs of signed words, 1471 maps and chosen-map contractions, plus marking and reversal controls.'),(3907,t,'Independent Gram matrix trace 270 + 144 + 36 + 6.'),(3896,'components','Eight-cycle covering, all 32 unique lift tests and 531 component multiplicity tests.'),(3922,b,'All nine ordered pairs in a three-object ordinal, 330 composable triples.')]:
 event(label(k),get(n)['source_id'],s+' See '+root+'REPEAT.log or LOCAL.log.',comp)
print('Crosswalk',len(walk),'pending',sum(r['decision']=='deferred' for r in walk))
def human(k,key,person,loc,why,role='uses'):
 k=label(k)
 assert '\\label{'+k+'}' in tex,k
 assert '{'+key+',' in (B/'TOME_references.bib').read_text(),key
 cand['PROVENANCE'].append(dict(statement='Chapter %s [%s]'%(number(k),k),role=role,names=person,sources=key,locators=loc,new_and_whose=why,read='Targeted check at cited locus. See '+root+'COMPARISON.md and SOURCE_RECEIPTS.tsv.',checked_by=who,checked_at=date))
 cand['METHOD_CREDITS'].append(dict(label=k,precedent=key,locator=loc,method=why,status='Checked at cited locus. '+root+'COMPARISON.md.'))
 event(k,key,'Proof-site credit check. '+loc+'. '+why)
def ai(k,loc,what):
 cand['METHOD_CREDITS'].append(dict(label=label(k),precedent=old,locator=loc,method=what,status='Historical AI work verified from 006. See '+root+'CROSSWALK.tsv. Individual settings unavailable.'))
G='Alexander Grothendieck'
D='GrothendieckDerivateursXVI'
X='Montpellier 157-4, XVI, scans '
C='Denis-Charles Cisinski'
M='Georges Maltsiniotis'
for k,sc,why in [
 ('minimum','335–336, 341','Intersection questions. The identification uses the later minimum theorem.'),
 ('rectangle','334–335, 339','The arrows give two monotone truth chains. This is a logical calculation on the displayed implications.'),
 ('components','344–346','The component factorization and connected circle covering are the author’s. The present check writes the cover as reduction modulo four.'),
 ('pairs','352–355, Proposition 5.3.1 and Corollary 5.3.2','Canonical bounded presentation and cofinality test. '+project+' in SERIES_BOOK_VI_C2 supplies the explicit interleaving proof and bound regrouping.'),
 ('witness','355, Theorem 5.4 and 357, Lemma 5.6','The countable bound is the author’s statement. The Kan witness proof is recorded separately.'),
 ('loops','356–358, Lemmas 5.5–6 and reference to XVIII 13.10.2','Diagonal sequence of requirements. The current proof verifies countability and continuity for pointed simplicial mapping complexes.'),
 ('list','355 and 363','The full lists motivate the two readings. The reverse failure uses the separate finite cover proposition.'),
 ('empty','404','The emptiness functor and relative slice obstruction come from the sheet. The cancelled factorization test is proved here.'),
 ('model','382–383, 394, 398–400','The model-extension question separates existence of the structure and preservation by pullback.'),
 ('constant','387–389 and 392','The author uses the product test on constants and evaluates the replacement counit at the initial object.'),
 ('endpoints','385–386','The ambiguity concerns prescribed objects. The argument in XIII allows replacement.'),
 (t,'369 and 371, ms. 93 and 95','The triangle and last-element obstruction are the author’s. The matrix count is a separate verification.'),
 (c,'406–407','The displayed fork is the test object in the inclusive corollary. Its failure uses the low truncation criterion.'),
 (b,'407','Representable sum with incoming arrows. Composition stays in its tagged summand.')]:
 human(k,D,G,X+sc,why,'idea')
human('lem:all-type-action','GrothendieckPaths',G,'Montpellier 157-2, VII, scans 307, 338 and 340','The single common vertex of oriented intervals corrects the two-boundary display.','corrects')
human('par:all-type-signed','DwyerKan1980Calculating','William G. Dwyer and Daniel M. Kan','Definition 2.1, p. 19 and §4.1, p. 22','Run composition and the ordinary signed indexing maps. The type category is opposite and the vertical-marking question remains separate.')
human('cor:all-type-components','GabrielZisman1967','Pierre Gabriel and Michel Zisman','Chapter I, 1.1 and Lemma 1.2, pp. 6–7','Universal property of fractions, applied after evaluation of the signed paths.')
human('prop:reach23-ind','Giraud1964','Jean Giraud','Equation (5.19), Proposition 5.6 and Lemma 5.7, pp. 69–71, Remark 5.12, pp. 74–75','Split replacement by cartesian sections evaluated over the identity, with a base-change qualification.')
human('prop:rigid-stage','Kelly1982Finite','G. M. Kelly','§2.9, pp. 8–9','Finite generators and relations for a finite category. The book handles the finite naturality equations as well.')
human('minimum','Cisinski2006',C,'Theorem 6.1.18, p. 242','Absolute minimum after checking the split rule by moderate cancellation.')
human('witness','Cisinski2006','Daniel M. Kan and Denis-Charles Cisinski','Propositions 2.1.39, p. 98 and 2.3.19, p. 115','Kan replacement by iterates of Ex. Finite subdivisions provide finite supports.')
human('empty','Maltsiniotis2020',M,'Example 1.1.30, p. 28','The weak class detected by nonemptiness. The separate relative and reverse tests are verified in the text.')
human('constant','Maltsiniotis2020',M,'Proposition 1.1.21, p. 25','Twisted-arrow comparisons reconcile the two variance conventions.')
human('model','GrothendieckDerivateursXVwk',G,'Montpellier 157-4, XV, scan 225, 7.4(5), display 7.4.3','Intrinsic inclusion is an extra properness condition.')
human('model','Cisinski2006',C,'Theorem 5.2.15, p. 225','Left proper cofibrantly generated model presentation with the exact additional test for right properness.')
human('model','Thomason1980','Robert W. Thomason','Definition 4.1, p. 313, Theorem 4.9, p. 321 and Corollary 5.5, p. 323','Dwyer maps and the original proper model structure in 1980.')
human('endpoints','GrothendieckDerivateursXIII',G,'Montpellier 157-4, XIII, scan 040','Representability up to an isomorphism of arrows, also explicit in XIII.')
for k in ['model','endpoints']:human(k,'Groth2012v2','Moritz Groth','Theorem 1.34 and Proposition 1.36, pp. 24–25','Projective and injective diagram models and the strong derivator of a combinatorial model category.')
for k,loc,what in [
 ('counter:reach23-slice','c2 §6 L61–68','The identity fibration on parallel arrows is a direct counterexample.'),
 ('rectangle','C4-M2 L9–15','Enumeration of the implication graph.'),
 ('witness','C4-M5 L36–47','Reconstruction by repeated countable adjoining of Kan witnesses.'),
 (t,'C4-M8 L62–67','Enumeration by image size and degree for the human example.'),
 ('endpoints','C4-M10 L74–79','Two-element model counterexample at prescribed endpoints.'),
 ('empty','C4-M11 L80–89','Three different failures of reverse gluing and the existential factorization.'),
 (c,'C4-M12 L90–95','Application to the fork. The low truncation theorem was used at statement scope.')]:ai(k,loc,what)
def flag(cote,n,line,actual,likely,why):
 fn=cote+'_scan%03d.tex'%n
 assert actual in (Path('input/B/his_french')/cote/fn).read_text().splitlines()[line-1],(fn,line,actual)
 z=dict(cote=cote,page_file=fn,line=str(line),transcription_has=actual,likely_reading=likely,why=why+' Mathematical reading of the supplied TeX. No ink determination.',how_sure='sure')
 assert all((u['page_file'],u['line'])!=(fn,str(line)) for u in allrows['READING_FLAGS'])
 cand['READING_FLAGS'].append(z)
flag('157-2',338,14,r'\{0,1\}','A single point.','For two one-edge paths the amalgam has three objects.')
flag('157-2',338,19,r'n+1','n with initial vertex 0.','After n edges the joint has index n.')
flag('157-2',340,9,r'\Sigma,\tau}(a,c)',r"\Sigma,\tau\tau'}(a,c)",'The composite uses both word lengths.')
flag('157-2',354,8,r"\tau'{}^\circ,\tau^\circ",r"\tau^\circ,\tau'{}^\circ",'Reversal acts covariantly, confirmed by the distinct finite counts.')
flag('157-4',335,27,'La plus forte','La plus faible for the first comparison.','The graph and line 32 give D at the weak end.')
flag('157-4',358,8,'son image dans','A representative at one stage, transported on the coslice.','The structure maps point into the colimit.')
before={k:len(v)for k,v in allrows.items()}
for k in names:
 rows=cand[k]
 assert all(list(r)==list(allrows[k][0])for r in rows),k
 assert len(set(tuple(r.values())for r in rows))==len(rows),k
 put(k+'_candidate.tsv',rows)
 assert list(table(here/(k+'_candidate.tsv')))==rows
 if k=='INVENTORY':
  for r in rows:
   assert r['statement'] in tex and all('\\label{'+a+'}' in tex for a in r['printed_components'].split('; ')),r['row_id']
   inv[r['row_id']].update(r)
 else:allrows[k].extend(rows)
print('Register candidates', {k:len(v) for k,v in cand.items()})
if '--apply' in sys.argv:
 # Guard against concurrent changes to either keys or counts. Do not touch production controls.
 for k in names:
  current=read(k)
  assert len(current)==before[k]
  if k!='INVENTORY':assert current==allrows[k][:before[k]],k
  else:
   for x,y in zip(current,allrows[k]):
    assert x==y or (not x['status'] and x['source_id']==y['source_id'] and y in cand[k])
 for k in names:
  p=B/(k+'.tsv')
  tmp=here/(k+'.stage')
  put(tmp.name,allrows[k])
  assert list(table(tmp))==allrows[k]
  tmp.replace(p)
 print('Applied', {k:len(v) for k,v in allrows.items()})
