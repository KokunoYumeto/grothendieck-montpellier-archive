from pathlib import Path
import datetime,csv,json,hashlib,re
D=Path(__file__).parent
B=Path('input/B')
def read(p):return list(csv.DictReader(open(p),delimiter='\t'))
def save(n,L):
 cols=list(read(D.parent/'C2_SA_NEXT'/(n+'.tsv'))[0])
 with open(D/(n+'.tsv'),'w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(cols);w.writerows(L)
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
who='GPT-6 Astra (OpenAI), ChatGPT Pro mode (project attribution), SERIES_BOOK_VI_C2, TOME_VI_B, worker texruntime'
def H(p):return hashlib.sha256(p.read_bytes()).hexdigest()
I={r['source_id']:r for r in read('b/INVENTORY.tsv')}
E={r['eid']:r for r in read(B/'index/ENTRIES_TOME.tsv') if r['source']=='SA32'}
block=r"""111 section Intrinsic classes pass pointwise. Evaluation transports the lifting test with the requisite copowers. Pointwise factorizations can fail it.
548 section A functorial coproduct factorization fails to lift on an arrow.
112 ordinary,sieve,matching Transposition preserves fillers. Initial objects of comma components give the coproduct test. Arrow fibrancy and the restriction of limits to a sieve follow.
552 ordinary The adjunction identifies lifting problems with all fillers. The two preservation directions require the corresponding closed pairs.
553 ordinary Initial objects of the components give coproducts after passing to opposites, under the stated coproduct hypotheses.
554 ordinary Ordinary Kan extension can fail to preserve weak maps in both directions.
555 ordinary,matching The arrow is fibrant precisely for a fibrant target and a fibration leg. The monomorphism application uses the components of its comma category.
556 complex Fixed ranges commute with arbitrary diagrams. Variable bounds suffice for finite diagrams. Grothendieck abelian coefficients give unbounded derived extensions on all small shapes.
557 diagrams Localized diagrams preserve finite disjoint unions as products. With saturation and strict representation up to isomorphism, evaluation is conservative.
559 ordinary Right extension can lose left tests and left extension can lose right tests on finite shapes.
560 sieve Restricting the limit of a fibrant diagram to a sieve gives a fibration when both limits exist.
561 diagrams Locally constant comparison holds for the nerve test with all derivators and for the matched relative theorem under its separate axioms.
562 ordinary Finite model data do not imply arbitrary products or coproducts.
113 ordinary Ordinary extensions need not preserve weak maps. Existence for all small shapes is an extra condition.
114 complex Boundedness is uniform on finite shapes, but may fail to be uniform on infinite ones. Unbounded Grothendieck abelian coefficients allow both derived extensions.
115 diagrams Localized diagrams form the prederivator with the finite product and conditional detection tests. The locally constant claim needs a matched derivator and localizer.
116 matching,glue,cover,right Finite posets admit the matching construction and right slice formula. Forks use fibration legs. Terminal objects give admissibility directly.
578 right Slice admissibility implies admissibility with fibrant restriction and the comma formula. For ordered targets the converse uses the uniform extension hypotheses.
579 right Derived right extension between finite posets has the pointwise slice formula.
580 matching The fork requires a fibrant centre and fibration legs. The trivial version uses the trivial pair.
581 glue One corresponding intrinsic leg in both cospans suffices under intrinsic factorization and cancellation.
582 cover For a shape with a final object the presheaf limit is evaluation there.
583 tower Tower fibrancy requires and suffices for a fibrant zeroth term and fibration transitions.
584 tower Tower invariance implies invariance for existing countable products of fibrant objects using finite partial products.
585 cover Noetherian sober Alexandrov posets are finite.
586 right Admissibility supplies descent in the second variable of the localized adjunction.
587 tower Existing products, towers and fixed objects of injectively fibrant diagrams pass the test. The indicated simplex shape has a final object.
589 projective The projective structure gives the dual left adjoint when ordinary left extension exists.
117 cover The proposed generalization by sober Noetherian Alexandrov spaces adds no infinite posets.
118 right,tower Existing right extensions are right Quillen under uniform injective structures, including towers and group shapes.
119 projective Small projective generators with the small object argument transfer to small diagrams. Left extension is left Quillen.
604 projective The two generating sets transport along free diagrams under the stated smallness assumptions.
605 projective The generated projective theorem works for arbitrary small shapes, including groups and filtered unions in that domain.
T33 cover,right,tower,ordinary Finite cover induction and tower tests give admissibility under the stated hypotheses. The discrete pullback need not be a pushout.
R59 projective,latching,cofree The two transfers require separate hypotheses and opposite lifting directions. Relative latching detects the fold.
300105 bounded For bounded complexes over \(\mathbb F_2\), restriction to the cyclic group of order two has neither adjoint.
300152 bounded The trivial action has nonzero homology and cohomology in every nonnegative degree and neither bounded adjoint exists."""
info=r"""section ce 37--41 RiehlBiloc33 §12.3 p.156 note 2|Component lifts need not assemble. Force disjoint summands in the actual factor.
sieve lem 50 - margin|Replace the single cone by a relative square. Glue two constants across the sieve without an initial object.
ordinary par 45--50 - Proposition 2 and correction on pp.49--50|Check the opposite comma formula and test both missing inclusions by image factorization. Compare two endpoint spans and discrete squares.
matching thm 63--64 Hovey1999 Theorem 5.1.3 and Proposition 5.1.4 pp.120--123|Build both matching pairs by degree and retract. Use smaller predecessor limits to compare triviality.
glue prop 64--65 - two cartesian squares|Factor the comparison through a common slice. Apply intrinsic base change twice and the earlier slice lemma.
cover par 60--67 PiBaseXIII Theorems 929--930|Separate maximal elements into two families. Use minimal infinite closed sets for the finiteness question.
diagrams prop 54--56 Cisinski2009LocallyConstant Corollary 3.8 p.607|Extend naturality by inverses. Use finite coordinate products, separate strict representability, and retain the full derivator hypothesis.
right cor 57--72 Groth2013 Lemmas 1.29 and 1.31, Proposition 1.30 pp.336--337|Derive by restriction. Opposite variance interchanges discrete fibrations and opfibrations. On a sieve matching objects are unchanged.
tower cor 73--74 Hovey1999 Theorem 5.1.3 and Corollary 5.1.6 pp.120--123|Test one transition at a time. Take partial products and distinguish fixed points from pointwise fibrancy.
complex prop 51--54 LurieHA2017 Proposition 1.3.5.3 pp.121--124|Interchange degrees and vertices. Use the combinatorial injective structure and identify markings for both adjoints.
projective prop 74--76 ReachHirschhorn Lemma 11.5.32 and Theorem 11.6.1 pp.223--224|Evaluate relative cells and transfer smallness by adjunction. Supply separate recognition for the injective pair.
latching par XIX22--23,31 Hovey1999 Theorem 5.1.3 p.120|Test restriction by products and the arrow by the relative latching fold.
cofree ce XIX12,28--31 GKRXIX Theorem 2.6 p.6|Separate literal diagram generators from accessible transfer. Use the invariant complement and cardinal squares to refute equality, keeping the inclusions.
bounded ce XIX44--46 BrownCyclicXIX pp.6,15 Example 3.2|Use the cyclic resolution twice. Shift the test input for the right adjoint to avoid assuming exactness."""
mc=[];pr=[];ev=[];inv=[];st=[];lab={};reason={}
for line in info.splitlines():
 h,m=line.split('|');a,b,c,k,l=h.split(' ',4);label=lab[a]=b+':xiii-'+a;reason[a]=m
 XIX=c.startswith('XIX');g='GrothendieckDerivateurs'+('XIX' if XIX else 'XIII')
 loc=('157-5' if XIX else '157-4')+' ms. pp. '+c.replace('XIX','')
 refs=[(g,loc)]+([(k,l)] if k!='-' else [])
 for row in """matching ReedyXIII Lemma 1.2 and Theorem A pp.2--4
cover Hovey1999 Lemma 1.1.12 pp.6--7
right QuillenLinear33 Theorem 1.3 pp.62--63
tower Hovey1999 Example 1.3.2 p.14
complex QuillenLinear33 Example B p.16
complex Beke2000 Proposition 3.13 p.25
projective GrothendieckDerivateursXIX 157-5 pp.10--12 and 19--22
projective RiehlBiloc33 Theorem 12.3.2 pp.155--156
projective Lurie2009HigherTopos Proposition A.2.8.2 and Lemma A.2.8.3 pp.830--832
projective Beke2000 Theorem 1.7 and Propositions 1.12 and 1.15 pp.8--12
bounded Stacks06XR Lemma 13.27.2 and preceding lines
bounded QuillenLinear33 I Remark 3 pp.30--31""".splitlines():
  aa,kk,ll=row.split(' ',2)
  if aa==a:refs.append((kk,ll))
 names=' / '.join(dict.fromkeys({'GrothendieckDerivateursXIII':'Alexander Grothendieck','GrothendieckDerivateursXIX':'Alexander Grothendieck','RiehlBiloc33':'Emily Riehl','Hovey1999':'Mark Hovey','PiBaseXIII':'π-Base contributors','ReedyXIII':'C. L. Reedy','Cisinski2009LocallyConstant':'Denis-Charles Cisinski','Groth2013':'Moritz Groth','LurieHA2017':'Jacob Lurie','Lurie2009HigherTopos':'Jacob Lurie','QuillenLinear33':'Daniel Quillen','ReachHirschhorn':'Philip Hirschhorn','Beke2000':'Tibor Beke, crediting Jeff Smith for recognition','GKRXIX':'Richard Garner, Magdalena Kędziorek and Emily Riehl','BrownCyclicXIX':'Kenneth S. Brown','Stacks06XR':'The Stacks Project Authors'}[kk] for kk,ll in refs))
 for kk,ll in refs:mc.append([label,kk,ll,m,'Source and method compared. See COMPARISON.md for differences and worker contributions.'])
 pr.append([label,'uses',names,' / '.join(x for x,y in refs),' / '.join(y for x,y in refs),m+' Present reconstruction after SA32 and the December draft as detailed in COMPARISON.md.','records/C2_XIII_DIAGRAM/COMPARISON.md, SOURCE_RECEIPTS.tsv, FIRST.md, tests.json. Same model. No human check claimed.',who,now])
for line in block.splitlines():
 n,ls,s=line.split(' ',2);x=ls.split(',');labels=[lab[a] for a in x];label=labels[0]
 id=n if n in ['R59','T33'] else 'E:SA32:'+({'300105':'C-C-SA32-300105','300152':'C-SA32-300152'}.get(n,('B-200' if int(n)<200 else 'B-item-200')+n))
 r=I[id];t=json.loads(E[id]['text'].strip().rstrip(',')) if id in E else {}
 st.append([r['row_id'],id,t.get('cote','draft'),t.get('scans',''),t.get('lines',''),t.get('items',''),s])
 m=' '.join(reason[a] for a in x)
 r.update(statement=s,place='Chapter 36, sec:xiii-diagrams',printed_label=label,status='known, cited' if n=='561' else 'proved',checks=who+' | '+now+' | records/C2_XIII_DIAGRAM/COMPARISON.md',credited_to='Grothendieck, XIII and XIX. '+('December draft' if id==n else 'SA32')+' and current reconstruction. See labelled provenance.',reason=s+' '+m,processing_state='mathematical scope recorded; production tracked separately',printed_components='; '.join(labels))
 inv.append(r.values());ev.append([label,now,who,'targeted proof check',s+' '+m,id])
save('INVENTORY',inv);save('STATEMENTS',st);save('PROVENANCE',pr);save('METHOD_CREDITS',mc);save('CHECK_EVENTS',ev)
def extra(label,source,outcome,tp='targeted proof check',name=who):
 ev.append([label,now,name,tp,outcome,source])
for a,n,msg in [('section','111','Pointwise tests agree. The group action has no fixed point.'),('matching','116','Opposite variance sends the cosieve to a sieve and preserves the matching objects.'),('cover','117','Thinning the infinite chain and eliminating the antichain agrees with the earlier chapter. Minimal closed sets give another proof.'),('right','118','Brown by the graph factorization gives the same unrestricted result.'),('cofree','R59','Three fixed points instead of two. Cofree transposition suffices.'),('bounded','300105','The coordinator obtains the alternating resolution for arbitrary prime order. The printed right test shifts the input.')]:
 extra(lab[a],n if n=='R59' else 'E:SA32:'+('C-C-SA32-' if len(n)==6 else 'B-200')+n,msg,'independent re-proof',who.replace('worker texruntime','coordinator'))
for a,id,m in [('section','E:SA32:B-200111','The two injections distinguish zero from one compatible diagonal.'),('sieve','E:SA32:B-item-200560','All 8656 relative comparisons pass. Removing matching gives failures.'),('matching','E:SA32:B-200116','30795 natural maps, 1631 matching surjections. Pointwise surjections give 872 extra cases.'),('tower','E:SA32:B-200118','Binary products match each tower prefix through eight factors. The regular action has no fixed point.'),('cofree','R59','7167 extension tests. Cofree cardinalities through nine miss two and three.'),('bounded','E:SA32:C-C-SA32-300105','Kernel and image sizes two, square zero, induced maps zero. Identity control invertible.')]:
 extra(lab[a],id,m,'computation or formal certificate')
for a,id,m in [('cofree','E:SA32:C-C-SA32-300100','Scan 642 prints equality. Both necessary inclusions hold. Historical size axioms still need a separate check.'),('cofree','E:SA32:C-C-SA32-300097','Scan 624. The literal generators fail for the group of order three. The accessible sufficient condition leaves the general question.'),('projective','R59','Scan 081 must intersect fibrations with weak maps. In the HTT p.831 retract take the trivial cofibration. Both downstream adjoints survive.'),('section','E:SA32:B-item-200547','Evaluation via copowers agrees with lem:weight-cylinder-input. Existing decision retained.'),('cover','E:SA32:B-200117','Theorems 929 and 930 of the topology database also cover lem:biloc33-finite. Separate proof in each chapter.')]:
 extra(lab[a],id,m)
save('CHECK_EVENTS',ev)
rc=[]
for k,loc in dict(ReedyXIII='pp.2–4',GKR3='Theorem 2.6 p.6 and proofs pp.10,18',ZhangWk27='Lemma 2.4 p.4',ReachHirschhorn='pp.223–224',Beke2000='pp.8–12 and 25',Groth2013='pp.335–337',LurieHA2017='pp.121–124',Lurie2009HigherTopos='pp.830–832',RiehlBiloc33='pp.155–156',QuillenLinear33='pp.16,62–63. Bounded remark checked in supplied text.',PiBase929='Theorem 929',PiBase930='Theorem 930',PiBase931='Theorem 931',BrownCyclicXIX='pp.1,6,15').items():
 t=json.loads((D/(k+'.json')).read_text());rc.append(['PiBaseXIII' if k.startswith('PiBase') else 'GKRXIX' if k=='GKR3' else k,t['url'],'PDF' if 'pages' in t else 'Markdown',t['sha256'],t['size'],t.get('pages',''),loc])
for a,b,c,d,e in [(4,169177193,409,'b4ee7c61575e75a814622f0ab285ab66fadb986affc637273a5a993256ecb11d','034,042–083'),(5,271791557,662,'811b6e78ded7a1f60f881495a3f4b63f3bcb300c439f56d1e9546f5e6344f162','622–624,631–644,656–658')]:
 rc.append(['GrothendieckDerivateurs'+('XIII' if a==4 else 'XIX'),f'https://grothendieck.umontpellier.fr/157-{a}.pdf','PDF',d,b,c,'Visual inspection of PDF leaves '+e])
for f in ['C2_LATE_CHOICES','C2_R26_28/R29']:
 for z in read(D.parent/f/'SOURCE_RECEIPTS.tsv'):
  if z['key'] in ['BrownBiloc33','RadulescuWk27','Cisinski2009LocallyConstant']:
   rc.append(list(z.values())[:6]+[{'BrownBiloc33':'I §4 Lemma 1 p.428','RadulescuWk27':'§9 pp.101–104','Cisinski2009LocallyConstant':'Corollary 3.8 p.607'}[z['key']]])
for k,s,l in [('Stacks06XR','stacks/derived.tex','lines 8668–8705'),('QuillenLinear33','library/QuillenRetypeset2022/*.txt','lines 2279–2287'),('Hovey1999','library/Hovey1999/*.txt','pp.6–7,14,120–123'),('GrothendieckDerivateursXIII','library/GrothendieckDerXIII/*.txt','lines 2083–4279'),('GrothendieckDerivateursXIX','library/GrothendieckDerXIX/*.txt','lines 2263–2437'),('Lurie2009HigherTopos','library/Lurie2009HTT/chap0-appendix.tex','lines 1774–1849'),('Draft','draft/HEX*/POST.tex','T33 and R59 lines 3327–3337,3610–3618')]:
 p=next(B.glob(s));rc.append([k,str(p.relative_to(B)),'Supplied text',H(p),p.stat().st_size,'',l])
save('SOURCE_RECEIPTS',rc)
save('PDF_RECEIPTS',[r for r in rc if r[2]=='PDF'])
pattern=r'projective model|injective model|matching object|Reedy|Alexandro[vf]|Kan extension|periodic resolution|coinduced|fibrant diagram'
ss=[]
for f in ['field/HEXAGON.tsv','our_papers/OUR_PAPERS.tsv','index/AG_LITERATURE.tsv','index/LIBRARY.tsv','index/STACKS_INTEGRATION.jsonl']:
 ids=[]
 for i,line in enumerate(open(B/f),1):
  if re.search(pattern,line,re.I):ids.append(str(i))
 ss.append([now,f,i,pattern,len(ids),','.join(ids)])
save('SEARCH',ss)
